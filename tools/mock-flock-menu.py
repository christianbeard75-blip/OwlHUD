# The Flock page of the Roost: as it is laid out now (from its code) and three cleaner ways (my mock, not the game).
# argv: art/amethyst, art/amethyst-expansion, out.jpg
import sys
from PIL import Image, ImageDraw, ImageFont
base, more, out = sys.argv[1:4]
Z = 1.5
def L(d, n): return Image.open("%s/%s.png" % (d, n)).convert("RGBA")
panel, star, track = L(more, "tooltip"), L(base, "star_mark"), L(more, "cast_track")
def F(s, bold=False): return ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans%s.ttf" % ("-Bold" if bold else ""), round(s * Z))
def FS(s, bold=True): return ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSerif%s.ttf" % ("-Bold" if bold else ""), round(s * Z))
GOLD, LILAC, IVORY, TEAL, DIM = (255, 219, 140), (197, 181, 238), (248, 242, 255), (117, 237, 218), (140, 132, 170)
W, H = 760, 340
class Page:
    def __init__(s, h=H):
        s.h = h
        s.c = Image.new("RGBA", (round(W * Z), round(h * Z)), (0, 0, 0, 0))
        s.nine(panel, 0, 0, W, h, 48, 40, 48, 40, 0.5)
        fill = Image.new("RGBA", s.c.size, (0, 0, 0, 0))
        ImageDraw.Draw(fill).rounded_rectangle([8 * Z, 8 * Z, (W - 8) * Z, (h - 8) * Z], radius=10 * Z, fill=(14, 9, 30, 235))
        s.c = Image.alpha_composite(fill, s.c)
        s.d = ImageDraw.Draw(s.c)
    def nine(s, im, x0, y0, x1, y1, l, t, r, b, sc):
        Wd, Hd = im.size
        xs = [x0 * Z, x0 * Z + l * sc * Z, x1 * Z - r * sc * Z, x1 * Z]; ys = [y0 * Z, y0 * Z + t * sc * Z, y1 * Z - b * sc * Z, y1 * Z]
        us, vs = [0, l, Wd - r, Wd], [0, t, Hd - b, Hd]
        for i in range(3):
            for j in range(3):
                w, h = round(xs[i + 1] - xs[i]), round(ys[j + 1] - ys[j])
                if w > 0 and h > 0: s.c.alpha_composite(im.crop((us[i], vs[j], us[i + 1], vs[j + 1])).resize((w, h), Image.LANCZOS), (round(xs[i]), round(ys[j])))
    def text(s, x, y, say, size, col, anchor="la", bold=False, serif=False):
        s.d.text((x * Z, y * Z), say, font=(FS(size, bold) if serif else F(size, bold)), fill=col + (255,), anchor=anchor)
    def box(s, x, y, w, h, fill, outline=None, r=4, width=1):
        s.d.rounded_rectangle([x * Z, y * Z, (x + w) * Z, (y + h) * Z], radius=r * Z, fill=fill, outline=outline, width=round(width * Z))
    def put(s, im, x, y, w, h):
        s.c.alpha_composite(im.resize((round(w * Z), round(h * Z)), Image.LANCZOS), (round(x * Z), round(y * Z))); s.d = ImageDraw.Draw(s.c)
    def bar(s, x, y, w, h, frac, col):
        s.box(x, y, w, h, (30, 24, 60, 255), (90, 70, 150, 255), r=h / 2)
        if frac > 0: s.box(x + 1, y + 1, max(h, (w - 2) * frac), h - 2, col + (255,), None, r=(h - 2) / 2)

TABS = ["Progress", "Money", "Travel", "Silly", "Endgame", "Records"]
PICKS = ["Level", "Levels gained", "Kills", "Quests done", "Dungeon runs", "Honour kills", "Deaths", "Longest life", "Items looted", "Rare and epic finds", "Gathered", "Lands charted"]
ROWS = [("Paul", 412, False), ("Owlishi", 367, True), ("Mira", 95, False)]

def now():
    p = Page()
    for i, t in enumerate(TABS):
        on = i == 0
        p.box(30 + i * 117, 6, 113, 20, (74, 54, 31, 245) if on else (17, 26, 48, 245), (120, 100, 60, 255) if on else (60, 60, 90, 255), r=3)
        p.text(30 + i * 117 + 56, 16, t, 8.5, (255, 214, 125) if on else (204, 222, 255), "mm")
    p.text(30, 36, "Flock goal", 8, TEAL); p.text(88, 36, "Slay 1500 enemies together this week", 8, IVORY)
    p.text(730, 36, "874 / 1500     Feathers  12", 8, IVORY, "ra")
    p.box(30, 53, 700, 5, (41, 48, 82, 255), r=0); p.box(30, 53, 408, 5, (71, 222, 196, 255), r=0)
    for i, t in enumerate(PICKS):
        on = i == 2
        p.box(30, 66 + i * 20, 166, 19, (74, 54, 31, 245) if on else (17, 26, 48, 245), (120, 100, 60, 255) if on else (60, 60, 90, 255), r=3)
        p.text(113, 75.5 + i * 20, t, 8, (255, 214, 125) if on else (204, 222, 255), "mm")
    p.text(212, 69, "Kills", 10, GOLD, bold=True); p.text(730, 70, "You  #2    367", 8, TEAL, "ra")
    for i in range(8):
        y = 90 + i * 23
        if i < len(ROWS):
            n, v, me = ROWS[i]
            p.box(210, y, 520, 22, (15, 66 if me else 23, 69 if me else 41, 245 if i % 2 == 0 else 186), r=0)
            p.box(259, y + 19, 260 * v / ROWS[0][1], 2, (79, 184, 230, 166), r=0)
            p.text(217, y + 5, "#%d" % (i + 1), 8, (255, 208, 113) if i == 0 else IVORY)
            p.text(259, y + 4, n + ("  (you)" if me else ""), 9, IVORY)
            p.text(719, y + 4, str(v), 9, (255, 208, 113) if i == 0 else IVORY, "ra")
    p.text(211, 283, "1 - 3 of 3 reported this week", 8, IVORY)
    p.text(30, 309, "Reset Mon 00:00 UTC. Level and lands carry over. Gold marks the highest score. Crown = last week's winner.", 8, IVORY)
    return p.c

def tile(p, x, y, w, h, name, leader, lv, mine, ahead):
    p.box(x, y, w, h, (24, 16, 52, 245), (150, 110, 220, 255) if not ahead else (255, 209, 82, 255), r=7, width=1.2)
    p.text(x + 12, y + 9, name, 9, LILAC)
    p.text(x + 12, y + 25, mine, 19, IVORY, bold=True)
    p.text(x + w - 12, y + 14, ("You lead" if ahead else leader + " leads"), 8, GOLD if ahead else DIM, "ra")
    p.text(x + w - 12, y + 30, ("+%s" % lv if ahead else lv), 9, GOLD if ahead else DIM, "ra")

def optA():
    # summary first: the week at a glance, the full board one press away
    p = Page()
    p.text(30, 16, "THIS WEEK", 15, GOLD, serif=True)
    p.text(730, 22, "resets Monday", 8.5, DIM, "ra")
    p.box(30, 46, 700, 58, (24, 16, 52, 245), (150, 110, 220, 255), r=8, width=1.2)
    p.text(46, 56, "Crown race", 9, LILAC)
    p.text(46, 72, "Paul 5", 17, IVORY, bold=True); p.text(132, 78, "categories", 8.5, DIM)
    p.text(714, 72, "You 3", 17, TEAL, "ra", bold=True)
    p.bar(230, 76, 380, 12, 5 / 8, (255, 209, 82)); p.box(230 + 380 * 5 / 8, 77, 380 * 3 / 8 - 1, 10, (71, 222, 196, 255), r=5)
    p.text(420, 60, "first to lead the most of 8 takes the crown", 8, DIM, "ma")
    tiles = [("Kills", "Paul", "412", "367", False), ("Quests done", "Paul", "31", "24", False), ("Gold earned", "", "18g", "42g", True), ("Levels gained", "", "1", "2", True)]
    for i, (n, ld, lv, mine, ahead) in enumerate(tiles):
        tile(p, 30 + i * 177, 114, 169, 62, n, ld, lv, mine, ahead)
    p.box(30, 188, 700, 46, (24, 16, 52, 245), (71, 222, 196, 200), r=8, width=1.2)
    p.text(46, 197, "Flock goal", 9, TEAL); p.text(46, 213, "Slay 1500 enemies together", 10.5, IVORY)
    p.bar(300, 206, 330, 12, 874 / 1500, (71, 222, 196)); p.text(714, 205, "874 / 1500", 10.5, IVORY, "ra")
    p.box(30, 250, 220, 40, (74, 54, 31, 245), (255, 209, 82, 255), r=8, width=1.4); p.text(140, 270, "All 48 numbers", 12, GOLD, "mm", bold=True)
    p.box(262, 250, 220, 40, (17, 26, 48, 245), (150, 110, 220, 255), r=8, width=1.2); p.text(372, 270, "Records", 12, LILAC, "mm", bold=True)
    p.text(730, 264, "Feathers  12", 10, GOLD, "ra")
    return p.c

def optB():
    # the same board, decluttered: bigger rows, fewer things at once
    p = Page()
    for i, t in enumerate(TABS):
        on = i == 0
        p.box(30 + i * 117, 12, 109, 28, (74, 54, 31, 245) if on else (24, 16, 52, 245), (255, 209, 82, 255) if on else (110, 90, 170, 255), r=14, width=1.3 if on else 1)
        p.text(30 + i * 117 + 54, 26, t, 10.5, GOLD if on else LILAC, "mm", bold=on)
    for i, t in enumerate(PICKS[:7]):
        on = i == 2
        p.box(30, 54 + i * 31, 190, 27, (74, 54, 31, 245) if on else (24, 16, 52, 245), (255, 209, 82, 255) if on else (70, 60, 120, 255), r=6, width=1.3 if on else 1)
        p.text(44, 67.5 + i * 31, t, 10, GOLD if on else IVORY, "lm", bold=on)
    p.text(125, 280, "more  v", 9, DIM, "mm")
    p.text(240, 56, "KILLS", 15, GOLD, serif=True); p.text(730, 62, "this week", 8.5, DIM, "ra")
    for i, (n, v, me) in enumerate(ROWS):
        y = 84 + i * 44
        p.box(240, y, 490, 38, (15, 60, 64, 245) if me else (24, 16, 52, 245), (71, 222, 196, 255) if me else (70, 60, 120, 255), r=7, width=1.3 if me else 1)
        p.text(254, y + 19, "#%d" % (i + 1), 13, GOLD if i == 0 else LILAC, "lm", bold=True)
        p.text(292, y + 12, n + ("  (you)" if me else ""), 10.5, IVORY, "lm", bold=me)
        p.bar(292, y + 22, 330, 9, v / ROWS[0][1], (255, 209, 82) if i == 0 else (120, 160, 255))
        p.text(716, y + 19, str(v), 14, GOLD if i == 0 else IVORY, "rm", bold=True)
    p.bar(240, 226, 400, 10, 874 / 1500, (71, 222, 196)); p.text(240, 242, "Flock goal: slay 1500 enemies together", 9, TEAL); p.text(730, 224, "874 / 1500", 10, IVORY, "ra")
    p.text(240, 290, "Resets Monday.  Gold = leading.", 8.5, DIM)
    return p.c

def optC():
    # a card for each kind of number: its headline and who leads it; a press opens that board
    p = Page()
    p.text(30, 16, "THE FLOCK", 15, GOLD, serif=True); p.text(730, 22, "this week  ·  resets Monday", 8.5, DIM, "ra")
    cards = [("Progress", "Kills", "Paul leads", "412 to your 367", False), ("Money", "Gold earned", "You lead", "42g to 18g", True), ("Travel", "Ground covered", "Paul leads", "61 mi to your 44", False),
             ("Silly", "Jumps", "You lead", "1,204 to 880", True), ("Endgame", "Bosses downed", "Paul leads", "9 to your 2", False), ("Records", "Weeks won", "Paul leads", "4 to your 2", False)]
    for i, (cat, stat, who, how, ahead) in enumerate(cards):
        x, y = 30 + (i % 3) * 236, 46 + (i // 3) * 104
        p.box(x, y, 228, 96, (24, 16, 52, 245), (255, 209, 82, 255) if ahead else (110, 90, 170, 255), r=9, width=1.3)
        p.text(x + 14, y + 10, cat.upper(), 11, GOLD, serif=True)
        p.text(x + 14, y + 34, stat, 10, LILAC)
        p.text(x + 14, y + 52, who, 14, TEAL if ahead else IVORY, bold=True)
        p.text(x + 14, y + 74, how, 9, DIM)
        p.text(x + 214, y + 12, {"Progress": "12 >", "Money": "10 >", "Travel": "8 >", "Silly": "10 >", "Endgame": "8 >", "Records": "12 >"}[cat], 8.5, DIM, "ra")
    p.bar(30, 266, 470, 12, 874 / 1500, (71, 222, 196)); p.text(30, 284, "Flock goal: slay 1500 enemies together", 9, TEAL); p.text(512, 264, "874 / 1500", 10.5, IVORY)
    p.text(730, 266, "Feathers  12", 10, GOLD, "ra")
    return p.c

parts = [("Now", "one page, as its code lays it out: 6 tabs, 12 small buttons, 8 rows", now()), ("A", "the week at a glance; the full board is one press away", optA()),
         ("B", "the same board with bigger rows and fewer things at once", optB()), ("C", "a card for each kind of number; press one to open it", optC())]
Wd = round(W * Z) + 20
Hd = sum(im.size[1] for *_, im in parts) + len(parts) * 62 + 10
c = Image.new("RGBA", (Wd, Hd), (26, 24, 34, 255)); d = ImageDraw.Draw(c)
T = lambda s, b=True: ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSerif%s.ttf" % ("-Bold" if b else ""), s)
y = 8
for k, say, im in parts:
    d.text((16, y + 26), k, font=T(40), fill=(255, 219, 140), anchor="lm")
    d.text((16 + (112 if k == "Now" else 52), y + 28), say, font=T(23, False), fill=(232, 226, 250), anchor="lm")
    y += 56
    c.alpha_composite(im, (10, y)); y += im.size[1] + 6
c.convert("RGB").save(out, quality=90)
print(c.size)
