# Segmented looks for the XP bar on the expansion's track (my mock from the art files, not the game).
import sys
from PIL import Image, ImageDraw, ImageFont
exp, out = sys.argv[1], sys.argv[2]
Z = 4
def L(n): return Image.open("%s/%s.png" % (exp, n)).convert("RGBA")
def tint(im, col):
    r, g, b, a = im.split()
    return Image.merge("RGBA", (r.point(lambda v: v * col[0] // 255), g.point(lambda v: v * col[1] // 255), b.point(lambda v: v * col[2] // 255), a))
def font(s, bold=False): return ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSerif%s.ttf" % ("-Bold" if bold else ""), round(s * Z))
track, fill, rested, tip = L("xp_track"), L("xp_fill"), L("xp_rested"), L("xp_tip")
def bar(kind):
    c = Image.new("RGBA", (420 * Z, 34 * Z), (0, 0, 0, 0))
    ox, oy = 10 + 89, 12                                     # the bar's own left and top inside this strip
    # the track: three pieces, 400 x 25, from 89 left of the bar to 11 right of it, 7 above and below
    tw, th, cap = 400, 25, 60 * 0.39
    tx, ty = ox - 89, oy - 7
    def put(im, x, y, w, h): c.alpha_composite(im.resize((max(1, round(w * Z)), max(1, round(h * Z))), Image.LANCZOS), (round(x * Z), round(y * Z)))
    put(track.crop((0, 0, 60, 64)), tx, ty, cap, th); put(track.crop((964, 0, 1024, 64)), tx + tw - cap, ty, cap, th); put(track.crop((60, 0, 964, 64)), tx + cap, ty, tw - 2 * cap, th)
    d = ImageDraw.Draw(c)
    W, H, frac, rest = 300, 11, 0.61, 0.09
    def box(x0, x1, col, y0=0, y1=H):
        layer = Image.new("RGBA", c.size, (0, 0, 0, 0))
        ImageDraw.Draw(layer).rectangle([round((ox + x0) * Z), round((oy + y0) * Z), round((ox + x1) * Z) - 1, round((oy + y1) * Z) - 1], fill=col)
        c.alpha_composite(layer)
    box(-1, W + 1, (51, 36, 102, 242), -1, H + 1)                                  # the trough (build 257)
    put(tint(fill, (173, 89, 255)).crop((0, 0, round(fill.width * frac), fill.height)), ox, oy, W * frac, H)
    put(tint(rested, (102, 196, 255)).crop((0, 0, round(rested.width * rest), rested.height)), ox + W * frac, oy, W * rest, H)
    n = {"A": 10, "B": 20, "C": 10, "D": 5}[kind]
    for i in range(1, n):
        x = W * i / n
        if kind == "A": box(x - 1, x + 1, (10, 7, 26, 255))
        elif kind == "B": box(x - 0.75, x + 0.75, (10, 7, 26, 255))
        elif kind == "C":
            box(x - 1.25, x + 1.25, (8, 5, 20, 255)); box(x + 1.25, x + 2, (255, 255, 255, 60)); box(x - 2, x - 1.25, (0, 0, 0, 90))
        elif kind == "D":
            box(x - 1.5, x + 1.5, (8, 5, 20, 255))
            d = ImageDraw.Draw(c)
            g = [(ox + x) * Z, (oy + H / 2 - 4) * Z, (ox + x + 3) * Z, (oy + H / 2) * Z, (ox + x) * Z, (oy + H / 2 + 4) * Z, (ox + x - 3) * Z, (oy + H / 2) * Z]
            d.polygon(g, fill=(255, 209, 89, 255))
    if kind == "C":                                                                   # a soft shine along the top of every block
        box(0, W * frac, (255, 255, 255, 40), 0, 2.5)
    box(W - 1, W + 1, (255, 209, 89, 242), -3, H + 3)                              # the gold mark at a full level
    put(tip, ox + W * frac - 6.25, oy + H / 2 - 12.5, 12.5, 25)
    d = ImageDraw.Draw(c)
    d.text(((ox - 69) * Z, (oy + H / 2) * Z), "Lv 45  61%", font=font(8.5), fill=(255, 255, 255, 255), anchor="lm")
    return c
names = [("A", "ten blocks, deep dividers"), ("B", "twenty blocks, like the game's old bubbles"), ("C", "ten raised blocks, with a shine"), ("D", "five blocks, a gold stud on each divider")]
sheet = Image.new("RGBA", (440 * Z, (len(names) * 52 + 8) * Z), (44, 50, 42, 255))
d = ImageDraw.Draw(sheet)
for i, (k, say) in enumerate(names):
    y = 6 + i * 52
    d.text((12 * Z, (y + 6) * Z), k, font=font(11, True), fill=(255, 219, 140, 255), anchor="lm")
    d.text((26 * Z, (y + 6) * Z), say, font=font(7.5), fill=(225, 220, 245, 255), anchor="lm")
    sheet.alpha_composite(bar(k), (4 * Z, (y + 12) * Z))
sheet.convert("RGB").save(out, quality=92)
print(sheet.size)
