# Royal Amethyst expansion (49 PNGs) -> game textures under am_ names, beside the 43 already there
import sys, os
from PIL import Image
import numpy as np
src, media, base = sys.argv[1], sys.argv[2], sys.argv[3]
ns = {}; exec(compile(open(base).read().split("P = lambda n")[0].replace("src, media = sys.argv[1], sys.argv[2]", ""), base, "exec"), ns)
write_tga, white, bleed = ns["write_tga"], ns["white"], ns["bleed"]
names = sorted(n[:-4] for n in os.listdir(src) if n.endswith(".png"))
made, whites = [], []
for n in names:
    im = Image.open(os.path.join(src, n + ".png")).convert("RGBA")
    a = np.asarray(im).astype(int); vis = a[..., 3] > 40
    is_white = vis.any() and a[vis][:, :3].min() >= 250          # drawn in pure white: a tint mask
    out = os.path.join(media, "am_%s.tga" % n)
    assert not os.path.exists(out), "name already taken: " + out
    write_tga(out, white(im) if is_white else bleed(im))
    made.append(n); whites.append(n) if is_white else None
    assert im.width & (im.width - 1) == 0 and im.height & (im.height - 1) == 0, n
print(len(made), "made;", len(whites), "are white tint masks:", " ".join(whites))
