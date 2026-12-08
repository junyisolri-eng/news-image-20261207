#!/usr/bin/env python3
"""Render the news-image-20261207 front page: Monday 7 December 2026,
six world stories on one 1024x1024 page. Deterministic: fixed text,
fixed fonts, fixed geometry, no randomness, no timestamps."""

import math

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (248, 244, 232)
INK = (17, 17, 17)
RED = (176, 42, 32)
NAVY = (31, 78, 121)
TEAL = (15, 102, 96)
GOLD = (176, 132, 24)
GREY = (90, 90, 88)
LIGHT = (233, 227, 210)

SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SERIF_R = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_w):
    """Greedy word wrap by pixel width; returns list of lines."""
    lines, cur = [], ""
    for word in text.split(" "):
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def para(draw, xy, text, fnt, max_w, leading, fill=INK):
    """Draw wrapped paragraph; returns y just below the last line."""
    x, y = xy
    for line in wrap(draw, text, fnt, max_w):
        draw.text((x, y), line, font=fnt, fill=fill)
        y += leading
    return y


def headline(draw, x, y, text, fnt, max_w, leading):
    """Draw wrapped headline; returns y just below the last line."""
    for line in wrap(draw, text, fnt, max_w):
        draw.text((x, y), line, font=fnt, fill=INK)
        y += leading
    return y


# ---------------------------------------------------------------- canvas
img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img)

d.rectangle([0, 0, W, 10], fill=RED)

# Masthead
d.text((W // 2, 20), "THE WORLD", font=font(SERIF, 72), fill=INK, anchor="ma")
d.text((W // 2, 100), "IN ONE PAGE", font=font(SERIF_R, 26),
       fill=RED, anchor="ma")
d.line([36, 140, 988, 140], fill=INK, width=2)
d.text((36, 150), "MONDAY, 7 DECEMBER 2026", font=font(SANS_B, 20), fill=INK)
d.text((988, 150), "SIX STORIES", font=font(SANS_B, 20), fill=INK, anchor="ra")
d.line([36, 182, 988, 182], fill=INK, width=2)

# ---------------------------------------------------------------- lead story
LX0, LX1 = 36, 612          # lead text column
AX0, AX1 = 640, 988          # lead illustration panel
y = 196
d.text((LX0, y), "ISRAEL  ·  LEAD STORY", font=font(SANS_B, 15), fill=RED)
y += 24
y = headline(d, LX0, y, "Eisenkot forms government; "
             "Netanyahu's 19-year rule on the brink",
             font(SERIF, 32), LX1 - LX0, 40)
y += 6
y = para(d, (LX0, y),
         "Former army chief Gadi Eisenkot struck a coalition deal on "
         "Sunday, uniting the opposition before his deadline. A Knesset "
         "vote within a week could end Netanyahu's 19-year rule.",
         font(SANS, 17), LX1 - LX0, 22)
y += 6
d.text((LX0, y), "Sources: NYT, Just Security",
       font=font(SANS, 14), fill=GREY)
lead_bottom = y + 18

# Lead illustration: parliament building, navy panel
py0, py1 = 196, lead_bottom - 8
d.rectangle([AX0, py0, AX1, py1], fill=NAVY)
d.rectangle([AX0, py0, AX1, py0 + 8], fill=RED)
cx = (AX0 + AX1) // 2
d.polygon([(cx - 110, py0 + 62), (cx + 110, py0 + 62), (cx, py0 + 28)],
          fill=(248, 244, 232))
for i in range(-2, 3):
    x = cx + i * 46
    d.rectangle([x - 9, py0 + 68, x + 9, py0 + 130], fill=(248, 244, 232))
d.rectangle([AX0 + 28, py0 + 136, AX1 - 28, py0 + 146], fill=(248, 244, 232))
d.rectangle([AX0 + 16, py0 + 150, AX1 - 16, py0 + 160], fill=(248, 244, 232))
d.text((cx, py0 + 172), "THE KNESSET  ·  JERUSALEM",
       font=font(SANS_B, 15), fill=(248, 244, 232), anchor="ma")

div_y = lead_bottom + 10
d.line([36, div_y, 988, div_y], fill=INK, width=2)

# ---------------------------------------------------------------- story grid
stories = [
    dict(kick="MIDDLE EAST", color=RED,
         head="Houthi drone hits Riyadh's Faisaliah Tower",
         body="The Iran-aligned Houthis claimed a drone strike on the "
              "capital's landmark tower. Saudi defences intercepted "
              "several drones.",
         src="Just Security",
         art="tower"),
    dict(kick="STRAIT OF HORMUZ", color=NAVY,
         head="U.S. confirms friendly fire downed its own F-16",
         body="CENTCOM said the jet crashed on Friday after incorrect "
              "targeting by another American aircraft. The pilot is safe.",
         src="AP, Just Security",
         art="jet"),
    dict(kick="ASIA", color=TEAL,
         head="Thailand launches air strikes on Cambodia",
         body="Thai jets struck across the border in a flare-up of the "
              "long-running frontier dispute between the neighbours.",
         src="NZ Herald",
         art="burst"),
    dict(kick="AFRICA", color=GOLD,
         head="Barrow wins a third term as Gambia votes",
         body="President Adama Barrow took about 39% of Saturday's vote "
              "to opposition leader Ousainou Darboe's 34%.",
         src="Reuters, Just Security",
         art="ballot"),
    dict(kick="SPACE", color=NAVY,
         head="China's Tianwen-2 grabs rock from asteroid",
         body="The probe touched down on Kamo'oalewa, a 40-metre quasi-moon "
              "of Earth, and scooped up samples, making China the third "
              "nation to collect asteroid material. Samples due back by "
              "end of 2027.",
         src="The Hindu, Gizmodo, CNSA",
         art="asteroid"),
]


def draw_art(kind, box):
    """Small flat illustration inside box (x0, y0, x1, y1)."""
    x0, y0, x1, y1 = box
    if kind == "tower":
        d.rectangle(box, fill=(214, 205, 184))
        mx = (x0 + x1) // 2
        d.polygon([(mx - 22, y1 - 6), (mx - 12, y0 + 56),
                   (mx + 12, y0 + 56), (mx + 22, y1 - 6)], fill=INK)
        d.ellipse([mx - 26, y0 + 12, mx + 26, y0 + 64], fill=RED)
        d.ellipse([mx - 26, y0 + 12, mx + 26, y0 + 64], outline=INK, width=2)
        d.ellipse([mx + 34, y0 + 24, mx + 44, y0 + 34], fill=(90, 90, 88))
        d.ellipse([mx + 50, y0 + 44, mx + 58, y0 + 52], fill=(90, 90, 88))
    elif kind == "jet":
        d.rectangle(box, fill=(188, 210, 226))
        d.polygon([(x0 + 10, y1 - 48), (x0 + 62, y1 - 62), (x1 - 8, y1 - 40),
                   (x0 + 62, y1 - 34)], fill=INK)
        d.polygon([(x0 + 44, y1 - 58), (x0 + 56, y1 - 84), (x0 + 64, y1 - 56)],
                  fill=RED)
        d.polygon([(x0 + 50, y1 - 38), (x0 + 60, y1 - 16), (x0 + 68, y1 - 38)],
                  fill=RED)
        d.ellipse([x0 + 16, y0 + 14, x0 + 30, y0 + 28], fill=(248, 244, 232))
        d.ellipse([x0 + 38, y0 + 26, x0 + 48, y0 + 36], fill=(248, 244, 232))
    elif kind == "burst":
        d.rectangle(box, fill=(240, 214, 170))
        mx, my = (x0 + x1) // 2, (y0 + y1) // 2
        pts = []
        for i in range(12):
            ang = i * 30
            r = 44 if i % 2 == 0 else 20
            pts.append((mx + r * math.cos(math.radians(ang)),
                        my + r * math.sin(math.radians(ang))))
        d.polygon(pts, fill=RED)
        d.ellipse([mx - 12, my - 12, mx + 12, my + 12], fill=GOLD)
        d.rectangle([x0 + 8, y1 - 22, x1 - 8, y1 - 10], fill=TEAL)
    elif kind == "ballot":
        d.rectangle(box, fill=(214, 205, 184))
        mx = (x0 + x1) // 2
        d.rectangle([mx - 34, y0 + 46, mx + 34, y1 - 10], fill=NAVY)
        d.rectangle([mx - 44, y0 + 36, mx + 44, y0 + 48], fill=INK)
        d.rectangle([mx - 16, y0 + 40, mx + 16, y0 + 44], fill=(248, 244, 232))
        d.polygon([(mx - 30, y0 + 10), (mx - 2, y0 + 34),
                   (mx + 26, y0 + 10), (mx + 2, y0 + 2)], fill=(248, 244, 232))
        d.polygon([(mx - 30, y0 + 10), (mx - 2, y0 + 34),
                   (mx + 26, y0 + 10), (mx + 2, y0 + 2)], outline=RED)
    elif kind == "asteroid":
        d.rectangle(box, fill=(20, 24, 40))
        mx, my = (x0 + x1) // 2, (y0 + y1) // 2
        d.polygon([(mx - 52, my - 6), (mx - 30, my - 34), (mx + 6, my - 40),
                   (mx + 44, my - 18), (mx + 52, my + 14), (mx + 20, my + 38),
                   (mx - 18, my + 36), (mx - 48, my + 18)],
                  fill=(150, 148, 140), outline=(248, 244, 232))
        d.ellipse([mx - 12, my - 8, mx + 2, my + 6], fill=(110, 108, 100))
        for sx, sy in [(x0 + 14, y0 + 12), (x1 - 20, y0 + 22),
                       (x0 + 26, y0 + 62), (x1 - 34, y1 - 16)]:
            d.ellipse([sx, sy, sx + 4, sy + 4], fill=(248, 244, 232))
        d.rectangle([mx + 58, my - 30, mx + 74, my - 18], fill=RED)


def story_cell(x, y, w, s, art_w=118):
    """One story cell; returns y below the cell."""
    yy = y
    d.text((x, yy), s["kick"], font=font(SANS_B, 15), fill=s["color"])
    yy += 22
    tw = w - art_w - 12
    yy = headline(d, x, yy, s["head"], font(SERIF, 22), tw, 29)
    yy += 4
    yy = para(d, (x, yy), s["body"], font(SANS, 15), tw, 20)
    yy += 4
    d.text((x, yy), "Source: " + s["src"], font=font(SANS, 13), fill=GREY)
    draw_art(s["art"], (x + w - art_w, y + 22, x + w, y + 22 + 104))
    return max(yy + 20, y + 22 + 104 + 10)


gy = div_y + 14
col_w = (988 - 36 - 24) // 2  # 464
# Row 1: stories 0 and 1
y1 = story_cell(36, gy, col_w, stories[0])
y2 = story_cell(36 + col_w + 24, gy, col_w, stories[1])
gy = max(y1, y2) + 4
d.line([36, gy, 988, gy], fill=LIGHT, width=2)
gy += 12
# Row 2: stories 2 and 3
y1 = story_cell(36, gy, col_w, stories[2])
y2 = story_cell(36 + col_w + 24, gy, col_w, stories[3])
gy = max(y1, y2) + 4
d.line([36, gy, 988, gy], fill=LIGHT, width=2)
gy += 12
# Row 3: story 4 full width
end_y = story_cell(36, gy, 988 - 36, stories[4], art_w=170)
print("lead_bottom", lead_bottom, "grid end", end_y)

# Footer
d.line([36, 972, 988, 972], fill=INK, width=2)
d.text((36, 982), "Sources: Reuters · AP · NYT · Just Security · NZ Herald · "
                  "The Hindu · Gizmodo · CNSA",
       font=font(SANS, 13), fill=GREY)
d.text((988, 982), "Drawn with PIL · Deterministic build",
       font=font(SANS, 13), fill=GREY, anchor="ra")

img.save("entry.png", format="PNG")
print("wrote entry.png", img.size)
