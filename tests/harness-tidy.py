# The tidy screen (build 182): takeover of the buff row, the tidy switch on and off, the compass's place.
# Reads /tmp/auras_block.lua, /tmp/compass_block.lua, /tmp/tidy_block.lua (cut from Owl.lua with sed, as the others).
from lupa import lua51
lua = lua51.LuaRuntime(unpack_returned_tuples=True)
g = lua.globals()
for n in ('auras', 'compass', 'tidy'):
    g[n.upper()] = open('/tmp/%s_block.lua' % n, encoding='utf-8').read()
print(lua.execute(r'''
local T, fight = 1000, false
local errors, said, log = {}, {}, {}
local function obj(name)
  local o = { _scripts = {}, _shown = true, _name = name }
  return setmetatable(o, { __index = function(t, k)
    if k == "SetScript" then return function(self, n, fn) self._scripts[n] = fn end end
    if k == "Show" then return function(self) self._shown = true end end
    if k == "Hide" then return function(self) self._shown = false end end
    if k == "IsShown" then return function(self) return self._shown end end
    if k == "CreateTexture" or k == "CreateFontString" or k == "CreateMaskTexture" then return function() return obj() end end
    if k == "GetCenter" then return function() return 10, 10 end end
    if k == "SetPoint" then return function(self, ...) self._point = { ... } end end
    if k == "GetEffectiveScale" then return function() return 1 end end
    return function() end
  end })
end
function CreateFrame(kind, name) local f = obj(name) if name then _G[name] = f end return f end
UIParent = obj("UIParent")
rawset(UIParent, "GetWidth", function() return 2800 end) rawset(UIParent, "GetHeight", function() return 1200 end)
BuffFrame, DebuffFrame = obj("BuffFrame"), obj("DebuffFrame")
function RegisterStateDriver(f, what, how) log[#log + 1] = f._name .. ":" .. how end
function UnregisterStateDriver(f) log[#log + 1] = f._name .. ":free" end
function InCombatLockdown() return fight end
function GetTime() return T end
function GetCursorPosition() return 5, 5 end
function UnitClass() return "Paladin", "PALADIN" end
function issecretvalue() return false end
function Plain(v) return v end
function Num(v) return tonumber(v) end
MEDIA = "m\\"
local logins = {}
O = { Print = function(m) said[#said + 1] = m end, commands = {}, unlocked = false, unlockHooks = {}, On = function(e, fn) if e == "PLAYER_LOGIN" then logins[#logins + 1] = fn end end,
  Try = function(label, fn, ...) local ok, err = pcall(fn, ...) if not ok then errors[#errors + 1] = label .. ": " .. tostring(err) end return ok end }
OwlHUDDB = { heartsPos = { "TOPRIGHT", "TOPRIGHT", -700, -20 }, compass = { pos = { 2500, 40 } } }
Owl = { moreSets = {}, look = { LK = "lk_", Ready = function() return true end } }
C_UnitAuras = {}
OwlHUDHearts = obj("OwlHUDHearts")
-- the other interface: its switch, and its player frame in the top middle of the screen
local their = true
MelloUI = { NotifySettingChanged = function(self, mod, key, v) their = v log[#log + 1] = "mello " .. mod .. "." .. key .. "=" .. tostring(v) end }
local pf = obj("MelloUIPlayerFrame")
rawset(pf, "GetLeft", function() return 1230 end) rawset(pf, "GetRight", function() return 1570 end)
rawset(pf, "GetTop", function() return 1194 end) rawset(pf, "GetBottom", function() return 1090 end)
MelloUI_API = { UnitFrame = function(u) return u == "player" and pf or nil end, RegisterCallback = function() end }
for _, b in ipairs({ AURAS, COMPASS, TIDY }) do local f, e = loadstring(b) assert(f, e) f() end
local out = {}
local function P(s) out[#out + 1] = s end
local function pt(f) local p = f._point return p and (tostring(p[1]) .. " " .. tostring(p[4]) .. "," .. string.format("%.0f", p[5] or 0)) or "-" end
local function flush(title) P(title .. "  | " .. table.concat(log, "  ")) log = {} end
P("compass with their frame up top: " .. string.format("%.0f", Owl.compass.Top()) .. " down   (free top: 14)")
pf._shown = false P("compass once that frame is gone:  " .. string.format("%.0f", Owl.compass.Top()) .. " down") pf._shown = true
O.commands.tidy("")
flush("tidy ON ")
P("   hearts=" .. tostring(OwlHUDDB.hearts) .. " dial=" .. tostring(OwlHUDDB.dial) .. " worldTips=" .. tostring(OwlHUDDB.worldTips) .. " takeover=" .. tostring(OwlHUDDB.auras.takeover)
  .. "  level line at " .. pt(OwlHUDHearts) .. "  compass at " .. pt(OwlHUDCompass) .. "  buffs at " .. pt(OwlHUDBuffs) .. "  their row on=" .. tostring(their))
P("   compass: when=" .. tostring(OwlHUDDB.compass.when) .. " size=" .. tostring(OwlHUDDB.compass.scale) .. " step=" .. tostring(OwlHUDDB.tidyStep))
OwlHUDDB.compass.when, OwlHUDDB.compass.scale, OwlHUDDB.tidyStep = nil, nil, nil   -- as his screen is tonight: tidy from build 182
for _, fn in ipairs(logins) do fn() end
P("   after the next load: when=" .. tostring(OwlHUDDB.compass.when) .. " size=" .. tostring(OwlHUDDB.compass.scale) .. " step=" .. tostring(OwlHUDDB.tidyStep))
fight = true O.commands.tidy("") flush("tidy in a fight (refused)") fight = false
P("   still tidy=" .. tostring(OwlHUDDB.tidy))
fight = true O.commands.auras("off") fight = false
P("   auras off in a fight: on=" .. tostring(OwlHUDDB.auras.on) .. " takeover=" .. tostring(OwlHUDDB.auras.takeover))
O.commands.auras("off") flush("auras off, out of a fight")
P("   on=" .. tostring(OwlHUDDB.auras.on) .. " takeover=" .. tostring(OwlHUDDB.auras.takeover) .. " their row on=" .. tostring(their))
O.commands.auras("on") O.commands.aurastake() flush("takeover by its own switch")
O.commands.tidy("")
flush("tidy OFF")
P("   hearts=" .. tostring(OwlHUDDB.hearts) .. " dial=" .. tostring(OwlHUDDB.dial) .. " worldTips=" .. tostring(OwlHUDDB.worldTips) .. " takeover=" .. tostring(OwlHUDDB.auras.takeover)
  .. " compass when=" .. tostring(OwlHUDDB.compass.when) .. " size=" .. tostring(OwlHUDDB.compass.scale) .. "  hearts at " .. pt(OwlHUDHearts) .. "  compass at " .. pt(OwlHUDCompass) .. "  buffs at " .. pt(OwlHUDBuffs) .. "  their row on=" .. tostring(their))
MelloUI = nil O.commands.aurastake() flush("takeover with no other interface installed")
P("   takeover=" .. tostring(OwlHUDDB.auras.takeover))
for _, m in ipairs(said) do P("chat: " .. m:sub(1, 150)) end
P("errors: " .. #errors .. (errors[1] and ("  " .. errors[1]) or ""))
return table.concat(out, "\n")
'''))
