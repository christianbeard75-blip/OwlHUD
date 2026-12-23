# The cooldown area tidied: three ways to bring the Hammer cue into the row (my mock from the art, not the game).
import sys, math
from PIL import Image, ImageDraw, ImageFont, ImageFilter
base, out = sys.argv[1], sys.argv[2]
Z = 3
def L(n): return Image.open("%s/%s.png" % (base, n)).convert("RGBA")
def tint(im, col, a=1.0):
    r, g, b, al = im.split()
    return Image.merge("RGBA", (r.point(lambda v: v * col[0] // 255), g.point(lambda v: v * col[1] // 255), b.point(lambda v: v * col[2] // 255), al.point(lambda v: int(v * a))))
def font(s, bold=True): return ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSerif%s.ttf" % ("-Bold" if bold else ""), round(s * Z))
GOLD, VIOLET, LILAC = (255, 209, 82), (145, 96, 213), (184, 168, 255)
slot, ring, glow = L("slot_back"), L("ring"), L("glow")
W, H = 430, 560
c = Image.new("RGBA", (W * Z, H * Z), (40, 46, 40, 255))
def put(im, cx, cy, size): c.alpha_composite(im.resize((round(size * Z), round(size * Z)), Image.LANCZOS), (round((cx - size / 2) * Z), round((cy - size / 2) * Z)))
def disc(cx, cy, size, col, letter, ready=False, cooling=None, label=None, burst=False):
    if burst: put(tint(glow, GOLD, 0.8), cx, cy, size * 2.2)
    elif ready: put(tint(glow, GOLD, 0.4), cx, cy, size * 1.7)
    put(slot, cx, cy, size * 1.12)
    d = ImageDraw.Draw(c)
    r = size * 0.43
    d.ellipse([(cx - r) * Z, (cy - r) * Z, (cx + r) * Z, (cy + r) * Z], fill=col)
    if cooling:
        layer = Image.new("RGBA", c.size, (0, 0, 0, 0))
        ImageDraw.Draw(layer).pieslice([(cx - r) * Z, (cy - r) * Z, (cx + r) * Z, (cy + r) * Z], -90, -90 + 360 * cooling, fill=(5, 4, 20, 200))
        c.alpha_composite(layer); d = ImageDraw.Draw(c)
    d.text((cx * Z, cy * Z), letter, font=font(size * 0.19), fill=(255, 255, 255, 255), anchor="mm", stroke_width=1, stroke_fill=(0, 0, 0, 255))
    put(tint(ring, GOLD if ready else VIOLET), cx, cy, size * 1.32)
    if label: ImageDraw.Draw(c).text((cx * Z, (cy + size * 0.66 + 7) * Z), label, font=font(7), fill=GOLD + (255,), anchor="mm", stroke_width=1, stroke_fill=(0, 0, 0, 255))
def title(y, k, say):
    d = ImageDraw.Draw(c)
    d.text((12 * Z, y * Z), k, font=font(11), fill=(255, 219, 140, 255), anchor="lm")
    d.text((48 * Z, y * Z), say, font=font(7, False), fill=(225, 220, 245, 255), anchor="lm")
HAM, JUD, HS, CON = (190, 120, 30), (205, 160, 40), (150, 150, 165), (200, 90, 30)
title(14, "Now", "the Hammer sign pops up apart from the row, and much larger")
y = 78
disc(50, y, 56, JUD, "Judge", ready=True, label="JUDGE"); disc(50 + 64, y, 38, HS, "Strike", cooling=0.6); disc(50 + 118, y, 38, CON, "Consec", cooling=0.3)
disc(330, y, 84, HAM, "Hammer", ready=True, burst=True, label="HAMMER!")
title(156, "A", "one row: the Hammer joins at the left, the same size as Judge")
y = 208
disc(50, y, 56, HAM, "Hammer", ready=True, burst=True, label="HAMMER!"); disc(50 + 74, y, 56, JUD, "Judge", ready=True, label="JUDGE"); disc(50 + 138, y, 38, HS, "Strike", cooling=0.6); disc(50 + 192, y, 38, CON, "Consec", cooling=0.3)
title(276, "B", "the Hammer takes the big spot; Judge steps down beside it")
y = 328
disc(50, y, 56, HAM, "Hammer", ready=True, burst=True, label="HAMMER!"); disc(50 + 64, y, 38, JUD, "Judge", ready=True); disc(50 + 118, y, 38, HS, "Strike", cooling=0.6); disc(50 + 172, y, 38, CON, "Consec", cooling=0.3)
ImageDraw.Draw(c).text((262 * Z, (y - 2) * Z), "one place to look: the big circle\nis always \"press this now\"", font=font(6.5, False), fill=(200, 196, 230, 255), anchor="lm", spacing=Z * 2)
title(396, "C", "the Hammer pops up small, right above Judge")
y = 506
disc(50, y - 58, 40, HAM, "Hammer", ready=True, burst=True)
disc(50, y, 56, JUD, "Judge", ready=True, label="JUDGE"); disc(50 + 64, y, 38, HS, "Strike", cooling=0.6); disc(50 + 118, y, 38, CON, "Consec", cooling=0.3)
c.convert("RGB").save(out, quality=90)
print(c.size)
