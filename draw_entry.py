#!/usr/bin/env python3
"""Draw the news-image-20261127 entry: a flat 2D newspaper front page.

The picture sums up Friday 27 November 2026 in five numbered panels,
in the same warm-cream, low-contrast, faceless style as the 20 Nov entry,
but every panel is drawn fresh for 27 Nov:

  1. EU summit ends in no deal on budget, Ukraine loan
  2. Houthi strike hits Aramco refinery in Jazan
  3. Congo Ebola cases pass 12,000
  4. New Zealand election ends in deadlock
  5. Storm aftermath leaves 900,000 without power
     (the storm itself was 26 Nov; 27 Nov is the aftermath)

Everything is drawn with Pillow primitives, so every letter is exact:
no generated text, no garble. Run: python3 draw_entry.py
Writes entry.png (1024x1024) next to this script.
"""

import os

from PIL import Image, ImageDraw, ImageFont

SIZE = 1024
CREAM = (242, 231, 206)      # warm paper
PANEL = (251, 245, 230)      # panel paper
INK = (62, 47, 35)           # dark brown ink
MUTED = (107, 90, 68)        # muted brown
RULE = (201, 184, 146)       # hairline rules
BLUE = (59, 91, 140)         # EU blue
OCHRE = (192, 138, 62)
SAGE = (122, 139, 111)
TERRA = (180, 101, 58)
SLATE = (91, 107, 122)
RED = (168, 75, 63)
GOLD = (212, 175, 55)

SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SERIF_REG = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
SANS_REG = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, width):
    """Greedy word wrap; returns a list of lines that fit in width."""
    words = text.split()
    lines, cur = [], ""
    for word in words:
        trial = f"{cur} {word}".strip()
        if draw.textlength(trial, font=fnt) <= width:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def centre_text(draw, cx, y, text, fnt, fill):
    draw.text((cx, y), text, font=fnt, fill=fill, anchor="ma")


def draw_eu(draw, cx, cy):
    """Summit table with an EU flag, two seated delegates and a budget paper."""
    # table
    draw.rounded_rectangle([cx - 105, cy + 18, cx + 105, cy + 62],
                           radius=8, fill=(196, 168, 128), outline=INK, width=2)
    # two faceless delegates seated behind the table
    for fx in (cx - 52, cx - 6):
        draw.ellipse([fx - 12, cy - 12, fx + 12, cy + 12], fill=(203, 186, 158),
                     outline=INK, width=2)
        draw.rounded_rectangle([fx - 19, cy + 2, fx + 19, cy + 20],
                               radius=8, fill=(122, 110, 96), outline=INK, width=2)
    # flag pole + EU flag
    draw.line([cx - 78, cy - 78, cx - 78, cy + 18], fill=INK, width=4)
    draw.rectangle([cx - 78, cy - 78, cx - 18, cy - 38], fill=BLUE, outline=INK, width=2)
    for k in range(12):
        import math
        a = math.pi * 2 * k / 12 - math.pi / 2
        x = cx - 48 + int(11 * math.cos(a))
        y = cy - 58 + int(8 * math.sin(a))
        draw.ellipse([x - 2, y - 2, x + 2, y + 2], fill=GOLD)
    # paper with euro mark
    draw.rounded_rectangle([cx + 14, cy - 52, cx + 92, cy + 14],
                           radius=4, fill=(250, 248, 240), outline=INK, width=2)
    draw.text((cx + 53, cy - 44), "€45bn", font=font(SANS, 22),
              fill=INK, anchor="ma")
    draw.line([cx + 26, cy - 12, cx + 80, cy - 12], fill=MUTED, width=2)
    draw.line([cx + 26, cy - 2, cx + 70, cy - 2], fill=MUTED, width=2)


def draw_refinery(draw, cx, cy):
    """Oil refinery towers with smoke."""
    # smoke puffs
    for dx, dy, r in [(-58, -72, 14), (-40, -84, 17), (-18, -72, 13)]:
        draw.ellipse([cx + dx - r, cy + dy - r, cx + dx + r, cy + dy + r],
                     fill=(168, 160, 148))
    # towers
    draw.rectangle([cx - 78, cy - 52, cx - 38, cy + 62], fill=SLATE,
                   outline=INK, width=2)
    draw.rectangle([cx - 78, cy - 52, cx - 38, cy - 34], fill=TERRA,
                   outline=INK, width=2)
    draw.rectangle([cx - 22, cy - 30, cx + 18, cy + 62], fill=(122, 139, 150),
                   outline=INK, width=2)
    draw.polygon([(cx - 22, cy - 30), (cx + 18, cy - 30), (cx - 2, cy - 52)],
                 fill=TERRA, outline=INK)
    # storage tank with a connecting pipe
    draw.line([cx + 18, cy + 34, cx + 34, cy + 34], fill=INK, width=4)
    draw.rectangle([cx + 34, cy + 6, cx + 92, cy + 62], fill=(150, 138, 118),
                   outline=INK, width=2)
    draw.ellipse([cx + 34, cy - 6, cx + 92, cy + 14], fill=(168, 156, 134),
                 outline=INK, width=2)
    # flame on the tank
    draw.polygon([(cx + 52, cy - 6), (cx + 62, cy - 32), (cx + 72, cy - 6)],
                 fill=OCHRE, outline=INK)
    # ground line
    draw.line([cx - 95, cy + 62, cx + 95, cy + 62], fill=INK, width=3)


def draw_clinic(draw, cx, cy):
    """Field clinic: tent with a cross, a bed with a patient, an IV stand."""
    # tent, left half
    draw.polygon([(cx - 98, cy + 62), (cx - 42, cy - 30), (cx + 8, cy + 62)],
                 fill=(233, 224, 200), outline=INK, width=2)
    draw.line([cx - 42, cy - 30, cx - 42, cy + 62], fill=INK, width=2)
    # cross sign on the tent
    draw.rectangle([cx - 54, cy - 8, cx - 30, cy + 16], fill=RED, outline=INK, width=2)
    draw.rectangle([cx - 64, cy, cx - 20, cy + 8], fill=RED, outline=INK, width=2)
    # bed with a patient, right half
    draw.rectangle([cx + 14, cy + 30, cx + 92, cy + 46], fill=(196, 168, 128),
                   outline=INK, width=2)
    draw.line([cx + 20, cy + 46, cx + 20, cy + 62], fill=INK, width=3)
    draw.line([cx + 86, cy + 46, cx + 86, cy + 62], fill=INK, width=3)
    draw.ellipse([cx + 20, cy + 14, cx + 36, cy + 30], fill=(203, 186, 158),
                 outline=INK, width=2)
    draw.rounded_rectangle([cx + 36, cy + 22, cx + 84, cy + 32],
                           radius=5, fill=SAGE, outline=INK, width=2)
    # IV stand
    draw.line([cx + 92, cy - 8, cx + 92, cy + 46], fill=INK, width=3)
    draw.rounded_rectangle([cx + 84, cy - 24, cx + 100, cy - 8],
                           radius=4, fill=(250, 248, 240), outline=INK, width=2)
    # virus motif, top right
    vx, vy = cx + 58, cy - 52
    for k in range(8):
        import math
        a = math.pi * 2 * k / 8
        x1 = vx + int(12 * math.cos(a))
        y1 = vy + int(12 * math.sin(a))
        x2 = vx + int(21 * math.cos(a))
        y2 = vy + int(21 * math.sin(a))
        draw.line([x1, y1, x2, y2], fill=SLATE, width=3)
    draw.ellipse([vx - 12, vy - 12, vx + 12, vy + 12], fill=SAGE,
                 outline=INK, width=2)
    draw.ellipse([vx - 4, vy - 4, vx + 4, vy + 4], fill=INK)


def draw_parliament(draw, cx, cy):
    """Parliament chamber: three arc rows of desks, a podium, one empty desk."""
    import math
    # arc rows of desks; left half ochre, right half slate
    for rad, n in [(50, 7), (70, 10), (90, 13)]:
        for i in range(n):
            a = math.pi * (0.12 + 0.76 * i / max(n - 1, 1))
            x = cx + int(rad * math.cos(a))
            y = cy + 44 - int(rad * 0.62 * math.sin(a))
            col = OCHRE if i < (n + 1) // 2 else SLATE
            draw.rounded_rectangle([x - 9, y - 6, x + 9, y + 6],
                                   radius=3, fill=col, outline=INK, width=2)
    # the one empty desk: outline only, centre of the middle row
    x = cx
    y = cy + 44 - int(70 * 0.62)
    draw.rounded_rectangle([x - 10, y - 7, x + 10, y + 7],
                           radius=3, fill=PANEL, outline=RED, width=3)
    # speaker's podium, centre bottom
    draw.polygon([(cx - 14, cy + 62), (cx - 10, cy + 40), (cx + 10, cy + 40),
                  (cx + 14, cy + 62)], fill=(196, 168, 128), outline=INK, width=2)
    draw.ellipse([cx - 8, cy + 28, cx + 8, cy + 44], fill=(203, 186, 158),
                 outline=INK, width=2)
    # ballot box, bottom left, clear of the arc
    draw.rectangle([cx - 100, cy + 34, cx - 62, cy + 62], fill=(196, 168, 128),
                   outline=INK, width=2)
    draw.rectangle([cx - 92, cy + 26, cx - 70, cy + 34], fill=INK)


def draw_storm(draw, cx, cy):
    """Dark house, fallen power pole, parade balloon."""
    # night sky band
    draw.rounded_rectangle([cx - 105, cy - 78, cx + 105, cy + 62],
                           radius=10, fill=(58, 68, 92))
    # dark houses
    draw.polygon([(cx - 88, cy + 62), (cx - 88, cy + 8), (cx - 58, cy - 18),
                  (cx - 28, cy + 8), (cx - 28, cy + 62)], fill=(38, 46, 64))
    draw.polygon([(cx - 14, cy + 62), (cx - 14, cy + 20), (cx + 16, cy - 2),
                  (cx + 46, cy + 20), (cx + 46, cy + 62)], fill=(38, 46, 64))
    # one lit window
    draw.rectangle([cx - 76, cy + 18, cx - 64, cy + 34], fill=GOLD)
    # fallen pole
    draw.line([cx + 58, cy - 52, cx + 92, cy + 44], fill=(196, 168, 128), width=6)
    draw.line([cx + 62, cy - 30, cx + 86, cy - 40], fill=(196, 168, 128), width=4)
    # sagging downed wire from the pole toward the left edge
    import math
    pts = []
    for i in range(21):
        x = cx + 60 - int(6.5 * i)
        y = cy - 44 + int(18 * math.sin(math.pi * i / 20))
        pts.append((x, y))
    draw.line(pts, fill=(196, 168, 128), width=2)
    # lightning bolt
    draw.polygon([(cx + 44, cy - 66), (cx + 28, cy - 22), (cx + 40, cy - 22),
                  (cx + 30, cy + 8), (cx + 52, cy - 30), (cx + 40, cy - 30)],
                 fill=GOLD, outline=INK)
    # parade balloon
    draw.ellipse([cx + 62, cy - 76, cx + 102, cy - 44], fill=TERRA, outline=INK, width=2)
    draw.line([cx + 82, cy - 44, cx + 82, cy - 18], fill=INK, width=2)


ILLUSTRATIONS = [draw_eu, draw_refinery, draw_clinic, draw_parliament, draw_storm]

PANELS = [
    ("EU summit ends with no deal on budget and Ukraine loan",
     "€45bn Ukraine loan stalled"),
    ("Houthi strike hits Aramco refinery in Jazan",
     "400,000 barrels a day; 1 worker killed"),
    ("Congo Ebola cases pass 12,000",
     "5,904 deaths; no approved vaccine"),
    ("New Zealand election ends in deadlock",
     "Coalition 65 of 130 seats — one short"),
    ("Storm aftermath leaves 900,000 without power",
     "Macy's 100th parade postponed to Saturday"),
]


def draw_panel(draw, box, number, headline, fact):
    x0, y0, x1, y1 = box
    draw.rounded_rectangle(box, radius=14, fill=PANEL, outline=RULE, width=2)
    # corner number only; the caption never repeats it
    draw.text((x0 + 14, y0 + 8), f"{number}.", font=font(SERIF, 30),
              fill=MUTED, anchor="la")
    cx = (x0 + x1) // 2
    ILLUSTRATIONS[number - 1](draw, cx, y0 + 118)
    # headline, wrapped and centred
    hf = font(SANS, 29)
    lines = wrap(draw, headline, hf, (x1 - x0) - 28)
    y = y0 + 202
    for line in lines:
        centre_text(draw, cx, y, line, hf, INK)
        y += 33
    # fact line, smaller and muted
    ff = font(SANS_REG, 19)
    flines = wrap(draw, fact, ff, (x1 - x0) - 28)
    y += 6
    for line in flines:
        centre_text(draw, cx, y, line, ff, MUTED)
        y += 25


def main():
    img = Image.new("RGB", (SIZE, SIZE), CREAM)
    draw = ImageDraw.Draw(img)

    # outer double frame
    draw.rectangle([14, 14, SIZE - 15, SIZE - 15], outline=INK, width=3)
    draw.rectangle([22, 22, SIZE - 23, SIZE - 23], outline=RULE, width=1)

    # title block in a nameplate box
    draw.rectangle([56, 28, SIZE - 57, 192], outline=INK, width=2)
    draw.rectangle([62, 34, SIZE - 63, 186], outline=RULE, width=1)
    centre_text(draw, SIZE // 2, 44, "THE WORLD TODAY", font(SERIF, 72), INK)
    centre_text(draw, SIZE // 2, 148, "Friday, 27 November 2026",
                font(SERIF_REG, 34), MUTED)

    # grid: 3 panels on top, 2 wider panels below
    margin = 36
    gap = 16
    inner = SIZE - 2 * margin
    top_w = (inner - 2 * gap) // 3
    bot_w = (inner - gap) // 2
    row_h = 368
    y_top = 210
    y_bot = y_top + row_h + gap
    boxes = []
    for i in range(3):
        x0 = margin + i * (top_w + gap)
        boxes.append((x0, y_top, x0 + top_w, y_top + row_h))
    for i in range(2):
        x0 = margin + i * (bot_w + gap)
        boxes.append((x0, y_bot, x0 + bot_w, y_bot + row_h))

    for i, (headline, fact) in enumerate(PANELS):
        draw_panel(draw, boxes[i], i + 1, headline, fact)

    # footer
    centre_text(draw, SIZE // 2, 968, "WORLD  •  POLITICS  •  ECONOMY  •  HEALTH",
                font(SERIF_REG, 20), MUTED)

    out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
    img.save(out, "PNG")
    print(f"wrote {out} ({os.path.getsize(out)} bytes, {img.size[0]}x{img.size[1]})")


if __name__ == "__main__":
    main()
