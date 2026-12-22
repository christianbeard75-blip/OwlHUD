# A picture of build 248's pieces as the code lays them (my own mock from the art files, not the game).
import sys, math
from PIL import Image, ImageDraw, ImageFont
base, exp, out = sys.argv[1], sys.argv[2], sys.argv[3]
OFF = int(sys.argv[4]) if len(sys.argv) > 4 else 11
Z = 4                                    # pixels for one of the game's units
def load(folder, name): return Image.open("%s/%s.png" % (folder, name)).convert("RGBA")
def tint(im, col, a=1.0):
    r, g, b, al = im.split()
    return Image.merge("RGBA", (r.point(lambda v: v * col[0] // 255), g.point(lambda v: v * col[1] // 255), b.point(lambda v: v * col[2] // 255), al.point(lambda v: int(v * a))))
def font(size): return ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", size)
def put(canvas, im, x, y, w, h): canvas.alpha_composite(im.resize((max(1, round(w * Z)), max(1, round(h * Z))), Image.LANCZOS), (round(x * Z), round(y * Z)))
def box(canvas, x, y, w, h, col):
    layer = Image.new("RGBA", canvas.size, (0, 0, 0, 0)); ImageDraw.Draw(layer).rectangle([x * Z, y * Z, (x + w) * Z - 1, (y + h) * Z - 1], fill=col); canvas.alpha_composite(layer)
def text(canvas, x, y, s, size, col=(255, 255, 255, 255), anchor="mm"):
    d = ImageDraw.Draw(canvas); d.text((x * Z, y * Z), s, font=font(round(size * Z)), fill=col, anchor=anchor, stroke_width=Z // 2, stroke_fill=(0, 0, 0, 255))
W, H = 560, 372
c = Image.new("RGBA", (W * Z, H * Z), (46, 52, 44, 255))
lab = (255, 219, 140, 255)
# ---- 1. your plate at 22 in a hundred ----
text(c, 10, 8, "Your plate, health low", 7, lab, "lm")
fx, fy, s = 14, 18, 0.637
dcx, dcy = fx + 2 + 35, fy + 37
box(c, dcx - 30, dcy - 30, 60, 60, (70, 50, 60, 255))
put(c, load(base, "plate"), dcx - 63.5 * s, dcy - 63.5 * s, 512 * s, 128 * s)
hx, hy, hw, hh = fx + 84, fy + 25, 170, 18
dx, dy = hw * 14 / 228, hh * 5 / 22
put(c, load(base, "bar_back"), hx - dx, hy - dy, hw + 2 * dx, hh + 2 * dy)
box(c, hx, hy, hw, hh, (33, 23, 66, 242)); box(c, hx, hy, hw * 0.22, hh, (40, 200, 110, 255))
box(c, hx, hy + 21, hw, 7, (26, 20, 56, 242)); box(c, hx, hy + 21, hw * 0.42, 7, (70, 130, 255, 255))
text(c, hx + hw / 2, hy + hh / 2, "1,034   22%", 5.5)
text(c, fx + 84, fy + 15, "Owlishi", 6.5, anchor="lm"); text(c, fx + 254, fy + 15, "Paladin", 5, (205, 205, 240, 255), "rm")
put(c, tint(load(base, "low_health"), (255, 43, 77)), hx + hw + OFF, hy + hh / 2 - 9, 18, 18)
put(c, load(base, "level_gem"), dcx - 15, dcy + 35 + 1 - 15 - 4, 30, 30); text(c, dcx, dcy + 32, "45", 7, (255, 230, 120, 255))
# ---- 2. party plates ----
text(c, 10, 112, "Party plates: a low tank, a healer, one with no role", 7, lab, "lm")
ps = 0.359
def party(px, py, name, frac, role, low, level):
    pcx, pcy = px + 19, py + 21 - 1
    box(c, pcx - 16, pcy - 16, 32, 32, (70, 50, 60, 255))
    put(c, load(base, "partyplate"), pcx - 63.5 * ps, pcy - 63.5 * ps, 512 * ps, 128 * ps)
    bx, by, bw = px + 44, py + 19, 118
    box(c, bx, by, bw, 11, (33, 23, 66, 242)); box(c, bx, by, bw * frac, 11, (89, 217, 128, 255))
    box(c, bx, by + 12, bw, 3, (26, 20, 56, 242)); box(c, bx, by + 12, bw * 0.7, 3, (97, 158, 255, 255))
    text(c, bx + bw / 2, by + 5.5, "%d%%" % round(frac * 100), 4.5)
    text(c, px + 44, py + 11, name, 5.5, anchor="lm")
    if low: put(c, tint(load(base, "low_health"), (255, 43, 77)), bx + bw - 1 - 15, by + 5.5 - 7.5, 15, 15)
    if role: put(c, load(base, "role_" + role), pcx - 12, pcy + 19 + 2 - 12 - 2, 24, 24)
    else:
        put(c, load(base, "level_gem"), pcx - 10.5, pcy + 19 + 2 - 10.5 - 2, 21, 21); text(c, pcx, pcy + 19, level, 5, (255, 230, 120, 255))
party(14, 122, "Brannoc", 0.27, "tank", True, "46")
party(14, 174, "Chess", 0.88, "healer", False, "45")
party(14, 226, "Paul Bunyan", 0.64, None, False, "44")
# cleanse badges beside the first plate
for i in range(2):
    bx, by, size = 14 + 168 + 14 + i * 28, 122 + 6, 24
    put(c, tint(load(base, "cleanse"), (115, 230, 204)), bx + size / 2 - size * 0.68, by + size / 2 - size * 0.68, size * 1.36, size * 1.36)
    put(c, load(base, "badge"), bx, by, size, size)
    d = ImageDraw.Draw(c); d.ellipse([(bx + 3) * Z, (by + 3) * Z, (bx + size - 3) * Z, (by + size - 3) * Z], fill=(120, 60, 150, 255) if i == 0 else (60, 110, 60, 255))
text(c, 14 + 168 + 14 + 26, 122 + 42, "Cleanse these", 4.5, (115, 230, 204, 255))
# ---- 3. compass ----
text(c, 10, 296, "Compass strip", 7, lab, "lm")
Zs = Z; Z = 3
cx0, cy0, cw, ch = 40, 312 * Zs / Z, 440, 30
strip = load(base, "compass_strip"); capw = 96 * 0.47
put(c, strip.crop((0, 0, 96, 64)), cx0 - 24, cy0 - 1, capw, ch + 2)
put(c, strip.crop((1024 - 96, 0, 1024, 64)), cx0 + cw + 24 - capw, cy0 - 1, capw, ch + 2)
put(c, strip.crop((96, 0, 1024 - 96, 64)), cx0 - 24 + capw, cy0 - 1, cw + 48 - 2 * capw, ch + 2)
half = cw / 2
for deg, name in ((-90, "W"), (-45, "NW"), (0, "N"), (45, "NE"), (90, "E")):
    x = cx0 + half + deg / 90 * (half - 12)
    text(c, x, cy0 + ch / 2, name, 15 * 0.72 if len(name) == 1 else 10 * 0.72, (255, 209, 82, 255) if name == "N" else ((214, 199, 255, 255) if len(name) == 1 else (153, 161, 204, 255)))
notch = load(base, "compass_notch")
put(c, notch.crop((0, 0, 32, 27)), cx0 + half - 5, cy0, 10, 8.5); put(c, notch.crop((0, 37, 32, 64)), cx0 + half - 5, cy0 + ch - 8.5, 10, 8.5)
Z = Zs
# ---- 4. her wheel's ring of the game's windows ----
text(c, 350, 8, "The wheel's Menus ring", 7, lab, "lm")
names = [("Bags", "bag"), ("Character", "sword"), ("Spells", "book"), ("Talents", "spark"), ("Quest log", "quest"), ("Map", "pin"), ("Friends", "heart"), ("Guild", "flag"), ("Bag slots", "bag"), ("Back", "up")]
wx, wy, R, SIZE = 452, 140, 82, 30
for i, (n, ic) in enumerate(names):
    ang = math.pi / 2 - i * 2 * math.pi / len(names)
    x, y = wx + math.cos(ang) * R, wy - math.sin(ang) * R
    on = i == 2
    k = 1.18 if on else 1
    plate = load(exp, "shortcut_on" if on else "wheel_slot")
    put(c, plate, x - (SIZE + 14) * k / 2 * 0.72, y - (SIZE + 14) * k / 2 * 0.72, (SIZE + 14) * k * 0.72, (SIZE + 14) * k * 0.72)
    put(c, tint(load(exp, "icon_" + ic), (255, 230, 153) if on else (199, 168, 255)), x - 26 * k * 0.36, y - 26 * k * 0.36, 26 * k * 0.72, 26 * k * 0.72)
    text(c, x, y + 22, n, 4, (255, 255, 255, 255) if on else (190, 190, 215, 255))
c.convert("RGB").save(out, quality=90)
print(c.size)
