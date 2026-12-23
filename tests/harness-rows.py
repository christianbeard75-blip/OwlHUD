# Her buff rows drawn by the game (build 191): the containers are made and set up, each button is dressed, the other
# interface's row is switched off only once hers exist, and a game that refuses the container changes nothing.
# Reads /tmp/rows_block.lua (cut from Owl.lua with sed).
from lupa import lua51
lua = lua51.LuaRuntime(unpack_returned_tuples=True)
lua.globals().BLOCK = open('/tmp/rows_block.lua', encoding='utf-8').read()
print(lua.execute(r'''
local T, fight, refuse, errors, said, log = 1000, false, false, {}, {}, {}
local made = {}
local function obj(name)
  local o = { _scripts = {}, _shown = true, _name = name, _calls = {} }
  return setmetatable(o, { __index = function(t, k)
    if k == "SetScript" then return function(self, n, fn) self._scripts[n] = fn end end
    if k == "SetShown" then return function(self, v) self._shown = v and true or false end end
    if k == "SetPoint" then return function(self, ...) self._point = { ... } end end
    if k == "SetEnabled" then return function(self, v) self._enabled = v end end
    if k == "SetScale" then return function(self, v) self._scale = v end end
    if k == "SetFrameStrata" then return function(self, v) self._strata = v end end
    if k == "SetAuraGroupEnabled" then return function(self, key, v) ALLON = (ALLON or "") .. " " .. key .. "=" .. tostring(v) end end
    if k == "AddAuraGroup" then return function(self, key, filter, o) local g = rawget(self, "_groups") or {} rawset(self, "_groups", g) g[#g + 1] = { key = key, filter = filter, o = o } end end
    if k == "CreateTexture" or k == "CreateFontString" or k == "CreateMaskTexture" then return function() return obj() end end
    if k == "GetFrameLevel" then return function() return 3 end end
    return function(self, ...) t._calls[k] = (t._calls[k] or 0) + 1 end
  end })
end
function CreateFrame(kind, name, parent, template)
  if kind == "AuraContainer" and refuse then error("Unknown frame type: AuraContainer") end
  local f = obj(name) f._kind = kind made[#made + 1] = f if name then _G[name] = f end return f
end
UIParent = obj("UIParent")
OwlHUDTargetPlate = obj("plate")
AnchorUtil = { FlowLayoutAxis = { Horizontal = 1 } }
AuraContainerSortMethod = { Default = 0 } AuraContainerSortDirection = { Normal = 0 }
function GetTime() return T end
function Now() return T end
function InCombatLockdown() return fight end
function UnitExists() return false end
function Plain(v) return v end
O = { Print = function(m) said[#said + 1] = m end, commands = {}, unlockHooks = {}, On = function() end,
  Try = function(label, fn, ...) local ok, err = pcall(fn, ...) if not ok then errors[#errors + 1] = label .. ": " .. tostring(err) end return ok end }
OwlHUDDB = { frames = { takeover = true } }
Owl = { moreSets = {}, look = { LK = "lk_", Ready = function() return true end, Tex = function(p, file) local t = p:CreateTexture() TEX = (TEX or "") .. " " .. file return t end, Tint = function() end },
  auras = { GameRows = function(hide) log[#log + 1] = "game bars " .. (hide and "away" or "back") end } }
MelloUI = { NotifySettingChanged = function(self, m, k, v) log[#log + 1] = "their " .. m .. "." .. k .. "=" .. tostring(v) end }
assert(loadstring(BLOCK))()
local R = Owl.rows
local out = {}
local function P(s) out[#out + 1] = s end
local function flush(t) P(t .. "  | " .. table.concat(log, ", ")) log = {} end
refuse = true O.commands.rows("on") flush("the game refuses the container") refuse = false
P("   on=" .. tostring(OwlHUDDB.rows.on) .. "  said: " .. said[#said])
fight = true O.commands.rows("on") fight = false
P("in a fight: " .. said[#said])
O.commands.rowstoggle() flush("ON")
P("   said: " .. said[#said] .. "  err=" .. tostring(R.stats.err) .. " on=" .. tostring(OwlHUDDB.rows.on))
for _, key in ipairs({ "buffs", "debuffs", "target" }) do
  local c = R.made[key]
  if not c then error("not made: " .. key .. "  err=" .. tostring(R.stats.err) .. "  said=" .. tostring(said[#said]) .. " on=" .. tostring(OwlHUDDB.rows.on)) end
  local g = {}
  for _, x in ipairs(c._groups) do g[#g + 1] = x.key .. "(" .. x.filter .. ", " .. x.o.maxFrameCount .. ")" end
  P(("   %-8s shown=%s enabled=%s at %s %s,%s  groups: %s"):format(key, tostring(c._shown), tostring(c._enabled), tostring(c._point[1]), tostring(c._point[4]), tostring(c._point[5]), table.concat(g, " ")))
end
-- the game asks for buttons: each is dressed
local dressed = 0
for _, key in ipairs({ "buffs", "debuffs", "target" }) do
  for _, x in ipairs(R.made[key]._groups) do local b = obj("button") x.o.initializeFrame(b) dressed = dressed + 1
    if key == "buffs" then P("   a buff button: SetIcon " .. tostring(b._calls.SetIcon) .. ", SetDurationCooldown " .. tostring(b._calls.SetDurationCooldown) .. ", SetDurationText " .. tostring(b._calls.SetDurationText) .. ", SetHideTooltipInCombat " .. tostring(b._calls.SetHideTooltipInCombat)) end
  end
end
P("   buttons dressed " .. dressed .. ", would not dress: " .. tostring(R.stats.initErr) .. "   under the target plate: " .. tostring(R.targetOn))
OwlHUDDB.frames.takeover = false R.Apply()
P("her plates handed back: target row shown=" .. tostring(R.made.target._shown) .. " targetOn=" .. tostring(R.targetOn)) log = {}
O.commands.rows("off") flush("OFF")
P("   buffs shown=" .. tostring(R.made.buffs._shown) .. " enabled=" .. tostring(R.made.buffs._enabled))
-- drag handles: shown while unlocked, a drop lays the row from there
O.commands.rows("on") O.unlocked = true for _, fn in ipairs(O.unlockHooks) do fn(true) end
local h = OwlHUDRowHandlebuffs
P("unlocked: buffs handle shown=" .. tostring(rawget(h, "_shown")) .. " at " .. tostring(h._point[1]) .. " " .. tostring(h._point[4]) .. "," .. tostring(h._point[5]))
rawset(h, "GetLeft", function() return 900 end) rawset(h, "GetBottom", function() return 300 end)
h._scripts.OnDragStop(h)
P("dropped at 900,300: row at " .. tostring(R.made.buffs._point[1]) .. "/" .. tostring(R.made.buffs._point[3]) .. " " .. tostring(R.made.buffs._point[4]) .. "," .. tostring(R.made.buffs._point[5]))
O.commands.rows("reset")
P("reset: row at " .. tostring(R.made.buffs._point[3]) .. " " .. tostring(R.made.buffs._point[4]) .. "," .. tostring(R.made.buffs._point[5]))
O.unlocked = false for _, fn in ipairs(O.unlockHooks) do fn(false) end
P("locked: handle shown=" .. tostring(rawget(h, "_shown")))
O.commands.rows("")
P("chat: " .. said[#said]:sub(1, 260))
P("errors: " .. #errors .. (errors[1] and ("  " .. errors[1]) or ""))
-- (264) the badge in the box round the cooldowns
do
  local function box() local c = rawget(_G, "OwlHUDRowboxcure") if not c then return "not made" end
    local pt = c._point or {}
    return ("%s, enabled %s, at %s of %s %s %s,%s, scale %s, layer %s, groups %d"):format(c._shown and "shown" or "hidden", tostring(c._enabled), tostring(pt[1]), tostring(pt[2] and pt[2]._name), tostring(pt[3]), tostring(pt[4]), tostring(pt[5]), tostring(c._scale), tostring(c._strata), #(rawget(c, "_groups") or {})) end
  ALLON = nil P("(264) no box yet: " .. tostring(R.BoxCure()) .. "  " .. box())
  local spot = true
  Owl.cluster = { CureSpot = function() if spot then return 1573, 884, 0.65 end return nil end }
  ALLON = nil P("  the box has a place for it: " .. tostring(R.BoxCure()) .. "  " .. box() .. "  |" .. tostring(ALLON))
  local c = OwlHUDRowboxcure
  local g = rawget(c, "_groups")[1]
  TEX = nil local button = obj("button") g.o.initializeFrame(button)
  P("  its button dressed with:" .. tostring(TEX) .. "  (would not dress: " .. tostring(R.stats.initErr) .. ")")
  fight = true spot = false ALLON = nil P("  the place goes in a fight: " .. tostring(R.BoxCure()) .. "  " .. box() .. "  waiting for the end: " .. tostring(R.pending) .. "  |" .. tostring(ALLON))
  fight = false ALLON = nil P("  the fight over: " .. tostring(R.BoxCure()) .. "  " .. box() .. "  |" .. tostring(ALLON))
  spot = true ALLON = nil R.Apply() P("  the place back, the rows laid again: " .. box() .. "  |" .. tostring(ALLON))
  spot = false R.Apply() Owl.cluster = nil
end
ALLON = nil OwlHUDDB.rows.all = nil R.Apply() P("(253) the row of every debuff, nothing chosen: " .. tostring(ALLON))
ALLON = nil O.commands.rowsall() P("  the Settings line clicked once: " .. tostring(ALLON) .. " saved " .. tostring(OwlHUDDB.rows.all))
ALLON = nil O.commands.rowsall() P("  and again: " .. tostring(ALLON) .. " saved " .. tostring(OwlHUDDB.rows.all))
return table.concat(out, "\n")
'''))
