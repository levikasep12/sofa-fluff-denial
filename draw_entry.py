#!/usr/bin/env python3
"""Draw the sofa-fluff denial entry: a golden retriever sitting proudly
amid exploded sofa-cushion fluff, pretending nothing happened.

Flat editorial-cartoon style, drawn with PIL shapes and a fixed seed so
the bundled entry.png is reproducible byte for byte.
"""

import math
import random
from pathlib import Path

from PIL import Image, ImageDraw

W = H = 1024
rng = random.Random(20261216)

WALL = (250, 238, 214)
WALL_DARK = (243, 224, 188)
FLOOR = (196, 141, 96)
FLOOR_DARK = (176, 122, 80)
SOFA = (38, 128, 140)
SOFA_DARK = (28, 102, 113)
SOFA_LIGHT = (58, 152, 164)
FLUFF = (255, 252, 245)
FLUFF_SHADE = (232, 226, 210)
GOLD = (232, 168, 76)
GOLD_DARK = (198, 132, 52)
CREAM = (250, 226, 178)
INK = (62, 44, 32)
PINK = (232, 130, 130)

img = Image.new("RGB", (W, H), WALL)
d = ImageDraw.Draw(img, "RGBA")


def ellipse(box, fill, outline=None, width=1):
    d.ellipse(box, fill=fill, outline=outline, width=width)


def fluff_cloud(cx, cy, r, shade=True):
    """One puff of cushion stuffing: overlapping white circles."""
    for dx, dy, rr in [(0, 0, r), (-r * 0.7, r * 0.25, r * 0.7),
                       (r * 0.7, r * 0.25, r * 0.72), (-r * 0.35, -r * 0.45, r * 0.62),
                       (r * 0.4, -r * 0.4, r * 0.6)]:
        ellipse([cx + dx - rr, cy + dy - rr, cx + dx + rr, cy + dy + rr], FLUFF)
    if shade:
        d.arc([cx - r * 0.8, cy - r * 0.2, cx + r * 0.8, cy + r * 0.9],
              start=20, end=160, fill=FLUFF_SHADE, width=max(3, int(r * 0.12)))


# --- room ---
d.rectangle([0, 700, W, H], fill=FLOOR)
for i in range(6):
    y = 700 + i * 56
    d.line([0, y, W, y], fill=FLOOR_DARK, width=4)
d.rectangle([0, 688, W, 702], fill=WALL_DARK)
# picture frame, slightly crooked
d.polygon([(96, 84), (330, 66), (344, 252), (110, 270)], fill=(255, 255, 255), outline=INK, width=8)
d.polygon([(126, 112), (304, 98), (314, 228), (138, 242)], fill=(168, 216, 234))
ellipse([238, 118, 292, 172], (255, 205, 84))
d.polygon([(138, 242), (214, 160), (268, 242)], fill=(110, 178, 120))
# rug
ellipse([120, 790, 904, 1006], (214, 96, 96))
ellipse([170, 818, 854, 982], (226, 122, 116))
ellipse([228, 844, 796, 958], (214, 96, 96))

# --- sofa (behind the dog), one cushion exploded ---
# backrest
d.rounded_rectangle([150, 330, 874, 640], radius=70, fill=SOFA, outline=SOFA_DARK, width=10)
d.rounded_rectangle([196, 372, 500, 590], radius=46, fill=SOFA_LIGHT, outline=SOFA_DARK, width=7)
# right cushion: torn open, stuffing bursting out
d.rounded_rectangle([524, 372, 828, 590], radius=46, fill=SOFA_DARK, outline=SOFA_DARK, width=7)
d.polygon([(560, 420), (640, 380), (700, 450), (790, 400), (800, 540),
           (700, 580), (620, 520), (545, 565)], fill=(20, 74, 84))
for cx, cy, r in [(640, 430, 66), (730, 470, 78), (610, 520, 54), (770, 545, 48), (685, 385, 44)]:
    fluff_cloud(cx, cy, r)
# seat cushions + base
d.rounded_rectangle([180, 590, 512, 700], radius=40, fill=SOFA_LIGHT, outline=SOFA_DARK, width=7)
d.rounded_rectangle([512, 590, 844, 700], radius=40, fill=SOFA, outline=SOFA_DARK, width=7)
# arms
d.rounded_rectangle([104, 470, 226, 740], radius=56, fill=SOFA, outline=SOFA_DARK, width=10)
d.rounded_rectangle([798, 470, 920, 740], radius=56, fill=SOFA, outline=SOFA_DARK, width=10)
# legs
for x in (196, 788):
    d.polygon([(x, 730), (x + 44, 730), (x + 34, 800), (x + 8, 800)], fill=INK)
# torn fabric flap hanging from the burst cushion
d.polygon([(700, 560), (790, 545), (760, 660), (700, 640)], fill=SOFA_LIGHT, outline=SOFA_DARK, width=6)

# --- fluff everywhere (airborne + floor piles) ---
for _ in range(46):
    cx, cy = rng.uniform(60, 964), rng.uniform(120, 880)
    if 380 < cx < 660 and 300 < cy < 760:
        continue  # keep the dog clear
    fluff_cloud(cx, cy, rng.uniform(14, 34), shade=False)
for cx, cy, r in [(240, 880, 64), (800, 872, 72), (150, 790, 44), (884, 776, 50),
                  (420, 934, 56), (640, 940, 60), (300, 742, 40), (730, 736, 42)]:
    fluff_cloud(cx, cy, r)

# --- the golden retriever, sitting proudly, innocent ---
cx = 512
# tail sweeping the fluff, wagging
d.polygon([(cx + 118, 800), (cx + 300, 742), (cx + 318, 790), (cx + 150, 856)],
          fill=GOLD, outline=GOLD_DARK, width=7)
ellipse([cx + 268, 728, cx + 340, 800], CREAM)
# haunches
ellipse([cx - 196, 690, cx - 30, 900], GOLD, outline=GOLD_DARK, width=8)
ellipse([cx + 30, 690, cx + 196, 900], GOLD, outline=GOLD_DARK, width=8)
# body
ellipse([cx - 150, 520, cx + 150, 900], GOLD, outline=GOLD_DARK, width=8)
ellipse([cx - 92, 590, cx + 92, 890], CREAM)
# front legs, planted neatly
for dx in (-96, 34):
    d.rounded_rectangle([cx + dx, 700, cx + dx + 62, 902], radius=30,
                        fill=GOLD, outline=GOLD_DARK, width=7)
    ellipse([cx + dx - 8, 868, cx + dx + 78, 916], CREAM, outline=GOLD_DARK, width=6)
    for t in (-14, 14):
        d.line([cx + dx + 35 + t, 884, cx + dx + 35 + t, 904], fill=GOLD_DARK, width=5)
# ears
d.polygon([(cx - 128, 330), (cx - 196, 470), (cx - 168, 580), (cx - 92, 520), (cx - 84, 380)],
          fill=GOLD_DARK, outline=INK, width=6)
d.polygon([(cx + 128, 330), (cx + 196, 470), (cx + 168, 580), (cx + 92, 520), (cx + 84, 380)],
          fill=GOLD_DARK, outline=INK, width=6)
# head, chin up
ellipse([cx - 142, 286, cx + 142, 570], GOLD, outline=GOLD_DARK, width=8)
ellipse([cx - 86, 420, cx + 86, 566], CREAM)
# nose + proud closed smile
ellipse([cx - 36, 442, cx + 36, 496], INK)
ellipse([cx - 22, 450, cx + 2, 468], (255, 255, 255, 170))
d.line([cx, 496, cx, 516], fill=INK, width=6)
d.arc([cx - 52, 492, cx, 540], start=10, end=110, fill=INK, width=7)
d.arc([cx, 492, cx + 52, 540], start=70, end=170, fill=INK, width=7)
# eyes: side-eye glance away from the wreckage, brows raised in innocence
for dx in (-72, 72):
    ellipse([cx + dx - 30, 372, cx + dx + 30, 432], (255, 255, 255), outline=INK, width=5)
    ellipse([cx + dx - 26, 388, cx + dx + 2, 420], INK)  # pupils look left, away
    ellipse([cx + dx - 20, 392, cx + dx - 8, 404], (255, 255, 255))
    d.arc([cx + dx - 36, 330, cx + dx + 36, 386], start=200, end=340, fill=INK, width=8)
# blush
ellipse([cx - 128, 452, cx - 66, 492], PINK + (120,))
ellipse([cx + 66, 452, cx + 128, 492], PINK + (120,))
# a halo of pure innocence, tilted slightly askew
d.ellipse([cx - 96, 196, cx + 96, 252], outline=(245, 190, 60), width=16)
d.ellipse([cx - 96, 196, cx + 96, 252], outline=(255, 220, 110), width=6)
# one incriminating puff of fluff on his head + one on his nose
fluff_cloud(cx + 44, 282, 40)
fluff_cloud(cx - 58, 470, 20, shade=False)
# a few feathers drifting near him
for x, y, a in [(300, 330, 20), (724, 300, -30), (760, 640, 40), (262, 610, -15)]:
    pts = []
    for t in range(13):
        ang = math.radians(a) + t / 12 * math.pi
        pts.append((x + 44 * math.cos(ang) * (1 - t / 16), y + 16 * math.sin(ang) - t * 1.6))
    d.line(pts, fill=FLUFF_SHADE, width=6)

out = Path(__file__).resolve().parent / "entry.png"
out.parent.mkdir(parents=True, exist_ok=True)
img.save(out, "PNG", optimize=True)
print(out, out.stat().st_size)
