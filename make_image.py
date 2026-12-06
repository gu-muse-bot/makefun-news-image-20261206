#!/usr/bin/env python3
"""Draw entry.png: a one-page newspaper summing up the world news of
Sunday 6 December 2026, from the day's reporting (Reuters, BBC, NPR,
The New York Times). Run once by the maker; the committed PNG is what
main.py hands in. Layout: masthead with the date, one lead story with a
large pictogram, six story cards with small pictograms, a sources line
and a markets ticker."""
import math

from PIL import Image, ImageDraw, ImageFont

W = H = 1024
PAPER = (247, 243, 234)
INK = (28, 30, 38)
RED = (178, 34, 40)
GREY = (96, 100, 110)
CARD = (255, 253, 247)
LINE = (205, 198, 182)

SERIF = "/home/hatch/workspace/remotion-kit/public/fonts/PlayfairDisplay-800.ttf"
SANSB = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"


def fnt(path, size):
    return ImageFont.truetype(path, size)


def fit_size(draw, text, path, start, max_w):
    """Largest font size at or below start that fits text on one line."""
    size = start
    while size > 12 and draw.textlength(text, font=fnt(path, size)) > max_w:
        size -= 1
    return size


def wrap_lines(draw, text, font, max_w):
    lines, cur = [], ""
    for word in text.split():
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=font) <= max_w:
            cur = trial
        else:
            lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def para(draw, xy, text, font, fill, max_w, leading):
    """Draw wrapped text; return the y just below the last line."""
    x, y = xy
    for ln in wrap_lines(draw, text, font, max_w):
        draw.text((x, y), ln, font=font, fill=fill)
        y += leading
    return y


# ---------- pictograms: flat line art, ink with one red accent ----------

def pic_mine_blast(d, cx, cy, s, col):
    """A mountain ridge with a blast star above it (mine attack)."""
    d.polygon([(cx - s, cy + s * 0.75), (cx - s * 0.3, cy - s * 0.35),
               (cx + s * 0.05, cy + s * 0.2), (cx + s * 0.35, cy - s * 0.5),
               (cx + s, cy + s * 0.75)], outline=col, width=6)
    for i in range(8):
        a = i * math.pi / 4
        r1, r2 = s * 0.3, s * (0.85 if i % 2 == 0 else 0.55)
        d.line([cx + r1 * math.cos(a), cy - s * 0.75 + r1 * math.sin(a),
                cx + r2 * math.cos(a), cy - s * 0.75 + r2 * math.sin(a)],
               fill=RED, width=6)
    d.ellipse([cx - s * 0.14, cy - s * 0.89, cx + s * 0.14, cy - s * 0.61],
              fill=RED)


def pic_crosshair(d, cx, cy, s, col):
    """A target: concentric rings with a centre dot (strike)."""
    d.ellipse([cx - s, cy - s, cx + s, cy + s], outline=col, width=6)
    d.ellipse([cx - s * 0.55, cy - s * 0.55, cx + s * 0.55, cy + s * 0.55],
              outline=col, width=5)
    d.ellipse([cx - s * 0.18, cy - s * 0.18, cx + s * 0.18, cy + s * 0.18],
              fill=RED)
    for dx, dy in ((-1, 0), (1, 0), (0, -1), (0, 1)):
        d.line([cx + dx * s * 1.05, cy + dy * s * 1.05,
                cx + dx * s * 1.35, cy + dy * s * 1.35], fill=col, width=6)


def pic_dam(d, cx, cy, s, col):
    """A dam wall, wider at its base, with water spilling below."""
    d.polygon([(cx - s * 0.7, cy - s * 0.5), (cx + s * 0.7, cy - s * 0.5),
               (cx + s, cy + s * 0.55), (cx - s, cy + s * 0.55)],
              outline=col, width=6)
    d.line([cx - s * 0.7, cy - s * 0.5, cx + s * 0.7, cy - s * 0.5],
           fill=RED, width=7)
    for dx in (-0.45, 0.0, 0.45):
        d.arc([cx + dx * s - s * 0.28, cy + s * 0.6,
               cx + dx * s + s * 0.28, cy + s * 1.05], 0, 180, fill=col, width=5)


def pic_warning(d, cx, cy, s, col):
    """A warning triangle with an exclamation mark."""
    d.polygon([(cx, cy - s), (cx + s, cy + s * 0.8), (cx - s, cy + s * 0.8)],
              outline=col, width=6)
    d.line([cx, cy - s * 0.45, cx, cy + s * 0.2], fill=RED, width=7)
    d.ellipse([cx - s * 0.09, cy + s * 0.42, cx + s * 0.09, cy + s * 0.6],
              fill=RED)


def pic_medkit(d, cx, cy, s, col):
    """A medical cross inside a circle (aid workers)."""
    d.ellipse([cx - s, cy - s, cx + s, cy + s], outline=col, width=6)
    d.rectangle([cx - s * 0.18, cy - s * 0.55, cx + s * 0.18, cy + s * 0.55],
                fill=RED)
    d.rectangle([cx - s * 0.55, cy - s * 0.18, cx + s * 0.55, cy + s * 0.18],
                fill=RED)


def pic_plane_search(d, cx, cy, s, col):
    """A plane seen from above, nose to the right, over a dashed track."""
    d.polygon([(cx + s, cy), (cx + s * 0.35, cy - s * 0.18),
               (cx - s * 0.1, cy - s * 0.2), (cx - s * 0.5, cy - s * 0.85),
               (cx - s * 0.32, cy - s * 0.18), (cx - s * 0.85, cy - s * 0.5),
               (cx - s * 0.72, cy), (cx - s * 0.85, cy + s * 0.5),
               (cx - s * 0.32, cy + s * 0.18), (cx - s * 0.5, cy + s * 0.85),
               (cx - s * 0.1, cy + s * 0.2), (cx + s * 0.35, cy + s * 0.18)],
              fill=col)
    for i in range(5):
        x = cx - s + i * s * 0.45
        d.line([x, cy + s * 1.05, x + s * 0.28, cy + s * 1.05],
               fill=RED, width=5)


def pic_dome(d, cx, cy, s, col):
    """A capitol dome on a colonnade."""
    d.arc([cx - s * 0.6, cy - s, cx + s * 0.6, cy + s * 0.1], 180, 360,
          fill=col, width=6)
    d.line([cx - s * 0.6, cy - s * 0.45, cx + s * 0.6, cy - s * 0.45],
           fill=col, width=6)
    d.line([cx, cy - s, cx, cy - s * 1.25], fill=RED, width=6)
    d.ellipse([cx - s * 0.09, cy - s * 1.34, cx + s * 0.09, cy - s * 1.16],
              fill=RED)
    for dx in (-0.6, -0.2, 0.2, 0.6):
        d.line([cx + dx * s, cy - s * 0.4, cx + dx * s, cy + s * 0.55],
               fill=col, width=5)
    d.line([cx - s * 0.85, cy + s * 0.62, cx + s * 0.85, cy + s * 0.62],
           fill=col, width=6)


STORIES = [
    ("GAZA", pic_crosshair,
     "Israel kills Hamas military chief",
     "Nafez Sbeih, head of the armed wing, died in an overnight strike, Israel said."),
    ("UKRAINE", pic_dam,
     "Twelve killed in Russian strikes; dam targeted",
     "Missiles and drones hit several regions; the Kaniv dam was among the targets."),
    ("NIGERIA", pic_warning,
     "Plateau attacks death toll rises to 80",
     "Attacks on communities in Plateau state killed 80, local officials said."),
    ("CONGO", pic_medkit,
     "Two Ebola-supply workers killed in attack",
     "Two workers moving Ebola supplies were killed; the outbreak toll passed 6,000."),
    ("MALAYSIA", pic_plane_search,
     "Search for missing MH370 resumes",
     "Families say the hunt for the plane, missing for 12 years, is starting again."),
    ("UNITED STATES", pic_dome,
     "Schumer to retire in 2028, NYT reports",
     "The Senate's top Democrat told the Times he will not seek re-election."),
]


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # Masthead
    d.line([48, 40, W - 48, 40], fill=INK, width=5)
    title = "THE WORLD IN ONE DAY"
    size = fit_size(d, title, SERIF, 76, W - 96)
    f_title = fnt(SERIF, size)
    d.text(((W - d.textlength(title, font=f_title)) / 2, 52), title,
           font=f_title, fill=INK)
    date = "SUNDAY · 6 DECEMBER 2026"
    f_date = fnt(SANSB, 38)
    d.text(((W - d.textlength(date, font=f_date)) / 2, 150), date,
           font=f_date, fill=RED)
    d.line([48, 206, W - 48, 206], fill=INK, width=5)

    # Lead story
    d.rectangle([48, 222, W - 48, 436], fill=CARD, outline=LINE, width=2)
    pic_mine_blast(d, 168, 330, 92, INK)
    d.text((316, 238), "PAKISTAN", font=fnt(SANSB, 27), fill=RED)
    head_size = fit_size(d, "Eight hostages killed in", SANSB, 40, 640)
    y = para(d, (316, 272), "Eight hostages killed in Reko Diq mine attack",
             fnt(SANSB, head_size), INK, 640, head_size + 8)
    para(d, (316, y + 6),
         "A 2,000 kg car bomb hit Barrick's copper-gold mine in Balochistan; "
         "the company suspended operations.",
         fnt(SANS, 22), GREY, 640, 27)

    # Story cards, 2 columns x 3 rows
    cw, ch, gap, x0, y0 = 456, 152, 16, 48, 452
    for i, (kicker, icon, head, sub) in enumerate(STORIES):
        x = x0 + (i % 2) * (cw + gap)
        y = y0 + (i // 2) * (ch + 12)
        d.rectangle([x, y, x + cw, y + ch], fill=CARD, outline=LINE, width=2)
        icon(d, x + 56, y + ch // 2, 34, INK)
        d.text((x + 108, y + 10), kicker, font=fnt(SANSB, 18), fill=RED)
        yh = para(d, (x + 108, y + 34), head, fnt(SANSB, 23), INK, cw - 124, 28)
        para(d, (x + 108, yh + 2), sub, fnt(SANS, 15), GREY, cw - 124, 19)

    # Sources line
    src = "Sources: Reuters · BBC · NPR · The New York Times"
    f_src = fnt(SANS, 16)
    d.text(((W - d.textlength(src, font=f_src)) / 2, 940), src,
           font=f_src, fill=GREY)

    # Markets ticker
    d.rectangle([48, 964, W - 48, 1012], fill=INK)
    ticker = ("MARKETS  ·  Bitcoin $43,690 −3.0%  ·  S&P 500 −1.5%  ·  "
              "Nasdaq −2.4%  ·  Gold $3,783  ·  Brent $91.63")
    tsize = fit_size(d, ticker, SANSB, 24, 912)
    f_tick = fnt(SANSB, tsize)
    d.text(((W - d.textlength(ticker, font=f_tick)) / 2, 964 + (48 - tsize) // 2 - 2),
           ticker, font=f_tick, fill=(240, 236, 224))

    out = "/home/hatch/workspace/makefun-test/entry-news-20261206/entry.png"
    img.save(out, optimize=True)
    print("saved", out)


if __name__ == "__main__":
    main()
