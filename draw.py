#!/usr/bin/env python3
"""Render entry.png for news-image-20261205 — The World Today, Saturday 5 December 2026.
BREAKING NEWS broadcast style, 1024x576. Drawn fresh with PIL only.
"""
import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 576
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")

RED = (158, 16, 16)
RED_DARK = (110, 8, 8)
NAVY = (10, 26, 52)
NAVY_LIGHT = (16, 38, 74)
WHITE = (255, 255, 255)
CREAM = (255, 236, 200)
GOLD = (255, 200, 40)
GRAY = (198, 205, 216)
GREEN = (60, 220, 130)
BLACK = (0, 0, 0)

FONT_DIR = "/usr/share/fonts/truetype/dejavu"


def font(name, size):
    return ImageFont.truetype(os.path.join(FONT_DIR, name), size)


def fit(draw, text, fname, start, max_w):
    """Largest font size <= start whose text fits max_w."""
    size = start
    while size > 8:
        f = font(fname, size)
        if draw.textlength(text, font=f) <= max_w:
            return f
        size -= 1
    return font(fname, size)


img = Image.new("RGB", (W, H), RED)
d = ImageDraw.Draw(img)

# subtle vertical shading on the red background
for y in range(H):
    shade = int(18 * (1 - y / H))
    d.line([(0, y), (W, y)], fill=(RED[0] - shade, RED[1], RED[2]))

# ---- header ----
d.text((24, 8), "BREAKING NEWS", font=font("DejaVuSans-Bold.ttf", 58), fill=WHITE)
# LIVE pill
pill = "● LIVE"
pw = d.textlength(pill, font=font("DejaVuSans-Bold.ttf", 26))
d.rounded_rectangle([W - 24 - pw - 28, 16, W - 24, 16 + 44], radius=22, fill=WHITE)
d.text((W - 24 - pw - 14, 22), pill, font=font("DejaVuSans-Bold.ttf", 26), fill=(200, 20, 20))
# date
d.text((24, 74), "SATURDAY 5 DECEMBER 2026", font=font("DejaVuSans-Bold.ttf", 26), fill=GOLD)
d.line([(24, 108), (W - 24, 108)], fill=WHITE, width=2)

# ---- hero panel ----
HX, HY, HW, HH = 24, 118, 976, 150
d.rounded_rectangle([HX, HY, HX + HW, HY + HH], radius=10, fill=NAVY, outline=WHITE, width=2)

# sea + sun inside hero (left art zone)
art = Image.new("RGB", (300, HH - 4), NAVY_LIGHT)
ad = ImageDraw.Draw(art)
ad.ellipse([215, 18, 265, 68], fill=(255, 190, 60))  # sun
ad.rectangle([0, 108, 300, 146], fill=(14, 60, 110))  # sea
for x in range(0, 300, 34):
    ad.arc([x - 8, 100, x + 26, 122], 200, 340, fill=(90, 160, 220), width=2)
# circuit accents
ad.line([(10, 20), (60, 20), (60, 44)], fill=GREEN, width=2)
ad.ellipse([56, 40, 64, 48], outline=GREEN, width=2)
ad.line([(250, 130), (250, 96), (286, 96)], fill=GREEN, width=2)
ad.ellipse([282, 92, 290, 100], outline=GREEN, width=2)
# F-16 side profile, nose right — slimmer fuselage, swept tail fin, delta wing
jet = [
    (70, 92), (150, 86), (162, 78), (186, 78), (200, 86),  # top line + canopy bump
    (258, 90), (296, 98), (296, 103),                     # pointed nose
    (252, 108), (130, 108), (70, 104),                     # belly back to tail
]
ad.polygon(jet, fill=(210, 216, 224))
ad.polygon([(170, 108), (118, 142), (192, 110)], fill=(170, 178, 188))  # delta wing
ad.polygon([(78, 92), (60, 56), (98, 90)], fill=(170, 178, 188))       # tail fin
ad.polygon([(182, 80), (214, 88), (182, 92)], fill=(90, 200, 230))     # canopy
ad.rectangle([62, 96, 70, 106], fill=(255, 140, 40))                   # engine glow
img.paste(art, (HX + 2, HY + 2))

# hero text (right of art)
tx = HX + 320
d.text((tx, HY + 16), "A US FIGHTER JET DOWN NEAR", font=font("DejaVuSans-Bold.ttf", 32), fill=WHITE)
d.text((tx, HY + 54), "THE STRAIT OF HORMUZ", font=font("DejaVuSans-Bold.ttf", 32), fill=WHITE)
d.text((tx, HY + 100), "Pilot rescued  •  Cause under investigation", font=font("DejaVuSans.ttf", 20), fill=GRAY)

# ---- main headline ----
head = "F-16 DOWN NEAR STRAIT OF HORMUZ"
d.text((24, 282), head, font=fit(d, head, "DejaVuSans-Bold.ttf", 52, W - 48), fill=WHITE)
d.text((24, 344), "Trump: pilot rescued and \u2018in good shape\u2019 \u2014 cause under investigation",
       font=font("DejaVuSans.ttf", 21), fill=CREAM)
d.line([(24, 374), (W - 24, 374)], fill=(255, 255, 255), width=1)

# ---- secondary stories, two columns ----
stories = [
    ("CHINA TUNNEL FIRE KILLS 26",
     "Semi-trailer blaze in Fujian tunnel; most died from smoke"),
    ("JOHN BOLTON JAILED FOR 6 MONTHS",
     "Ex-NSA chief sentenced over classified files"),
    ("PAPUA UNREST DEATH TOLL RISES TO 62",
     "Toll climbs after independence anniversary"),
    ("30 HOSTAGES TAKEN AT REKO DIQ MINE",
     "Baloch separatists seize miners in Pakistan"),
    ("RUSSIA STRIKE ON KYIV KILLS TWO",
     "Evening attack wounds at least 11"),
]
col_x = [24, 524]
row_y = [388, 436, 484]
for i, (h, sub) in enumerate(stories):
    col = 0 if i < 3 else 1
    row = i if i < 3 else i - 3
    x, y = col_x[col], row_y[row]
    d.rectangle([x, y + 4, x + 12, y + 16], fill=GOLD)
    hf = fit(d, h, "DejaVuSans-Bold.ttf", 18, 470)
    d.text((x + 20, y), h, font=hf, fill=WHITE)
    sf = fit(d, sub, "DejaVuSans.ttf", 15, 470)
    d.text((x + 20, y + 22), sub, font=sf, fill=CREAM)

# ---- ticker (two lines, black bar) ----
d.rectangle([0, 530, W, H], fill=BLACK)
tick1 = "Bitcoin falls below $43,000  •  Tunisia boat sinks, 23 migrants dead  •  Trump seeks $1.5tn defence budget  •  Waltz named White House press secretary"
tick2 = "Nvidia delays filing as Huang transcript released  •  China fires satellite weapon in space test  •  Fort Hood execution set for Saturday  •  Gaza hospitals warn fuel near exhaustion"
d.text((12, 534), tick1, font=fit(d, tick1, "DejaVuSans.ttf", 14, W - 24), fill=WHITE)
d.text((12, 554), tick2, font=fit(d, tick2, "DejaVuSans.ttf", 14, W - 24), fill=WHITE)

img.save(OUT, "PNG", optimize=True)
print("saved", OUT, img.size, os.path.getsize(OUT), "bytes")
