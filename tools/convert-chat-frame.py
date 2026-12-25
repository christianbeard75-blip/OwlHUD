# The winged chat frame (ChatGPT's OwlHUD-ChatFrame.zip, 25 Dec) -> game textures under am_ names (build 278)
#   python3 -I tools/convert-chat-frame.py art/chat-frame OwlHUD/Media tools/convert-midnight.py
import sys, os
from PIL import Image
src, media, base = sys.argv[1], sys.argv[2], sys.argv[3]
ns = {}; exec(compile(open(base).read().split("P = lambda n")[0].replace("src, media = sys.argv[1], sys.argv[2]", ""), base, "exec"), ns)
write_tga, bleed = ns["write_tga"], ns["bleed"]
for n, size in (("chat_frame", (1024, 512)), ("chat_stars", (512, 32)), ("chat_picker", (256, 64))):
    im = Image.open(os.path.join(src, n + ".png")).convert("RGBA")
    assert im.size == size, (n, im.size)
    out = os.path.join(media, "am_%s.tga" % n)
    write_tga(out, bleed(im))
    print(out, os.path.getsize(out))
