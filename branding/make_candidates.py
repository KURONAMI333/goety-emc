#!/usr/bin/env python3
"""Build the EMC for Goety icon candidates from a Goety item texture + sage stone.

Icon candidates: a Goety item texture (ectoplasm, extracted from the host jar
goety-3.2.2.jar), NEAREST upscaled to 512, with the sage stone NEAREST overlaid
at 0.6-0.72 of the width. Variants differ only in stone size and frame.
Nothing here is shipped in the jar.

    python3 branding/make_candidates.py
"""
from pathlib import Path

from PIL import Image, ImageDraw

BRANDING = Path(__file__).resolve().parent
MOD = BRANDING.parent
DEV = MOD.parent
HOST = BRANDING / "_src/host-ectoplasm-16.png"  # assets/goety/textures/item/ectoplasm.png from goety-3.2.2.jar
# The real 16x16 ProjectE texture (assets/projecte/textures/item/philosophers_stone.png
# from ProjectE-1.21.1-PE1.1.0.jar).
STONE = DEV / "mod-073-undergarden-emc/branding/_assets/philosophers_stone_16.png"
OUT = BRANDING
SIZE = 512

GOLD = (232, 163, 61, 255)
GOLD_DARK = (150, 92, 24, 255)
NAVY = (26, 30, 52, 255)


def base() -> Image.Image:
    im = Image.open(HOST).convert("RGBA")
    return im.resize((SIZE, SIZE), Image.NEAREST)


def ring(draw, inset, width, outer, inner=None, radius=8):
    box = [inset, inset, SIZE - 1 - inset, SIZE - 1 - inset]
    draw.rounded_rectangle(box, radius=radius, outline=outer, width=width)
    if inner is not None:
        box = [inset + width, inset + width, SIZE - 1 - inset - width, SIZE - 1 - inset - width]
        draw.rounded_rectangle(box, radius=max(2, radius - 2), outline=inner, width=2)


def stone(im, factor):
    s = Image.open(STONE).convert("RGBA")
    s = s.resize((s.width * factor, s.height * factor), Image.NEAREST)
    im.alpha_composite(s, ((SIZE - s.width) // 2, (SIZE - s.height) // 2))


def candidate(factor, frame):
    im = base()
    stone(im, factor)
    d = ImageDraw.Draw(im)
    if frame == "calm":        # A/B: two rings, quiet
        ring(d, 10, 8, GOLD, GOLD_DARK)
    elif frame == "thick":     # C: heavy triple ring
        ring(d, 6, 16, GOLD_DARK)
        ring(d, 26, 8, GOLD, GOLD_DARK)
    elif frame == "edge":      # D: no ring, just a dark edge
        ring(d, 2, 5, NAVY)
    return im


CANDS = [
    ("A", candidate(17, "calm")),  # stone 272px = 0.53 of 512 (slightly under 0.6-0.72 band)
    ("B", candidate(20, "calm")),  # 320px = 0.625
    ("C", candidate(20, "thick")), # 0.625 heavy ring
    ("D", candidate(20, "edge")),  # 0.625 dark edge only
]

for name, im in CANDS:
    p = f"{OUT}/goety_emc_icon_{name}_512.png"
    im.save(p)
    print("wrote", p, im.size)

sheet = Image.new("RGBA", (SIZE * 2 + 24, SIZE * 2 + 24 + 28), (0, 0, 0, 0))
dd = ImageDraw.Draw(sheet)
for i, (name, im) in enumerate(CANDS):
    x = 8 + (i % 2) * (SIZE + 8)
    y = 28 + (i // 2) * (SIZE + 8)
    sheet.alpha_composite(im, (x, y))
    dd.text((x + 6, y - 20), f"{name}", fill=(255, 255, 255, 255))
p = f"{OUT}/goety_emc_icon_sheet.png"
sheet.save(p)
print("wrote", p, sheet.size)
