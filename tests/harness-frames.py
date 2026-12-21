from lupa import lua51
lua = lua51.LuaRuntime(unpack_returned_tuples=True)
src = open('OwlHUD/Owl.lua', encoding='utf-8').read()
print('whole file compiles:', lua.eval('function(s) local f, e = loadstring(s, "Owl.lua") return f ~= nil, e end')(src))
lua.globals().BLOCK = open('/tmp/frames_block.lua', encoding='utf-8').read()
print(lua.execute(r'''
local T = 1000
local frames, errors = {}, {}
local function obj()
  local o = { _scripts = {}, _shown = true, _calls = {} }
  return setmetatable(o, { __index = function(t, k)
    if k == "SetScript" then return function(self, n, fn) self._scripts[n] = fn end end
    if k == "SetText" then return function(self, s) self._text = s end end
    if k == "SetFormattedText" then return function(self, f, v) self._text = "<fmt " .. f .. ">" end end
    if k == "SetValue" then return function(self, v) self._value = v end end
    if k == "SetMinMaxValues" then return function(self, a, b) self._max = b end end
    if k == "Show" then return function(self) self._shown = true end end
    if k == "Hide" then return function(self) self._shown = false end end
    if k == "SetShown" then return function(self, v) self._shown = v and true or false end end
    if k == "IsShown" then return function(self) return self._shown end end
    if k == "CreateTexture" or k == "CreateFontString" or k == "CreateMaskTexture" then return function() return obj() end end
    if k == "GetCenter" then return function() return 10, 10 end end
    if k == "dressed" or k == "art" or k == "eliteRing" or k == "quest" or k == "star" or k == "notch" or k == "rows" then return nil end
    return function(self, ...) t._calls[k] = (t._calls[k] or 0) + 1 end
  end })
end
function CreateFrame(kind, name) local f = obj() f._kind = kind frames[#frames + 1] = f if name then _G[name] = f end return f end
UIParent = obj()
function GetTime() return T end
local hide = false
function issecretvalue(v) return type(v) == "table" and v._secret == true end
local function S(v) if hide then return { _secret = true } end return v end
local said = {}
O = { Print = function(m) said[#said + 1] = m end, commands = {}, unlocked = false,
  Try = function(label, fn, ...) local ok, err = pcall(fn, ...) if not ok then errors[#errors + 1] = label .. ": " .. tostring(err) end end }
function Plain(v) return v end
function Num(v) return type(v) == "number" and v or nil end
OwlHUDDB = {}
local badges = 0
Owl = { moreSets = {}, look = { LK = "lk_", STAR = "star", Ready = function() return true end }, hammer = { on = true, ready = false },
  auras = { Read = function(filter, unit) return { { id = 1 }, { id = 2 } } end, Badge = function() badges = badges + 1 return obj() end, Fill = function(b) b._shown = true end } }
local W = { target = true, hp = 2140, max = 2960, thp = 500, tmax = 1000, hostile = true, cast = nil }
function UnitExists(u) return u == "player" or (u == "target" and W.target) end
function UnitHealth(u) return S(u == "player" and W.hp or W.thp) end
function UnitHealthMax(u) return S(u == "player" and W.max or W.tmax) end
function UnitPower(u) return S(u == "player" and 1020 or 0) end
function UnitPowerMax(u) return u == "player" and 2260 or 0 end
function UnitPowerType(u) return 0 end
function UnitName(u) return u == "player" and "Owlishi" or "Defias Pillager" end
function UnitLevel(u) return u == "player" and 42 or 41 end
function UnitClass(u) return "Paladin", "PALADIN" end
function UnitCanAttack(a, b) return W.hostile end
function UnitReaction() return 2 end
function UnitClassification() return "elite" end
function SetPortraitTexture() end
function UnitCastingInfo(u) if u == "player" and W.cast then return "Holy Light", nil, nil, S(T * 1000 - 500), S(T * 1000 + 2000) end end
function InCombatLockdown() return false end
PlayerFrame, TargetFrame = obj(), obj()
local chunk, err = loadstring(BLOCK, "frames")
if not chunk then return "LOAD ERROR " .. tostring(err) end
chunk()
local F, me, it = Owl.frames, OwlHUDPlayerPlate, OwlHUDTargetPlate
local out = {}
local function tick(n) for i = 1, n do T = T + 0.05 for _, f in ipairs(frames) do if f._scripts.OnUpdate then f._scripts.OnUpdate(f, 0.05) end end end end
local function fire(e, ...) for _, f in ipairs(frames) do if f._scripts.OnEvent then f._scripts.OnEvent(f, e, ...) end end end
local function st(what)
  tick(10)
  out[#out + 1] = ("%-30s me=%-5s [%s] hp=%s  target=%-5s [%s] [%s] star=%s notch=%s cast=%s  errs=%d"):format(what, tostring(me._shown), tostring(me.hp.text._text), type(me.hp._value) == "table" and "hidden" or tostring(me.hp._value),
    tostring(it._shown), tostring(it.name._text), tostring(it.hp.text._text), tostring(it.star._shown), tostring(it.notch._shown), tostring(me.cast._shown), #errors)
end
fire("PLAYER_LOGIN")
st("out of a fight")
W.cast = true st("casting")
W.cast = nil W.thp = 170 Owl.hammer.ready = true st("target at 17%")
hide = true st("in a fight, numbers hidden")
W.cast = true st("casting in a fight")
hide = false W.cast = nil W.hostile = false st("a friendly target")
W.target = false fire("PLAYER_TARGET_CHANGED") st("no target")
O.commands.frames("move") st("being moved") O.commands.frames("move")
O.commands.frames("off") st("off")
O.commands.frames("on") O.commands.frames("game off") O.commands.frames("")
out[#out + 1] = "badges made for target debuffs: " .. badges .. "   game frames reparented: " .. tostring((PlayerFrame._calls.SetParent or 0) + (TargetFrame._calls.SetParent or 0))
out[#out + 1] = "midnight art: " .. tostring(Owl.look.mn == true) .. "   plate picture: mine=" .. tostring(rawget(me, "art") ~= nil) .. " target=" .. tostring(rawget(it, "art") ~= nil)
  .. "  target turned round=" .. tostring(rawget(it, "art") and rawget(it, "art")._calls.SetTexCoord or 0) .. "  mine turned=" .. tostring(rawget(me, "art") and (rawget(me, "art")._calls.SetTexCoord or 0) or 0) .. "  target's plate picture: " .. tostring(rawget(it, "artFile"))
for _, e in ipairs(errors) do out[#out + 1] = "ERROR " .. e end
for _, m in ipairs(said) do out[#out + 1] = "chat: " .. m:sub(1, 240) end
return table.concat(out, "\n")
'''))
