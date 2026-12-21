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
local K, said, played = session({ lookSeen = true }, {})
P("updated, game not started again: ready=" .. tostring(K.Ready()) .. " midnight=" .. tostring(K.Midnight()) .. " pictures " .. tail(K) .. "  asked for " .. table.concat(played, ","))
local db = { lookSeen = true }
K, said, played = session(db, { art1 = true })
P("game started again:              ready=" .. tostring(K.Ready()) .. " midnight=" .. tostring(K.Midnight()) .. " pictures " .. tail(K) .. "  remembered=" .. tostring(db.artSeen))
K, said, played = session(db, {})
P("later, sound switched off:       midnight=" .. tostring(K.Midnight()) .. " pictures " .. tail(K) .. "  sounds tried " .. #played)
K = session({ lookSeen = true, artSeen = 1, art = "first" }, { art1 = true })
P("asked for the first set:         midnight=" .. tostring(K.Midnight()) .. " pictures " .. tail(K))
K = session({ look = "plain", artSeen = 1 }, { art1 = true, look1 = true })
P("the plain look:                  ready=" .. tostring(K.Ready()) .. " midnight=" .. tostring(K.Midnight()) .. " pictures " .. tail(K))
K = session({}, { look1 = true, art1 = true })
P("a new install, game started:     ready=" .. tostring(K.Ready()) .. " midnight=" .. tostring(K.Midnight()) .. " pictures " .. tail(K))
db = { lookSeen = true, artSeen = 1 }
local reloads
K, said, played, reloads = session(db, {})
K.Ready()
local row = Owl.moreSets[1][2][1]
P("Settings line: '" .. row[1] .. "' runs " .. row[2] .. "  shows " .. tostring(row[3]()))
O.commands.arttoggle() P("  switched: art=" .. tostring(db.art) .. " line shows " .. tostring(row[3]()) .. " reloads " .. reloads() .. "  says: " .. said[#said])
O.commands.arttoggle() P("  and back: art=" .. tostring(db.art) .. " line shows " .. tostring(row[3]()) .. " reloads " .. reloads())
K, said, played, reloads = session(db, {}, { fight = true })
O.commands.arttoggle() P("  in a fight: art=" .. tostring(db.art) .. " reloads " .. reloads() .. "  says: " .. said[#said])
db = { lookSeen = true }
K, said = session(db, {})
O.commands.art("") P("/owl art, pictures not found yet: " .. said[#said]:gsub("|c%x%x%x%x%x%x%x%x", ""):gsub("|r", ""))
O.commands.art("force") P("/owl art force: remembered=" .. tostring(db.artSeen))
O.commands.art("first") P("/owl art first: art=" .. tostring(db.art))
O.commands.art("midnight") P("/owl art midnight: art=" .. tostring(db.art))
local r, g, b = Owl.LevelColor(-1) P("level colours still there: ?? is " .. r .. "," .. g .. "," .. b)
return table.concat(out, "\n")
'''))
