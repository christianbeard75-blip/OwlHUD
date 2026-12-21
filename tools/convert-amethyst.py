# Royal Amethyst art (PNG, from the zip) -> game textures (32-bit TGA) under am_ names
import sys, os, struct, shutil, importlib.util
from PIL import Image
src, media, base = sys.argv[1], sys.argv[2], sys.argv[3]
spec = importlib.util.spec_from_file_location("conv", base)      # the Midnight converter's helpers (write_tga, white, bleed, opaque)
src_code = open(base).read().split("P = lambda n")[0].replace("src, media = sys.argv[1], sys.argv[2]", "")
ns = {}; exec(compile(src_code, base, "exec"), ns)
write_tga, white, bleed, opaque = ns["write_tga"], ns["white"], ns["bleed"], ns["opaque"]
P = lambda n: Image.open(os.path.join(src, n))
WHITE = { "ring": "ring", "dot": "dot", "glow": "glow", "elitering": "elite", "star": "star", "bracket": "bracket", "xpbar": "xp",
          "badge_ring": "sweep", "cleanse": "cleanse", "low_health": "low" }
COLOUR = { "badge": "badge", "questdisc": "quest", "mapring": "mapring", "plate": "frame", "plate_elite": "frame_elite", "plate_rare": "frame_rare",
           "plate_boss": "frame_boss", "plate_pvp": "frame_pvp", "partyplate": "party", "level_gem": "gem", "bar_back": "bar_back", "bar_fill": "bar_fill",
           "role_damage": "role_damage", "role_healer": "role_healer", "role_tank": "role_tank", "compass_notch": "compass_notch", "compass_strip": "compass_strip",
           "menu_idle": "menu_idle", "menu_selected": "menu_selected", "panel_frame": "panel_frame", "portrait_ring": "portrait_ring", "prompt_ring": "prompt_ring",
           "slot_back": "slot_back", "star_mark": "star_mark", "bloodmoon_pennant": "pennant", "bloodmoon_skull": "skull", "pill": "pill2" }
for a, b in WHITE.items(): write_tga(os.path.join(media, "am_%s.tga" % b), white(P(a + ".png")))
for a, b in COLOUR.items(): write_tga(os.path.join(media, "am_%s.tga" % b), bleed(P(a + ".png")))
write_tga(os.path.join(media, "am_sky.tga"), opaque(P("panel.png")))
write_tga(os.path.join(media, "am_panel.tga"), opaque(P("panel.png")).crop((0, 128, 512, 384)))
for keep in ("icons", "tail", "pill", "plate"):
    shutil.copyfile(os.path.join(media, "lk_%s.tga" % keep), os.path.join(media, "am_%s.tga" % keep))
tot = 0
for n in sorted(os.listdir(media)):
    if n.startswith("am_"):
        im = Image.open(os.path.join(media, n)); im.load(); tot += os.path.getsize(os.path.join(media, n))
        assert im.width & (im.width - 1) == 0 and im.height & (im.height - 1) == 0, n
print(len([n for n in os.listdir(media) if n.startswith("am_")]), "files,", tot // 1024, "KB, every side a power of two")
