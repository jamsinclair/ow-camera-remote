#!/usr/bin/env -S uv run --script
# /// script
# requires-python = ">=3.10"
# dependencies = ["pillow>=10.1"]
# ///
"""Screenshot every screen on every watch, in one language, as a single image.

  tools/screenshot_sheet.py ru_RU
  tools/screenshot_sheet.py ru_RU --platforms basalt chalk --output russian.png

Needs the Pebble SDK and uv. Your own build folder and emulators are left alone.
Screens that can't be captured say why in the image, with the full error printed.
"""

import argparse
import json
import os
import shutil
import subprocess
import tempfile
import time
import urllib.error
import urllib.request
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

# Each screen is a title and the steps to reach it from a fresh launch, so screens can be added,
# removed or edited on their own.
#
# Steps: "up", "down", "select", "back", "down x3" (press 3 times), "wait 9" (seconds)
#
# Menus stop at the last row, so "down x9" gets there however many rows a watch has.
# Settings are kept between screens, so put screens that change them last.
SCREENS = [
  ("Waiting", []),
  ("App open?", ["wait 9"]),
  ("Menu: top", ["down"]),
  ("Menu: middle", ["down", "down x3"]),
  ("Menu: end", ["down", "down x9"]),
  ("Dither list", ["down", "down x9", "select"]),
  ("Dither list: end", ["down", "down x9", "select", "down x9"]),
  # Changes the timer, then the second last row: color mode, or vibration on b/w watches
  ("Settings changed", ["down", "down x2", "select", "down x9", "up", "select"]),
  ("Preview toggled", ["down", "down", "select"]),
  ("Preview off", []),
]

ROOT = Path(__file__).resolve().parent.parent
PLATFORMS = json.loads((ROOT / "package.json").read_text())["pebble"]["targetPlatforms"]
LANGUAGE_PACK_URL = "https://github.com/coredevices/pebbleos-translations/releases/latest/download/{}.pbl"
SDK_FOLDERS = ["Library/Application Support/Pebble SDK", ".pebble-sdk", ".local/share/pebble-sdk"]


class CommandFailed(SystemExit):
  pass


def run(*command, **options):
  result = subprocess.run(command, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True, **options)
  if result.returncode != 0:
    raise CommandFailed(f"{' '.join(map(str, command))} failed:\n{result.stdout}")


def build_with_locale(locale, work_dir):
  """Builds a copy of the app that always sees this locale, as emulators only report English."""
  app_dir = work_dir / "app"
  for name in ["src", "lib", "resources"]:
    shutil.copytree(ROOT / name, app_dir / name)
  for name in ["package.json", "wscript"]:
    shutil.copy(ROOT / name, app_dir)

  i18n = app_dir / "src/i18n.c"
  source = i18n.read_text()
  if "i18n_get_system_locale()" not in source:
    raise SystemExit("src/i18n.c no longer calls i18n_get_system_locale(), so the locale can't be forced")
  i18n.write_text(source.replace("i18n_get_system_locale()", f'"{locale}"'))

  run("pebble", "build", cwd=app_dir)
  return app_dir / "build/app.pbw"


def download_language_pack(locale, work_dir):
  """The pack has the fonts for non-Latin text, which shows as empty boxes without it."""
  if locale.startswith("en"):
    return None
  pack = work_dir / f"{locale}.pbl"
  try:
    urllib.request.urlretrieve(LANGUAGE_PACK_URL.format(locale), pack)
  except urllib.error.HTTPError as error:
    raise SystemExit(f"Couldn't download a language pack for {locale}: {error}")
  return pack


class Emulator:
  def __init__(self, platform, work_dir):
    # The pebble tool keeps watch storage in HOME and running emulators in TMPDIR. Using our own
    # gives every run a factory-fresh watch.
    home = work_dir / platform
    (home / "tmp").mkdir(parents=True)
    sdk_folder = next(folder for folder in SDK_FOLDERS if (Path.home() / folder).is_dir())
    (home / sdk_folder).mkdir(parents=True)
    (home / sdk_folder / "oauth_firebase").mkdir()  # The tool sometimes crashes creating this itself
    (home / sdk_folder / "SDKs").symlink_to(Path.home() / sdk_folder / "SDKs")
    self.env = {**os.environ, "HOME": str(home), "TMPDIR": str(home / "tmp"), "PEBBLE_EMULATOR": platform}
    self.env.pop("XDG_DATA_HOME", None)

  def pebble(self, *args):
    run("pebble", *args, env=self.env)

  def do(self, step):
    action, _, amount = step.partition(" ")
    if action == "wait":
      time.sleep(float(amount))
    else:
      self.pebble("emu-button", "click", action, "--repeat", amount.lstrip("x") or "1", "--interval", "100")
      time.sleep(0.4)


def capture_screens(platform, pbw, language_pack, work_dir):
  """Returns an image for each screen, or the reason it's missing."""
  emulator = Emulator(platform, work_dir)
  captures = []
  try:
    if language_pack:
      try:
        emulator.pebble("fw", "install-lang", language_pack)
      except CommandFailed as error:
        print(f"{platform}: {error}")
        return ["Language pack\ndidn't install"] * len(SCREENS)
    done = None
    for number, (title, steps) in enumerate(SCREENS):
      try:
        # Saves time by carrying on from the previous screen when its steps lead to this one
        if done is None or steps[:len(done)] != done:
          emulator.pebble("install", pbw)  # Also relaunches the app
          time.sleep(0.5)
          done = []
        for step in steps[len(done):]:
          emulator.do(step)
        done = steps
        file = work_dir / f"{platform}-{number}.png"
        emulator.pebble("screenshot", "--no-open", file)
        captures.append(Image.open(file).convert("RGB"))
      except CommandFailed as error:
        print(f"{platform}, {title}: {error}")
        captures.append("Couldn't capture\nthis screen")
        done = None
  finally:
    try:
      emulator.pebble("kill")
    except CommandFailed as error:
      print(f"{platform}: {error}")
  print(f"Finished {platform}")
  return captures


def draw_missing_screen(reason, size):
  image = Image.new("RGB", size, "#f6d5d5")
  center = (size[0] // 2, size[1] // 2)
  ImageDraw.Draw(image).text(center, reason, fill="#a00000", font=ImageFont.load_default(size=14), anchor="mm", align="center")
  return image


def draw_sheet(captures, output):
  rows = {}
  for platform, screens in captures.items():
    size = next((screen.size for screen in screens if isinstance(screen, Image.Image)), (144, 168))
    rows[platform] = [draw_missing_screen(screen, size) if isinstance(screen, str) else screen for screen in screens]

  gap, label_width, header_height = 12, 120, 40
  column_width = max(image.width for images in rows.values() for image in images) + gap
  height = header_height + sum(images[0].height + gap for images in rows.values())
  sheet = Image.new("RGB", (label_width + column_width * len(SCREENS), height), "#e1e1e6")
  draw = ImageDraw.Draw(sheet)
  font = ImageFont.load_default(size=16)

  for column, (title, _) in enumerate(SCREENS):
    x = label_width + column * column_width + (column_width - gap) // 2
    draw.text((x, header_height // 2), title, fill="black", font=font, anchor="mm")

  y = header_height
  for platform, images in rows.items():
    draw.text((gap, y + images[0].height // 2), platform, fill="black", font=font, anchor="lm")
    for column, image in enumerate(images):
      x = label_width + column * column_width + (column_width - gap - image.width) // 2
      sheet.paste(image, (x, y))
    y += images[0].height + gap

  sheet.save(output)


def main():
  parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
  parser.add_argument("locale", help="such as ru_RU or en_US")
  parser.add_argument("--platforms", nargs="+", choices=PLATFORMS, default=PLATFORMS)
  parser.add_argument("--output", type=Path, help="defaults to build/screenshots-<locale>.png")
  args = parser.parse_args()
  output = args.output or ROOT / f"build/screenshots-{args.locale}.png"
  output.parent.mkdir(parents=True, exist_ok=True)

  with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as folder:
    work_dir = Path(folder)
    language_pack = download_language_pack(args.locale, work_dir)
    print(f"Building with locale {args.locale}")
    pbw = build_with_locale(args.locale, work_dir)
    print(f"Capturing {len(SCREENS)} screens on {', '.join(args.platforms)}")
    with ThreadPoolExecutor(len(args.platforms)) as pool:
      results = pool.map(lambda platform: capture_screens(platform, pbw, language_pack, work_dir), args.platforms)
      captures = dict(zip(args.platforms, results))

  draw_sheet(captures, output)
  print(f"Saved {output}")


if __name__ == "__main__":
  main()
