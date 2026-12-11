#pragma once

#include "raylib_lite_raylib.h"

/* Factory first-run language page. English is the left card, 简体中文 the right. */

#define LANGUAGE_PAGE_EN_X 24
#define LANGUAGE_PAGE_EN_Y 320
#define LANGUAGE_PAGE_ZH_X 246
#define LANGUAGE_PAGE_ZH_Y 320
#define LANGUAGE_PAGE_CARD_W 210
#define LANGUAGE_PAGE_CARD_H 88

void language_page_draw(Texture2D page);
int language_page_hit(int x, int y);
