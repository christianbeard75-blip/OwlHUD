# Two more grounds for the chat panel (build 277), made from Royal Amethyst's own chat.png: the same frame, feathers
# and stars, with the dark ground inside recoloured. A "Original Navy" is the picture as it came (am_chat.tga).
#   B "Midnight Blue":   the ground a deep blue                       -> am_chat_b.tga
#   C "Twilight Glass":  a blue-grey ground, more than half see-through -> am_chat_c.tga
# python3 -I tools/convert-chat-colours.py art/amethyst-expansion/chat.png OwlHUD/Media tools/convert-amethyst.py [preview.png]
import sys, colorsys
from PIL import Image
import numpy as np
from scipy import ndimage
src, media, base = sys.argv[1], sys.argv[2], sys.argv[3]
ns = {}; exec(compile(open(base).read().split("P = lambda n")[0].replace("src, media = sys.argv[1], sys.argv[2]", ""), base, "exec"), ns)
write_tga, bleed = ns["write_tga"], ns["bleed"]
im = Image.open(src).convert("RGBA")
a = np.asarray(im).astype(float)
rgb, al = a[..., :3] / 255.0, a[..., 3]
v = rgb.max(axis=2)
# the ground: not fully solid (the frame is), dark, and joined to the middle of the picture
dark = (al < 250) & (al > 40) & (v < 0.32)
lab, n = ndimage.label(dark)
ground = lab == lab[im.height // 2, im.width // 2]
print("ground: %.1f%% of the picture" % (100.0 * ground.mean()))
def recolour(hue, sat, v0, vk, alpha_k):
    out = a.copy()
    ys, xs = np.nonzero(ground)
    vv = v[ys, xs]
    nv = np.clip(v0 + (vv - 0.13) * vk, 0, 1)
    cols = np.array([colorsys.hsv_to_rgb(hue / 360.0, sat, x) for x in nv]) * 255.0
    out[ys, xs, :3] = cols
    out[ys, xs, 3] = np.clip(al[ys, xs] * alpha_k, 0, 255)
    return Image.fromarray(out.round().astype(np.uint8), "RGBA")
made = {"b": recolour(224, 0.80, 0.27, 0.6, 1.0), "c": recolour(214, 0.55, 0.22, 0.6, 0.72)}
for k, pic in made.items():
    write_tga("%s/am_chat_%s.tga" % (media, k), bleed(pic))
    print("am_chat_%s.tga" % k)
if len(sys.argv) > 4:
    W = im.width * 3 + 80
    sheet = Image.new("RGBA", (W, im.height + 40), (70, 110, 80, 255))
    # a bright scene behind, to show how much each lets through
    for x in range(0, W, 64):
        for y in range(0, im.height + 40, 64):
            if (x // 64 + y // 64) % 2 == 0: sheet.paste((150, 190, 120, 255), (x, y, x + 64, y + 64))
    for i, pic in enumerate([im, made["b"], made["c"]]):
        sheet.alpha_composite(pic, (20 + i * (im.width + 20), 20))
    sheet.convert("RGB").resize((W // 2, (im.height + 40) // 2), Image.LANCZOS).save(sys.argv[4], quality=90)
