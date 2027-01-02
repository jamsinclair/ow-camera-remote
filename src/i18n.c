#include <pebble.h>
#include <string.h>

#include "i18n.h"

static bool s_is_ru = false;

void i18n_init(void) {
  const char *locale = i18n_get_system_locale();
  s_is_ru = locale != NULL && strncmp(locale, "ru", 2) == 0 &&
            (locale[2] == '\0' || locale[2] == '_' || locale[2] == '-');
}

bool i18n_is_ru(void) {
  return s_is_ru;
}

const char *i18n_tr(const char *en, const char *ru) {
  return s_is_ru ? ru : en;
}
