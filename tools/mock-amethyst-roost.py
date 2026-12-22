# The roost as the code lays it (my mock from the art files, not the game): 512 space, back to front.
import sys
from PIL import Image, ImageDraw, ImageFont
src, exp, out = sys.argv[1], sys.argv[2], sys.argv[3]
owl = sys.argv[4] if len(sys.argv) > 4 else None
def L(n): return Image.open("%s/%s.png" % (src, n)).convert("RGBA")
def tint(im, col):
    r, g, b, a = im.split()
    return Image.merge("RGBA", (r.point(lambda v: v * col[0] // 255), g.point(lambda v: v * col[1] // 255), b.point(lambda v: v * col[2] // 255), a))
font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf", 24)
sheet = Image.new("RGBA", (512 * 3 + 40, 560), (40, 46, 40, 255))
for i, (scene, slab, coin, bag, low) in enumerate((("C3_Royal_Eclipse", True, "75", "19", False), ("C1_Midnight_Veil", False, "1.2k", "3", True), ("C2_Haunted_Grove", True, "48s", "112", False))):
    c = Image.new("RGBA", (512, 512), (0, 0, 0, 0))
    c.alpha_composite(L(scene)); c.alpha_composite(L("arch"))
    lamp = L("lantern").resize((38, 100), Image.LANCZOS)
    c.alpha_composite(lamp, (118, 130)); c.alpha_composite(lamp, (356, 130))
    if slab: c.alpha_composite(L("perch").resize((164, 37), Image.LANCZOS), (174, 372))
    d = ImageDraw.Draw(c)
    d.rectangle([128, 139, 384, 395], outline=(120, 255, 160, 160))          # where the live owl's own square goes
    c.alpha_composite(tint(Image.open(exp + "/icon_coin.png").convert("RGBA").resize((28, 28), Image.LANCZOS), (255, 209, 89)), (153, 418))
    c.alpha_composite(tint(Image.open(exp + "/icon_bag.png").convert("RGBA").resize((28, 28), Image.LANCZOS), (255, 102, 89) if low else (204, 170, 255)), (283, 418))
    d.text((190, 432), coin, font=font, fill=(255, 245, 214, 255), anchor="lm")
    d.text((319, 432), bag, font=font, fill=(255, 102, 89, 255) if low else (255, 245, 214, 255), anchor="lm")
    sheet.alpha_composite(c, (10 + i * 522, 10))
    ImageDraw.Draw(sheet).text((10 + i * 522 + 256, 538), scene.replace("_", " "), font=font, fill=(255, 219, 140, 255), anchor="mm")
sheet.convert("RGB").save(out, quality=88)
print(sheet.size)
