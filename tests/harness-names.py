# Her nameplates (build 223). Reads the block from Owl.lua itself.
from lupa import lua51
src = open('/home/claude/owlhud/OwlHUD/Owl.lua', encoding='utf-8').read()
a = src.index('-- ---- her nameplates ----'); b = src.index('end)() end', a) + len('end)() end')
lua = lua51.LuaRuntime(unpack_returned_tuples=True)
lua.globals().BLOCK = src[a:b]
print(lua.execute(r'''
local errs, said, hooks, fight = {}, {}, {}, false
local KNOWN = { edges = 1, lvlDot = 1, lvlRing = 1, lvl = 1, questDot = 1, quest = 1, unit = 1, flat = 1, UnitFrame = 1, HealthBarsContainer = 1, healthBar = 1, namePlateUnitToken = 1, IsForbidden = 1 }
local function obj(name)
  local o = { _name = name, _shown = true }
  return setmetatable(o, { __index = function(t, k)
    if type(k) == "string" and (k:sub(1, 1) == "_" or KNOWN[k]) then return nil end
    if k == "Show" then return function(s) s._shown = true end end
    if k == "Hide" then return function(s) s._shown = false end end
    if k == "SetShown" then return function(s, v) s._shown = v and true or false end end
    if k == "IsShown" then return function(s) return s._shown end end
    if k == "SetText" then return function(s, v) s._text = v end end
    if k == "SetColorTexture" then return function(s, r, g, b2, a2) s._col = ("%.2f %.2f %.2f"):format(r, g, b2) end end
    if k == "SetHeight" then return function(s, v) s._h = v end end
    if k == "SetWidth" then return function(s, v) s._w = v end end
    if k == "GetFrameLevel" then return function() return 5 end end
    if k == "SetScript" then return function(s, n, fn) s["_" .. n] = fn end end
    if k == "CreateTexture" or k == "CreateFontString" then return function() return obj() end end
    return function() end
  end })
end
function CreateFrame(kind, name, parent) local f = obj(name) f._parent = parent return f end
function Plain(v) return v end
function InCombatLockdown() return fight end
local function plate(unit) local p = obj("NamePlate") rawset(p, "UnitFrame", obj()) rawset(p.UnitFrame, "HealthBarsContainer", obj()) rawset(p.UnitFrame.HealthBarsContainer, "healthBar", obj("bar")) rawset(p, "namePlateUnitToken", unit) return p end
plates = { nameplate1 = plate("nameplate1"), nameplate2 = plate("nameplate2"), nameplate3 = plate("nameplate3") }
units = { nameplate1 = { attack = true, level = 38, quest = "kill" }, nameplate2 = { attack = true, level = -1 }, nameplate3 = { attack = false, level = 60 } }
C_NamePlate = { GetNamePlateForUnit = function(u) return plates[u] end, GetNamePlates = function() return { plates.nameplate1, plates.nameplate2, plates.nameplate3 } end }
function UnitCanAttack(_, u) return units[u] and units[u].attack end
function UnitLevel(u) return units[u] and units[u].level end
function UnitIsUnit(u, v) return v == "target" and u == target end
function UnitThreatSituation(_, u) return units[u] and units[u].threat end
asked = 0
O = { commands = {}, Print = function(m) said[#said + 1] = m end, On = function(e, fn) hooks[e] = hooks[e] or {} table.insert(hooks[e], fn) end,
  Try = function(l, fn, ...) local ok, e = pcall(fn, ...) if not ok then errs[#errs + 1] = l .. ": " .. tostring(e) end end,
  QuestKind = function(u) asked = asked + 1 return units[u] and units[u].quest end }
Owl = { moreSets = {}, look = { LK = "lk_", Ready = function() return true end } }
OwlHUDDB = { tidy = true }
mods = { Nameplates = true }
MelloUI = { IsModuleEnabled = function(_, n) return mods[n] end, SetModuleEnabled = function(_, n, v) mods[n] = v end }
assert(loadstring(BLOCK))()
local N, out = Owl.names, {}
local function S(s) out[#out + 1] = s end
local function fire(ev, ...) for _, fn in ipairs(hooks[ev] or {}) do fn(...) end end
fire("PLAYER_LOGIN")
S("login: on=" .. tostring(OwlHUDDB.names.on) .. "  MelloUI's Nameplates=" .. tostring(mods.Nameplates) .. "  plates dressed " .. N.made)
local o1, o2 = N.over[plates.nameplate1], N.over[plates.nameplate2]
S("  quest mob: shown=" .. tostring(o1._shown) .. " level '" .. tostring(o1.lvl._text) .. "' quest disc=" .. tostring(o1.questDot._shown) .. " rim " .. tostring(o1.edges[1]._col) .. " thick " .. tostring(o1.edges[1]._h))
S("  a boss: level '" .. tostring(o2.lvl._text) .. "' quest disc=" .. tostring(o2.questDot._shown) .. "   a friend's plate dressed=" .. tostring(N.over[plates.nameplate3] ~= nil))
target = "nameplate2" units.nameplate2.threat = 3 fire("PLAYER_TARGET_CHANGED")
S("  targeted and on you: rim " .. tostring(o2.edges[1]._col) .. " thick " .. tostring(o2.edges[1]._h) .. "/" .. tostring(o2.edges[3]._w))
local before = asked
for i = 1, 10 do N.driver._OnUpdate(nil, 0.5) end
S("  five seconds of looking: the quest question asked " .. (asked - before) .. " more times")
fire("QUEST_LOG_UPDATE") fire("QUEST_LOG_UPDATE") units.nameplate1.quest = nil N.driver._OnUpdate(nil, 0.6)
S("  quest done: disc=" .. tostring(o1.questDot._shown))
fire("NAME_PLATE_UNIT_REMOVED", "nameplate1") S("  plate let go: shown=" .. tostring(o1._shown))
units.nameplate1 = { attack = true, level = 12 } fire("NAME_PLATE_UNIT_ADDED", "nameplate1") S("  handed to another: shown=" .. tostring(o1._shown) .. " level '" .. tostring(o1.lvl._text) .. "'")
do  -- (239, 240) the question put to the game about the target's plate
  local function nps() local n, first = 0, nil for _, m in ipairs(said) do if tostring(m):sub(1, 2) == "np" then n = n + 1 first = first or m end end return n, first end
  local n0 = nps()
  O.commands.npprobe("auto")
  units.target = { attack = true, level = 38 } plates.target = nil
  fire("PLAYER_TARGET_CHANGED") N.driver._OnUpdate(nil, 0.5) N.driver._OnUpdate(nil, 0.5)
  S("probe: targeted, no plate yet, one second on: lines " .. (nps() - n0))
  plates.target = plates.nameplate2 N.driver._OnUpdate(nil, 0.1)
  local n1 = nps() S("  its plate arrives: lines " .. (n1 - n0) .. "  kept " .. tostring(#OwlHUDDB.names.probe) .. "  last: " .. tostring(said[#said]):sub(1, 60))
  for i = 1, 4 do N.driver._OnUpdate(nil, 0.5) end S("  no second saying for the same target: lines " .. (nps() - n1))
  plates.target = plates.nameplate1 fire("PLAYER_TARGET_CHANGED") for i = 1, 4 do N.driver._OnUpdate(nil, 0.5) end
  local n2 = nps() S("  the next target (asked for once only): lines " .. (n2 - n1))
  O.commands.npprobe("auto") plates.target = nil fire("PLAYER_TARGET_CHANGED") for i = 1, 10 do N.driver._OnUpdate(nil, 0.5) end
  S("  asked again, a target that never gets a plate, five seconds: lines " .. (nps() - n2) .. "  says: " .. tostring(said[#said - 1]):sub(1, 70))
  S("  her pieces laid for a target / another: " .. tostring(rawget(o2, "laid")) .. " / " .. tostring(rawget(o1, "laid")) .. "   said of herself: " .. tostring((function() for _, m in ipairs(said) do if tostring(m):sub(1, 3) == "np2" then return m:sub(1, 60) end end end)()))
  units.target, plates.target = nil, nil
end
fight = true O.commands.namestoggle() S("toggle in a fight: on=" .. tostring(OwlHUDDB.names.on)) fight = false
O.commands.namestoggle() S("off: MelloUI's Nameplates=" .. tostring(mods.Nameplates) .. "  hers shown=" .. tostring(o1._shown) .. "/" .. tostring(o2._shown))
S("errors: " .. #errs .. (errs[1] and ("  " .. errs[1]) or ""))
return table.concat(out, "\n")
'''))
