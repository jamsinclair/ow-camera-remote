#pragma once

#include <stdbool.h>

void i18n_init(void);
bool i18n_is_english(void);
const char *i18n_select(const char *en, const char *ru, const char *ja);

#if defined(PBL_PLATFORM_APLITE)
// Japanese language packs are too big for the original Pebble, so save memory by leaving it out
#define i18n_tr(en, ru, ja) i18n_select(en, ru, en)
#else
#define i18n_tr(en, ru, ja) i18n_select(en, ru, ja)
#endif
