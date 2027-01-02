#include <pebble.h>
#include <string.h>

#include "i18n.h"

// Japanese language packs are too big for the original Pebble, so save memory by leaving it out
#if !defined(PBL_PLATFORM_APLITE)
#define SUPPORTS_JAPANESE
#endif

typedef enum {
  LANGUAGE_ENGLISH,
  LANGUAGE_RUSSIAN,
  LANGUAGE_CHINESE_SIMPLIFIED,
  LANGUAGE_CHINESE_TRADITIONAL,
#if defined(SUPPORTS_JAPANESE)
  LANGUAGE_JAPANESE,
#endif
  LANGUAGE_COUNT,
} Language;

#if defined(SUPPORTS_JAPANESE)
#define TRANSLATIONS(en, ru, ja, zh_hans, zh_hant) {en, ru, zh_hans, zh_hant, ja}
#else
#define TRANSLATIONS(en, ru, ja, zh_hans, zh_hant) {en, ru, zh_hans, zh_hant}
#endif

static const char *const STRINGS[STRING_COUNT][LANGUAGE_COUNT] = {
  [STR_ON] = TRANSLATIONS("On", "Вкл", "オン", "开", "開"),
  [STR_OFF] = TRANSLATIONS("Off", "Выкл", "オフ", "关", "關"),
  [STR_SWITCH_CAMERA] = TRANSLATIONS("Switch Camera", "Сменить", "カメラ切替", "切换镜头", "切換鏡頭"),
  [STR_FRONT_OR_BACK] = TRANSLATIONS("Toggle front or back", "Передняя / задняя", "前面 / 背面", "前置 / 后置", "前置 / 後置"),
  [STR_PREVIEW] = TRANSLATIONS("Preview", "Предпросмотр", "プレビュー", "预览", "預覽"),
  [STR_TIMER] = TRANSLATIONS("Timer", "Таймер", "タイマー", "定时器", "計時器"),
  [STR_SECONDS_SUFFIX] = TRANSLATIONS("s", " с", "秒", "秒", "秒"),
  [STR_TIMER_VIBRATION] = TRANSLATIONS("Timer Vibration", "Вибрация", "バイブ", "定时振动", "計時震動"),
  [STR_COLOR_MODE] = TRANSLATIONS("Color Mode", "Цвет", "表示色", "色彩模式", "色彩模式"),
  [STR_COLOR_4BIT] = TRANSLATIONS("Color (4bit)", "Цвет (4 бит)", "カラー (4bit)", "彩色 (4bit)", "彩色 (4bit)"),
  [STR_BLACK_AND_WHITE_1BIT] = TRANSLATIONS("B&W (1bit)", "Ч/Б (1 бит)", "白黒 (1bit)", "黑白 (1bit)", "黑白 (1bit)"),
  [STR_DITHER_SETTING] = TRANSLATIONS("Dither Setting", "Сглаживание", "ディザ設定", "抖动设置", "混色設定"),
  [STR_FLOYD_STEINBERG] = TRANSLATIONS("Floyd-Steinberg", "Флойд-Стейнберг", "Floyd-Steinberg", "弗洛伊德", "佛洛伊德"),
  [STR_BAYER_2X2] = TRANSLATIONS("Bayer 2x2", "Байер 2x2", "Bayer 2x2", "拜耳 2x2", "拜耳 2x2"),
  [STR_BAYER_4X4] = TRANSLATIONS("Bayer 4x4", "Байер 4x4", "Bayer 4x4", "拜耳 4x4", "拜耳 4x4"),
  [STR_BAYER_8X8] = TRANSLATIONS("Bayer 8x8", "Байер 8x8", "Bayer 8x8", "拜耳 8x8", "拜耳 8x8"),
  [STR_ATKINSON] = TRANSLATIONS("Atkinson", "Аткинсон", "Atkinson", "阿特金森", "阿特金森"),
  [STR_PREVIEW_OFF] = TRANSLATIONS("Preview\n\nOff", "Превью\n\nВыкл", "プレビュー\n\nオフ", "预览\n\n关闭", "預覽\n\n關閉"),
  [STR_WAITING_FOR_PREVIEW] = TRANSLATIONS("Waiting for preview...", "Ждём превью...", "プレビュー\n待機中...", "等待预览...", "等待預覽..."),
  [STR_WAITING_APP_OPEN] = TRANSLATIONS("Waiting...\nApp open?", "Ждём...\nПриложение\nзапущено?", "待機中...\nアプリは\n起動中?", "等待中...\n应用\n已打开?", "等待中...\n應用程式\n已開啟?"),
};

static Language s_language = LANGUAGE_ENGLISH;

static bool prv_has_prefix(const char *locale, const char *prefix) {
  return strncmp(locale, prefix, strlen(prefix)) == 0;
}

static Language prv_language_for_locale(const char *locale) {
  if (prv_has_prefix(locale, "ru")) {
    return LANGUAGE_RUSSIAN;
  }
  if (prv_has_prefix(locale, "zh_TW") || prv_has_prefix(locale, "zh_HK") || prv_has_prefix(locale, "zh_Hant")) {
    return LANGUAGE_CHINESE_TRADITIONAL;
  }
  if (prv_has_prefix(locale, "zh")) {
    return LANGUAGE_CHINESE_SIMPLIFIED;
  }
#if defined(SUPPORTS_JAPANESE)
  if (prv_has_prefix(locale, "ja")) {
    return LANGUAGE_JAPANESE;
  }
#endif
  return LANGUAGE_ENGLISH;
}

void i18n_init(void) {
  const char *locale = i18n_get_system_locale();
  if (locale) {
    s_language = prv_language_for_locale(locale);
  }
}

bool i18n_is_english(void) {
  return s_language == LANGUAGE_ENGLISH;
}

const char *i18n_get(StringId id) {
  return STRINGS[id][s_language];
}
