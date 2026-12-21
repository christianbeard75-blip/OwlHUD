# Her minimap and quest plate (build 204). Reads the block from Owl.lua itself.
from lupa import lua51
src = open('/home/claude/owlhud/OwlHUD/Owl.lua', encoding='utf-8').read()
a = src.index('-- ---- her minimap and her quest plate ----'); b = src.index('end)() end', a) + len('end)() end')
lua = lua51.LuaRuntime(unpack_returned_tuples=True)
lua.globals().BLOCK = src[a:b]
print(lua.execute(r'''
local errs, said, hooks, fight, mouse = {}, {}, {}, false, false
local function obj(name)
  local o = { _name = name, _a = 1, _shown = true }
  return setmetatable(o, { __index = function(t, k)
    if type(k) == "string" and (k:sub(1, 3) == "owl" or k:sub(1, 1) == "_") then return nil end
    if k == "SetAlpha" then return function(s, v) s._a = v end end
    if k == "SetShown" then return function(s, v) s._shown = v and true or false end end
    if k == "IsShown" then return function(s) return s._shown end end
    if k == "SetSize" then return function(s, w, h) s._w, s._h = w, h end end
    if k == "SetText" then return function(s, v) s._text = v end end
    if k == "GetText" then return function(s) return s._text end end
    if k == "GetRegions" then return function(s) return unpack(s._regions or {}) end end
    if k == "SetScript" then return function(s, n, fn) s["_" .. n] = fn end end
    if k == "GetParent" then return function() return MinimapCluster end end
    if k == "GetFrameStrata" then return function() return "LOW" end end
    if k == "GetFrameLevel" then return function() return 4 end end
    if k == "GetWidth" then return function(s) return s._w or 198 end end
    if k == "GetRight" then return function(s) return s._right or 1433 end end
    if k == "GetEffectiveScale" then return function() return 1 end end
    if k == "GetName" then return function(s) return s._name end end
    if k == "GetObjectType" then return function(s) return s._kind or "Frame" end end
    if k == "GetChildren" then return function(s) return unpack(s._kids or {}) end end
    if k == "SetPoint" then return function(s, p, _, _, x, y) s._pt = p .. " " .. tostring(x) .. " " .. tostring(y) end end
    if k == "IsMouseOver" then return function() return mouse end end
    if k == "SetMaskTexture" then return function(s, v) s._mask = v end end
    if k == "CreateTexture" or k == "CreateFontString" then return function() return obj() end end
    return function() end
  end })
end
function CreateFrame(kind, name) local f = obj(name) if name then _G[name] = f end return f end
UIParent = obj("UIParent")
MinimapCluster = obj("MinimapCluster") MinimapCluster.BorderTop = obj() MinimapCluster.ZoneTextButton = obj() MinimapCluster.Tracking = obj()
Minimap = obj("Minimap") Minimap._kids = { obj("LibDBIcon10_Questie"), obj("MinimapBackdrop"), obj("MelloUIServicesButton"), obj("QuestieFrame12"), obj("SomeZoom") }
Minimap._kids[3]._kind, Minimap._kids[3]._w = "Button", 31
Minimap._kids[4]._kind, Minimap._kids[4]._w = "Button", 30
Minimap._kids[5]._kind, Minimap._kids[5]._w = "Button", 17 AddonCompartmentFrame = obj() UIParent._right = 1433
unpack = unpack or table.unpack
MinimapCompassTexture = obj() TimeManagerClockButton = obj() GameTimeFrame = obj() Questie_BaseFrame = obj("Questie_BaseFrame") Questie_BaseFrame._right = 1436
function Plain(v) return v end
function hooksecurefunc(tb, name, fn) local orig = tb[name] rawset(tb, name, function(...) orig(...) fn(...) end) end
Questie_HeaderFrame = obj("Questie_HeaderFrame")
local title = obj() title._kind = "FontString" title._text = "|cffffd100Questie Tracker: 30/40|r"
Questie_HeaderFrame._regions = { obj(), title }
_G["linePool.expandQuest1"] = obj() _G["linePool.questFocus1"] = obj()
function InCombatLockdown() return fight end
function GetMinimapZoneText() return "Camp Kosh" end
O = { commands = {}, Print = function(m) said[#said + 1] = m end, On = function(e, fn) hooks[e] = hooks[e] or {} table.insert(hooks[e], fn) end,
  Try = function(l, fn, ...) local ok, e = pcall(fn, ...) if not ok then errs[#errs + 1] = l .. ": " .. tostring(e) end end }
Owl = { moreSets = {}, look = { LK = "lk_" } }
OwlHUDDB = { tidy = true }
mods = { MinimapPanel = true, Services = false, QuestTracker = true }
MelloUI = { IsModuleEnabled = function(_, n) return mods[n] end, SetModuleEnabled = function(_, n, v) mods[n] = v end }
assert(loadstring(BLOCK))()
local M, out = Owl.map, {}
local function P(s) out[#out + 1] = s end
local function st() return ("panel=%s services=%s tracker=%s"):format(tostring(mods.MinimapPanel), tostring(mods.Services), tostring(mods.QuestTracker)) end
M.Tick() P("before login: made=" .. tostring(M.back ~= nil) .. "  compass alpha " .. MinimapCompassTexture._a)
for _, fn in ipairs(hooks.PLAYER_LOGIN) do fn() end
P("login: on=" .. tostring(OwlHUDDB.map.on) .. "  " .. st() .. "  took: " .. (OwlHUDDB.map.took.MinimapPanel and "panel " or "") .. (OwlHUDDB.map.took.Services and "services " or "") .. (OwlHUDDB.map.took.QuestTracker and "tracker" or ""))
M.Tick()
P(("dressed: ring %.0f  rim %.0f  plate %.0f x %d  zone '%s'"):format(M.ring._w, M.back._w, M.plate._w, M.plate._h, tostring(M.plate.zone._text)))
P("  services button " .. Minimap._kids[3]._a .. "  a Questie pin " .. Minimap._kids[4]._a .. "  a small button " .. Minimap._kids[5]._a)
P("  addon button " .. Minimap._kids[1]._a .. "  the game's backdrop " .. Minimap._kids[2]._a .. "  drawer " .. AddonCompartmentFrame._a .. "  quest plate corner: " .. tostring(Questie_BaseFrame.owlPlate._pt))
P(("  game's: compass %s border %s zone %s clock %s  tracking %s calendar %s  mask %s"):format(MinimapCompassTexture._a, MinimapCluster.BorderTop._a, MinimapCluster.ZoneTextButton._a, TimeManagerClockButton._a, MinimapCluster.Tracking._a, GameTimeFrame._a, tostring(Minimap._mask)))
mouse = true M.Tick() P("  mouse over the map: tracking " .. MinimapCluster.Tracking._a .. " calendar " .. GameTimeFrame._a .. " compass " .. MinimapCompassTexture._a) mouse = false
P("  quest plate made=" .. tostring(Questie_BaseFrame.owlPlate ~= nil) .. " shown=" .. tostring(Questie_BaseFrame.owlShown))
for i = 1, 12 do M.Tick() end
P("  title: " .. tostring(title._text) .. "   minus button " .. _G["linePool.expandQuest1"]._a)
title:SetText("|cffffd100Questie Tracker: 31/40|r")
P("  Questie writes it again: " .. tostring(title._text))
fight = true O.commands.maptoggle() P("toggle in a fight: on=" .. tostring(OwlHUDDB.map.on) .. "  " .. st()) fight = false
O.commands.maptoggle() M.Tick()
for i = 1, 12 do M.Tick() end
P("  off, title: " .. tostring(title._text) .. "   minus button " .. _G["linePool.expandQuest1"]._a)
P("off: " .. st() .. "  took=" .. tostring(OwlHUDDB.map.took) .. "  hers shown=" .. tostring(M.ring._shown) .. "  compass " .. MinimapCompassTexture._a .. "  quest plate shown=" .. tostring(Questie_BaseFrame.owlShown))
O.commands.maptoggle() M.Tick()
P("on again: " .. st() .. "  hers shown=" .. tostring(M.ring._shown))
MelloUI = nil OwlHUDDB.map = { on = true } M.Tick()
P("no MelloUI at all: hers shown=" .. tostring(M.ring._shown) .. "  quest plate shown=" .. tostring(Questie_BaseFrame.owlShown))
P("midnight art: " .. tostring(Owl.look.mn == true) .. "   ornate ring: " .. tostring(M.art == true) .. "  ring " .. tostring(M.ring._w) .. " wide for a map of " .. tostring(M.w) .. "  N on it: " .. tostring(rawget(M.ring, "north") ~= nil and rawget(M.ring, "north")._text) .. "  boxes in Midnight's colours: " .. tostring(rawget(_G, "BORDERS") or 0))
P("errors: " .. #errs .. (errs[1] and ("  " .. errs[1]) or ""))
return table.concat(out, "\n")
'''))
