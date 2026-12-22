# run a test rig twice: with the first set of pictures, and with the look stub saying "Midnight"
import sys, subprocess, re
path = sys.argv[1]
src = open(path).read()
n = len(re.findall(r'look = \{ LK = "lk_"', src))
STUB = 'look = { mn = true, Midnight = function() return true end, Border = function(f, box, layer, sub, small) BORDERS = (BORDERS or 0) + 1 return { f:CreateTexture(), f:CreateTexture() } end, art = %s, LowMake = function(p, size) LOWS = (LOWS or 0) + 1 local t = p:CreateTexture() rawset(t, "size", size) return t end, Low = function(t, unit) LOWCALLS = (LOWCALLS or 0) + 1 LOWUNIT = unit end, LowPeek = function() PEEKS = (PEEKS or 0) + 1 end, LK = "%s_"'
MN = '{ key = "mn", name = "Midnight", frame = { s = 0.66, cx = 58.6, cy = 69, tag = 12 }, party = { s = 0.372, cx = 58.7, cy = 69, cure = 24 } }'
AM = '{ key = "am", name = "Royal Amethyst", gem = true, frame = { s = 0.637, cx = 63.5, cy = 63.5, tag = 10, kinds = { elite = "frame_elite", rareelite = "frame_elite", rare = "frame_rare", worldboss = "frame_boss", pvp = "frame_pvp" } }, party = { s = 0.359, cx = 63.5, cy = 63.5, cure = 14 } }'
mn = src.replace('look = { LK = "lk_"', STUB % (MN, "mn"))
am = src.replace('look = { LK = "lk_"', STUB % (AM, "am"))
open('/tmp/_am_rig.py', 'w').write(am)
open('/tmp/_mn_rig.py', 'w').write(mn)
for label, p in (("first set", path), ("midnight ", '/tmp/_mn_rig.py'), ("amethyst ", '/tmp/_am_rig.py')):
    r = subprocess.run([sys.executable, p], capture_output=True, text=True, cwd='/home/claude/owlhud')
    out = (r.stdout + r.stderr)
    bad = [l for l in out.splitlines() if re.search(r'problem|traceback|error:|attempt to', l, re.I) and not re.search(r'errors: 0|no problems', l, re.I)]
    tail = out.strip().splitlines()[-1] if out.strip() else '(no output)'
    art = [l for l in out.splitlines() if 'midnight art' in l or 'low marks' in l]
    print("%-22s %s | stub swapped %d | last line: %s | bad lines: %d" % (path.split('/')[-1], label, n, tail[:70], len(bad)))
    for l in art: print("      ", l[:200])
    for l in bad[:6]: print("      ", l[:200])
