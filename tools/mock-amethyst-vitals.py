# Health and mana joined to the cooldown box: three ways (my mock from the art, not the game).
# argv: art/amethyst, art/amethyst-expansion, a screenshot to cut the ground from, out.jpg, mock_cluster.py
import sys
from PIL import Image, ImageDraw, ImageFont
src = open(sys.argv[5]).read()
exec(src[:src.index("# ---- the sheet ----")].replace("base, more, shot, out = sys.argv[1:5]", "base, more, shot, out = sys.argv[1:5]"))
track, fill = L(more, "cast_track"), L(more, "cast_fill")
HP, MP = (226, 46, 52), (72, 136, 255)

def hbar(s, x0, x1, y, h, frac, col, say=None, size=8.5, inside=False):
    # the track in three pieces (its ends kept), the fill inside it, the number after it or inside it
    sc = h / 32.0
    cap = 24 * sc
    W, H = track.size
    for (ux0, ux1, px0, px1) in ((0, 24, x0, x0 + cap), (24, W - 24, x0 + cap, x1 - cap), (W - 24, W, x1 - cap, x1)):
        im = track.crop((ux0, 0, ux1, H))
        s.put(im, (px0 + px1) / 2, y, px1 - px0, h)
    pad = h * 0.2
    fx0, fx1 = x0 + pad * 1.6, x1 - pad * 1.6
    fw = (fx1 - fx0) * frac
    f = tint(fill, col).crop((0, 6, int(fill.size[0] * frac), 26))
    s.put(f, fx0 + fw / 2, y, fw, h - 2 * pad)
    if say:
        if inside: s.text((x0 + x1) / 2, y, say, size, (255, 255, 255))
        else: s.text(x1 + 5, y, say, size, (255, 240, 240) if col == HP else (200, 220, 255), anchor="lm")
def vbar(s, x, y0, y1, w, frac, col, say):
    layer = Image.new("RGBA", s.c.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    a, b = s.at(x - w / 2 - 1.2, y0 - 1.2), s.at(x + w / 2 + 1.2, y1 + 1.2)
    d.rounded_rectangle([a, b], radius=Z * 2, fill=(12, 6, 24, 245), outline=(170, 120, 220, 255), width=max(1, Z // 2))
    a, b = s.at(x - w / 2, y1 - (y1 - y0) * frac), s.at(x + w / 2, y1)
    d.rectangle([a, b], fill=col + (255,))
    s.c.alpha_composite(layer)
    s.text(x, y0 - 9, say, 8.5, (255, 240, 240) if col == HP else (200, 220, 255))

def cluster(s, foot):
    s.nine(panel, -51, -49, 338, foot, 48, 40, 48, 40, 0.3)
    row(s, 0, False)
    s.put(tint(divider.rotate(90, expand=True), (255, 255, 255)), 236, 4, 5, 84)
    s.disc(283, 0, 56, None, None, ringcol=BLUE, label="COMMAND", labelcol=BLUE)
    s.put(tint(glow, BLUE, 0.35), 283, 0, 90)
    s.tri(283, 1, 31, 2, BLUE)

def option(kind):
    if kind == "A":                      # a foot inside the box
        s = Sheet(430, 168); s.ox, s.oy = 64, 56
        cluster(s, 104)
        hbar(s, -40, 292, 77, 12, 0.76, HP, "76%")
        hbar(s, -40, 292, 92, 8, 0.97, MP, "97%", size=7.5)
    elif kind == "B":                    # two bars hung under the box
        s = Sheet(430, 176); s.ox, s.oy = 64, 56
        cluster(s, 70)
        for x in (-20, 307):             # small gold links
            s.put(tint(L(base, "dot"), GOLD), x, 72, 5, 9)
        hbar(s, -45, 332, 83, 15, 0.76, HP, "76%", size=8.5, inside=True)
        hbar(s, -30, 317, 99, 10, 0.97, MP, "97%", size=7, inside=True)
    else:                                # upright at the two ends
        s = Sheet(446, 150); s.ox, s.oy = 80, 62
        cluster(s, 70)
        vbar(s, -62, -42, 66, 11, 0.76, HP, "76%")
        vbar(s, 349, -42, 66, 11, 0.97, MP, "97%")
    return s.c

bg = Image.open(shot).convert("RGB").crop((860, 860, 860 + 660, 860 + 400))
def ground(w, h): return bg.resize((w, h), Image.BICUBIC).point(lambda v: int(v * 0.9)).convert("RGBA")
K = 0.7
SAY = { "A": "a foot inside the box: health, mana under it", "B": "two bars hung under the box", "C": "upright at the two ends: health left, mana right" }
parts = [(k, option(k)) for k in "ABC"]
parts = [(k, im.resize((round(im.size[0] * K), round(im.size[1] * K)), Image.LANCZOS)) for k, im in parts]
W = max(im.size[0] for _, im in parts) + 20
H = sum(im.size[1] for _, im in parts) + 3 * 64 + 250
c = Image.new("RGBA", (W, H), (26, 24, 34, 255))
d = ImageDraw.Draw(c)
F = lambda s, b=True: ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSerif%s.ttf" % ("-Bold" if b else ""), s)
y = 14
for kind, im in parts:
    d.text((16, y + 22), kind, font=F(44), fill=(255, 219, 140), anchor="lm")
    d.text((70, y + 24), SAY[kind], font=F(27, False), fill=(232, 226, 250), anchor="lm")
    y += 64
    c.alpha_composite(ground(W - 20, im.size[1]), (10, y))
    c.alpha_composite(im, (10, y))
    y += im.size[1]
d.text((16, y + 34), "about the size on your screen", font=F(27, False), fill=(232, 226, 250), anchor="lm")
y += 64
c.alpha_composite(ground(W - 20, 170), (10, y))
x = 24
for kind in "ABC":
    im = option(kind)
    sm = im.resize((round(im.size[0] * 0.78 / Z), round(im.size[1] * 0.78 / Z)), Image.LANCZOS)
    c.alpha_composite(sm, (x + 22, y + (170 - sm.size[1]) // 2))
    d.text((x, y + 85), kind, font=F(26), fill=(255, 219, 140), anchor="lm")
    x += sm.size[0] + 34
c.convert("RGB").save(out, quality=90)
print(c.size)
