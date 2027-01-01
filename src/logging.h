#pragma once

#include <pebble.h>

#ifdef PBL_PLATFORM_APLITE
// Log calls and their strings use about 6.5KB, too much for aplite's 24KB of app memory.
// "if (0)" keeps the arguments type-checked while letting the compiler drop the call.
#undef APP_LOG
#define APP_LOG(level, fmt, args...) \
  do { if (0) app_log(level, __FILE_NAME__, __LINE__, fmt, ## args); } while (0)
#endif
