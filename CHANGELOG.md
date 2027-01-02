# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/).

Versions use `X.Y`, as the Rebble store does not support semantic versioning:

- `X` is bumped for major or breaking changes
- `Y` is bumped for new features and fixes

Versions before 2.2 used `X.Y.Z`.

## [2.3] - 2027-01-02

### Added

- Add Russian, Japanese, and Simplified and Traditional Chinese translations.

### Changed

- Reduce memory use on all watches, most of all on black and white ones.

### Fixed

- Fix crashes, missing live previews and menus not opening on the original Pebble and Pebble Steel, which were running out of memory.

## [2.2] - 2027-01-01

### Changed

- Switch to `X.Y` version numbers.

### Fixed

- Fix the preview freezing when the phone doesn't confirm that a photo was taken. The watch now keeps requesting new frames until the preview recovers.

## [2.0.3] - 2026-04-26

Released on Rebble as 2.1.

### Fixed

- Fix action bar width handling to be based on platform, not hardcoded. Fixes previews crashing on the Emery platform.
