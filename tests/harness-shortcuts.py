# Her round buttons on the screen (Wheel, Settings and, from build 270, Emotes): the block cut from Owl.lua and run
# against made-up frames. Where the third button stands, its line icon, and what a click on it does.
from lupa import lua51
lua = lua51.LuaRuntime(unpack_returned_tuples=True)
src = open('OwlHUD/Owl.lua', encoding='utf-8').read()
a = src.index('  W.short = {}'); b = src.index('  O.commands.wheel = function(arg, raw)', a)
lua.globals().BLOCK = src[a:b]
print(lua.execute(r'''
local out, said, refreshed, logins = {}, {}, 0, {}
local function S(s) out[#out + 1] = s end
local function obj(name)
  local o = { _name = name, _shown = true, _scripts = {} }
  return setmetatable(o, { __index = function(t, k)
    if type(k) ~= "string" or k:sub(1, 1) == "_" then return nil end
    if k == "SetScript" then return function(s, n, fn) s._scripts[n] = fn end end
    if k == "SetShown" then return function(s, v) s._shown = v and true or false end end
    if k == "Show" then return function(s) s._shown = true end end
    if k == "Hide" then return function(s) s._shown = false end end
    if k == "SetTexture" then return function(s, v) s._tex = v end end
    if k == "SetText" then return function(s, v) s._text = v end end
    if k == "SetPoint" then return function(s, p, rel, rp, x, y) s._pt = p .. " of " .. tostring(type(rel) == "table" and rel._name or rel) .. " " .. tostring(rp) .. " " .. tostring(x) .. "," .. tostring(y) end end
    if k == "GetRegions" then return function() return end end
    if k == "CreateTexture" or k == "CreateFontString" then return function() return obj("piece") end end
    if k:sub(1, 3) == "Set" or k:sub(1, 3) == "Get" or k:sub(1, 8) == "Register" or k:sub(1, 5) == "Clear" or k:sub(1, 5) == "Start" or k:sub(1, 4) == "Stop" then return function() end end
    return nil
  end })
end
function CreateFrame(kind, name) local f = obj(name) if name then _G[name] = f end return f end
UIParent = obj("UIParent")
function Num(v) return tonumber(v) end
function Plain(v) return v end
floor = math.floor
local function run(art, pos)
  OwlHUDPerch = obj("perch")
  OwlHUDDB = { shortPos = pos, emoFold = true }
  O = { commands = {}, Print = function(m) said[#said + 1] = m end, Try = function(l, fn, ...) local ok, e = pcall(fn, ...) if not ok then S("  PROBLEM in " .. l .. ": " .. tostring(e)) end end,
    On = function(ev, fn) logins[#logins + 1] = fn end }
  local K = { LK = "am_", Ready = function() return art ~= "none" end, More = function() return art == "am" end, teal = { 0, 1, 1 },
    Tex = function(p) return p:CreateTexture() end, Tint = function() end }
  Owl = { look = K, wheel = { }, aiSet = { Toggle = function() end }, emo = { Refresh = function() refreshed = refreshed + 1 end } }
  local W = Owl.wheel
  W.Open = function() end
  assert(loadstring("local W = Owl.wheel " .. BLOCK))()
  W.Shortcuts()
  return W
end
local function show(label, W)
  local e = W.short.Emotes
  S(label .. ": Emotes at " .. tostring(e._pt) .. ", picture " .. tostring(e.icon._tex) .. ", rim " .. tostring(e.rim._tex) .. ", label '" .. tostring(e.label._text) .. "'; Wheel at " .. tostring(W.short.Wheel._pt) .. ", Settings picture " .. tostring(W.short.Settings.icon._tex))
end
local W = run("am", { Settings = { 1380, -150 }, Wheel = { 1380, -220 } }) show("Amethyst, the other two stacked where he put them", W)
local e = W.short.Emotes
e._scripts.OnClick(e) S("  one click: emote buttons folded away " .. tostring(OwlHUDDB.emoFold) .. ", asked to redraw " .. refreshed .. " time(s), rim " .. tostring(e.rim._tex))
e._scripts.OnEnter(e) e._scripts.OnLeave(e) S("  the pointer on and off it: rim " .. tostring(e.rim._tex))
e._scripts.OnClick(e) S("  a second click: folded away " .. tostring(OwlHUDDB.emoFold) .. ", rim " .. tostring(e.rim._tex))
e._scripts.OnEnter(e) e._scripts.OnLeave(e) S("  the pointer on and off it: rim " .. tostring(e.rim._tex))
show("Amethyst, side by side", run("am", { Settings = { 100, 0 }, Wheel = { 40, 0 } }))
show("Amethyst, only Settings moved", run("am", { Settings = { 100, 0 } }))
show("Amethyst, nothing moved", run("am", nil))
show("Amethyst, its own place saved", run("am", { Emotes = { 5, 6 }, Settings = { 100, 0 }, Wheel = { 40, 0 } }))
show("Midnight", run("mn", nil))
show("no pictures", run("none", nil))
W = run("am", nil) OwlHUDDB.shortcuts = false W.Shortcuts() S("the buttons switched off: Emotes " .. (W.short.Emotes._shown and "shown" or "hidden"))
return table.concat(out, "\n")
'''))
