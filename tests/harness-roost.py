# Nel's roost, the amethyst arch (build 250): the arch's own code and the row under her, cut from Owl.lua and run
# against made-up frames. Where the arch hangs from her frame, the scenery, the perch stone, the old box going
# clear and coming back, and coin and bag room on the arch's plate.
from lupa import lua51
lua = lua51.LuaRuntime(unpack_returned_tuples=True)
src = open('OwlHUD/Owl.lua', encoding='utf-8').read()
a = src.index('Owl.arch = { on = false'); b = src.index('local ticker = CreateFrame("Frame")\nticker:SetScript("OnUpdate", function(_, e)\n  if not perchFrame', a)
lua.globals().ARCH = src[a:b]
a = src.index('local function BuildStatus()'); b = src.index('-- ---------- the world dimmed behind the Roost', a)
lua.globals().STATUS = src[a:b]
a = src.index('  function P.Place()'); b = src.index('  function P.Frame()', a)
lua.globals().PANEL = src[a:b]
a = src.index('  function K.RoostArt()'); b = src.index('  -- (246) Royal Amethyst', a)
lua.globals().LOOK = src[a:b]
print(lua.execute(r'''
local out, said, oops = {}, {}, {}
local function S(s) out[#out + 1] = s end
local function obj(name)
  local o = { _name = name, _shown = true, _a = 1 }
  return setmetatable(o, { __index = function(t, k)
    if type(k) ~= "string" or k:sub(1, 1) == "_" then return nil end
    if k:sub(1, 3) ~= "Set" and k:sub(1, 3) ~= "Get" and k:sub(1, 2) ~= "Is" and k ~= "Show" and k ~= "Hide" and k ~= "ClearAllPoints" and k:sub(1, 6) ~= "Create" and k ~= "EnableMouse" then return nil end
    if k == "Show" then return function(s) s._shown = true end end
    if k == "Hide" then return function(s) s._shown = false end end
    if k == "IsShown" then return function(s) return s._shown end end
    if k == "SetAlpha" then return function(s, v) s._a = v end end
    if k == "SetTexture" then return function(s, v) s._tex = v end end
    if k == "SetText" then return function(s, v) s._text = v end end
    if k == "SetTextColor" then return function(s, r, g, b2) s._col = ("%.2f %.2f %.2f"):format(r, g, b2) end end
    if k == "SetVertexColor" then return function(s, r, g, b2) s._tint = ("%.2f %.2f %.2f"):format(r, g, b2) end end
    if k == "SetFont" then return function(s, file, size) s._font = size end end
    if k == "SetSize" then return function(s, w, h) s._w, s._h = w, h end end
    if k == "GetWidth" then return function(s) return s._w end end
    if k == "GetLeft" then return function(s) return s._left end end
    if k == "GetTop" then return function(s) return s._top end end
    if k == "SetScale" then return function(s, v) s._scale = v end end
    if k == "ClearAllPoints" then return function(s) s._pt = nil end end
    if k == "SetPoint" then return function(s, p, rel, rp, x, y) s._pt = p .. " of " .. tostring(type(rel) == "table" and rel._name or rel) .. " " .. tostring(rp) .. " " .. ("%.1f,%.1f"):format(x or 0, y or 0) end end
    if k == "CreateTexture" or k == "CreateFontString" then return function() return obj("piece") end end
    return function() end
  end })
end
function CreateFrame(kind, name) local f = obj(name) if name then _G[name] = f end MADE = (MADE or 0) + 1 return f end
UIParent = obj("UIParent")
function Num(v) return tonumber(v) end
function Plain(v) return v end
function Q(name, ...) local fn = rawget(_G, name) if type(fn) == "function" then return fn(...) end end
local THERE, WORN = false, true
Owl = { look = { LK = "am_", RoostArt = function() return THERE end }, PerchWorn = function() return WORN end, Oops = function(l, e) oops[#oops + 1] = l .. ": " .. tostring(e) end, moreSets = {} }
O = { commands = {}, Print = function(m) said[#said + 1] = m end }
OwlHUDDB = {}
local perch = obj("OwlHUDPerch") perch._w = 104
local B = { frame = obj("OwlHUDBox") }
local ArchWant, Arch, ArchOff = assert(loadstring("local B, perchFrame = ... " .. ARCH .. " return ArchWant, Arch, ArchOff"))(B, perch)
local AR = Owl.arch
-- the ticker's own last lines, as in the file
local function tick() if ArchWant() and Arch() then if not AR.on then AR.on = true B.frame:SetAlpha(0) end else ArchOff() end end
local function shape()
  local f = AR.f
  if not f then return "no arch made; box alpha " .. B.frame._a end
  return "arch shown " .. tostring(f._shown) .. " at " .. tostring(f._pt) .. " size " .. tostring(f._w) .. "  scenery " .. tostring(f.scene._tex) .. "  lamps " .. tostring(f.lamps[1]._pt) .. " | " .. tostring(f.lamps[2]._pt) .. " " .. tostring(f.lamps[1]._w) .. "x" .. tostring(f.lamps[1]._h)
    .. "  stone shown " .. tostring(f.slab._shown) .. " " .. tostring(f.slab._pt) .. "  box alpha " .. B.frame._a .. "  on=" .. tostring(AR.on)
end
tick() S("pictures not found (not restarted): " .. shape())
THERE = true tick() S("found: " .. shape())
WORN = false tick() S("she wears no perch of her own: stone shown " .. tostring(AR.f.slab._shown))
local made = MADE tick() tick() S("two more ticks: frames made since " .. (MADE - made) .. ", arch laid again: " .. tostring(AR.f._pt ~= nil))
perch._w = 86 tick() S("she is made smaller (86): arch " .. tostring(AR.f._w) .. " at " .. tostring(AR.f._pt))
O.commands.archscene() tick() S("next scenery: " .. tostring(AR.f.scene._tex) .. "  said: " .. said[#said])
O.commands.archscene() tick() O.commands.archscene() tick() S("twice more: " .. tostring(AR.f.scene._tex) .. " (" .. tostring(OwlHUDDB.roostScene) .. ")")
O.commands.archtoggle() tick() S("switched off: " .. shape() .. "  said: " .. said[#said])
O.commands.archtoggle() tick() S("on again: arch shown " .. tostring(AR.f._shown) .. " box alpha " .. B.frame._a)
ArchOff() S("the box is not wanted (she is hidden): arch shown " .. tostring(AR.f._shown) .. " box alpha " .. B.frame._a .. " on=" .. tostring(AR.on))
tick()
-- the row under her
local MONEY, FREE = 754321, 19
function GetMoney() return MONEY end
function GetGameTime() return 14, 5 end
function GetXPExhaustion() return 0 end
C_Container = { GetContainerNumSlots = function(bag) return 20 end, GetContainerNumFreeSlots = function(bag) return bag == 0 and FREE or 0 end }
local A = {}
local BuildStatus, Status = assert(loadstring("local A, perchFrame, pal, Want, MEDIA = ... " .. STATUS .. " return BuildStatus, Status"))(A, perch, nil, function() return true end, "media\\")
local function row()
  local f = A.status
  return "row at " .. tostring(f._pt) .. " " .. ("%.0fx%.0f"):format(f._w, f._h) .. "  coin " .. tostring(f.gem._tex) .. " tint " .. tostring(f.gem._tint) .. " '" .. tostring(f.coin._text) .. "' at " .. tostring(f.coin._pt) .. " colour " .. tostring(f.coin._col)
    .. "  bag " .. tostring(f.bag._tex) .. " tint " .. tostring(f.bag._tint) .. " '" .. tostring(f.count._text) .. "' colour " .. tostring(f.count._col) .. "  font " .. tostring(f.count._font) .. "  dial shown " .. tostring(f.dial._shown) .. " time shown " .. tostring(f.time._shown)
end
Status() S("row on the arch's plate: " .. row())
FREE, MONEY = 3, 12345678 Status() S("  three slots left, 1,234 gold: " .. row())
MONEY = 4321 Status() S("  43 silver: coin '" .. tostring(A.status.coin._text) .. "'  long: " .. tostring(A.coinLong))
O.commands.archtoggle() tick() Status() S("arch off, the old row: " .. row())
O.commands.archtoggle() tick() Status() S("arch on again: dial shown " .. tostring(A.status.dial._shown) .. "  coin " .. tostring(A.status.gem._tex))
-- (254) mounted (she is in the air): the counts stay on the arch's plate, and go with the old row as before
O.OwlFlying = function() return FLY end
FLY = true Status() S("(254) in the air, arch up: row shown " .. tostring(A.status._shown) .. " '" .. tostring(A.status.count._text) .. "'")
O.commands.archtoggle() tick() Status() S("  in the air, arch off: row shown " .. tostring(A.status._shown))
FLY = false Status() S("  landed, arch off: row shown " .. tostring(A.status._shown))
O.commands.archtoggle() tick() Status() S("  landed, arch on: row shown " .. tostring(A.status._shown) .. " dial shown " .. tostring(A.status.dial._shown))
-- (252) where the arch's stone stands, and the answer panel on top of it
AR.f._left, AR.f._top = 12.7, 666
local l, r, t, b = AR.Edges()
S(("the arch's stone on the screen: left %.1f right %.1f top %.1f foot %.1f (k %.3f)"):format(l, r, t, b, AR.k))
local P = { f = obj("OwlHUDAnswer") }
P.f.bg = obj("bg") P.f.edges = { obj("e1"), obj("e2") }
Owl.look.Piece = function(f, box, name, layer, sub) PIECES = (PIECES or 0) + 1 return { obj("p1"), obj("p2") } end
assert(loadstring("local P = ... " .. PANEL))(P)
local function panel() return "panel at " .. tostring(P.f._pt) .. "  its own ground alpha " .. tostring(P.f.bg._a) .. " line alpha " .. tostring(P.f.edges[1]._a) .. "  arch panel " .. (P.skin and ("shown " .. tostring(P.skin[1]._shown)) or "not made") .. "  made " .. tostring(PIECES) .. " time(s)" end
OwlHUDDB.aiPanelPos = { 0, 965 }
P.Place() S("answer panel, arch up, his old place saved: " .. panel())
P.Place() S("  placed again: " .. panel())
OwlHUDDB.aiPanelDock = false P.Place() S("  after he drags it: " .. panel())
OwlHUDDB.aiPanelDock = nil O.commands.archtoggle() tick() P.Place() S("  arch off: " .. panel())
O.commands.archtoggle() tick() P.Place() S("  arch on again: " .. panel())
OwlHUDDB.aiPanelSize = 1.5 P.Place() S("  at one and a half times the size: " .. tostring(P.f._pt) .. " scale " .. tostring(P.f._scale)) OwlHUDDB.aiPanelSize = nil
-- the look's own test for the pictures
local K = { Midnight = function() return MID end, art = { key = "am" } }
local found = 0
assert(loadstring("local K, Found = ... " .. LOOK))(K, function(set) found = found + 1 return set.sound == "art4" and set.seen == "artSeen4" and PLAYS end)
MID, PLAYS = true, false S("look: the pictures before a restart: " .. tostring(K.RoostArt()) .. "  asked again: " .. tostring(K.RoostArt()) .. " (the sound tried " .. found .. " time)")
K.roostArt = nil PLAYS = true S("  after a restart: " .. tostring(K.RoostArt()))
K.roostArt = nil K.art = { key = "mn" } S("  with Midnight: " .. tostring(K.RoostArt()))
K.roostArt = nil MID = false K.art = { key = "am" } S("  with the first set: " .. tostring(K.RoostArt()))
S("oops: " .. #oops .. (oops[1] and ("  " .. oops[1]) or ""))
return table.concat(out, "\n")
'''))
