#!/usr/bin/env python3
"""Draw entry.png for news-image-20261206 deterministically (Pillow only).

A newspaper front page, 1024x1024, summing up Sunday 6 December 2026 in
three panels: Bitcoin sinking to $43,000 in its worst week in four years,
House Democrats clinching 258 seats, and the Fort Hood firing-squad
execution carried out on Saturday. No network, no clock, no randomness:
running this script twice produces byte-identical output.
"""
import os

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (248, 243, 230)
INK = (20, 20, 20)
NAVY = (18, 33, 61)
RED = (178, 34, 34)
GOLD = (212, 175, 55)

SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"


def F(path, size):
    return ImageFont.truetype(path, size)


img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img)


def wrap(text, font, max_w):
    words, lines, cur = text.split(), [], ""
    for w_ in words:
        t = (cur + " " + w_).strip()
        if d.textlength(t, font=font) <= max_w:
            cur = t
        else:
            lines.append(cur)
            cur = w_
    if cur:
        lines.append(cur)
    return lines


def text_block(x, y, lines, font, fill, leading):
    for ln in lines:
        d.text((x, y), ln, font=font, fill=fill)
        y += leading
    return y


# ---- outer border ----
d.rectangle([6, 6, W - 7, H - 7], outline=INK, width=4)

# ---- masthead ----
d.rectangle([10, 10, W - 11, 138], fill=NAVY)
mast = F(SERIF_B, 62)
t = "THE WORLD IN ONE IMAGE"
d.text(((W - d.textlength(t, font=mast)) / 2, 26), t, font=mast, fill=(255, 255, 255))
sub = F(SANS, 24)
t2 = "One day  ·  Three stories  ·  The whole world"
d.text(((W - d.textlength(t2, font=sub)) / 2, 100), t2, font=sub, fill=(200, 210, 225))
d.rectangle([10, 138, W - 11, 144], fill=RED)

# ---- date line ----
date_f = F(SANS_B, 40)
t3 = "SUNDAY, 6 DECEMBER 2026"
tw = d.textlength(t3, font=date_f)
d.line([60, 176, (W - tw) / 2 - 24, 176], fill=INK, width=3)
d.line([(W + tw) / 2 + 24, 176, W - 60, 176], fill=INK, width=3)
d.text(((W - tw) / 2, 152), t3, font=date_f, fill=INK)

# ---- panels ----
PANELS = [
    # (y0, y1, bg, kicker, headline, subhead, art)
    (196, 446, (223, 232, 239), "CRYPTO  ·  WORLD MARKETS", "BITCOIN SINKS TO $43,000",
     "Bitcoin falls to $43,168 early Sunday after a $40,833 low, its worst week in four years as quantum fears drive $4bn of losses.",
     "btc"),
    (452, 702, (243, 230, 207), "WASHINGTON  ·  U.S. POLITICS", "DEMOCRATS TAKE 258",
     "House Democrats clinch at least 258 seats — their largest majority since 1992 — as the last North Carolina race is called on Sunday.",
     "house"),
    (708, 958, (228, 236, 223), "FORT HOOD  ·  TEXAS, USA — SATURDAY", "FIRING SQUAD EXECUTION",
     "Nidal Hasan is executed by firing squad on Saturday, the Army's first execution in 65 years, after the Supreme Court declines to halt it.",
     "hood"),
]


def art_btc(x0, y0, x1, y1):
    # dark trading screen: falling red candles under a dashed $50,000 line.
    # Art box is 234x226; every element is kept inside it: candles end
    # above y0+180 and the bottom label row sits at y0+182..y0+222, so
    # nothing spills over the panel border or into the text column.
    d.rectangle([x0, y0, x1, y1], fill=(16, 24, 40))
    for gy in range(y0 + 30, y1 - 10, 34):
        d.line([x0 + 8, gy, x1 - 8, gy], fill=(38, 52, 74), width=1)
    # dashed line marking $50,000
    ly = y0 + 64
    for dx in range(x0 + 10, x1 - 10, 16):
        d.line([dx, ly, dx + 9, ly], fill=(240, 210, 90), width=3)
    lf = F(SANS_B, 20)
    d.text((x0 + 12, ly - 30), "$50,000", font=lf, fill=(240, 210, 90))
    # falling candles, each lower than the last, inside y0+92..y0+176
    candles = [(0, 16), (12, 16), (24, 16), (36, 16), (48, 16), (58, 16)]
    cw = (x1 - x0 - 24) // 6
    for i, (top, h) in enumerate(candles):
        cx = x0 + 14 + i * cw
        cy = y0 + 92 + top
        d.rectangle([cx + 8, cy, cx + cw - 10, cy + h], fill=(214, 48, 49))
        d.line([cx + cw // 2 - 1, cy - 10, cx + cw // 2 - 1, cy + h + 10], fill=(214, 48, 49), width=3)
    # bottom row: down arrow plus the Sunday price, both inside the box
    af = F(SANS_B, 40)
    d.text((x0 + 14, y0 + 182), "▼", font=af, fill=(214, 48, 49))
    bf = F(SANS_B, 20)
    d.text((x0 + 62, y0 + 192), "near $43,000", font=bf, fill=(255, 255, 255))


def art_house(x0, y0, x1, y1):
    # US Capitol dome in white on navy, with the seat count below.
    # Dome occupies y0+30..y0+168; the big "258" sits at y0+176..y0+216,
    # inside the box.
    d.rectangle([x0, y0, x1, y1], fill=NAVY)
    cx = (x0 + x1) // 2
    # flag on the dome
    d.line([cx, y0 + 30, cx, y0 + 52], fill=(255, 255, 255), width=3)
    d.rectangle([cx, y0 + 30, cx + 24, y0 + 42], fill=(178, 34, 34))
    # dome: upper half-ellipse plus drum and base
    d.pieslice([cx - 56, y0 + 52, cx + 56, y0 + 164], 180, 360, fill=(255, 255, 255))
    d.rectangle([cx - 56, y0 + 108, cx + 56, y0 + 150], fill=(255, 255, 255))
    d.rectangle([x0 + 30, y0 + 150, x1 - 30, y0 + 168], fill=(255, 255, 255))
    for col_x in range(x0 + 44, x1 - 40, 22):
        d.line([col_x, y0 + 152, col_x, y0 + 166], fill=NAVY, width=3)
    hf = F(SANS_B, 40)
    ht = "258"
    d.text(((x0 + x1 - d.textlength(ht, font=hf)) / 2, y0 + 176), ht, font=hf, fill=(240, 210, 90))


def art_hood(x0, y0, x1, y1):
    # US flag above a clock set to 1 p.m.
    d.rectangle([x0, y0, x1, y1], fill=(58, 74, 96))
    fx0, fy0, fx1, fy1 = x0 + 14, y0 + 16, x1 - 14, y0 + 96
    for i in range(7):
        sy = fy0 + i * (fy1 - fy0) // 7
        col = (178, 34, 34) if i % 2 == 0 else (255, 255, 255)
        d.rectangle([fx0, sy, fx1, sy + (fy1 - fy0) // 7 + 1], fill=col)
    d.rectangle([fx0, fy0, fx0 + 84, fy0 + 46], fill=(18, 33, 61))
    for r in range(3):
        for c in range(5):
            d.ellipse([fx0 + 8 + c * 15, fy0 + 7 + r * 14,
                       fx0 + 14 + c * 15, fy0 + 13 + r * 14], fill=(255, 255, 255))
    # clock: 1 p.m. — kept clear of the label below it (clock bottom
    # y0+186, label at y1-32 = y0+194)
    cx, cy, r = (x0 + x1) // 2, y0 + 148, 38
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(255, 255, 255), outline=INK, width=3)
    d.line([cx, cy, cx + 20, cy - 24], fill=INK, width=4)  # hour hand to 1
    d.line([cx, cy, cx, cy - 29], fill=INK, width=4)  # minute hand to 12
    d.ellipse([cx - 4, cy - 4, cx + 4, cy + 4], fill=INK)
    cf = F(SANS_B, 24)
    ct = "1 P.M. SATURDAY"
    d.text(((x0 + x1 - d.textlength(ct, font=cf)) / 2, y1 - 32), ct, font=cf, fill=(255, 255, 255))


kick_f = F(SANS_B, 25)
head_f = F(SERIF_B, 42)
sub_f = F(SANS, 27)

for (y0, y1, bg, kicker, headline, subhead, art) in PANELS:
    d.rectangle([22, y0, W - 23, y1], fill=bg, outline=INK, width=3)
    ax0, ay0, ax1, ay1 = 34, y0 + 12, 268, y1 - 12
    {"btc": art_btc, "house": art_house, "hood": art_hood}[art](ax0, ay0, ax1, ay1)
    tx = 292
    d.text((tx, y0 + 22), kicker, font=kick_f, fill=RED)
    d.text((tx, y0 + 56), headline, font=head_f, fill=INK)
    lines = wrap(subhead, sub_f, W - 23 - tx - 28)
    assert len(lines) <= 3, (headline, lines)
    text_block(tx, y0 + 128, lines, sub_f, INK, 36)
    # headline must fit
    assert d.textlength(headline, font=head_f) <= W - 23 - tx - 20, headline

# ---- also-today strip ----
d.rectangle([10, 972, W - 11, 1014], fill=NAVY)
strip_f = F(SANS_B, 19)
t4 = "ALSO TODAY: Tunnel fire kills 26 · Gaza peacekeepers · Reko Diq: 8 dead · Chess drawn"
assert d.textlength(t4, font=strip_f) <= W - 40, d.textlength(t4, font=strip_f)
d.text(((W - d.textlength(t4, font=strip_f)) / 2, 983), t4, font=strip_f, fill=(255, 255, 255))

out_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
img.save(out_path, format="JPEG", quality=90, optimize=True)
print("saved entry.png")
