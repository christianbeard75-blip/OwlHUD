# run a test rig twice: with the first set of pictures, and with the look stub saying "Midnight"
import sys, subprocess, re
path = sys.argv[1]
src = open(path).read()
n = len(re.findall(r'look = \{ LK = "lk_"', src))
mn = src.replace('look = { LK = "lk_"', 'look = { mn = true, Midnight = function() return true end, Border = function(f, box, layer, sub, small) BORDERS = (BORDERS or 0) + 1 return { f:CreateTexture(), f:CreateTexture() } end, LK = "mn_"')
open('/tmp/_mn_rig.py', 'w').write(mn)
for label, p in (("first set", path), ("midnight ", '/tmp/_mn_rig.py')):
    r = subprocess.run([sys.executable, p], capture_output=True, text=True, cwd='/home/claude/owlhud')
    out = (r.stdout + r.stderr)
    bad = [l for l in out.splitlines() if re.search(r'problem|traceback|error:|attempt to', l, re.I) and not re.search(r'errors: 0|no problems', l, re.I)]
    tail = out.strip().splitlines()[-1] if out.strip() else '(no output)'
    art = [l for l in out.splitlines() if 'midnight art' in l]
    print("%-22s %s | stub swapped %d | last line: %s | bad lines: %d" % (path.split('/')[-1], label, n, tail[:70], len(bad)))
    for l in art: print("      ", l[:200])
    for l in bad[:6]: print("      ", l[:200])
