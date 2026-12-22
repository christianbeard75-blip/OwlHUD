# Her chat box (build 207). Reads the block from Owl.lua itself.
from lupa import lua51
src = open('/home/claude/owlhud/OwlHUD/Owl.lua', encoding='utf-8').read()
a = src.index('-- ---- her chat box ----'); b = src.index('end)() end', a) + len('end)() end')
lua = lua51.LuaRuntime(unpack_returned_tuples=True)
lua.globals().BLOCK = src[a:b]
print(lua.execute(r'''
local errs, said, hooks, mouse = {}, {}, {}, false
local function obj(name)
  local o = { _name = name, _a = 1, _shown = true }
  return setmetatable(o, { __index = function(t, k)
    if type(k) == "string" and (k:sub(1, 3) == "owl" or k:sub(1, 1) == "_" or k:match("^%u") and not k:match("^Set") and not k:match("^Get") and not k:match("^Is") and not k:match("^Create") and not k:match("^Clear") and not k:match("^Show") and not k:match("^Hide") and not k:match("^Enable")) then return nil end
    if k == "SetAlpha" then return function(s, v) s._a = v end end
    if k == "Show" then return function(s) s._shown = true end end
    if k == "Hide" then return function(s) s._shown = false end end
    if k == "IsShown" then return function(s) return s._shown end end
    if k == "SetTextColor" then return function(s, r, g, b) s._col = ("%.2f %.2f %.2f"):format(r, g, b) end end
    if k == "SetScript" then return function(s, n, fn) s["_" .. n] = fn end end
    if k == "IsMouseOver" then return function() return mouse end end
    if k == "SetPoint" then return function(s, p, rel, _, x, y) s._on = rel and rel._name s._at = tostring(p) .. " " .. tostring(x) .. " " .. tostring(y) if p == "BOTTOMLEFT" then s._l, s._b = x, y end end end
    if k == "SetSize" then return function(s, w, h) s._size = w .. "x" .. h s._w, s._h = w, h end end
    if k == "SetScale" then return function(s, v) s._scale = v end end
    if k == "GetScale" then return function(s) return s._scale or 0.5 end end
    if k == "GetLeft" then return function(s) return s._l or 308 end end
    if k == "GetBottom" then return function(s) return s._b or 252 end end
    if k == "GetWidth" then return function(s) return s._w or 430 end end
    if k == "GetHeight" then return function(s) return s._h or 120 end end
    if k == "CreateTexture" or k == "CreateFontString" then return function() return obj() end end
    return function() end
  end })
end
function CreateFrame(kind, name) local f = obj(name) if name then _G[name] = f end return f end
UIParent = obj("UIParent")
NUM_CHAT_WINDOWS = 2
for i = 1, 2 do
  local n = "ChatFrame" .. i
  _G[n] = obj(n) _G[n .. "Background"] = obj() _G[n .. "TopTexture"] = obj() _G[n .. "ButtonFrame"] = obj()
  local tab = obj(n .. "Tab") rawset(tab, "Left", obj()) rawset(tab, "Text", obj()) _G[n .. "Tab"] = tab _G[n .. "TabMiddle"] = obj()
  _G[n .. "EditBox"] = obj(n .. "EditBox") _G[n .. "EditBoxLeft"] = obj()
end
ChatFrame2._shown = false
ChatFrameMenuButton = obj()
function Plain(v) return v end
function InCombatLockdown() return false end
function UnitName() return "Owlishi" end
function UnitGUID() return "Player-91-0ABC" end
sized = {}
opened, groups = {}, {}
function GetChatWindowInfo(i) if i == 1 then return "General", 14, 1, 1, 1, 1, true, false, true end if i == 2 then return "Combat Log", 14, 1, 1, 1, 1, false, false, true end return "Chat " .. i end
function FCF_OpenNewWindow(name) opened[#opened + 1] = name local f = { _name = name } return f end
function ChatFrame_RemoveAllMessageGroups(f) groups[f._name] = {} end
function ChatFrame_AddMessageGroup(f, g) table.insert(groups[f._name], g) end
function FCF_SelectDockFrame(f) picked = f._name end
function FCF_SetChatWindowFontSize(_, f, n) sized[#sized + 1] = f._name .. "=" .. n end
unpack = unpack or table.unpack
enabledFor = "guid"     -- this game's list only listens to the GUID form
loaded, switched = { Chattynator = true }, {}
listed = true
C_AddOns = { IsAddOnLoaded = function(n) return loaded[n] end,
  DisableAddOn = function(n, who) switched[#switched + 1] = "off " .. tostring(who) if who == "Player-91-0ABC" then listed = false end end,
  EnableAddOn = function(n, who) switched[#switched + 1] = "on " .. tostring(who) if who == "Player-91-0ABC" then listed = true end end,
  SaveAddOns = function() switched[#switched + 1] = "saved" end,
  GetAddOnEnableState = function(n, who) return listed and 2 or 0 end }
O = { commands = {}, Print = function(m) said[#said + 1] = m end, On = function(e, fn) hooks[e] = hooks[e] or {} table.insert(hooks[e], fn) end,
  Try = function(l, fn, ...) local ok, e = pcall(fn, ...) if not ok then errs[#errs + 1] = l .. ": " .. tostring(e) end end }
Owl = { moreSets = {}, look = { LK = "lk_" } }
OwlHUDDB = { tidy = true }
mello = {}
MelloUI = { ForgetPosition = function(_, k) mello[#mello + 1] = "forget " .. k end, SavePosition = function(_, k, f, sc) mello[#mello + 1] = "save " .. k .. " scale " .. tostring(sc) end }
-- (238) its Chat module's settings, and the switch its settings page flips
MELLOCHAT = { tabsOnMouseover = true, hideTabs = false }
function MelloUI:GetModuleDB(name) if name == "Chat" then return MELLOCHAT end end
function MelloUI:NotifySettingChanged(module, key, value) if module == "Chat" then MELLOCHAT[key] = value mello[#mello + 1] = "set " .. key .. "=" .. tostring(value) end end
assert(loadstring(BLOCK))()
local C, out = Owl.chat, {}
local function P(s) out[#out + 1] = s end
for _, fn in ipairs(hooks.PLAYER_LOGIN) do fn() end
P("first login: on=" .. tostring(OwlHUDDB.chat.on) .. " took=" .. tostring(OwlHUDDB.chat.took) .. "  addon list: " .. table.concat(switched, "; "))
C.Tick() P("  Chattynator still loaded: dressed=" .. tostring(C.dressed) .. "  background " .. ChatFrame1Background._a)
for _, fn in ipairs(hooks.PLAYER_LOGIN) do fn() end
P("a login with it still standing: addon list: " .. table.concat(switched, "; ") .. "  told: " .. tostring(said[#said]):sub(1, 40))
loaded.Chattynator = nil                                   -- after the /reload
for _, fn in ipairs(hooks.PLAYER_LOGIN) do fn() end
C.Tick()
P(("after the reload: background %s top %s tab art %s/%s typing box art %s  buttons %s menu %s"):format(ChatFrame1Background._a, ChatFrame1TopTexture._a, ChatFrame1Tab.Left._a, ChatFrame1TabMiddle._a, ChatFrame1EditBoxLeft._a, ChatFrame1ButtonFrame._a, ChatFrameMenuButton._a))
P("  plate shown=" .. tostring(OwlHUDChatPlate._shown) .. " behind " .. tostring(OwlHUDChatPlate._on) .. "  tab 1 " .. tostring(ChatFrame1Tab.Text._col) .. "  tab 2 " .. tostring(ChatFrame2Tab.Text._col) .. "  typing plate=" .. tostring(ChatFrame1EditBox.owlPlate ~= nil))
for i = 1, 12 do C.Tick() end
P("  a second on: chat at " .. tostring(ChatFrame1._at) .. " size " .. tostring(ChatFrame1._size) .. "  letters: " .. table.concat(sized, ", "))
for i = 1, 24 do C.Tick() end
P("  tabs made: " .. table.concat(opened, ", ") .. "  Party hears " .. #groups.Party .. " kinds, Guild " .. #groups.Guild .. "  front again: " .. tostring(picked) .. "  noted: " .. tostring(OwlHUDDB.chat.tabs))
P("  scale " .. tostring(ChatFrame1._scale) .. "  held=" .. tostring(C.Held()) .. "  MelloUI: " .. table.concat(mello, ", "))
P("  diag: " .. tostring(OwlHUDDB.chat.diag))
ChatFrame1._scale, ChatFrame1._l = 0.5, 308                       -- another interface halves and moves it again
for i = 1, 22 do C.Tick() end
P("  halved and moved by another: half a second on scale " .. tostring(ChatFrame1._scale) .. " at " .. tostring(ChatFrame1._at) .. "  put back " .. tostring(C.moved) .. " time")
OwlHUDDB.chat.free = true ChatFrame1._l = 500 for i = 1, 6 do C.Tick() end
P("  set free and dragged: left " .. ChatFrame1._l .. "  put back " .. tostring(C.moved) .. " time") OwlHUDDB.chat.free = nil ChatFrame1._l = 10
mouse = true C.Tick() P("  mouse over the chat: buttons " .. ChatFrame1ButtonFrame._a .. " menu " .. ChatFrameMenuButton._a .. " background " .. ChatFrame1Background._a) mouse = false
O.commands.chattoggle() C.Tick()
P("off: on=" .. tostring(OwlHUDDB.chat.on) .. " took=" .. tostring(OwlHUDDB.chat.took) .. "  addon list: " .. table.concat(switched, "; ") .. "  plate shown=" .. tostring(OwlHUDChatPlate._shown) .. "  tab art " .. ChatFrame1Tab.Left._a .. "  buttons " .. ChatFrame1ButtonFrame._a)
OwlHUDDB.chat.on = true loaded.Chattynator = nil C.placed = 0
local stuck = ChatFrame1
local mt = getmetatable(stuck)
local idx = mt.__index
mt.__index = function(tb, k) if k == "SetScale" then return function() end end if k == "GetScale" then return function() return 0.5 end end return idx(tb, k) end
C.Place()
P("a scale that will not move: size " .. tostring(ChatFrame1._size) .. " at " .. tostring(ChatFrame1._at) .. " letters " .. tostring(sized[#sized]) .. "  held=" .. tostring(C.Held()))
do   -- (238) MelloUI's "tabs only on mouseover"
  local was = MELLOCHAT.tabsOnMouseover
  P("MelloUI's tabs-on-mouseover after her chat ran: " .. tostring(was) .. "  noted as hers to give back: " .. tostring(OwlHUDDB.chat.theirTabs) .. "  how: " .. tostring(OwlHUDDB.chat.tabsHow))
  MELLOCHAT.tabsOnMouseover = true OwlHUDDB.chat.theirTabs = nil
  local infight = true
  local keep = InCombatLockdown
  InCombatLockdown = function() return infight end
  P("  asked in a fight: " .. tostring(C.TheirTabs(true)) .. "  setting still " .. tostring(MELLOCHAT.tabsOnMouseover))
  infight = false
  P("  asked after it: " .. tostring(C.TheirTabs(true)) .. "  setting " .. tostring(MELLOCHAT.tabsOnMouseover) .. "  asked again: " .. tostring(C.TheirTabs(true)))
  P("  her chat switched off: " .. tostring(C.TheirTabs(false)) .. "  setting " .. tostring(MELLOCHAT.tabsOnMouseover) .. "  and once more: " .. tostring(C.TheirTabs(false)))
  local U = MelloUI MelloUI = nil P("  without MelloUI: " .. tostring(C.TheirTabs(true))) MelloUI = U
  InCombatLockdown = keep
end
P("midnight art: " .. tostring(Owl.look.mn == true) .. "   boxes in Midnight's colours: " .. tostring(rawget(_G, "BORDERS") or 0))
P("errors: " .. #errs .. (errs[1] and ("  " .. errs[1]) or ""))
return table.concat(out, "\n")
'''))
