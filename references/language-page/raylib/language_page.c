#include "language_page.h"

void language_page_draw(Texture2D page)
{
    if (!page.id) return;
    DrawTexturePro(page,
                   (Rectangle){0, 0, (float)page.width, (float)page.height},
                   (Rectangle){0, 0, 480, 480},
                   (Vector2){0, 0}, 0, WHITE);
}

int language_page_hit(int x, int y)
{
    if (x >= LANGUAGE_PAGE_EN_X && x < LANGUAGE_PAGE_EN_X + LANGUAGE_PAGE_CARD_W &&
            y >= LANGUAGE_PAGE_EN_Y && y < LANGUAGE_PAGE_EN_Y + LANGUAGE_PAGE_CARD_H)
        return 1;
    if (x >= LANGUAGE_PAGE_ZH_X && x < LANGUAGE_PAGE_ZH_X + LANGUAGE_PAGE_CARD_W &&
            y >= LANGUAGE_PAGE_ZH_Y && y < LANGUAGE_PAGE_ZH_Y + LANGUAGE_PAGE_CARD_H)
        return 2;
    return 0;
}
