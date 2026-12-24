# The cooldown cluster (builds 259, 260): HUD.lua whole, with the shared look (K.Tex, K.Tint, K.Cue), the seal
# counter, the Hammer of Wrath sign and the box round them all cut from Owl.lua, run against made-up frames.
# Usage: harness-cues.py [am|mn|lk|none] [nobox]
# What it shows: how each circle is dressed in a set of pictures, what lights when (in the open, with the game's
# hidden values, without duration objects), and where the Hammer sign stands, arrives, dims and goes.
import sys
from lupa import lua51
ART = sys.argv[1] if len(sys.argv) > 1 else "am"
lua = lua51.LuaRuntime(unpack_returned_tuples=True)
hud = open('OwlHUD/HUD.lua', encoding='utf-8').read()
src = open('OwlHUD/Owl.lua', encoding='utf-8').read()
a = src.index('  function K.Tex(parent, file, layer, add, sub)'); b = src.index('  -- dress a box: the sky behind it', a)
G = lua.globals()
G.HUD, G.LOOK, G.ART = hud, src[a:b], ART
a = src.index('-- ---- the Hammer of Wrath prompt ----'); b = src.index('-- ---- the box round the cooldown cluster ----', a)
G.HAMMER = src[a:b]
a = src.index('-- ---- the seal counter ----'); b = src.index('-- ---- the Hammer of Wrath prompt ----', a)
G.SEALS = src[a:b]
a = src.index('-- ---- the box round the cooldown cluster ----'); b = src.index('-- ---- a question for the game: the ring under his feet ----', a)
G.BOX = src[a:b]
G.NOBOX = len(sys.argv) > 2 and sys.argv[2] == "nobox"
qol = open('OwlHUD/QoL.lua', encoding='utf-8').read()
a = qol.index('local function Percent(fn, ...)'); b = qol.index('local sidesAcc, sidesDead', a)
G.QFILL = qol[a:b]
print(lua.execute(r'''
local out, said, FRAMES = {}, {}, {}
local function S(s) out[#out + 1] = s end
local now = 1000
function GetTime() return now end
function issecretvalue(v) return type(v) == "table" and rawget(v, "secret") == true end
local NOALPHABOOL = false
local function n1(v) return type(v) == "number" and (("%.2f"):format(v):gsub("0$", ""):gsub("%.0$", "")) or tostring(v) end
local function obj(kind, name, parent)
  local o = { _kind = kind, _name = name, _parent = parent, _shown = true, _a = 1, _kids = {}, _scripts = {}, _level = parent and (parent._level or 0) + 1 or 0 }
  if parent and parent._kids then parent._kids[#parent._kids + 1] = o end
  return setmetatable(o, { __index = function(t, k)
    if type(k) ~= "string" or k:sub(1, 1) == "_" then return nil end
    if k == "Show" then return function(s) s._shown = true end end
    if k == "Hide" then return function(s) s._shown = false end end
    if k == "IsShown" then return function(s) return s._shown end end
    if k == "SetAlpha" then return function(s, v) if type(v) ~= "number" then error("SetAlpha wants a number") end s._a = v end end
    if k == "SetAlphaFromBoolean" then
      if NOALPHABOOL then return nil end
      return function(s, v, yes, no) if issecretvalue(v) then s._a = "game" else s._a = v and yes or no end end
    end
    if k == "SetTexture" then return function(s, v) s._tex = v return true end end
    if k == "SetValue" then return function(s, v) s._v = v end end
    if k == "SetMinMaxValues" then return function(s, lo, hi) s._max = hi end end
    if k == "SetFormattedText" then return function(s, fmt, v) if issecretvalue(v) then s._text = "(the game's own number)%" else s._text = fmt:format(v) end end end
    if k == "SetStatusBarColor" then return function(s, r, g, b2) s._tint = ("%.2f %.2f %.2f"):format(r, g, b2) end end
    if k == "SetStatusBarTexture" then return function(s, v) s._tex = v end end
    if k == "GetTexture" then return function(s) return s._tex end end
    if k == "GetEffectiveScale" then return function(s) return s._scale or 1 end end
    if k == "SetColorTexture" then return function(s, r, g, b2, a2) s._tex = ("colour %.2f %.2f %.2f %.2f"):format(r, g, b2, a2 or 1) end end
    if k == "SetText" then return function(s, v) s._text = v end end
    if k == "SetTextColor" then return function(s, r, g, b2) s._col = ("%.2f %.2f %.2f"):format(r, g, b2) end end
    if k == "SetVertexColor" then return function(s, r, g, b2, a2) s._tint = ("%.2f %.2f %.2f"):format(r, g, b2) s._ta = a2 or 1 end end
    if k == "SetFont" then return function(s, file, size) s._font = size end end
    if k == "SetSize" then return function(s, w, h) s._w, s._h = w, h end end
    if k == "SetScale" then return function(s, v) s._scale = v end end
    if k == "GetScale" then return function(s) return s._scale or 1 end end
    if k == "SetFrameLevel" then return function(s, v) s._level = v end end
    if k == "GetFrameLevel" then return function(s) return s._level end end
    if k == "SetBlendMode" then return function(s, v) s._blend = v end end
    if k == "SetDesaturated" then return function(s, v) s._grey = v end end
    if k == "ClearAllPoints" then return function(s) s._pt = nil s._all = nil end end
    if k == "SetAllPoints" then return function(s, rel) s._all = rel or s._parent s._pt = "all of " .. tostring(s._all and (s._all._name or s._all._kind)) end end
    if k == "SetPoint" then return function(s, p, rel, rp, x, y)
      if type(rel) == "number" then rel, rp, x, y = nil, nil, rel, rp end
      s._px, s._py = x or 0, y or 0
      s._pt = p .. " of " .. tostring(type(rel) == "table" and (rel._name or rel._kind) or (rel or "its frame")) .. " " .. tostring(rp or p) .. " " .. n1(x or 0) .. "," .. n1(y or 0)
    end end
    if k == "GetPoint" then return function(s) return "CENTER", UIParent, "CENTER", 0, 0 end end
    if k == "GetCenter" then return function(s) return s._cx, s._cy end end
    if k == "CreateTexture" then return function(s, _, layer) local x = obj("texture", nil, s) x._layer = layer or "ARTWORK" return x end end
    if k == "CreateMaskTexture" then return function(s) local x = obj("mask", nil, s) return x end end
    if k == "AddMaskTexture" then return function(s, m) s._mask = m end end
    if k == "CreateFontString" then return function(s, _, layer) local x = obj("text", nil, s) return x end end
    if k == "CreateAnimationGroup" then return function(s)
      local g = obj("anim", nil, s) g._playing = false
      rawset(g, "CreateAnimation", function() return obj("a") end)
      rawset(g, "Play", function(q) q._playing = true q._plays = (q._plays or 0) + 1 end)
      rawset(g, "Stop", function(q) q._playing = false end)
      rawset(g, "IsPlaying", function(q) return q._playing end)
      return g
    end end
    if k == "SetScript" then return function(s, what, fn) s._scripts[what] = fn end end
    if k == "SetCooldownFromDurationObject" then return function(s, d) s._cd = d end end
    if k == "SetCooldown" then return function(s, at, secs) s._from, s._for = at, secs s._starts = (s._starts or 0) + 1 end end
    if k == "SetSwipeColor" then return function(s, r, g, b2) s._swipeCol = ("%.2f %.2f %.2f"):format(r, g, b2) end end
    if k == "SetReverse" then return function(s, v) s._reverse = v end end
    if k == "SetSwipeTexture" then return function(s, v) s._swipe = v end end
    if k == "SetUseCircularEdge" then return function(s, v) s._round = v end end
    if k:sub(1, 3) == "Set" or k:sub(1, 3) == "Get" or k:sub(1, 2) == "Is" or k:sub(1, 6) == "Enable" or k:sub(1, 8) == "Register" or k:sub(1, 4) == "Stop" or k:sub(1, 5) == "Start" then return function() end end
    return nil
  end })
end
function CreateFrame(kind, name, parent) local f = obj(kind:lower(), name, parent) if name then _G[name] = f end FRAMES[#FRAMES + 1] = f return f end
UIParent = obj("frame", "UIParent")

-- ---- the game, as far as these two files ask ----
local W = { combat = false, target = false, dead = false, hp = 1000, max = 1000, usable = false, far = false, hide = false, durations = true, seal = "Seal of Command" }
SlashCmdList = {}
function Plain(v) if issecretvalue(v) then return nil end return v end
local TIMERS = {}
C_Timer = { After = function(t, fn) TIMERS[#TIMERS + 1] = fn end }
local function timers() local list = TIMERS TIMERS = {} for _, fn in ipairs(list) do fn() end end
local MELLO = { SwingTimers = true }
local CVARS = { showSwingTimer = "0" }
MelloUI = { IsModuleEnabled = function(self, n) return MELLO[n] end,
  SetModuleEnabled = function(self, n, on) MELLO[n] = on and true or false if n == "SwingTimers" then CVARS.showSwingTimer = on and "0" or (MELLO.gives or "0") end end }
C_CVar = { GetCVar = function(n) return CVARS[n] end }
C_UnitAuras = { GetAuraDataByIndex = function(unit, i) if i == 1 and W.seal then return { name = W.seal } end return nil end,
  GetBuffDataByIndex = function(unit, i) if i == 1 and W.seal then return { name = W.seal, expirationTime = now + 25 } end return nil end }
local CD = {}                                       -- spell -> seconds left
local IDS = { ["Seal of Command"] = 20375, ["Seal of Righteousness"] = 21084, Judgement = 20271, ["Holy Strike"] = 501, Consecration = 26573, ["Hammer of Wrath"] = 24275, ["Hammer of Justice"] = 853, ["Divine Protection"] = 498, ["Lay on Hands"] = 633 }
local NAMES = {} for k, v in pairs(IDS) do NAMES[v] = k end
function UnitClass() return "Paladin", "PALADIN" end
function UnitAffectingCombat() return W.combat end
function UnitExists(u) return u == "target" and W.target end
function UnitCanAttack() return true end
function UnitIsDeadOrGhost() return W.dead end
function UnitHealth(u) if W.hide then return { secret = true } end if u == "player" then return W.php or 760 end return W.hp end
function UnitHealthMax(u) if W.hide then return { secret = true } end if u == "player" then return 1000 end return W.max end
function UnitPower() if W.hide then return { secret = true } end return 970 end
function UnitPowerMax() if W.hide then return { secret = true } end return W.nomana and 0 or 1000 end
CurveConstants = { ScaleTo100 = {} }
function UnitHealthPercent(u) if W.hide then return { secret = true } end return (W.php or 760) / 10 end
function UnitPowerPercent() if W.hide then return { secret = true } end return 97 end
function InCombatLockdown() return W.combat end
function PlaySound() end
C_Spell = {
  GetSpellTexture = function(name) return IDS[name] and ("icon of " .. name) or nil end,
  GetSpellInfo = function(name) local id = IDS[name] or (NAMES[name] and name) if not id then return nil end return { spellID = id, iconID = "icon of " .. (NAMES[id] or name) } end,
  GetSpellName = function(id) return NAMES[id] end,
  GetSpellCooldown = function(id) local left = CD[NAMES[id] or id] or 0 return { isOnGCD = false, duration = left, isActive = left > 0, startTime = left > 0 and now or 0 } end,
  IsSpellUsable = function() return W.usable end,
  IsSpellInRange = function() return not W.far end,
}
local function durations(on)
  W.durations = on
  C_Spell.GetSpellCooldownDuration = on and function(id)
    local zero = (CD[NAMES[id]] or 0) <= 0
    return { IsZero = function() if W.hide then return { secret = true, v = zero } end return zero end }
  end or nil
end
durations(true)

-- ---- the addon's own table, as Core.lua hands it over ----
local handlers = {}
local K = { LK = (ART == "none" and "lk" or ART) .. "_", mn = ART == "am" or ART == "mn", art = { key = ART } }
function K.Ready() return ART ~= "none" end
function K.More() return ART == "am" end
K.teal = { 0.3, 0.9, 0.8 }
K.SKIN = {}
function K.Piece(f, box, name) local list = {} for i = 1, 9 do local t = f:CreateTexture(nil, "BACKGROUND") t._tex = "piece of " .. name list[i] = t end PIECES = (PIECES or 0) + 1 return list end
O = { defaults = {}, commands = {}, unlockHooks = {}, unlocked = false, SetCVar = function(k, v) CVARS[k] = tostring(v) return true end,
  On = function(ev, fn) handlers[ev] = handlers[ev] or {} table.insert(handlers[ev], fn) end,
  Print = function(m) said[#said + 1] = m end,
  Try = function(label, fn, ...) local ok, err = pcall(fn, ...) if not ok then said[#said + 1] = "ERROR in " .. label .. ": " .. tostring(err) end end,
  SpellName = function(id) return NAMES[id] end }
local CURE = { calls = 0 }
Owl = { look = K, moreSets = {}, rows = { BoxCure = function()
  CURE.calls = CURE.calls + 1
  local x, y, sc = Owl.cluster.CureSpot()
  CURE.last = x and (n1(x) .. ", " .. n1(y) .. " at scale " .. n1(sc)) or "put away"
end } }
O.Owl = Owl
OwlHUDDB = { cues = true, hammer = { pos = { 1061.6, 461.1 } }, seals = { pos = { 1194.4, 463.3 }, moved = true } }
if NOBOX then OwlHUDDB.cueBox = false end
OwlHUDDB.rows = { on = true }
assert(loadstring("local K = ... " .. LOOK))(K)
assert(loadstring(HUD, "HUD.lua"))("OwlHUD", O)
assert(loadstring("local O = ... " .. QFILL, "qol fill"))(O)
assert(loadstring(SEALS, "seals"))()
assert(loadstring(HAMMER, "hammer"))()
assert(loadstring(BOX, "box"))()
local function fire(ev, ...)
  for _, fn in ipairs(handlers[ev] or {}) do fn(...) end
  for _, f in ipairs(FRAMES) do if f._scripts.OnEvent then f._scripts.OnEvent(f, ev, ...) end end
end
local function pump(n, step)
  for _ = 1, n or 1 do
    now = now + (step or 0.11)
    for _, f in ipairs(FRAMES) do if f._scripts.OnUpdate then f._scripts.OnUpdate(f, step or 0.11) end end
  end
end
fire("PLAYER_LOGIN")

-- ---- finding the pieces (the files keep them to themselves) ----
local root, hammer = OwlHUDFrame, OwlHUDHammer
root._cx, root._cy = 1757, 856
local judge, small = nil, {}
for _, f in ipairs(root._kids) do
  if f._kind == "frame" then
    if rawget(f, "spell") then small[#small + 1] = f elseif not judge then judge = f end
  end
end
local function kid(f, kind, pred) for _, x in ipairs(f._kids) do if x._kind == kind and (not pred or pred(x)) then return x end end end
local function vis(x) if not x then return "none" end return (x._shown and "shown" or "hidden") .. " alpha " .. tostring(x._a) end
local function seen(x)            -- shown, and every frame above it shown
  local p = x
  while p do if not p._shown then return false end p = p._parent end
  return true
end
local function circle(label, b)
  local c = rawget(b, "cue")
  if not c then
    S(("  %-8s plain: picture %s, no ring (%s)"):format(label, n1(b.tex._w or "all"), b.tex._pt or "?"))
    return
  end
  S(("  %-8s picture %s wide, cut by %s at %s; plate %s; ring %s %s x%s; gold ring %s on the %s layer; glow %s %s, %s level %s under level %s; sweep %s in a %s-wide square, round edge %s"):format(
    label, n1(b.tex._w or 0), tostring(b.tex._mask and b.tex._mask._tex), n1(b.tex._mask and b.tex._mask._w or 0),
    c.back and (c.back._tex .. " " .. n1(c.back._w)) or "none",
    c.ring._tex, c.ring._tint, n1(c.ring._w), c.gold._tint, c.over == rawget(b, "ready") and "ready" or "own",
    n1(c.glow._w), c.glow._blend or "?", c.glow._tint, tostring(c.under._level), tostring(b._level),
    tostring(b.cd and b.cd._swipe), n1(b.cd and b.cd._w or 0), tostring(b.cd and b.cd._round)))
end
local function row(label)
  local parts = {}
  local function one(name, b)
    if not seen(b) then parts[#parts + 1] = name .. " -" return end
    local c = rawget(b, "cue")
    local r = rawget(b, "ready")
    local lit = r and seen(r) and r._a or 0
    local under = c and (seen(c.under) and c.under._a or 0) or "n/a"
    parts[#parts + 1] = ("%s gold %s glow %s"):format(name, tostring(lit), tostring(under))
  end
  one("Judge", judge)
  for i, f in ipairs(small) do if rawget(f, "known") then one(f.spell, f) end end
  local pulse = rawget(judge, "pulse")
  S(("  %-46s %s%s"):format(label, table.concat(parts, " | "), pulse and (pulse._playing and "   (Judge's glow beating)" or "") or ""))
end
local function ham(label)
  local c = rawget(hammer, "cue")
  local text = kid(hammer, "text")
  local t = "  " .. ("%-46s"):format(label)
  if not hammer._shown then S(t .. "hammer hidden   (" .. tostring(Owl.hammer.why) .. ")") return end
  S(t .. ("hammer SHOWN at %s, scale %s, alpha %s, '%s'%s"):format(tostring(hammer._pt), n1(hammer._scale), n1(hammer._a), tostring(text and text._text):gsub("|c%x%x%x%x%x%x%x%x", ""):gsub("|r", ""),
    c and (", gold ring " .. (c.over._shown and ("on x" .. n1(c.gold._ta)) or "off") .. ", glow " .. (c.under._shown and n1(c.glow._w) or "off") .. (hammer.icon._grey and ", grey" or "")) or (", plain square " .. tostring(hammer.edge._tex))))
end

S("pictures: " .. ART .. "    said at login: " .. tostring(said[#said]))
S("the row: " .. tostring(root._pt) .. " scale " .. n1(root._scale) .. ", " .. #small .. " small circles made")
circle("Judge", judge)
for i, f in ipairs(small) do if rawget(f, "known") then circle(f.spell, f) end end
local lab = kid(kid(judge, "frame", function(x) return kid(x, "text") end) or judge, "text")
S("  JUDGE label: " .. tostring(lab and lab._pt) .. " font " .. tostring(lab and lab._font) .. " colour " .. tostring(lab and lab._col) .. "; the game's square alert: " .. tostring(judge.glow and (judge.glow._shown and "showing" or "put away")))
S("  the hammer's old place: kept " .. tostring(OwlHUDDB.hammer.before259 and OwlHUDDB.hammer.before259.pos and n1(OwlHUDDB.hammer.before259.pos[1])) .. ", pos now " .. tostring(OwlHUDDB.hammer.pos) .. ", marked " .. tostring(OwlHUDDB.hammer.docked))

-- ---- the box and the seal in it ----
local seals = OwlSealsFrame
local function boxline(label)
  local bx = rawget(_G, "OwlHUDCueBox")
  local t = "  " .. ("%-46s"):format(label)
  local row = O.cueRow
  if not bx then S(t .. "no box made;  row.boxed " .. tostring(row.boxed) .. ", cluster on " .. tostring(Owl.cluster.on)) return end
  S(t .. ("box %s, %s, level %s (row %s); Hammer's place %s; line %s; warnings over %s; cluster on %s"):format(seen(bx) and "SHOWN" or "hidden", tostring(bx._pt), tostring(bx._level), tostring(root._level),
    bx.sock._shown and ("kept (" .. tostring(bx.sockIcon._tex) .. ", alpha " .. n1(bx.sockIcon._a) .. ")") or "none", bx.line._shown and tostring(bx.line._pt) or "none", tostring(row.boxed and row.mid), tostring(Owl.cluster.on)))
end
local function foot(label)
  local bx = rawget(_G, "OwlHUDCueBox")
  local t = "  " .. ("%-46s"):format(label)
  if not bx or not rawget(bx, "hp") then S(t .. "no foot;  side bars stand down: " .. tostring(O.cueRow.vitals)) return end
  local function one(b) if not seen(b.hold) then return "hidden" end return ("%s, fill %s %s, value %s of %s, words '%s' at %s size %s"):format(tostring(b.hold._pt), tostring(b._tex), tostring(b._tint), type(b._v) == "table" and "(hidden)" or tostring(b._v), type(b._max) == "table" and "(hidden)" or tostring(b._max), tostring(b.text._text), tostring(b.text._pt), tostring(b.text._font)) end
  S(t .. "health: " .. one(bx.hp))
  S(t .. "mana:   " .. one(bx.mp) .. ";  side bars stand down: " .. tostring(O.cueRow.vitals))
end
local function sealline(label)
  local t = "  " .. ("%-46s"):format(label)
  if not seals._shown then S(t .. "seal hidden") return end
  local text, name = seals.text, seals.name
  local pips = {}
  for i = 1, 3 do pips[i] = (seals.pips[i]._tint or "?") end
  S(t .. ("seal SHOWN %sx%s at %s, scale %s, level %s; ring %s; tri %s at %s, pip %s; pips [%s]; words '%s' %s size %s; name line %s"):format(n1(seals._w), n1(seals._h), tostring(seals._pt), n1(seals._scale), tostring(seals._level),
    rawget(seals, "ring") and seals.ring._shown and (seals.ring._tint .. " x" .. n1(seals.ring._ta)) or "none",
    n1(seals.tri._w), tostring(seals.tri._pt), n1(seals.pips[1]._w), table.concat(pips, " | "), tostring(text._text), tostring(text._col), tostring(text._font), name._shown and ("'" .. tostring(name._text) .. "'") or "off"))
end
S("the box and the seal:")
pump(2) boxline("nothing targeted, no fight") sealline("")
W.target = true pump(2) boxline("an enemy targeted") sealline("") foot("  its foot")
W.hide = true pump(2) foot("  with the numbers hidden") W.hide = false
W.nomana = true pump(2) foot("  a character with no mana") W.nomana = false pump(2)
-- (263) the box as the handle: the wheel sizes, a drag moves
if not rawget(_G, "OwlHUDCueBox") then
  root._scripts.OnMouseWheel(root, 1)
  S("  no box: the wheel on Judge itself             scale " .. n1(root._scale))
  O.commands.scale("0.65")
else
  local bx = OwlHUDCueBox
  local function mid() return (root._cx + O.cueRow.mid) * root._scale, (root._cy + O.cueRow.vmid) * root._scale end
  root._cx, root._cy = 1757, 856
  local ax, ay = mid()
  bx._scripts.OnEnter(bx)
  S(("  the pointer on the box                        hint %s: '%s' at %s"):format(bx.hint._shown and "shown" or "hidden", tostring(bx.hint._text), tostring(bx.hint._pt)))
  bx._scripts.OnMouseWheel(bx, 1) root._cx, root._cy = root._px, root._py
  bx._scripts.OnMouseWheel(bx, 1) root._cx, root._cy = root._px, root._py
  local cx, cy = mid()
  S(("  two notches up                                scale %s (kept %s), row at %s, kept %s %s; the box's middle was %.1f, %.1f and is %.1f, %.1f; hint '%s'"):format(n1(root._scale), n1(OwlHUDDB.scale), tostring(root._pt), tostring(OwlHUDDB.pos[1]), tostring(OwlHUDDB.pos[2]), ax, ay, cx, cy, tostring(bx.hint._text)))
  pump(2) sealline("  the seal after sizing")
  for _ = 1, 12 do bx._scripts.OnMouseWheel(bx, -1) root._cx, root._cy = root._px, root._py end
  S("  twelve notches down                           scale " .. n1(root._scale) .. " (never under 0.4)")
  for _ = 1, 60 do bx._scripts.OnMouseWheel(bx, 1) root._cx, root._cy = root._px, root._py end
  S("  sixty notches up                              scale " .. n1(root._scale) .. " (never over 2.5)")
  O.commands.scale("0.65") root._scripts.OnMouseWheel(root, 1)
  S("  the wheel on Judge itself                     scale " .. n1(root._scale))
  O.commands.scale("0.65")
  bx._scripts.OnLeave(bx) S("  the pointer gone                              hint " .. (bx.hint._shown and "shown" or "hidden"))
  W.combat = true bx._scripts.OnDragStart(bx) bx._scripts.OnDragStop(bx) W.combat = false
  S("  dragged in a fight                            place kept: " .. tostring(OwlHUDDB.pos[1]) .. " " .. tostring(OwlHUDDB.pos[2]) .. " " .. n1(OwlHUDDB.pos[3]) .. "," .. n1(OwlHUDDB.pos[4]))
  pump(2)
end
O.commands.cuevitals() pump(2) boxline("/owl cuevitals (off)") foot("") O.commands.cuevitals() pump(2) foot("/owl cuevitals (on again)")
-- (264) the place for Cleanse, and the swing on the seal's ring
do
  local bx = rawget(_G, "OwlHUDCueBox")
  if bx and rawget(bx, "cure") then
    S(("  Cleanse's place                               %s at %s, picture %s alpha %s, ring %s x%s; the game's badge asked for %d time(s), last: %s"):format(bx.cure._shown and "kept" or "none", tostring(bx.cure._pt), tostring(bx.cureIcon._tex), n1(bx.cureIcon._a), tostring(bx.cureRing._tint), n1(bx.cureRing._ta), CURE.calls, tostring(CURE.last)))
    local was = CURE.calls
    pump(5) S("  five ticks on, nothing moved                  asked " .. (CURE.calls - was) .. " more time(s)")
    root._cx = root._cx + 40 pump(1) S("  the row moved 40 to the right                 asked " .. (CURE.calls - was) .. " more time(s), last: " .. tostring(CURE.last)) root._cx = root._cx - 40 pump(1)
    O.commands.cuecleanse() pump(2) boxline("/owl cuecleanse (off)") S("                                                the game's badge: " .. tostring(CURE.last))
    O.commands.cuecleanse() pump(2) boxline("/owl cuecleanse (on again)")
    OwlHUDDB.rows.on = false pump(2) boxline("her game-drawn rows switched off") OwlHUDDB.rows.on = true pump(2)
  else
    S("  Cleanse's place                               no box, so none; the game's badge asked for " .. CURE.calls .. " time(s)")
  end
  local function tag(label)
    local t = rawget(seals, "tag")
    S(("  %-46s"):format(label) .. (t and ("%s, picture '%s', ring %s, at %s, level %s over the sweep's %s"):format(t._shown and "SHOWN" or "hidden", tostring(t.icon._tex), tostring(t.ring._tint), tostring(t._pt), tostring(t._level), tostring(seals.sweep and seals.sweep._level)) or "no badge (the seal is not in the box)"))
  end
  pump(2) tag("which seal: Command on")
  W.seal = "Seal of Righteousness" fire("UNIT_AURA", "player") pump(2) tag("Righteousness cast")
  W.seal = "Seal of Light" fire("UNIT_AURA", "player") pump(2) tag("a seal with no picture to be had")
  W.seal = nil fire("UNIT_AURA", "player") pump(2) tag("no seal")
  W.seal = "Seal of Command" fire("UNIT_AURA", "player") pump(2) tag("Command again")
  -- (265) the seal's plate over the box
  local function ban(label)
    local bx = rawget(_G, "OwlHUDCueBox")
    local t = ("  %-46s"):format(label)
    local rowsay = nil
    for _, x in ipairs(root._kids) do if x._kind == "text" and (x._text == "NO SEAL" or x._text == "SEAL?") then rowsay = x end end
    if not bx or not rawget(bx, "ban") then S(t .. "no plate; the row's own red line: " .. tostring(rowsay and (rowsay._shown and ("'" .. rowsay._text .. "'") or "hidden"))) return end
    local b = bx.ban
    S(t .. (seen(b) and ("plate SHOWN at %s, level %s, '%s' in %s size %s%s"):format(tostring(b._pt), tostring(b._level), tostring(b.text._text), tostring(b.text._col), tostring(b.text._font), b.beat._playing and ", beating" or "") or "plate hidden")
      .. "; the row's own red line: " .. tostring(rowsay and (rowsay._shown and ("'" .. rowsay._text .. "' SHOWN") or "hidden")) .. "; under the seal's circle: '" .. tostring(seals.text._text) .. "'")
  end
  W.seal = "Seal of Command" fire("UNIT_AURA", "player") pump(3) ban("the plate: Command on, a target, no fight")
  W.seal = "Seal of Righteousness" fire("UNIT_AURA", "player") pump(3) ban("Righteousness")
  W.seal = nil fire("UNIT_AURA", "player") pump(3) ban("no seal (the row warns)")
  W.seal = "Seal of Command" fire("UNIT_AURA", "player") pump(3)
  O.commands.cuebanner() pump(3) ban("/owl cuebanner (off)") O.commands.cuebanner() pump(3) ban("/owl cuebanner (on again)")
  -- (271) the other interface's swing badge stands down for the ring
  do
    local function theirs(label) S(("  %-46s"):format(label) .. "their swing module " .. (MELLO.SwingTimers and "ON" or "off") .. ", the game's own swing bars " .. tostring(CVARS.showSwingTimer) .. "; remembered: took " .. tostring(OwlHUDDB.seals.tookSwing) .. ", bars were " .. tostring(OwlHUDDB.seals.swingCvarWas) .. "  | " .. tostring(said[#said])) end
    if rawget(_G, "OwlHUDCueBox") then
      timers() timers() theirs("their swing icon: five seconds after login")
      SlashCmdList["OWLSEALS"]("swing") timers() theirs("/owl seals swing (off)")
      MELLO.gives = "1" SlashCmdList["OWLSEALS"]("swing") timers() theirs("on again, and their letting go brings the game's bars out")
      W.combat = true SlashCmdList["OWLSEALS"]("swing") timers() theirs("switched off in a fight") W.combat = false fire("PLAYER_REGEN_ENABLED") timers() theirs("the fight over")
      MELLO.gives = nil SlashCmdList["OWLSEALS"]("swing") timers() theirs("and on once more")
    else
      timers() timers() theirs("their swing icon, no box (ours is not showing)")
    end
  end
  local function swing(label)
    local sw = rawget(seals, "sweep")
    S(("  %-46s"):format(label) .. (sw and ("sweep %s, started %s time(s), runs %s s, fills (reverse) %s, colour %s; the ring under it x%s"):format(sw._shown and "shown" or "hidden", tostring(sw._starts or 0), tostring(sw._for), tostring(sw._reverse), tostring(sw._swipeCol), n1(seals.ring._ta)) or "no sweep (the seal is not in the box)"))
  end
  pump(2) swing("the swing: before any swing")
  fire("PLAYER_SWING", 3.4, 0) pump(1) swing("a main-hand swing, 3.4 s to the next")
  now = now + 2 pump(1) swing("two seconds on")
  now = now + 1.5 pump(1) swing("3.6 s on (the next is due)")
  fire("PLAYER_SWING", 2.1, 1) pump(1) swing("an off-hand swing")
  fire("PLAYER_SWING", 1.8, 2) pump(1) swing("a ranged shot")
  fire("PLAYER_SWING", { secret = true }, 0) pump(1) swing("a swing with the seconds hidden")
  SlashCmdList["OWLSEALS"]("swing") fire("PLAYER_SWING", 3.4, 0) pump(1) swing("/owl seals swing (off)")
  SlashCmdList["OWLSEALS"]("swing") fire("PLAYER_SWING", 3.4, 0) pump(1) swing("/owl seals swing (on again)")
  now = now + 20 fire("PLAYER_DEAD") W.seal = "Seal of Command" fire("UNIT_AURA", "player") pump(2)
end
fire("PLAYER_REGEN_DISABLED") W.combat = true fire("PLAYER_SWING", 2, 1) fire("PLAYER_SWING", 2, 1) pump(2) sealline("in a fight, two swings with Command")
fire("PLAYER_SWING", 2, 1) pump(2) sealline("a third swing")
W.seal = "Seal of Righteousness" fire("UNIT_AURA", "player") pump(2) sealline("Righteousness cast")
fire("PLAYER_SWING", 2, 1) pump(1) sealline("one swing with it (copies released)")
now = now + 2 pump(1) sealline("two seconds on")
W.seal = nil fire("UNIT_AURA", "player") pump(2) sealline("no seal at all, in the fight")
W.seal = "Seal of Command" fire("UNIT_AURA", "player") W.combat = false fire("PLAYER_REGEN_ENABLED") W.target = false pump(2) boxline("fight over, nothing targeted") sealline("")
OwlHUDDB.cuesExtra = true fire("SPELLS_CHANGED") W.target = true pump(2) boxline("the three extra cooldowns asked back") sealline("")
OwlHUDDB.cuesExtra = nil fire("SPELLS_CHANGED") pump(2)
O.commands.hammer("off") pump(2) boxline("the Hammer sign switched off") O.commands.hammer("on") pump(2)
seals._cx, seals._cy = 700, 300 seals._scripts.OnDragStop(seals) pump(2) boxline("he drags the seal out") sealline("")
SlashCmdList["OWLSEALS"]("reset") pump(2) boxline("/owl seals reset") sealline("")
O.commands.cuebox() pump(2) boxline("/owl cuebox (off)") sealline("")
O.commands.cuebox() pump(2) boxline("/owl cuebox (on again)") sealline("")
OwlHUDDB.cues = false pump(2) boxline("combat cues switched off") sealline("") OwlHUDDB.cues = true pump(2)
W.target = false pump(2)
do local sw, iw = nil, nil
  for _, x in ipairs(root._kids) do if x._kind == "text" then if x._text == "NO SEAL" or x._text == "SEAL?" then sw = x elseif not iw then iw = x end end end
  S("  the row's warnings stand at: " .. tostring(sw and sw._pt) .. "  and  " .. tostring(iw and iw._pt))
end

S("what lights when:")
pump(2) row("nothing targeted, no fight")
W.target = true pump(2) row("an enemy targeted, everything ready") ham("")
CD["Holy Strike"], CD.Consecration = 4, 6 pump(2) row("Holy Strike and Consecration cooling")
CD.Judgement = 8 pump(2) row("Judge cooling too")
W.combat, W.hide = true, true pump(2) row("in the fight (the game hides the numbers)")
W.target = false pump(2) row("in the fight, target lost")
W.target = true CD = {} pump(2) row("target back, all ready (hidden numbers)")
NOALPHABOOL = true pump(2) row("the same on a game without SetAlphaFromBoolean") NOALPHABOOL = false
W.hide = false durations(false) pump(2) row("a game without duration objects") durations(true)
OwlHUDDB.cues = false pump(2) row("combat cues switched off") OwlHUDDB.cues = true pump(2)

S("the Hammer of Wrath sign:")
W.hide = false
W.hp, W.usable = 150, true pump(1, 0.09) ham("target at 15%, the moment it comes")
pump(4, 0.09) ham("a third of a second on")
W.far = true pump(1, 0.09) ham("too far away")
W.far = false pump(1, 0.09) ham("in reach again")
CD["Hammer of Wrath"] = 6 pump(1, 0.09) ham("thrown: on its cooldown")
CD = {} W.hide = true pump(1, 0.09) ham("ready again, numbers hidden, game says usable")
W.usable = false pump(1, 0.09) ham("the game says it cannot be cast")
W.hide = false W.hp = 600 W.usable = false pump(1, 0.09) ham("target back at 60%")
O.commands.scale("1") W.hp, W.usable = 100, true pump(1, 0.09) ham("after /owl scale 1 (the row twice as big)")
O.commands.scale("0.65")
-- dragged away, and put back
W.hp = 600 W.usable = false pump(1, 0.09)
hammer._cx, hammer._cy = 900, 300 hammer._scripts.OnDragStop(hammer)
W.hp, W.usable = 100, true pump(1, 0.09) ham("after he drags it to 900, 300")
O.commands.hammer("reset") ham("after /owl hammer reset")
W.hp = 600 W.usable = false pump(1, 0.09)
O.commands.hammer("test") pump(1, 0.09) ham("/owl hammer test, nothing to throw it at")
S("  said: " .. tostring(said[#said - 1]) .. "  ||  " .. tostring(said[#said]))
-- (275) "its not saying no seal": a seal that runs out in a fight, where the game hides the buffs
local extra = 0
do
  local bx, SE = rawget(_G, "OwlHUDCueBox"), rawget(_G, "OwlSeals")
  W.hide, W.hp, W.usable, W.target = false, 600, false, true pump(3)
  -- (only with the box up and the plate on it: without them the row's own red line says it, as it always did)
  if bx and rawget(bx, "ban") and type(SE) == "table" and seals.ring and type(O.cueRow) == "table" and O.cueRow.boxed and O.cueRow.banner then
    S("a seal that runs out in a fight, the buffs hidden there:")
    local function Bad(why) extra = extra + 1 S("  PROBLEM: " .. why) end
    local function line(label)
      local b = bx.ban
      S(("  %-46s"):format(label) .. ("plate '%s' %s size %s, %sx%s%s, glow %s; circle's ring %s; corner badge %s; the counter's seal: %s"):format(tostring(b.text._text), tostring(b.text._col), tostring(b.text._font),
        n1(b._w), n1(b._h), b.beat._playing and ", beating" or "", (b.glow and b.glow._shown) and "on" or "off", tostring(seals.ring._tint), (seals.tag and seals.tag._shown) and "shown" or "hidden", tostring(SE.active)))
    end
    C_Secrets = { ShouldAurasBeSecret = function() return W.combat and true or false end }
    W.hide, W.hp, W.usable = false, 600, false
    W.combat = false fire("PLAYER_REGEN_ENABLED") W.target = true W.seal = "Seal of Command" fire("UNIT_AURA", "player") pump(4)
    line("Command up, a target, no fight yet")
    if SE.active ~= "Seal of Command" or bx.ban.text._text ~= "COMMAND" or bx.ban._w ~= 170 or (bx.ban.glow and bx.ban.glow._shown) then Bad("the calm plate is not as it was") end
    fire("PLAYER_REGEN_DISABLED") W.combat = true pump(4)
    line("the fight begins")
    if bx.ban.text._text ~= "COMMAND" then Bad("the plate changed as the fight began") end
    W.seal = nil now = now + 26 pump(2)
    line("its time is up: the first quarter second")
    if SE.active ~= "Seal of Command" then Bad("taken off at the first look (a seal just cast could be lost so)") end
    if bx.ban.text._text ~= "NO SEAL" or bx.ban._w ~= 214 or not bx.ban.beat._playing or not (bx.ban.glow and bx.ban.glow._shown) then Bad("the plate does not warn at once") end
    pump(8)
    line("a second on")
    if SE.active ~= nil then Bad("the counter still holds the seal that ran out") end
    if seals.tag and seals.tag._shown then Bad("the seal's picture is still on the corner") end
    if not tostring(seals.ring._tint):find("^1%.00 0%.20 0%.16") then Bad("the circle's ring is not the warning red: " .. tostring(seals.ring._tint)) end
    fire("UNIT_SPELLCAST_SUCCEEDED", "player", nil, 20375) pump(1)
    line("Command cast in the fight: the first look")
    if SE.active ~= "Seal of Command" then Bad("the cast was not taken") end
    pump(12)
    line("a second and a half on")
    if SE.active ~= "Seal of Command" or bx.ban.text._text ~= "COMMAND" or bx.ban._w ~= 170 or bx.ban.beat._playing or (bx.ban.glow and bx.ban.glow._shown) then Bad("the fresh seal was lost, or the plate still warns") end
    if not (seals.tag and seals.tag._shown) then Bad("the fresh seal's picture is not on the corner") end
    now = now + 31 pump(10)
    line("thirty-one seconds on, no new cast")
    if SE.active ~= nil or bx.ban.text._text ~= "NO SEAL" then Bad("the second running-out was missed") end
    -- a game that hides the casts: the row only asks (SEAL?), and the counter keeps what it knows
    fire("UNIT_SPELLCAST_SUCCEEDED", "player", nil, 20375) pump(3)
    fire("UNIT_SPELLCAST_SUCCEEDED", "player", nil, { secret = true }) now = now + 31 pump(10)
    line("casts hidden by the game, its time up")
    if SE.active ~= "Seal of Command" then Bad("with casts hidden the seal was taken off on a guess") end
    if bx.ban.text._text ~= "SEAL?" or bx.ban._w ~= 214 or not bx.ban.beat._playing then Bad("the unsure SEAL? is not on the warning plate") end
    W.combat = false fire("PLAYER_REGEN_ENABLED") W.seal = "Seal of Command" fire("UNIT_AURA", "player") pump(4)
    line("the fight over, Command read from the buffs")
    if SE.active ~= "Seal of Command" or bx.ban.text._text ~= "COMMAND" or bx.ban._w ~= 170 then Bad("after the fight the plate is not calm again") end
    W.seal = nil fire("UNIT_AURA", "player") pump(4)
    line("no seal, a target, no fight")
    if bx.ban.text._text ~= "NO SEAL" or not tostring(seals.ring._tint):find("^1%.00 0%.20 0%.16") then Bad("out of a fight with a target, no seal is not red on both") end
    -- (276) "i dont see no seal give me a no seal": between fights, nothing targeted
    S("no seal between fights, nothing targeted:")
    local function idle(label)
      local b = bx.ban
      local up = seen(b)
      S(("  %-46s"):format(label) .. (up and ("plate SHOWN '%s' %s size %s, %sx%s%s, glow %s"):format(tostring(b.text._text), tostring(b.text._col), tostring(b.text._font), n1(b._w), n1(b._h),
        b.beat._playing and ", beating" or ", steady", (b.glow and b.glow._shown) and "on" or "off") or "plate hidden") .. "; the box " .. (seen(bx) and "SHOWN" or "hidden"))
      return up
    end
    local b = bx.ban
    W.target = false pump(4)
    if not idle("no seal, no fight, nothing targeted") then Bad("no plate between fights") end
    if b.text._text ~= "NO SEAL" or b._w ~= 214 or b.beat._playing or (b.glow and b.glow._shown) or seen(bx) then Bad("the plate between fights is not the calm large one on its own") end
    IsResting = function() return true end pump(3)
    if idle("in a town (resting)") then Bad("it stands in a town") end
    IsResting = nil IsMounted = function() return true end pump(3)
    if idle("on a mount") then Bad("it stands on a mount") end
    IsMounted = nil UnitOnTaxi = function() return true end pump(3)
    if idle("on a flight") then Bad("it stands on a flight") end
    UnitOnTaxi = nil pump(3)
    if not idle("on foot again") then Bad("it did not come back") end
    O.commands.sealidle() pump(3)
    if idle("/owl sealidle (off)") then Bad("switched off, it still stands") end
    O.commands.sealidle() pump(3)
    if not idle("/owl sealidle (on again)") then Bad("switched on, it does not stand") end
    W.seal = "Seal of Command" fire("UNIT_AURA", "player") pump(3)
    if idle("Command put up, nothing targeted") then Bad("with a seal up and nothing targeted the plate stands") end
    C_Secrets = { ShouldAurasBeSecret = function() return true end }
    W.seal = nil fire("UNIT_AURA", "player") pump(3)
    if idle("the buffs cannot be read, no fight") then Bad("it guesses when the buffs cannot be read") end
    C_Secrets = { ShouldAurasBeSecret = function() return W.combat and true or false end }
    fire("UNIT_AURA", "player") pump(3)
    if not idle("the buffs read again: no seal") then Bad("with the buffs read again it does not stand") end
    W.target = true pump(3)
    idle("something to attack targeted")
    if b.text._text ~= "NO SEAL" or not b.beat._playing or not (b.glow and b.glow._shown) or not seen(bx) then Bad("with a target the plate is not the loud one on the box") end
    fire("PLAYER_REGEN_DISABLED") W.combat = true W.target = false pump(3)
    idle("a fight, nothing targeted")
    if not seen(b) or not b.beat._playing then Bad("in a fight the plate is not the loud one") end
    W.combat = false fire("PLAYER_REGEN_ENABLED") pump(3)
    O.commands.cuebox() pump(3)
    if idle("/owl cuebox (the box switched off)") then Bad("with the box switched off the plate stands") end
    O.commands.cuebox() pump(3)
    if not idle("/owl cuebox (on again)") then Bad("with the box on again it does not stand") end
    C_Secrets = nil
  end
end
local errs = 0 for _, m in ipairs(said) do if m:find("ERROR") or m:find("stopped") or m:find("turned off") then errs = errs + 1 S("  PROBLEM: " .. m) end end
S("problems: " .. (errs + extra))
return table.concat(out, "\n")
'''))
