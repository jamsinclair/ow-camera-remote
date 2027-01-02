# OW Camera Remote

A Pebble Watch app that lets you preview your phone's camera and remotely take pictures with a timer.

Set a timer, strike a pose, and have your pic taken.

Pebble Appstore Listings
- [RePebble](https://apps.repebble.com/57542b7f70c28c587d000004)
- [Rebble](https://apps.rebble.io/en_US/application/57542b7f70c28c587d000004)

Requires the Android companion app, [OW Camera 2 for Pebble](https://github.com/jamsinclair/ow-camera-android).

Supported Pebble Apps:
- [Pebble / Core Devices app](https://github.com/coredevices/mobileapp) (from `1.0.7.7`)
- [microPebble](https://github.com/matejdro/microPebble) (from `1.0.0-alpha35`)

## Companion App

[<img src="https://github.com/machiav3lli/oandbackupx/blob/034b226cea5c1b30eb4f6a6f313e4dadcbb0ece4/badge_github.png" alt="Get it on GitHub" height="80">](https://github.com/jamsinclair/ow-camera-android/releases/latest)
[<img src="https://play.google.com/intl/en_us/badges/images/generic/en_badge_web_generic.png" alt="Get it on Google Playstore" height="80">](https://play.google.com/store/apps/details?id=com.github.jamsinclair.owcamera2)
[<img src="https://github.com/jamsinclair/ow-camera-android/blob/d275a38e390f885d422d0f50cd4333c4e85218df/docs/badge_obtainium.png" alt="Get it on Obtainium" height="80">](https://apps.obtainium.imranr.dev/redirect?r=obtainium://add/https://github.com/jamsinclair/ow-camera-android)

Source code for the companion app is available at [github.com/jamsinclair/ow-camera-android](https://github.com/jamsinclair/ow-camera-android).

## Controls

- **Up**: Toggle timer duration (max 15 seconds)
- **Middle**: Start the timer capture
- **Down**: Open the settings window

## Settings

- **Switch Camera**: Toggle between front and rear phone cameras
- **Preview**: Toggle whether to show a live preview from your camera
- **Timer**: Toggle timer duration (max 15 seconds)
- **Timer Vibration**: Toggle whether to vibrate on each countdown second
- **Dither**: Choose the dither mode for the preview image (defaults to Floyd-Steinberg)
- **Color Mode**: Choose between color and black-and-white preview (color devices only). Black-and-white previews have a faster frame rate.

## Languages

The app follows your watch's language:

- English
- Russian
- Japanese (not available on the original Pebble and Pebble Steel)
- Chinese (Simplified and Traditional)

To change it, install a language pack from your phone's Pebble app. Any other language shows in English.

Spotted a mistake in a translation? Fixes are welcome, they're all in [src/i18n.c](src/i18n.c).

## Building

Built with the Pebble SDK. See [CONTRIBUTING.md](CONTRIBUTING.md) for build and development details.

## History

**2016:** Hastily hacked together over two weekends... 6 months apart. I travel solo and wanted a way to take pictures of myself in different locations away from my phone.

**2026:** After receiving the new Pebble Duo 2, I originally fixed the, much simpler, original app. A friend suggested adding a live preview and I couldn't say no to the challenge. So after a few months of development, here we are.
