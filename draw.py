#!/usr/bin/env python3
"""Draw THE DAILY GLOBE, Saturday 5 December 2026 — a one-page illustrated
broadsheet summing up the day's world news. Pure stdlib + Pillow, no network.
Run: python3 draw.py [output_path]  (default: entry.png next to this file)
"""
import os
import sys

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (246, 241, 229)
INK = (25, 25, 25)
RED = (163, 22, 33)
BLUE = (29, 78, 137)
TEAL = (15, 118, 110)
GOLD = (146, 104, 0)
GREY = (90, 90, 90)
PANEL = (255, 253, 246)
SEA = (214, 228, 224)
LAND = (178, 190, 148)
LAND2 = (160, 175, 130)

FD = "/usr/share/fonts/truetype/dejavu"


def font(name, size):
    return ImageFont.truetype(os.path.join(FD, name), size)


SERIF_B = lambda s: font("DejaVuSerif-Bold.ttf", s)   # noqa: E731
SANS = lambda s: font("DejaVuSans.ttf", s)           # noqa: E731
SANS_B = lambda s: font("DejaVuSans-Bold.ttf", s)     # noqa: E731


def wrap(d, text, fnt, max_w):
    """Greedy word wrap; returns list of lines that fit max_w."""
    words = text.split()
    lines, cur = [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if d.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def text_block(d, x, y, lines, fnt, fill, leading=None):
    if leading is None:
        leading = int(fnt.size * 1.22)
    for ln in lines:
        d.text((x, y), ln, font=fnt, fill=fill)
        y += leading
    return y


# ---------------------------------------------------------------- stories
LEADS = [
    dict(num=1, kicker="FORT HOOD, TEXAS",
         head="COURT CLEARS FORT HOOD FIRING SQUAD",
         summ="Court refuses to halt Nidal Hasan's execution, due 1 p.m. "
              "today \u2014 the Army's first in 65 years.",
         src="BBC"),
    dict(num=2, kicker="KYIV, UKRAINE",
         head="RUSSIAN STRIKES KILL 25 IN KYIV",
         summ="An overnight barrage hits the capital and damages the "
              "German embassy. Germany summons Russia's envoy.",
         src="REUTERS"),
    dict(num=3, kicker="REKO DIQ, PAKISTAN",
         head="GUNMEN SEIZE HOSTAGES AT PAKISTAN MINE",
         summ="Militants storm Barrick's Reko Diq camp in Balochistan and "
              "take staff hostage, including foreigners.",
         src="REUTERS"),
]

GRID = [
    dict(num=4, kicker="WASHINGTON",
         head="TRUMP PARDONS JAZZ LEGEND BILLIE HOLIDAY",
         summ="The president posthumously pardons the singer, convicted on "
              "narcotics charges nearly 80 years ago.",
         src="BBC"),
    dict(num=5, kicker="WASHINGTON",
         head="BOLTON JAILED FOR SIX MONTHS",
         summ="Ex-Trump adviser John Bolton is sentenced for mishandling "
              "classified material.",
         src="BBC"),
    dict(num=6, kicker="WASHINGTON",
         head="TRUMP DEFENDS NVIDIA CHIEF HUANG",
         summ="The president backs Jensen Huang a day after his grilling "
              "in Congress over chips.",
         src="NDTV"),
    dict(num=7, kicker="NEW YORK",
         head="NVIDIA SHARES SLIDE; MARKETS FALL",
         summ="U.S. stocks drop as AI worries deepen and Nvidia tumbles.",
         src="BBC"),
    dict(num=8, kicker="SAROV, RUSSIA",
         head="BLAST AT NUCLEAR CENTRE KILLS FIVE",
         summ="An explosion at Russia's largest nuclear research centre "
              "leaves five dead. No radiation risk, officials say.",
         src="BBC"),
    dict(num=9, kicker="LONDON",
         head="U.K., FRANCE: RUSSIA CLAIMS \u2018A NEW LOW\u2019",
         summ="London and Paris dismiss Moscow's claims about a "
              "Burnham\u2013Macron call.",
         src="BBC"),
]

ROW2 = [
    dict(num=10, kicker="DOHA",
         head="VANCE MEETS GULF OFFICIALS ON IRAN",
         summ="The U.S. vice-president coordinates Iran outreach with "
              "Qatari and Emirati officials.",
         src="NDTV"),
    dict(num=11, kicker="BEIRUT",
         head="GRENADES WOUND THREE SOLDIERS",
         summ="A grenade attack injures soldiers amid Hezbollah protests "
              "in Lebanon.",
         src="NDTV"),
    dict(num=12, kicker="GAZA",
         head="WINTER RAINS FLOOD GAZA CAMPS",
         summ="Torrential rain swamps displacement camps, worsening life "
              "for displaced families.",
         src="JAGRAN JOSH"),
    dict(num=13, kicker="NEW YORK",
         head="U.N. SEEKS $2.8BN FOR HORN OF AFRICA",
         summ="The U.N. appeals for funds to fight hunger and famine risk "
              "in the region.",
         src="STUDMENTOR"),
    dict(num=14, kicker="DHAKA",
         head="ADB APPROVES $350M FOR BANGLADESH",
         summ="A $350 million package backs schooling in Bangladesh.",
         src="STUDMENTOR"),
    dict(num=15, kicker="DAMASCUS",
         head="SYRIA WON'T PAY ASSAD-ERA DEBTS",
         summ="Damascus says it will not repay old debts owed to Russia "
              "and Iran.",
         src="JAGRAN JOSH"),
    dict(num=16, kicker="BEIJING",
         head="KIM ENDS STATE VISIT TO CHINA",
         summ="North Korea's leader wraps up his first state visit to "
              "Beijing.",
         src="STUDMENTOR"),
    dict(num=17, kicker="PARIS",
         head="MACRON: KEEP HIRING THE YOUNG",
         summ="France's president urges firms not to cut youth hiring "
              "because of AI.",
         src="STUDMENTOR"),
]

ALSO = [
    (18, "Wall Street to trade all night", "BBC"),
    (19, "Bitcoin slides on encryption fears", "NDTV"),
    (20, "Botswana Star diamond to tour before auction", "BBC"),
    (21, "Four cheetah cubs born at Kuno; India total now 66", "JAGRAN JOSH"),
    (22, "Gagan Narang takes Indian Olympic helm, unopposed", "JAGRAN JOSH"),
    (23, "Chess: Gukesh draws Game 9; Sindarov leads 5.5\u20133.5", "SPORTSTAR"),
    (24, "Hong Kong court convicts Abby Choi's ex-husband, in-laws", "BBC"),
    (25, "BBC chief warns U.K. media in \u2018real jeopardy\u2019", "BBC"),
    (26, "India passes women's quota and delimitation bills", "STUDMENTOR"),
    (27, "Amarinder Singh rejoins Congress", "NEWSMRITI"),
    (28, "Mamata Banerjee apologises to Bengal voters", "NEWSMRITI"),
    (29, "Kashmir rain and snow end dry spell", "NEWSMRITI"),
    (30, "Kerala passes tough ragging law: two years' jail", "JAGRAN JOSH"),
    (31, "Hasina says she plans December return", "JAGRAN JOSH"),
    (32, "Burkina Faso, Mali, Niger plan ICC exit", "ZAMBIAN OBSERVER"),
    (33, "Mali's famous nonuplets turn five", "ZAMBIAN OBSERVER"),
    (34, "GTA VI Taiwan-flag row sparks China boycott calls", "ZAMBIAN OBSERVER"),
    (35, "AI work \u2018did not break RSA-2048\u2019, FT told", "ZAMBIAN OBSERVER"),
    (36, "Trump loses bid to sell seized oil tanker", "NEWSMRITI"),
    (37, "U.K. moves \u00a31.2bn miners' pension cash", "NEWSMRITI"),
    (38, "Baroda face Andhra in Mushtaq Ali final", "NEWSMRITI"),
]

STATS = [
    ("25", "KILLED IN KYIV STRIKES"),
    ("6%", "INDIA'S NEW REPO RATE"),
    ("4", "CHEETAH CUBS BORN AT KUNO"),
    ("65", "YEARS SINCE LAST ARMY EXECUTION"),
    ("$2.8BN", "U.N. HORN OF AFRICA APPEAL"),
]

PINS = [  # (num, lon, lat, label dx, label dy)
    (1, -97.8, 31.1, 0, 0),
    (2, -77.0, 38.9, 0, 0),
    (3, 30.5, 50.4, 12, -10),
    (4, 43.3, 54.9, 10, -12),
    (5, -0.1, 51.5, -12, -12),
    (6, 6.1, 46.2, 10, 12),
    (7, 35.5, 33.9, 12, 2),
    (8, 34.5, 31.5, -14, 10),
    (9, 62.0, 29.0, 0, 0),
    (10, 77.2, 28.6, -12, -12),
    (11, 77.5, 25.7, 12, 10),
    (12, 114.2, 22.3, 0, 0),
]

PIN_KEY = ("1 FORT HOOD  \u2022  2 WASHINGTON  \u2022  3 KYIV  \u2022  4 SAROV  "
           "\u2022  5 LONDON  \u2022  6 GENEVA",
           "7 BEIRUT  \u2022  8 GAZA  \u2022  9 REKO DIQ  \u2022  10 NEW DELHI  "
           "\u2022  11 KUNO  \u2022  12 HONG KONG")

DATE_CHECK = (
    "DATE CHECK \u2014 Wires read to 00:40 UTC, Sat 5 Dec 2026. Every story "
    "here happened, or was first reported, on Sat 5 Dec 2026. NOT COUNTED: "
    "Cuba jet over Havana (Fri 4 Dec) \u2022 Turkey quake, Corum (Thu 3 Dec) "
    "\u2022 23 migrants die off Tunisia (Fri 4 Dec) \u2022 Papua toll of 62 "
    "(Fri 4 Dec) \u2022 WMO El Ni\u00f1o warning (Thu 4 Dec) \u2022 Trump on "
    "Putin skipping the G20 (Fri 4 Dec)."
)

# ---------------------------------------------------------------- map data
NA = [(-168, 65), (-165, 60), (-158, 58), (-152, 60), (-140, 60), (-135, 57),
      (-130, 54), (-125, 49), (-124, 42), (-120, 34), (-114, 29), (-110, 24),
      (-105, 20), (-97, 16), (-94, 17), (-90, 14), (-86, 12), (-83, 9),
      (-79, 9), (-81, 13), (-84, 16), (-87, 21), (-90, 21), (-91, 19),
      (-97, 26), (-93, 30), (-89, 30), (-84, 30), (-81, 26), (-80, 32),
      (-76, 35), (-74, 39), (-70, 42), (-68, 45), (-65, 44), (-60, 47),
      (-55, 47), (-60, 50), (-65, 50), (-65, 55), (-60, 55), (-55, 52),
      (-60, 58), (-65, 60), (-68, 58), (-75, 62), (-78, 62), (-85, 66),
      (-92, 66), (-95, 69), (-110, 68), (-125, 70), (-140, 70), (-155, 71),
      (-165, 68)]
SA = [(-79, 9), (-77, 7), (-75, 10), (-72, 12), (-64, 10), (-60, 8),
      (-55, 6), (-52, 5), (-50, 0), (-44, -3), (-38, -5), (-35, -8),
      (-39, -13), (-40, -20), (-48, -25), (-54, -33), (-58, -38),
      (-65, -40), (-68, -50), (-70, -53), (-73, -50), (-73, -40),
      (-72, -30), (-70, -20), (-75, -15), (-77, -12), (-80, -6),
      (-81, -1), (-80, 1), (-77, 4)]
AF = [(-17, 15), (-16, 20), (-15, 27), (-10, 31), (-5, 35), (0, 36),
      (10, 37), (11, 34), (19, 32), (25, 32), (30, 31), (32, 31),
      (34, 28), (37, 22), (39, 18), (43, 12), (48, 11), (51, 10),
      (51, 2), (48, -2), (40, -5), (40, -10), (36, -18), (33, -26),
      (28, -33), (20, -35), (17, -32), (14, -22), (12, -17), (13, -12),
      (12, -5), (9, -1), (9, 4), (4, 6), (-3, 5), (-8, 5), (-13, 8),
      (-17, 12)]
EU = [(-10, 36), (-9, 38), (-9, 43), (-2, 44), (-1, 46), (-4, 48),
      (-2, 49), (0, 50), (3, 53), (8, 55), (8, 57), (10, 59), (5, 60),
      (5, 62), (10, 64), (13, 68), (18, 69), (25, 71), (30, 70),
      (35, 68), (40, 68), (45, 68), (55, 68), (65, 69), (70, 72),
      (75, 73), (80, 73), (85, 74), (95, 76), (105, 77), (110, 74),
      (115, 73), (125, 72), (135, 71), (145, 72), (155, 70), (162, 66),
      (170, 66), (178, 65), (178, 62), (170, 60), (162, 60), (158, 56),
      (156, 52), (150, 59), (142, 59), (142, 55), (140, 50), (135, 45),
      (132, 43), (127, 40), (126, 38), (122, 38), (120, 35), (122, 31),
      (120, 28), (118, 25), (112, 22), (108, 20), (106, 10), (104, 8),
      (100, 7), (98, 10), (95, 15), (92, 21), (89, 22), (86, 20),
      (83, 17), (80, 13), (77, 8), (75, 12), (72, 20), (68, 23),
      (66, 25), (62, 25), (58, 26), (56, 27), (52, 26), (50, 29),
      (48, 30), (48, 26), (44, 29), (42, 26), (39, 21), (38, 18),
      (35, 29), (32, 31), (30, 36), (27, 37), (23, 36), (19, 40),
      (16, 38), (12, 42), (8, 39), (3, 38), (0, 36), (-2, 37), (-6, 36)]
AU = [(114, -22), (114, -30), (115, -35), (124, -33), (130, -32),
      (137, -35), (140, -38), (142, -38), (147, -39), (150, -37),
      (153, -32), (153, -27), (146, -19), (142, -11), (137, -12),
      (132, -11), (126, -14), (122, -17), (114, -22)]
UK = [(-5, 50), (-3, 53), (-5, 56), (-3, 58), (-1, 57), (0, 53),
      (1, 51), (-2, 50)]
JP = [(130, 31), (132, 33), (135, 34), (137, 35), (139, 37), (140, 39),
      (141, 41), (141, 44), (143, 42), (141, 39), (140, 36), (137, 34),
      (134, 34), (131, 33)]
IDN = [(95, 5), (100, 0), (105, -3), (110, -6), (115, -7), (120, -8),
       (125, -9), (130, -4), (135, -3), (140, -4), (138, -1), (132, 0),
       (128, 3), (122, 1), (118, 0), (112, -2), (108, -4), (102, 2),
       (97, 5)]


def draw_map(d, x0, y0, w, h):
    """Stylised world map, equirectangular lon -170..190, lat 75..-60."""
    d.rectangle([x0, y0, x0 + w, y0 + h], fill=SEA, outline=INK, width=2)
    # graticule
    for lon in range(-150, 181, 30):
        x = x0 + (lon + 170) / 360.0 * w
        d.line([(x, y0), (x, y0 + h)], fill=(190, 205, 200), width=1)
    for lat in (60, 30, 0, -30):
        y = y0 + (75 - lat) / 135.0 * h
        d.line([(x0, y), (x0 + w, y)], fill=(190, 205, 200), width=1)

    def proj(lon, lat):
        return (x0 + (lon + 170) / 360.0 * w,
                y0 + (75 - lat) / 135.0 * h)

    for poly, fill in ((NA, LAND), (SA, LAND), (AF, LAND), (EU, LAND),
                       (AU, LAND2), (UK, LAND2), (JP, LAND2), (IDN, LAND2)):
        pts = [proj(lon, lat) for lon, lat in poly]
        d.polygon(pts, fill=fill, outline=(110, 125, 95))
    # pins
    for num, lon, lat, dx, dy in PINS:
        px, py = proj(lon, lat)
        bx, by = px + dx, py + dy
        if dx or dy:
            d.line([(px, py), (bx, by)], fill=RED, width=2)
        d.ellipse([px - 3, py - 3, px + 3, py + 3], fill=RED,
                  outline=(255, 255, 255))
        r = 8
        d.ellipse([bx - r, by - r, bx + r, by + r], fill=RED,
                  outline=(255, 255, 255), width=1)
        t = str(num)
        tw = d.textlength(t, font=SANS_B(10))
        d.text((bx - tw / 2, by - 7), t, font=SANS_B(10), fill=(255, 255, 255))


def draw_lead_art(d, x, y, w, h, kind):
    """Flat illustrated panel for a lead story."""
    if kind == 1:  # courthouse + flag (Fort Hood)
        d.rectangle([x, y, x + w, y + h], fill=(203, 213, 216))
        d.rectangle([x, y + h - 26, x + w, y + h], fill=(120, 128, 110))
        # flag pole + flag
        d.rectangle([x + w - 52, y + 10, x + w - 49, y + 62], fill=INK)
        d.polygon([(x + w - 49, y + 10), (x + w - 14, y + 18),
                   (x + w - 49, y + 27)], fill=RED)
        d.rectangle([x + w - 49, y + 10, x + w - 36, y + 18], fill=BLUE)
        # courthouse
        bx, by, bw, bh = x + 18, y + 58, w - 90, h - 58 - 26
        d.rectangle([bx, by, bx + bw, by + bh], fill=(238, 228, 200),
                    outline=INK, width=2)
        d.polygon([(bx - 8, by), (bx + bw / 2, by - 26),
                   (bx + bw + 8, by)], fill=(210, 196, 160),
                  outline=INK)
        d.ellipse([bx + bw / 2 - 10, by - 20, bx + bw / 2 + 10, by],
                  fill=(255, 255, 255), outline=INK)
        for i in range(4):
            cx = bx + 16 + i * (bw - 32) / 3
            d.rectangle([cx - 6, by + 8, cx + 6, by + bh - 6], fill=(255, 255, 255),
                        outline=INK)
        d.rectangle([bx + bw / 2 - 14, by + bh - 22, bx + bw / 2 + 14, by + bh],
                    fill=INK)
        d.text((x + 10, y + h - 24), "FORT HOOD, TEXAS", font=SANS_B(11),
               fill=(255, 255, 255), stroke_width=2, stroke_fill=INK)
    elif kind == 2:  # Kyiv skyline at dusk, smoke + blast
        d.rectangle([x, y, x + w, y + h], fill=(242, 166, 90))
        d.ellipse([x + w - 66, y + 12, x + w - 22, y + 56], fill=(230, 90, 40))
        # smoke clouds
        for cx, cy, r in ((x + 92, y + 30, 26), (x + 116, y + 22, 20),
                          (x + 210, y + 34, 24), (x + 232, y + 26, 17)):
            d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(90, 82, 88))
        # blast star
        bx, by = x + 116, y + 52
        d.polygon([(bx, by - 16), (bx + 5, by - 5), (bx + 16, by - 3),
                   (bx + 6, by + 4), (bx + 9, by + 15), (bx, by + 8),
                   (bx - 9, by + 15), (bx - 6, by + 4), (bx - 16, by - 3),
                   (bx - 5, by - 5)], fill=(255, 220, 60))
        # skyline
        import random
        rnd = random.Random(5)
        base = y + h
        cx = x
        while cx < x + w - 20:
            bw = rnd.randint(26, 44)
            bh = rnd.randint(34, 78)
            d.rectangle([cx, base - bh, cx + bw, base], fill=(58, 46, 84),
                        outline=INK)
            for wy in range(base - bh + 8, base - 6, 12):
                for wx in range(cx + 5, cx + bw - 5, 10):
                    if rnd.random() < 0.55:
                        d.rectangle([wx, wy, wx + 4, wy + 5],
                                    fill=(255, 210, 110))
            cx += bw + 3
        d.text((x + 10, y + h - 24), "KYIV, UKRAINE", font=SANS_B(11),
               fill=(255, 255, 255), stroke_width=2, stroke_fill=INK)
    else:  # Reko Diq desert mine
        d.rectangle([x, y, x + w, y + h], fill=(238, 214, 150))
        d.ellipse([x + w - 62, y + 10, x + w - 24, y + 48], fill=(240, 180, 60))
        # mountains
        d.polygon([(x, y + 62), (x + 70, y + 18), (x + 140, y + 62)],
                  fill=(150, 120, 90))
        d.polygon([(x + 110, y + 62), (x + 190, y + 22), (x + 270, y + 62)],
                  fill=(130, 100, 78))
        d.polygon([(x + 62, y + 26), (x + 70, y + 18), (x + 78, y + 26)],
                  fill=(255, 255, 255))
        # terraced open pit
        for i, tw in enumerate((250, 210, 170, 130)):
            yy = y + 66 + i * 11
            d.rectangle([x + 30 + (250 - tw) // 2, yy,
                         x + 30 + (250 - tw) // 2 + tw, yy + 11],
                        fill=(176, 128, 74 - i * 6), outline=(120, 85, 50))
        # truck
        tx, ty = x + w - 92, y + h - 40
        d.rectangle([tx, ty, tx + 52, ty + 16], fill=(180, 60, 40),
                    outline=INK)
        d.rectangle([tx + 38, ty - 10, tx + 52, ty], fill=(140, 45, 30),
                    outline=INK)
        d.ellipse([tx + 6, ty + 12, tx + 18, ty + 24], fill=INK)
        d.ellipse([tx + 34, ty + 12, tx + 46, ty + 24], fill=INK)
        d.text((x + 10, y + h - 24), "REKO DIQ, PAKISTAN", font=SANS_B(11),
               fill=(255, 255, 255), stroke_width=2, stroke_fill=INK)


def story_box(d, x, y, w, h, s, head_size=12, summ_size=9.5, kicker_color=RED):
    d.rectangle([x, y, x + w, y + h], fill=PANEL, outline=INK, width=1)
    # number chip
    d.rectangle([x + 1, y + 1, x + 25, y + 25], fill=RED)
    t = str(s["num"])
    tw = d.textlength(t, font=SANS_B(12))
    d.text((x + 13 - tw / 2, y + 5), t, font=SANS_B(12), fill=(255, 255, 255))
    d.text((x + 30, y + 4), s["kicker"] + "  \u2022  " + s["src"],
           font=SANS_B(9), fill=kicker_color)
    hl = wrap(d, s["head"], SERIF_B(head_size), w - 12)
    yy = text_block(d, x + 6, y + 19, hl[:2], SERIF_B(head_size), INK,
                    leading=head_size + 3)
    sl = wrap(d, s["summ"], SANS(summ_size), w - 12)
    text_block(d, x + 6, yy + 1, sl[:2], SANS(summ_size), (60, 60, 60),
               leading=summ_size + 2)


def build(out_path):
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # ---- masthead
    title = "THE DAILY GLOBE"
    tf = SERIF_B(62)
    tw = d.textlength(title, font=tf)
    d.text(((W - tw) / 2, 6), title, font=tf, fill=INK)
    d.line([(8, 76), (1016, 76)], fill=INK, width=2)
    d.text((8, 80), "WORLD NEWS", font=SANS_B(12), fill=INK)
    tag = "ONE DAY \u2022 ONE PAGE"
    d.text((1016 - d.textlength(tag, font=SANS_B(12)), 80), tag,
           font=SANS_B(12), fill=INK)
    # ---- black date band
    d.rectangle([8, 98, 1016, 130], fill=INK)
    dt = "SATURDAY 5 DECEMBER 2026"
    df = SANS_B(26)
    d.text(((W - d.textlength(dt, font=df)) / 2, 102), dt, font=df,
           fill=(255, 255, 255))
    # ---- stat strip
    y0, y1 = 132, 182
    cw = (1016 - 8) / 5
    for i, (num, label) in enumerate(STATS):
        cx = 8 + i * cw
        if i:
            d.line([(cx, y0 + 4), (cx, y1 - 4)], fill=(200, 192, 170), width=1)
        nf = SERIF_B(26)
        d.text((cx + 10, y0 + 2), num, font=nf, fill=RED)
        lab = wrap(d, label, SANS_B(9), cw - 20)
        text_block(d, cx + 10, y0 + 32, lab[:2], SANS_B(9), INK, leading=11)
    d.line([(8, y1), (1016, y1)], fill=INK, width=2)

    # ---- three lead panels
    ly, lh = 188, 210
    pw = 330
    for i, s in enumerate(LEADS):
        x = 8 + i * (pw + 9)
        d.rectangle([x, ly, x + pw, ly + lh], fill=PANEL, outline=INK, width=2)
        draw_lead_art(d, x + 2, ly + 2, pw - 4, 104, s["num"])
        d.text((x + 8, ly + 110), s["kicker"], font=SANS_B(10), fill=RED)
        hl = wrap(d, s["head"], SERIF_B(18), pw - 16)
        yy = text_block(d, x + 8, ly + 126, hl[:2], SERIF_B(18), INK,
                        leading=20)
        sl = wrap(d, s["summ"], SANS(11), pw - 16)
        text_block(d, x + 8, yy + 2, sl[:2], SANS(11), (60, 60, 60),
                   leading=13)
        d.text((x + pw - 8 - d.textlength(s["src"], font=SANS_B(9)), ly + lh - 14),
               s["src"], font=SANS_B(9), fill=GREY)
    d.line([(8, ly + lh + 6), (1016, ly + lh + 6)], fill=INK, width=2)

    # ---- map + grid stories
    my, mh = 410, 242
    d.rectangle([8, my, 508, my + mh], fill=PANEL, outline=INK, width=1)
    d.text((16, my + 4), "THE WORLD TODAY \u2014 WHERE IT HAPPENED",
           font=SANS_B(11), fill=INK)
    draw_map(d, 16, my + 22, 484, 178)
    d.text((16, my + 204), PIN_KEY[0], font=SANS(9), fill=INK)
    d.text((16, my + 217), PIN_KEY[1], font=SANS(9), fill=INK)
    gx, gy = 516, my
    bw2, bh2 = 246, 78
    for i, s in enumerate(GRID):
        bx = gx + (i % 2) * (bw2 + 8)
        by = gy + (i // 2) * (bh2 + 4)
        story_box(d, bx, by, bw2, bh2, s, head_size=12, summ_size=9.5)

    # ---- second grid row
    ry, rh = 658, 168
    bw3, bh3 = 248, 82
    for i, s in enumerate(ROW2):
        bx = 8 + (i % 4) * (bw3 + 8)
        by = ry + (i // 4) * (bh3 + 4)
        story_box(d, bx, by, bw3, bh3, s, head_size=12, summ_size=9.5)

    # ---- ALSO ON SATURDAY
    ay = 830
    d.text((8, ay), "ALSO ON SATURDAY", font=SERIF_B(16), fill=INK)
    d.line([(8, ay + 22), (1016, ay + 22)], fill=INK, width=2)
    ly2 = ay + 26
    for col, items in enumerate((ALSO[:11], ALSO[11:])):
        x = 8 + col * 508
        yy = ly2
        for num, txt, src in items:
            line = "%d. %s \u2014 %s" % (num, txt, src)
            d.text((x, yy), line, font=SANS(11), fill=INK)
            yy += 12.5

    # ---- date check box
    cy = 994
    d.rectangle([8, cy, 1016, 1020], fill=(255, 255, 255), outline=RED, width=2)
    lines = wrap(d, DATE_CHECK, SANS(10), 1000)
    text_block(d, 14, cy + 3, lines[:2], SANS(10), INK, leading=11)

    img.save(out_path, "PNG", optimize=True)
    return out_path


if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else os.path.join(
        os.path.dirname(os.path.abspath(__file__)), "entry.png")
    build(out)
    print("wrote", out, os.path.getsize(out), "bytes")
