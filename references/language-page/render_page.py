#!/usr/bin/env python3
"""Build the factory first-run language page used by this skill.

Source is the factory welcome_page, without the two footer lines
("Change later in Settings." / "之后可在「设置」里更改。").
The settings language page (back button, stacked cards, Vibe Mode note)
is not this page and must not be regenerated.
"""

import json
import shutil
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parent
SKILL_REF = ROOT.parent
FACTORY_UI = Path(
    r"C:\Users\lifangze\Desktop\hellomosaico\mosaico-factory-test-main"
    r"\components\app_factory\ui"
)
DROP_TEXT = {"Change later in Settings.", "之后可在「设置」里更改。"}

SCREEN = 480
BG = (11, 11, 11, 255)
DARK = (36, 36, 36, 255)
TITLE = (243, 243, 243, 255)
SUB = (180, 180, 180, 255)

# Dropping the two footer lines leaves the factory Y values top-heavy.
# Keep the original sizes; center the remaining block and open the gaps a little.
HERO_Y = 72
TITLE_Y = 212
SUB_Y = 260
BTN_Y = 320
HERO_SIZE = 120
TITLE_H = 40
BTN_W = 210
BTN_H = 88
BTN_LEFT_X = 24
BTN_RIGHT_X = 246


def welcome_widgets():
    data = json.loads((FACTORY_UI / "main.json").read_text(encoding="utf-8"))
    objects = data["objects"]
    start = next(i for i, item in enumerate(objects) if item.get("name") == "welcome_page")
    end = next(i for i, item in enumerate(objects) if i > start and item.get("name") == "sleep_page")
    page = json.loads(json.dumps(objects[start:end]))
    page = [item for item in page if item.get("text") not in DROP_TEXT]
    for item in page:
        parent = item.get("parent", -1)
        if isinstance(parent, int) and parent >= start:
            item["parent"] = parent - start
        if item.get("name") == "welcome_page":
            item["hidden"] = False
            item.pop("bind", None)
            item.pop("bind_target", None)
        if item.get("type") == "image" and "hero_vibe-120" in str(item.get("image", "")):
            item["y"] = HERO_Y
        elif item.get("text") == "Choose Your Language":
            item["y"] = TITLE_Y
        elif item.get("text") == "选择语言":
            item["y"] = SUB_Y
        elif item.get("type") == "button":
            item["y"] = BTN_Y
    return page


def draw_center(draw, text, font, box, fill):
    bbox = draw.textbbox((0, 0), text, font=font)
    width = bbox[2] - bbox[0]
    height = bbox[3] - bbox[1]
    x = box[0] + (box[2] - width) / 2 - bbox[0]
    y = box[1] + (box[3] - height) / 2 - bbox[1]
    draw.text((x, y), text, font=font, fill=fill)


def render():
    bold = ImageFont.truetype(str(ROOT / "fonts" / "FactoryUI-Bold.otf"), 28)
    regular_title = ImageFont.truetype(str(ROOT / "fonts" / "FactoryUI-Regular.otf"), 28)
    regular = ImageFont.truetype(str(ROOT / "fonts" / "FactoryUI-Regular.otf"), 24)
    image = Image.new("RGBA", (SCREEN, SCREEN), BG)
    hero = Image.open(ROOT / "assets" / "hero_vibe-120.png").convert("RGBA")
    image.alpha_composite(hero, (180, HERO_Y))
    draw = ImageDraw.Draw(image)
    draw_center(draw, "Choose Your Language", bold, (24, TITLE_Y, 432, TITLE_H), TITLE)
    draw_center(draw, "选择语言", regular_title, (24, SUB_Y, 432, TITLE_H), SUB)
    draw.rounded_rectangle(
        (BTN_LEFT_X, BTN_Y, BTN_LEFT_X + BTN_W, BTN_Y + BTN_H), radius=20, fill=DARK
    )
    draw.rounded_rectangle(
        (BTN_RIGHT_X, BTN_Y, BTN_RIGHT_X + BTN_W, BTN_Y + BTN_H), radius=20, fill=DARK
    )
    draw_center(draw, "English", regular, (BTN_LEFT_X + 8, BTN_Y, 194, BTN_H), TITLE)
    draw_center(draw, "简体中文", regular, (BTN_RIGHT_X + 8, BTN_Y, 194, BTN_H), TITLE)
    return image


def copy_sources():
    fonts = ROOT / "fonts"
    assets = ROOT / "assets"
    fonts.mkdir(parents=True, exist_ok=True)
    assets.mkdir(parents=True, exist_ok=True)
    for name in (
        "FactoryUI-Bold.otf",
        "FactoryUI-Regular.otf",
        "OFL-FactoryUI-Bold.txt",
        "OFL-FactoryUI-Regular.txt",
    ):
        shutil.copyfile(FACTORY_UI / "fonts" / name, fonts / name)
    shutil.copyfile(FACTORY_UI / "assets" / "hero_vibe-120.png", assets / "hero_vibe-120.png")


def main():
    copy_sources()
    widgets = welcome_widgets()
    text = json.dumps(widgets, ensure_ascii=False, indent=2) + "\n"
    (ROOT / "gsp").mkdir(parents=True, exist_ok=True)
    (ROOT / "gsp" / "language_page.json").write_text(text, encoding="utf-8")
    (SKILL_REF / "language_page.json").write_text(text, encoding="utf-8")
    out = ROOT / "raylib" / "assets_src"
    out.mkdir(parents=True, exist_ok=True)
    for stale in out.glob("language-*"):
        stale.unlink()
    render().save(out / "language-welcome.png")
    (out / "language-welcome-atlas.json").write_text(
        json.dumps(
            {
                "image": "language-welcome.png",
                "columns": 1,
                "rows": 1,
                "output_cell": 480,
                "alpha_mode": "opaque",
                "frames": [{"name": "language-welcome"}],
            },
            indent=2,
        )
        + "\n",
        encoding="utf-8",
    )


if __name__ == "__main__":
    main()
