# The trap for "my UI cleared off" (build 274), run on its own with the game stood in for.
#   python3 -I tests/harness-trap.py
import sys, io, os
import lupa
here = os.path.dirname(os.path.abspath(__file__))
src = io.open(os.path.join(here, "..", "OwlHUD", "Owl.lua"), encoding="utf-8").read().replace("\r\n", "\n")
a = src.index('-- (274) A finer trap for "my UI cleared off".')
b = src.index("O.commands.aichat = function()", a)
block = src[a:b]
L = lupa.lua51.LuaRuntime(unpack_returned_tuples=True) if hasattr(lupa, "lua51") else lupa.LuaRuntime(unpack_returned_tuples=True)
L.globals().BLOCK = block
print(L.execute(r'''
local out, problems = {}, 0
local function S(s) out[#out + 1] = s end
local function Bad(s) problems = problems + 1 S("  PROBLEM: " .. s) end
local T0 = 1000
local function Fresh(names)
  local env = { clock = T0, updates = {}, events = {}, timers = {}, frames = {} }
  OwlHUDDB = {}
  local function Frame(name)
    local f = { vis = true, alpha = 1, hooks = {} }
    f.IsVisible = function(self) return self.vis end
    f.IsShown = function(self) return self.vis end
    f.GetEffectiveAlpha = function(self) return self.alpha end
    f.GetAlpha = function(self) return self.alpha end
    f.GetEffectiveScale = function() return 0.83 end
    f.GetWidth = function() return 2866 end
    f.GetName = function() return name end
    f.HookScript = function(self, what, fn) self.hooks[what] = fn end
    return f
  end
  for _, n in ipairs(names) do local f = Frame(n) env.frames[n] = f _G[n] = f end
  UIParent = Frame("UIParent")
  CreateFrame = function() local f = {} f.SetScript = function(self, what, fn) env.updates[#env.updates + 1] = fn end return f end
  C_Timer = { After = function(t, fn) env.timers[#env.timers + 1] = { env.clock + t, fn } end }
  date = function() return "12-23 23:59:59" end
  debugstack = function() return "[Interface/AddOns/OwlHUD/Owl.lua]:123: in function 'Tidy'\n[C]: in function 'Hide'" end
  InCombatLockdown = function() return env.fight end
  IsMounted = function() return false end
  GetUIPanel = function() return nil end
  local O = { commands = {}, On = function(ev, fn) env.events[ev] = env.events[ev] or {} table.insert(env.events[ev], fn) end }
  O.commands.openmic = function() OwlHUDDB.aiOpenMic = (not OwlHUDDB.aiOpenMic) or nil end
  local A = { Listen = function() env.listened = (env.listened or 0) + 1 return "heard" end }
  local Owl = {}
  local chunk = assert(loadstring("local O, A, Owl, Plain, Num, Now, floor = ... " .. BLOCK))
  chunk(O, A, Owl, function(v) return v end, function(v) return type(v) == "number" and v or tonumber(v) end, function() return env.clock end, math.floor)
  env.O, env.A, env.T = O, A, Owl.uiTrap
  function env.Fire(ev) for _, fn in ipairs(env.events[ev] or {}) do fn() end end
  function env.Run(seconds, step)
    step = step or 0.05
    local n = math.floor(seconds / step + 0.5)
    for _ = 1, n do
      env.clock = env.clock + step
      for i = #env.timers, 1, -1 do if env.timers[i][1] <= env.clock then local fn = env.timers[i][2] table.remove(env.timers, i) fn() end end
      for _, fn in ipairs(env.updates) do fn(nil, step) end
    end
  end
  function env.Lines() return OwlHUDDB.uiTrap or {} end
  env.Fire("PLAYER_LOGIN")
  env.Run(20)          -- past the first seconds
  return env
end
local ALL = { "OwlHUDPerch", "OwlHUDPadBar", "OwlHUDShortSettings", "OwlHUDShortWheel", "OwlHUDShortEmotes", "OwlHUDChatPlate", "OwlHUDMapPlate", "ChatFrame1", "Minimap" }
local function Has(env, word) for _, l in ipairs(env.Lines()) do if l:find(word, 1, true) then return l end end end

S("1. everything up for a minute")
local e = Fresh(ALL) e.Run(60)
S("  lines kept: " .. #e.Lines()) if #e.Lines() ~= 0 then Bad("something was kept with nothing wrong") end

S("2. most pieces hidden for nine seconds, a talk press three seconds before, her perch hidden by her own code")
e = Fresh(ALL)
e.A.Listen() e.Run(3)
for _, n in ipairs({ "OwlHUDPerch", "OwlHUDPadBar", "OwlHUDShortSettings", "OwlHUDShortWheel", "OwlHUDShortEmotes", "OwlHUDChatPlate", "OwlHUDMapPlate" }) do e.frames[n].vis = false end
if e.frames.OwlHUDPerch.hooks.OnHide then e.frames.OwlHUDPerch.hooks.OnHide() else Bad("her perch was not hooked") end
e.Run(9)
for _, n in ipairs(ALL) do e.frames[n].vis = true end
e.Run(2)
for i = #e.Lines(), 1, -1 do S("  " .. e.Lines()[i]) end
local g = Has(e, "GONE 7 of 9 pieces")
if not g then Bad("the absence was not kept") else
  if not g:find("OwlHUDPadBar hidden", 1, true) then Bad("which went is missing") end
  if not g:find("Still up: ChatFrame1, Minimap", 1, true) then Bad("what stayed is missing") end
  if not g:find("talk pressed 3", 1, true) then Bad("the talk press is missing") end
  if not g:find("OwlHUDPerch hidden", 1, true) or not g:find("in function 'Tidy'", 1, true) then Bad("who hid her perch is missing") end
  if not g:find("open mic off", 1, true) then Bad("open mic's state is missing") end
end
local bk = Has(e, "BACK after")
if not bk then Bad("the return was not kept") else local n = tonumber(bk:match("BACK after ([%d%.]+)s")) if not n or n < 8.5 or n > 9.5 then Bad("the length is off: " .. tostring(n)) end end
if e.listened ~= 1 then Bad("the talk press did not reach her") end

S("3. a flicker of a quarter second, and one piece hidden for good")
e = Fresh(ALL)
for _, n in ipairs(ALL) do e.frames[n].vis = false end e.Run(0.25) for _, n in ipairs(ALL) do e.frames[n].vis = true end e.Run(5)
e.frames.OwlHUDPadBar.vis = false e.Run(40)
S("  lines kept: " .. #e.Lines()) if #e.Lines() ~= 0 then Bad("a flicker or one piece was kept: " .. tostring(e.Lines()[1])) end

S("4. everything see-through for five seconds (a fader)")
e = Fresh(ALL)
for _, n in ipairs(ALL) do e.frames[n].alpha = 0 end e.Run(5) for _, n in ipairs(ALL) do e.frames[n].alpha = 1 end e.Run(2)
for i = #e.Lines(), 1, -1 do S("  " .. e.Lines()[i]:sub(1, 170)) end
if not (Has(e, "GONE 9 of 9 pieces") and Has(e, "OwlHUDPerch clear") and Has(e, "None still up") and Has(e, "BACK after")) then Bad("see-through pieces were not kept as such") end

S("5. the game stalls for three seconds")
e = Fresh(ALL) e.Run(3, 3) e.Run(2)
S("  " .. tostring(e.Lines()[1]))
if not Has(e, "the game stalled for 3s") or #e.Lines() ~= 1 then Bad("the stall was not kept, or more was") end

S("6. open mic switched on, then off")
e = Fresh(ALL) e.O.commands.openmic("") e.Run(4) e.O.commands.openmic("") e.Run(4)
for i = #e.Lines(), 1, -1 do S("  " .. e.Lines()[i]:sub(1, 170)) end
if not Has(e, "3s after open mic switched on: 9 of 9 pieces up") or not Has(e, "3s after open mic switched off: 9 of 9 pieces up") then Bad("the look after the switch is missing") end
if OwlHUDDB.aiOpenMic then Bad("the switch itself did not work twice") end

S("7. open mic switched on and everything goes with it")
e = Fresh(ALL) e.O.commands.openmic("") e.Run(0.5) for _, n in ipairs(ALL) do e.frames[n].vis = false end e.Run(10) for _, n in ipairs(ALL) do e.frames[n].vis = true end e.Run(1)
for i = #e.Lines(), 1, -1 do S("  " .. e.Lines()[i]:sub(1, 230)) end
g = Has(e, "GONE 9 of 9 pieces")
if not (g and g:find("open mic switched on 1", 1, true)) then Bad("the switch is not lined up with the absence") end
if not Has(e, "3s after open mic switched on: 0 of 9 pieces up") then Bad("the look after the switch did not see them gone") end

S("8. a loading screen: pieces gone, no frames, nothing kept; and the first seconds after login")
e = Fresh(ALL) e.Fire("LOADING_SCREEN_ENABLED") for _, n in ipairs(ALL) do e.frames[n].vis = false end e.Run(6, 3)
e.Fire("LOADING_SCREEN_DISABLED") e.Run(4) for _, n in ipairs(ALL) do e.frames[n].vis = true end e.Run(30)
S("  lines kept: " .. #e.Lines()) if #e.Lines() ~= 0 then Bad("a loading screen was kept: " .. tostring(e.Lines()[1])) end

S("9. pieces gone for good (five minutes): said once, then counted afresh, and a later absence is still caught")
e = Fresh(ALL)
for _, n in ipairs({ "OwlHUDPerch", "OwlHUDPadBar", "OwlHUDShortSettings", "OwlHUDShortWheel", "OwlHUDShortEmotes", "OwlHUDChatPlate" }) do e.frames[n].vis = false end
e.Run(300, 0.25)
local n1 = #e.Lines()
for _, n in ipairs(ALL) do e.frames[n].vis = true end e.Run(30, 0.25)
for _, n in ipairs(ALL) do e.frames[n].vis = false end e.Run(5, 0.25) for _, n in ipairs(ALL) do e.frames[n].vis = true end e.Run(2, 0.25)
for i = #e.Lines(), 1, -1 do S("  " .. e.Lines()[i]:sub(1, 120)) end
if n1 ~= 2 or not Has(e, "still gone after 120s") then Bad("a lasting absence was not closed once (" .. n1 .. " lines)") end
if not Has(e, "GONE 9 of 9 pieces") then Bad("the later absence was missed") end

S("10. none of the pieces exist, and no timers in this game")
e = Fresh({}) C_Timer = nil e.O.commands.openmic("") e.Run(30)
S("  lines kept: " .. #e.Lines()) if #e.Lines() ~= 0 then Bad("kept something with no pieces") end

S("11. the list is never longer than twenty")
e = Fresh(ALL) for _ = 1, 30 do e.Run(2, 2) e.Run(0.5) end
S("  lines kept: " .. #e.Lines()) if #e.Lines() ~= 20 then Bad("the list is " .. #e.Lines() .. " long") end

S("problems: " .. problems)
return table.concat(out, "\n")
'''))
