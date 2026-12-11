#!/usr/bin/env python3
"""Draw the 3 A.M. fridge scene for make.fun row 922.

Flat-color Pillow vector art, 1024x1024, no external images.
The gag: the food is awake at 3 a.m. — a pickle jar runs a poker game
on the middle shelf while the milk carton stands guard with a flashlight.
"""
from PIL import Image, ImageDraw, ImageFont

W = H = 1024
img = Image.new("RGB", (W, H), (6, 12, 28))
d = ImageDraw.Draw(img, "RGBA")

# ---------- palette ----------
NAVY = (6, 12, 28)
STEEL = (16, 34, 64)
CAVITY = (28, 58, 102)
CAVITY2 = (36, 72, 122)
SHELF = (148, 178, 214)
SHELF_EDGE = (110, 140, 180)
GLOW = (255, 214, 120)
CREAM = (250, 244, 224)
PICKLE = (96, 160, 60)
PICKLE_DARK = (62, 110, 38)
MILK = (244, 246, 250)
CAKE = (238, 170, 190)
CAKE_DARK = (180, 90, 110)
CHOC = (90, 58, 40)

# ---------- fridge body ----------
d.rounded_rectangle([62, 40, 962, 984], radius=42, fill=STEEL, outline=(70, 100, 140), width=6)
# inner cavity
d.rounded_rectangle([110, 88, 914, 936], radius=26, fill=CAVITY)
d.rounded_rectangle([110, 88, 914, 300], radius=26, fill=CAVITY2)
d.rectangle([110, 260, 914, 300], fill=CAVITY2)
# door handle on the right edge
d.rounded_rectangle([922, 300, 952, 700], radius=14, fill=(60, 88, 128), outline=(120, 150, 190), width=3)

# ---------- light bulb glow (top centre) ----------
for r, a in [(280, 22), (210, 38), (150, 62)]:
    d.ellipse([512 - r, 150 - r, 512 + r, 150 + r], fill=(255, 214, 120, a))
d.ellipse([486, 96, 538, 150], fill=GLOW, outline=(200, 150, 60), width=3)
d.rectangle([498, 148, 526, 168], fill=(120, 120, 120))
# light rays
for x0, y0, x1, y1 in [(512, 60, 512, 20), (430, 80, 400, 48), (594, 80, 624, 48)]:
    d.line([x0, y0, x1, y1], fill=(255, 220, 130, 160), width=6)

# ---------- wall clock: 3:00 AM ----------
d.ellipse([700, 130, 850, 280], fill=CREAM, outline=(40, 60, 100), width=6)
d.ellipse([762, 192, 788, 218], fill=(40, 60, 100))
d.line([775, 205, 775, 160], fill=(40, 60, 100), width=5)   # to 12
d.line([775, 205, 812, 205], fill=(40, 60, 100), width=5)   # to 3
try:
    f_clock = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 34)
except OSError:
    f_clock = ImageFont.load_default()
d.text((775, 292), "3:00 AM", font=f_clock, fill=CREAM, anchor="mt")

# ---------- shelves ----------
for y in (380, 620):
    d.rectangle([130, y, 894, y + 22], fill=SHELF)
    d.rectangle([130, y + 22, 894, y + 28], fill=SHELF_EDGE)

# ---------- top shelf: cake with one slice missing + leftovers ----------
# cake plate
d.ellipse([200, 330, 420, 372], fill=(210, 220, 235))
# cake body (circle with a small wedge cut out = missing slice)
d.pieslice([220, 210, 400, 360], start=15, end=345, fill=CAKE)
d.pieslice([220, 210, 400, 360], start=15, end=345, fill=None, outline=CAKE_DARK, width=4)
# wedge gap: show the plate through the missing slice
d.polygon([(310, 285), (400, 258), (404, 306)], fill=(210, 220, 235))
# cherry on top
d.ellipse([296, 196, 324, 224], fill=(200, 30, 50))
# leftover containers holding a hushed meeting (right of cake)
for i, x in enumerate((430, 520, 610)):
    d.rounded_rectangle([x, 300, x + 76, 372], radius=10, fill=(120 + i * 20, 150, 190),
                        outline=(60, 90, 130), width=3)
    d.rectangle([x - 4, 292, x + 80, 306], fill=(200, 215, 235))
# tiny agenda paper between containers
d.polygon([(560, 340), (600, 340), (592, 372), (552, 372)], fill=CREAM, outline=(150, 150, 150))
d.line([606, 350, 634, 350], fill=(80, 80, 80), width=2)
d.line([604, 358, 630, 358], fill=(80, 80, 80), width=2)

# ---------- middle shelf: pickle-jar poker game ----------
# table (small round table top)
d.ellipse([300, 560, 640, 612], fill=(120, 84, 50))
# pickle jar (dealer, centre)
d.rounded_rectangle([430, 420, 540, 556], radius=18, fill=(190, 220, 180), outline=PICKLE_DARK, width=5)
d.rectangle([438, 400, 532, 424], fill=(180, 180, 180), outline=(120, 120, 120), width=3)
# pickles inside
for (px, py) in [(455, 470), (485, 500), (505, 460)]:
    d.ellipse([px, py, px + 26, py + 60], fill=PICKLE, outline=PICKLE_DARK, width=3)
# jar face: eyes + grin
d.ellipse([462, 440, 476, 454], fill=(20, 30, 20))
d.ellipse([494, 440, 508, 454], fill=(20, 30, 20))
d.arc([462, 452, 508, 482], start=20, end=160, fill=(20, 30, 20), width=4)
# playing cards fanned on the table
for i, ang in enumerate((-18, -6, 6, 18)):
    cx, cy = 380 + i * 0, 520
    d.rounded_rectangle([330 + i * 26, 500, 372 + i * 26, 556], radius=6,
                        fill=CREAM, outline=(120, 120, 120), width=2)
    d.text((351 + i * 26, 512), "A", font=f_clock, fill=(200, 40, 40), anchor="mm")
# pea chips (the stakes)
for (px, py) in [(560, 520), (580, 536), (600, 518), (616, 538), (640, 524)]:
    d.ellipse([px, py, px + 16, py + 16], fill=(110, 190, 70), outline=(60, 120, 30), width=2)
# small ketchup bottle watching the game (left)
d.rounded_rectangle([250, 470, 300, 556], radius=10, fill=(200, 40, 40), outline=(140, 20, 20), width=3)
d.polygon([(262, 470), (288, 470), (282, 440), (268, 440)], fill=(200, 40, 40))
d.ellipse([272, 500, 282, 510], fill=(20, 20, 20))
d.ellipse([262, 528, 288, 542], fill=CREAM)

# ---------- bottom shelf: milk carton guard with flashlight ----------
# milk carton (right side, standing tall)
d.polygon([(700, 700), (790, 700), (790, 900), (700, 900)], fill=MILK, outline=(150, 160, 175), width=4)
d.polygon([(700, 700), (725, 660), (765, 660), (790, 700)], fill=(210, 220, 235), outline=(150, 160, 175), width=4)
d.rectangle([725, 648, 765, 664], fill=(180, 30, 40))
try:
    f_milk = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 44)
except OSError:
    f_milk = ImageFont.load_default()
d.text((745, 755), "MILK", font=f_milk, fill=(30, 60, 120), anchor="mm")
d.text((745, 805), "3 AM\nPATROL", font=f_clock, fill=(30, 60, 120), anchor="mm", align="center")
# carton eyes (determined)
d.ellipse([716, 716, 730, 730], fill=(20, 20, 20))
d.ellipse([760, 716, 774, 730], fill=(20, 20, 20))
# flashlight beam (yellow cone to the left, low so it clears the label)
d.polygon([(700, 862), (700, 880), (440, 915), (440, 830)], fill=(255, 230, 130, 90))
d.rounded_rectangle([664, 848, 704, 892], radius=8, fill=(60, 60, 60), outline=(20, 20, 20), width=3)
d.ellipse([658, 860, 672, 880], fill=(255, 240, 160))
# butter dish sleeping (left, with tiny "Z")
d.rounded_rectangle([180, 830, 330, 900], radius=12, fill=(250, 230, 130), outline=(200, 170, 60), width=4)
d.ellipse([190, 800, 320, 842], fill=(255, 240, 160), outline=(200, 170, 60), width=4)
try:
    f_z = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 40)
except OSError:
    f_z = ImageFont.load_default()
d.text((360, 790), "Z", font=f_z, fill=CREAM)
d.text((385, 760), "z", font=f_z, fill=CREAM)
d.text((408, 735), "z", font=f_z, fill=CREAM)

# ---------- vignette: darken edges slightly ----------
vig = Image.new("RGBA", (W, H), (0, 0, 0, 0))
vd = ImageDraw.Draw(vig)
vd.rectangle([0, 0, W, 40], fill=(0, 0, 0, 60))
vd.rectangle([0, H - 40, W, H], fill=(0, 0, 0, 60))
img = Image.alpha_composite(img.convert("RGBA"), vig).convert("RGB")

img.save("/home/hatch/workspace/makefun/entries/u-nenkmaulana98-ops-one-image-the-fridge-at-3-a-m-fff7da1d/entry.png")
print("saved entry.png", img.size)
