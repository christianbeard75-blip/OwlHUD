# Nel's roost for Royal Amethyst (22 Dec): an arch, three sceneries, a lantern, a perch stone -> am_roost_*.tga.
# argv: the pack, Media, tools/convert-midnight.py (for its TGA writer), the expansion.s PNGs.
# The pack's coin.png and bag.png are the expansion's icon_coin and icon_bag again (checked here), so they are not written.
import sys, os
from PIL import Image, ImageChops
src, media, base, exp = sys.argv[1], sys.argv[2], sys.argv[3], sys.argv[4]
ns = {}; exec(compile(open(base).read().split("P = lambda n")[0].replace("src, media = sys.argv[1], sys.argv[2]", ""), base, "exec"), ns)
write_tga, bleed = ns["write_tga"], ns["bleed"]
NAMES = { "arch": "roost_arch", "C1_Midnight_Veil": "roost_c1", "C2_Haunted_Grove": "roost_c2", "C3_Royal_Eclipse": "roost_c3", "lantern": "roost_lantern", "perch": "roost_perch" }
for n in ("coin", "bag"):
    a = Image.open(os.path.join(src, n + ".png")).convert("RGBA"); b = Image.open(os.path.join(exp, "icon_%s.png" % n)).convert("RGBA")
    assert ImageChops.difference(a, b).getbbox() is None, n + " differs from the expansion's icon"
for n, out in sorted(NAMES.items()):
    im = Image.open(os.path.join(src, n + ".png")).convert("RGBA")
    assert im.width & (im.width - 1) == 0 and im.height & (im.height - 1) == 0, n
    path = os.path.join(media, "am_%s.tga" % out)
    assert not os.path.exists(path), "name already taken: " + path
    write_tga(path, bleed(im))
    print("am_%s.tga" % out, im.size, os.path.getsize(path))
