#pragma once

#include <stdbool.h>

void i18n_init(void);
bool i18n_is_ru(void);
const char *i18n_tr(const char *en, const char *ru);
