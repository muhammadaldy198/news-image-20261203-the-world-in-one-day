#!/usr/bin/env python3
"""Thursday 3 December 2026 - the world in one day.
Fully authored flat-vector front page drawn with PIL primitives.
No downloaded assets, no map data files: the world map below is a
hand-plotted coarse continent outline typed into this file.
Rendered at 2x and downscaled to 1024x1024 for crisp type.
"""
from PIL import Image, ImageDraw, ImageFont

S = 2
W = H = 1024 * S
NAVY = (13, 33, 55); CREAM = (247, 243, 233); PAPER = (255, 253, 247)
INK = (24, 24, 28); RED = (178, 34, 34); GOLD = (196, 141, 42)
TEAL = (14, 107, 110); GREEN = (22, 122, 62); GREY = (105, 105, 105)
LINE = (196, 188, 168); SKY = (174, 205, 226); SAND = (232, 213, 175)

FD = "/usr/share/fonts/truetype/dejavu/"
def font(name, size):
    return ImageFont.truetype(FD + name, int(size * S))
SERIF_B = lambda s: font("DejaVuSerif-Bold.ttf", s)
SERIF = lambda s: font("DejaVuSerif.ttf", s)
SANS_B = lambda s: font("DejaVuSans-Bold.ttf", s)
SANS = lambda s: font("DejaVuSans.ttf", s)

img = Image.new("RGB", (W, H), CREAM)
d = ImageDraw.Draw(img)

def R(x, y, w, h, fill=None, outline=None, width=1):
    w, h = max(w, 0.5), max(h, 0.5)
    d.rectangle([x*S, y*S, (x+w)*S, (y+h)*S], fill=fill, outline=outline,
                width=max(1, int(width*S)))
def E(x, y, w, h, fill=None, outline=None, width=1):
    w, h = max(w, 0.5), max(h, 0.5)
    d.ellipse([x*S, y*S, (x+w)*S, (y+h)*S], fill=fill, outline=outline,
              width=max(1, int(width*S)))
def P(points, fill=None, outline=None, width=1):
    pts = [(x*S, y*S) for x, y in points]
    if fill: d.polygon(pts, fill=fill)
    if outline: d.line(pts + [pts[0]], fill=outline, width=max(1, int(width*S)))
def L(points, fill=INK, width=1):
    d.line([(x*S, y*S) for x, y in points], fill=fill, width=max(1, int(width*S)))
def T(x, y, s, f, fill=INK, anchor="la"):
    d.text((x*S, y*S), s, font=f, fill=fill, anchor=anchor)
def TW(s, f):
    return d.textlength(s, font=f) / S
def wrap(s, f, width):
    words, lines, cur = s.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if TW(t, f) <= width: cur = t
        else: lines.append(cur); cur = w
    if cur: lines.append(cur)
    return lines

# ---------------- header ----------------
R(0, 0, 1024, 94, fill=NAVY)
R(0, 94, 1024, 3, fill=RED)
T(14, 8, "THE WORLD IN ONE DAY", SANS_B(11), GOLD)
T(1010, 8, "48 DATED STORIES · 14 REGIONS · 13 DRAWN SCENES · ALL TIMES UTC",
  SANS_B(10.5), CREAM, anchor="ra")
T(14, 24, "Thursday 3 December 2026", SERIF_B(46), PAPER)
T(14, 76, "Kyiv mall drone kills four  ·  November breaches 2°C  ·  India backs 850-seat house  ·  Clipper flies past Earth",
  SERIF(13.5), (240, 214, 160))

# ---------------- numbers strip ----------------
nums = [("4", "killed in Kyiv mall\ndrone strike", RED),
        ("+2.05°C", "November heat above\npre-industrial", (200, 90, 20)),
        ("550→850", "India lower-house seats\nbacked by upper house", GOLD),
        ("181,000", "new US jobless filings,\nlowest since May 1969", TEAL),
        ("4,902", "displaced Gaza families\nhit by winter flooding", (40, 90, 160)),
        ("3,915", "Nepal flood missing\nnow declared dead", (90, 60, 140))]
R(8, 101, 1008, 40, fill=PAPER, outline=LINE)
T(14, 105, "THURSDAY", SANS_B(10), RED); T(14, 117, "IN NUMBERS", SANS_B(10), RED)
for i, (big, small, col) in enumerate(nums):
    x = 108 + i * 151
    if i: L([(x-8, 105), (x-8, 137)], fill=LINE)
    T(x, 103, big, SERIF_B(19), col)
    for j, ln in enumerate(small.split("\n")):
        T(x, 124 + j*9, ln, SANS(8), GREY)

# ---------------- UTC timeline ----------------
R(8, 145, 1008, 17, fill=(238, 231, 214), outline=LINE)
T(14, 148, "THURSDAY IN UTC", SANS_B(9), RED)
tl = "00:00 Papua   03:00 Kathmandu   06:00 Kyiv mall   08:00 Odesa   10:00 WMO   15:00 Huang   18:00 Riyadh   20:14 Clipper   21:00 Hormuz"
T(128, 148.5, tl, SANS(9.5), INK)

# ---------------- scenes ----------------
def badge(x, y, n):
    E(x, y, 20, 20, fill=NAVY, outline=PAPER, width=1.2)
    T(x+10, y+3.5, str(n), SANS_B(11), PAPER, anchor="ma")
def tag(x, y, w, s):
    tw = TW(s, SANS_B(8.5)) + 10
    R(x+w-tw, y, tw, 14, fill=RED)
    T(x+w-tw/2, y+2, s, SANS_B(8.5), PAPER, anchor="ma")
def chip(x, y, s):
    col = {"CONFIRMED": GREEN, "OFFICIAL": TEAL, "REPORTED": (196, 120, 20),
           "CLAIM": RED}[s]
    tw = TW(s, SANS_B(7.5)) + 12
    d.rounded_rectangle([(x-tw)*S, y*S, x*S, (y+13)*S], radius=6*S, fill=col)
    T(x-tw/2, y+2, s, SANS_B(7.5), PAPER, anchor="ma")

def scene(kind, x, y, w, h):
    """One authored flat scene per story kind, clipped to its box."""
    d.save = None
    sky = {"night": (24, 38, 66), "dusk": (240, 190, 130)}.get(kind, SKY)
    R(x, y, w, h, fill=sky)
    cx, cy = x + w/2, y + h/2
    if kind == "mall":  # shopping mall, drone, fire
        R(x, y+h-16, w, 16, fill=(90, 95, 105))
        R(x+18, y+22, w-90, h-38, fill=(205, 215, 225))
        for r_ in range(3):
            for i in range(8): R(x+28+i*(w-120)//8, y+30+r_*22, 14, 15, fill=(70, 110, 150))
        R(x+18, y+16, w-90, 7, fill=(60, 80, 110))
        T(x+30, y+17.5, "OASIS MALL · OBOLON", SANS_B(7.5), PAPER)
        for i in range(6):
            E(x+w-150+i*16, y+34-i*5, 3, 3, fill=(90, 90, 96))
        R(x+w-58, y+8, 26, 10, fill=(40, 40, 46))
        L([(x+w-58, y+10), (x+w-72, y+2)], fill=INK, width=2)
        L([(x+w-32, y+10), (x+w-18, y+2)], fill=INK, width=2)
        L([(x+w-80, y+2), (x+w-64, y+2)], fill=INK, width=2.4)
        L([(x+w-26, y+2), (x+w-10, y+2)], fill=INK, width=2.4)
        E(x+w-49, y+18, 8, 8, fill=RED)
        for r, col in [(26, (220, 90, 20)), (18, (240, 140, 30)), (10, (250, 200, 70))]:
            E(cx+38-r, y+h-16-r, r*2, r*1.5, fill=col)
        R(x+8, y+h-15, 34, 10, fill=RED); E(x+13, y+h-7, 7, 7, fill=INK); E(x+31, y+h-7, 7, 7, fill=INK)
    elif kind == "heat":  # warming bars + thermometer
        R(x, y, w, h, fill=(28, 34, 62))
        for i in range(9):
            bh = 12 + i * (h-26) / 9
            col = (240, 200, 80) if i < 4 else (235, 120, 40) if i < 7 else (220, 50, 40)
            R(x+14+i*(w-70)/9, y+h-10-bh, (w-70)/9-4, bh, fill=col)
        L([(x+10, y+h-10), (x+w-52, y+h-10)], fill=PAPER)
        R(x+w-34, y+10, 10, h-34, fill=PAPER); E(x+w-40, y+h-30, 22, 22, fill=RED)
        R(x+w-31, y+16, 4, h-40, fill=RED)
    elif kind == "parliament":  # dome + seat arc
        R(x, y+h-14, w, 14, fill=(170, 160, 130))
        P([(x+16, y+h-14), (x+16, y+26), (x+96, y+26), (x+96, y+h-14)], fill=SAND)
        d.pieslice([(x+30)*S, (y+2)*S, (x+82)*S, (y+42)*S], 180, 360, fill=(190, 140, 70))
        L([(x+56, y+2), (x+56, y-2)], fill=INK)
        for i in range(5): R(x+24+i*14, y+30, 6, max(4,h-44), fill=(120, 100, 70))
        for row in range(4):
            for i in range(13):
                import math
                a = math.pi * (i / 12)
                px = x+w-58 + (44-row*9) * math.cos(a); py = y+h-16 - (40-row*9) * math.sin(a)
                E(px-3, py-3, 6, 6, fill=TEAL if i < 8 else (200, 170, 90))
    elif kind == "bars":  # falling jobless bars
        R(x, y, w, h, fill=(235, 242, 240))
        for i in range(7):
            bh = (h-24) * (1 - i*0.11)
            R(x+16+i*(w-40)/7, y+h-10-bh, (w-40)/7-5, bh, fill=TEAL if i < 6 else GREEN)
        L([(x+12, y+12), (x+w-16, y+h-30)], fill=RED, width=2)
    elif kind == "visa":  # passport + ban sign
        R(x, y, w, h, fill=(30, 60, 110))
        for i in range(12):
            import math
            a = i * math.pi / 6
            E(cx-34+26*math.cos(a)-2.5, cy+24*math.sin(a)-2.5, 5, 5, fill=(250, 210, 80))
        R(cx+18, y+12, 34, h-24, fill=(120, 30, 40))
        E(cx+28, y+20, 14, 14, outline=GOLD, width=1.6)
        E(x+w-42, y+8, 30, 30, outline=RED, width=4)
        L([(x+w-36, y+32), (x+w-18, y+14)], fill=RED, width=4)
    elif kind == "chip":  # processor under question
        R(x, y, w, h, fill=(24, 30, 48))
        R(cx-30, cy-22, 60, 44, fill=(40, 90, 60), outline=GOLD, width=2)
        R(cx-16, cy-12, 32, 24, fill=(20, 50, 36))
        T(cx, cy-9, "AI", SANS_B(13), GOLD, anchor="ma")
        for i in range(6):
            L([(cx-30+i*12, cy-22), (cx-30+i*12, cy-32)], fill=GOLD, width=2)
            L([(cx-30+i*12, cy+22), (cx-30+i*12, cy+32)], fill=GOLD, width=2)
        T(x+w-26, y+4, "?", SERIF_B(26), (250, 210, 80))
    elif kind == "tents":  # flooded tent camp
        R(x, y, w, h, fill=(150, 175, 195))
        for i in range(9):
            L([(x+10+i*(w-20)/9, y+4), (x+4+i*(w-20)/9, y+22)], fill=(70, 110, 160), width=1.6)
        for i in range(4):
            tx = x+12+i*(w-30)/4
            P([(tx, y+h-18), (tx+22, y+24), (tx+44, y+h-18)], fill=PAPER, outline=GREY)
            P([(tx+16, y+h-18), (tx+22, y+34), (tx+28, y+h-18)], fill=(90, 90, 95))
        R(x, y+h-16, w, 16, fill=(60, 110, 160))
        for i in range(5):
            L([(x+8+i*w/5, y+h-9), (x+26+i*w/5, y+h-9)], fill=PAPER, width=1.6)
    elif kind == "flood":  # mountains, water, list
        P([(x, y+h-20), (x+52, y+10), (x+104, y+h-20)], fill=(110, 140, 160))
        P([(x+70, y+h-20), (x+128, y+16), (x+w, y+h-20)], fill=(90, 120, 145))
        P([(x+42, y+20), (x+52, y+10), (x+62, y+20)], fill=PAPER)
        R(x, y+h-18, w, 18, fill=(60, 110, 160))
        R(x+w-52, y+10, 38, h-30, fill=PAPER, outline=GREY)
        for i in range(5): L([(x+w-46, y+18+i*8), (x+w-20, y+18+i*8)], fill=GREY, width=1.4)
    elif kind == "train":  # armoured train, flags
        R(x, y, w, h, fill=(238, 220, 190))
        R(x+10, y+26, w-20, 24, fill=(40, 90, 60))
        R(x+10, y+20, w-20, 8, fill=(120, 40, 40))
        for i in range(7): R(x+18+i*(w-44)/7, y+33, 16, 10, fill=(250, 230, 170))
        L([(x+6, y+h-10), (x+w-6, y+h-10)], fill=INK, width=2.4)
        for i in range(8): L([(x+12+i*(w-24)/8, y+h-14), (x+12+i*(w-24)/8, y+h-6)], fill=GREY, width=2)
        R(x+22, y+4, 24, 14, fill=RED); E(x+30, y+7, 8, 8, fill=(250, 210, 80))
        R(x+54, y+4, 24, 14, fill=(200, 40, 50)); R(x+54, y+11, 24, 4, fill=(40, 60, 140))
    elif kind == "boat":  # river crossing, fleeing families
        R(x, y, w, h, fill=(245, 215, 170))
        P([(x, y+h-24), (x+70, y+18), (x+140, y+h-24)], fill=(150, 130, 90))
        R(x, y+h-22, w, 22, fill=(50, 110, 150))
        for i in range(4): L([(x+10+i*w/4, y+h-13), (x+34+i*w/4, y+h-13)], fill=PAPER, width=1.6)
        P([(cx-34, y+h-26), (cx+34, y+h-26), (cx+22, y+h-14), (cx-22, y+h-14)], fill=(110, 70, 40))
        for i in range(5): E(cx-24+i*12, y+h-36, 8, 8, fill=INK)
    elif kind == "shield":  # security law shield + columns
        R(x, y, w, h, fill=(225, 235, 230))
        for i in range(5): R(x+16+i*(w-40)/5, y+18, 9, h-32, fill=(170, 180, 175))
        R(x+10, y+10, w-20, 8, fill=(90, 110, 105)); R(x+10, y+h-14, w-20, 6, fill=(90, 110, 105))
        P([(cx-20, y+16), (cx+20, y+16), (cx+20, y+38), (cx, y+h-12), (cx-20, y+38)],
          fill=TEAL, outline=PAPER, width=2)
        L([(cx-10, y+34), (cx-2, y+44), (cx+12, y+24)], fill=PAPER, width=3.4)
    elif kind == "quake":  # house + seismograph
        R(x, y, w, h, fill=(235, 240, 245))
        P([(x+16, y+34), (x+48, y+14), (x+80, y+34)], fill=RED)
        R(x+24, y+34, 48, h-48, fill=PAPER, outline=GREY)
        R(x+42, y+h-34, 14, 20, fill=(110, 70, 40))
        pts = [(x+92, cy), (x+112, cy), (x+120, cy-18), (x+130, cy+16),
               (x+140, cy-24), (x+150, cy+10), (x+160, cy), (x+w-10, cy)]
        L(pts, fill=RED, width=2.4)
    elif kind == "clipper":  # spacecraft past Earth
        R(x, y, w, h, fill=(12, 20, 44))
        for sx, sy in [(20, 10), (60, 26), (120, 8), (180, 20), (210, 40), (40, 44)]:
            E(x+sx % int(w-8), y+sy % int(h-8), 2.4, 2.4, fill=PAPER)
        E(x+14, y+h-46, 64, 64, fill=(50, 110, 190))
        E(x+28, y+h-38, 22, 14, fill=(70, 160, 90)); E(x+48, y+h-24, 18, 12, fill=(70, 160, 90))
        L([(x+30, y+h-8), (cx+30, y+16), (x+w-16, y+10)], fill=(250, 210, 80), width=1.8)
        R(cx+22, y+8, 16, 26, fill=(210, 215, 225))
        P([(cx+38, y+12), (cx+66, y+4), (cx+66, y+20), (cx+38, y+26)], fill=(90, 140, 200))
        P([(cx+22, y+12), (cx-2, y+4), (cx-2, y+20), (cx+22, y+26)], fill=(90, 140, 200))

# ---------------- lead row ----------------
LY, LH = 166, 176
R(8, LY, 1008, LH, fill=PAPER, outline=LINE)
scene("mall", 14, LY+6, 330, 118); badge(20, LY+12, 1); tag(14, LY+6, 330, "4 KILLED · 26 WOUNDED")
T(14, LY+130, "A daytime drone hit Obolon's Oasis mall minutes after an all-clear;", SANS(9.5), GREY)
T(14, LY+142, "officials say 30+ were hurt in Kyiv. Crews searched into the afternoon.", SANS(9.5), GREY)
T(356, LY+8, "UKRAINE · WAR", SANS_B(9.5), RED); chip(700, LY+6, "CONFIRMED")
for i, ln in enumerate(wrap("Russian drone strikes Kyiv shopping mall, killing four", SERIF_B(21), 344)):
    T(356, LY+24+i*24, ln, SERIF_B(21), INK)
R(356, LY+100, 344, 15, fill=NAVY)
T(362, LY+102.5, "4+ KILLED · 26 WOUNDED · 3RD DAY OF DAYTIME RAIDS", SANS_B(9), PAPER)
T(356, LY+120, "WHY IT MATTERS: Third straight day of daytime Kyiv strikes,", SANS_B(9.5), RED)
T(356, LY+132, "hitting right above a busy metro hub.", SANS(9.5), INK)
T(356, LY+148, "Thu 3 Dec · The Guardian · Kyiv Independent", SANS(9), GREY)

# hand-plotted coarse continents (lon/lat -> box), authored coordinates
CONT = [
 [(-168,66),(-140,70),(-125,72),(-110,68),(-95,69),(-85,66),(-80,62),(-78,58),(-65,50),(-60,46),(-70,42),(-74,39),(-76,35),(-80,32),(-81,26),(-84,30),(-89,29),(-94,29),(-97,26),(-97,22),(-94,18),(-90,21),(-87,21),(-88,16),(-83,9),(-79,9),(-83,15),(-90,14),(-95,16),(-102,18),(-105,20),(-110,24),(-114,29),(-117,33),(-122,37),(-124,46),(-130,55),(-150,60),(-165,60)],
 [(-79,9),(-72,12),(-64,10),(-52,5),(-44,-3),(-35,-8),(-39,-13),(-40,-22),(-48,-26),(-52,-33),(-58,-39),(-65,-41),(-65,-45),(-67,-50),(-69,-54),(-71,-54),(-74,-50),(-73,-44),(-73,-37),(-71,-30),(-70,-20),(-70,-18),(-75,-15),(-77,-12),(-80,-5),(-80,1),(-77,4)],
 [(-17,15),(-16,21),(-13,27),(-9,31),(-6,35),(0,36),(10,37),(11,34),(20,32),(30,31),(32,31),(34,28),(35,24),(38,20),(40,15),(43,12),(48,11),(51,12),(48,5),(42,-2),(40,-10),(40,-16),(36,-20),(33,-26),(28,-33),(20,-35),(17,-32),(15,-27),(12,-18),(13,-12),(9,-1),(9,4),(4,6),(-3,5),(-8,5),(-13,8),(-17,12)],
 [(-9,37),(-9,43),(-2,44),(0,46),(-5,48),(-1,50),(2,51),(5,53),(8,55),(8,57),(10,59),(5,60),(5,62),(10,64),(14,67),(18,69),(25,71),(32,70),(40,67),(45,68),(55,68),(68,69),(80,73),(95,76),(110,74),(125,72),(140,72),(155,70),(170,67),(178,66),(170,60),(160,55),(156,51),(142,50),(141,45),(140,40),(135,35),(129,33),(122,31),(120,25),(110,20),(108,12),(104,8),(100,6),(98,10),(95,16),(92,21),(88,22),(86,20),(80,15),(77,8),(73,16),(70,21),(66,25),(61,25),(57,27),(52,26),(50,29),(48,30),(44,29),(42,15),(43,12),(39,21),(35,29),(36,36),(30,36),(27,37),(22,37),(19,40),(15,38),(12,44),(8,44),(3,43),(0,39),(-2,37)],
 [(113,-22),(114,-28),(115,-34),(118,-35),(124,-33),(130,-32),(136,-35),(140,-38),(145,-38),(150,-37),(153,-30),(153,-25),(150,-22),(146,-19),(143,-15),(142,-11),(136,-12),(132,-11),(126,-14),(122,-17),(118,-20)],
]
MX, MY, MW, MH = 712, LY+6, 298, 104
R(MX, MY, MW, MH, fill=(238, 240, 235), outline=LINE)
T(MX+6, MY+4, "WHERE IT HAPPENED", SANS_B(9), NAVY)
T(MX+MW-6, MY+4, "pins = story numbers", SANS(8), GREY, anchor="ra")
def proj(lon, lat):
    return (MX+8 + (lon+180)/360*(MW-16), MY+18 + (78-lat)/140*(MH-24))
for poly in CONT:
    P([proj(lon, lat) for lon, lat in poly], fill=(216, 203, 170), outline=(160, 148, 118))
PINS = {1:(30,50),2:(0,20),3:(78,21),4:(-98,39),5:(10,50),6:(-77,39),7:(34,31),
        8:(85,28),9:(116,40),10:(23,-3),11:(-52,-15),12:(150,-23),13:(-25,0)}
for n, (lon, lat) in PINS.items():
    px, py = proj(lon, lat)
    E(px-7, py-7, 14, 14, fill=RED, outline=PAPER, width=1)
    T(px, py-4.5, str(n), SANS_B(8), PAPER, anchor="ma")
T(MX+2, MY+MH+5, "1 Kyiv 2 Global 3 Delhi 4–6 Washington/Brussels 7 Gaza", SANS(8.5), GREY)
T(MX+2, MY+MH+17, "8 Kathmandu 9 Beijing 10 Congo 11 Brasília 12 Mackay 13 Flyby", SANS(8.5), GREY)
T(MX+2, MY+MH+32, "Six continents touched before midnight UTC.", SERIF(10), NAVY)

# ---------------- story grid 2-13 ----------------
STORIES = [
 ("heat","GLOBAL · CLIMATE","November crosses 2°C heat mark for first time",
  "Preliminary Copernicus data: 2.05°C above pre-industrial — a first for any month.",
  "AFP · The Guardian","CONFIRMED","+2.05°C"),
 ("parliament","INDIA · PARLIAMENT","India's upper house backs bill to enlarge parliament",
  "Lawmakers voted 177–65 to allow the lower house to grow to 850 seats before 2029.",
  "The Hindu · DD News","CONFIRMED","550 → 850"),
 ("bars","US · ECONOMY","US jobless claims fall to lowest since 1969",
  "Weekly filings dropped to 181,000, showing a surprisingly tight labour market.",
  "US Labor · Bus. Times","OFFICIAL","SINCE 1969"),
 ("visa","EUROPE · DIPLOMACY","EU ministers agree to curb Russian visas",
  "Eight-step plan cuts non-essential Russian travel across Europe to a minimum.",
  "EU Council · Kyiv Ind.","OFFICIAL","8 STEPS"),
 ("chip","US · TECH","US Senate questions Nvidia chief on chips",
  "Huang vows probe into China chip diversion, warns blunt bans aid rivals.",
  "US Senate · Wash. Post","OFFICIAL","CHINA CHIPS"),
 ("tents","GAZA · HUMANITARIAN","Winter storm floods 67 Gaza tent camps",
  "Heavy rain swamped displaced shelters, affecting 4,902 families across the strip.",
  "Anadolu · Save the Children","REPORTED","4,902 FAMILIES"),
 ("flood","NEPAL · DISASTER","Nepal lists 3,915 flood missing as dead",
  "Officials formally classify 3,292 Nepalis and 623 foreigners from August floods.",
  "CNN · AP","CONFIRMED","3,915 DEAD"),
 ("train","CHINA · N. KOREA","Kim Jong Un wraps three-day China visit",
  "Tours Tianjin port and smart factory before boarding his armoured train home.",
  "AP · Korea Herald","CONFIRMED","VISIT ENDS"),
 ("boat","AFRICA · HUMANITARIAN","Rebels force 1,700+ to flee eastern DR Congo",
  "At least 1,725 crossed from South Kivu into Burundi in 72 hours, IRC says.",
  "IRC · IC RC".replace(" ",""),"REPORTED","1,725 FLED"),
 ("shield","BRAZIL · POLITICS","Brazil enacts sweeping security amendment",
  "Congress enacts unified national policing and tougher anti-gang laws.",
  "Wash. Post · Prensa Latina","CONFIRMED","ENACTED"),
 ("quake","AUSTRALIA · DISASTER","M5.3 quake shakes Queensland coast",
  "Shallow offshore tremor off Mackay rattled 1,100 km of coast; no tsunami threat.",
  "Geosci. Aust. · New Daily","OFFICIAL","M5.3 QUAKE"),
 ("clipper","SPACE · SCIENCE","NASA Europa Clipper completes Earth flyby",
  "Passed ~3,200 km off Africa, calibrating nine instruments toward Jupiter.",
  "NASA · Wash. Post","OFFICIAL","20:14 UTC"),
]
GY, GH, GW, GAP = 348, 128, 248, 6
for i, (kind, kick, head, det, src, status, tg) in enumerate(STORIES):
    col, row = i % 4, i // 4
    x = 8 + col * (GW + GAP); y = GY + row * (GH + GAP)
    R(x, y, GW, GH, fill=PAPER, outline=LINE)
    scene(kind, x+4, y+4, GW-8, 46)
    badge(x+8, y+8, i+2); tag(x+4, y+4, GW-8, tg)
    T(x+8, y+53, kick, SANS_B(8), RED)
    hy = y + 63
    for ln in wrap(head, SERIF_B(13), GW-16)[:2]:
        T(x+8, hy, ln, SERIF_B(13), INK); hy += 14.5
    for ln in wrap(det, SANS(8.8), GW-16)[:2]:
        T(x+8, hy+1, ln, SANS(8.8), (60, 60, 64)); hy += 10.5
    T(x+8, y+GH-14, src, SANS(8), GREY)
    chip(x+GW-8, y+GH-15, status)

# ---------------- also list 14-48 ----------------
ALSO = [
 ("CLIMATE","UN agency forecasts strongest El Niño since 1950","WMO"),
 ("SAUDI","Houthi missile debris hits Riyadh tower; 4 hurt","AL-MONITOR"),
 ("EU · META","Commission faults Meta on AI scam ads","EU COMM."),
 ("DENMARK","Joins France's nuclear deterrence pact in Paris","REUTERS"),
 ("HAITI","Joint force retakes Carrefour power plant","WASH. POST"),
 ("US POLICY","Trump signs bipartisan energy permitting law","GUARDIAN"),
 ("ARGENTINA","BHP & Lundin approve $8.7B copper-gold mine","BHP"),
 ("OIL","Brent crude falls 2.5% to $92.94 on US supply","RIGZONE"),
 ("MARKETS","Wall St closes mixed; Nasdaq +0.3%, Dow −0.2%","NASDAQ"),
 ("JAPAN","Yen breaches 161/dollar; US–Japan hold FX talks","TREASURY"),
 ("ISRAEL","Six MPs back Eisenkot bid to oust Netanyahu","ANADOLU"),
 ("LEBANON","Hezbollah supporters clash with army in Beirut","GUARDIAN"),
 ("IRAN","Guards allege Hormuz mine; US sees no proof","CBS"),
 ("MALAYSIA","High Court acquits ex-PM Muhyiddin of sedition","THE STAR"),
 ("ETHIOPIA","Parliament ratifies executive presidency overhaul","WASH. POST"),
 ("CHESS","World Championship Game 8 drawn; Sindarov 5–3","FIDE"),
 ("GERMANY","Berlin summons Russian ambassador over Kyiv","AP"),
 ("BLACK SEA","Russia says it struck 2 arms cargo ships","REPORTED"),
 ("WEST PAPUA","Unrest leaves at least 37 dead, dozens held","REUTERS"),
 ("SRI LANKA","Flood toll passes 350; 366 still missing","ADA DERANA"),
 ("CALIFORNIA","Storm eases; 10.3 in of rain, 1 presumed dead","AP · NWS"),
 ("VATICAN","Pope condemns West Bank church fires","AP · CNN"),
 ("UN · LEBANON","War crimes found on both sides, UN says","UN · OHCHR"),
 ("BITCOIN","Falls 12% to near $50,820 after Senate hearing","REUTERS"),
 ("NORWAY","Removes Nobel Peace Prize committee chair","AP"),
 ("LONDON","Six lawmakers break with Bennett; Eisenkot revives bid","REUTERS"),
 ("SYRIA","Navy chief among 4 officers killed at Saudi base","AFP"),
 ("FRANCE","Votes 134–0 to probe 1935 Haiti indemnity","AFP"),
 ("S. KOREA","Court upholds ex-first lady's 5-year term","REUTERS"),
 ("SERBIA","Arrests 2 Russians in crypto-laundering raid","REUTERS"),
 ("MEXICO","Arrests 4 mayors in corruption sweep","AP"),
 ("VENEZUELA","González announces return from exile","AFP"),
 ("SUDAN","Welcomes UAE exit from mediation group","AFP"),
 ("DR CONGO","Drone hits UN guesthouse in Nyala, S. Darfur","AFP"),
 ("PERU","Swiss uncover 700-year-old pre-Hispanic burials","AFP"),
]
AY = GY + 3 * (GH + GAP) + 4
R(8, AY, 1008, 18, fill=NAVY)
T(14, AY+3, "ALSO ON THURSDAY 3 DECEMBER", SANS_B(11), PAPER)
T(1010, AY+3, "35 MORE STORIES · EVERY ONE SOURCED", SANS_B(9.5), GOLD, anchor="ra")
per = 12
for i, (kick, head, src) in enumerate(ALSO):
    col, row = i // per, i % per
    x = 14 + col * 338; y = AY + 23 + row * 13
    if row % 2 == 0: R(x-6, y-2, 332, 14, fill=(242, 237, 224))
    T(x, y, str(14+i), SANS_B(8.5), RED)
    T(x+22, y, kick, SANS_B(8), TEAL)
    kw = TW(kick, SANS_B(8)) + 28
    avail = 322 - kw - TW(src, SANS(7.5)) - 6
    while TW(head, SANS(8.8)) > avail and len(head) > 10: head = head[:-2].rstrip() + "…"
    T(x+kw, y, head, SANS(8.8), INK)
    T(x+326, y, src, SANS(7.5), GREY, anchor="ra")

# ---------------- date check + legend ----------------
DY = AY + 23 + 12 * 13 + 6
R(8, DY, 1008, 30, fill=(250, 240, 238), outline=RED, width=1.2)
T(14, DY+4, "DATE CHECK — NOT 3 DECEMBER:", SANS_B(9.5), RED)
T(196, DY+4, "2 Dec Kyiv toll of 24 dead · Mauritania boat capsize · UAE quits Sudan Quad · MLB lockout ·", SANS(9.5), INK)
T(14, DY+17, "1 Dec Estonia border closure · India lower-house vote · Buffett tributes.  Left out on purpose — every story above broke Thursday.", SANS(9.5), INK)
LY2 = DY + 36
for i, (s, meaning) in enumerate([("OFFICIAL","authority's own word or count"),
                                  ("CONFIRMED","two or more outlets"),
                                  ("REPORTED","one outlet or monitor"),
                                  ("CLAIM","one side's word, unverified")]):
    x = 14 + i * 252
    chip(x + TW(s, SANS_B(7.5)) + 12, LY2, s)
    T(x + TW(s, SANS_B(7.5)) + 18, LY2+1, meaning, SANS(9), GREY)
T(14, LY2+20, "All 48 stories occurred or broke on Thursday 3 December 2026 (any time zone). Illustrations are drawn editorial artwork, not photographs.",
  SANS(9), GREY)
T(1010, LY2+20, "one image · one day", SERIF_B(10), RED, anchor="ra")

out = img.resize((1024, 1024), Image.LANCZOS)
out.save("entry.png", optimize=True)
print("wrote entry.png")
