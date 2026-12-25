# Her Deeds list (build 283), with the game stood in for.   python3 -I tests/harness-deeds.py
from lupa import lua51
src = open('/home/claude/owlhud/OwlHUD/Owl.lua', encoding='utf-8').read()
a = src.index('-- ---- her deeds: a quest list of her own ----'); b = src.index('end)() end', a) + len('end)() end')
lua = lua51.LuaRuntime(unpack_returned_tuples=True)
lua.globals().BLOCK = src[a:b]
print(lua.execute(r'''
local errs, said, hooks, problems, out = {}, {}, {}, 0, {}
local function P(s) out[#out + 1] = s end
local function Bad(s) problems = problems + 1 P("  PROBLEM: " .. s) end
local fight, clock = false, 100
local function obj(name)
  local o = { _name = name, _shown = true, _pts = {} }
  return setmetatable(o, { __index = function(t, k)
    if type(k) == "string" and (k:sub(1, 1) == "_" or k:match("^%l")) then return nil end
    if k == "Show" then return function(s) s._shown = true end end
    if k == "Hide" then return function(s) s._shown = false end end
    if k == "IsShown" then return function(s) return s._shown end end
    if k == "SetText" then return function(s, v) s._text = v end end
    if k == "SetTexture" then return function(s, v) s._tex = v end end
    if k == "SetTextColor" then return function(s, r, g, b) s._col = ("%.2f %.2f %.2f"):format(r, g, b) end end
    if k == "SetScript" then return function(s, n, fn) s["_" .. n] = fn end end
    if k == "ClearAllPoints" then return function(s) s._pts = {} end end
    if k == "SetPoint" then return function(s, p, rel, rp, x, y) s._pts[#s._pts + 1] = { p, rel, rp, x, y } s._y = y end end
    if k == "SetSize" then return function(s, w, h) s._w, s._h = w, h end end
    if k == "SetHeight" then return function(s, h) s._h = h end end
    if k == "SetWidth" then return function(s, w) s._w = w end end
    if k == "SetRotation" then return function(s, r) s._rot = r end end
    if k == "GetNumLines" then return function(s) return (s._text and #s._text > 24) and 2 or 1 end end
    if k == "GetRight" then return function() return 1400 end end
    if k == "GetTop" then return function() return 800 end end
    if k == "CreateTexture" or k == "CreateFontString" then return function() return obj() end end
    return function() end
  end })
end
function CreateFrame(kind, name) local f = obj(name) if name then _G[name] = f end return f end
UIParent = obj("UIParent")
function Plain(v) return v end
function Num(v) return type(v) == "number" and v or nil end
function Str(v) return type(v) == "string" and v ~= "" and v or nil end
function Now() return clock end
floor = math.floor
function InCombatLockdown() return fight end
local zone = "Desolace"
function GetRealZoneText() return zone end
function GetQuestDifficultyColor(level) if level >= 50 then return { r = 1, g = 0.1, b = 0.1 } end return { r = 1, g = 0.82, b = 0 } end
local found = false
O = { commands = {}, Print = function(m) said[#said + 1] = m end, On = function(e, fn) hooks[e] = hooks[e] or {} table.insert(hooks[e], fn) end,
  Try = function(l, fn, ...) local ok, e = pcall(fn, ...) if not ok then errs[#errs + 1] = l .. ": " .. tostring(e) end end }
-- the quest log
local LOG = {
  { id = 1, title = "Bring Me His Head", level = 44, zone = "Desolace", objs = { { text = "Kilgar's Head: 0/1", type = "item", numFulfilled = 0, numRequired = 1 } } },
  { id = 2, title = "A Small Favor", level = 43, zone = "Feralas", objs = { { text = "0/1 Mooncap", type = "object", numFulfilled = 0, numRequired = 1 } } },
  { id = 3, title = "The Star, the Hand and the Heart", level = 44, zone = "Desolace", objs = {
      { text = "Star of Xil'yeh: 0/1", type = "item", numFulfilled = 0, numRequired = 1 }, { text = "Hand of Dagun: 1/1", type = "item", numFulfilled = 1, numRequired = 1, finished = true },
      { text = "The Legacy Heart: 0/1", type = "item", numFulfilled = 0, numRequired = 1 } } },
  { id = 4, title = "Metzen the Reindeer", level = 40, zone = "Seasonal", objs = { { text = "Rescue Metzen the Reindeer", type = "event" } } },
  { id = 5, title = "Corruption of Earth and Seed", level = 51, zone = "Maraudon", objs = { { text = "Princess Theradras slain: 0/1", type = "monster", numFulfilled = 0, numRequired = 1 } } },
  { id = 6, title = "Khan Hratha", level = 42, zone = "Desolace", objs = { { text = "Speak with Warug", type = "event" }, { text = "Maraudine Key Fragment: 0/1", type = "item", numFulfilled = 0, numRequired = 1 } } },
  { id = 7, title = "Wound Dressings", level = 40, zone = "Dustwallow", complete = true, objs = { { text = "Mageweave Cloth: 20/20", type = "item", numFulfilled = 20, numRequired = 20, finished = true } } },
  { id = 8, title = "A Letter to Yvette", level = 30, zone = "Undercity", objs = {} },
  { id = 9, title = "Find OOX-22/FE!", level = 45, zone = "Feralas", objs = { { text = "Escort OOX-22/FE to safety", type = "event" } } },
}
Owl = { moreSets = {}, look = { LK = "am_", More = function() return true end, Found = function() return found end, Piece = function() return { obj(), obj() } end },
  ScanQuests = function()
    local list = {}
    for _, q in ipairs(LOG) do list[#list + 1] = { id = q.id, title = q.title, level = q.level, zone = q.zone, complete = q.complete } end
    return { list = list, total = #list }
  end }
C_QuestLog = { GetQuestObjectives = function(id) for _, q in ipairs(LOG) do if q.id == id then return q.objs end end end, GetMaxNumQuestsCanAccept = function() return 40 end }
OwlHUDDB = {}
local toggles = 0
Questie = { db = { profile = { trackerEnabled = true } }, API = { isReady = false } }
QuestieLoader = { ImportModule = function(self, name) return { Toggle = function() toggles = toggles + 1 Questie.db.profile.trackerEnabled = not Questie.db.profile.trackerEnabled end } end }
assert(loadstring(BLOCK))()
local D = Owl.deeds
local function run(sec) for _ = 1, math.floor(sec / 0.05 + 0.5) do clock = clock + 0.05 D.driver._OnUpdate(nil, 0.05) end end
local function rows() local t = {} for _, r in ipairs(D.rows) do if r._shown then t[#t + 1] = r.title._text .. " [" .. tostring(r.medal.icon._tex):gsub("am_deed_", ""):gsub("%.tga", "") .. " " .. tostring(r.along._text) .. (r.check._shown and " done" or "") .. "]" end end return t end
local function card() local c = D.f.card return tostring(c.title._text) .. " [" .. tostring(c.medal.icon._tex):gsub("am_deed_", ""):gsub("%.tga", "") .. "] " .. tostring(c.line._text) end

P("before its pictures are found:")
run(3)
P("  list made: " .. tostring(D.f ~= nil) .. "   Questie's tracker on: " .. tostring(Questie.db.profile.trackerEnabled))
if D.f or toggles ~= 0 then Bad("it stands, or touched Questie, before its pictures are there") end

P("found, Questie not ready yet:")
found = true D.art = nil run(3)
P("  list shown: " .. tostring(D.f and D.f._shown) .. "   Questie's tracker on: " .. tostring(Questie.db.profile.trackerEnabled))
if toggles ~= 0 then Bad("Questie's switch was flipped before Questie was ready") end
Questie.API.isReady = true run(3)
P("  Questie ready: its tracker on: " .. tostring(Questie.db.profile.trackerEnabled) .. "  flips " .. toggles .. "  noted " .. tostring(OwlHUDDB.deeds.took))
if Questie.db.profile.trackerEnabled or toggles ~= 1 then Bad("Questie's tracker was not switched off once") end
run(10) if toggles ~= 1 then Bad("Questie's switch is flipped again and again") end

P("the list, in Desolace:")
P("  card: " .. card())
for _, l in ipairs(rows()) do P("    " .. l) end
P("  head: " .. tostring(D.f.head._text) .. " " .. tostring(D.f.count._text) .. "   fold: " .. (D.f.fold._shown and D.f.fold.text._text or "hidden"))
if not card():find("Bring Me His Head [collect] Kilgar's Head   0/1", 1, true) then Bad("the card is not the first quest of this zone, with its objective") end
local rs = rows()
if #rs ~= 5 then Bad("not five rows: " .. #rs) end
if not (rs[1] or ""):find("The Star, the Hand and the Heart [collect 1/3]", 1, true) then Bad("the second quest of this zone is not the first row, 1/3") end
if not (rs[2] or ""):find("Khan Hratha [multi 0/2]", 1, true) then Bad("a quest to speak and to collect is not the linked stars") end
if D.f.fold.text._text ~= "3 more deeds" then Bad("the fold does not count the rest") end
if D.f.count._text ~= "9 / 40" then Bad("the count is not 9 / 40") end
if D.rows[1]._h ~= 76 * D.S or D.rows[2]._h ~= 56 * D.S then Bad("a long name does not make a taller row") end

P("kinds:")
local kinds = {}
for _, q in ipairs(D.scan.list) do kinds[#kinds + 1] = q.title:sub(1, 14) .. "=" .. q.kind end
P("  " .. table.concat(kinds, ", "))
local want = { "collect", "collect", "collect", "escort", "defeat", "multi", "deliver", "deliver", "escort" }
for i, q in ipairs(D.scan.list) do if q.kind ~= want[i] then Bad(q.title .. " is " .. q.kind .. ", not " .. want[i]) end end
if D.Name("3/8 Deviate Hide") ~= "Deviate Hide" or D.Name("Deviate Hide: 3/8") ~= "Deviate Hide" or D.Name("Deviate Hide (3/8)") ~= "Deviate Hide" or D.Name("Speak with Warug") ~= "Speak with Warug" then Bad("an objective's count is not taken off its name") end

P("all of them: the fold clicked")
D.f.fold._OnClick() run(1)
P("  rows " .. #rows() .. "   fold: " .. (D.f.fold._shown and D.f.fold.text._text or "hidden"))
if #rows() ~= 8 or D.f.fold.text._text ~= "Fewer deeds" then Bad("the fold did not open the rest") end
D.f.fold._OnClick() run(1)
if #rows() ~= 5 then Bad("the fold did not close them") end

P("a click on a row takes that quest in hand; a click on a medal opens its objectives:")
D.rows[2]._OnClick(D.rows[2], "LeftButton") run(1)
P("  card: " .. card() .. "   kept: " .. tostring(OwlHUDDB.deeds.pin))
if not card():find("Khan Hratha [multi] Speak with Warug   0/1   +1", 1, true) then Bad("the clicked quest is not on the card with its first open objective and +1") end
local r1 = D.rows[1]
P("  first row now: " .. tostring(r1.title._text))
r1.medal._OnClick() run(1)
local n = 0 for _, l in ipairs(r1.body.lines) do if l.text._shown then n = n + 1 end end
P("  its body shown=" .. tostring(r1.body._shown) .. " lines " .. n .. "  row picture " .. tostring(r1.back._tex) .. "  body height " .. tostring(r1.body._h))
if not r1.body._shown or n ~= #r1.q.objs or r1.back._tex ~= "am_deed_active.tga" then Bad("the medal did not open the objectives") end
r1._OnClick(r1, "RightButton") run(1)
if r1.body._shown or r1.back._tex ~= "am_deed_row.tga" then Bad("a right click did not close them") end
D.f.card._OnClick() run(1)
P("  the card clicked: its body shown=" .. tostring(D.f.body._shown) .. "  second line: " .. tostring(D.f.body.lines[2] and D.f.body.lines[2].text._text) .. " " .. tostring(D.f.body.lines[2] and D.f.body.lines[2].count._text))
if not D.f.body._shown then Bad("the card did not open its objectives") end

P("an objective moves on another quest (nothing clicked):")
OwlHUDDB.deeds.pin = nil
LOG[5].objs[1].numFulfilled = 1 LOG[5].objs[1].finished = true LOG[5].complete = true
for _, fn in ipairs(hooks.QUEST_LOG_UPDATE) do fn() end run(1)
P("  card: " .. card())
if not card():find("Corruption of Earth and Seed [deliver] Ready to hand in", 1, true) then Bad("the quest that moved is not in hand, ready to hand in") end

P("a fight:")
fight = true run(0.5)
P("  rows " .. #rows() .. "  head shown=" .. tostring(D.f.head._shown) .. "  fold: " .. (D.f.fold._shown and D.f.fold.text._text or "hidden") .. "  card body shown=" .. tostring(D.f.body._shown))
if #rows() ~= 0 or D.f.head._shown or D.f.fold.text._text ~= "8 more deeds" then Bad("in a fight it is not the card and the fold") end
fight = false run(0.5)
if #rows() ~= 5 or not D.f.head._shown then Bad("after the fight the list is not back") end
O.commands.deedsfight() fight = true run(0.5)
if #rows() ~= 5 then Bad("with the fight fold off the list did not stay") end
fight = false O.commands.deedsfight() run(0.5)

P("where a quest is (only what the game says):")
run(1)
P("  no word from the game: compass shown=" .. tostring(D.f.card.compass._shown) .. "  range shown=" .. tostring(D.f.card.range._shown))
if D.f.card.compass._shown or D.f.card.range._shown then Bad("a place was guessed") end
OwlHUDDB.deeds.pin = 1 for _, fn in ipairs(hooks.QUEST_LOG_UPDATE) do fn() end run(1)
C_Map = { GetBestMapForUnit = function() return 1443 end, GetPlayerMapPosition = function() return { x = 0.5, y = 0.5 } end,
  GetWorldPosFromMapPos = function(map, v) return 1, { GetXY = function() return v.x * 4000, v.y * 4000 end } end }
CreateVector2D = function(x, y) return { x = x, y = y } end
C_QuestLog.GetQuestsOnMap = function() return { { questID = 1, x = 0.5, y = 0.47 } } end        -- due north, 120 yards
GetPlayerFacing = function() return 0 end                                                     -- facing north
run(1)
local c = D.f.card
P("  due north, facing north: range '" .. tostring(c.range._text) .. "'  pointer turned " .. string.format("%.2f", c.pointer._rot or -9) .. " (1.57 is straight up)  compass shown=" .. tostring(c.compass._shown))
if c.range._text ~= "120 yd" or math.abs((c.pointer._rot or 0) - math.pi / 2) > 0.01 or not c.compass._shown then Bad("the range or the pointer is wrong") end
GetPlayerFacing = function() return math.pi / 2 end run(1)                                    -- facing west: the quest is to his right
P("  facing west: pointer turned " .. string.format("%.2f", c.pointer._rot or -9) .. " (0 is to the right)")
if math.abs(c.pointer._rot or 9) > 0.01 then Bad("the pointer does not follow the way he faces") end
C_QuestLog.GetQuestsOnMap = function() return {} end run(1)
if c.compass._shown then Bad("the compass stays when the game no longer says where") end

P("the way shown (the game's followed quest):")
local followed, sets = 0, 0
C_SuperTrack = { GetSuperTrackedQuestID = function() return followed end, SetSuperTrackedQuestID = function(id) followed = id sets = sets + 1 end }
OwlHUDDB.deeds.pin = nil for _, fn in ipairs(hooks.QUEST_LOG_UPDATE) do fn() end run(1)
if sets ~= 0 then Bad("a quest is followed that he never clicked") end
local target = D.rows[2].q
D.rows[2]._OnClick(D.rows[2], "LeftButton") run(1)
P("  row clicked: " .. tostring(target.title) .. "  in hand: " .. tostring(D.pin.title) .. "  followed id " .. followed .. "  card says '" .. tostring(c.range._text) .. "' compass=" .. tostring(c.compass._shown))
if followed ~= target.id or D.pin.id ~= target.id then Bad("a click on a row does not follow that quest") end
if c.range._text ~= "followed" or not c.compass._shown or c.pointer._shown then Bad("the card does not say followed (with no place from the game: no pointer)") end
D.f.card._OnClick(D.f.card, "RightButton") run(1)
P("  card right-clicked: followed id " .. followed .. "  kept off: " .. tostring(OwlHUDDB.deeds.wayOff) .. "  compass=" .. tostring(c.compass._shown))
if followed ~= 0 or c.compass._shown or OwlHUDDB.deeds.wayOff ~= true then Bad("a right click on the card does not let it go") end
D.wayAsked = nil run(1)
if followed ~= 0 then Bad("let go by him, it is followed again by itself") end
D.f.card._OnClick(D.f.card, "RightButton") run(1)
if followed ~= target.id or OwlHUDDB.deeds.wayOff ~= nil then Bad("a second right click does not follow it again") end
followed = 0 D.wayAsked = nil run(1)
P("  after a login with nothing followed: followed id " .. followed)
if followed ~= target.id then Bad("the quest he took in hand is not followed again after a login") end
followed = 999 D.wayAsked = nil run(1)
if followed ~= 999 then Bad("another followed quest was taken over") end
local before = D.f.body._shown
D.f.card._OnClick(D.f.card, "LeftButton") run(1)
if D.f.body._shown == before or followed ~= 999 then Bad("a left click on the card no longer opens its objectives only") end
D.f.card._OnClick(D.f.card, "LeftButton") run(1)
C_SuperTrack = nil

P("the game's own quest list:")
local G = CreateFrame("Frame", "ObjectiveTrackerFrame")
G._alpha, G._prot = 1, false
G.SetAlpha = function(self, v) self._alpha = v end
G.IsProtected = function(self) return self._prot end
G.HookScript = function(self, n, fn) self._hook = fn end
G.Show = function(self) self._shown = true if self._hook then self._hook(self) end end
run(1.5)
P("  hers up: the game's shown=" .. tostring(G._shown) .. " alpha " .. G._alpha)
if G._shown or G._alpha ~= 0 then Bad("the game's own list stays over hers") end
G:Show()
if G._shown then Bad("the game shows its list again and it stays") end
fight = true G._prot = true G._shown = true G._alpha = 1 run(1.5)
P("  shown by the game in a fight, protected: shown=" .. tostring(G._shown) .. " alpha " .. G._alpha)
if not G._shown or G._alpha ~= 0 then Bad("in a fight a protected list is hidden by her code, or is still seen") end
fight = false run(1.5)
if G._shown then Bad("after the fight the game's list is not hidden") end
O.commands.deedstoggle() run(1)
P("  hers switched off: the game's shown=" .. tostring(G._shown) .. " alpha " .. G._alpha)
if not G._shown or G._alpha ~= 1 then Bad("hers gone, the game's list is not given back") end
O.commands.deedstoggle() run(3)
if G._shown then Bad("hers back, the game's list is not hidden again") end
ObjectiveTrackerFrame = nil

P("dragged, and put back:")
D.f.card._OnDragStop() P("  kept: " .. tostring(OwlHUDDB.deeds.pos and (OwlHUDDB.deeds.pos[1] .. "," .. OwlHUDDB.deeds.pos[2])))
O.commands.deeds("reset") if OwlHUDDB.deeds.pos then Bad("the place was not forgotten") end

P("switched off, and on:")
local t0 = toggles
O.commands.deedstoggle() run(3)
P("  list shown=" .. tostring(D.f._shown) .. "  Questie's tracker on: " .. tostring(Questie.db.profile.trackerEnabled) .. "  flips " .. toggles)
if D.f._shown or not Questie.db.profile.trackerEnabled or toggles ~= t0 + 1 then Bad("switched off, the list stays or Questie's tracker is not back") end
O.commands.deedstoggle() run(3)
if not D.f._shown or Questie.db.profile.trackerEnabled then Bad("switched on again, it does not stand") end

P("no quests at all, and no Questie:")
LOG = {} Questie = nil for _, fn in ipairs(hooks.QUEST_LOG_UPDATE) do fn() end run(4)
P("  card: " .. card() .. "   rows " .. #rows())
if not card():find("No deeds in hand", 1, true) then Bad("an empty log is not said") end

for _, e in ipairs(errs) do Bad("stopped: " .. e) end
P("problems: " .. problems)
return table.concat(out, "\n")
'''))
