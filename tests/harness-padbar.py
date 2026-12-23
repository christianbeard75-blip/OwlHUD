# Her controller bar (build 184): which slot each star shows, the held set lighting up, a press, the game's own turn,
# the other interface's pictures going see-through. Reads /tmp/padbar_block.lua (cut from Owl.lua with sed).
from lupa import lua51
lua = lua51.LuaRuntime(unpack_returned_tuples=True)
lua.globals().BLOCK = open('/tmp/padbar_block.lua', encoding='utf-8').read()
print(lua.execute(r'''
local T, errors, said, hooks = 1000, {}, {}, {}
local function obj(name)
  local o = { _scripts = {}, _shown = true, _name = name, _alpha = 1 }
  return setmetatable(o, { __index = function(t, k)
    if k == "SetScript" then return function(self, n, fn) self._scripts[n] = fn end end
    if k == "Show" then return function(self) self._shown = true end end
    if k == "Hide" then return function(self) self._shown = false end end
    if k == "SetShown" then return function(self, v) self._shown = v and true or false end end
    if k == "IsShown" then return function(self) return self._shown end end
    if k == "SetAlpha" then return function(self, a) self._alpha = a end end
    if k == "SetScale" then return function(self, a) self._scale = a end end
    if k == "SetTexture" then return function(self, a) self._tex = a end end
    if k == "SetText" then return function(self, a) self._text = a end end
    if k == "SetVertexColor" then return function(self, r, g, b, a) self._col = { r, g, b, a } end end
    if k == "SetCooldownFromDurationObject" then return function(self, d) self._cd = d end end
    if k == "SetColorTexture" then return function(self, r, g, b, a) self._fill = { r, g, b, a } end end
    if k == "CreateTexture" or k == "CreateFontString" or k == "CreateMaskTexture" or k == "CreateLine" then return function() return obj() end end
    if k == "GetCenter" then return function() return 10, 10 end end
    if k == "PageUnit" or k == "activeBar" or k == "actionBars" or k == "action" or k == "header" or k == "on" or k == "dressed" then return nil end
    return function() end
  end })
end
local made = {}
function CreateFrame(kind, name) local f = obj(name) f._kind = kind made[#made + 1] = f if name then _G[name] = f end return f end
UIParent = obj("UIParent")
function GetTime() return T end
function Plain(v) return v end
function Num(v) return tonumber(v) end
function hooksecurefunc(t, name, fn) hooks[name] = fn end
O = { Print = function(m) said[#said + 1] = m end, commands = {}, unlocked = false,
  Try = function(label, fn, ...) local ok, err = pcall(fn, ...) if not ok then errors[#errors + 1] = label .. ": " .. tostring(err) end return ok end }
OwlHUDDB = {}
Owl = { moreSets = {}, look = { LK = "lk_", Ready = function() return true end } }
-- the game's own controller bar: four sets of eight buttons, numbered its way (1 left, 2 up, 3 right, 4 down, 5 X, 6 Y, 7 B, 8 A)
local function bar(first) local b = { actionButtons = {} } for k = 1, 8 do b.actionButtons[k] = { action = first + k } end return b end
local pu = { actionBars = { topBar = bar(100), leftBar = bar(200), rightBar = bar(300), bottomBar = bar(400) }, SetActiveActionBar = function() end, OnPageChange = function() end }
pu.activeBar = pu.actionBars.topBar
pu.actionBars.leftBar.actionButtons[3].action = 0          -- an empty place
GamepadMainActionBarFrame = obj("crossbar")
rawset(GamepadMainActionBarFrame, "PageUnit", pu) rawset(GamepadMainActionBarFrame, "PressActionButton", function() end)
local KEYOF = { "PADDLEFT", "PADDUP", "PADDRIGHT", "PADDDOWN", "PAD3", "PAD4", "PAD2", "PAD1" }
function GetBindingKey(cmd) return KEYOF[tonumber(cmd:match("%d+$"))] end
local far, used = {}, { [206] = false }
C_ActionBar = {
  HasAction = function(a) return a > 0 end,
  GetActionTexture = function(a) return "icon" .. a end,
  GetActionCooldownDuration = function(a) return "clock" .. a end,
  IsUsableAction = function(a) if used[a] == false then return false, false end return true, false end,
  IsActionInRange = function(a) if far[a] then return false end return true end,
  IsConsumableAction = function(a) return a == 101 end,
  GetActionCount = function(a) return 58 end,
}
local header = obj("their header") rawset(header, "SetAlpha", function(self, a) self._alpha = a end)
MelloUI = { OwnBars = { Pad = { header = header, on = true } } }
assert(loadstring(BLOCK))()
local B, f = Owl.padbar, OwlHUDPadBar
local out = {}
local function P(s) out[#out + 1] = s end
local driverFn, evFn
for _, m in ipairs(made) do if m._scripts.OnUpdate then driverFn = m._scripts.OnUpdate end if m._scripts.OnEvent then evFn = m._scripts.OnEvent end end
local function run(n) for i = 1, n do T = T + 0.06 driverFn(nil, 0.06) end end
local function row(n)
  local t = {}
  for i, b in ipairs(B.sets[n].stars) do t[i] = b.empty and "-" or tostring(b.action) end
  return table.concat(t, " ")
end
local function look(n) local g = B.sets[n] return ("alpha %.2f size %.2f shown %s"):format(tonumber(rawget(g, "_alpha")) or -1, tonumber(rawget(g, "_scale")) or -1, tostring(rawget(g, "_shown"))) end
evFn(nil, "PLAYER_LOGIN")
run(8)
P("off by default: bar shown=" .. tostring(f._shown) .. "  their pictures alpha=" .. header._alpha)
O.commands.padbartoggle()
run(8)
P("ON: bar shown=" .. tostring(f._shown) .. "  their pictures alpha=" .. header._alpha)
P("  places are: up right down left | Y B A X")
P("  no trigger: " .. row(1) .. "     (the game's 2 3 4 1 -> 102 103 104 101)")
P("  LT:         " .. row(2) .. "     (203 is empty)")
P("  RT:         " .. row(3))
P("  both:       " .. row(4))
local b = B.sets[2].stars[1]
P("  a star: picture=" .. tostring(b.icon._tex) .. " clock=" .. tostring(b.cd._cd) .. "  count on 101: " .. tostring(B.sets[1].stars[4].count._text))
P("held nothing:  top " .. look(1) .. " | LT " .. look(2) .. " | RT " .. look(3) .. " | both " .. look(4))
pu.activeBar = pu.actionBars.leftBar hooks.SetActiveActionBar() 
P("held LT:       top " .. look(1) .. " | LT " .. look(2) .. " | RT " .. look(3) .. " | both " .. look(4) .. "   Y letter shown=" .. tostring(B.sets[2].stars[5].key._shown))
hooks.PressActionButton(nil, 6, nil, true)       -- the game's 6 is Y
P("  Y pressed: glow on LT's Y=" .. tostring(B.sets[2].stars[5].push._shown)) hooks.PressActionButton(nil, 6, nil, false)
P("  released:  glow=" .. tostring(B.sets[2].stars[5].push._shown))
pu.activeBar = pu.actionBars.bottomBar run(2)
P("held both:     top " .. look(1) .. " | LT " .. look(2) .. " | RT " .. look(3) .. " | both " .. look(4))
far[302] = true used[206] = false pu.activeBar = pu.actionBars.topBar run(8)
local c1, c2 = B.sets[3].stars[1].icon._col, B.sets[2].stars[5].icon._col
P(("too far (RT up) tint %.2f %.2f %.2f   not usable (LT Y) tint %.2f %.2f %.2f"):format(c1[1], c1[2], c1[3], c2[1], c2[2], c2[3]))
pu.actionBars.rightBar.actionButtons[2].action = 350 evFn(nil, "ACTIONBAR_SLOT_CHANGED") run(8)
P("a spell moved onto RT up: " .. row(3))
pu.activeBar = { other = true } run(3)
P("the game shows another bar of its own: hers shown=" .. tostring(f._shown))
pu.activeBar = pu.actionBars.topBar run(3)
P("back: hers shown=" .. tostring(f._shown))
GamepadMainActionBarFrame._shown = false run(3)
P("controller put down (the game hides its bar): hers shown=" .. tostring(f._shown)) GamepadMainActionBarFrame._shown = true run(3)
O.commands.padbartoggle() run(3)
P("OFF: bar shown=" .. tostring(f._shown) .. "  their pictures alpha=" .. header._alpha)
MelloUI = nil O.commands.padbar("on") run(3)
P("with no other interface: hers shown=" .. tostring(f._shown) .. "  the game's own bar alpha=" .. GamepadMainActionBarFrame._alpha)
O.commands.padbar("off") run(2)
P("  and off again: the game's own bar alpha=" .. GamepadMainActionBarFrame._alpha)
O.commands.padbar("")
for _, m in ipairs(said) do P("chat: " .. m:sub(1, 400)) end
P("midnight art: " .. tostring(Owl.look.mn == true) .. "   a button's rim picture: " .. tostring(rawget(B.sets[2].stars[5].rim, "_tex")) .. "   its slot: " .. tostring(rawget(B.sets[2].stars[5].back, "_tex")) .. "   bracket pieces LT " .. tostring(rawget(B.sets[2], "art") and #rawget(B.sets[2], "art")) .. ", LT+RT " .. tostring(rawget(B.sets[4], "art") and #rawget(B.sets[4], "art")) .. ", no trigger " .. tostring(rawget(B.sets[1], "art") and #rawget(B.sets[1], "art")) .. "   first piece: " .. tostring(rawget(B.sets[2], "art") and rawget(rawget(B.sets[2], "art")[1], "_tex")))
P("errors: " .. #errors .. (errors[1] and ("  " .. errors[1]) or ""))
return table.concat(out, "\n")
'''))
