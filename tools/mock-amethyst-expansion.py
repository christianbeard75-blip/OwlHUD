import sys
from PIL import Image, ImageDraw, ImageFont
shot, src, out = sys.argv[1], sys.argv[2], sys.argv[3]
U = 1.2                                      # screen pixels per interface unit
im = Image.open(shot).convert("RGBA")
H = im.height
def nine(name, tw, th, l, t, r, b, sc, x0, y0, x1, y1):
    """lay picture `name` on the screen rectangle given in interface units from the bottom-left"""
    art = Image.open("%s/%s.png" % (src, name)).convert("RGBA")
    X0, X1, Y0, Y1 = round(x0 * U), round(x1 * U), round(H - y1 * U), round(H - y0 * U)      # screen px, Y0 top
    L, T, R, B = round(l * sc * U), round(t * sc * U), round(r * sc * U), round(b * sc * U)
    xs_src, ys_src = [0, l, tw - r, tw], [0, t, th - b, th]
    xs_dst, ys_dst = [X0, X0 + L, X1 - R, X1], [Y0, Y0 + T, Y1 - B, Y1]
    for row in range(3):
        for col in range(3):
            sw, sh = xs_src[col + 1] - xs_src[col], ys_src[row + 1] - ys_src[row]
            dw, dh = xs_dst[col + 1] - xs_dst[col], ys_dst[row + 1] - ys_dst[row]
            if sw <= 0 or sh <= 0 or dw <= 0 or dh <= 0: continue
            piece = art.crop((xs_src[col], ys_src[row], xs_src[col + 1], ys_src[row + 1])).resize((dw, dh), Image.LANCZOS)
            im.alpha_composite(piece, (xs_dst[col], ys_dst[row]))
# wipe the old chat plate and XP bar region with a flat ground-like tone first, so the mock is readable
d = ImageDraw.Draw(im); d.rectangle([0, H - 325 * U, 450 * U, H], fill=(52, 58, 62, 255))
# chat: the game's chat frame is at left 31, bottom 80, 400 x 280
nine("chat", 1024, 512, 300, 84, 180, 40, 0.35, 31 - 12, 80 - 11, 431 + 12, 360 + 31)
# tabs: five, each about 70 wide and 32 tall, their foot 2 above the chat's top
font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf", 15)
x = 33
for i, name in enumerate(("General", "Combat Log", "Chat", "party", "Guild")):
    w = 62 + len(name) * 3
    nine("tab_active" if i == 0 else "tab_idle", 256, 64, 30, 0, 30, 0, 0.36, x + 3, 362 + 2, x + w - 3, 362 + 32 - 7)
    ImageDraw.Draw(im).text(((x + w / 2) * U, H - (362 + 14) * U), name, font=font, fill=(255, 219, 140, 255) if i == 0 else (184, 189, 230, 255), anchor="mm")
    x += w + 2
d = ImageDraw.Draw(im)
for k, line in enumerate(("[Guild] Icy: anyone want crusader enchant?", "You receive loot: [Heavy Hide]", "Twilight Neophyte attempts to run away in fear!", "Your skill in Two-Handed Maces has increased to 221.")):
    d.text((33 * U, H - (84 + 17 * (4 - k)) * U), line, font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf", 15), fill=(248, 242, 255, 255))
# XP: track 400 x 25 at 10, 6; the bar 300 x 11 at 99, 13; 25 % earned, rested to 40 %
nine("xp_track", 1024, 64, 60, 0, 60, 0, 0.39, 10, 6, 410, 31)
d = ImageDraw.Draw(im)
d.rectangle([99 * U, H - 24 * U, (99 + 75) * U, H - 13 * U], fill=(174, 90, 255, 235))
d.rectangle([(99 + 75) * U, H - 24 * U, (99 + 120) * U, H - 13 * U], fill=(102, 196, 255, 120))
tip = Image.open(src + "/xp_tip.png").convert("RGBA").resize((round(12.5 * U), round(25 * U)), Image.LANCZOS)
im.alpha_composite(tip, (round((99 + 75) * U - tip.width / 2), round(H - 31 * U)))
ImageDraw.Draw(im).text((30 * U, H - 18.5 * U), "Lv 45  25%", font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf", 12), fill=(255, 255, 255, 255), anchor="lm")
ImageDraw.Draw(im).text((395 * U, H - 18.5 * U), "~432 kills", font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf", 12), fill=(255, 255, 255, 255), anchor="rm")
im.crop((0, H - round(410 * U), round(470 * U), H)).convert("RGB").save(out, quality=90)
