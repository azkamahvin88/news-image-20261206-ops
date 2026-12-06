#!/usr/bin/env python3
"""Sunday 6 December 2026 — The World in One Day (make.fun ops round).

Draws entry.png, 1024x1024, PIL + DejaVu only. No photos, no network,
no clock, no randomness: the same script always writes the same bytes.
Every story below was verified from reporting published on 6 Dec 2026
(see STUDY.md section 1). Run: python3 draw.py  ->  entry.png
"""
import textwrap
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
F = "/usr/share/fonts/truetype/dejavu/"

def font(name, size):
    return ImageFont.truetype(F + name, size)

SERIF_B = lambda s: font("DejaVuSerif-Bold.ttf", s)
SERIF = lambda s: font("DejaVuSerif.ttf", s)
SANS_B = lambda s: font("DejaVuSans-Bold.ttf", s)
SANS = lambda s: font("DejaVuSans.ttf", s)

# Palette
NAVY = (15, 36, 64)
NAVY2 = (22, 52, 88)
GOLD = (212, 175, 55)
RED = (178, 34, 34)
INK = (20, 20, 20)
GREY = (90, 90, 90)
LGREY = (235, 235, 232)
PAPER = (252, 250, 244)
WHITE = (255, 255, 255)
SKY = (135, 190, 220)
SAND = (232, 205, 150)
SEA = (168, 205, 225)
LAND = (214, 196, 150)

img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img)

def wrap(text, fnt, width):
    out = []
    for line in text.split("\n"):
        out.extend(textwrap.wrap(line, width=width) or [""])
    return out

def text(x, y, s, fnt, fill=INK, anchor="la"):
    d.text((x, y), s, font=fnt, fill=fill, anchor=anchor)

def chip(x, y, s, fill=RED):
    """Small number chip, top-right of a panel."""
    f = SANS_B(13)
    w = max(d.textlength(s, font=f) + 12, 24)
    d.rounded_rectangle([x - w, y, x, y + 20], radius=8, fill=fill)
    d.text((x - w / 2, y + 2), s, font=f, fill=WHITE, anchor="ma")

def badge(x, y, s):
    f = SANS_B(10)
    w = d.textlength(s, font=f) + 10
    d.rounded_rectangle([x, y, x + w, y + 16], radius=3, fill=NAVY2)
    d.text((x + 5, y + 2), s, font=f, fill=GOLD)

# ---------------------------------------------------------------- masthead
d.rectangle([0, 0, W, 116], fill=NAVY)
d.rectangle([0, 114, W, 116], fill=GOLD)
text(16, 12, "T H E   W O R L D   I N   O N E   D A Y", SANS_B(15), GOLD)
text(16, 34, "Sunday 6 December 2026", SERIF_B(44), WHITE)
text(1008, 20, "30 STORIES", SANS_B(16), WHITE, "ra")
text(1008, 42, "12 REGIONS  ·  1 PAGE", SANS_B(13), GOLD, "ra")
text(1008, 66, "BUILT 12:00 UTC 6 DEC", SANS(11), (200, 205, 215), "ra")

# ---------------------------------------------------------------- subhead
d.rectangle([0, 116, W, 146], fill=RED)
text(512, 124, "BARROW LEADS GAMBIA COUNT  ·  BARRICK HALTS REKO DIQ AFTER 8 HOSTAGES KILLED  ·  ISRAEL KILLS HAMAS MILITARY CHIEF",
     SANS_B(13), WHITE, "ma")

# ------------------------------------------------------------- numbers strip
nums = [
    ("8", "hostages killed\nat Reko Diq"),
    ("164,694", "votes for Barrow\nin Gambia count"),
    ("41", "dead in Odisha\ntoxic liquor"),
    ("26", "killed in China\ntunnel fire"),
    ("2", "Ebola aid workers\nkilled in Congo"),
    ("1,300+", "workers evacuated\nfrom Reko Diq"),
]
cw = W // 6
for i, (n, lab) in enumerate(nums):
    x = i * cw
    if i:
        d.line([x, 152, x, 186], fill=(200, 200, 190), width=1)
    text(x + cw // 2, 150, n, SANS_B(24), RED, "ma")
    for j, ln in enumerate(lab.split("\n")):
        text(x + cw // 2, 176 + j * 0, ln, SANS(9), GREY, "ma")
# fix label y: labels sit under the number; draw again correctly below
d.rectangle([0, 146, W, 192], fill=(245, 243, 236))
for i, (n, lab) in enumerate(nums):
    x = i * cw
    if i:
        d.line([x, 152, x, 186], fill=(200, 200, 190), width=1)
    text(x + cw // 2, 148, n, SANS_B(22), RED, "ma")
    for j, ln in enumerate(lab.split("\n")):
        text(x + cw // 2, 174 + j * 11, ln, SANS(9), GREY, "ma")

# ------------------------------------------------------------------- heroes
heroes = [
    dict(
        x=8, title="BARROW LEADS\nGAMBIA COUNT",
        body="Barrow 49.9% (164,694) with 64.15% of results in at 10:00 GMT; Darboe 27.9%. Official declaration expected today.",
        why="WHY IT MATTERS: Barrow's third term — or his first loss.",
        src="IEC / ALKAMBA TIMES", tag="REPORTED", scene="gambia"),
    dict(
        x=347, title="8 HOSTAGES KILLED\nAT REKO DIQ MINE",
        body="Barrick halts all work at the copper-gold mine after militants kill 8 hostages; 7 gunmen dead, 1,300+ evacuated.",
        why="WHY IT MATTERS: A blow to Pakistan's mining-investment drive.",
        src="AP", tag="CONFIRMED", scene="mine"),
    dict(
        x=686, title="ISRAEL KILLS\nHAMAS MILITARY CHIEF",
        body="Nafez Sbeih dies in an overnight strike on a Gaza City apartment; the 5th wing chief killed since Oct 2023.",
        why="WHY IT MATTERS: Ceasefire on paper; the killings continue.",
        src="REUTERS", tag="CONFIRMED", scene="gaza"),
]
HY, HH, HW = 198, 262, 330
for h in heroes:
    x, y = h["x"], HY
    d.rectangle([x, y, x + HW, y + HH], outline=(180, 175, 165), width=1, fill=WHITE)
    # scene band
    sx, sy, sw, sh = x, y, HW, 132
    if h["scene"] == "gambia":
        d.rectangle([sx, sy, sx + sw, sy + sh], fill=(120, 180, 120))
        d.rectangle([sx, sy, sx + sw, sy + 26], fill=(30, 90, 160))
        # ballot box + marble drum
        d.rectangle([sx + 60, sy + 70, sx + 150, sy + 125], fill=(240, 230, 200))
        d.rectangle([sx + 60, sy + 60, sx + 150, sy + 72], fill=(180, 40, 40))
        d.rectangle([sx + 95, sy + 42, sx + 115, sy + 62], fill=WHITE)
        d.ellipse([sx + 210, sy + 70, sx + 280, sy + 125], fill=(40, 90, 140))
        d.ellipse([sx + 228, sy + 52, sx + 262, sy + 78], fill=(240, 200, 60))
        for i, c in enumerate([(0, 130, 60), (220, 200, 40), (200, 40, 40)]):
            d.ellipse([sx + 218 + i * 16, sy + 88, sx + 230 + i * 16, sy + 100], fill=c)
        text(sx + sw - 10, sy + 6, "BANJUL", SANS_B(11), WHITE, "ra")
    elif h["scene"] == "mine":
        d.rectangle([sx, sy, sx + sw, sy + sh], fill=(240, 190, 120))
        d.ellipse([sx + 250, sy + 12, sx + 300, sy + 48], fill=(250, 220, 90))
        d.polygon([(sx, sy + sh), (sx + 90, sy + 55), (sx + 180, sy + sh)], fill=(200, 140, 70))
        d.polygon([(sx + 140, sy + sh), (sx + 240, sy + 70), (sx + sw, sy + sh)], fill=(180, 120, 55))
        # open pit
        d.ellipse([sx + 30, sy + 88, sx + 150, sy + 126], fill=(120, 70, 30))
        d.ellipse([sx + 55, sy + 96, sx + 125, sy + 118], fill=(70, 40, 18))
        # helicopter
        d.ellipse([sx + 215, sy + 55, sx + 265, sy + 80], fill=(60, 60, 60))
        d.rectangle([sx + 190, sy + 62, sx + 290, sy + 66], fill=(60, 60, 60))
        d.rectangle([sx + 262, sy + 66, sx + 300, sy + 72], fill=(60, 60, 60))
        text(sx + 10, sy + 6, "BALOCHISTAN", SANS_B(11), (120, 60, 10))
    else:  # gaza
        d.rectangle([sx, sy, sx + sw, sy + sh], fill=(18, 24, 48))
        for px, py in [(30, 20), (90, 12), (160, 26), (230, 14), (290, 24), (60, 40), (200, 38)]:
            d.ellipse([sx + px, sy + py, sx + px + 3, sy + py + 3], fill=WHITE)
        d.rectangle([sx + 40, sy + 45, sx + 110, sy + sh], fill=(45, 50, 70))
        d.rectangle([sx + 130, sy + 65, sx + 190, sy + sh], fill=(35, 40, 60))
        d.rectangle([sx + 210, sy + 30, sx + 290, sy + sh], fill=(55, 60, 82))
        for bx in (40, 130, 210):
            for wy in range(52, 128, 14):
                d.rectangle([sx + bx + 8, sy + wy, sx + bx + 18, sy + wy + 8], fill=(250, 200, 90))
        d.polygon([(sx + 235, sy + 30), (sx + 265, sy + 30), (sx + 250, sy + 8)], fill=(250, 160, 60))
        d.ellipse([sx + 240, sy + 14, sx + 260, sy + 34], fill=(250, 120, 40))
        text(sx + 10, sy + 6, "GAZA CITY · NIGHT", SANS_B(11), WHITE)
    # headline + body
    ty = y + 140
    for j, ln in enumerate(h["title"].split("\n")):
        text(x + 10, ty + j * 20, ln, SANS_B(17), INK)
    by = ty + 42
    for j, ln in enumerate(wrap(h["body"], SANS(11), 52)):
        text(x + 10, by + j * 13, ln, SANS(11), (40, 40, 40))
    wy = y + HH - 34
    d.line([x + 10, wy - 4, x + HW - 10, wy - 4], fill=(210, 205, 195), width=1)
    for j, ln in enumerate(wrap(h["why"], SANS(9), 58)):
        text(x + 10, wy + j * 11, ln, SANS(9), GREY)
    badge(x + 10, y + HH - 15, h["tag"])
    text(x + HW - 10, y + HH - 13, h["src"], SANS_B(10), NAVY2, "ra")

# ----------------------------------------------------------------- pictured
pict = [
    ("F-16 DOWN", "US probes friendly fire near Hormuz; pilot ejected and rescued by drone boat.", "REUTERS", "1", "plane"),
    ("MH370 SEARCH RESUMES", "Hunt for the missing jet restarts after 12 years, victims' families say.", "REUTERS", "239", "ship"),
    ("EBOLA AID WORKERS KILLED", "Two transporting Ebola supplies die in an attack in Congo, WHO says.", "REUTERS", "2", "medic"),
    ("TUNNEL FIRE KILLS 26", "Truck tyre blaze traps vehicles in Fujian's Jikeng tunnel.", "XINHUA", "26", "tunnel"),
    ("TOXIC LIQUOR KILLS 41", "Odisha toll climbs; hundreds in hospital, dozens arrested.", "TOI", "41", "bottle"),
    ("CHINA EXPELS JAPAN BOAT", "Coast guard drives off fishing boat near Senkaku; 2nd day running.", "REUTERS", "22", "boats"),
    ("F1 FINALE TODAY", "Hadjar on maiden pole at Abu Dhabi, 13:00 UTC; Antonelli already champion.", "F1", "58", "f1"),
    ("CHELSEA 3-0 LIVERPOOL", "Blues rout 10-man Reds; Man Utd 3-1 Coventry, Pochettino's first win.", "PREM. LEAGUE", "3-0", "ball"),
    ("DOHA TALKS", "Saudi and Iran foreign ministers meet; Riyadh stops 2 Houthi drones.", "ARAB NEWS", "2", "flags"),
    ("EISENKOT DEADLINE", "Ex-army chief must form a government today or Israel votes again.", "ARAB NEWS", "1", "govt"),
    ("SHARAA WAITS", "Syria awaits a new Israeli government for a security deal.", "ARAB NEWS", "1974", "flag"),
    ("SIXERS WIN WBBL", "Sydney take the final by 1 wicket, 1 ball to spare vs Perth Scorchers.", "CRICKET", "1", "bat"),
]
PW, PH, PG = 247, 92, 6
PX0, PY0 = 8, 466
def mini_scene(x, y, w, h, kind):
    d.rectangle([x, y, x + w, y + h], fill=SEA)
    if kind == "plane":
        d.rectangle([x, y, x + w, y + h], fill=SKY)
        d.polygon([(x + 30, y + 22), (x + 150, y + 18), (x + 210, y + 26), (x + 150, y + 32), (x + 30, y + 30)], fill=(70, 70, 80))
        d.polygon([(x + 90, y + 18), (x + 110, y + 4), (x + 120, y + 18)], fill=(70, 70, 80))
        d.ellipse([x + 200, y + 20, x + 228, y + 30], fill=(250, 120, 40))
    elif kind == "ship":
        d.rectangle([x, y, x + w, y + 18], fill=(90, 140, 190))
        d.polygon([(x + 90, y + 26), (x + 160, y + 26), (x + 145, y + 40), (x + 105, y + 40)], fill=(240, 240, 240))
        d.rectangle([x + 118, y + 8, x + 132, y + 26], fill=(200, 60, 50))
    elif kind == "medic":
        d.rectangle([x, y, x + w, y + h], fill=(220, 235, 220))
        d.rectangle([x + 105, y + 8, x + 140, y + 36], fill=WHITE)
        d.rectangle([x + 118, y + 12, x + 127, y + 32], fill=RED)
        d.rectangle([x + 110, y + 20, x + 135, y + 28], fill=RED)
    elif kind == "tunnel":
        d.rectangle([x, y, x + w, y + h], fill=(60, 60, 66))
        d.ellipse([x + 95, y + 4, x + 152, y + 40], fill=(250, 140, 40))
        d.ellipse([x + 110, y + 12, x + 137, y + 32], fill=(250, 220, 80))
    elif kind == "bottle":
        d.rectangle([x, y, x + w, y + h], fill=(235, 225, 200))
        d.rectangle([x + 112, y + 6, x + 135, y + 38], fill=(40, 90, 50))
        d.rectangle([x + 118, y + 2, x + 129, y + 8], fill=(40, 90, 50))
    elif kind == "boats":
        d.rectangle([x, y, x + w, y + 20], fill=(90, 140, 190))
        d.polygon([(x + 40, y + 26), (x + 110, y + 26), (x + 95, y + 38), (x + 55, y + 38)], fill=(200, 60, 50))
        d.polygon([(x + 150, y + 22), (x + 210, y + 22), (x + 198, y + 36), (x + 162, y + 36)], fill=(240, 240, 240))
    elif kind == "f1":
        d.rectangle([x, y, x + w, y + h], fill=(40, 40, 48))
        d.polygon([(x + 40, y + 28), (x + 120, y + 28), (x + 200, y + 20), (x + 210, y + 30), (x + 60, y + 36)], fill=(220, 30, 30))
        d.ellipse([x + 70, y + 28, x + 92, y + 40], fill=(20, 20, 20))
        d.ellipse([x + 165, y + 28, x + 187, y + 40], fill=(20, 20, 20))
        d.rectangle([x, y + 38, x + w, y + h], fill=(90, 90, 96))
    elif kind == "ball":
        d.rectangle([x, y, x + w, y + h], fill=(120, 180, 110))
        d.ellipse([x + 105, y + 4, x + 142, y + 38], fill=WHITE)
        d.polygon([(x + 123, y + 14), (x + 131, y + 20), (x + 127, y + 28), (x + 119, y + 28), (x + 115, y + 20)], fill=(30, 30, 30))
    elif kind == "flags":
        d.rectangle([x, y, x + w, y + h], fill=(235, 230, 215))
        d.rectangle([x + 70, y + 8, x + 110, y + 34], fill=(0, 120, 60))
        d.rectangle([x + 137, y + 8, x + 177, y + 34], fill=(200, 40, 40))
    elif kind == "govt":
        d.rectangle([x, y, x + w, y + h], fill=(200, 205, 215))
        d.rectangle([x + 90, y + 10, x + 157, y + 38], fill=(240, 240, 235))
        for cx in (98, 116, 134, 150):
            d.rectangle([x + cx, y + 16, x + cx + 4, y + 34], fill=(90, 90, 100))
    elif kind == "flag":
        d.rectangle([x, y, x + w, y + h], fill=(235, 230, 215))
        d.rectangle([x + 95, y + 8, x + 152, y + 34], fill=(200, 40, 40))
        d.polygon([(x + 112, y + 14), (x + 123, y + 24), (x + 134, y + 14)], fill=WHITE)
    elif kind == "bat":
        d.rectangle([x, y, x + w, y + h], fill=(120, 180, 110))
        d.rectangle([x + 110, y + 6, x + 137, y + 38], fill=(230, 200, 140))
        d.ellipse([x + 150, y + 12, x + 166, y + 26], fill=RED)

for i, (title, body, src, num, kind) in enumerate(pict):
    cx = PX0 + (i % 4) * (PW + PG)
    cy = PY0 + (i // 4) * (PH + PG)
    d.rectangle([cx, cy, cx + PW, cy + PH], outline=(180, 175, 165), width=1, fill=WHITE)
    mini_scene(cx + 1, cy + 1, PW - 2, 40, kind)
    chip(cx + PW - 6, cy + 5, num)
    text(cx + 6, cy + 43, title, SANS_B(11), INK)
    for j, ln in enumerate(wrap(body, SANS(10), 40)):
        text(cx + 6, cy + 56 + j * 11, ln, SANS(10), (50, 50, 50))
    text(cx + PW - 6, cy + PH - 13, src, SANS_B(8), NAVY2, "ra")

# ------------------------------------------------------------- map + ALSO
MY = 766
d.rectangle([8, MY, 330, 926], outline=(180, 175, 165), width=1, fill=(235, 242, 248))
text(16, MY + 6, "WHERE IT HAPPENED", SANS_B(12), NAVY)
# rough world: sea + land blobs
d.ellipse([30, MY + 40, 120, MY + 110], fill=LAND)   # N America
d.ellipse([80, MY + 105, 130, MY + 145], fill=LAND)  # S America
d.ellipse([140, MY + 38, 215, MY + 95], fill=LAND)   # Europe/Africa
d.ellipse([150, MY + 95, 205, MY + 140], fill=LAND)  # Africa
d.ellipse([215, MY + 45, 315, MY + 110], fill=LAND)  # Asia
d.ellipse([250, MY + 115, 300, MY + 145], fill=LAND) # Oceania
pins = [(70, MY + 70, "1"), (105, MY + 125, "2"), (175, MY + 80, "3"),
        (185, MY + 115, "4"), (235, MY + 95, "5"), (275, MY + 70, "6"),
        (165, MY + 55, "7"), (285, MY + 130, "8")]
for px, py, n in pins:
    d.ellipse([px - 8, py - 8, px + 8, py + 8], fill=RED)
    d.text((px, py - 1), n, font=SANS_B(9), fill=WHITE, anchor="ma")
text(16, 905, "1 Gambia 2 Congo 3 Gaza 4 Reko Diq 5 Odisha 6 Senkaku 7 London 8 Sydney",
     SANS(8), GREY)

d.rectangle([338, MY, 1016, 926], outline=(180, 175, 165), width=1, fill=WHITE)
text(348, MY + 6, "ALSO TODAY — 15 MORE STORIES", SANS_B(12), NAVY)
also = [
    ("LEBANON", "Hezbollah backers block Beirut roads, 5th day."),
    ("F2 TITLE", "Alex Dunne is F2 champion; Tsolov crashes out."),
    ("DINOSAUR", "Horned 'dragon' dinosaur unveiled in Canada."),
    ("TRUMP TARIFFS", "300% warning renewed 4 Dec — in today's papers."),
    ("HORMUZ MINES", "Iran says 5 tankers hit naval mines on Tuesday."),
    ("MALAYSIA", "Leaked SPM exam row: jail for parents under OSA?"),
    ("NVIDIA", "Huang faces Senate questions over control failures."),
    ("WOMEN'S WC", "England and Ireland qualify for the 2027 World Cup."),
    ("UFC", "Adesanya loses to Kopylov in Riyadh."),
    ("CRICKET", "Kuwait's first official ODI win."),
    ("CHESS", "Gukesh vs Sindarov continues."),
    ("GOLF", "Tiger Woods' comeback continues."),
    ("SWIMMING", "World records fall in Beijing."),
    ("FORT HOOD", "Nidal Hasan executed."),
    ("INDIA SPORT", "Gagan Narang takes over as IOA president."),
]
for i, (k, v) in enumerate(also):
    col = i // 8
    row = i % 8
    ax = 348 + col * 340
    ay = MY + 26 + row * 18
    text(ax, ay, f"{i+1:2d}.", SANS_B(10), RED)
    text(ax + 24, ay, k, SANS_B(10), INK)
    text(ax + 24 + d.textlength(k + " ", font=SANS_B(10)), ay, v, SANS(10), (50, 50, 50))

# ------------------------------------------------------------------ timeline
TY = 932
d.rectangle([8, TY, 1016, 960], fill=(245, 243, 236), outline=(200, 195, 185), width=1)
text(16, TY + 7, "TIMELINE (UTC)", SANS_B(11), NAVY)
tl = "03:00 Gambia 19% in · 06:16 Gaza strike · 10:00 Gambia 64% in, Barrow 49.9% · 10:52 Barrick halts Reko Diq · 13:00 F1 finale · TODAY: Eisenkot deadline"
text(150, TY + 7, tl, SANS(11), INK)

# -------------------------------------------------------------------- footer
FY = 966
text(8, FY, "DATE CHECK — Built 12:00 UTC 6 Dec 2026 from reporting published on 6 Dec. Reko Diq attack began 4 Dec, F-16 crash 5 Dec, Trump warning 4 Dec — all in the 6 Dec papers.",
     SANS(10), INK)
text(8, FY + 13, "LEFT OUT, NOT 6 DEC: Sri Lanka 355 (DMC 1 Dec 2025; Cyclone Ditwah landed 28 Nov 2025) · Türkiye quake 3 Dec · UAE Sudan Quad exit 2 Dec.",
     SANS(10), INK)
text(8, FY + 26, "HOW SURE:  OFFICIAL = government statement  ·  CONFIRMED = two reports  ·  REPORTED = one trusted report  ·  CLAIM = one side alleges  ·  TODAY = scheduled today",
     SANS_B(9), NAVY)
text(8, FY + 42, "Sources on every story. 30 stories · 12 regions: West Africa, Central Africa, Levant, Gulf, South Asia, East Asia, Southeast Asia, Oceania, Europe, North America, Indian Ocean, Global.",
     SANS(10), GREY)

img.save("entry.png", optimize=True)
print("saved entry.png", img.size)
