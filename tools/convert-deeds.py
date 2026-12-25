# Royal Amethyst Deeds (ChatGPT's OwlHUD-Deeds.zip, 25 Dec: 17 PNGs) -> game textures under am_deed_ names (build 283)
#   python3 -I tools/convert-deeds.py art/deeds OwlHUD/Media tools/convert-midnight.py
import sys, os
from PIL import Image
src, media, base = sys.argv[1], sys.argv[2], sys.argv[3]
ns = {}; exec(compile(open(base).read().split("P = lambda n")[0].replace("src, media = sys.argv[1], sys.argv[2]", ""), base, "exec"), ns)
write_tga, bleed = ns["write_tga"], ns["bleed"]
made = []
for n in sorted(f[:-4] for f in os.listdir(src) if f.endswith(".png")):
    im = Image.open(os.path.join(src, n + ".png")).convert("RGBA")
    assert im.width & (im.width - 1) == 0 and im.height & (im.height - 1) == 0, (n, im.size)
    write_tga(os.path.join(media, "am_deed_%s.tga" % n), bleed(im))
    made.append("%s %dx%d" % (n, im.width, im.height))
print(len(made), "made:", ", ".join(made))
