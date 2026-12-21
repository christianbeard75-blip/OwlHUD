# A to-scale mock of the HUD pieces with the Midnight art, 3 screen pixels per interface unit
import sys, math
from PIL import Image, ImageDraw, ImageFont, ImageOps
src, out = sys.argv[1], sys.argv[2]
Z = 3
A = lambda n: Image.open(src + "/" + n).convert("RGBA")
def font(sz):
    for p in ("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",):
        try: return ImageFont.truetype(p, int(sz * Z * 0.95))
        except Exception: pass
    return ImageFont.load_default()
def tint(im, col, alpha=1.0):
    r, g, b, a = im.split()
    return Image.merge("RGBA", (r.point(lambda v: v * col[0]), g.point(lambda v: v * col[1]), b.point(lambda v: v * col[2]), a.point(lambda v: v * alpha)))
def put(canvas, im, cx, cy, w, h=None, flip=False):
    h = h or w
    im = im.resize((max(1, int(w * Z)), max(1, int(h * Z))), Image.LANCZOS)
    if flip: im = ImageOps.mirror(im)
    canvas.alpha_composite(im, (int(cx * Z - im.width / 2), int(cy * Z - im.height / 2)))
def rect(d, x0, y0, x1, y1, col): d.rectangle([x0 * Z, y0 * Z, x1 * Z, y1 * Z], fill=col)
ring, dot, badge, elite, star, quest = A("ring.png"), A("dot.png"), A("badge.png"), A("elitering.png"), A("star.png"), A("questdisc.png")
GOLD, RED, NIGHT = (1, 0.82, 0.32), (1, 0.42, 0.38), (0.05, 0.04, 0.13)
def face(size, col):
    im = Image.new("RGBA", (256, 256), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.ellipse([24, 24, 232, 232], fill=col); d.ellipse([88, 60, 168, 140], fill=(230, 200, 170, 255)); d.ellipse([60, 150, 196, 300], fill=(90, 90, 160, 255))
    m = Image.new("L", (256, 256), 0); ImageDraw.Draw(m).ellipse([24, 24, 232, 232], fill=255); im.putalpha(m); return im
def plate(canvas, ox, oy, flip, name, lvl, hp, tone, kind=None, level_col=GOLD, quest=None):
    # the frame is 260 x 82; near edge is the portrait's side
    WIDE, PORT, s = 170, 70, 0.66
    sign = -1 if flip else 1
    nx = (ox + 260) if flip else ox                       # x of the near edge
    dcx, dcy = nx + sign * (2 + PORT / 2), oy + 41 - 4      # disc centre
    art = A("plate.png")
    acx = dcx + sign * (256 - 58.6) * s; acy = dcy + (64 - 69.0) * s
    put(canvas, badge, dcx, dcy, PORT)
    put(canvas, face(1, (60, 70, 120, 255)), dcx, dcy, PORT - 4)
    put(canvas, art, acx, acy, 512 * s, 128 * s, flip)
    d = ImageDraw.Draw(canvas)
    bx0 = nx + sign * 84; bx1 = bx0 + sign * WIDE; x0, x1 = min(bx0, bx1), max(bx0, bx1)
    rect(d, x0, oy + 25, x1, oy + 43, (8, 8, 23, 230))
    fill = (x0, x0 + WIDE * hp) if not flip else (x1 - WIDE * hp, x1)
    rect(d, fill[0], oy + 25, fill[1], oy + 43, (89, 217, 128, 255) if tone == GOLD else (242, 77, 71, 255))
    rect(d, x0, oy + 46, x1, oy + 53, (97, 158, 255, 255))
    f13, f11 = font(13), font(11)
    d.text((x0 * Z if not flip else x1 * Z, (oy + 9) * Z), name, font=f13, fill=(255, 255, 255, 255), anchor="la" if not flip else "ra", stroke_width=2, stroke_fill=(0, 0, 0, 255))
    d.text(((x0 + x1) / 2 * Z, (oy + 34) * Z), "%d%%" % (hp * 100), font=f11, fill=(255, 255, 255, 255), anchor="mm", stroke_width=2, stroke_fill=(0, 0, 0, 255))
    if tone != GOLD: put(canvas, tint(ring, tone), dcx, dcy, PORT + 6)
    if kind: put(canvas, tint(elite, kind), dcx, dcy, PORT + 30)
    put(canvas, tint(dot, NIGHT), dcx, dcy + PORT / 2 - 1, 34); put(canvas, tint(ring, level_col), dcx, dcy + PORT / 2 - 1, 33)
    d = ImageDraw.Draw(canvas)
    d.text((dcx * Z, (dcy + PORT / 2 - 1) * Z), str(lvl), font=font(14), fill=tuple(int(c * 255) for c in level_col) + (255,), anchor="mm", stroke_width=2, stroke_fill=(0, 0, 0, 255))
    if quest:
        fx = (ox if flip else ox + 260)
        d.text((fx * Z, (oy + 1) * Z), quest, font=font(12), fill=(255, 209, 82, 255), anchor="ls" if flip else "rs", stroke_width=2, stroke_fill=(0, 0, 0, 255))
W, H = 760, 520
canvas = Image.new("RGBA", (W * Z, H * Z), (58, 86, 58, 255))
d = ImageDraw.Draw(canvas)
for y in range(0, H * Z, 6): d.line([(0, y), (W * Z, y)], fill=(54 + (y // 6) % 5 * 3, 82, 56, 255))
lab = font(9)
def label(x, y, t): ImageDraw.Draw(canvas).text((x * Z, y * Z), t, font=lab, fill=(255, 255, 255, 255), stroke_width=2, stroke_fill=(0, 0, 0, 255))
label(20, 8, "your plate"); plate(canvas, 20, 30, False, "Owlishi", 45, 0.82, GOLD)
label(410, 8, "target plate: a hard elite with a quest on it"); plate(canvas, 470, 30, True, "Stonevault Brawler", 47, 0.55, RED, kind=(1, 0.6, 0.2), level_col=(1, 0.55, 0.25), quest="ELITE     !  QUEST: KILL")
label(410, 140, "target plate: a friendly player"); plate(canvas, 470, 162, True, "Sir Papo", 41, 1.0, (0.6, 0.54, 1))
# party plates: 168 x 42, portrait 38, step 52
label(20, 140, "party plates")
for i, (nm, lv, hp, cc) in enumerate((("Castironpan", 36, 0.79, (0.96, 0.55, 0.73)), ("Sir", 41, 0.4, (0.25, 0.78, 0.92)))):
    ox, oy, s = 24, 166 + i * 52, 0.372
    dcx, dcy = ox + 19, oy + 20
    put(canvas, badge, dcx, dcy, 38); put(canvas, face(1, (90, 60, 110, 255)), dcx, dcy, 36)
    put(canvas, A("partyplate.png"), dcx + (256 - 58.7) * s, dcy + (64 - 69) * s, 512 * s, 128 * s)
    d = ImageDraw.Draw(canvas)
    rect(d, ox + 44, oy + 19, ox + 162, oy + 30, (8, 8, 23, 230)); rect(d, ox + 44, oy + 19, ox + 44 + 118 * hp, oy + 30, (89, 217, 128, 255)); rect(d, ox + 44, oy + 31, ox + 162, oy + 34, (97, 158, 255, 255))
    d.text(((ox + 44) * Z, (oy + 6) * Z), nm, font=font(11), fill=tuple(int(c * 255) for c in cc) + (255,), anchor="la", stroke_width=2, stroke_fill=(0, 0, 0, 255))
    d.text(((ox + 103) * Z, (oy + 24.5) * Z), "%d%%" % (hp * 100), font=font(9), fill=(255, 255, 255, 255), anchor="mm", stroke_width=2, stroke_fill=(0, 0, 0, 255))
    put(canvas, tint(dot, NIGHT), dcx, dcy + 17, 24); put(canvas, tint(ring, GOLD), dcx, dcy + 17, 23)
    ImageDraw.Draw(canvas).text((dcx * Z, (dcy + 17) * Z), str(lv), font=font(10), fill=(255, 209, 82, 255), anchor="mm", stroke_width=2, stroke_fill=(0, 0, 0, 255))
# minimap: 198 across
label(20, 280, "minimap")
mcx, mcy, w = 150, 400, 198
m = Image.new("RGBA", (256, 256), (0, 0, 0, 0)); md = ImageDraw.Draw(m); md.ellipse([0, 0, 255, 255], fill=(96, 120, 72, 255)); md.line([(40, 200), (120, 110), (230, 80)], fill=(160, 150, 110, 255), width=10); md.ellipse([118, 118, 138, 138], fill=(255, 255, 255, 255))
put(canvas, m, mcx, mcy, w)
S = (w + 1.7) / 0.84
put(canvas, A("mapring.png"), mcx, mcy, S)
ImageDraw.Draw(canvas).text((mcx * Z, (mcy - S * 234 / 512) * Z), "N", font=font(9), fill=(255, 209, 82, 255), anchor="mm")
py = mcy + w / 2 + 24
d = ImageDraw.Draw(canvas); rect(d, mcx - 91, py, mcx + 91, py + 24, (13, 10, 33, 230)); d.rectangle([(mcx - 91) * Z, py * Z, (mcx + 91) * Z, (py + 24) * Z], outline=(255, 209, 89, 255), width=2)
d.text(((mcx - 83) * Z, (py + 12) * Z), "Stranglethorn Vale", font=font(12), fill=(255, 255, 255, 255), anchor="lm"); d.text(((mcx + 83) * Z, (py + 12) * Z), "2:21", font=font(10), fill=(184, 189, 230, 255), anchor="rm")
# controller sockets: stars 38 across, diamond step 30, two diamonds 104 apart
label(330, 280, "controller bar: star sockets"); gx, gy = 470, 370
LET = {5: ("Y", (1, 0.8, 0.2), (0, -1)), 6: ("B", (1, 0.35, 0.3), (1, 0)), 7: ("A", (0.4, 0.9, 0.4), (0, 1)), 8: ("X", (0.35, 0.6, 1), (-0.72, -0.72))}
for half, mx in enumerate((-52, 52)):
    for k, (px, py2) in enumerate(((0, -30), (30, 0), (0, 30), (-30, 0))):
        cx, cy = gx + mx + px, gy + py2
        put(canvas, badge, cx, cy, 38)
        ic = Image.new("RGBA", (64, 64), (0, 0, 0, 0)); ImageDraw.Draw(ic).ellipse([6, 6, 58, 58], fill=(150 + 20 * k, 120, 60 + 30 * half, 255)); put(canvas, ic, cx, cy, 38 * 0.92)
        put(canvas, tint(star, (0.72, 0.66, 1)), cx, cy, 38 * 0.859 / 0.695)
        L = LET.get(half * 4 + k + 1)
        if L:
            put(canvas, tint(dot, L[1]), cx + L[2][0] * 20, cy + L[2][1] * 20, 20)
            ImageDraw.Draw(canvas).text(((cx + L[2][0] * 20) * Z, (cy + L[2][1] * 20) * Z), L[0], font=font(10), fill=(20, 20, 30, 255), anchor="mm")
# nameplate: 116 x 13 bar, level circle at its left end, quest disc at its right
label(330, 440, "enemy nameplate (elite, quest)"); bx, by = 420, 480
d = ImageDraw.Draw(canvas); rect(d, bx, by, bx + 116, by + 13, (200, 50, 45, 255)); d.rectangle([(bx - 1) * Z, (by - 1) * Z, (bx + 117) * Z, (by + 14) * Z], outline=(255, 209, 89, 255), width=3)
put(canvas, tint(elite, (1, 0.6, 0.2)), bx - 4, by + 6.5, 36); put(canvas, tint(dot, NIGHT), bx - 4, by + 6.5, 24); put(canvas, tint(ring, (1, 0.55, 0.25)), bx - 4, by + 6.5, 23)
ImageDraw.Draw(canvas).text(((bx - 4) * Z, (by + 6.5) * Z), "47", font=font(10), fill=(255, 140, 64, 255), anchor="mm", stroke_width=2, stroke_fill=(0, 0, 0, 255))
put(canvas, quest, bx + 122, by + 6.5, 22); ImageDraw.Draw(canvas).text(((bx + 122) * Z, (by + 6.5) * Z), "!", font=font(13), fill=(41, 26, 0, 255), anchor="mm")
canvas.convert("RGB").resize((W * 2, H * 2), Image.LANCZOS).save(out, quality=90)
