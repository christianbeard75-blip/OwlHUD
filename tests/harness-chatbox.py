# The chat box as one piece (build 277): the typing row, the plate's foot, the grounds, the time before each line.
#   python3 -I tests/harness-chatbox.py
from lupa import lua51
src = open('/home/claude/owlhud/OwlHUD/Owl.lua', encoding='utf-8').read()
a = src.index('-- ---- her chat box ----'); b = src.index('end)() end', a) + len('end)() end')
lua = lua51.LuaRuntime(unpack_returned_tuples=True)
lua.globals().BLOCK = src[a:b]
print(lua.execute(r'''
local errs, said, hooks, problems, out = {}, {}, {}, 0, {}
local function P(s) out[#out + 1] = s end
local function Bad(s) problems = problems + 1 P("  PROBLEM: " .. s) end
local fight = false
local function obj(name)
  local o = { _name = name, _a = 1, _shown = true, _pts = {} }
  return setmetatable(o, { __index = function(t, k)
    if type(k) == "string" and (k:sub(1, 3) == "owl" or k:sub(1, 1) == "_" or k:match("^%l")) then return nil end
    if k == "SetAlpha" then return function(s, v) s._a = v end end
    if k == "Show" then return function(s) s._shown = true end end
    if k == "Hide" then return function(s) s._shown = false end end
    if k == "IsShown" then return function(s) return s._shown end end
    if k == "SetText" then return function(s, v) s._text = v end end
    if k == "SetTexture" then return function(s, v) s._tex = v s._fill = nil end end
    if k == "SetTexCoord" then return function(s, a, b, c, d) s._uv = ("%.3f %.3f %.3f %.3f"):format(a, b, c, d) end end
    if k == "SetParent" then return function(s, par) s._parent = par end end
    if k == "GetParent" then return function(s) return s._parent end end
    if k == "SetFrameStrata" then return function(s, v) s._strata = v end end
    if k == "GetFrameStrata" then return function(s) return s._strata or "LOW" end end
    if k == "EnableMouse" then return function(s, v) s._mouse = v end end
    if k == "SetFont" then return function(s, file, size, flags) s._font = { file, size, flags } return true end end
    if k == "GetFont" then return function(s) local f = s._font or { "Interface\\AddOns\\MelloUI\\Media\\Fonts\\Alegreya\\Alegreya-Regular.ttf", 14, "OUTLINE" } return f[1], f[2], f[3] end end
    if k == "SetColorTexture" then return function(s, r, g, b, a) s._fill = ("%.3f %.3f %.3f %.2f"):format(r, g, b, a or 1) s._tex = nil end end
    if k == "SetTextColor" then return function(s, r, g, b) s._col = ("%.2f %.2f %.2f"):format(r, g, b) end end
    if k == "SetScript" then return function(s, n, fn) s["_" .. n] = fn end end
    if k == "IsMouseOver" then return function() return false end end
    if k == "ClearAllPoints" then return function(s) s._pts = {} end end
    if k == "SetPoint" then return function(s, p, rel, rp, x, y) s._pts[#s._pts + 1] = { p, rel, rp, x, y } end end
    if k == "GetNumPoints" then return function(s) return #s._pts end end
    if k == "GetPoint" then return function(s, i) return unpack(s._pts[i]) end end
    if k == "SetSize" then return function(s, w, h) s._w, s._h = w, h end end
    if k == "GetSize" then return function(s) return s._w or 32, s._h or 32 end end
    if k == "SetHeight" then return function(s, h) s._h = h end end
    if k == "GetHeight" then return function(s) return s._h or 32 end end
    if k == "GetScale" then return function(s) return 1 end end
    if k == "GetLeft" then return function(s) return 31 end end
    if k == "GetBottom" then return function(s) return 80 end end
    if k == "GetWidth" then return function(s) return s._w or 400 end end
    if k == "GetFrameLevel" then return function() return 1 end end
    if k == "CreateTexture" or k == "CreateFontString" then return function() return obj() end end
    return function() end
  end })
end
local function pts(o)
  local t = {}
  for _, p in ipairs(o._pts) do t[#t + 1] = tostring(p[1]) .. ">" .. tostring(type(p[2]) == "table" and p[2]._name or p[2]) .. "." .. tostring(p[3]) .. " " .. tostring(p[4]) .. "," .. tostring(p[5]) end
  return table.concat(t, " | ")
end
function CreateFrame(kind, name) local f = obj(name) if name then _G[name] = f end return f end
UIParent = obj("UIParent")
NUM_CHAT_WINDOWS = 2
for i = 1, 2 do
  local n = "ChatFrame" .. i
  _G[n] = obj(n) _G[n .. "ButtonFrame"] = obj()
  local tab = obj(n .. "Tab") rawset(tab, "Text", obj()) _G[n .. "Tab"] = tab
  local box = obj(n .. "EditBox") box._shown = false box._kind = "SAY"
  box._pts = { { "TOPLEFT", _G[n], "BOTTOMLEFT", -5, -2 }, { "TOPRIGHT", _G[n], "BOTTOMRIGHT", 5, -2 } }
  rawset(box, "GetChatType", function(s) return s._kind end)
  _G[n .. "EditBox"] = box
end
ChatFrame2._shown = false
ChatFrameMenuButton = obj("ChatFrameMenuButton")
ChatFrameMenuButton._pts = { { "BOTTOM", ChatFrame1ButtonFrame, "BOTTOM", 0, 4 } }
local HIDDEN = obj("MelloUIHidden") HIDDEN._shown = false
ChatFrameMenuButton._parent, ChatFrameMenuButton._shown, ChatFrameMenuButton._mouse = HIDDEN, true, false     -- as MelloUI keeps it: a hidden frame's child
ChatTypeInfo = { SAY = { r = 1, g = 1, b = 1 }, PARTY = { r = 0.67, g = 0.67, b = 1 } }
function Plain(v) return v end
function Num(v) return type(v) == "number" and v or nil end
floor = math.floor
function InCombatLockdown() return fight end
function UnitName() return "Owlishi" end
function UnitGUID() return "Player-91-0ABC" end
function GetChatWindowInfo(i) return "Chat " .. i end
unpack = unpack or table.unpack
local CV = { showTimestamps = "none", timeMgrUseMilitaryTime = "0" }
function GetCVar(n) return CV[n] end
function SetCVar(n, v) CV[n] = v end
TIMESTAMP_FORMAT_HHMM, TIMESTAMP_FORMAT_HHMM_24HR = "%I:%M ", "%H:%M "
C_AddOns = { IsAddOnLoaded = function() return false end }
local opened, shortcuts, found, found7, found8 = {}, 0, false, false, false
ChatFrameUtil = { OpenChat = function(text, f) opened[#opened + 1] = tostring(text) .. "@" .. tostring(f and f._name) end }
O = { commands = {}, Print = function(m) said[#said + 1] = m end, On = function(e, fn) hooks[e] = hooks[e] or {} table.insert(hooks[e], fn) end,
  Try = function(l, fn, ...) local ok, e = pcall(fn, ...) if not ok then errs[#errs + 1] = l .. ": " .. tostring(e) end end }
local pieces = {}
Owl = { moreSets = {}, emo = { Refresh = function() end },
  wheel = { Shortcuts = function() shortcuts = shortcuts + 1 end, EmoteLit = function() end },
  look = { LK = "am_", More = function() return true end, Midnight = function() return true end,
    Found = function(set) if set.sound == "art7" then return found7 end if set.sound == "art8" then return found8 end return found end,
    Piece = function(f, box, skin) local list = { obj("piece:" .. skin), obj("piece:" .. skin) } pieces[skin] = list return list end } }
OwlHUDDB = { tidy = true, xpOwn = true, chat = { on = true, tabs = "had them" } }
local MELLOCHAT, mello = { tabsOnMouseover = false, editBoxTop = true }, {}
local padUI = false
MelloUI = { Safe = { GamepadUI = function() return padUI end }, ForgetPosition = function() end, SavePosition = function() end }
local MELLOFONTS, fontsOn = { fontChatText = "Interface\\AddOns\\MelloUI\\Media\\Fonts\\Alegreya\\Alegreya-Regular.ttf", fontChatParchment = "Interface\\AddOns\\MelloUI\\Media\\Fonts\\Alegreya\\Alegreya-SemiBold.ttf" }, false
function MelloUI:GetModuleDB(name) if name == "Chat" then return MELLOCHAT end if name == "Fonts" then return MELLOFONTS end end
function MelloUI:IsModuleEnabled(name) return name == "Fonts" and fontsOn end
function FCF_SetChatWindowFontSize(_, f, size) local file, _, flags = f:GetFont() f:SetFont(file, size, flags) end
function MelloUI:NotifySettingChanged(module, key, value)
  if module == "Fonts" then MELLOFONTS[key] = value mello[#mello + 1] = "Fonts." .. key .. "=" .. tostring(value):match("[^\\\\]+$") return end
  if module ~= "Chat" then return end
  mello[#mello + 1] = key .. "=" .. tostring(value)
  if key == "timestamps" then CV.showTimestamps = value else MELLOCHAT[key] = value end
  if key == "editBoxTop" and value == false then           -- its own handler puts the typing boxes back under the chat
    for i = 1, 2 do local box, f = _G["ChatFrame" .. i .. "EditBox"], _G["ChatFrame" .. i] box._pts = { { "TOPLEFT", f, "BOTTOMLEFT", -5, -2 }, { "TOPRIGHT", f, "BOTTOMRIGHT", 5, -2 } } end
  end
end
assert(loadstring(BLOCK))()
local C = Owl.chat
local function ticks(n) for _ = 1, n do C.Tick() end end
local function shown(list) local n = 0 for _, t in ipairs(list or {}) do if t._shown then n = n + 1 end end return n end
for _, fn in ipairs(hooks.PLAYER_LOGIN) do fn() end

P("her chat goes on (Royal Amethyst's expansion there, her own experience bar on):")
ticks(40)
local p, r = OwlHUDChatPlate, rawget(_G, "OwlHUDChatRow")
P("  plate: " .. pts(p))
if not pts(p):find("BOTTOMRIGHT>ChatFrame1.BOTTOMRIGHT 12,-78", 1, true) then Bad("the plate's foot is not 78 under the chat") end
if not r or not r._shown then Bad("no typing row") else
  P("  row: " .. pts(r) .. "   pill '" .. tostring(r.pick.text._text) .. "' " .. tostring(r.pick.text._col) .. "   hint shown=" .. tostring(r.entry.hint._shown))
  if r.pick.text._text ~= "Say" then Bad("the pill does not say Say") end
end
P("  typing box: " .. pts(ChatFrame1EditBox) .. "  height " .. tostring(ChatFrame1EditBox._h))
if not pts(ChatFrame1EditBox):find("TOPLEFT>ChatFrame1.BOTTOMLEFT 68,-15", 1, true) or ChatFrame1EditBox._h ~= 28 then Bad("the typing box is not on her line") end
if not pts(ChatFrame2EditBox):find("TOPLEFT>ChatFrame2.BOTTOMLEFT 68,-15", 1, true) then Bad("the second window's typing box is not on her line") end
P("  game's menu button: " .. pts(ChatFrameMenuButton) .. "  alpha " .. ChatFrameMenuButton._a)
if not pts(ChatFrameMenuButton):find("TOPLEFT", 1, true) or ChatFrameMenuButton._a ~= 0 then Bad("the game's menu button is not over her pill, clear") end
P("  its parent: " .. tostring(ChatFrameMenuButton._parent == r.pick and "her pill" or (ChatFrameMenuButton._parent and ChatFrameMenuButton._parent._name)) .. "  layer " .. tostring(ChatFrameMenuButton._strata) .. "  mouse " .. tostring(ChatFrameMenuButton._mouse) .. "  shown " .. tostring(ChatFrameMenuButton._shown))
if ChatFrameMenuButton._parent ~= r.pick or ChatFrameMenuButton._strata ~= "MEDIUM" or ChatFrameMenuButton._mouse ~= true then Bad("the game's menu button is not her pill's child with the mouse") end
ChatFrameMenuButton._parent = HIDDEN ticks(2)
if ChatFrameMenuButton._parent ~= r.pick then Bad("taken back by another hand, it was not fetched again") end
P("  MelloUI asked: " .. table.concat(mello, ", ") .. "   kept to give back: editBoxTop " .. tostring(OwlHUDDB.chat.theirTop and OwlHUDDB.chat.theirTop[1]))
if MELLOCHAT.editBoxTop ~= false then Bad("MelloUI's Input Box On Top was not switched off") end
P("  the time before each line: showTimestamps='" .. CV.showTimestamps .. "'  noted: " .. tostring(OwlHUDDB.chat.stamped) .. "  how: " .. tostring(OwlHUDDB.chat.stampsHow))
if CV.showTimestamps ~= "%I:%M " then Bad("the time was not switched on") end
P("  for her experience bar: boxedXP=" .. tostring(C.boxedXP) .. "   Emotes shortcut asked to step aside: " .. shortcuts .. " time; rowUp=" .. tostring(C.rowUp))
if C.boxedXP ~= true or shortcuts < 1 then Bad("the experience bar or the Emotes shortcut was not told") end
local g, want = C.Ground()
P("  ground: " .. g .. " (asked for " .. want .. ", the new pictures not found yet)   pieces shown: chat " .. shown(pieces.chat))
if g ~= "a" or want ~= "b" then Bad("without its picture the ground is not A") end

P("typing, to the party:")
ChatFrame1EditBox._shown, ChatFrame1EditBox._kind = true, "PARTY" ticks(2)
P("  pill '" .. tostring(r.pick.text._text) .. "' " .. tostring(r.pick.text._col) .. "   hint shown=" .. tostring(r.entry.hint._shown))
if r.pick.text._text ~= "Party" or r.entry.hint._shown then Bad("the pill or the hint did not follow the typing") end
ChatFrame1EditBox._shown = false ticks(2)
if not r.entry.hint._shown then Bad("the hint did not come back") end

P("a click on her line, and on her emote button:")
r.entry._OnClick() P("  opened: " .. table.concat(opened, ", "))
if #opened ~= 1 then Bad("the click did not open the typing box") end
padUI = true r.entry._OnClick() padUI = false
P("  with the game's pad UI up: opened " .. #opened .. " in all")
if #opened ~= 1 then Bad("with the pad UI up her code opened the chat line") end
local was = OwlHUDDB.emoFold
r.emo._OnClick() ticks(1)
P("  emotes folded: " .. tostring(was) .. " -> " .. tostring(OwlHUDDB.emoFold) .. "   button lit=" .. tostring(r.emo.lit) .. " picture " .. tostring(r.emo.rim._tex))
if (OwlHUDDB.emoFold and true or false) == (was and true or false) then Bad("the emote button did nothing") end

P("the colour:")
found = true C.grounds = nil ticks(1)
g = C.Ground()
P("  with the new pictures found: " .. g .. "   pieces shown: chat " .. shown(pieces.chat) .. ", chat_b " .. shown(pieces.chat_b))
if g ~= "b" or shown(pieces.chat) ~= 0 or shown(pieces.chat_b) ~= 2 then Bad("Midnight Blue did not take the plate") end
O.commands.chatground() ticks(1) P("  /owl chatground: " .. tostring(said[#said]) .. "   chat_b " .. shown(pieces.chat_b) .. ", chat_c " .. shown(pieces.chat_c))
if shown(pieces.chat_c) ~= 2 or shown(pieces.chat_b) ~= 0 then Bad("Twilight Glass did not take the plate") end
O.commands.chatground() ticks(1) P("  again: " .. tostring(said[#said]) .. "   chat " .. shown(pieces.chat))
O.commands.chatground("b") ticks(1) P("  /owl chatground b: " .. tostring(said[#said]))
if OwlHUDDB.chat.ground ~= "b" or shown(pieces.chat_b) ~= 2 then Bad("the colour was not set by its letter") end

P("the winged frame (its pictures found at the next start of the game):")
found7 = true C.wingArt = nil ticks(2)
P("  plate: " .. pts(p) .. "   frame pieces shown " .. shown(p.wing or {}) .. "   old pictures shown: chat " .. shown(pieces.chat) .. ", chat_b " .. shown(pieces.chat_b))
P("  ground: " .. tostring(p.bg._fill) .. " alpha " .. tostring(p.bg._a) .. " at " .. pts(p.bg) .. "   star line shown=" .. tostring(p.stars and p.stars._shown) .. "   line under the tabs shown=" .. tostring(p.under and p.under._shown))
if not pts(p):find("TOPLEFT>ChatFrame1.TOPLEFT -12,38", 1, true) then Bad("the plate did not rise for the star line") end
if shown(p.wing or {}) ~= 2 or shown(pieces.chat_b) ~= 0 or shown(pieces.chat) ~= 0 then Bad("the frame is not alone on the plate") end
if (p.bg._fill ~= "0.054 0.112 0.270 0.90" and p.bg._tex ~= "am_chat_b.tga") or p.bg._a ~= 1 or not pts(p.bg):find("2.5,-2.5", 1, true) then Bad("the ground under the frame is not Midnight Blue tucked under the rim") end
P("  pill: new picture shown " .. shown(r.pick.skin2 or {}) .. ", old " .. shown(r.pick.skin) .. ", her own arrow shown=" .. tostring(r.pick.arrow._shown))
if shown(r.pick.skin2 or {}) ~= 2 or shown(r.pick.skin) ~= 0 or r.pick.arrow._shown then Bad("the pill does not wear its new picture") end
-- (282) the starry ground: the old panel's own, where its picture is there
found = true C.skyArt = nil O.commands.chatground("a") ticks(1) O.commands.chatground("b") ticks(1)
P("  the starry ground, B: picture " .. tostring(p.bg._tex) .. "  piece " .. tostring(p.bg._uv) .. "  plain colour: " .. tostring(p.bg._fill))
if p.bg._tex ~= "am_chat_b.tga" or p.bg._fill then Bad("Midnight Blue's ground is not the starry picture") end
do
  local u0, u1, v0, v1 = tostring(p.bg._uv):match("([%d%.]+) ([%d%.]+) ([%d%.]+) ([%d%.]+)")
  u0, u1, v0, v1 = tonumber(u0), tonumber(u1), tonumber(v0), tonumber(v1)
  local shape = ((u1 - u0) * 1024) / ((v1 - v0) * 512)              -- the piece's shape, in the picture's pixels
  local plate = (ChatFrame1:GetWidth() + 24 - 5) / (ChatFrame1:GetHeight() + 31 + 7 + 78 - 5)             -- the plate's, less the rim
  P(("  the piece's shape %.2f, the plate's %.2f; it lies %d to %d across and %d to %d down the picture"):format(shape, plate, u0 * 1024, u1 * 1024, v0 * 512, v1 * 512))
  if math.abs(shape - plate) > 0.03 then Bad("the stars would be stretched") end
  if u0 * 1024 < 30 or u1 * 1024 > 994 or v0 * 512 < 88 or v1 * 512 > 492 then Bad("the piece reaches the picture's border or its header line") end
end
O.commands.chatground("a") ticks(1)
if p.bg._tex ~= "am_chat.tga" then Bad("Original Navy's ground is not the starry picture") end
O.commands.chatground("c") ticks(1)
if p.bg._tex ~= "am_chat_c.tga" then Bad("Twilight Glass's ground is not the starry picture") end
O.commands.chatground("b") ticks(1)
found = false C.grounds = nil C.skyArt = nil O.commands.chatground("a") ticks(1) O.commands.chatground("b") ticks(1)
P("  without the pictures of 277, B: picture " .. tostring(p.bg._tex) .. "  plain colour: " .. tostring(p.bg._fill))
if p.bg._tex or p.bg._fill ~= "0.054 0.112 0.270 0.90" then Bad("without its picture B is not the plain colour") end
O.commands.chatground() ticks(1) P("  /owl chatground: " .. tostring(said[#said]) .. "  ground " .. tostring(p.bg._fill))
if p.bg._fill ~= "0.100 0.150 0.220 0.58" then Bad("Twilight Glass is not a colour under the frame") end
O.commands.chatground() ticks(1) P("  again: " .. tostring(said[#said]) .. "  ground " .. tostring(p.bg._fill))
O.commands.chatground("b") ticks(1)
O.commands.chatwings() ticks(1)
P("  /owl chatwings (off): " .. tostring(said[#said]) .. "   plate " .. pts(p):sub(1, 40) .. "  frame pieces shown " .. shown(p.wing) .. "  chat " .. shown(pieces.chat) .. "  ground alpha " .. tostring(p.bg._a) .. "  pill old " .. shown(r.pick.skin))
if shown(p.wing) ~= 0 or shown(pieces.chat) ~= 2 or p.bg._a ~= 0 or not pts(p):find("-12,31", 1, true) or p.stars._shown or shown(r.pick.skin) ~= 2 then Bad("the first frame did not come back whole") end
O.commands.chatwings() ticks(1)
P("  on again: " .. tostring(said[#said]) .. "   frame pieces shown " .. shown(p.wing) .. "  ground " .. tostring(p.bg._fill) .. " alpha " .. tostring(p.bg._a))
if shown(p.wing) ~= 2 or p.bg._a ~= 1 or shown(pieces.chat) ~= 0 then Bad("the winged frame did not come back") end
found7 = false C.wingArt = nil OwlHUDDB.chat.wings = nil ticks(1) found = true C.grounds = nil ticks(1)

P("her letters (Lexend, found at the next start of the game):")
local function fnt(o) local f, sz, fl = o:GetFont() return tostring(f):match("[^\\\\]+$") .. " " .. tostring(sz) .. " " .. tostring(fl) end
ticks(12)
P("  before it is found: lines " .. fnt(ChatFrame1))
if not fnt(ChatFrame1):find("Alegreya", 1, true) then Bad("the letters were changed before the file was found") end
found8 = true C.fontArt = nil ticks(12)
P("  lines " .. fnt(ChatFrame1) .. "   typing " .. fnt(ChatFrame1EditBox) .. "   tab " .. fnt(ChatFrame1Tab.Text) .. "   pill " .. fnt(r.pick.text) .. "   hint " .. fnt(r.entry.hint))
if fnt(ChatFrame1) ~= "Lexend-Regular.ttf 12.6 OUTLINE" then Bad("the lines are not in Lexend at nine tenths") end
if not fnt(ChatFrame2):find("Lexend", 1, true) or not fnt(ChatFrame1Tab.Text):find("Lexend-Regular.ttf 12.04", 1, true) or fnt(r.pick.text):sub(1, 22) ~= "Lexend-Regular.ttf 9.5" then Bad("the second window, a tab or the pill is not in Lexend") end
ChatFrame1:SetFont("Interface\\AddOns\\OwlHUD\\Media\\Fonts\\Lexend-Regular.ttf", 14, "OUTLINE") ticks(12)
P("  the game's size setting puts the lines at 14: a second on " .. fnt(ChatFrame1))
if fnt(ChatFrame1) ~= "Lexend-Regular.ttf 12.6 OUTLINE" then Bad("a size set by the game was not brought back") end
ChatFrame1:SetFont("Fonts\\FRIZQT__.TTF", 16, "") ticks(12)
P("  another hand sets another font at 16: a second on " .. fnt(ChatFrame1))
if fnt(ChatFrame1) ~= "Lexend-Regular.ttf 14.4 " then Bad("another hand's size was not followed") end
O.commands.chatfont() ticks(12)
P("  /owl chatfont (off): " .. tostring(said[#said]) .. "   lines " .. fnt(ChatFrame1) .. "   tab " .. fnt(ChatFrame1Tab.Text) .. "   pill " .. fnt(r.pick.text))
if fnt(ChatFrame1) ~= "FRIZQT__.TTF 16 " or not fnt(ChatFrame1Tab.Text):find("Alegreya", 1, true) then Bad("the letters were not given back") end
O.commands.chatfont() ticks(12)
P("  on again: " .. tostring(said[#said]) .. "   lines " .. fnt(ChatFrame1))
if not fnt(ChatFrame1):find("Lexend", 1, true) then Bad("Lexend did not come back") end

P("her letters where MelloUI's Fonts module dresses the chat windows:")
O.commands.chatfont() ticks(12)                 -- off, everything given back
ChatFrame1._font, ChatFrame2._font, ChatFrame1EditBox._font = nil, nil, nil
fontsOn = true mello = {}
O.commands.chatfont() ticks(12)
P("  asked of MelloUI: " .. table.concat(mello, ", "))
P("  its faces now: text " .. tostring(MELLOFONTS.fontChatText):match("[^\\\\]+$") .. ", parchment " .. tostring(MELLOFONTS.fontChatParchment):match("[^\\\\]+$") .. "   kept to give back: " .. tostring(OwlHUDDB.chat.theirFont and OwlHUDDB.chat.theirFont[1]):match("[^\\\\]+$"))
P("  the window itself (left to MelloUI): " .. fnt(ChatFrame1) .. "   typing " .. fnt(ChatFrame1EditBox) .. "   tab " .. fnt(ChatFrame1Tab.Text))
if not tostring(MELLOFONTS.fontChatText):find("Lexend", 1, true) or not tostring(MELLOFONTS.fontChatParchment):find("Lexend", 1, true) then Bad("MelloUI's chat faces were not set to Lexend") end
if fnt(ChatFrame1) ~= "Alegreya-Regular.ttf 13 OUTLINE" then Bad("the window was touched, or its size is not 13") end
if not fnt(ChatFrame1Tab.Text):find("Lexend", 1, true) then Bad("the tab lost Lexend") end
ChatFrame1:SetFont("x\\Alegreya-Regular.ttf", 14, "OUTLINE") ticks(12)
if fnt(ChatFrame1) ~= "Alegreya-Regular.ttf 13 OUTLINE" then Bad("a size put back at 14 was not brought to 13 again") end
local n = #mello ticks(40)
if #mello ~= n then Bad("MelloUI is asked again and again") end
O.commands.chatfont() ticks(12)
P("  /owl chatfont (off): text " .. tostring(MELLOFONTS.fontChatText):match("[^\\\\]+$") .. ", parchment " .. tostring(MELLOFONTS.fontChatParchment):match("[^\\\\]+$") .. "   window " .. fnt(ChatFrame1) .. "   kept: " .. tostring(OwlHUDDB.chat.theirFont))
if not tostring(MELLOFONTS.fontChatText):find("Alegreya-Regular", 1, true) or not tostring(MELLOFONTS.fontChatParchment):find("SemiBold", 1, true) or fnt(ChatFrame1) ~= "Alegreya-Regular.ttf 14 OUTLINE" or OwlHUDDB.chat.theirFont then Bad("MelloUI's faces or the size were not given back") end
O.commands.chatfont() ticks(12)
if not tostring(MELLOFONTS.fontChatText):find("Lexend", 1, true) then Bad("Lexend did not come back through MelloUI") end

P("her experience bar switched off, then the chat set free:")
OwlHUDDB.xpOwn = false ticks(1) P("  plate: " .. pts(p) .. "  boxedXP=" .. tostring(C.boxedXP))
if not pts(p):find("12,-46", 1, true) or C.boxedXP then Bad("without her bar the foot is not 46 under") end
OwlHUDDB.xpOwn = true OwlHUDDB.chat.free = true ticks(1)
if not pts(p):find("12,-46", 1, true) or C.boxedXP then Bad("with the chat set free the bar is still taken into the box") end
OwlHUDDB.chat.free = nil ticks(1)

P("/owl chatbox (off), in a fight, then the fight over:")
fight = true O.commands.chatbox() ticks(2)
P("  " .. tostring(said[#said]))
P("  in the fight: row shown=" .. tostring(r._shown) .. "  plate " .. pts(p) .. "  typing box still " .. pts(ChatFrame1EditBox):sub(1, 36))
if r._shown or not pts(p):find("12,-11", 1, true) then Bad("the box did not open up") end
fight = false ticks(2)
P("  after it: typing box " .. pts(ChatFrame1EditBox) .. "  height " .. tostring(ChatFrame1EditBox._h) .. "   menu button " .. pts(ChatFrameMenuButton) .. "   MelloUI editBoxTop=" .. tostring(MELLOCHAT.editBoxTop))
if not pts(ChatFrame1EditBox):find("-5,-2", 1, true) or ChatFrame1EditBox._h ~= 32 then Bad("the typing box was not given back") end
if not pts(ChatFrameMenuButton):find("BOTTOM>", 1, true) or ChatFrameMenuButton._parent ~= HIDDEN or ChatFrameMenuButton._strata ~= "LOW" then Bad("the menu button was not given back (place, parent, layer)") end
if MELLOCHAT.editBoxTop ~= true or OwlHUDDB.chat.theirTop ~= nil then Bad("MelloUI's Input Box On Top was not given back") end
O.commands.chatbox() ticks(40)
P("  on again: row shown=" .. tostring(r._shown) .. "  typing box " .. pts(ChatFrame1EditBox):sub(1, 36) .. "  MelloUI editBoxTop=" .. tostring(MELLOCHAT.editBoxTop))
if not r._shown or MELLOCHAT.editBoxTop ~= false then Bad("the box did not close up again") end

P("the time before each line:")
O.commands.chatstamps() P("  off: showTimestamps='" .. CV.showTimestamps .. "'  " .. tostring(said[#said]):sub(1, 60))
if CV.showTimestamps ~= "none" then Bad("the time was not switched off") end
CV.showTimestamps = "%H:%M:%S " O.commands.chatstamps()
P("  his own format picked meanwhile, on: showTimestamps='" .. CV.showTimestamps .. "'  noted: " .. tostring(OwlHUDDB.chat.stamped))
if CV.showTimestamps ~= "%H:%M:%S " or OwlHUDDB.chat.stamped then Bad("his own format was touched") end
O.commands.chatstamps() if CV.showTimestamps ~= "%H:%M:%S " then Bad("his own format was switched off") end
CV.showTimestamps = "none" CV.timeMgrUseMilitaryTime = "1" O.commands.chatstamps()
P("  a 24-hour clock: showTimestamps='" .. CV.showTimestamps .. "'")
if CV.showTimestamps ~= "%H:%M " then Bad("the 24-hour clock was not followed") end

P("her chat switched off:")
OwlHUDDB.chat.on = false ticks(2)
P("  row shown=" .. tostring(r._shown) .. "  typing box " .. pts(ChatFrame1EditBox) .. "  time '" .. CV.showTimestamps .. "'  MelloUI editBoxTop=" .. tostring(MELLOCHAT.editBoxTop) .. "  rowUp=" .. tostring(C.rowUp))
if r._shown or not pts(ChatFrame1EditBox):find("-5,-2", 1, true) or CV.showTimestamps ~= "none" or MELLOCHAT.editBoxTop ~= true then Bad("not everything was given back") end
P("  letters: lines " .. fnt(ChatFrame1) .. "   typing " .. fnt(ChatFrame1EditBox))
if fnt(ChatFrame1):find("Lexend", 1, true) or fnt(ChatFrame1EditBox):find("Lexend", 1, true) then Bad("her letters stayed on the game's chat after hers was switched off") end
if tostring(MELLOFONTS.fontChatText):find("Lexend", 1, true) then Bad("MelloUI's chat face stayed Lexend after her chat was switched off") end

P("without MelloUI, and without the game's menu button:")
MelloUI = nil ChatFrameMenuButton = nil OwlHUDDB.chat.on = true C.theirTop = nil ticks(45)
P("  row shown=" .. tostring(r._shown) .. "  typing box " .. pts(ChatFrame1EditBox):sub(1, 36) .. "  how MelloUI answered: " .. tostring(C.theirTop))
if not r._shown or not pts(ChatFrame1EditBox):find("68,-15", 1, true) then Bad("without MelloUI the box does not close up") end

for _, e in ipairs(errs) do Bad("stopped: " .. e) end
P("problems: " .. problems)
return table.concat(out, "\n")
'''))
