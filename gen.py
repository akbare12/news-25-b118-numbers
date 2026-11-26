"""Render entry.png (1024x1024) for news-image-20261125, account b118-numbers.

50 stories from Wednesday, November 25, 2026:
3 heroes + 10 cards + 37 ALSO items. 6-cell number strip. 13-pin map.
Build-time only (PIL). main.py stays stdlib-only.
"""
import os

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")

FD = "/usr/share/fonts/truetype/dejavu"
SERIF_B = os.path.join(FD, "DejaVuSerif-Bold.ttf")
SANS = os.path.join(FD, "DejaVuSans.ttf")
SANS_B = os.path.join(FD, "DejaVuSans-Bold.ttf")


def font(path, size):
    return ImageFont.truetype(path, size)


def fit(draw, text, path, size, max_w, min_size=7):
    """Largest font size <= size whose text fits max_w."""
    s = size
    while s > min_size:
        f = font(path, s)
        if draw.textlength(text, font=f) <= max_w:
            return f
        s -= 1
    return font(path, min_size)


def wrap(draw, text, f, max_w):
    """Greedy word wrap; returns list of lines."""
    lines, cur = [], ""
    for word in text.split(" "):
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=f) <= max_w or not cur:
            cur = trial
        else:
            lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def badge(draw, x, y, text, fg=(255, 255, 255), bg=(178, 34, 34), f=None):
    """Number badge measured from text length + padding, inset >=4px.

    Returns (x0, y0, x1, y1). Caller asserts it sits fully inside its card.
    """
    f = f or font(SANS_B, 13)
    tw = draw.textlength(text, font=f)
    pad_x, pad_y = 6, 3
    bw = int(tw) + pad_x * 2
    bh = f.size + pad_y * 2
    draw.rounded_rectangle([x, y, x + bw, y + bh], radius=4, fill=bg)
    draw.text((x + pad_x, y + pad_y), text, font=f, fill=fg)
    return (x, y, x + bw, y + bh)


def chip(draw, x, y, letter):
    """Certainty chip: C = confirmed, R = reported, CL = claimed."""
    colors = {"C": (27, 120, 55), "R": (176, 118, 0), "CL": (150, 40, 40)}
    f = font(SANS_B, 10)
    tw = draw.textlength(letter, font=f)
    bw = int(tw) + 10
    bh = 16
    draw.rounded_rectangle([x, y, x + bw, y + bh], radius=3,
                           fill=colors[letter])
    draw.text((x + 5, y + 2), letter, font=f, fill=(255, 255, 255))
    return bw


# ---------------------------------------------------------------- data
HEROES = [
    {
        "kicker": "TRADE WAR",
        "badge": "20%",
        "title": "TRUMP HITS 14 TRADING PARTNERS WITH NEW TARIFFS — CHINA 20%",
        "why": "WHY IT MATTERS: Biggest US trade move of the year, a day before Thanksgiving.",
        "cert": "C",
        "scene": "tariffs",
    },
    {
        "kicker": "MARKETS",
        "badge": "-6.16%",
        "title": "KOSPI CRASHES 6.16% AS AI-CHIP SELLOFF SWEEPS ASIA",
        "why": "WHY IT MATTERS: Samsung -9.9%, SK Hynix -11.1%; foreigners sold KRW 1.95tn.",
        "cert": "C",
        "scene": "kospi",
    },
    {
        "kicker": "SPACE",
        "badge": "1ST",
        "title": "FIRST FOREIGN ASTRONAUT BOARDS CHINA'S TIANGONG STATION",
        "why": "WHY IT MATTERS: Pakistan's Muhammad Zeeshan Ali, 40, joins the crew for 5–10 days.",
        "cert": "C",
        "scene": "shenzhou",
    },
]

CARDS = [
    ("GAZA", "4 DEAD", "Hamas security chief killed in Gaza strike",
     "Abuelouf, wife + 2 daughters, Shati camp", "C", "gaza"),
    ("CAIRO", "31", "Fuel tanker explodes in Cairo, 31 killed",
     "Ring Road, Giza; 27 vehicles burned", "R", "cairo"),
    ("CARTAGENA", "76", "76 hostages freed in supermarket siege",
     "Exito store, 18-hour standoff ends", "C", "cartagena"),
    ("SOLOMON IS.", "$740M", "Australia signs $740m security treaty",
     "Defence partner of choice, 10 years", "C", "solomon"),
    ("IOWA", "9,500 LBS", "Army detonates 5 tons of toxic explosive",
     "Lead azide stockpile, no lead detected", "C", "iowa"),
    ("MADRID", "90 DAYS", "Abrego Garcia lands in Spain a free man",
     "Tourist visa; 'leaving with my freedom'", "C", "madrid"),
    ("NVIDIA", "-3.9%", "S&P puts Nvidia on downgrade watch",
     "NVDA $149.30; -38% since Oct peak", "C", "nvidia"),
    ("NEW YORK", "100TH", "Macy's parade postponed, first in 100 yrs",
     "Nor'easter winds ground the balloons", "C", "macys"),
    ("BOGOR", "9 DEAD", "9 dead, 17 trapped in flooded gold mine",
     "100-m shaft, Pongkor; 11 escaped", "R", "bogor"),
    ("US ECONOMY", "+4.3%", "US GDP jumps 4.3% in Q3",
     "Core inflation 3.3%; confidence surges", "C", "gdp"),
]

STRIP = [
    ("20%", "CHINA TARIFF"),
    ("-6.16%", "KOSPI"),
    ("31", "DEAD IN CAIRO FIRE"),
    ("76", "HOSTAGES FREED"),
    ("9,500 LBS", "IOWA BLAST"),
    ("$740M", "SOLOMON TREATY"),
]

ALSO = [
    ("C", "S&P 500 slips 0.25% on tariff news"),
    ("C", "Taiex falls 4.8% in Asia selloff"),
    ("C", "Nikkei drops 2.8%"),
    ("C", "Samsung closes 170,700 won, -9.9%"),
    ("C", "SK Hynix closes 1,030,000 won, -11.1%"),
    ("C", "Kospi loses 308.52 pts to 4,697.51"),
    ("C", "Circuit breaker trips at 09:08 in Seoul"),
    ("R", "China tariff could rise to 40% if truce ends 10 Jan"),
    ("C", "EU faces 15% tariff cap"),
    ("C", "Vietnam 20%, or 35% if talks fail"),
    ("C", "India 17%, or 25% if talks fail"),
    ("C", "Indonesia, Malaysia, Thailand, Bangladesh, Cambodia 18%"),
    ("C", "Singapore faces 10% tariff"),
    ("C", "Mexico and Norway excluded for now"),
    ("C", "Brazil Embraer jets hit with 10% tariff"),
    ("C", "Tariffs follow 8-month Section 301 probe"),
    ("C", "Public hearing set for 25 January"),
    ("R", "62% of voters say tariffs hurt the economy"),
    ("C", "Shenzhou-24 lifts off 08:18 Beijing time"),
    ("C", "Capsule docks 11:56, crew enters 06:35 GMT"),
    ("C", "Tang Hongbo makes 3rd Tiangong visit"),
    ("C", "Wu Yi flies to space for first time"),
    ("C", "Ali returns aboard Shenzhou-23 in 5-10 days"),
    ("C", "China's 18th crewed spaceflight"),
    ("R", "Gaza strike is 2nd Hamas security killing in 24 hours"),
    ("R", "Second Gaza strike kills 1 in Karama"),
    ("R", "Cairo fire spreads to 27 vehicles"),
    ("R", "39 ambulances sent, 21 injured in Cairo"),
    ("C", "Cartagena: 1 captor killed, 4 arrested"),
    ("C", "Cartagena airport flights briefly suspended"),
    ("C", "Treaty: $670m grants + $70m loans"),
    ("C", "Treaty bars any foreign military base"),
    ("C", "Iowa blast: 68 barrels, 5 tons of lead azide"),
    ("C", "EPA finds 0.0 ug/m3 lead after Iowa blast"),
    ("C", "Abrego Garcia enters Spain on 90-day tourist visa"),
    ("C", "Nvidia market value falls to $3.6tn from $5tn+"),
    ("C", "Macy's parade moved to Sat 28 Nov, 08:30 ET"),
]

# 13 pins: (number, name, lon, lat, nudge dx, dy for crowded spots)
PINS = [
    (1, "Washington", -77.0, 38.9, 14, 10),
    (2, "Seoul", 127.0, 37.5, 0, 0),
    (3, "Jiuquan", 98.5, 39.7, 0, 0),
    (4, "Taipei", 121.5, 25.0, 0, 0),
    (5, "Tokyo", 139.7, 35.7, 0, 0),
    (6, "Gaza", 34.5, 31.5, 0, 0),
    (7, "Cairo", 31.2, 30.0, 12, 12),
    (8, "Cartagena", -75.5, 10.4, 0, 0),
    (9, "New York", -74.0, 40.7, -14, -10),
    (10, "Madrid", -3.7, 40.4, 0, 0),
    (11, "Bogor", 106.8, -6.6, 0, 0),
    (12, "Iowa", -93.5, 41.6, 0, 0),
    (13, "Honiara", 160.0, -9.4, 0, 0),
]

NAVY = (14, 42, 71)
RED = (178, 34, 34)
INK = (20, 20, 20)
MUTED = (90, 90, 90)
LINE = (200, 200, 200)

# ---------------------------------------------------------------- scenes
# Every scene is drawn on its own layer exactly the size of its box,
# then pasted once -- nothing can bleed outside its box.


def layer(w, h, bg):
    img = Image.new("RGB", (w, h), bg)
    return img, ImageDraw.Draw(img)


def scene_tariffs(w, h):
    img, d = layer(w, h, (233, 240, 247))
    d.rectangle([0, h - 26, w, h], fill=(120, 140, 160))  # dock
    d.rectangle([0, h - 26, w, h - 22], fill=(90, 110, 130))
    cols = [(178, 34, 34), (30, 90, 140), (220, 140, 30), (40, 120, 70)]
    # stacked containers
    for row in range(3):
        y0 = h - 30 - (row + 1) * 16
        for i in range(6):
            x0 = 8 + i * 52 + (row % 2) * 10
            if x0 + 48 > w:
                continue
            d.rectangle([x0, y0, x0 + 48, y0 + 14],
                        fill=cols[(i + row) % 4], outline=(255, 255, 255))
    # crane
    d.line([(w - 40, 6), (w - 40, h - 30)], fill=(60, 60, 60), width=4)
    d.line([(w - 40, 6), (w - 110, 6)], fill=(60, 60, 60), width=4)
    d.line([(w - 80, 6), (w - 80, 34)], fill=(60, 60, 60), width=2)
    d.rectangle([w - 90, 34, w - 70, 46], fill=(178, 34, 34))
    d.ellipse([14, 8, 44, 38], fill=(240, 200, 60))  # sun
    return img


def scene_kospi(w, h):
    img, d = layer(w, h, (250, 235, 235))
    for gy in range(4):
        y = 14 + gy * (h - 28) // 3
        d.line([(8, y), (w - 8, y)], fill=(225, 205, 205), width=1)
    pts = [(10, 18), (60, 30), (110, 26), (160, 52), (210, 66),
           (260, 84), (w - 12, h - 16)]
    d.line(pts, fill=(178, 34, 34), width=4, joint="curve")
    for x, y in pts:
        d.ellipse([x - 4, y - 4, x + 4, y + 4], fill=(178, 34, 34))
    # falling candles
    for i, (cx, top, bot) in enumerate([(40, 40, 58), (130, 48, 70),
                                        (220, 74, 96)]):
        d.rectangle([cx - 6, top, cx + 6, bot], fill=(200, 60, 60))
        d.line([(cx, top - 8), (cx, bot + 8)], fill=(200, 60, 60), width=2)
    return img


def scene_shenzhou(w, h):
    img, d = layer(w, h, (12, 18, 44))
    import random
    rnd = random.Random(25)
    for _ in range(40):
        x, y = rnd.randint(4, w - 4), rnd.randint(4, h - 30)
        r = rnd.choice([1, 1, 2])
        d.ellipse([x - r, y - r, x + r, y + r], fill=(255, 255, 255))
    d.ellipse([w - 70, 10, w - 14, 66], fill=(210, 170, 90))  # planet
    d.ellipse([w - 62, 18, w - 22, 58], fill=(190, 150, 70))
    cx = w // 2 - 30
    d.polygon([(cx + 12, 12), (cx + 28, 12), (cx + 24, 52), (cx + 16, 52)],
              fill=(240, 240, 240))  # rocket body
    d.polygon([(cx + 12, 12), (cx + 20, 2), (cx + 28, 12)],
              fill=(178, 34, 34))  # nose
    d.polygon([(cx + 12, 40), (cx + 2, 58), (cx + 12, 52)],
              fill=(178, 34, 34))  # fin L
    d.polygon([(cx + 28, 40), (cx + 38, 58), (cx + 28, 52)],
              fill=(178, 34, 34))  # fin R
    d.polygon([(cx + 15, 54), (cx + 25, 54), (cx + 20, h - 8)],
              fill=(240, 160, 30))  # flame
    d.ellipse([cx + 15, 24, cx + 25, 34], fill=(30, 90, 140))  # window
    return img


def scene_card(kind, w, h):
    """Small 62x59 scene per card; simple geometric icon on flat ground."""
    if kind == "gaza":
        img, d = layer(w, h, (228, 226, 214))
        d.rectangle([8, 22, 26, h - 6], fill=(120, 110, 95))
        d.rectangle([30, 14, 52, h - 6], fill=(90, 84, 72))
        d.polygon([(34, 8), (44, 18), (54, 8)], fill=(200, 90, 30))
        d.ellipse([40, 2, 56, 16], fill=(220, 120, 40))
    elif kind == "cairo":
        img, d = layer(w, h, (40, 40, 44))
        d.rectangle([10, 34, 52, 46], fill=(180, 180, 180))
        d.ellipse([16, 44, 24, 52], fill=(30, 30, 30))
        d.ellipse([40, 44, 48, 52], fill=(30, 30, 30))
        d.polygon([(22, 34), (30, 8), (38, 34)], fill=(240, 160, 30))
        d.polygon([(28, 34), (34, 18), (40, 34)], fill=(240, 220, 60))
    elif kind == "cartagena":
        img, d = layer(w, h, (210, 235, 215))
        d.rectangle([6, 24, 56, h - 6], fill=(250, 250, 250))
        d.rectangle([6, 24, 56, 32], fill=(30, 140, 70))
        d.rectangle([24, 36, 38, h - 6], fill=(60, 90, 140))
        d.ellipse([44, 8, 56, 20], fill=(240, 200, 60))
    elif kind == "solomon":
        img, d = layer(w, h, (200, 230, 245))
        d.ellipse([10, 30, 52, 46], fill=(60, 160, 90))
        d.rectangle([0, 42, w, h], fill=(40, 110, 180))
        d.ellipse([14, 34, 48, 44], fill=(60, 160, 90))
        d.line([(30, 34), (30, 16)], fill=(90, 70, 40), width=2)
        d.polygon([(30, 16), (44, 21), (30, 26)], fill=(178, 34, 34))
    elif kind == "iowa":
        img, d = layer(w, h, (245, 235, 210))
        cx, cy = w // 2, h // 2 - 2
        for r, col in [(26, (240, 160, 30)), (18, (240, 200, 60)),
                       (10, (255, 240, 180))]:
            d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=col)
        d.rectangle([6, h - 12, 18, h - 4], fill=(120, 60, 30))
        d.rectangle([44, h - 12, 56, h - 4], fill=(120, 60, 30))
    elif kind == "madrid":
        img, d = layer(w, h, (215, 232, 245))
        d.ellipse([44, 6, 56, 18], fill=(240, 200, 60))
        d.polygon([(8, 30), (46, 24), (54, 28), (20, 38)], fill=(240, 240, 240))
        d.polygon([(28, 30), (34, 18), (38, 30)], fill=(200, 200, 200))
        d.polygon([(14, 34), (10, 44), (18, 38)], fill=(200, 200, 200))
    elif kind == "nvidia":
        img, d = layer(w, h, (235, 235, 240))
        d.rectangle([18, 16, 44, 44], fill=(30, 40, 50))
        d.rectangle([24, 22, 38, 38], fill=(60, 180, 90))
        for px in (22, 31, 40):
            d.line([(px, 10), (px, 16)], fill=(120, 120, 120), width=2)
            d.line([(px, 44), (px, 50)], fill=(120, 120, 120), width=2)
        d.polygon([(46, 8), (54, 8), (50, 22)], fill=(178, 34, 34))
        d.line([(50, 8), (50, 30)], fill=(178, 34, 34), width=3)
    elif kind == "macys":
        img, d = layer(w, h, (225, 238, 250))
        d.ellipse([16, 6, 46, 34], fill=(220, 80, 90))
        d.ellipse([22, 10, 40, 26], fill=(240, 140, 150))
        d.line([(31, 34), (31, 50)], fill=(120, 120, 120), width=1)
        d.line([(6, 46), (18, 46)], fill=(140, 180, 220), width=2)
        d.line([(44, 52), (56, 52)], fill=(140, 180, 220), width=2)
    elif kind == "bogor":
        img, d = layer(w, h, (210, 225, 235))
        d.rectangle([0, 30, w, h], fill=(90, 110, 90))
        d.rectangle([20, 18, 42, 44], fill=(30, 25, 20))
        d.rectangle([0, 30, w, 36], fill=(60, 140, 200))
        d.ellipse([46, 8, 56, 18], fill=(240, 200, 60))
    else:  # gdp
        img, d = layer(w, h, (225, 242, 228))
        for i, bh in enumerate([14, 22, 30, 40]):
            x0 = 8 + i * 13
            d.rectangle([x0, h - 8 - bh, x0 + 9, h - 8],
                        fill=(30, 140, 70))
        d.line([(8, h - 20), (24, h - 30), (38, h - 36), (52, h - 48)],
               fill=(27, 120, 55), width=3)
        d.polygon([(52, h - 48), (58, h - 46), (52, h - 38)],
                  fill=(27, 120, 55))
    if w != 62:  # centre the 62-wide drawing in a wider scene box
        bg = img.getpixel((0, 0))
        big = Image.new("RGB", (w, h), bg)
        big.paste(img, ((w - 62) // 2, 0))
        return big
    return img

# ---------------------------------------------------------------- map

CONTINENTS = [
    # North America
    [(-125, 50), (-95, 70), (-60, 60), (-70, 45), (-80, 30), (-95, 20),
     (-105, 25), (-120, 35)],
    # South America
    [(-80, 10), (-60, 5), (-40, -5), (-50, -25), (-65, -40), (-75, -20)],
    # Europe
    [(-10, 50), (10, 55), (25, 60), (30, 45), (10, 40), (-5, 38)],
    # Africa
    [(-5, 35), (30, 35), (45, 10), (40, -20), (20, -35), (10, -5),
     (-15, 5)],
    # Asia
    [(40, 55), (90, 70), (140, 70), (160, 60), (130, 40), (105, 10),
     (95, 5), (80, 20), (60, 25)],
    # Australia
    [(113, -22), (130, -12), (142, -15), (150, -25), (140, -38),
     (125, -35)],
]


def draw_map(d, x0, y0, w, h):
    lon0, lon1, lat0, lat1 = -130, 175, 75, -55

    def xy(lon, lat):
        return (x0 + (lon - lon0) / (lon1 - lon0) * w,
                y0 + (lat0 - lat) / (lat0 - lat1) * h)

    d.rectangle([x0, y0, x0 + w, y0 + h], fill=(198, 224, 240))
    for cont in CONTINENTS:
        d.polygon([xy(lon, lat) for lon, lat in cont],
                  fill=(215, 220, 205), outline=(170, 175, 160))
    fnum = font(SANS_B, 9)
    for num, name, lon, lat, dx, dy in PINS:
        tx, ty = xy(lon, lat)
        px, py = tx + dx, ty + dy
        if dx or dy:
            d.line([(tx, ty), (px, py)], fill=(120, 120, 120), width=1)
            d.ellipse([tx - 2, ty - 2, tx + 2, ty + 2], fill=RED)
        r = 8
        assert x0 + r <= px <= x0 + w - r, f"pin {num} x out of map"
        assert y0 + r <= py <= y0 + h - r, f"pin {num} y out of map"
        d.ellipse([px - r, py - r, px + r, py + r], fill=RED,
                  outline=(255, 255, 255), width=1)
        t = str(num)
        tw = d.textlength(t, font=fnum)
        d.text((px - tw / 2, py - 6), t, font=fnum, fill=(255, 255, 255))


# ---------------------------------------------------------------- layout

def build():
    img = Image.new("RGB", (W, H), (255, 255, 255))
    d = ImageDraw.Draw(img)
    tmp = ImageDraw.Draw(Image.new("RGB", (10, 10)))

    # ---- header y 0..56
    d.rectangle([0, 0, W, 56], fill=NAVY)
    f_title = font(SERIF_B, 30)
    d.text((16, 11), "WORLD NEWS IN ONE PAGE", font=f_title,
           fill=(255, 255, 255))
    pill = "50 STORIES"
    fp = font(SANS_B, 16)
    pw = int(d.textlength(pill, font=fp)) + 24
    d.rounded_rectangle([W - 16 - pw, 12, W - 16, 44], radius=16,
                        fill=(240, 200, 60))
    d.text((W - 16 - pw + 12, 17), pill, font=fp, fill=(20, 20, 20))

    # ---- DATE CHECK y 56..100 (2 lines)
    d.rectangle([0, 56, W, 100], fill=(255, 248, 220))
    d.rectangle([0, 56, 8, 100], fill=RED)
    f_dc1 = fit(tmp, "DATE CHECK  •  WEDNESDAY, NOVEMBER 25, 2026",
                SANS_B, 15, 992)
    d.text((16, 59), "DATE CHECK  •  WEDNESDAY, NOVEMBER 25, 2026",
           font=f_dc1, fill=INK)
    left_out = ("LEFT OUT (NOT 25 NOV): Huawei verdict 24 Nov  •  "
                "PIF Tower attack 24 Nov  •  Sudan strikes 24 Nov  •  "
                "Nvidia CEO reinstated 23 Nov")
    f_dc2 = fit(tmp, left_out, SANS, 13, 992)
    lw = d.textlength(left_out, font=f_dc2)
    assert lw <= 992, f"DATE CHECK line 2 too wide: {lw}"
    d.text((16, 80), left_out, font=f_dc2, fill=(120, 30, 30))

    # ---- heroes y 104..332
    hy, hh, hw = 104, 228, 328
    for i, hero in enumerate(HEROES):
        x = 12 + i * (hw + 8)
        d.rectangle([x, hy, x + hw, hy + hh], fill=(255, 255, 255),
                    outline=LINE, width=1)
        scene = {"tariffs": scene_tariffs, "kospi": scene_kospi,
                 "shenzhou": scene_shenzhou}[hero["scene"]](hw - 2, 118)
        assert scene.size == (hw - 2, 118)
        img.paste(scene, (x + 1, hy + 1))
        # kicker + cert chip on scene top
        d.rectangle([x + 1, hy + 1, x + 110, hy + 23], fill=(0, 0, 0))
        d.text((x + 8, hy + 5), hero["kicker"], font=font(SANS_B, 11),
               fill=(255, 255, 255))
        chip_w = chip(d, x + hw - 30, hy + 5, hero["cert"])
        assert x + hw - 30 + chip_w <= x + hw - 4
        # number badge on scene bottom-left, inset >= 4px
        bx, by = x + 6, hy + 118 - 26
        b = badge(d, bx, by, hero["badge"], bg=RED, f=font(SANS_B, 14))
        assert b[0] >= x + 4 and b[2] <= x + hw - 4
        assert b[1] >= hy + 4 and b[3] <= hy + 118 - 4
        # headline (max 3 lines, never "...")
        f_h = font(SANS_B, 15)
        lines = wrap(tmp, hero["title"], f_h, hw - 16)
        assert len(lines) <= 3, f"hero {i} headline {len(lines)} lines"
        ty = hy + 128
        for ln in lines:
            d.text((x + 8, ty), ln, font=f_h, fill=INK)
            ty += 19
        # WHY IT MATTERS with vertical gap, never over the deck
        f_w = font(SANS, 11)
        wlines = wrap(tmp, hero["why"], f_w, hw - 16)
        assert len(wlines) <= 2, f"hero {i} why {len(wlines)} lines"
        wy = hy + hh - 8 - len(wlines) * 14
        assert wy >= ty + 4, f"hero {i} WHY overlaps headline"
        for ln in wlines:
            d.text((x + 8, wy), ln, font=f_w, fill=MUTED)
            wy += 14

    # ---- number strip y 340..384 (6 cells)
    sy, sh = 340, 44
    cw = (1000 - 5 * 8) // 6
    for i, (num, label) in enumerate(STRIP):
        x = 12 + i * (cw + 8)
        d.rectangle([x, sy, x + cw, sy + sh], fill=(14, 42, 71))
        f_n = fit(tmp, num, SANS_B, 18, cw - 10)
        nw = d.textlength(num, font=f_n)
        d.text((x + (cw - nw) / 2, sy + 3), num, font=f_n,
               fill=(240, 200, 60))
        f_l = fit(tmp, label, SANS_B, 10, cw - 8)
        lw2 = d.textlength(label, font=f_l)
        # label sits strictly below the number, never overlapping it
        assert sy + 3 + f_n.size + 2 <= sy + 26
        d.text((x + (cw - lw2) / 2, sy + 26), label, font=f_l,
               fill=(255, 255, 255))

    # ---- cards y 392..699 (2 cols x 5 rows, scene 84x59)
    cy0, ch, cwid = 392, 59, 496
    for i, (place, num, title, sub, cert, kind) in enumerate(CARDS):
        row, col = divmod(i, 2)
        x = 12 + col * (cwid + 8)
        y = cy0 + row * (ch + 2)
        d.rectangle([x, y, x + cwid, y + ch], fill=(255, 255, 255),
                    outline=LINE, width=1)
        sc = scene_card(kind, 84, ch)
        assert sc.size == (84, ch)
        img.paste(sc, (x + 1, y + 1))
        # number badge on scene bottom, inset >= 4px (font shrinks to fit)
        f_b = fit(tmp, num, SANS_B, 11, 84 - 8 - 12)
        b = badge(d, x + 5, y + ch - 21, num, bg=RED, f=f_b)
        assert b[0] >= x + 4 and b[2] <= x + 84 - 4
        assert b[1] >= y + 4 and b[3] <= y + ch - 4
        tx = x + 92
        f_t = font(SANS_B, 12)
        tlines = wrap(tmp, f"{place} — {title}", f_t, cwid - 92 - 30)
        assert len(tlines) <= 2, f"card {i} title {len(tlines)} lines"
        ty = y + 5
        for ln in tlines:
            d.text((tx, ty), ln, font=f_t, fill=INK)
            ty += 15
        d.text((tx, ty + 2), sub, font=font(SANS, 10), fill=MUTED)
        chip(d, x + cwid - 28, y + 5, cert)

    # ---- map + ALSO y 708..968
    my = 708
    d.rectangle([12, my, 308, my + 260], fill=(255, 255, 255),
                outline=LINE, width=1)
    d.text((20, my + 6), "WHERE IT HAPPENED", font=font(SANS_B, 12),
           fill=INK)
    draw_map(d, 16, my + 26, 288, 168)
    f_leg = font(SANS, 9)
    leg = "1 Washington  2 Seoul  3 Jiuquan  4 Taipei"
    leg2 = "5 Tokyo  6 Gaza  7 Cairo  8 Cartagena  9 New York"
    leg3 = "10 Madrid  11 Bogor  12 Iowa  13 Honiara"
    d.text((20, my + 198), leg, font=f_leg, fill=MUTED)
    d.text((20, my + 210), leg2, font=f_leg, fill=MUTED)
    d.text((20, my + 222), leg3, font=f_leg, fill=MUTED)
    d.text((20, my + 238), "C CONFIRMED  •  R REPORTED  •  CL CLAIMED",
           font=font(SANS_B, 9), fill=INK)

    d.rectangle([316, my, 1012, my + 260], fill=(255, 255, 255),
                outline=LINE, width=1)
    d.text((324, my + 6), "ALSO — 37 MORE STORIES",
           font=font(SANS_B, 12), fill=INK)
    f_a = font(SANS, 10)
    col_w, row_h = 336, 12
    for i, (cert, text) in enumerate(ALSO):
        col, row = divmod(i, 19)
        ax = 324 + col * (col_w + 8)
        ay = my + 26 + row * row_h
        chip(d, ax, ay, cert)
        cw2 = 22 if cert == "CL" else 20
        tw = d.textlength(text, font=f_a)
        assert tw <= col_w - cw2 - 4, f"ALSO {i} too wide: {text}"
        d.text((ax + cw2 + 2, ay + 1), text, font=f_a, fill=INK)
    assert len(ALSO) == 37

    # ---- footer y 976..1012
    f_f1 = fit(tmp, "SOURCES: REUTERS  •  AP  •  BBC  •  CNN  •  XINHUA  •  "
               "KOREA EXCHANGE  •  PM.GOV.AU", SANS_B, 11, 1000)
    d.text((12, 978),
           "SOURCES: REUTERS  •  AP  •  BBC  •  CNN  •  XINHUA  •  "
           "KOREA EXCHANGE  •  PM.GOV.AU", font=f_f1, fill=INK)
    d.text((12, 996),
           "ALL 50 STORIES DATED WEDNESDAY, NOVEMBER 25, 2026  •  "
           "3 HEROES + 10 CARDS + 37 ALSO  •  C CONFIRMED  •  R REPORTED  "
           "•  CL CLAIMED", font=font(SANS, 10), fill=MUTED)
    return img


def main():
    img = build()
    assert img.size == (1024, 1024)
    img.save(OUT, optimize=True)
    n = os.path.getsize(OUT)
    print(f"wrote {OUT} {n} bytes")
    assert n <= 1024 * 1024, f"entry.png too big: {n}"
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
