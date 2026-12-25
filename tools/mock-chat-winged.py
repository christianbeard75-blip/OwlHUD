# A drawing of the chat box in the winged frame (build 278), from the real pieces at the sizes the code lays them.
#   python3 -I tools/mock-chat-winged.py art out.jpg
import sys
from PIL import Image, ImageDraw, ImageFont
art, out = sys.argv[1], sys.argv[2]
Z = 3.0                                   # screen pixels per interface unit in the drawing
def U(v): return int(round(v * Z))
def load(p): return Image.open(art + "/" + p).convert("RGBA")
def nine(dst, pic, box, l, t, r, b, sc):
    x0, y0, x1, y1 = [U(v) for v in box]
    L, T, R, B = U(l * sc), U(t * sc), U(r * sc), U(b * sc)
    w, h = pic.size
    xs, ys = [0, l, w - r, w], [0, t, h - b, h]
    dx, dy = [x0, x0 + L, x1 - R, x1], [y0, y0 + T, y1 - B, y1]
    for row in range(3):
        for col in range(3):
            if (t == 0 and b == 0) and row != 1: continue
            sy0, sy1 = (0, h) if (t == 0 and b == 0) else (ys[row], ys[row + 1])
            ty0, ty1 = (y0, y1) if (t == 0 and b == 0) else (dy[row], dy[row + 1])
            if xs[col + 1] <= xs[col] or sy1 <= sy0 or dx[col + 1] <= dx[col] or ty1 <= ty0: continue
            piece = pic.crop((xs[col], sy0, xs[col + 1], sy1)).resize((dx[col + 1] - dx[col], ty1 - ty0), Image.LANCZOS)
            dst.alpha_composite(piece, (dx[col], ty0))
def font(size, bold=False):
    for f in (["/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"] if bold else []) + ["/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"]:
        try: return ImageFont.truetype(f, U(size))
        except Exception: pass
    return ImageFont.load_default()
FILL = {"A  Original Navy": (14, 10, 34, 224), "B  Midnight Blue": (14, 29, 69, 230), "C  Twilight Glass": (26, 38, 56, 148)}
frame, stars, picker = load("chat-frame/chat_frame.png"), load("chat-frame/chat_stars.png"), load("chat-frame/chat_picker.png")
ex = "amethyst-expansion/"
tab_on, tab_off, entry, xp, short, ichat, xpfill = load(ex + "tab_active.png"), load(ex + "tab_idle.png"), load(ex + "entry.png"), load(ex + "xp_track.png"), load(ex + "shortcut.png"), load(ex + "icon_chat.png"), load(ex + "xp_fill.png")
PW, PH = 424, 38 + 280 + 78               # the plate: 12 each side of a 400-wide chat; 38 over it, 78 under
pad_x, pad_top, gap = 40, 70, 56
sheet = Image.new("RGBA", (U(pad_x * 2 + PW * 3 + gap * 2), U(pad_top + PH + 40)), (0, 0, 0, 255))
# a scene behind: dusk grass with a bright patch, to show what each ground lets through
d = ImageDraw.Draw(sheet)
for y in range(sheet.height):
    k = y / sheet.height
    d.line([(0, y), (sheet.width, y)], fill=(int(40 + 30 * k), int(70 + 60 * k), int(60 - 10 * k), 255))
for i in range(0, sheet.width, U(46)):
    d.ellipse([i, U(150) + (i * 7) % U(160), i + U(60), U(150) + (i * 7) % U(160) + U(34)], fill=(150, 190, 110, 255))
lines = [("[General] Talandor: LFM RFK!", (200, 200, 210)), ("You receive loot: [Silk Cloth]x2.", (60, 220, 60)), ("[Party] Lyle: Meet at the gate?", (170, 170, 255)),
         ("[Party] Owlishi: On my way.", (170, 170, 255)), ("[Guild] Jake: Anyone running Library?", (64, 255, 64)), ("Cooper whispers: Portal is up.", (255, 128, 255)),
         ("You gain 124 experience.", (255, 230, 60)), ("[Party] Owlishi: Pulling in 10.", (170, 170, 255))]
for n, (title, fill) in enumerate(FILL.items()):
    ox = pad_x + n * (PW + gap); oy = pad_top                 # the plate's top-left, in units
    d.text((U(ox + 6), U(14)), title, font=font(15, True), fill=(255, 255, 255, 255))
    layer = Image.new("RGBA", sheet.size, (0, 0, 0, 0))
    ImageDraw.Draw(layer).rectangle([U(ox + 2.5), U(oy + 2.5), U(ox + PW - 2.5), U(oy + PH - 2.5)], fill=fill)
    sheet.alpha_composite(layer)
    nine(sheet, frame, (ox - 9.6, oy - 22.4, ox + PW + 9.6, oy + PH + 9.6), 300, 120, 300, 48, 0.4)
    st = stars.resize((U(512 * 0.4), U(32 * 0.4)), Image.LANCZOS)
    sheet.alpha_composite(st, (U(ox + PW / 2) - st.width // 2, U(oy + 9) - st.height // 2))
    d = ImageDraw.Draw(sheet)
    cx, ctop = ox + 12, oy + 38                                # the chat window itself: 400 x 280
    d.line([U(ox + 9), U(oy + 34), U(ox + PW - 9), U(oy + 34)], fill=(140, 92, 217, 150), width=1)
    tx = cx + 26
    for i, name in enumerate(["General", "Combat Log", "Chat", "Party", "Guild"]):
        w = 20 + len(name) * 5.6
        nine(sheet, tab_on if i == 0 else tab_off, (tx, ctop - 24, tx + w, ctop - 5), 30, 0, 30, 0, 0.36)
        d = ImageDraw.Draw(sheet)
        d.text((U(tx + 9), U(ctop - 21)), name, font=font(8.5), fill=(255, 210, 90) if i == 0 else (184, 189, 230))
        tx += w + 6
    for i, (text, col) in enumerate(lines):
        y = ctop + 280 - 22 - (len(lines) - 1 - i) * 17
        d.text((U(cx + 4), U(y)), "%02d:%02d" % (10, 36 + i), font=font(9), fill=col)
        d.text((U(cx + 38), U(y)), text, font=font(9), fill=col)
    ry = ctop + 280 + 18                                       # the typing row: 22 high, 18 under the chat
    for yy in (ry - 5, ry + 22 + 6): d.line([U(cx - 6), U(yy), U(cx + 406), U(yy)], fill=(140, 92, 217, 140), width=1)
    nine(sheet, picker, (cx, ry, cx + 66, ry + 22), 20, 0, 72, 0, 22 / 64)
    nine(sheet, entry, (cx + 70, ry, cx + 368, ry + 22), 44, 0, 44, 0, 0.4)
    d = ImageDraw.Draw(sheet)
    d.text((U(cx + 11), U(ry + 5.5)), "Party", font=font(8.5), fill=(170, 170, 255))
    d.text((U(cx + 81), U(ry + 6)), "Enter to type", font=font(8), fill=(153, 153, 209, 140))
    b = short.resize((U(26), U(26)), Image.LANCZOS); sheet.alpha_composite(b, (U(cx + 376), U(ry - 2)))
    ic = ichat.resize((U(15), U(15)), Image.LANCZOS); sheet.alpha_composite(ic, (U(cx + 381.5), U(ry + 3.5)))
    # her experience bar: the track 400 x 25, its bar 300 x 11 from 89 in
    ty = oy + PH - 2 - 4 - 25
    nine(sheet, xp, (cx, ty, cx + 400, ty + 25), 60, 0, 60, 0, 0.39)
    d = ImageDraw.Draw(sheet)
    d.rectangle([U(cx + 89), U(ty + 7), U(cx + 389), U(ty + 18)], fill=(51, 36, 102))
    d.rectangle([U(cx + 89), U(ty + 7), U(cx + 89 + 198), U(ty + 18)], fill=(173, 89, 255))
    for i in range(1, 10): d.line([U(cx + 89 + 30 * i), U(ty + 7), U(cx + 89 + 30 * i), U(ty + 18)], fill=(8, 5, 20), width=U(0.8))
    d.text((U(cx + 20), U(ty + 7)), "Lv 46  66%", font=font(8.5), fill=(255, 255, 255))
    d.text((U(cx + 338), U(ty + 7)), "~255 kills", font=font(8), fill=(255, 255, 255))
sheet.convert("RGB").save(out, quality=90)
