# The wheel as build 256 lays it (my mock from the art files, not the game): twelve places at 130, names outside.
import sys, math
from PIL import Image, ImageDraw, ImageFont
exp, base, out = sys.argv[1], sys.argv[2], sys.argv[3]
Z = 3
def L(d, n): return Image.open("%s/%s.png" % (d, n)).convert("RGBA")
def tint(im, col):
    r, g, b, a = im.split()
    return Image.merge("RGBA", (r.point(lambda v: v * col[0] // 255), g.point(lambda v: v * col[1] // 255), b.point(lambda v: v * col[2] // 255), a))
def font(s): return ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf", round(s * Z))
W, H = 620, 400
c = Image.new("RGBA", (W * Z, H * Z), (52, 58, 50, 255))
d = ImageDraw.Draw(c)
ox, oy = W / 2, H / 2
def put(im, x, y, w, h): c.alpha_composite(im.resize((round(w * Z), round(h * Z)), Image.LANCZOS), (round((ox + x - w / 2) * Z), round((oy - y - h / 2) * Z)))
names = ["Talk", "Say it again", "What she said before", "Lead the way", "Answer whispers", "Open mic", "Her remarks", "Her voice", "Emotes", "Menus", "Settings", "Close"]
icons = ["sound", "up", "book", "pin", "post", "spark", "alert", "sound", "chat", "home", "settings", "done"]
R, SIZE = 130, 46
# the middle plate, nine pieces
mid = L(exp, "wheel_center"); mw, mh, cap = 160, 90, 12
plate = Image.new("RGBA", (mw * Z, mh * Z), (0, 0, 0, 0))
xs, ys, us = [0, cap * Z, (mw - cap) * Z, mw * Z], [0, cap * Z, (mh - cap) * Z, mh * Z], [0, 24, 104, 128]
for i in range(3):
    for j in range(3):
        piece = mid.crop((us[i], us[j], us[i + 1], us[j + 1])).resize((xs[i + 1] - xs[i], ys[j + 1] - ys[j]), Image.LANCZOS)
        plate.alpha_composite(piece, (xs[i], ys[j]))
c.alpha_composite(plate, (round((ox - mw / 2) * Z), round((oy - mh / 2) * Z)))
d = ImageDraw.Draw(c)
d.text((ox * Z, (oy - mh / 2 + 13 + 8) * Z), "Talk", font=font(15), fill=(204, 184, 255, 255), anchor="mm")
d.multiline_text((ox * Z, (oy + 8) * Z), "she listens: speak after\nthe beep", font=font(9.5), fill=(255, 255, 255, 255), anchor="mm", align="center")
d.rectangle([(ox - mw / 2 + 15) * Z, (oy + mh / 2 - 11) * Z, (ox - mw / 2 + 15 + 90) * Z, (oy + mh / 2 - 9) * Z], fill=(255, 209, 89, 230))
for i, n in enumerate(names):
    ang = math.pi / 2 - i * 2 * math.pi / len(names)
    x, y, cx, sy = math.cos(ang) * R, math.sin(ang) * R, math.cos(ang), math.sin(ang)
    on = i == 0
    k = 1.18 if on else 1
    put(L(exp, "shortcut_on" if on else "wheel_slot"), x, y, (SIZE + 14) * k, (SIZE + 14) * k)
    put(tint(L(exp, "icon_" + icons[i]), (255, 230, 153) if on else (199, 168, 255)), x, y, 26 * k, 26 * k)
    col = (255, 219, 115, 255) if on else (219, 212, 245, 255)
    f = font(10 * k)
    if abs(cx) < 0.3:
        if sy > 0: d.text(((ox + x) * Z, (oy - y - (SIZE / 2 + 12) * k) * Z), n, font=f, fill=col, anchor="mb")
        else: d.text(((ox + x) * Z, (oy - y + (SIZE / 2 + 12) * k) * Z), n, font=f, fill=col, anchor="mt")
    elif cx > 0: d.text(((ox + x + (SIZE / 2 + 13) * k) * Z, (oy - y - sy * 6) * Z), n, font=f, fill=col, anchor="lm")
    else: d.text(((ox + x - (SIZE / 2 + 13) * k) * Z, (oy - y - sy * 6) * Z), n, font=f, fill=col, anchor="rm")
c.convert("RGB").save(out, quality=90)
print(c.size)
