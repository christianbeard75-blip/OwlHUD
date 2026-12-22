# Her party plates (build 218). Reads the block from Owl.lua itself.
from lupa import lua51
src = open('/home/claude/owlhud/OwlHUD/Owl.lua', encoding='utf-8').read()
a = src.index('-- ---- her party plates ----'); b = src.index('end)() end', a) + len('end)() end')
lua = lua51.LuaRuntime(unpack_returned_tuples=True)
lua.globals().BLOCK = src[a:b]
print(lua.execute(r'''
local errs, said, hooks, fight = {}, {}, {}, false
local KNOWN = { dressed = 1, watched = 1, unit = 1, plate = 1, edges = 1, disc = 1, port = 1, ring = 1, lvlDot = 1, lvlRing = 1, lvl = 1, name = 1, hp = 1, mp = 1, text = 1, bg = 1 }
local function obj(name, kind)
  local o = { _name = name, _a = 1, _shown = false, _attr = {}, _kind = kind }
  return setmetatable(o, { __index = function(t, k)
    if type(k) == "string" and (k:sub(1, 1) == "_" or KNOWN[k]) then return nil end
    if k == "SetAlpha" then return function(s, v) s._a = v end end
    if k == "Show" then return function(s) s._shown = true end end
    if k == "Hide" then return function(s) s._shown = false end end
    if k == "IsShown" then return function(s) return s._shown end end
    if k == "SetText" then return function(s, v) s._text = v end end
    if k == "SetFormattedText" then return function(s, fmt, v) s._text = fmt:format(v) end end
    if k == "SetTextColor" then return function(s, r, g, b2) s._col = ("%.2f %.2f %.2f"):format(r, g, b2) end end
    if k == "SetAttribute" then return function(s, n, v) s._attr[n] = v end end
    if k == "SetPoint" then return function(s, p, rel, rp, x, y) if rel == UIParent then s._at = p .. " " .. x .. " " .. y end end end
    if k == "SetMinMaxValues" then return function(s, lo, hi) s._max = hi end end
    if k == "SetValue" then return function(s, v) s._val = v end end
    if k == "SetStatusBarColor" then return function(s, r, g, b2) s._bar = ("%.2f %.2f %.2f"):format(r, g, b2) end end
    if k == "SetScript" then return function(s, n, fn) s["_" .. n] = fn end end
    if k == "CreateTexture" or k == "CreateFontString" or k == "CreateMaskTexture" then return function() return obj() end end
    return function() end
  end })
end
made = {}
function CreateFrame(kind, name, parent, template) local f = obj(name, kind) f._template = template if name then _G[name] = f made[#made + 1] = name .. ":" .. tostring(template) end return f end
UIParent = obj("UIParent")
PartyFrame = obj("PartyFrame") PartyFrame._shown = true
function Plain(v) return v end
function InCombatLockdown() return fight end
units = { party1 = { name = "Paul", class = "DRUID", level = 60, hp = 800, max = 1000, power = 300, pmax = 600, near = true, on = true } }
function UnitExists(u) return units[u] ~= nil end
function UnitName(u) return units[u] and units[u].name end
function UnitClass(u) return "x", units[u] and units[u].class end
function UnitLevel(u) return units[u] and units[u].level end
function UnitHealth(u) return units[u] and units[u].hp end
function UnitGroupRolesAssigned(u) return u == "party1" and "TANK" or "NONE" end
function UnitHealthMax(u) return units[u] and units[u].max end
function UnitPower(u) return units[u] and units[u].power end
function UnitPowerMax(u) return units[u] and units[u].pmax end
function UnitPowerType(u) return 0 end
function UnitIsConnected(u) return units[u] and units[u].on end
function UnitIsDeadOrGhost(u) return units[u] and units[u].dead or false end
function UnitInRange(u) return units[u] and units[u].near end
RAID_CLASS_COLORS = { DRUID = { r = 1, g = 0.49, b = 0.04 } }
watched, driven = {}, {}
function RegisterUnitWatch(f) watched[f._name] = true if units[f.unit] then f._shown = true end end
function UnregisterUnitWatch(f) watched[f._name] = nil end
function RegisterStateDriver(f, what, v) driven[f._name] = v end
function UnregisterStateDriver(f, what) driven[f._name] = nil end
mods = { GroupFrames = true }
MelloUI = { IsModuleEnabled = function(_, n) return mods[n] end, SetModuleEnabled = function(_, n, v) mods[n] = v end }
O = { commands = {}, Print = function(m) said[#said + 1] = m end, On = function(e, fn) hooks[e] = hooks[e] or {} table.insert(hooks[e], fn) end,
  Try = function(l, fn, ...) local ok, e = pcall(fn, ...) if not ok then errs[#errs + 1] = l .. ": " .. tostring(e) end end }
Owl = { moreSets = {}, look = { LK = "lk_", Ready = function() return true end } }
OwlHUDDB = { tidy = true }
assert(loadstring(BLOCK))()
local P, out = Owl.party, {}
local function S(s) out[#out + 1] = s end
fight = true
for _, fn in ipairs(hooks.PLAYER_LOGIN) do fn() end
S("login in a fight: on=" .. tostring(OwlHUDDB.party.on) .. " plates " .. #P.list .. " pending=" .. tostring(P.pending) .. "  side bars fight-only=" .. tostring(OwlHUDDB.sidesFight))
fight = false
for _, fn in ipairs(hooks.PLAYER_REGEN_ENABLED) do fn() end
S("after it: plates " .. #P.list .. "  made: " .. made[1] .. " ... " .. made[4])
local f = OwlHUDParty1
S("  plate 1 at " .. tostring(f._at) .. "  plate 3 at " .. tostring(OwlHUDParty3._at) .. "  unit=" .. tostring(f._attr.unit) .. " left click=" .. tostring(f._attr["*type1"]) .. " right click=" .. tostring(f._attr["*type2"]))
S("  watched by the game: " .. tostring(watched.OwlHUDParty1) .. "/" .. tostring(watched.OwlHUDParty4) .. "  shown 1=" .. tostring(f._shown) .. " 2=" .. tostring(OwlHUDParty2._shown))
S("  MelloUI's group frames on=" .. tostring(mods.GroupFrames) .. "  the game's party frame driven: " .. tostring(driven.PartyFrame))
SHIELDS = "shields with the party as it first stood: plate 1 (a tank) " .. tostring(rawget(OwlHUDParty1, "roleFile")) .. " level shown " .. tostring(f.lvl._shown) .. ", plate 2 (part unknown) " .. tostring(rawget(OwlHUDParty2, "roleFile")) .. " level shown " .. tostring(OwlHUDParty2.lvl._shown)
S("  name '" .. tostring(f.name._text) .. "' colour " .. tostring(f.name._col) .. "  level " .. tostring(f.lvl._text))
P.driver._OnUpdate(nil, 0.2)
S("  health bar " .. tostring(f.hp._val) .. "/" .. tostring(f.hp._max) .. " '" .. tostring(f.hp.text._text) .. "'  power " .. tostring(f.mp._val) .. "/" .. tostring(f.mp._max) .. "  alpha " .. f._a)
units.party1.near = false P.driver._OnUpdate(nil, 0.2) S("  too far: alpha " .. f._a)
units.party1.near = true units.party1.dead = true P.driver._OnUpdate(nil, 0.2) S("  dead: '" .. tostring(f.hp.text._text) .. "' bar " .. tostring(f.hp._bar))
units.party1.dead = false units.party1.on = false P.driver._OnUpdate(nil, 0.2) S("  offline: '" .. tostring(f.hp.text._text) .. "'")
units.party1 = nil units.player = { name = "Owlishi", class = "DRUID", level = 44, hp = 500, max = 1000, power = 1, pmax = 2, near = true, on = true }
O.commands.partysample()
S("sample: plate 1 unit=" .. tostring(OwlHUDParty1._attr.unit) .. " name '" .. tostring(OwlHUDParty1.name._text) .. "'  plate 4 unit=" .. tostring(OwlHUDParty4._attr.unit))
O.commands.partysample()
S("sample away: plate 1 unit=" .. tostring(OwlHUDParty1._attr.unit))
fight = true O.commands.partytoggle() S("toggle in a fight: on=" .. tostring(OwlHUDDB.party.on)) fight = false
O.commands.partytoggle()
S("off: watched=" .. tostring(watched.OwlHUDParty1) .. " shown=" .. tostring(f._shown) .. "  MelloUI's on=" .. tostring(mods.GroupFrames) .. "  the game's driven: " .. tostring(driven.PartyFrame))
S("low marks made: " .. tostring(LOWS) .. "  kept (calls): " .. tostring(LOWCALLS) .. "  last for: " .. tostring(LOWUNIT) .. "  " .. tostring(SHIELDS))
S("midnight art: " .. tostring(Owl.look.mn == true) .. "   plate picture on plate 1: " .. tostring(rawget(OwlHUDParty1, "art") ~= nil) .. "  on plate 4: " .. tostring(rawget(OwlHUDParty4, "art") ~= nil))
S("errors: " .. #errs .. (errs[1] and ("  " .. errs[1]) or ""))
return table.concat(out, "\n")
'''))
