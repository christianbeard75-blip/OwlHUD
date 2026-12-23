# Her windows' dress (build 255): the box's frame and backdrop, or the amethyst panel. Fit, Wear, Dress and Show cut
# from Owl.lua and run against a made-up window: old dress, amethyst on, off again, and hidden and shown.
from lupa import lua51
lua = lua51.LuaRuntime(unpack_returned_tuples=True)
src = open('OwlHUD/Owl.lua', encoding='utf-8').read()
a = src.index('local function Fit(f)\n  local k = f.owlDress'); b = src.index('local lines = 0\nlocal ticker = CreateFrame("Frame")', a)
lua.globals().BLOCK = src[a:b]
print(lua.execute(r'''
local out = {}
local function S(s) out[#out + 1] = s end
local function tex(name)
  local t = { _name = name, _shown = true, _a = 1 }
  return setmetatable(t, { __index = function(_, k)
    if type(k) ~= "string" or k:sub(1, 1) == "_" then return nil end
    if k == "Show" then return function(s) s._shown = true end end
    if k == "Hide" then return function(s) s._shown = false end end
    if k == "SetTexture" then return function(s, v) s._tex = v s._flat = nil end end
    if k == "SetColorTexture" then return function(s, r, g, b2, a2) s._flat = ("%.2f %.2f %.2f %.2f"):format(r, g, b2, a2) s._tex = nil end end
    if k == "SetAlpha" then return function(s, v) s._a = v end end
    if k == "SetPoint" then return function(s, p, rel, rp, x, y) s._pts = (s._pts or "") .. p .. ":" .. tostring(x) .. "," .. tostring(y) .. " " end end
    if k == "ClearAllPoints" then return function(s) s._pts = nil end end
    return function() end
  end })
end
local made = 0
local f = { _w = 520, _h = 400, bg = tex("old ground") }
function f:CreateTexture() made = made + 1 return tex("t" .. made) end
function f:GetWidth() return self._w end
function f:GetHeight() return self._h end
function Num(v) return tonumber(v) end
OwlHUDDB = {}
local MORE, pieces = false, 0
Owl = { look = { More = function() return MORE end, Piece = function(fr, box, name, layer, sub) pieces = pieces + 1 PIECE = name .. " " .. layer .. " " .. tostring(sub) local l = {} for i = 1, 9 do l[i] = tex("p" .. i) end return l end } }
local Fit, Wear, Dress, Show = assert(loadstring([[
local MEDIA, M = "media\\", { stats = { dressed = 0 } }
local function Lists() return { HEAVY = { wood = 1 }, PLAIN = {}, SCENE = {} } end
local function Look() return "wood", "moonrise" end
local function IsWide(v) return v == "moonrise" end
]] .. BLOCK .. " return Fit, Wear, Dress, Show"))()
local function shape()
  local k = f.owlDress
  local skin = k.skin and ((k.skin[1]._shown and "shown" or "hidden")) or "not made"
  return "frame " .. tostring(k.border) .. "  edge " .. (k.edge[1]._shown and "shown " or "hidden ") .. tostring(k.edge[1]._tex) .. "  corner " .. (k.corner[1]._shown and "shown" or "hidden")
    .. "  ground " .. (k.fill._shown and "" or "(hidden) ") .. tostring(k.fill._tex or k.fill._flat) .. " at " .. tostring(k.fill._pts) .. " veil " .. tostring(k.dim._flat) .. "  panel " .. skin .. "  old ground alpha " .. f.bg._a
end
Dress(f) Show(f, true) Wear(f) S("the box's dress: " .. shape())
MORE = true Wear(f) S("amethyst there: " .. shape() .. "  (" .. tostring(PIECE) .. ", made " .. pieces .. ")")
Wear(f) Wear(f) S("  two more looks: panel made " .. pieces .. " time(s), textures on the window " .. made)
f._w = 700 Wear(f) S("  the window made wider: ground at " .. tostring(f.owlDress.fill._pts))
Show(f, false) S("  the dress taken off (menuDress off): " .. shape())
Show(f, true) Wear(f) S("  and put on again: " .. shape())
OwlHUDDB.menuAmethyst = false Wear(f) S("switched off in Settings: " .. shape())
OwlHUDDB.menuAmethyst = nil Wear(f) S("switched on again: " .. shape())
MORE = false Wear(f) S("the expansion gone (another set chosen): " .. shape())
return table.concat(out, "\n")
'''))
