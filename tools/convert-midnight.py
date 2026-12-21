# Midnight art (PNG, from the zip) -> game textures (32-bit TGA, bottom-up, as the lk_ set is written)
import sys, os, struct, shutil
from PIL import Image, ImageFilter
import numpy as np
src, media = sys.argv[1], sys.argv[2]
def write_tga(path, im):
    im = im.convert("RGBA"); w, h = im.size
    a = np.asarray(im)[::-1, :, [2, 1, 0, 3]]          # bottom row first, BGRA
    head = struct.pack("<BBBHHBHHHHBB", 0, 0, 2, 0, 0, 0, 0, 0, w, h, 32, 8)
    with open(path, "wb") as f:
        f.write(head); f.write(a.tobytes()); f.write(b"\0" * 8 + b"TRUEVISION-XFILE.\0")
def white(im):                                         # tinted in game: white everywhere, the shape in the alpha only
    a = im.convert("RGBA").getchannel("A")
    return Image.merge("RGBA", (Image.new("L", im.size, 255),) * 3 + (a,))
def bleed(im):                                         # colour art: carry the edge colours out under the clear pixels,
    im = im.convert("RGBA"); arr = np.asarray(im).astype(np.float32)   # so no dark fringe shows when the game scales it
    a = arr[..., 3:4] / 255.0
    out = arr[..., :3].copy(); know = (a[..., 0] > 0.02)
    for radius in (2, 4, 8, 16):
        pm = Image.fromarray((arr[..., :3] * a).astype(np.uint8)).filter(ImageFilter.GaussianBlur(radius))
        al = Image.fromarray((a[..., 0] * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(radius))
        pm, al = np.asarray(pm).astype(np.float32), np.asarray(al).astype(np.float32)[..., None] / 255.0
        fill = (~know) & (al[..., 0] > 0.01)
        est = np.clip(pm / np.maximum(al, 1e-3), 0, 255)
        out[fill] = est[fill]; know = know | fill
    res = np.dstack([out, arr[..., 3]]).astype(np.uint8)
    return Image.fromarray(res, "RGBA")
def opaque(im):
    im = im.convert("RGBA"); r, g, b, _ = im.split()
    return Image.merge("RGBA", (r, g, b, Image.new("L", im.size, 255)))
P = lambda n: Image.open(os.path.join(src, n)); P.__doc__ = ""
jobs = {
    "mn_ring.tga": white(P("ring.png")), "mn_dot.tga": white(P("dot.png")), "mn_glow.tga": white(P("glow.png")),
    "mn_elite.tga": white(P("elitering.png")), "mn_star.tga": white(P("star.png")),
    "mn_bracket.tga": white(P("bracket.png")), "mn_xp.tga": white(P("xpbar.png")),
    "mn_badge.tga": bleed(P("badge.png")), "mn_quest.tga": bleed(P("questdisc.png")),
    "mn_mapring.tga": bleed(P("mapring.png")), "mn_frame.tga": bleed(P("plate.png")), "mn_party.tga": bleed(P("partyplate.png")),
    "mn_sky.tga": opaque(P("panel.png")),
    "mn_panel.tga": opaque(P("panel.png")).crop((0, 128, 512, 384)),
}
for name, im in jobs.items():
    write_tga(os.path.join(media, name), im)
for keep in ("icons", "tail", "pill", "plate"):       # pieces the new set did not redraw: the same picture under its name
    shutil.copyfile(os.path.join(media, "lk_%s.tga" % keep), os.path.join(media, "mn_%s.tga" % keep))
for n in sorted(os.listdir(media)):
    if n.startswith("mn_"):
        im = Image.open(os.path.join(media, n)); im.load()
        print("%-16s %4dx%-4d %s %8d bytes" % (n, im.width, im.height, im.mode, os.path.getsize(os.path.join(media, n))))
