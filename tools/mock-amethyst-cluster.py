# The cooldown cluster as one unit: three ways to bring the seal counter in (my mock from the art, not the game).
# argv: art/amethyst, art/amethyst-expansion, a screenshot to cut the ground from, out.jpg
import sys, math
from PIL import Image, ImageDraw, ImageFont
base, more, shot, out = sys.argv[1:5]
Z = 4
def L(d, n): return Image.open("%s/%s.png" % (d, n)).convert("RGBA")
def tint(im, col, a=1.0):
    r, g, b, al = im.split()
    return Image.merge("RGBA", (r.point(lambda v: v * col[0] // 255), g.point(lambda v: v * col[1] // 255), b.point(lambda v: v * col[2] // 255), al.point(lambda v: int(v * a))))
def font(s, bold=True): return ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSerif%s.ttf" % ("-Bold" if bold else ""), round(s * Z))
GOLD, VIOLET, BLUE, RED, GREY = (255, 209, 82), (145, 96, 213), (90, 166, 255), (255, 82, 64), (70, 64, 60)
slot, ring, glow, panel, divider, pill = L(base, "slot_back"), L(base, "ring"), L(base, "glow"), L(more, "tooltip"), L(more, "divider"), L(more, "counter")
HAM, JUD, HS, CON = (190, 120, 30), (205, 160, 40), (150, 150, 165), (200, 90, 30)

class Sheet:
    def __init__(s, w, h): s.c = Image.new("RGBA", (round(w * Z), round(h * Z)), (0, 0, 0, 0)); s.ox = s.oy = 0
    def at(s, x, y): return (x + s.ox) * Z, (y + s.oy) * Z
    def put(s, im, cx, cy, w, h=None):
        h = h or w
        im = im.resize((max(1, round(w * Z)), max(1, round(h * Z))), Image.LANCZOS)
        x, y = s.at(cx - w / 2, cy - h / 2)
        s.c.alpha_composite(im, (round(x), round(y)))
    def nine(s, im, x0, y0, x1, y1, l, t, r, b, sc):
        W, H = im.size
        L_, T_, R_, B_ = l * sc * Z, t * sc * Z, r * sc * Z, b * sc * Z
        px0, py0 = s.at(x0, y0); px1, py1 = s.at(x1, y1)
        xs, ys = [px0, px0 + L_, px1 - R_, px1], [py0, py0 + T_, py1 - B_, py1]
        us, vs = [0, l, W - r, W], [0, t, H - b, H]
        for i in range(3):
            for j in range(3):
                w, h = round(xs[i + 1] - xs[i]), round(ys[j + 1] - ys[j])
                if w > 0 and h > 0: s.c.alpha_composite(im.crop((us[i], vs[j], us[i + 1], vs[j + 1])).resize((w, h), Image.LANCZOS), (round(xs[i]), round(ys[j])))
    def text(s, x, y, say, size, col, anchor="mm", bold=True):
        ImageDraw.Draw(s.c).text(s.at(x, y), say, font=font(size, bold), fill=col + (255,), anchor=anchor, stroke_width=max(1, Z // 3), stroke_fill=(0, 0, 0, 255))
    def disc(s, cx, cy, size, col, letter, ready=False, cooling=None, label=None, burst=False, dim=False, ringcol=None, labelcol=GOLD):
        if burst: s.put(tint(glow, GOLD, 0.8), cx, cy, size * 2.2)
        elif ready: s.put(tint(glow, ringcol or GOLD, 0.4), cx, cy, size * 1.8)
        s.put(tint(slot, (255, 255, 255), 0.55 if dim else 1), cx, cy, size * 1.12)
        r = size * 0.43
        if col:
            layer = Image.new("RGBA", s.c.size, (0, 0, 0, 0))
            x0, y0 = s.at(cx - r, cy - r); x1, y1 = s.at(cx + r, cy + r)
            ImageDraw.Draw(layer).ellipse([x0, y0, x1, y1], fill=col + ((70,) if dim else (255,)))
            if cooling: ImageDraw.Draw(layer).pieslice([x0, y0, x1, y1], -90, -90 + 360 * cooling, fill=(5, 4, 20, 235))
            s.c.alpha_composite(layer)
            if letter: s.text(cx, cy, letter, size * 0.19, (120, 115, 130) if dim else (255, 255, 255))
        s.put(tint(ring, ringcol or (GOLD if ready else VIOLET), 0.45 if dim else 1), cx, cy, size * 1.32)
        if label: s.text(cx, cy + size * 0.66 + 10, label, 9.5, labelcol)
    def tri(s, cx, cy, w, filled, col):
        # a triforce w wide: copies fill bottom-left, bottom-right, then the top
        h = w * 0.866
        t = w / 2
        spots = [(cx - t / 2, cy + h / 4), (cx + t / 2, cy + h / 4), (cx, cy - h / 4)]
        d = ImageDraw.Draw(s.c)
        for i, (x, y) in enumerate(spots):
            th = t * 0.866 * 0.92; tw = t * 0.92
            pts = [s.at(x, y - th / 2), s.at(x - tw / 2, y + th / 2), s.at(x + tw / 2, y + th / 2)]
            d.polygon(pts, fill=(col if i < filled else GREY) + (255,), outline=(10, 8, 20, 255))

def row(s, y, hammer=True):
    s.disc(0, y, 56, HAM, "Hammer", ready=hammer, burst=hammer, dim=not hammer, label="HAMMER!" if hammer else None)
    s.disc(78, y, 56, JUD, "Judge", ready=True, label="JUDGE")
    s.disc(143, y, 38, HS, "Strike", cooling=0.6)
    s.disc(197, y, 38, CON, "Consec", ready=True)

def option(kind, state):
    hammer = state == 1
    stacks, col, name, advice = (2, BLUE, "COMMAND", None) if state == 1 else (3, BLUE, "COMMAND", "SWITCH SEAL")
    if kind == "A":
        s = Sheet(410, 134); s.ox, s.oy = 64, 56
        s.nine(panel, -51, -49, 338, 70, 48, 40, 48, 40, 0.3)
        row(s, 0, hammer)
        s.put(tint(divider.rotate(90, expand=True), (255, 255, 255)), 236, 4, 5, 84)
        s.disc(283, 0, 56, None, None, ready=bool(advice), ringcol=GOLD if advice else col, label=advice or name, labelcol=GOLD if advice else col)
        if not advice: s.put(tint(glow, col, 0.35), 283, 0, 90)
        s.tri(283, 1, 31, stacks, col)
    elif kind == "B":
        s = Sheet(410, 190); s.ox, s.oy = 64, 56
        s.nine(panel, -51, -49, 236, 124, 48, 40, 48, 40, 0.3)
        row(s, 0, hammer)
        s.put(divider, 92, 57, 250, 8)
        s.put(tint(glow, col, 0.4), 92, 90, 100)
        s.tri(92, 90, 50, stacks, col)
        s.text(-38, 90, "Seal of\nCommand", 9.5, col, anchor="lm")
        if advice:
            s.put(tint(pill, (255, 255, 255)), 180, 90, 100, 25)
            s.text(180, 90, "SWITCH SEAL", 7.6, GOLD)
    else:
        s = Sheet(410, 130); s.ox, s.oy = 64, 56
        row(s, 0, hammer)
        s.disc(270, 0, 56, None, None, ready=bool(advice), ringcol=GOLD if advice else col, label=advice or name, labelcol=GOLD if advice else col)
        if not advice: s.put(tint(glow, col, 0.35), 270, 0, 90)
        s.tri(270, 1, 31, stacks, col)
    return s.c

# ---- the sheet ----
bg = Image.open(shot).convert("RGB").crop((860, 860, 860 + 660, 860 + 400))      # a piece of the ground from his game
def ground(w, h): return bg.resize((w, h), Image.BICUBIC).point(lambda v: int(v * 0.9)).convert("RGBA")
K = 0.72                                                   # sheet scale: 4 * 0.72 = 2.9 px a unit
parts = []
SAY = { "A": "one row in one box, the seal is the last circle", "B": "one box, two floors: the seal gets its own floor", "C": "no box, the seal is a circle on the row" }
for kind in "ABC":
    for state in (1, 2):
        im = option(kind, state)
        parts.append((kind, state, im.resize((round(im.size[0] * K), round(im.size[1] * K)), Image.LANCZOS)))
W = max(p[2].size[0] for p in parts) + 20
H = sum(p[2].size[1] for p in parts) + 3 * 64 + 6 * 34 + 230
c = Image.new("RGBA", (W, H), (26, 24, 34, 255))
d = ImageDraw.Draw(c)
F = lambda s, b=True: ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSerif%s.ttf" % ("-Bold" if b else ""), s)
y = 14
for kind, state, im in parts:
    if state == 1:
        d.text((16, y + 22), kind, font=F(44), fill=(255, 219, 140), anchor="lm")
        d.text((70, y + 24), SAY[kind], font=F(27, False), fill=(232, 226, 250), anchor="lm")
        y += 64
    d.text((16, y + 12), "the Hammer is up, two Command copies stored" if state == 1 else "no Hammer, three copies: time to switch", font=F(21, False), fill=(170, 164, 200), anchor="lm")
    y += 34
    c.alpha_composite(ground(W - 20, im.size[1]), (10, y))
    c.alpha_composite(im, (10, y))
    y += im.size[1]
# true size: 0.78 screen pixels a unit
d.text((16, y + 34), "about the size on your screen", font=F(27, False), fill=(232, 226, 250), anchor="lm")
y += 64
c.alpha_composite(ground(W - 20, 150), (10, y))
x = 30
for kind in "ABC":
    im = option(kind, 2)
    sm = im.resize((round(im.size[0] * 0.78 / Z), round(im.size[1] * 0.78 / Z)), Image.LANCZOS)
    c.alpha_composite(sm, (x + 26, y + (150 - sm.size[1]) // 2))
    d.text((x, y + 75), kind, font=F(26), fill=(255, 219, 140), anchor="lm")
    x += sm.size[0] + 44
c.convert("RGB").save(out, quality=90)
print(c.size)
