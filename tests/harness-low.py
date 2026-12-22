# The low-health mark (build 248): K.LowMake, K.Low, K.LowPeek, cut from Owl.lua and run against a made-up texture.
# Numbers in the open, numbers hidden with and without the game's curves, the dead, and the once-only showing.
from lupa import lua51
lua = lua51.LuaRuntime(unpack_returned_tuples=True)
src = open('OwlHUD/Owl.lua', encoding='utf-8').read()
a = src.index('  K.LOW = 0.35'); b = src.index('  -- (247) a round button of hers', a)
lua.globals().BLOCK = src[a:b]
print(lua.execute(r'''
local now, SECRET, out = 100, {}, {}
local function S(s) out[#out + 1] = s end
function GetTime() return now end
function issecretvalue(v) return type(v) == "table" and v.secret == true end
OwlHUDDB = {}
local function tex()
  local t = { shown = true, alpha = 1, plays = 0, stops = 0 }
  function t:SetTexture(f) self.file = f end
  function t:SetSize(w) self.size = w end
  function t:SetVertexColor(r, g, b) self.col = ("%.2f %.2f %.2f"):format(r, g, b) end
  function t:Show() self.shown = true end
  function t:Hide() self.shown = false end
  function t:SetAlpha(a) if type(a) == "table" and not a.secret then error("not a number") end self.alpha = a end
  function t:CreateAnimationGroup()
    local g = {}
    function g:CreateAnimation() return { SetFromAlpha = function() end, SetToAlpha = function() end, SetDuration = function() end } end
    function g:SetLooping(how) t.loop = how end
    function g:Play() t.plays = t.plays + 1 t.playing = true end
    function g:Stop() t.stops = t.stops + 1 t.playing = false end
    return g
  end
  return t
end
local parent = { CreateTexture = function() return tex() end }
local function fresh(art)
  local K = { mn = art ~= nil, art = art and { key = art } or nil, LK = "am_" }
  assert(loadstring("local K = ... " .. BLOCK))(K)
  return K
end
local function state(t) return (t.shown and "SHOWN" or "hidden") .. (t.playing and " pulsing" or "") .. " alpha=" .. (type(t.alpha) == "table" and "(the game's own)" or tostring(t.alpha)) end

local K = fresh("am")
S("made with the first set: " .. tostring(fresh(nil).LowMake(parent, 18)) .. "   with Midnight: " .. tostring(fresh("mn").LowMake(parent, 18)))
local t = K.LowMake(parent, 18)
S("made with Royal Amethyst: " .. tostring(t.file) .. " size " .. tostring(t.size) .. " colour " .. tostring(t.col) .. " at first " .. state(t) .. " loop " .. tostring(t.loop))
for _, c in ipairs({ { 1000, 1000 }, { 360, 1000 }, { 349, 1000 }, { 100, 1000 }, { 100, 1000 }, { 500, 1000 }, { 0, 1000 }, { 1, 1000 } }) do
  K.Low(t, "player", c[1], c[2], false)
  S(("  in the open %4d of %d: %s"):format(c[1], c[2], state(t)))
end
S("  the pulse was started " .. t.plays .. " times and stopped " .. t.stops .. " (once for each change, not every tick)")
K.Low(t, "player", 100, 1000, true) S("  low but dead: " .. state(t))
K.Low(t, "player", nil, nil, false) S("  no numbers at all: " .. state(t))
K.Low(t, "player", 100, 0, false) S("  a health of nothing out of nothing: " .. state(t))
-- hidden numbers, a game without curves
local hid = { secret = true }
K.Low(t, "player", 200, 1000, false) S("  low again in the open: " .. state(t))
K.Low(t, "player", hid, hid, false) S("hidden, no curves in the game: " .. state(t) .. "  how: " .. tostring(K.lowHow))
-- hidden numbers, a game with curves
local asked = {}
C_CurveUtil = { CreateCurve = function() local c = { pts = {} } function c:AddPoint(x, y) self.pts[#self.pts + 1] = x .. ">" .. y end MADE = (MADE or 0) + 1 return c end }
function UnitHealthPercent(unit, predicted, curve) asked[#asked + 1] = unit .. ":" .. table.concat(curve.pts, " ") return { secret = true } end
K = fresh("am") t = K.LowMake(parent, 18)
K.Low(t, "party2", hid, hid, false) K.Low(t, "party2", hid, hid, false)
S("hidden, curves in the game: " .. state(t) .. "  how: " .. tostring(K.lowHow) .. "  curves made: " .. tostring(MADE) .. "  asked: " .. tostring(asked[1]))
K.Low(t, "party2", hid, hid, true) S("  hidden and dead: " .. state(t))
K.Low(t, "party2", 900, 1000, false) S("  the numbers come back, healthy: " .. state(t))
K.Low(t, "party2", 200, 1000, false) S("  and low: " .. state(t))
function UnitHealthPercent() error("refused") end
K.Low(t, "party2", hid, hid, false) S("hidden, the game refuses the curve: " .. state(t) .. "  how: " .. tostring(K.lowHow))
-- the once-only showing
K = fresh("am") t = K.LowMake(parent, 18)
K.LowPeek(t) S("shown once after the build: " .. state(t) .. "  remembered: " .. tostring(OwlHUDDB.lowPeek))
K.Low(t, "player", 1000, 1000, false) S("  full health a second later: " .. state(t))
now = now + 13 K.Low(t, "player", 1000, 1000, false) S("  thirteen seconds on: " .. state(t))
local t2 = K.LowMake(parent, 18) K.LowPeek(t2) S("  the next login: " .. state(t2))
K.Low(nil, "player", 1, 2, false) S("no mark at all (another set of pictures): no error")
return table.concat(out, "\n")
'''))
