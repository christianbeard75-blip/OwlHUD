# The cooldown box made calmer and clearer: three ways (my mock from the art, not the game).
# argv: art/amethyst, art/amethyst-expansion, screenshot, out.jpg, mock_cluster.py, mock_vitals.py, mock_more.py
import sys, math
from PIL import Image, ImageDraw, ImageFont
src = open(sys.argv[5]).read()
exec(src[:src.index("# ---- the sheet ----")])
v = open(sys.argv[6]).read()
exec(v[v.index("track, fill = L("):v.index("def cluster(s, foot):")])
m = open(sys.argv[7]).read()
exec(m[m.index("heart, spark, star, sword, cleanse = "):m.index("def cleanse_slot(s, x):")])
counter = L(more, "counter")

def plate(s, cx, cy, w, h, say, col, size=10):
    sc = h / 64.0; cap = 40 * sc; W, H = counter.size
    x0, x1 = cx - w / 2, cx + w / 2
    for (ux0, ux1, px0, px1) in ((0, 40, x0, x0 + cap), (40, W - 40, x0 + cap, x1 - cap), (W - 40, W, x1 - cap, x1)):
        s.put(counter.crop((ux0, 0, ux1, H)), (px0 + px1) / 2, cy, px1 - px0, h)
    s.text(cx, cy, say, size, col)
def zone(s, x0, x1, col, say, saycol, y0=-46, y1=62):
    layer = Image.new("RGBA", s.c.size, (0, 0, 0, 0)); d = ImageDraw.Draw(layer)
    d.rounded_rectangle([s.at(x0, y0), s.at(x1, y1)], radius=Z * 7, fill=col + (34,), outline=col + (120,), width=max(1, Z // 3))
    s.c.alpha_composite(layer)
    if say: s.text((x0 + x1) / 2, y0 - 9, say, 8.5, saycol)
def calm(s, cx, cy, size, col, letter, cooling=None):
    # ready, but not the one to press: a thin quiet gold ring, no glow
    s.disc(cx, cy, size, col, letter, cooling=cooling, ringcol=(150, 124, 60) if not cooling else None)
def next_mark(s, cx, cy, size):
    d = ImageDraw.Draw(s.c)
    y = cy - size * 0.66 - 9
    d.polygon([s.at(cx - 6, y - 5), s.at(cx + 6, y - 5), s.at(cx, y + 4)], fill=GOLD + (255,), outline=(60, 40, 0, 255))

def option(kind):
    s = Sheet(520, 188); s.ox, s.oy = 64, 72
    top = -49 if kind in ("N", "A") else -64
    s.nine(panel, -51, top, 416, 104, 48, 40, 48, 40, 0.3)
    spot = kind in ("A", "C")
    zones = kind in ("B", "C")
    if zones:
        zone(s, -40, 253, (255, 209, 82), "JUDGE" if spot else "ATTACK", GOLD)
        zone(s, 258, 330, (90, 166, 255), "COMMAND", BLUE)
        zone(s, 335, 406, (115, 230, 204), "CLEANSE", (70, 120, 110))
    # Hammer's place (dim), Judge, Strike, Consec
    s.disc(0, 0, 56, HAM, "Hammer", dim=True)
    if spot:
        s.put(tint(glow, GOLD, 0.95), 78, 0, 56 * 2.5)
        s.disc(78, 0, 56, JUD, "Judge", ready=True, label=None if zones else "JUDGE")
        if not zones: next_mark(s, 78, 0, 56)
        calm(s, 143, 0, 38, HS, "Strike")
        s.disc(197, 0, 38, CON, "Consec", cooling=0.5)
    else:
        s.disc(78, 0, 56, JUD, "Judge", ready=True, label="JUDGE" if not zones else None)
        s.disc(143, 0, 38, HS, "Strike", ready=True)
        s.disc(197, 0, 38, CON, "Consec", cooling=0.5)
    if not zones: s.put(tint(divider.rotate(90, expand=True), (255, 255, 255)), 236, 4, 5, 84)
    seal(s, 295 if zones else 283, swing=0.62)
    # the name under the seal goes when a plate or caption says it
    cx = 371 if zones else 361
    s.disc(cx, 0, 56, (60, 90, 70), "Cleanse", dim=True, ringcol=(60, 120, 110))
    if kind in ("N", "A"): plate(s, 182, -49, 150, 24, "COMMAND", (128, 194, 255))
    fancy(s, -23, 368, 77, 14, 0.76, HP, "76%", 9, heart, 14)
    fancy(s, -23, 368, 92.5, 9, 0.97, MP, "97%", 7.5, spark, 11)
    return s.c
# the seal() of mock_more writes COMMAND under the circle; in every picture here a plate or a caption says it instead
_seal = seal
def seal(s, x, swing=None):
    s.put(tint(glow, BLUE, 0.35), x, 0, 96)
    s.disc(x, 0, 56, None, None, ringcol=BLUE)
    if swing is not None: arc(s, x, 0, 56, swing, (120, 190, 255))
    h = 39 * 0.866; t = 39 / 2
    d = ImageDraw.Draw(s.c)
    for i, (px, py) in enumerate([(x - t / 2, -h / 6 + h / 4), (x + t / 2, -h / 6 + h / 4), (x, -h / 6 - h / 4)]):
        th = t * 0.866 * 0.92; tw = t * 0.92
        d.polygon([s.at(px, py - th / 2), s.at(px - tw / 2, py + th / 2), s.at(px + tw / 2, py + th / 2)], fill=(BLUE if i < 2 else (107, 94, 128)) + (255,), outline=(10, 8, 20, 255))
    s.disc(x + 27, -27, 22, (190, 150, 60), "", ringcol=BLUE)

bg = Image.open(shot).convert("RGB").crop((860, 860, 860 + 660, 860 + 400))
def ground(w, h): return bg.resize((w, h), Image.BICUBIC).point(lambda v: int(v * 0.9)).convert("RGBA")
K = 0.6
SAY = { "N": ("Now", "everything that is ready glows the same"),
        "A": ("A", "spotlight: only your next press glows, with a marker"),
        "B": ("B", "zones: attack, seal and cleanse each in its own tinted plate"),
        "C": ("C", "both: zones, and the word over the attack zone is your next press") }
parts = [(k, option(k)) for k in "NABC"]
full = parts
parts = [(k, im.resize((round(im.size[0] * K), round(im.size[1] * K)), Image.LANCZOS)) for k, im in parts]
W = max(im.size[0] for _, im in parts) + 20
H = sum(im.size[1] for _, im in parts) + 4 * 60 + 3 * 160 + 70
c = Image.new("RGBA", (W, H), (26, 24, 34, 255))
d = ImageDraw.Draw(c)
F = lambda s, b=True: ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSerif%s.ttf" % ("-Bold" if b else ""), s)
y = 8
for kind, im in parts:
    d.text((16, y + 26), SAY[kind][0], font=F(40), fill=(255, 219, 140), anchor="lm")
    d.text((16 + (118 if kind == "N" else 54), y + 28), SAY[kind][1], font=F(24, False), fill=(232, 226, 250), anchor="lm")
    y += 60
    c.alpha_composite(ground(W - 20, im.size[1]), (10, y))
    c.alpha_composite(im, (10, y))
    y += im.size[1]
d.text((16, y + 24), "about the size on your screen", font=F(26, False), fill=(232, 226, 250), anchor="lm")
y += 50
for kind, im in full[1:]:
    sm = im.resize((round(im.size[0] * 0.78 / Z), round(im.size[1] * 0.78 / Z)), Image.LANCZOS)
    c.alpha_composite(ground(W - 20, 154), (10, y))
    c.alpha_composite(sm, (70, y + (154 - sm.size[1]) // 2))
    d.text((26, y + 77), kind, font=F(26), fill=(255, 219, 140), anchor="lm")
    y += 160
c.convert("RGB").save(out, quality=90)
print(c.size)
