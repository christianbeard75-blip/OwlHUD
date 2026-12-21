# Which set of pictures (build 234): the first set (lk_) or Midnight (mn_). Midnight is only taken once the game has
# been started with its files there (a silent sound plays), it is remembered after that, /owl art first goes back,
# and the Settings switch flips it and reloads. Run from the repo root: python3 tests/harness-art.py
from lupa import lua51
lua = lua51.LuaRuntime(unpack_returned_tuples=True)
src = open('OwlHUD/Owl.lua', encoding='utf-8').read()
a = src.index('Owl.look = { LK = ')
b = src.index('-- ---- the answer panel:', a)
lua.globals().BLOCK = src[a:b]
print(lua.execute(r'''
local out = {}
local function P(s) out[#out + 1] = s end
local function session(db, plays, opts)
  opts = opts or {}
  local played, said, reloads = {}, {}, 0
  OwlHUDDB = db
  O = { commands = {}, Print = function(m) said[#said + 1] = m end }
  Owl = { moreSets = {} }
  function Plain(v) return v end
  function PlaySoundFile(path) played[#played + 1] = path:match("([%w]+%.ogg)$") return plays[path:match("([%w]+)%.ogg$")] and true or false, 7 end
  function StopSound() end
  function InCombatLockdown() return opts.fight or false end
  function ReloadUI() reloads = reloads + 1 end
  local fn, err = loadstring(BLOCK, "look") if not fn then error(err) end
  fn()
  return Owl.look, said, played, function() return reloads end
end
local function tail(K) return K.LK:match("([%a_]+)$") end
local function which(K) return (K.art and K.art.name or "first set") .. " (" .. tail(K) .. ")" end
local K, said, played = session({ lookSeen = true }, {})
P("updated, game not started again:  ready=" .. tostring(K.Ready()) .. "  " .. which(K) .. "  asked for " .. table.concat(played, ","))
local db = { lookSeen = true }
K = session(db, { art1 = true })
P("started with Midnight's files:    ready=" .. tostring(K.Ready()) .. "  " .. which(K) .. "  remembered=" .. tostring(db.artSeen) .. "/" .. tostring(db.artSeen2))
K = session(db, { art1 = true, art2 = true })
P("started with Amethyst's as well:  " .. tostring(K.Ready() and which(K)) .. "  remembered=" .. tostring(db.artSeen) .. "/" .. tostring(db.artSeen2))
K, said, played = session(db, {})
P("later, sound switched off:        " .. tostring(K.Ready() and which(K)) .. "  sounds tried " .. #played)
db.art = "midnight" K = session(db, {})
P("asked for Midnight:               " .. tostring(K.Ready() and which(K)))
db.art = "first" K = session(db, { art1 = true, art2 = true })
P("asked for the first set:          " .. tostring(K.Ready() and which(K)) .. "  midnight()=" .. tostring(K.Midnight()))
K = session({ look = "plain", artSeen = 1, artSeen2 = 1 }, { look1 = true })
P("the plain look:                   ready=" .. tostring(K.Ready()) .. "  " .. which(K))
K = session({}, { look1 = true, art1 = true, art2 = true })
P("a new install, game started:      " .. tostring(K.Ready() and which(K)))
db = { lookSeen = true, artSeen = 1, artSeen2 = 1 }
local reloads
K, said, played, reloads = session(db, {})
K.Ready()
local row = Owl.moreSets[1][2][1]
P("Settings line: '" .. row[1] .. "' runs " .. row[2] .. "  shows " .. tostring(row[3]()))
for i = 1, 3 do O.commands.arttoggle() P("  click " .. i .. ": art=" .. tostring(db.art) .. "  line shows " .. tostring(row[3]()) .. "  reloads " .. reloads()) end
K, said, played, reloads = session(db, {}, { fight = true })
O.commands.arttoggle() P("  in a fight: art=" .. tostring(db.art) .. " reloads " .. reloads() .. "  says: " .. said[#said])
db = { lookSeen = true, artSeen = 1 }
K, said = session(db, {})
O.commands.art("") P("/owl art, Amethyst not found yet: " .. said[#said]:gsub("|c%x%x%x%x%x%x%x%x", ""):gsub("|r", ""))
O.commands.art("force") P("/owl art force: remembered=" .. tostring(db.artSeen) .. "/" .. tostring(db.artSeen2))
O.commands.art("first") P("/owl art first: art=" .. tostring(db.art))
O.commands.art("midnight") P("/owl art midnight: art=" .. tostring(db.art))
O.commands.art("amethyst") P("/owl art amethyst: art=" .. tostring(db.art))
for _, key in ipairs(K.ORDER) do local A = K.SETS[key] P(("set %s: plate window %.1f,%.1f at %.3f = %.1f wide; party at %.3f; kinds %s; gem %s"):format(A.name, A.frame.cx, A.frame.cy, A.frame.s, 512 * A.frame.s, A.party.s, tostring(A.frame.kinds ~= nil), tostring(A.gem == true))) end
local r, g, b = Owl.LevelColor(-1) P("level colours still there: ?? is " .. r .. "," .. g .. "," .. b)
-- (235) Midnight's colours round a plain box: how many lines, and what happens where the game cannot shade
local function widget(mode)
  local w = { calls = {} }
  function w:CreateTexture() local t = { pts = 0 }
    function t:SetPoint() self.pts = self.pts + 1 end
    function t:SetHeight(v) self.h = v end
    function t:SetWidth(v) self.w = v end
    function t:SetColorTexture(r, g, b, a) self.fill = { r, g, b, a } end
    function t:SetVertexColor(r, g, b, a) self.vertex = { r, g, b, a } end
    if mode == "new" then function t:SetGradient(o, c1, c2) assert(type(c1) == "table" and c1.r and c2.a, "colour objects wanted") self.grad = o end end
    if mode == "old" then function t:SetGradientAlpha(o, r1, g1, b1, a1, r2, g2, b2, a2) assert(type(a2) == "number") self.grad = o .. " (old way)" end end
    w.calls[#w.calls + 1] = t return t end
  return w
end
function CreateColor(r, g, b, a) return { r = r, g = g, b = b, a = a } end
K = session({ lookSeen = true, artSeen = 1, artSeen2 = 1 }, {})
K.Ready()
for _, mode in ipairs({ "new", "old", "none" }) do
  local w = widget(mode)
  local full, small = K.Border(w, w, "BORDER", 7), K.Border(widget(mode), w, "BORDER", 7, true)
  local shaded, flat = 0, 0
  for _, t in ipairs(full) do if t.grad then shaded = shaded + 1 elseif t.fill and t.fill[1] ~= 1 then flat = flat + 1 end end
  P(("a box's lines, shading %-4s: %d pieces (a one-line box: %d), shaded %d, one colour %d, gold line %s thick, first shade %s"):format(mode, #full, #small, shaded, flat, tostring(full[1].h), tostring(full[1].grad)))
end
local bar = { }
function bar:SetGradient(o, c1, c2) self.grad = o end
function bar:SetColorTexture() self.wiped = true end
K.Shade(bar, "HORIZONTAL", K.CYAN, K.VIOLET_B, true)
P("the experience bar's fill: shaded " .. tostring(bar.grad) .. ", its own picture kept: " .. tostring(not bar.wiped))
return table.concat(out, "\n")
'''))
