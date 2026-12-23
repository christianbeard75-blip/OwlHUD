# Nel's painted plumes (23 Dec, ChatGPT's "Nel_Plumes" pack): twelve flattened idle paintings -> nel2_*.tga.
# argv: the pack (idle/, rare/, palette.csv), Media, tools/convert-midnight.py (for its TGA writer).
# The ten idle ones are named by the installed plume order (palette.csv: p1 = owl.tga ... p10 = p10_owl.tga); the two
# rare concepts by name. Each painting stands smaller in its square than the sprite it previews (219 of 256 high
# against 248), so it is drawn 1.13 as large, centred, its talons on the line the sprite's stand on (252 down).
import sys, os, csv
from PIL import Image
import numpy as np
src, media, base = sys.argv[1], sys.argv[2], sys.argv[3]
ns = {}; exec(compile(open(base).read().split("P = lambda n")[0].replace("src, media = sys.argv[1], sys.argv[2]", ""), base, "exec"), ns)
write_tga, bleed = ns["write_tga"], ns["bleed"]
rows = list(csv.DictReader(open(os.path.join(src, "palette.csv"))))
out = []
for r in rows:
    ref = r["reference_idle"]
    if ref == "owl.tga": name = "nel2_1"
    elif ref.startswith("p") and ref.endswith("_owl.tga"): name = "nel2_" + ref[1:-8]
    else: name = "nel2_" + os.path.basename(r["png"])[:-4].split("_")[0]
    im = Image.open(os.path.join(src, r["png"])).convert("RGBA")
    assert im.size == (256, 256), r["png"]
    a = np.array(im)[:, :, 3]; ys, xs = np.nonzero(a > 20)
    box = (xs.min(), ys.min(), xs.max() + 1, ys.max() + 1)
    cut = im.crop(box)
    k = 1.13
    w, h = round(cut.width * k), round(cut.height * k)
    assert w <= 252 and h <= 250, (r["png"], w, h)
    big = cut.resize((w, h), Image.LANCZOS)
    canvas = Image.new("RGBA", (256, 256), (0, 0, 0, 0))
    canvas.alpha_composite(big, ((256 - w) // 2, 252 - h))
    path = os.path.join(media, name + ".tga")
    assert not os.path.exists(path), "name already taken: " + path
    write_tga(path, bleed(canvas))
    out.append((name, r["plume"], w, h))
    print(name + ".tga", r["plume"], (w, h), os.path.getsize(path))
