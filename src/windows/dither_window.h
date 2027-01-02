#pragma once

#include <pebble.h>

// Push the dithering window onto the stack
void dither_window_push();

// Localized display name for a dithering algorithm
const char *dither_setting_name(uint8_t algorithm);
