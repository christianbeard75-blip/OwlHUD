# Cleanse and the swing timer joined to the cooldown box: three ways for the swing (my mock from the art, not the game).
# argv: art/amethyst, art/amethyst-expansion, screenshot, out.jpg, mock_cluster.py, mock_vitals.py
import sys, math
from PIL import Image, ImageDraw, ImageFont
src = open(sys.argv[5]).read()
exec(src[:src.index("# ---- the sheet ----")])
v = open(sys.argv[6]).read()
exec(v[v.index("track, fill = L("):v.index("def cluster(s, foot):")])
heart, spark, star, sword, cleanse = L(more, "icon_heart"), L(more, "icon_spark"), L(base, "star_mark"), L(more, "icon_sword"), L(base, "cleanse")
TEAL, SWING = (115, 230, 204), (255, 209, 82)

def fancy(s, x0, x1, y, h, frac, col, say, size, icon, isz, blocks=True):
    hbar(s, x0, x1, y, h, frac, col)
    pad, inner = h * 0.32, h * 0.6
    w = (x1 - x0) - 2 * pad
    layer = Image.new("RGBA", s.c.size, (0, 0, 0, 0)); d = ImageDraw.Draw(layer)
    fx0 = x0 + pad
    d.rectangle([s.at(fx0, y - inner / 2), s.at(fx0 + w * frac, y - inner / 2 + inner * 0.3)], fill=(255, 255, 255, 56))
    d.rectangle([s.at(fx0, y + inner / 2 - inner * 0.3), s.at(fx0 + w * frac, y + inner / 2)], fill=(0, 0, 0, 56))
    if blocks:
        for i in range(1, 10):
            cx = fx0 + w * i / 10
            d.rectangle([s.at(cx - 0.8, y - inner / 2), s.at(cx + 0.8, y + inner / 2)], fill=(8, 5, 20, 255))
            d.rectangle([s.at(cx + 0.8, y - inner / 2), s.at(cx + 1.6, y + inner / 2)], fill=(255, 255, 255, 66))
            d.rectangle([s.at(cx - 1.6, y - inner / 2), s.at(cx - 0.8, y + inner / 2)], fill=(0, 0, 0, 90))
    else:
        d.rectangle([s.at(fx0 + w * frac - 1.2, y - inner / 2 - 1), s.at(fx0 + w * frac + 1.2, y + inner / 2 + 1)], fill=(255, 255, 255, 235))
    s.c.alpha_composite(layer)
    s.put(tint(icon, (min(255, col[0] + 30), min(255, col[1] + 50), min(255, col[2] + 50))), x0 - 3 - isz / 2, y, isz)
    s.put(star, x1 - 1, y, h * 0.8)
    if say: s.text(x1 + 8, y, say, size, (255, 240, 240) if col == HP else ((255, 236, 170) if col == SWING else (200, 220, 255)), anchor="lm")
def arc(s, cx, cy, size, frac, col):
    # a ring whose lit part has grown frac of the way round from the top, over the same ring dimmed
    r = size * 1.32 / 2 * 0.915
    layer = Image.new("RGBA", s.c.size, (0, 0, 0, 0)); d = ImageDraw.Draw(layer)
    box = [s.at(cx - r, cy - r), s.at(cx + r, cy + r)]
    wd = round(size * 0.062 * Z)
    d.arc(box, -90, 270, fill=(col[0] // 3, col[1] // 3, col[2] // 3, 255), width=wd)
    d.arc(box, -90, -90 + 360 * frac, fill=col + (255,), width=wd)
    s.c.alpha_composite(layer)
def seal(s, x, swing=None):
    s.put(tint(glow, BLUE, 0.35), x, 0, 96)
    s.disc(x, 0, 56, None, None, ringcol=BLUE, label="COMMAND", labelcol=BLUE)
    if swing is not None: arc(s, x, 0, 56, swing, (120, 190, 255))
    h = 39 * 0.866; t = 39 / 2
    d = ImageDraw.Draw(s.c)
    for i, (px, py) in enumerate([(x - t / 2, -h / 6 + h / 4), (x + t / 2, -h / 6 + h / 4), (x, -h / 6 - h / 4)]):
        th = t * 0.866 * 0.92; tw = t * 0.92
        d.polygon([s.at(px, py - th / 2), s.at(px - tw / 2, py + th / 2), s.at(px + tw / 2, py + th / 2)], fill=(BLUE if i < 2 else (107, 94, 128)) + (255,), outline=(10, 8, 20, 255))
def cleanse_slot(s, x):
    # something to cleanse: the debuff's picture in the set's teal ring
    s.put(tint(glow, TEAL, 0.5), x, 0, 110)
    s.disc(x, 0, 56, (70, 150, 60), "Poison", ringcol=TEAL, label="CLEANSE", labelcol=TEAL)
def rowx(s, x0):
    s.disc(x0, 0, 56, HAM, "Hammer", dim=True)
    s.disc(x0 + 78, 0, 56, JUD, "Judge", ready=True, label="JUDGE")
    s.disc(x0 + 143, 0, 38, HS, "Strike", cooling=0.6)
    s.disc(x0 + 197, 0, 38, CON, "Consec", ready=True)

def option(kind):
    # x of the Hammer's place is 78; the cleanse slot stands at 0
    if kind == "A":
        s = Sheet(520, 170); s.ox, s.oy = 64, 56
        s.nine(panel, -51, -49, 416, 104, 48, 40, 48, 40, 0.3)
        cleanse_slot(s, 0); rowx(s, 78)
        s.put(tint(divider.rotate(90, expand=True), (255, 255, 255)), 314, 4, 5, 84)
        seal(s, 361, swing=0.62)
        fancy(s, -23, 368, 77, 14, 0.76, HP, "76%", 9, heart, 14)
        fancy(s, -23, 368, 92.5, 9, 0.97, MP, "97%", 7.5, spark, 11)
    elif kind == "B":
        s = Sheet(520, 184); s.ox, s.oy = 64, 56
        s.nine(panel, -51, -49, 416, 118, 48, 40, 48, 40, 0.3)
        cleanse_slot(s, 0); rowx(s, 78)
        s.put(tint(divider.rotate(90, expand=True), (255, 255, 255)), 314, 4, 5, 84)
        seal(s, 361)
        fancy(s, -23, 368, 75, 9, 0.62, SWING, "1.3", 7.5, sword, 12, blocks=False)
        fancy(s, -23, 368, 90, 14, 0.76, HP, "76%", 9, heart, 14)
        fancy(s, -23, 368, 105.5, 9, 0.97, MP, "97%", 7.5, spark, 11)
    else:
        s = Sheet(574, 170); s.ox, s.oy = 64, 56
        s.nine(panel, -51, -49, 470, 104, 48, 40, 48, 40, 0.3)
        cleanse_slot(s, 0); rowx(s, 78)
        s.disc(329, 0, 38, (120, 124, 140), "Sword", ringcol=(110, 90, 40))
        arc(s, 329, 0, 38, 0.62, GOLD)
        s.put(tint(divider.rotate(90, expand=True), (255, 255, 255)), 368, 4, 5, 84)
        seal(s, 415)
        fancy(s, -23, 422, 77, 14, 0.76, HP, "76%", 9, heart, 14)
        fancy(s, -23, 422, 92.5, 9, 0.97, MP, "97%", 7.5, spark, 11)
    return s.c

bg = Image.open(shot).convert("RGB").crop((860, 860, 860 + 660, 860 + 400))
def ground(w, h): return bg.resize((w, h), Image.BICUBIC).point(lambda v: int(v * 0.9)).convert("RGBA")
K = 0.6
SAY = { "A": "swing: the seal's own ring fills up to each swing", "B": "swing: a gold bar in the foot, over your health", "C": "swing: its own small circle, a gold ring that fills" }
parts = [(k, option(k)) for k in "ABC"]
full = parts
parts = [(k, im.resize((round(im.size[0] * K), round(im.size[1] * K)), Image.LANCZOS)) for k, im in parts]
W = max(im.size[0] for _, im in parts) + 20
H = sum(im.size[1] for _, im in parts) + 3 * 64 + 3 * 160 + 110
c = Image.new("RGBA", (W, H), (26, 24, 34, 255))
d = ImageDraw.Draw(c)
F = lambda s, b=True: ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSerif%s.ttf" % ("-Bold" if b else ""), s)
d.text((16, 30), "In all three: Cleanse is the slot at the far left, lit teal when there is something to cleanse", font=F(22, False), fill=(150, 235, 215), anchor="lm")
y = 64
for kind, im in parts:
    d.text((16, y + 22), kind, font=F(44), fill=(255, 219, 140), anchor="lm")
    d.text((70, y + 24), SAY[kind], font=F(27, False), fill=(232, 226, 250), anchor="lm")
    y += 64
    c.alpha_composite(ground(W - 20, im.size[1]), (10, y))
    c.alpha_composite(im, (10, y))
    y += im.size[1]
d.text((16, y + 24), "about the size on your screen", font=F(27, False), fill=(232, 226, 250), anchor="lm")
y += 50
for kind, im in full:
    sm = im.resize((round(im.size[0] * 0.78 / Z), round(im.size[1] * 0.78 / Z)), Image.LANCZOS)
    c.alpha_composite(ground(W - 20, 150), (10, y))
    c.alpha_composite(sm, (70, y + (150 - sm.size[1]) // 2))
    d.text((26, y + 75), kind, font=F(26), fill=(255, 219, 140), anchor="lm")
    y += 156
c.convert("RGB").save(out, quality=90)
print(c.size)
