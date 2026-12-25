# A drawing of her Deeds list (build 283) from the real pieces at the places the code lays them.
#   python3 -I tools/mock-deeds.py art out.jpg
import sys, math
from PIL import Image, ImageDraw, ImageFont
art, out = sys.argv[1], sys.argv[2]
Z, S = 3.0, 0.66
def U(v): return int(round(v * Z * S))            # art pixels (at the reference width of 416) to drawing pixels
def load(n): return Image.open(art + "/deeds/" + n + ".png").convert("RGBA")
def F(size, bold=False): return ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSerif%s.ttf" % ("-Bold" if bold else ""), int(round(size * Z)))
pin, row, active, body, fold, medal, check, diamond, pointer, compass = [load(n) for n in ("pin", "row", "active", "body", "fold", "medal", "check", "diamond", "pointer", "compass")]
icons = {k: load(k) for k in ("defeat", "collect", "talk", "deliver", "escort", "multi", "general")}
GOLD, PALE, TEAL = (255, 209, 89), (237, 235, 255), (92, 242, 191)
def put(dst, pic, x, y, w, h): dst.alpha_composite(pic.resize((U(w), U(h)), Image.LANCZOS), (x + 0, y + 0))
def nine_v(dst, pic, x, y, w, h, cap=60, sc=0.25 / S):
    W, H = U(w), U(h); c = U(cap * sc); pw, ph = pic.size
    for (sy0, sy1, dy0, dy1) in ((0, cap, 0, c), (cap, ph - cap, c, H - c), (ph - cap, ph, H - c, H)):
        for (sx0, sx1, dx0, dx1) in ((0, cap, 0, c), (cap, pw - cap, c, W - c), (pw - cap, pw, W - c, W)):
            if dx1 > dx0 and dy1 > dy0: dst.alpha_composite(pic.crop((sx0, sy0, sx1, sy1)).resize((dx1 - dx0, dy1 - dy0), Image.LANCZOS), (x + dx0, y + dy0))
def med(dst, x, y, px, kind):
    put(dst, medal, x, y, px, px)
    k = px * 0.76; put(dst, icons[kind], x + U((px - k) / 2), y + U((px - k) / 2), k, k)
def panel(title, fight):
    im = Image.new("RGBA", (U(416) + 60, U(128 + 44 + 5 * 64 + 150 + 60)), (0, 0, 0, 0))
    d = ImageDraw.Draw(im); ox, oy = 30, 50
    d.text((ox, 6), title, font=F(9, True), fill=(255, 255, 255))
    put(im, pin, ox, oy, 416, 128); med(im, ox + U(15), oy + U(40), 64, "defeat")
    d = ImageDraw.Draw(im)
    d.text((ox + U(92), oy + U(34)), "Bring Me His Head", font=F(12.5 * 0.82), fill=GOLD)
    d.text((ox + U(92), oy + U(74)), "Kilgar's Head   0/1", font=F(10.5 * 0.82), fill=PALE)
    d.text((ox + U(396), oy + U(81)), "120 yd", font=F(10 * 0.82), fill=GOLD, anchor="rm")
    rw = d.textlength("120 yd", font=F(10 * 0.82))
    px = ox + U(396) - int(rw) - U(5) - U(17)
    im.alpha_composite(pointer.rotate(40, resample=Image.BICUBIC).resize((U(17), U(17)), Image.LANCZOS), (px, oy + U(81) - U(8)))
    put(im, compass, px - U(4) - U(27), oy + U(81) - U(13), 27, 27)
    d = ImageDraw.Draw(im)
    y = oy + U(128)
    if fight:
        put(im, fold, ox + U(32), y + U(10), 352, 40); d = ImageDraw.Draw(im)
        d.text((ox + U(32 + 176 - 6), y + U(30)), "8 more deeds", font=F(10.5 * 0.82), fill=PALE, anchor="mm")
        put(im, diamond, ox + U(32 + 352 - 16 - 15), y + U(30) - U(7), 15, 15)
        return im
    d.text((ox + U(150), y + U(10)), "DEEDS", font=F(13 * 0.82, True), fill=GOLD)
    d.text((ox + U(150) + d.textlength("DEEDS", font=F(13 * 0.82, True)) + U(10), y + U(13)), "25 / 40", font=F(11 * 0.82), fill=PALE)
    y += U(44)
    rows = [("A Small Favor", "collect", "0/1", False, None), ("The Star, the Hand\nand the Heart", "multi", "1/3", False, [("Star of Xil'yeh", "0/1", False), ("Hand of Dagun", "1/1", True), ("The Legacy Heart", "0/1", False)]),
            ("Metzen the Reindeer", "escort", "0/1", False, None), ("Wound Dressings", "deliver", "Done", True, None), ("Khan Hratha", "talk", "0/2", False, None)]
    for (name, kind, along, done, objs) in rows:
        two = "\n" in name; h = 76 if two else 56
        put(im, active if objs else row, ox + U(17), y, 399, h)
        if objs:
            by = y + U(h) - U(6); bh = 6 + 14 + len(objs) * 32 + 6
            under = Image.new("RGBA", im.size, (0, 0, 0, 0)); nine_v(under, body, ox + U(16), by, 388, bh)
            # the body lies under its row: laid first, the row again over it
            im.alpha_composite(under); put(im, active, ox + U(17), y, 399, h)
        med(im, ox, y - U(2), 61, kind); d = ImageDraw.Draw(im)
        d.multiline_text((ox + U(67), y + U(h / 2)), name, font=F(11.5 * 0.82), fill=GOLD, anchor="lm", spacing=4)
        d.text((ox + U(17 + 399 - 44), y + U(h / 2)), along, font=F(10.5 * 0.82), fill=TEAL if done else PALE, anchor="rm")
        put(im, check if done else diamond, ox + U(17 + 399 - 27) - U(9 if done else 7.5), y + U(h / 2) - U(9 if done else 7.5), 18 if done else 15, 18 if done else 15)
        y += U(h)
        if objs:
            d = ImageDraw.Draw(im)
            for i, (t, c, ok) in enumerate(objs):
                ly = by + U(6 + 14 + i * 32)
                put(im, diamond, ox + U(16 + 28) - U(6.5), ly + U(7) - U(6.5), 13, 13); d = ImageDraw.Draw(im)
                d.text((ox + U(16 + 44), ly), t, font=F(10 * 0.82), fill=TEAL if ok else PALE)
                d.text((ox + U(16 + 340), ly), c, font=F(10 * 0.82), fill=TEAL if ok else PALE, anchor="ra")
                if ok: put(im, check, ox + U(16 + 360) - U(8.5), ly + U(7) - U(8.5), 17, 17); d = ImageDraw.Draw(im)
            y = by + U(bh)
        y += U(8)
    put(im, fold, ox + U(32), y + U(2), 352, 40); d = ImageDraw.Draw(im)
    d.text((ox + U(32 + 176 - 6), y + U(22)), "19 more deeds", font=F(10.5 * 0.82), fill=PALE, anchor="mm")
    put(im, diamond, ox + U(32 + 352 - 16 - 15), y + U(22) - U(7), 15, 15)
    return im
a, b = panel("Wandering", False), panel("In a fight", True)
sheet = Image.new("RGBA", (a.width + b.width + 40, a.height), (0, 0, 0, 255))
d = ImageDraw.Draw(sheet)
for y in range(sheet.height):
    k = y / sheet.height; d.line([(0, y), (sheet.width, y)], fill=(int(30 + 25 * k), int(48 + 50 * k), int(60 + 10 * k), 255))
sheet.alpha_composite(a, (10, 0)); sheet.alpha_composite(b, (a.width + 30, 0))
sheet.convert("RGB").save(out, quality=90); print(sheet.size)
