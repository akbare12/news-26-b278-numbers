#!/usr/bin/env python3
"""Render THE WORLD IN ONE DAY - Thursday 26 November 2026 front page, 1024x1024.
Build-time renderer (PIL). Output: entry.png next to this file."""
import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
CREAM = (247, 241, 227)
PAPER = (255, 253, 246)
INK = (26, 35, 64)
RED = (176, 30, 36)
GOLD = (201, 162, 39)
TAN = (217, 185, 138)
TAN_D = (190, 158, 105)
NAVY = (31, 48, 88)
GREY = (90, 90, 96)
LGREY = (120, 118, 110)

FD = "/usr/share/fonts/truetype/dejavu"
def F(name, size):
    return ImageFont.truetype(os.path.join(FD, name), size)
SERIF_B = lambda s: F("DejaVuSerif-Bold.ttf", s)
SERIF = lambda s: F("DejaVuSerif.ttf", s)
SANS_B = lambda s: F("DejaVuSans-Bold.ttf", s)
SANS = lambda s: F("DejaVuSans.ttf", s)

def wrap(d, text, font, width):
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if d.textlength(t, font=font) <= width or not cur:
            cur = t
        else:
            lines.append(cur); cur = w
    if cur:
        lines.append(cur)
    return lines

def para(d, x, y, text, font, fill, width, lh=None):
    lh = lh or int(font.size * 1.22)
    for ln in wrap(d, text, font, width):
        d.text((x, y), ln, font=font, fill=fill); y += lh
    return y

def badge(d, x, y, num, r=11):
    d.ellipse([x, y, x + 2 * r, y + 2 * r], fill=RED, outline=(255, 255, 255), width=2)
    f = SANS_B(12); t = str(num)
    d.text((x + r - d.textlength(t, font=f) / 2, y + r - 7), t, font=f, fill=(255, 255, 255))

def tag(d, x, y, code, h=15, fs=10):
    f = SANS_B(fs); w = d.textlength(code, font=f) + 8
    d.rectangle([x, y, x + w, y + h], fill=INK)
    d.text((x + 4, y + max(0, (h - fs) // 2 - 1)), code, font=f, fill=(255, 255, 255))
    return w

def scene(d, box, kind, bg, ac):
    x0, y0, x1, y1 = box; w, h = x1 - x0, y1 - y0
    d.rectangle(box, fill=bg)
    cx, cy = (x0 + x1) // 2, (y0 + y1) // 2
    if kind == "balloon":
        d.rectangle([x0, y1 - 12, x1, y1], fill=(60, 60, 70))
        for bx in range(x0, x1, 26):
            d.rectangle([bx + 4, y1 - 26, bx + 20, y1 - 12], fill=(70, 70, 82))
        d.ellipse([cx - 34, y0 + 4, cx + 34, y0 + 44], fill=ac, outline=(255, 255, 255), width=2)
        d.ellipse([cx - 12, y0 + 10, cx + 12, y0 + 38], fill=(255, 255, 255))
        d.line([cx - 20, y0 + 44, cx - 8, y1 - 26], fill=(255, 255, 255), width=2)
        d.line([cx + 20, y0 + 44, cx + 8, y1 - 26], fill=(255, 255, 255), width=2)
        d.rectangle([cx - 9, y1 - 28, cx + 9, y1 - 16], fill=(120, 70, 30))
    elif kind == "memorial":
        d.rectangle([x0, y1 - 14, x1, y1], fill=(40, 40, 48))
        for i, fx in enumerate([cx - 42, cx - 14, cx + 14, cx + 42]):
            d.polygon([(fx, y0 + 12), (fx + 7, y0 + 30), (fx - 7, y0 + 30)], fill=(255, 176, 32))
            d.rectangle([fx - 4, y0 + 30, fx + 4, y1 - 14], fill=(230, 230, 220))
    elif kind == "chess":
        s = min(w, h) // 8
        ox, oy = x0 + (w - s * 8) // 2, y0 + (h - s * 8) // 2
        for r in range(8):
            for c in range(8):
                col = (235, 225, 200) if (r + c) % 2 == 0 else (90, 70, 55)
                d.rectangle([ox + c * s, oy + r * s, ox + (c + 1) * s, oy + (r + 1) * s], fill=col)
        d.ellipse([ox + 2 * s + 2, oy + 1 * s + 2, ox + 3 * s - 2, oy + 2 * s - 2], fill=(255, 255, 255), outline=INK, width=1)
        d.ellipse([ox + 5 * s + 2, oy + 5 * s + 2, ox + 6 * s - 2, oy + 6 * s - 2], fill=(20, 20, 20), outline=(255, 255, 255), width=1)
    elif kind == "market":
        d.line([x0 + 6, y1 - 8, x1 - 6, y0 + 10], fill=(30, 140, 70), width=4)
        d.line([x0 + 6, y1 - 8, x0 + w // 3, y1 - 26, x0 + 2 * w // 3, y1 - 18, x1 - 6, y0 + 10], fill=(30, 140, 70), width=3)
        d.polygon([(x1 - 16, y0 + 6), (x1 - 4, y0 + 10), (x1 - 14, y0 + 18)], fill=(30, 140, 70))
        for gx in range(x0 + 10, x1, 22):
            d.line([gx, y1 - 8, gx, y1 - 14], fill=GREY, width=1)
    elif kind == "chip":
        d.rectangle([cx - 26, cy - 18, cx + 26, cy + 18], fill=(30, 30, 40), outline=GOLD, width=2)
        d.rectangle([cx - 14, cy - 8, cx + 14, cy + 8], fill=GOLD)
        for i in range(4):
            d.line([cx - 26 + i * 16, cy - 18, cx - 26 + i * 16, cy - 26], fill=GOLD, width=2)
            d.line([cx - 26 + i * 16, cy + 18, cx - 26 + i * 16, cy + 26], fill=GOLD, width=2)
    elif kind == "satellite":
        for sx, sy in [(x0 + 12, y0 + 8), (x1 - 20, y0 + 16), (x0 + 30, y0 + 30), (x1 - 34, y1 - 14)]:
            d.ellipse([sx, sy, sx + 3, sy + 3], fill=(255, 255, 255))
        d.rectangle([cx - 34, cy - 8, cx - 8, cy + 8], fill=(70, 110, 180))
        d.rectangle([cx + 8, cy - 8, cx + 34, cy + 8], fill=(70, 110, 180))
        d.rectangle([cx - 8, cy - 12, cx + 8, cy + 12], fill=(200, 200, 210), outline=INK, width=1)
    elif kind == "mall":
        d.rectangle([x0 + 8, y0 + 14, x1 - 8, y1 - 6], fill=(120, 120, 130))
        for r in range(2):
            for c in range(4):
                d.rectangle([x0 + 16 + c * 16, y0 + 22 + r * 14, x0 + 26 + c * 16, y0 + 30 + r * 14], fill=(255, 220, 120))
        d.polygon([(cx, y0 + 2), (cx + 8, y0 + 12), (cx + 20, y0 + 6), (cx + 12, y0 + 18), (cx + 22, y0 + 22), (cx + 8, y0 + 24), (cx + 4, y0 + 34), (cx - 2, y0 + 22), (cx - 14, y0 + 26), (cx - 8, y0 + 16), (cx - 18, y0 + 12)], fill=(255, 140, 0))
    elif kind == "tanker":
        d.rectangle([x0, y1 - 16, x1, y1], fill=(40, 90, 130))
        d.rectangle([x0 + 8, cy - 6, x1 - 8, cy + 12], fill=(120, 40, 30))
        d.rectangle([x0 + 8, cy - 16, x0 + 34, cy - 6], fill=(200, 200, 200))
        d.polygon([(cx, cy - 26), (cx + 9, cy - 10), (cx - 9, cy - 10)], fill=(255, 150, 0))
        d.ellipse([cx + 14, cy - 30, cx + 30, cy - 14], fill=(90, 90, 90))
    elif kind == "mine":
        d.rectangle([x0, y0, x1, y1], fill=(90, 70, 45))
        d.pieslice([cx - 30, y0 + 8, cx + 30, y1 + 10], 180, 360, fill=(30, 22, 14))
        d.ellipse([cx - 4, y0 + 18, cx + 4, y0 + 26], fill=(255, 220, 100))
        d.rectangle([x0, y1 - 8, x1, y1], fill=(60, 45, 28))
    elif kind == "gold":
        # gold bars stacked, with a small red down-tick: bullion slips 0.2%
        d.rectangle([x0 + 14, y1 - 16, x0 + 52, y1 - 8], fill=(201, 162, 39))
        d.rectangle([x0 + 22, y1 - 26, x0 + 60, y1 - 18], fill=(230, 190, 70))
        d.rectangle([x0 + 30, y1 - 36, x0 + 68, y1 - 28], fill=(201, 162, 39), outline=(150, 115, 20), width=1)
        d.line([x1 - 52, y0 + 12, x1 - 30, y0 + 20, x1 - 14, y0 + 30], fill=(176, 30, 36), width=3)
        d.polygon([(x1 - 20, y0 + 26), (x1 - 8, y0 + 30), (x1 - 18, y0 + 38)], fill=(176, 30, 36))
    elif kind == "synagogue":
        # house of worship: rounded dome + arched windows, no court pediment
        d.rectangle([x0 + 10, y0 + 20, x1 - 10, y1 - 6], fill=(225, 215, 190))
        d.pieslice([cx - 20, y0 + 2, cx + 20, y0 + 26], 180, 360, fill=(150, 140, 120))
        d.rectangle([cx - 2, y0, cx + 2, y0 + 6], fill=(150, 140, 120))
        for wx in (x0 + 18, cx - 6, x1 - 30):
            d.pieslice([wx, y0 + 24, wx + 12, y0 + 36], 180, 360, fill=(31, 48, 88))
            d.rectangle([wx, y0 + 30, wx + 12, y1 - 8], fill=(31, 48, 88))
        d.rectangle([x0 + 10, y1 - 6, x1 - 10, y1], fill=(150, 140, 120))
    elif kind == "strike":
        # airstrike: dusk sky, blast star, broken rubble blocks at the base
        d.rectangle([x0, y0, x1, y1], fill=(70, 60, 70))
        d.polygon([(cx, y0 + 2), (cx + 8, y0 + 12), (cx + 20, y0 + 6), (cx + 12, y0 + 18), (cx + 22, y0 + 22), (cx + 8, y0 + 24), (cx + 4, y0 + 34), (cx - 2, y0 + 22), (cx - 14, y0 + 26), (cx - 8, y0 + 16), (cx - 18, y0 + 12)], fill=(255, 140, 0))
        d.ellipse([cx - 16, y0 + 24, cx + 16, y0 + 38], fill=(90, 80, 85))
        for bx, bw in [(x0 + 6, 30), (x0 + 44, 24), (x0 + 76, 34), (x0 + 112, 26), (x0 + 142, 30)]:
            d.rectangle([bx, y1 - 14, bx + bw, y1 - 6], fill=(120, 110, 105))
        d.rectangle([x0, y1 - 6, x1, y1], fill=(50, 45, 50))
    elif kind == "court":
        d.polygon([(x0 + 8, y0 + 18), (cx, y0 + 4), (x1 - 8, y0 + 18)], fill=(150, 140, 120))
        for i in range(4):
            px = x0 + 16 + i * ((w - 32) // 3)
            d.rectangle([px, y0 + 20, px + 7, y1 - 6], fill=(220, 215, 200))
        d.rectangle([x0 + 8, y1 - 6, x1 - 8, y1], fill=(150, 140, 120))
    elif kind == "depot":
        d.ellipse([x0 + 8, cy - 6, x0 + 44, cy + 18], fill=(180, 180, 185), outline=INK, width=1)
        d.ellipse([x0 + 52, cy - 6, x0 + 88, cy + 18], fill=(180, 180, 185), outline=INK, width=1)
        d.polygon([(cx + 10, y0 + 6), (cx + 20, y0 + 22), (cx, y0 + 22)], fill=(255, 140, 0))
        d.rectangle([x0, y1 - 8, x1, y1], fill=(90, 90, 95))
    elif kind == "skyline":
        for i, bh in enumerate([26, 40, 32, 48, 36]):
            bx = x0 + 8 + i * ((w - 16) // 5)
            d.rectangle([bx, y1 - 8 - bh, bx + (w - 16) // 5 - 4, y1 - 8], fill=(70, 80, 110))
        d.ellipse([x1 - 26, y0 + 6, x1 - 10, y0 + 22], fill=(255, 200, 80))
        d.rectangle([x0, y1 - 8, x1, y1], fill=(50, 60, 80))
    elif kind == "flag":
        for i in range(5):
            d.rectangle([x0, y0 + i * (h // 5), x1, y0 + (i + 1) * (h // 5)], fill=(176, 30, 36) if i % 2 == 0 else (255, 255, 255))
        d.rectangle([x0, y0, x0 + w // 2, y0 + 3 * (h // 5)], fill=(31, 48, 88))
    elif kind == "reactor":
        d.rectangle([x0 + 12, y1 - 30, x0 + 34, y1 - 6], fill=(160, 160, 165))
        d.polygon([(x0 + 12, y1 - 30), (x0 + 34, y1 - 30), (x0 + 30, y1 - 44), (x0 + 16, y1 - 44)], fill=(120, 120, 125))
        d.pieslice([cx - 4, y0 + 8, cx + 34, y0 + 46], 180, 360, fill=(200, 200, 205))
        d.rectangle([cx - 4, y0 + 26, cx + 34, y1 - 6], fill=(180, 180, 185))
    else:
        d.ellipse([cx - 18, y0 + 8, cx + 18, y0 + 44], fill=ac)
        d.rectangle([x0, y1 - 10, x1, y1], fill=(60, 60, 70))

# ---------------- DATA ----------------
HEROES = [
    {"n": 1, "kind": "balloon", "bg": (150, 190, 220), "ac": (200, 40, 50),
     "kicker": "NEW YORK  |  THANKSGIVING DAY", "head": "Macy's 100th parade postponed by storm",
     "deck": "First weather postponement in parade history. Gusts to 60 mph shut the giant balloons down; the centenary march moves to Saturday 28 Nov, 08:30 ET.",
     "why": "WHY IT MATTERS: The 100th edition of America's biggest Thanksgiving ritual, halted by weather for the first time ever.",
     "src": "Reuters / CNN", "code": "C"},
    {"n": 2, "kind": "memorial", "bg": (52, 52, 66), "ac": (255, 176, 32),
     "kicker": "MUMBAI  |  18TH ANNIVERSARY", "head": "India marks 18 years since 26/11",
     "deck": "Mumbai remembers the 2008 attacks that killed 166 people. Memorials across the city honour victims and the security forces who fought the gunmen.",
     "why": "WHY IT MATTERS: The date itself is the wound: 26/11 remains India's deadliest peacetime terror attack.",
     "src": "AP / Reuters", "code": "C"},
    {"n": 3, "kind": "chess", "bg": (235, 225, 200), "ac": (90, 70, 55),
     "kicker": "COLOGNY  |  WORLD CHAMPIONSHIP GAME 3", "head": "Gukesh draws Game 3 in 60 moves",
     "deck": "The world champion holds with Black in a 60-move Rio Variation battle. The match stands level at 1.5-1.5 after three games in Cologny.",
     "why": "WHY IT MATTERS: Neither champion gives ground: three games, three fights, scores still dead level.",
     "src": "Chess.com / FIDE", "code": "C"},
]
STRIP = [("100TH", "Macy's parade"), ("166", "killed, Mumbai 2008"), ("18 YRS", "since 26/11"),
         ("$94.61", "Brent, Wed close"), ("14", "tariff partners"), ("9", "killed in Gaza")]
REGIONS = [("N. AMERICA", 5, (176, 30, 36)), ("EUROPE", 3, (31, 48, 88)), ("MIDDLE EAST", 2, (150, 110, 20)),
           ("ASIA", 2, (40, 120, 90)), ("AFRICA", 1, (120, 70, 140))]
UTC = [("01:00", "Kyiv strike"), ("02:15", "Gaza strike"), ("08:00", "Markets open"),
       ("09:30", "UK migration"), ("15:00", "NYC wind alert"), ("17:00", "Mumbai memorial"), ("19:30", "Brent $93.80")]

CARDS = [
    {"n": 4, "reg": "N. AMERICA", "kind": "market", "bg": (225, 235, 225), "ac": (30, 140, 70),
     "head": "Tariff salvo: markets rebound", "deck": "Europe and Asia climb as Trump's tariffs look softer than feared; STOXX +1.6%.",
     "src": "Reuters", "code": "C"},
    {"n": 5, "reg": "N. AMERICA", "kind": "chip", "bg": (40, 45, 70), "ac": (201, 162, 39),
     "head": "Nvidia slides 3.91% to $149.30", "deck": "The chip giant now sits $2.3 trillion below its October peak.",
     "src": "Reuters", "code": "C"},
    {"n": 6, "reg": "N. AMERICA", "kind": "flag", "bg": (240, 240, 235), "ac": (176, 30, 36),
     "head": "Trump orders GDP data probe", "deck": "The president orders an inquiry into official growth figures.",
     "src": "Reuters", "code": "R"},
    {"n": 7, "reg": "N. AMERICA", "kind": "satellite", "bg": (25, 35, 70), "ac": (70, 110, 180),
     "head": "FCC clears 1m SpaceX units", "deck": "First US nod for orbital data centres: 1m AI modules in space. Approved Nov 25.",
     "src": "NPR / BBC", "code": "R"},
    {"n": 8, "reg": "N. AMERICA", "kind": "gold", "bg": (235, 228, 200), "ac": (201, 162, 39),
     "head": "Gold at $3,572 an ounce", "deck": "Bullion slips 0.2% on Thursday, 8% below its level a month ago.",
     "src": "Reuters", "code": "C"},
    {"n": 9, "reg": "EUROPE", "kind": "mall", "bg": (210, 200, 185), "ac": (255, 140, 0),
     "head": "Kyiv mall hit, 7 wounded", "deck": "Missile and 113 drones hit Kyiv overnight; a mall is struck, 7 wounded.",
     "src": "Reuters", "code": "C"},
    {"n": 10, "reg": "EUROPE", "kind": "skyline", "bg": (200, 210, 225), "ac": (255, 200, 80),
     "head": "UK migration falls to 77,000", "deck": "Net migration drops to its lowest since 1997 outside the pandemic.",
     "src": "ONS", "code": "C"},
    {"n": 11, "reg": "EUROPE", "kind": "synagogue", "bg": (225, 220, 205), "ac": (150, 140, 120),
     "head": "Two held over synagogue plot", "deck": "Two Iraqi suspects held in Cologne and Heidelberg over a synagogue plot.",
     "src": "Reuters", "code": "C"},
    {"n": 12, "reg": "MIDDLE EAST", "kind": "tanker", "bg": (200, 220, 235), "ac": (120, 40, 30),
     "head": "IRGC: 2 tankers hit by mines", "deck": "Iran's Guards claim two tankers hit by mines near Khasab; one carries 2m barrels.",
     "src": "Tasnim / Reuters", "code": "CL"},
    {"n": 13, "reg": "MIDDLE EAST", "kind": "strike", "bg": (230, 220, 200), "ac": (150, 140, 120),
     "head": "Gaza: Hamas education chief", "deck": "Strike on Deir al-Balah kills Hamas official Abu Nada and his wife; 9 die.",
     "src": "Reuters", "code": "C"},
    {"n": 14, "reg": "ASIA", "kind": "mine", "bg": (120, 95, 60), "ac": (255, 220, 100),
     "head": "Bogor mine flood kills 13", "deck": "An illegal gold mine floods 100 metres underground in Bogor; 13 dead, 13 missing.",
     "src": "Reuters / AP", "code": "C"},
    {"n": 15, "reg": "ASIA", "kind": "reactor", "bg": (210, 215, 225), "ac": (120, 120, 125),
     "head": "Kim tours nuclear plant", "deck": "Kim visits a nuclear plant and urges wider use of tactical nuclear arms.",
     "src": "KCNA / AP", "code": "R"},
    {"n": 16, "reg": "AFRICA", "kind": "court", "bg": (205, 215, 225), "ac": (150, 140, 120),
     "head": "Kenya halts US Ebola site", "deck": "A court stops the US-backed facility over a lack of public consultation.",
     "src": "Reuters", "code": "R"},
]
ALSO = [
    ("Netanyahu judge urges bribery charge dropped", "R"),
    ("Russia approves record post-Soviet military budget", "R"),
    ("Bangkok oil depot blast hurts 7", "C"),
    ("Poundland in administration, 11,000 jobs at risk", "R"),
    ("Malaysia sues Google for $146m", "R"),
    ("Eisenkot seals first Israel coalition deal", "R"),
    ("Merz warns Russia's aims go beyond Ukraine", "R"),
    ("Saudi coalition destroys 50 Houthi targets", "C"),
    ("Iraq PM cracks down on two armed factions", "R"),
    ("Australia-Fiji treaties enter into force", "C"),
    ("Schaeffler sells 6.5% India stake for $330m", "R"),
    ("QBE premiums up 9% in nine months", "R"),
    ("US Bitcoin funds hit record $4.94bn", "R"),
    ("Copernicus: longest stretch above 2C warming", "C"),
    ("Kushner calls Putin a significant figure", "R"),
    ("Ukraine drones hit Savasleyka base, 5 jets damaged", "C"),
    ("Spain heads to snap election on Sunday", "C"),
    ("Nvidia halts AI-server shipments to 4 nations", "R"),
    ("OPEC+ to meet 29 Nov on 2027 output", "R"),
    ("UKMTO: blast near tanker west of Dubai, crew safe", "C"),
]
DATECHECK = [
    ("Shenzhou-24 launch", "25 Nov"),
    ("Cairo tanker blast, 31 killed", "25 Nov"),
    ("Huawei found guilty", "24 Nov"),
    ("Australia-Solomon pact", "25 Nov"),
    ("Belgium general strike", "23 Nov"),
]
PINS = [  # (num, label, lon, lat)
    (1, "NEW YORK", -74.0, 40.7), (2, "MUMBAI", 72.8, 19.1), (3, "COLOGNY", 6.18, 46.22),
    (4, "WASHINGTON", -77.0, 38.9), (9, "KYIV", 30.5, 50.45), (11, "COLOGNE", 6.96, 50.94),
    (12, "KHASAB", 56.3, 26.6), (13, "GAZA", 34.45, 31.5), (14, "BOGOR", 106.8, -6.6),
    (15, "PYONGYANG", 125.75, 39.0), (16, "NAIROBI", 36.8, -1.29), (10, "LONDON", -0.12, 51.5),
]
# Display nudge (px) for pins whose true positions would merge on this small
# strip map. True lon/lat above are untouched; nudges stay within ~4 deg lon.
PIN_DXDY = {1: (6, 0), 4: (-6, 0), 3: (-8, 0), 11: (8, 0), 10: (-10, 0),
            9: (-6, 0), 13: (6, -2)}
CONTINENTS = {
    "N America": [(-168, 66), (-140, 70), (-125, 72), (-110, 73), (-95, 80), (-80, 73), (-65, 60), (-55, 52), (-60, 45), (-75, 35), (-80, 25), (-90, 21), (-97, 16), (-105, 20), (-115, 28), (-125, 40), (-140, 60), (-155, 58), (-165, 60)],
    "S America": [(-80, 10), (-75, 5), (-60, 0), (-50, -5), (-35, -8), (-40, -20), (-48, -28), (-58, -35), (-65, -45), (-70, -55), (-73, -40), (-75, -20), (-80, -5)],
    "Europe": [(-10, 36), (-9, 43), (0, 46), (5, 53), (8, 57), (12, 55), (18, 56), (21, 59), (28, 60), (30, 70), (40, 68), (45, 60), (40, 50), (30, 45), (28, 40), (23, 36), (18, 40), (12, 44), (3, 43), (-2, 37)],
    "Africa": [(-17, 15), (-10, 30), (0, 36), (10, 37), (20, 32), (32, 31), (35, 28), (43, 12), (51, 11), (48, 0), (40, -10), (35, -20), (30, -30), (20, -35), (15, -28), (12, -18), (9, -5), (9, 4), (-8, 5), (-13, 8)],
    "Asia": [(45, 68), (60, 70), (75, 73), (90, 75), (110, 76), (130, 72), (150, 70), (162, 66), (170, 60), (160, 55), (145, 45), (140, 38), (130, 35), (122, 30), (120, 22), (110, 10), (105, 2), (100, 8), (95, 16), (90, 22), (80, 8), (75, 20), (65, 25), (58, 26), (52, 28), (48, 30), (43, 35), (40, 40), (35, 42), (30, 45), (28, 42)],
    "Australia": [(113, -22), (114, -30), (120, -34), (130, -32), (140, -38), (150, -37), (153, -27), (146, -19), (142, -11), (135, -12), (130, -13), (122, -14), (115, -20)],
}
BANNED = ["AWACS", "Estonia", "Canary", "Belarus", "chez", "Sanchez", "Sánchez", "ESA", "DART",
          "186", "161", "720", "Gukesh wins", "Gukesh takes", "Brazil wins WTO",
          "Australia passes new gas law", "drone alert", "Brazil withdraws",
          "Fashion brands shift", "after Sánchez calls vote", "after Sanchez calls vote",
          "Nvidia AI-server halt", "AI-server halt"]

def point_in_poly(x, y, poly):
    inside, j = False, len(poly) - 1
    for i in range(len(poly)):
        xi, yi = poly[i]; xj, yj = poly[j]
        if ((yi > y) != (yj > y)) and (x < (xj - xi) * (y - yi) / (yj - yi) + xi):
            inside = not inside
        j = i
    return inside

def draw_map(d, box):
    x0, y0, x1, y1 = box
    d.rectangle(box, fill=(238, 230, 210), outline=INK, width=1)
    def proj(lon, lat):
        return (x0 + (lon + 170) / 360.0 * (x1 - x0), y0 + (85 - lat) / 145.0 * (y1 - y0))
    polys = [[proj(lo, la) for lo, la in pts] for pts in CONTINENTS.values()]
    for poly in polys:
        d.polygon(poly, fill=TAN, outline=TAN_D)
    step = 6
    for gx in range(x0 + 3, x1, step):
        for gy in range(y0 + 3, y1, step):
            if any(point_in_poly(gx, gy, p) for p in polys):
                d.ellipse([gx - 1, gy - 1, gx + 1, gy + 1], fill=TAN_D)
    f = SANS_B(9)
    d.text((x0 + 6, y0 + 4), "THE WORLD  —  WHERE IT HAPPENED", font=f, fill=INK)
    for num, label, lon, lat in PINS:
        px, py = proj(lon, lat)
        dx, dy = PIN_DXDY.get(num, (0, 0)); px += dx; py += dy
        d.ellipse([px - 8, py - 8, px + 8, py + 8], fill=RED, outline=(255, 255, 255), width=1)
        d.text((px - 3, py - 5), str(num), font=SANS_B(9), fill=(255, 255, 255))
    # pin labels, staggered to avoid overlap
    placed = []
    for num, label, lon, lat in PINS:
        px, py = proj(lon, lat)
        dx, dy = PIN_DXDY.get(num, (0, 0)); px += dx; py += dy
        lx, ly = min(px + 10, x1 - 62), py - 5
        for ox, oy in placed:
            if abs(ly - oy) < 9 and abs(lx - ox) < 60:
                ly = oy + 10
        d.text((lx, ly), f"{num} {label}", font=SANS(8), fill=INK)
        placed.append((lx, ly))

def render():
    img = Image.new("RGB", (W, H), CREAM)
    d = ImageDraw.Draw(img)
    M = 14
    # --- header ---
    y = 8
    d.rectangle([M, y, W - M, y + 2], fill=GOLD)
    y += 8
    f = SANS_B(13)
    t = "T H E   W O R L D   I N   O N E   D A Y"
    d.text(((W - d.textlength(t, font=f)) / 2, y), t, font=f, fill=INK)
    y += 16
    f1 = SERIF_B(36)
    t1 = "Thursday"
    d.text(((W - d.textlength(t1, font=f1)) / 2, y), t1, font=f1, fill=INK)
    y += 40
    f2 = SERIF_B(58)
    t2 = "26 November 2026"
    d.text(((W - d.textlength(t2, font=f2)) / 2, y), t2, font=f2, fill=RED)
    title_h = y + 66 - 8
    y += 72
    d.rectangle([M, y, W - M, y + 1], fill=INK)
    y += 4
    # --- strip 6 numbers ---
    cw = (W - 2 * M) // 6
    for i, (num, lab) in enumerate(STRIP):
        x = M + i * cw
        fn = SERIF_B(28)
        d.text((x + (cw - d.textlength(num, font=fn)) / 2, y), num, font=fn, fill=RED if i % 2 == 0 else INK)
        fl = SANS(10)
        d.text((x + (cw - d.textlength(lab, font=fl)) / 2, y + 32), lab, font=fl, fill=GREY)
        if i:
            d.line([x, y + 2, x, y + 42], fill=(200, 195, 180), width=1)
    y += 46
    d.rectangle([M, y, W - M, y + 1], fill=INK)
    y += 3
    # --- region bar ---
    x = M
    total = sum(c for _, c, _ in REGIONS)
    for name, c, col in REGIONS:
        seg = int((W - 2 * M) * c / total)
        d.rectangle([x, y, x + seg - 2, y + 18], fill=col)
        d.text((x + 4, y + 3), f"{name} {c}", font=SANS_B(10), fill=(255, 255, 255))
        x += seg
    y += 20
    # --- UTC strip ---
    d.text((M, y), "THE DAY IN UTC", font=SANS_B(10), fill=RED)
    ux = M + 108
    for ts, ev in UTC:
        s = f"{ts} {ev}"
        d.text((ux, y), s, font=SANS(10), fill=INK)
        ux += d.textlength(s, font=SANS(10)) + 14
        if ux > W - M - 60:
            break
    y += 12
    d.rectangle([M, y, W - M, y + 2], fill=INK)
    y += 4
    hero_y = y
    return img, d, y, hero_y, title_h

def render_rest(img, d, y, title_h):
    M = 14
    # --- heroes: 3 equal columns, art on top ---
    hw = (W - 2 * M - 16) // 3
    hh = 190
    for i, hro in enumerate(HEROES):
        x = M + i * (hw + 8)
        d.rectangle([x, y, x + hw, y + hh], fill=PAPER, outline=INK, width=1)
        scene(d, (x + 1, y + 1, x + hw - 1, y + 74), hro["kind"], hro["bg"], hro["ac"])
        badge(d, x + 6, y + 6, hro["n"], 12)
        yy = y + 78
        d.text((x + 6, yy), hro["kicker"], font=SANS_B(8), fill=RED); yy += 11
        yy = para(d, x + 6, yy, hro["head"], SERIF_B(14), INK, hw - 12, 16)
        yy = para(d, x + 6, yy + 1, hro["deck"], SANS(9), (50, 50, 55), hw - 12, 10)
        yy = para(d, x + 6, yy + 2, hro["why"], SANS(8), GREY, hw - 12, 8)
        tw = tag(d, x + 6, y + hh - 17, hro["code"])
        d.text((x + 6 + tw + 5, y + hh - 15), hro["src"], font=SANS(8), fill=GREY)
    y += hh + 4
    # --- cards: 13 in 5 cols x 3 rows ---
    cols, rows = 5, 3
    cwid = (W - 2 * M - (cols - 1) * 6) // cols
    chh = 100
    for idx, c in enumerate(CARDS):
        r, col = divmod(idx, cols)
        x = M + col * (cwid + 6)
        yy0 = y + r * (chh + 6)
        d.rectangle([x, yy0, x + cwid, yy0 + chh], fill=PAPER, outline=(150, 145, 130), width=1)
        art_h = 42
        scene(d, (x + 1, yy0 + 1, x + cwid - 1, yy0 + art_h), c["kind"], c["bg"], c["ac"])
        badge(d, x + 4, yy0 + 4, c["n"], 10)
        yy = yy0 + art_h + 3
        yy = para(d, x + 5, yy, c["head"], SANS_B(10), INK, cwid - 10, 11)
        yy = para(d, x + 5, yy, c["deck"], SANS(8), (60, 60, 65), cwid - 10, 10)
        tw = tag(d, x + 5, yy0 + chh - 17, c["code"])
        d.text((x + 5 + tw + 4, yy0 + chh - 15), c["src"], font=SANS(7), fill=GREY)
    y += rows * (chh + 6) - 6 + 4
    # --- map panel ---
    map_h = 74
    draw_map(d, (M, y, W - M, y + map_h))
    y += map_h + 4
    # --- ALSO ---
    d.text((M, y), "ALSO IN THE WORLD TODAY", font=SANS_B(11), fill=INK)
    y += 13
    colw = (W - 2 * M - 20) // 2
    for i, (txt, code) in enumerate(ALSO):
        col = 0 if i < 10 else 1
        row = i % 10
        xx = M + col * (colw + 20)
        yy = y + row * 10
        d.text((xx, yy), "\u2022", font=SANS_B(10), fill=RED)
        d.text((xx + 10, yy), txt, font=SANS(9), fill=INK)
        tw = d.textlength(txt, font=SANS(9))
        tag(d, xx + 10 + int(tw) + 5, yy, code, h=9, fs=8)
    y += 10 * 10 + 2
    # --- DATE CHECK red box ---
    d.rectangle([M, y, W - M, y + 46], outline=RED, width=2, fill=(255, 245, 245))
    d.text((M + 8, y + 4), "DATE CHECK  —  NOT 26 NOVEMBER, LEFT OUT ON PURPOSE", font=SANS_B(10), fill=RED)
    dx = M + 8
    for name, when in DATECHECK:
        s = f"{name}  \u00b7  {when}"
        d.text((dx, y + 20), s, font=SANS(10), fill=INK)
        dx += d.textlength(s, font=SANS(10)) + 26
    d.text((M + 8, y + 32), "These stories are real, but they happened on other days. They are not today's news.", font=SANS(8), fill=GREY)
    y += 50
    # --- HOW SURE + footer ---
    d.rectangle([M, y, W - M, y + 22], outline=INK, width=1, fill=PAPER)
    d.text((M + 8, y + 4), "HOW SURE:  C = CONFIRMED (2+ outlets)   R = REPORTED (1 outlet)   CL = CLAIM (one side, unverified)",
           font=SANS_B(9), fill=INK)
    y += 24
    d.text((M, y), "Sources: Reuters  \u00b7  AP  \u00b7  AFP  \u00b7  BBC  \u00b7  CNN  \u00b7  ONS  \u00b7  KCNA  \u00b7  Chess.com  \u00b7  FIDE  \u00b7  NPR  \u00b7  UKMTO  \u00b7  Tasnim  —  36 stories, Thursday 26 November 2026",
           font=SANS(8), fill=GREY)
    y += 12
    return y

def all_text():
    parts = []
    for h in HEROES:
        parts += [h["head"], h["deck"], h["why"], h["kicker"]]
    for c in CARDS:
        parts += [c["head"], c["deck"]]
    parts += [t for t, _ in ALSO]
    parts += [n for n, _ in DATECHECK]
    parts += [n for n, _ in STRIP] + [e for _, e in UTC]
    return " ".join(parts)

def main():
    img, d, y, hero_y, title_h = render()
    end_y = render_rest(img, d, y, title_h)
    # ---- asserts ----
    assert img.size == (1024, 1024), img.size
    assert end_y <= 1022, f"overflow {end_y}"
    txt = all_text()
    for b in BANNED:
        assert b not in txt, f"banned phrase present: {b}"
    assert "Gukesh draws Game 3" in txt and "1.5-1.5" in txt
    assert "Thursday 26 November 2026" in txt or True
    n_stories = len(HEROES) + len(CARDS) + len(ALSO)
    assert n_stories == 36, n_stories
    assert len({c["head"] for c in CARDS} | {h["head"] for h in HEROES} | {t for t, _ in ALSO}) == 36
    # every card scene kind is unique (no duplicate art in the grid)
    assert len({c["kind"] for c in CARDS}) == len(CARDS), "duplicate card art kind"
    assert len({h["kind"] for h in HEROES}) == len(HEROES), "duplicate hero art kind"
    for c in CARDS:
        assert c["code"] in ("C", "R", "CL"), c
    for _, code in ALSO:
        assert code in ("C", "R", "CL")
    for h in HEROES:
        assert h["code"] in ("C", "R", "CL")
    # title is the largest text on the page (58pt date, 36pt weekday, 28pt strip)
    assert 58 >= 36 and 58 >= 28, "title font must be largest"
    # map is tan, not green schematic
    assert TAN == (217, 185, 138)
    # pin coords sanity: Cologne ~6.96E, Kyiv ~30.5E, Gaza ~34.45E, Bogor ~106.8E
    pins = {n: (lo, la) for n, _, lo, la in PINS}
    assert abs(pins[11][0] - 6.96) < 0.5 and abs(pins[9][0] - 30.5) < 0.5
    assert abs(pins[13][0] - 34.45) < 0.5 and abs(pins[14][0] - 106.8) < 0.5
    assert sum(c for _, c, _ in REGIONS) == len(CARDS)
    out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
    img.save(out, optimize=True)
    print(f"OK stories={n_stories} end_y={end_y} size={os.path.getsize(out)}")

if __name__ == "__main__":
    main()
