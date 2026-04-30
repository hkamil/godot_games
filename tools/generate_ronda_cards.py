#!/usr/bin/env python3
"""Generate a lightweight Spanish/Ronda deck for Godot.

Ronda uses the 40-card Spanish deck: four suits, ranks 1-7 and 10-12.
The script intentionally draws original minimal artwork rather than scraping
card images, making the assets safe to regenerate and tune for game UI.
"""

from __future__ import annotations

import json
import math
from dataclasses import dataclass
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont


PROJECT_ROOT = Path(__file__).resolve().parents[1]
OUTPUT_DIR = PROJECT_ROOT / "assets" / "cards" / "ronda"
CARD_WIDTH = 320
CARD_HEIGHT = 480
RANKS = (1, 2, 3, 4, 5, 6, 7, 10, 11, 12)


@dataclass(frozen=True)
class Suit:
    key: str
    english_name: str
    french_name: str
    local_name: str
    symbol: str
    color: tuple[int, int, int]
    accent: tuple[int, int, int]


SUITS = (
    Suit("coin", "Coins", "Deniers", "Oros", "o", (201, 145, 28), (255, 211, 88)),
    Suit("cup", "Cups", "Coupes", "Copas", "U", (185, 58, 72), (255, 141, 141)),
    Suit("sword", "Swords", "Epees", "Espadas", "X", (69, 103, 171), (132, 173, 255)),
    Suit("club", "Clubs", "Batons", "Bastos", "Y", (54, 132, 83), (129, 203, 150)),
)


RANK_NAMES = {
    1: "Ace",
    2: "Two",
    3: "Three",
    4: "Four",
    5: "Five",
    6: "Six",
    7: "Seven",
    10: "Jack",
    11: "Knight",
    12: "King",
}


def font(size: int, bold: bool = False) -> ImageFont.FreeTypeFont | ImageFont.ImageFont:
    """Load a common Linux font with a Pillow fallback."""

    candidates = (
        "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf" if bold else "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
        "/usr/share/fonts/truetype/liberation2/LiberationSans-Bold.ttf" if bold else "/usr/share/fonts/truetype/liberation2/LiberationSans-Regular.ttf",
    )
    for candidate in candidates:
        try:
            return ImageFont.truetype(candidate, size)
        except OSError:
            continue
    return ImageFont.load_default()


FONT_RANK = font(54, bold=True)
FONT_TITLE = font(32, bold=True)
FONT_LABEL = font(20)
FONT_SMALL = font(18, bold=True)


def draw_centered_text(
    draw: ImageDraw.ImageDraw,
    xy: tuple[float, float],
    text: str,
    text_font: ImageFont.ImageFont,
    fill: tuple[int, int, int],
) -> None:
    bbox = draw.textbbox((0, 0), text, font=text_font)
    width = bbox[2] - bbox[0]
    height = bbox[3] - bbox[1]
    draw.text((xy[0] - width / 2, xy[1] - height / 2), text, font=text_font, fill=fill)


def draw_rotated_corner(
    image: Image.Image,
    rank: int,
    suit: Suit,
    top_left: tuple[int, int],
    rotate_180: bool = False,
) -> None:
    corner = Image.new("RGBA", (72, 104), (255, 255, 255, 0))
    draw = ImageDraw.Draw(corner)
    draw_centered_text(draw, (36, 28), str(rank), FONT_SMALL, suit.color)
    draw_centered_text(draw, (36, 66), suit.symbol, FONT_TITLE, suit.color)
    if rotate_180:
        corner = corner.rotate(180)
    image.alpha_composite(corner, top_left)


def draw_coin(draw: ImageDraw.ImageDraw, center: tuple[int, int], radius: int, suit: Suit) -> None:
    x, y = center
    draw.ellipse((x - radius, y - radius, x + radius, y + radius), fill=suit.accent, outline=suit.color, width=6)
    draw.ellipse((x - radius + 12, y - radius + 12, x + radius - 12, y + radius - 12), outline=suit.color, width=3)
    draw_centered_text(draw, center, "o", FONT_TITLE, suit.color)


def draw_cup(draw: ImageDraw.ImageDraw, center: tuple[int, int], size: int, suit: Suit) -> None:
    x, y = center
    w = size
    h = int(size * 1.05)
    bowl = [(x - w // 2, y - h // 2), (x + w // 2, y - h // 2), (x + w // 3, y + h // 7), (x - w // 3, y + h // 7)]
    draw.polygon(bowl, fill=(255, 245, 238), outline=suit.color)
    draw.line((x, y + h // 7, x, y + h // 2), fill=suit.color, width=7)
    draw.line((x - w // 3, y + h // 2, x + w // 3, y + h // 2), fill=suit.color, width=7)
    draw.arc((x - w // 2, y - h // 2 - 8, x + w // 2, y - h // 5), 0, 180, fill=suit.accent, width=5)


def draw_sword(draw: ImageDraw.ImageDraw, center: tuple[int, int], size: int, suit: Suit) -> None:
    x, y = center
    blade_h = int(size * 1.2)
    blade_w = int(size * 0.34)
    blade = [(x, y - blade_h // 2), (x + blade_w // 2, y + blade_h // 5), (x, y + blade_h // 3), (x - blade_w // 2, y + blade_h // 5)]
    draw.polygon(blade, fill=(236, 241, 255), outline=suit.color)
    draw.line((x, y - blade_h // 2 + 10, x, y + blade_h // 3), fill=suit.accent, width=4)
    draw.line((x - size // 2, y + blade_h // 3, x + size // 2, y + blade_h // 3), fill=suit.color, width=8)
    draw.rounded_rectangle((x - 7, y + blade_h // 3, x + 7, y + blade_h // 2), radius=5, fill=suit.color)


def draw_club(draw: ImageDraw.ImageDraw, center: tuple[int, int], size: int, suit: Suit) -> None:
    x, y = center
    stem_h = int(size * 1.1)
    draw.rounded_rectangle((x - 8, y - stem_h // 2, x + 8, y + stem_h // 2), radius=8, fill=suit.color)
    leaf_r = int(size * 0.26)
    for angle in (-35, 0, 35):
        radians = math.radians(angle)
        cx = x + int(math.sin(radians) * size * 0.32)
        cy = y - int(math.cos(radians) * size * 0.28)
        draw.ellipse((cx - leaf_r, cy - leaf_r, cx + leaf_r, cy + leaf_r), fill=suit.accent, outline=suit.color, width=4)
    draw.line((x - size // 3, y + stem_h // 2, x + size // 3, y + stem_h // 2), fill=suit.color, width=7)


def draw_suit_icon(draw: ImageDraw.ImageDraw, suit: Suit, center: tuple[int, int], size: int) -> None:
    if suit.key == "coin":
        draw_coin(draw, center, size // 2, suit)
    elif suit.key == "cup":
        draw_cup(draw, center, size, suit)
    elif suit.key == "sword":
        draw_sword(draw, center, size, suit)
    elif suit.key == "club":
        draw_club(draw, center, size, suit)


def make_card(rank: int, suit: Suit) -> Image.Image:
    image = Image.new("RGBA", (CARD_WIDTH, CARD_HEIGHT), (0, 0, 0, 0))
    draw = ImageDraw.Draw(image)

    # Transparent corners and rounded cards import cleanly into Godot UI.
    draw.rounded_rectangle((8, 8, CARD_WIDTH - 8, CARD_HEIGHT - 8), radius=28, fill=(250, 248, 242), outline=suit.color, width=5)
    draw.rounded_rectangle((24, 24, CARD_WIDTH - 24, CARD_HEIGHT - 24), radius=18, outline=suit.accent, width=2)

    draw_rotated_corner(image, rank, suit, (28, 26))
    draw_rotated_corner(image, rank, suit, (CARD_WIDTH - 100, CARD_HEIGHT - 130), rotate_180=True)

    draw_centered_text(draw, (CARD_WIDTH / 2, 64), str(rank), FONT_RANK, suit.color)
    draw_centered_text(draw, (CARD_WIDTH / 2, 404), suit.english_name.upper(), FONT_LABEL, (74, 69, 63))
    draw_centered_text(draw, (CARD_WIDTH / 2, 432), suit.local_name.upper(), FONT_LABEL, suit.color)

    if rank <= 7:
        icon_positions = pip_positions(rank)
        for cx, cy, scale in icon_positions:
            draw_suit_icon(draw, suit, (cx, cy), int(56 * scale))
    else:
        draw_face_badge(draw, rank, suit)

    return image


def pip_positions(rank: int) -> tuple[tuple[int, int, float], ...]:
    cx = CARD_WIDTH // 2
    left = 116
    right = CARD_WIDTH - 116
    top = 150
    upper = 190
    middle = 240
    lower = 290
    bottom = 330
    layouts = {
        1: ((cx, middle, 1.55),),
        2: ((cx, upper, 1.0), (cx, lower, 1.0)),
        3: ((cx, top, 0.9), (cx, middle, 1.0), (cx, bottom, 0.9)),
        4: ((left, upper, 0.9), (right, upper, 0.9), (left, lower, 0.9), (right, lower, 0.9)),
        5: ((left, upper, 0.82), (right, upper, 0.82), (cx, middle, 0.95), (left, lower, 0.82), (right, lower, 0.82)),
        6: ((left, top, 0.75), (right, top, 0.75), (left, middle, 0.75), (right, middle, 0.75), (left, bottom, 0.75), (right, bottom, 0.75)),
        7: ((left, top, 0.7), (right, top, 0.7), (left, middle, 0.7), (right, middle, 0.7), (left, bottom, 0.7), (right, bottom, 0.7), (cx, 180, 0.78)),
    }
    return layouts[rank]


def draw_face_badge(draw: ImageDraw.ImageDraw, rank: int, suit: Suit) -> None:
    cx = CARD_WIDTH // 2
    cy = 236
    draw.rounded_rectangle((84, 132, CARD_WIDTH - 84, 342), radius=26, fill=(255, 255, 255), outline=suit.color, width=4)
    draw_suit_icon(draw, suit, (cx, 218), 100)
    draw_centered_text(draw, (cx, 300), RANK_NAMES[rank].upper(), FONT_TITLE, suit.color)


def card_metadata(rank: int, suit: Suit) -> dict[str, object]:
    return {
        "id": f"{suit.key}_{rank}",
        "file": f"{suit.key}_{rank}.png",
        "rank": rank,
        "name": RANK_NAMES[rank],
        "suit": {
            "key": suit.key,
            "english": suit.english_name,
            "french": suit.french_name,
            "spanish": suit.local_name,
        },
    }


def main() -> None:
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    cards = []
    for suit in SUITS:
        for rank in RANKS:
            card = make_card(rank, suit)
            filename = OUTPUT_DIR / f"{suit.key}_{rank}.png"
            card.save(filename, optimize=True)
            cards.append(card_metadata(rank, suit))

    metadata = {
        "game": "Ronda",
        "source": "https://fr.wikipedia.org/wiki/Ronda_(jeu_de_cartes)",
        "deck": {
            "total_cards": len(cards),
            "type": "Spanish 40-card deck",
            "ranks": list(RANKS),
            "missing_ranks": [8, 9],
            "suits": [suit.key for suit in SUITS],
        },
        "cards": cards,
    }
    (OUTPUT_DIR / "deck_manifest.json").write_text(json.dumps(metadata, indent=2) + "\n", encoding="utf-8")
    print(f"Generated {len(cards)} cards in {OUTPUT_DIR.relative_to(PROJECT_ROOT)}")


if __name__ == "__main__":
    main()
