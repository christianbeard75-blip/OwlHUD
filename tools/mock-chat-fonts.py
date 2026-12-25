# Font choices for the chat box, drawn on the winged frame (Midnight Blue) from the real pieces.
#   python3 -I tools/mock-chat-fonts.py art /home/claude/fonts out.jpg
import sys
from PIL import Image, ImageDraw, ImageFont
art, fdir, out = sys.argv[1], sys.argv[2], sys.argv[3]
Z = 3.0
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
            flat = (t == 0 and b == 0)
            if flat and row != 1: continue
            sy0, sy1 = (0, h) if flat else (ys[row], ys[row + 1])
            ty0, ty1 = (y0, y1) if flat else (dy[row], dy[row + 1])
            if xs[col + 1] <= xs[col] or sy1 <= sy0 or dx[col + 1] <= dx[col] or ty1 <= ty0: continue
            dst.alpha_composite(pic.crop((xs[col], sy0, xs[col + 1], sy1)).resize((dx[col + 1] - dx[col], ty1 - ty0), Image.LANCZOS), (dx[col], ty0))
frame, stars, picker = load("chat-frame/chat_frame.png"), load("chat-frame/chat_stars.png"), load("chat-frame/chat_picker.png")
ex = "amethyst-expansion/"
tab_on, tab_off, entry = load(ex + "tab_active.png"), load(ex + "tab_idle.png"), load(ex + "entry.png")
CHOICES = [("A", "Alegreya", "what you have now", "Alegreya.ttf", 1.0), ("B", "Atkinson Hyperlegible", "built to be easy to read", "AtkinsonHyperlegible-Regular.ttf", 0.93),
           ("C", "Lexend", "wide and calm, made for focus", "Lexend.ttf", 0.88), ("D", "Spectral", "a finer storybook serif", "Spectral-Regular.ttf", 0.95),
           ("E", "Marcellus", "Roman capitals, fantasy feel", "Marcellus-Regular.ttf", 0.95), ("F", "Fredoka", "round and friendly", "Fredoka.ttf", 0.95)]
lines = [("[General] Talandor: LFM RFK!", (200, 200, 210)), ("You receive loot: [Silk Cloth]x2.", (60, 220, 60)), ("[Party] Lyle: Meet at the gate?", (170, 170, 255)),
         ("[Guild] Jake: Anyone running Library?", (64, 255, 64)), ("Cooper whispers: Portal is up.", (255, 128, 255)), ("You gain 124 experience.", (255, 230, 60)),
         ("[Party] Owlishi: Pulling in 10.", (170, 170, 255))]
PW, CH = 424, 150
PH = 38 + CH + 46
gapx, gapy, padx, pady = 40, 70, 34, 62
sheet = Image.new("RGBA", (U(padx * 2 + PW * 3 + gapx * 2), U(pady + (PH + gapy) * 2)), (24, 44, 40, 255))
d = ImageDraw.Draw(sheet)
for y in range(sheet.height):
    k = y / sheet.height
    d.line([(0, y), (sheet.width, y)], fill=(int(30 + 20 * k), int(52 + 40 * k), int(48 - 6 * k), 255))
label = lambda size: ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", U(size))
for n, (letter, name, note, file, k) in enumerate(CHOICES):
    ox, oy = padx + (n % 3) * (PW + gapx), pady + (n // 3) * (PH + gapy)
    F = lambda size: ImageFont.truetype(fdir + "/" + file, U(size * k))
    d = ImageDraw.Draw(sheet)
    d.text((U(ox + 4), U(oy - 50)), letter, font=label(17), fill=(255, 214, 110, 255))
    d.text((U(ox + 28), U(oy - 48)), name, font=label(13), fill=(255, 255, 255, 255))
    d.text((U(ox + 28), U(oy - 32)), note, font=label(9), fill=(190, 200, 220, 255))
    layer = Image.new("RGBA", sheet.size, (0, 0, 0, 0))
    ImageDraw.Draw(layer).rectangle([U(ox + 2.5), U(oy + 2.5), U(ox + PW - 2.5), U(oy + PH - 2.5)], fill=(14, 29, 69, 235))
    sheet.alpha_composite(layer)
    nine(sheet, frame, (ox - 9.6, oy - 22.4, ox + PW + 9.6, oy + PH + 9.6), 300, 120, 300, 48, 0.4)
    st = stars.resize((U(512 * 0.4), U(32 * 0.4)), Image.LANCZOS)
    sheet.alpha_composite(st, (U(ox + PW / 2) - st.width // 2, U(oy + 9) - st.height // 2))
    d = ImageDraw.Draw(sheet)
    cx, ctop = ox + 12, oy + 38
    d.line([U(ox + 9), U(oy + 34), U(ox + PW - 9), U(oy + 34)], fill=(140, 92, 217, 150), width=1)
    tx = cx + 26
    for i, tab in enumerate(["General", "Combat Log", "Chat", "Party", "Guild"]):
        w = 22 + d.textlength(tab, font=F(10)) / Z
        nine(sheet, tab_on if i == 0 else tab_off, (tx, ctop - 24, tx + w, ctop - 5), 30, 0, 30, 0, 0.36)
        d = ImageDraw.Draw(sheet)
        d.text((U(tx + 11), U(ctop - 14.5)), tab, font=F(10), fill=(255, 210, 90) if i == 0 else (184, 189, 230), anchor="lm")
        tx += w + 5
    for i, (text, col) in enumerate(lines):
        y = ctop + CH - 10 - (len(lines) - 1 - i) * 19
        d.text((U(cx + 4), U(y)), "10:%02d" % (36 + i), font=F(14), fill=col, anchor="lm")
        d.text((U(cx + 46), U(y)), text, font=F(14), fill=col, anchor="lm")
    ry = ctop + CH + 18
    d.line([U(cx - 6), U(ry - 5), U(cx + 406), U(ry - 5)], fill=(140, 92, 217, 140), width=1)
    nine(sheet, picker, (cx, ry, cx + 66, ry + 22), 20, 0, 72, 0, 22 / 64)
    nine(sheet, entry, (cx + 70, ry, cx + 400, ry + 22), 44, 0, 44, 0, 0.4)
    d = ImageDraw.Draw(sheet)
    d.text((U(cx + 11), U(ry + 11)), "Party", font=F(10.5), fill=(170, 170, 255), anchor="lm")
    d.text((U(cx + 82), U(ry + 11)), "Owlishi: on my way, give me 2 min", font=F(12), fill=(170, 170, 255), anchor="lm")
img = sheet.convert("RGB")
img.resize((img.width // 2, img.height // 2), Image.LANCZOS).save(out, quality=90)
print(img.size)
