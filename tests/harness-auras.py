from lupa import lua51
lua = lua51.LuaRuntime(unpack_returned_tuples=True)
src = open('OwlHUD/Owl.lua', encoding='utf-8').read()
print('whole file compiles:', lua.eval('function(s) local f, e = loadstring(s, "Owl.lua") return f ~= nil, e end')(src))
lua.globals().BLOCK = open('/tmp/auras_block.lua', encoding='utf-8').read()
print(lua.execute(r'''
local T = 1000
local frames, errors = {}, {}
local function obj()
  local o = { _scripts = {}, _shown = true, _calls = {} }
  return setmetatable(o, { __index = function(t, k)
    if k == "SetScript" then return function(self, n, fn) self._scripts[n] = fn end end
    if k == "SetText" then return function(self, s) self._text = s end end
    if k == "Show" then return function(self) self._shown = true end end
    if k == "Hide" then return function(self) self._shown = false end end
    if k == "SetShown" then return function(self, v) self._shown = v and true or false end end
    if k == "IsShown" then return function(self) return self._shown end end
    if k == "CreateTexture" or k == "CreateFontString" or k == "CreateMaskTexture" then return function() return obj() end end
    if k == "GetCenter" then return function() return 10, 10 end end
    return function(self, ...) t._calls[k] = (t._calls[k] or 0) + 1 t._last = { k, ... } end
  end })
end
function CreateFrame(kind, name) local f = obj() f._kind = kind frames[#frames + 1] = f if name then _G[name] = f end return f end
UIParent = obj()
function GetTime() return T end
function GetCursorPosition() return 5, 5 end
function UnitClass() return "Paladin", "PALADIN" end
local SECRET = {}
local hide = false
function issecretvalue(v) return type(v) == "table" and v._secret == true end
local function S(v) if hide then return { _secret = true, v = v } end return v end
local said = {}
O = { Print = function(m) said[#said + 1] = m end, commands = {}, unlocked = false,
  Try = function(label, fn, ...) local ok, err = pcall(fn, ...) if not ok then errors[#errors + 1] = label .. ": " .. tostring(err) end end }
OwlHUDDB = {}
Owl = { moreSets = {}, look = { LK = "lk_", Ready = function() return true end } }
local BUFFS = {
  { auraInstanceID = 11, name = "Seal of Command", icon = 1, duration = 30, expirationTime = T + 22, applications = 0 },
  { auraInstanceID = 12, name = "Blessing of Might", icon = 2, duration = 300, expirationTime = T + 200, applications = 0 },
  { auraInstanceID = 13, name = "Blessing of Kings", icon = 3, duration = 300, expirationTime = T + 40, applications = 0 },
  { auraInstanceID = 14, name = "Devotion Aura", icon = 4, duration = 0, expirationTime = 0, applications = 0 },
  { auraInstanceID = 15, name = "Well Fed", icon = 5, duration = 1800, expirationTime = T + 900, applications = 3 },
}
local DEBUFFS = {
  { auraInstanceID = 21, name = "Deadly Poison", icon = 6, duration = 12, expirationTime = T + 9, applications = 2, dispelName = "Poison" },
  { auraInstanceID = 22, name = "Curse of Weakness", icon = 7, duration = 120, expirationTime = T + 100, dispelName = "Curse" },
  { auraInstanceID = 23, name = "Sunder", icon = 8, duration = 30, expirationTime = T + 20, dispelName = "" },
}
C_Spell = { GetSpellInfo = function(n) if n == "Cleanse" then return { spellID = 4987 } end end }
C_Secrets = { ShouldAurasBeSecret = function() return hide end }
C_UnitAuras = {
  GetAuraDataByIndex = function(unit, i, filter)
    local src = filter == "HELPFUL" and BUFFS or DEBUFFS
    if filter == "HARMFUL|RAID" then src = {} for _, d in ipairs(DEBUFFS) do if d.dispelName == "Poison" then src[#src + 1] = d end end end
    local a = src[i]
    if not a then return nil end
    return { auraInstanceID = a.auraInstanceID, name = S(a.name), icon = S(a.icon), duration = S(a.duration), expirationTime = S(a.expirationTime), applications = S(a.applications), dispelName = S(a.dispelName) }
  end,
  GetAuraDuration = function(unit, id) return { durationObjectFor = id } end,
}
local chunk, err = loadstring(BLOCK, "auras")
if not chunk then return "LOAD ERROR " .. tostring(err) end
chunk()
local U = Owl.auras
local out = {}
local function tick(n) for i = 1, n do T = T + 0.1 for _, f in ipairs(frames) do if f._scripts.OnUpdate then f._scripts.OnUpdate(f, 0.1) end end end end
local function fire(e, ...) for _, f in ipairs(frames) do if f._scripts.OnEvent then f._scripts.OnEvent(f, e, ...) end end end
local function shown(list) local n = 0 for _, b in ipairs(list) do if b._shown then n = n + 1 end end return n end
local function state(what)
  tick(8)
  local notes = {}
  for _, b in ipairs(OwlHUDDebuffs.items) do if b._shown then notes[#notes + 1] = (b.note._text ~= "" and "cure" or "red") end end
  out[#out + 1] = ("%-34s big=%d long=%d  badges shown=%d  debuffs=%d [%s]  clock=%d expiry=%d hiddenCure=%d errs=%d"):format(what, U.stats.big or -1, U.stats.long or -1, shown(OwlHUDBuffs.big), U.stats.bad or -1, table.concat(notes, ","), U.stats.object, U.stats.expiry, U.stats.hiddenCure, #errors)
end
fire("PLAYER_LOGIN")
state("out of a fight")
hide = true
state("fight begins, same buffs")
table.insert(BUFFS, { auraInstanceID = 31, name = "Vengeance", icon = 9, duration = 8, expirationTime = T + 8 })
fire("UNIT_AURA", "player") state("a proc arrives in the fight")
table.remove(DEBUFFS, 1) fire("UNIT_AURA", "player") state("poison gone")
hide = false
state("fight over")
T = T + 30 state("thirty seconds later")
U.movedAt = T
for _, f in ipairs(frames) do if f._scripts.OnEnter then f._scripts.OnEnter(f) end end
state("pointing at the pill")
out[#out + 1] = "   list open=" .. tostring(U.open) .. " small badges shown=" .. shown(OwlHUDBuffs.small)
for _, f in ipairs(frames) do if f._scripts.OnLeave then f._scripts.OnLeave(f) end end
tick(10) out[#out + 1] = "   after leaving: open=" .. tostring(U.open)
Owl.look.Ready = function() return false end
BUFFS = {} DEBUFFS = {} fire("UNIT_AURA", "player") state("nothing on me")
O.commands.auras("move") state("being moved")
O.commands.auras("move") O.commands.auras("off") state("off")
O.commands.auras("on") O.commands.auras("")
for _, e in ipairs(errors) do out[#out + 1] = "ERROR " .. e end
for _, m in ipairs(said) do out[#out + 1] = "chat: " .. m:sub(1, 330) end
return table.concat(out, "\n")
'''))
