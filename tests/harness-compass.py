from lupa import lua51
lua = lua51.LuaRuntime(unpack_returned_tuples=True)
src = open('OwlHUD/Owl.lua', encoding='utf-8').read()
ok = lua.eval('function(s) local f, e = loadstring(s, "Owl.lua") return f ~= nil, e end')(src)
print('whole file compiles:', ok)
blk = open('/tmp/compass_block.lua', encoding='utf-8').read()
lua.globals().BLOCK = blk
print(lua.execute(r'''
local T, FACE = 100, 0
local frames = {}
local function obj()
  local o = { _scripts = {}, _shown = true }
  return setmetatable(o, { __index = function(t, k)
    if k == "SetScript" then return function(self, n, fn) self._scripts[n] = fn end end
    if k == "SetText" then return function(self, s) self._text = s end end
    if k == "Show" then return function(self) self._shown = true end end
    if k == "Hide" then return function(self) self._shown = false end end
    if k == "IsShown" then return function(self) return self._shown end end
    if k == "CreateTexture" or k == "CreateFontString" then return function() return obj() end end
    if k == "GetCenter" then return function() return 10, 10 end end
    return function() end
  end })
end
function CreateFrame(kind, name) local f = obj() frames[#frames + 1] = f if name then _G[name] = f end return f end
UIParent = obj()
function GetTime() return T end
function Num(v) return type(v) == "number" and v or nil end
function Plain(v) return v end
function Q(name) if name == "GetPlayerFacing" then return FACE end end
local said = {}
O = { Print = function(m) said[#said + 1] = m end, commands = {}, unlocked = false }
OwlHUDDB = {}
local SPOT = { 1436, 0.4612, 0.7432 }
Owl = { moreSets = {}, mapApi = { MySpot = function() return SPOT[1], SPOT[2], SPOT[3] end }, ai = {} }
local chunk, err = loadstring(BLOCK, "compass")
if not chunk then return "LOAD ERROR " .. tostring(err) end
chunk()
local out = {}
local function tick(n) for i = 1, n do T = T + 0.05 for _, f in ipairs(frames) do if f._scripts.OnUpdate then f._scripts.OnUpdate(f, 0.05) end end end end
for _, f in ipairs(frames) do if f._scripts.OnEvent then f._scripts.OnEvent(f, "PLAYER_LOGIN") end end
tick(10)
local f = OwlHUDCompass
out[#out + 1] = "standing:      [" .. tostring(f.spot._text) .. "] shown=" .. tostring(f.spot._shown)
Owl.ai.guide = { map = 1 } Owl.ai.Way = function() return 820, 0.5 end
tick(10) out[#out + 1] = "leading:       [" .. tostring(f.spot._text) .. "] star=" .. tostring(f.star._shown)
Owl.ai.Way = function() return 2300, 3 end tick(10) out[#out + 1] = "leading, far:  [" .. tostring(f.spot._text) .. "]"
Owl.ai.guide = nil SPOT = { nil, nil, nil } tick(10) out[#out + 1] = "no map spot:   shown=" .. tostring(f.spot._shown)
SPOT = { 1, 0.05, 0.999 } tick(10) out[#out + 1] = "edge:          [" .. tostring(f.spot._text) .. "]"
O.commands.compass("coords") tick(10) out[#out + 1] = "coords off:    shown=" .. tostring(f.spot._shown)
O.commands.compass("coords") tick(10) out[#out + 1] = "coords on:     [" .. tostring(f.spot._text) .. "]"
FACE = nil tick(10) out[#out + 1] = "no facing:     strip shown=" .. tostring(f._shown)
O.commands.compass("")
for _, m in ipairs(said) do out[#out + 1] = "chat: " .. m end
return table.concat(out, "\n")
'''))
