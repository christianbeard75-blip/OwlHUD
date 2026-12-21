# Her wheel with a second ring for emotes (build 196). Reads /tmp/wheel_block.lua (from "Owl.wheel = { sel = 1 }" to
# the line before "-- ---- her settings on one page").
from lupa import lua51
lua = lua51.LuaRuntime(unpack_returned_tuples=True)
lua.globals().BLOCK = open('/tmp/wheel_block.lua', encoding='utf-8').read()
print(lua.execute(r'''
local T, errors, said, done = 1000, {}, {}, {}
local function obj(name)
  local o = { _scripts = {}, _shown = true, _name = name }
  return setmetatable(o, { __index = function(t, k)
    if k == "SetScript" then return function(self, n, fn) self._scripts[n] = fn end end
    if k == "Show" then return function(self) rawset(self, "_shown", true) end end
    if k == "Hide" then return function(self) rawset(self, "_shown", false) end end
    if k == "SetShown" then return function(self, v) rawset(self, "_shown", v and true or false) end end
    if k == "IsShown" then return function(self) return rawget(self, "_shown") end end
    if k == "SetText" then return function(self, s) rawset(self, "_text", s) end end
    if k == "SetTexture" then return function(self, s) rawset(self, "_tex", s) end end
    if k == "CreateTexture" or k == "CreateFontString" or k == "CreateMaskTexture" then return function() return obj() end end
    return function() end
  end })
end
function CreateFrame(kind, name) local f = obj(name) if name then _G[name] = f end return f end
UIParent = obj("UIParent")
function GetTime() return T end
function Now() return T end
function Plain(v) return v end
function Num(v) return tonumber(v) end
function Str(v) return type(v) == "string" and v or nil end
function DoEmote(token) done[#done + 1] = token end
opened, inFight = {}, false
function InCombatLockdown() return inFight end
function ToggleAllBags() opened[#opened + 1] = "bags" end
function ToggleCharacter(tab) opened[#opened + 1] = "character " .. tostring(tab) end
function ToggleWorldMap() opened[#opened + 1] = "map" end
unpack = unpack or table.unpack
O = { Print = function(m) said[#said + 1] = m end, commands = {}, On = function() end,
  Try = function(label, fn, ...) local ok, err = pcall(fn, ...) if not ok then errors[#errors + 1] = label .. ": " .. tostring(err) end return ok end }
OwlHUDDB = { emoButtons = { flee = true, thank = true, cry = true }, emoSeeded = { cry = 1, applaud = 1, incoming = 1 } }
A = { Listen = function() done[#done + 1] = "Talk" end, ChipMode = function() return "some" end, PAD = {} }
Owl = { panel = {}, aiSet = { Toggle = function() done[#done + 1] = "Settings" end },
  look = { LK = "lk_", Ready = function() return true end, Tex = function() return obj() end, Tint = function() end, teal = {}, edge = {}, dim = {} },
  emo = { order = { "flee", "thank", "cry", "applaud" }, list = { flee = { "FLEE", "Flee", "a" }, thank = { "THANK", "Thank", "b" }, cry = { "CRY", "Cry", "c" }, applaud = { "APPLAUD", "Applaud", "d" } },
    On = function(n) return OwlHUDDB.emoButtons[n] and true or false end } }
assert(loadstring(BLOCK))()
local W = Owl.wheel
local out = {}
local function P(s) out[#out + 1] = s end
local function names() local t = {} for i, it in ipairs(W.list) do t[i] = it[1] end return table.concat(t, ", ") end
local function tick(dt) T = T + dt local f = W.Frame() f._scripts.OnUpdate(f) end
W.Press()
P("opened: " .. names())
P("  lit: " .. W.ITEMS[W.sel][1] .. "   shown places: " .. (function() local n = 0 for _, b in ipairs(W.Frame().spots) do if b:IsShown() then n = n + 1 end end return n end)())
for i = 1, 8 do W.Press() end
P("eight presses on: lit = " .. W.list[W.sel][1])
tick(2)                                             -- stop pressing: the lit one is done
P("after waiting: wheel shown=" .. tostring(W.Frame():IsShown()) .. "  ring: " .. names())
P("  picture of the first: " .. tostring(W.Frame().spots[1].icon._tex) .. "   label: " .. tostring(W.Frame().spots[1].label._text))
W.Press() W.Press()
P("two presses on: lit = " .. W.list[W.sel][1])
tick(2.5)
P("after waiting: wheel shown=" .. tostring(W.Frame():IsShown()) .. "  done: " .. table.concat(done, ", "))
W.Press()
P("opened again: " .. names():sub(1, 40) .. "...  lit = " .. W.list[W.sel][1])
tick(2)
P("waited on the first: done: " .. table.concat(done, ", "))
-- with the pointer: the on-screen Wheel button opens it, a click on Emotes, a click on an emote
W.Open()
local f = W.Frame()
f.spots[9]._scripts.OnClick()
P("pointer, clicked place 9: ring " .. names() .. "  shown=" .. tostring(f:IsShown()))
f.spots[1]._scripts.OnClick()
P("clicked the first: shown=" .. tostring(f:IsShown()) .. "  done: " .. table.concat(done, ", "))
W.Open()
f.spots[10]._scripts.OnClick()
P("clicked place 10: ring " .. names() .. "  shown=" .. tostring(f:IsShown()))
opened = {}
f.spots[1]._scripts.OnClick()
f = W.Frame()
P("clicked Bags: shown=" .. tostring(f:IsShown()) .. "  opened: " .. table.concat(opened, ", "))
W.Open() W.Page("menus") inFight = true
W.Frame().spots[2]._scripts.OnClick()
W.Open() W.Page("menus")
W.Frame().spots[6]._scripts.OnClick()
inFight = false
P("in a fight, Character then Map: opened: " .. table.concat(opened, ", "))
P("errors: " .. #errors .. (errors[1] and ("  " .. errors[1]) or ""))
return table.concat(out, "\n")
'''))
