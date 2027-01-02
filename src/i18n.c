#include <pebble.h>
#include <string.h>

#include "i18n.h"

typedef enum {
  LANGUAGE_ENGLISH,
  LANGUAGE_RUSSIAN,
  LANGUAGE_JAPANESE,
} Language;

static Language s_language = LANGUAGE_ENGLISH;

static bool prv_locale_matches(const char *locale, const char *language_code) {
  return strncmp(locale, language_code, 2) == 0 &&
         (locale[2] == '\0' || locale[2] == '_' || locale[2] == '-');
}

void i18n_init(void) {
  const char *locale = i18n_get_system_locale();
  if (!locale) {
    return;
  }

  if (prv_locale_matches(locale, "ru")) {
    s_language = LANGUAGE_RUSSIAN;
  } else if (prv_locale_matches(locale, "ja")) {
    s_language = LANGUAGE_JAPANESE;
  }
}

bool i18n_is_english(void) {
  return s_language == LANGUAGE_ENGLISH;
}

const char *i18n_select(const char *en, const char *ru, const char *ja) {
  switch (s_language) {
    case LANGUAGE_RUSSIAN:
      return ru;
    case LANGUAGE_JAPANESE:
      return ja;
    default:
      return en;
  }
}
