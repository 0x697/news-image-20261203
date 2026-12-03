#!/usr/bin/env python3
"""Draw the news-image entry: 'The World in One Day - Thursday 3 December 2026'.

One 1024x1024 PNG front page: masthead, two drawn lead scenes (Kyiv, Beijing),
a third scene (Mauritania), an accurate equirectangular world map with numbered
pins on real locations, and 44 dated, sourced stories with a status on each.
All stories were verified against live reporting of 3 December 2026.
Run: python3 draw_news.py  ->  entry.png (1024x1024, < 1 MiB)
"""
import textwrap
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (247, 243, 234)
INK = (24, 24, 22)
RED = (178, 34, 34)
BLUE = (28, 68, 128)
SEA = (186, 214, 228)
LAND = (232, 222, 196)
LAND_EDGE = (120, 110, 88)
GREY = (92, 90, 84)

F_SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
F_SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
F_SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
F_SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img)

# ---------------------------------------------------------------- continents
NORTH_AMERICA = [(-168, 66), (-165, 60), (-158, 58), (-152, 60), (-140, 60),
    (-135, 57), (-130, 54), (-125, 49), (-124, 42), (-120, 34), (-114, 29),
    (-110, 24), (-105, 20), (-97, 16), (-94, 17), (-90, 14), (-86, 12),
    (-83, 9), (-80, 8), (-77, 7), (-79, 9), (-81, 13), (-83, 15), (-86, 16),
    (-88, 18), (-90, 21), (-91, 19), (-96, 19), (-97, 22), (-97, 26),
    (-93, 30), (-89, 30), (-84, 30), (-81, 26), (-80, 32), (-76, 35),
    (-74, 40), (-70, 42), (-68, 45), (-65, 44), (-60, 46), (-55, 47),
    (-53, 49), (-56, 52), (-60, 55), (-65, 58), (-68, 58), (-72, 62),
    (-78, 62), (-85, 66), (-90, 68), (-95, 69), (-110, 68), (-125, 70),
    (-140, 70), (-155, 71), (-165, 68)]
GREENLAND = [(-58, 64), (-52, 60), (-43, 60), (-40, 64), (-32, 68),
    (-25, 70), (-20, 74), (-22, 76), (-30, 80), (-45, 81), (-58, 79),
    (-62, 76), (-58, 70)]
SOUTH_AMERICA = [(-77, 7), (-72, 12), (-64, 11), (-60, 8), (-52, 5),
    (-50, 0), (-44, -3), (-35, -8), (-39, -13), (-41, -23), (-48, -28),
    (-52, -33), (-58, -38), (-62, -41), (-65, -45), (-68, -50), (-70, -54),
    (-73, -50), (-73, -44), (-72, -37), (-71, -30), (-70, -20), (-75, -15),
    (-79, -8), (-81, -4), (-80, 1), (-77, 4)]
AFRICA = [(-17, 15), (-16, 20), (-13, 27), (-10, 31), (-6, 34), (-2, 35),
    (3, 37), (10, 37), (11, 34), (15, 32), (19, 31), (25, 32), (30, 31),
    (32, 31), (35, 28), (37, 22), (39, 18), (41, 12), (43, 11), (46, 11),
    (51, 10), (51, 2), (48, -2), (41, -4), (40, -10), (40, -15), (36, -20),
    (33, -26), (28, -33), (20, -35), (17, -32), (15, -27), (12, -18),
    (13, -12), (12, -6), (9, -1), (9, 4), (-8, 4), (-13, 8), (-17, 12)]
EURASIA = [(-9, 37), (-9, 43), (-2, 44), (0, 46), (-4, 48), (-1, 49),
    (2, 51), (4, 53), (8, 55), (8, 57), (10, 59), (5, 60), (5, 62),
    (10, 64), (13, 66), (18, 69), (25, 71), (30, 70), (35, 68), (40, 68),
    (45, 68), (50, 69), (55, 69), (60, 69), (68, 73), (75, 73), (80, 73),
    (90, 75), (100, 76), (110, 74), (120, 73), (130, 72), (140, 72),
    (150, 70), (160, 70), (170, 67), (178, 65), (178, 62), (170, 60),
    (162, 56), (158, 52), (156, 51), (150, 59), (142, 55), (140, 50),
    (138, 46), (135, 43), (132, 43), (128, 38), (127, 35), (122, 32),
    (120, 28), (118, 25), (112, 22), (108, 18), (106, 10), (104, 9),
    (101, 7), (98, 10), (95, 15), (93, 18), (91, 22), (89, 22), (86, 20),
    (82, 17), (80, 13), (77, 8), (75, 12), (73, 16), (70, 21), (67, 24),
    (62, 25), (58, 25), (54, 26), (52, 28), (50, 30), (48, 30), (44, 29),
    (40, 32), (37, 34), (35, 32), (33, 36), (30, 36), (27, 37), (23, 36),
    (22, 38), (19, 40), (19, 42), (15, 44), (12, 44), (8, 44), (7, 44),
    (3, 42), (0, 39), (-2, 37), (-6, 36)]
UK = [(-5, 50), (-3, 53), (-5, 56), (-3, 58), (-1, 57), (0, 53), (1, 51),
    (-3, 50)]
JAPAN = [(130, 31), (132, 33), (135, 34), (138, 35), (140, 37), (141, 40),
    (143, 42), (145, 44), (143, 44), (141, 42), (139, 38), (137, 35),
    (134, 34), (131, 32)]
SUMATRA = [(95, 5), (100, 0), (104, -3), (106, -6), (103, -5), (99, -1),
    (96, 3)]
BORNEO = [(109, 1), (113, 3), (117, 6), (119, 1), (117, -3), (112, -4),
    (109, -1)]
NEW_GUINEA = [(131, -1), (136, -2), (141, -3), (146, -6), (147, -8),
    (141, -8), (136, -6), (132, -4)]
JAVA = [(105, -6), (110, -7), (114, -8), (112, -7), (107, -6)]
AUSTRALIA = [(114, -22), (114, -30), (115, -35), (118, -35), (124, -33),
    (129, -32), (132, -32), (135, -35), (138, -35), (140, -38), (145, -38),
    (150, -37), (153, -32), (153, -27), (150, -23), (146, -19), (142, -15),
    (142, -11), (137, -12), (136, -15), (132, -12), (130, -13), (126, -14),
    (122, -17), (118, -20)]
NEW_ZEALAND = [(167, -45), (170, -43), (174, -41), (177, -38), (176, -37),
    (173, -35), (171, -38), (168, -44)]
CONTINENTS = [NORTH_AMERICA, GREENLAND, SOUTH_AMERICA, AFRICA, EURASIA, UK,
              JAPAN, SUMATRA, BORNEO, NEW_GUINEA, JAVA, AUSTRALIA,
              NEW_ZEALAND]


def wrap_px(text, f, max_w):
    """Word-wrap text to a pixel width; returns list of lines."""
    words = text.split()
    lines, cur = [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if d.textlength(trial, font=f) <= max_w or not cur:
            cur = trial
        else:
            lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def draw_map(box, pins):
    """Draw the world map in box (x0, y0, x1, y1); pins = [(lon, lat, n)]."""
    x0, y0, x1, y1 = box
    lon0, lon1, lat0, lat1 = -170, 190, 84, -60
    def px(lon, lat):
        return (x0 + (lon - lon0) / (lon1 - lon0) * (x1 - x0),
                y0 + (lat0 - lat) / (lat0 - lat1) * (y1 - y0))
    d.rectangle(box, fill=SEA, outline=INK, width=2)
    for poly in CONTINENTS:
        pts = [px(lon, lat) for lon, lat in poly]
        d.polygon(pts, fill=LAND, outline=LAND_EDGE)
    for lon in range(-150, 181, 30):
        x = px(lon, 0)[0]
        d.line([(x, y0), (x, y1)], fill=(200, 222, 232), width=1)
    for lat in (60, 30, 0, -30):
        y = px(0, lat)[1]
        d.line([(x0, y), (x1, y)], fill=(200, 222, 232), width=1)
    fpin = font(F_SANS_B, 12)
    for lon, lat, n in pins:
        x, y = px(lon, lat)
        r = 10
        d.ellipse([x - r, y - r, x + r, y + r], fill=RED, outline=(255, 255, 255),
                  width=2)
        tw = d.textlength(str(n), font=fpin)
        d.text((x - tw / 2, y - 6), str(n), font=fpin, fill=(255, 255, 255))
    return px


def rule(x, y, w, color=INK, width=1):
    d.line([(x, y), (x + w, y)], fill=color, width=width)


# ---------------------------------------------------------------- masthead
d.rectangle([0, 0, W, H], outline=INK, width=4)
d.text((512, 14), "THE WORLD IN ONE DAY", font=font(F_SERIF_B, 52),
       fill=INK, anchor="ma")
d.text((512, 72), "THURSDAY 3 DECEMBER 2026",
       font=font(F_SANS_B, 17), fill=RED, anchor="ma")
rule(20, 98, 984, width=2)

# ------------------------------------------------------- lead scenes (row 1)
sx, sy, sw, sh = 20, 108, 480, 180
d.rectangle([sx, sy, sx + sw, sy + sh], fill=(52, 58, 84), outline=INK, width=2)
for i in range(5):
    d.rectangle([sx, sy + i * 15, sx + sw, sy + (i + 1) * 15],
                fill=(52 + i * 6, 58 + i * 4, 84 - i * 8))
d.ellipse([sx + 330, sy + 16, sx + 372, sy + 58], fill=(214, 138, 74))
for cx, cy, r in [(120, 58, 26), (150, 46, 32), (185, 60, 24), (300, 50, 28)]:
    d.ellipse([sx + cx - r, sy + cy - r, sx + cx + r, sy + cy + r],
              fill=(96, 92, 96))
buildings = [(0, 118, 46, 62), (48, 94, 44, 86), (94, 126, 52, 54),
             (148, 102, 40, 78), (190, 130, 56, 50), (248, 98, 46, 82),
             (296, 124, 48, 56), (346, 106, 44, 74), (392, 128, 44, 52),
             (438, 116, 42, 64)]
for bx, by, bw, bh in buildings:
    d.rectangle([sx + bx, sy + by, sx + bx + bw, sy + by + bh],
                fill=(28, 30, 44), outline=(70, 72, 96))
    for wy in range(by + 10, by + bh - 6, 14):
        for wx in range(bx + 6, bx + bw - 6, 12):
            if (wx * 7 + wy * 3) % 5:
                d.rectangle([sx + wx, sy + wy, sx + wx + 5, sy + wy + 7],
                            fill=(232, 196, 110))
d.ellipse([sx + 250, sy + 28, sx + 258, sy + 34], fill=(12, 12, 14))
d.line([(sx + 236, sy + 31), (sx + 272, sy + 31)], fill=(12, 12, 14), width=2)
d.rectangle([sx + 300, sy + 90, sx + 316, sy + 96], fill=(0, 0, 0))
d.rectangle([sx + 300, sy + 96, sx + 316, sy + 102], fill=(221, 0, 0))
d.rectangle([sx + 300, sy + 102, sx + 316, sy + 108], fill=(255, 206, 0))
d.rectangle([sx, sy + sh - 24, sx + 170, sy + sh], fill=(0, 0, 0, 0))
d.text((sx + 10, sy + sh - 24), "KYIV UNDER FIRE", font=font(F_SANS_B, 14),
       fill=(255, 255, 255))

tx, ty, tw2, th = 524, 108, 480, 180
d.rectangle([tx, ty, tx + tw2, ty + th], fill=(196, 52, 44), outline=INK, width=2)
d.rectangle([tx, ty, tx + tw2, ty + 76], fill=(232, 214, 186))
d.rectangle([tx + 30, ty + 28, tx + 150, ty + 76], fill=(122, 30, 26))
for gx in range(tx + 38, tx + 146, 18):
    d.rectangle([gx, ty + 42, gx + 9, ty + 64], fill=(232, 214, 186))
d.polygon([(tx + 22, ty + 30), (tx + 158, ty + 30), (tx + 138, ty + 12),
           (tx + 42, ty + 12)], fill=(178, 52, 36))
for fx in (tx + 190, tx + 300, tx + 410):
    d.line([(fx, ty + 16), (fx, ty + 76)], fill=(90, 20, 16), width=3)
    d.polygon([(fx, ty + 16), (fx + 34, ty + 25), (fx, ty + 34)],
              fill=(200, 40, 32))
d.rectangle([tx + 20, ty + 112, tx + 460, ty + 160], fill=(24, 28, 36))
d.rectangle([tx + 20, ty + 112, tx + 460, ty + 122], fill=(214, 178, 90))
for cx in range(tx + 34, tx + 452, 34):
    d.rectangle([cx, ty + 128, cx + 22, ty + 146], fill=(186, 214, 228))
for wx in range(tx + 30, tx + 460, 26):
    d.ellipse([wx, ty + 162, wx + 16, ty + 174], fill=(20, 20, 20))
d.line([(tx, ty + 178), (tx + tw2, ty + 178)], fill=(255, 255, 255), width=2)
d.text((tx + 10, ty + th - 24), "KIM ARRIVES IN BEIJING",
       font=font(F_SANS_B, 14), fill=(255, 255, 255))

# ------------------------------------------------------- lead headlines
def lead_block(x, w, y, headline, body):
    fh = font(F_SERIF_B, 21)
    fb = font(F_SANS, 13)
    lines = wrap_px(headline, fh, w)
    for ln in lines:
        d.text((x, y), ln, font=fh, fill=INK)
        y += 26
    y += 2
    for ln in wrap_px(body, fb, w):
        d.text((x, y), ln, font=fb, fill=INK)
        y += 16
    return y

y_left = lead_block(20, 480, 296,
    "Russian drones hit Kyiv: embassy struck, 8 killed",
    "A Russian drone strike on central Kyiv damaged the German embassy and "
    "killed eight people, Ukraine said, as NATO ministers met in Brussels "
    "and Rubio warned the war risks spilling over.")
y_right = lead_block(524, 480, 296,
    "Kim's first state visit to China in 15 years",
    "Kim Jong Un arrived in Beijing by armoured train for a state visit at "
    "Xi Jinping's invitation, pledging deeper political, economic and "
    "security cooperation.")
map_top = max(y_left, y_right) + 8
rule(20, map_top, 984, width=2)

# ------------------------------------------------------------------- map
d.text((20, map_top + 8),
       "THE DAY ON THE MAP  —  numbered stories pinned where they happened",
       font=font(F_SANS_B, 15), fill=INK)
map_y0 = map_top + 30
map_y1 = map_y0 + 150
pins = [
    (30.5, 50.45, 1),    # Kyiv
    (116.4, 39.9, 3),    # Beijing
    (77.2, 28.6, 7),     # New Delhi
    (-14.0, 20.0, 9),    # Mauritania (inland of the coast)
    (34.5, 31.5, 12),    # Gaza
    (178.0, 52.0, 13),   # Aleutian Islands
    (-97.0, 17.0, 14),   # southern Mexico
    (-59.0, -49.0, 17),  # Falkland Islands
    (-3.7, 40.4, 8),     # Madrid
    (-77.0, 38.9, 11),   # Washington DC
    (100.5, 13.75, 29),  # Bangkok
]
draw_map((20, map_y0, 700, map_y1), pins)
mx, my, mw, mh = 712, map_y0, 292, 150
d.rectangle([mx, my, mx + mw, my + mh], fill=(24, 68, 96), outline=INK, width=2)
for wy in range(my + 88, my + mh, 14):
    for k in range(6):
        x = mx + 8 + k * 48 + (7 if (wy // 14) % 2 else 0)
        d.arc([x, wy, x + 40, wy + 16], 180, 360, fill=(186, 214, 228), width=2)
d.polygon([(mx + 80, my + 76), (mx + 220, my + 76), (mx + 200, my + 102),
           (mx + 100, my + 102)], fill=(120, 72, 40))
d.line([(mx + 150, my + 76), (mx + 150, my + 32)], fill=(60, 40, 24), width=3)
d.polygon([(mx + 150, my + 32), (mx + 196, my + 64), (mx + 150, my + 64)],
          fill=(232, 222, 196))
d.ellipse([mx + 96, my + 104, mx + 112, my + 120], fill=(214, 138, 74),
          outline=(255, 255, 255), width=2)
d.ellipse([mx + 188, my + 104, mx + 204, my + 120], fill=(214, 138, 74),
          outline=(255, 255, 255), width=2)
d.text((mx + 10, my + mh - 22), "9  BOAT SINKS OFF MAURITANIA",
       font=font(F_SANS_B, 13), fill=(255, 255, 255))
idx_top = map_y1 + 8
rule(20, idx_top, 984, width=2)

# ------------------------------------------------------------ story index
STORIES = [
    ("Russian drones hit Kyiv; German embassy hit, 8 killed", "Reuters", "Confirmed"),
    ("Kharkiv bus hub strike kills 14, mayor says", "AP", "Confirmed"),
    ("Kim Jong Un arrives in Beijing by armoured train", "AP", "Confirmed"),
    ("Kim's first state visit to China in 15 years", "AFP", "Confirmed"),
    ("Warren Buffett dies at 96; tributes pour in", "Reuters", "Confirmed"),
    ("Michael Caine dies at 93", "BBC", "Confirmed"),
    ("India passes Delimitation Bill: 850 seats, 33% women", "Reuters", "Confirmed"),
    ("Spain's right wins 184 of 350 seats; Feijoo to govern", "AFP", "Reported"),
    ("Migrant boat sinks off Mauritania; 224 dead", "AP", "Confirmed"),
    ("UN report: Israel committed war crimes in Lebanon", "UN", "Reported"),
    ("US House votes to force release of Epstein files", "AP", "Confirmed"),
    ("Gaza winter storm floods 20,000 tents", "Anadolu", "Developing"),
    ("M7.5 quake off Alaska's Aleutians; tsunami warning", "USGS", "Confirmed"),
    ("M6.8 quake rattles southern Mexico, felt in capital", "Reuters", "Confirmed"),
    ("Two MSF staff killed in Israeli strike on Gaza clinic", "MSF", "Confirmed"),
    ("Bus crash in Myanmar kills at least 24", "AP", "Confirmed"),
    ("Tribunal rejects Argentina bid to halt Falklands drilling", "Reuters", "Confirmed"),
    ("Settlers set fire to churches in West Bank", "AP", "Reported"),
    ("Two Texas mosques set ablaze", "AP", "Reported"),
    ("Schumer survives leadership challenge in US Senate", "AP", "Confirmed"),
    ("Eisenkot close to forming new Israeli coalition", "Reuters", "Reported"),
    ("Canada hit by suspected AI-enabled cyberattacks", "Reuters", "Reported"),
    ("LA warned of life-threatening flash floods", "AP", "Developing"),
    ("India's GDP grows 7.9% in second quarter", "Reuters", "Confirmed"),
    ("Sensex falls 852 points to 83,630", "Reuters", "Confirmed"),
    ("Tata Sons approves Air India cash infusion", "Reuters", "Confirmed"),
    ("India's 700 MW Rawatbhata reactor goes critical", "Reuters", "Confirmed"),
    ("India-New Zealand Test drawn; series ends 0-0", "AP", "Confirmed"),
    ("Thai court upholds Thaksin acquittal", "Reuters", "Confirmed"),
    ("Rubio warns Ukraine war risks spilling over", "AP", "Confirmed"),
    ("Russia says it shot down 850+ Ukrainian drones", "Reuters", "Reported"),
    ("UAE quits Quad group working to end Sudan war", "Reuters", "Confirmed"),
    ("Trump urges $1.5 trillion US military budget", "AP", "Reported"),
    ("California sues Kalshi over sports betting", "Reuters", "Confirmed"),
    ("World's largest wildlife crossing opens in California", "AP", "Confirmed"),
    ("41 elephants die in Botswana reserve", "AP", "Reported"),
    ("November first month 2C above pre-industrial level", "Reuters", "Confirmed"),
    ("BBC orders review of Israel-Palestine coverage", "BBC", "Confirmed"),
    ("Oxford names 'slopaganda' Word of the Year", "OUP", "Confirmed"),
    ("Assad aide extradited from Lebanon to France", "AFP", "Confirmed"),
    ("Saudi coalition destroys missile pad in Yemen", "Reuters", "Reported"),
    ("UK summons Russian diplomat over Kyiv residence damage", "Reuters", "Confirmed"),
    ("Nobel Peace Prize chair denied a new term", "AP", "Reported"),
    ("US adds 76,000 jobs in November, below forecasts", "Reuters", "Confirmed"),
]

d.text((20, idx_top + 8), "44 STORIES  —  THURSDAY 3 DECEMBER 2026",
       font=font(F_SANS_B, 15), fill=INK)
f_num = font(F_SANS_B, 11)
f_txt = font(F_SANS, 11)
f_src = font(F_SANS, 10)
COL_W = 480
ROW_H = 15
half = 22
y0 = idx_top + 32
# shorten any headline that would overflow its one line
for ci in range(2):
    y = y0
    for i in range(half):
        idx = ci * half + i
        head, src, status = STORIES[idx]
        cx = 20 if ci == 0 else 524
        tag = f"{src} · {status}"
        tag_w = d.textlength(tag, font=f_src)
        avail = COL_W - 26 - tag_w - 8
        while d.textlength(head, font=f_txt) > avail and len(head) > 10:
            head = head[: head.rfind(" ")].rstrip() + "…"
        d.text((cx, y), f"{idx + 1:>2}.", font=f_num, fill=RED)
        d.text((cx + 26, y), head, font=f_txt, fill=INK)
        d.text((cx + COL_W - tag_w, y), tag, font=f_src, fill=GREY)
        y += ROW_H
    if ci == 0:
        d.line([(512, y0), (512, y)], fill=(200, 196, 184), width=1)

# ------------------------------------------------------------------ footer
rule(20, 994, 984, width=2)
d.text((512, 1000),
       "Sources: Reuters · AP · AFP · BBC · Anadolu · Arab News · USGS · MSF · UN · OUP — all stories reported 3 December 2026",
       font=font(F_SANS, 11), fill=GREY, anchor="ma")

img.save("entry.png", optimize=True)
print("saved entry.png, index ends at y =", y0 + half * ROW_H)
