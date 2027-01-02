# Contributing to OW Camera Remote

Thank you for considering contributions to this Pebble Watch app. This guide will help you align with our project philosophy and coding standards.

## Project Scope

This app serves a focused purpose: **remotely capture photos using a Pebble Watch as a controller**.

We intentionally keep features minimal. Only features that are:
- Essential for the core use case (controlling the camera remotely, taking pictures)
- Genuinely useful from the watch interface
- Simple and pragmatic to implement

...should be considered for inclusion.

If you're considering a new feature, start a discussion (issue or PR) to confirm it aligns with the project scope before investing time in implementation.

### Code Style & Standards Reference

**Philosophy**: Simple, pragmatic, self-documenting code. Avoid over-engineering and heavy abstractions.

**Naming**:
- Private/module functions: `prv_` prefix, `snake_case`
- Callbacks: `snake_case` describing action (e.g., `bluetooth_status_callback`)
- Module-level statics: `s_` prefix (e.g., `s_data`)
- Constants: `UPPER_SNAKE_CASE`
- Types: `PascalCase`

**Comments**:
- Only when logic isn't immediately obvious
- Explain *why*, not *what*
- Avoid obvious comments

**Code Structure**:
- Use guard clauses and early returns to reduce nesting
- Keep functions focused and reasonably short
- Check pointers only at API boundaries, trust internal code
- Use lookup arrays instead of large switch statements when appropriate

**Data Organization**:
- Group related data in structs, but don't over-structure
- Use enums to group related constants instead of scattered #defines


## Building & Testing

### Installing the Pebble SDK

These steps come from the [Pebble SDK docs](https://developer.repebble.com/sdk/), which also cover Fedora. On Windows, use Ubuntu in WSL.

1. Install [uv](https://docs.astral.sh/uv/getting-started/installation/).
1. Install the system packages:

   ```bash
   # macOS
   brew install node libpng

   # Ubuntu 24.04 or newer
   sudo apt install nodejs npm libsdl2-2.0-0 libglib2.0-0 libpixman-1-0 zlib1g libsndio7.0
   ```

1. Install the Pebble tool, then the SDK. The tool doesn't support Python 3.14 yet, so this picks 3.13:

   ```bash
   uv tool install --python 3.13 pebble-tool
   pebble sdk install latest
   ```

### Building the app

Using the Pebble SDK, you can build and deploy the app to your watch. Run the following command in the project directory:

```bash
pebble build
```

To install the app on your watch, use:
```bash
pebble install --cloudpebble
```
Note:
- Requires the Core Devices Mobile App and the dev connection to be enabled for the watch.
- Much of the watches functionality relies on the companion Android app, so we cannot use the emulator much for testing.

To debug logs from the watch, use:
```bash
pebble logs --cloudpebble
```

### Checking text and layouts

After changing text, translations or layouts, screenshot every screen on every watch in one image:

```bash
tools/screenshot_sheet.py ru_RU
```

This needs uv and the Pebble SDK. The image is saved to `build/screenshots-ru_RU.png`. Add `--platforms basalt chalk` to only check some watches.

To add, change or remove a screen, edit the `SCREENS` list at the top of the script.

## Submitting Changes

1. **Create a branch** from `master` for your work
1. **Keep commits clean** - one logical change per commit
1. **Submit a PR** with a clear description of what changed and why
1. **Expect review** - we'll check alignment with project scope and standards

## Questions?

If something is unclear or you'd like feedback before investing time, open an issue to discuss.
