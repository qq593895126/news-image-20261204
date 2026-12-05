#!/usr/bin/env python3
"""Render the Dec 4, 2026 world-news summary image (1024x1024)."""
import os
from PIL import Image, ImageDraw, ImageFont

W = H = 1024
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "assets", "entry.png")

BG = (13, 20, 36)          # deep navy
PANEL = (24, 33, 56)       # card navy
ACCENT = (255, 196, 0)     # gold
RED = (255, 84, 84)
WHITE = (245, 246, 248)
MUTED = (168, 178, 198)
CHIP_COLORS = [(255, 84, 84), (255, 176, 32), (64, 170, 255), (120, 220, 130), (196, 130, 255), (255, 130, 190)]


def font(name, size):
    for p in (
        f"/usr/share/fonts/truetype/noto/{name}",
        f"/usr/share/fonts/truetype/dejavu/{name}",
    ):
        if os.path.exists(p):
            return ImageFont.truetype(p, size)
    return ImageFont.load_default(size)


F_TITLE = font("NotoSans-Bold.ttf", 74)
F_DATE = font("NotoSans-Bold.ttf", 34)
F_TAG = font("NotoSans-Bold.ttf", 30)
F_HEAD = font("NotoSans-Bold.ttf", 33)
F_BODY = font("NotoSans-Regular.ttf", 27)
F_FOOT = font("NotoSans-Regular.ttf", 24)

STORIES = [
    ("SAROV BLAST",
     "Blast kills 5 at Russia's nuclear arms centre",
     "No radiation leak, officials say"),
    ("HOUTHI STRIKE",
     "Houthis hit Saudi base, killing Syrian navy chief",
     "Three other Syrian officers also killed"),
    ("FAKE TRANSCRIPT",
     "Kremlin's fake Burnham-Macron call transcript",
     "London and Paris denounce it as a forgery"),
    ("KIM RETURNS",
     "Kim Jong-un wraps up China state visit",
     "North Korean leader heads home to Pyongyang"),
    ("GONZALEZ RETURNS",
     "Venezuela's Gonzalez returns from exile",
     "Opposition leader back after disputed election"),
    ("EU ARMS UKRAINE",
     "EU releases 1.8bn euros for Ukraine defence",
     "New funding to bolster air defences"),
]

img = Image.new("RGB", (W, H), BG)
d = ImageDraw.Draw(img)

# gold top rule
d.rectangle([0, 0, W, 10], fill=ACCENT)
# header
d.text((56, 44), "WORLD NEWS", font=F_TITLE, fill=WHITE)
d.text((56, 128), "FRIDAY  \u2022  4 DECEMBER 2026", font=F_DATE, fill=ACCENT)
d.line([56, 182, W - 56, 182], fill=(60, 72, 100), width=3)

# story rows
y = 206
ROW_H = 118
GAP = 10
for i, (tag, head, body) in enumerate(STORIES):
    d.rounded_rectangle([48, y, W - 48, y + ROW_H], radius=18, fill=PANEL)
    # number chip
    d.ellipse([72, y + 32, 132, y + 92], fill=CHIP_COLORS[i])
    num = str(i + 1)
    nb = d.textbbox((0, 0), num, font=F_TAG)
    d.text((102 - (nb[2] - nb[0]) / 2, y + 62 - (nb[3] - nb[1]) / 2 - 4),
           num, font=F_TAG, fill=(13, 20, 36))
    d.text((156, y + 12), tag, font=F_TAG, fill=ACCENT)
    d.text((156, y + 46), head, font=F_HEAD, fill=WHITE)
    d.text((156, y + 84), body, font=F_BODY, fill=MUTED)
    y += ROW_H + GAP

# footer
d.line([56, y + 2, W - 56, y + 2], fill=(60, 72, 100), width=2)
d.text((56, y + 14), "Sources: AP, Just Security, SCMP, Open Chronicle  \u2022  4 Dec 2026",
       font=F_FOOT, fill=MUTED)

img.save(OUT, format="PNG", optimize=True)
print("saved", OUT, img.size, os.path.getsize(OUT), "bytes")
