-- OwlHUD combat cues: Judgement ready, cooldown row, seal / blessing / aura / mana warnings.
-- In combat this client hides health, cooldown and aura numbers from addons ("secret values"):
-- they may be handed to the game's own widgets but never compared or calculated with.
-- So cooldowns go through duration objects, and buffs are read out of combat and timed in combat.
local ADDON, O = ...

local JUDGE = "Judgement"
local SMALL = { "Holy Strike", "Consecration", "Hammer of Justice", "Divine Protection", "Lay on Hands" }
-- (227) "i just need the cool down bar to show my main cool down not healing or bubble just my rotation ... circles
-- can be just a tad bit bigger": the bubble and the heal are off this row unless asked back (OwlHUDDB.cuesExtra,
-- Settings), and with fewer on it the small circles are 38 wide (they were 30), so the eyes go to one place.
local EXTRA = { ["Divine Protection"] = true, ["Lay on Hands"] = true, ["Hammer of Justice"] = true }   -- (229) the stun too: "yes"
local SS, STEP = 38, 54   -- (228) 46 let the rings touch: a ring is a third wider than its picture
local SEAL_TIME = 30
O.defaults.cues = false

-- A value we are allowed to look at, or nil.
local function Plain(v)
  if issecretvalue and issecretvalue(v) then return nil end
  return v
end
O.Plain = Plain

-- ---------- spell helpers ----------
local function SpellTexture(name)
  if C_Spell and C_Spell.GetSpellTexture then
    local ok, tex = pcall(C_Spell.GetSpellTexture, name)
    if ok and tex then return tex end
  end
  if GetSpellTexture then
    local ok, tex = pcall(GetSpellTexture, name)
    if ok and tex then return tex end
  end
  return nil
end

local function SpellID(name)
  if C_Spell and C_Spell.GetSpellInfo then
    local ok, info = pcall(C_Spell.GetSpellInfo, name)
    if ok and type(info) == "table" and info.spellID then return Plain(info.spellID) end
  end
  if GetSpellInfo then
    local ok, _, _, _, _, _, _, id = pcall(GetSpellInfo, name)
    if ok and id then return Plain(id) end
  end
  return nil
end

-- Puts a spell's cooldown on a Cooldown widget without reading the numbers.
-- Returns the duration object when the secret-safe path was used.
local function ShowCooldown(cd, spellID, name)
  if spellID and C_Spell and C_Spell.GetSpellCooldownDuration and cd.SetCooldownFromDurationObject then
    local ok, dur = pcall(C_Spell.GetSpellCooldownDuration, spellID, true)
    if ok and dur ~= nil then
      pcall(cd.SetCooldownFromDurationObject, cd, dur, true)
      return dur
    end
    return nil
  end
  -- older clients: plain numbers
  local s, d
  if C_Spell and C_Spell.GetSpellCooldown then
    local ok, info = pcall(C_Spell.GetSpellCooldown, name)
    if ok and type(info) == "table" then s, d = Plain(info.startTime), Plain(info.duration) end
  elseif GetSpellCooldown then
    local ok, a, b = pcall(GetSpellCooldown, name)
    if ok then s, d = Plain(a), Plain(b) end
  end
  if s and d and d > 1.6 then pcall(cd.SetCooldown, cd, s, d) end
  return nil
end

-- ---------- buffs: read out of combat, remembered in combat ----------
local sealExpire, blessingOK, auraOK, buffsKnown = 0, true, true, false
local secretCasts = false

local function ReadBuff(i)
  if C_UnitAuras and C_UnitAuras.GetBuffDataByIndex then
    local ok, a = pcall(C_UnitAuras.GetBuffDataByIndex, "player", i)
    if not ok then return nil, nil, true end
    if not a then return nil end
    return Plain(a.name), Plain(a.expirationTime)
  end
  if UnitBuff then
    local ok, name, _, _, _, _, expires = pcall(UnitBuff, "player", i)
    if not ok then return nil, nil, true end
    return Plain(name), Plain(expires)
  end
  return nil, nil, true
end

local function ScanBuffs()
  local seal, blessing, aura, n, sealEnds = false, false, false, 0, nil
  for i = 1, 40 do
    local name, expires, failed = ReadBuff(i)
    if failed then return false end
    if not name then break end
    n = n + 1
    if name:find("Seal") then seal = true; sealEnds = expires
    elseif name:find("Blessing") then blessing = true
    elseif name:find("Aura") then aura = true end
  end
  buffsKnown = true
  blessingOK, auraOK = blessing, aura
  if seal then
    sealExpire = (sealEnds and sealEnds > 0) and sealEnds or (GetTime() + SEAL_TIME)
  else
    sealExpire = 0
  end
  return true, n
end

O.On("UNIT_SPELLCAST_SUCCEEDED", function(unit, _, spellID)
  if Plain(unit) ~= "player" then return end
  local id = Plain(spellID)
  if not id then secretCasts = true; return end
  local name = Plain(O.SpellName(id))
  if name and name:find("^Seal") then sealExpire = GetTime() + SEAL_TIME end
end)

-- ---------- frames ----------
local root = CreateFrame("Frame", "OwlHUDFrame", UIParent)
root:SetSize(56, 56)
root:SetPoint("CENTER", UIParent, "CENTER", 0, -260)
root:SetMovable(true)
root:EnableMouse(true)   -- (200) dragged by its large icon with no unlock, out of a fight
root:SetClampedToScreen(true)
root:RegisterForDrag("LeftButton")
-- (263) "is there a way i could move it with my mouse whenever": in a fight too now (it had waited for the fight to
-- end). Nothing here is one of the game's guarded frames, so moving it mid-fight is allowed.
root:SetScript("OnDragStart", function(f) f:StartMoving() end)
root:SetScript("OnDragStop", function(f)
  f:StopMovingOrSizing()
  local p, _, rp, x, y = f:GetPoint()
  OwlHUDDB.pos = { p, rp, x, y }
end)
root.bg = root:CreateTexture(nil, "BACKGROUND")
root.bg:SetAllPoints()
root.bg:SetColorTexture(0, 1, 0, 0.25)
root.bg:Hide()
-- (260) Room under the row for the box that goes round the whole cluster (Owl.lua, Owl.cluster): the circles made
-- below stand one level above this frame, their glows on it, the box one under it.
if root.SetFrameLevel then pcall(root.SetFrameLevel, root, 4) end
-- What that box asks of the row: edge, how far the last small circle reaches right of Judge's middle; shown, the
-- row is on the screen now. The box answers with boxed and mid (its own middle), which lift the warnings clear of it.
O.cueRow = { edge = 28, shown = false }
-- (263) The box is the handle: dragging it anywhere moves the row (Drag), and the mouse wheel over it sizes the row
-- (Size: a twentieth a notch, 0.4 to 2.5, kept in OwlHUDDB.scale as /owl scale keeps it). Sizing holds the middle
-- of the box where it is on the screen (mid and vmid are the box's middle from Judge's, in the row's own units),
-- and leaves the row anchored by its middle to the screen's bottom left corner.
function O.cueRow.Drag(start)
  if start then root:StartMoving() return end
  root:StopMovingOrSizing()
  local p, _, rp, x, y = root:GetPoint()
  OwlHUDDB.pos = { p, rp, x, y }
end
function O.cueRow.Size(delta)
  local old = tonumber(root:GetScale()) or 1
  local new = math.floor((old + ((tonumber(delta) or 0) > 0 and 0.05 or -0.05)) * 100 + 0.5) / 100
  new = math.max(0.4, math.min(2.5, new))
  if new == old then return new end
  local cx, cy = root:GetCenter()
  local row = O.cueRow
  local mid, vmid = row.boxed and (tonumber(row.mid) or 0) or 0, row.boxed and (tonumber(row.vmid) or 0) or 0
  root:SetScale(new)
  OwlHUDDB.scale = new
  if type(cx) == "number" and type(cy) == "number" then
    local x, y = (cx * old + mid * (old - new)) / new, (cy * old + vmid * (old - new)) / new
    root:ClearAllPoints()
    root:SetPoint("CENTER", UIParent, "BOTTOMLEFT", x, y)
    OwlHUDDB.pos = { "CENTER", "BOTTOMLEFT", x, y }
  end
  local H = O.Owl and O.Owl.hammer
  if type(H) == "table" and type(H.Place) == "function" then pcall(H.Place) end      -- the Hammer sign keeps the row's size
  return new
end
if root.EnableMouseWheel then
  root:EnableMouseWheel(true)
  root:SetScript("OnMouseWheel", function(_, delta) O.cueRow.Size(delta) end)
end

local judge = CreateFrame("Frame", nil, root)
judge:SetAllPoints(root)
judge.tex = judge:CreateTexture(nil, "ARTWORK")
judge.tex:SetAllPoints()
judge.tex:SetTexCoord(0.08, 0.92, 0.08, 0.92)
judge.cd = CreateFrame("Cooldown", nil, judge, "CooldownFrameTemplate")
judge.cd:SetAllPoints()
-- "ready" layer: its visibility is set by the game from the cooldown, never by our own comparison
judge.ready = CreateFrame("Frame", nil, judge)
judge.ready:SetAllPoints(judge)
judge.glow = judge.ready:CreateTexture(nil, "OVERLAY")
judge.glow:SetPoint("CENTER")
judge.glow:SetSize(90, 90)
judge.glow:SetTexture("Interface\\SpellActivationOverlay\\IconAlert")
judge.glow:SetTexCoord(0.00781250, 0.50781250, 0.27734375, 0.52734375)
judge.glow:SetBlendMode("ADD")
judge.glow:SetVertexColor(1, 0.85, 0.3)
judge.label = judge.ready:CreateFontString(nil, "OVERLAY", "GameFontNormal")
judge.label:SetPoint("TOP", judge, "BOTTOM", 0, -2)
judge.label:SetText("JUDGE")
judge.label:SetTextColor(1, 0.85, 0.3)
local glowAG = judge.glow:CreateAnimationGroup()
glowAG:SetLooping("BOUNCE")
local ga = glowAG:CreateAnimation("Alpha")
ga:SetFromAlpha(0.35); ga:SetToAlpha(1); ga:SetDuration(0.45)

local small = {}
for i = 1, #SMALL do
  local f = CreateFrame("Frame", nil, root)
  f:SetSize(SS, SS)
  f.spell = SMALL[i]
  f.tex = f:CreateTexture(nil, "ARTWORK")
  f.tex:SetAllPoints()
  f.tex:SetTexCoord(0.08, 0.92, 0.08, 0.92)
  f.cd = CreateFrame("Cooldown", nil, f, "CooldownFrameTemplate")
  f.cd:SetAllPoints()
  f.known = false
  f:Hide()
  small[i] = f
end

local function LayoutSmall()
  local x = 18
  for i = 1, #small do
    local f = small[i]
    local tex = SpellTexture(f.spell)
    f.known = tex ~= nil and (OwlHUDDB.cuesExtra == true or not EXTRA[f.spell])
    if f.known then
      f.spellID = SpellID(f.spell) or f.spellID
      f.tex:SetTexture(tex)
      f:ClearAllPoints()
      f:SetPoint("LEFT", root, "RIGHT", x, 0)
      x = x + STEP
    else
      f:Hide()
    end
  end
  O.cueRow.edge = x > 18 and (28 + (x - STEP) + SS) or 28
  local jt = SpellTexture(JUDGE)
  if jt then judge.tex:SetTexture(jt) end
  judge.known = jt ~= nil
  judge.spellID = SpellID(JUDGE) or judge.spellID
end

local sealWarn = root:CreateFontString(nil, "OVERLAY", "GameFontNormalHuge")
sealWarn:SetPoint("BOTTOM", root, "TOP", 0, 30)
sealWarn:SetText("NO SEAL")
sealWarn:SetTextColor(1, 0.25, 0.25)
sealWarn:Hide()
local sealAG = sealWarn:CreateAnimationGroup()
sealAG:SetLooping("BOUNCE")
local sa = sealAG:CreateAnimation("Alpha")
sa:SetFromAlpha(0.4); sa:SetToAlpha(1); sa:SetDuration(0.4)

local infoWarn = root:CreateFontString(nil, "OVERLAY", "GameFontNormalLarge")
infoWarn:SetPoint("BOTTOM", root, "TOP", 0, 10)
infoWarn:SetTextColor(1, 0.6, 0.15)
infoWarn:Hide()

local lastSealSound = 0

local function ManaPercent()
  if not (UnitPowerPercent and CurveConstants and CurveConstants.ScaleTo100) then return nil end
  local ok, pct = pcall(UnitPowerPercent, "player", 0, false, CurveConstants.ScaleTo100)
  if ok then return Plain(pct) end
  return nil
end

-- (259) The "can be pressed now" look of one circle (its gold ring over the picture, its glow under it): shown and
-- hidden by the game from the cooldown itself, never by our own comparison. on: there is something to press it at.
local function Lit(fr, isZero)
  if not fr then return end
  fr:Show()
  if fr.SetAlphaFromBoolean then
    pcall(fr.SetAlphaFromBoolean, fr, isZero, 1, 0)
  else
    local z = Plain(isZero)
    fr:SetAlpha((z == nil or z) and 1 or 0)
  end
end
local function ReadyLook(b, dur, on)
  local over, c = rawget(b, "ready"), rawget(b, "cue")
  local under = c and c.under or nil
  if not on then
    if over then over:Hide() end
    if under then under:Hide() end
    return
  end
  local isZero = true
  if dur then
    local ok, z = pcall(dur.IsZero, dur)
    if ok then isZero = z end
  end
  Lit(over, isZero)
  Lit(under, isZero)
end

-- ---------- update ----------
local sealOn = false          -- the seal warning is up (its sound plays once as it begins)
local warnAt = false          -- where the warnings stand: false, over Judge as they always did; a number, over the box
local function Update()
  local inCombat = Plain(UnitAffectingCombat("player")) and true or false
  local hasTarget = false
  if Plain(UnitExists("target")) then
    local attackable = Plain(UnitCanAttack("player", "target"))
    local dead = Plain(UnitIsDeadOrGhost("target"))
    hasTarget = attackable and not dead and true or false
  end
  local active = inCombat or hasTarget or O.unlocked

  -- (260) the box's part: is the row up, and the two warnings stand over the box's middle and clear of its top
  local row = O.cueRow
  row.shown = (judge.known and active and OwlHUDDB.cues) and true or false
  -- (265) with the seal's plate on the box's top edge (row.banner), the other warning stands clear over that too
  local at = row.boxed and ((tonumber(row.mid) or 0) + (row.banner and 10000 or 0)) or false
  if at ~= warnAt then
    warnAt = at
    local x = at and (tonumber(row.mid) or 0) or 0
    sealWarn:ClearAllPoints()
    sealWarn:SetPoint("BOTTOM", root, "TOP", x, at and 46 or 30)
    infoWarn:ClearAllPoints()
    infoWarn:SetPoint("BOTTOM", root, "TOP", x, at and (row.banner and 44 or 26) or 10)
  end

  -- Judgement
  if judge.known and active and OwlHUDDB.cues then
    judge:Show()
    local dur = ShowCooldown(judge.cd, judge.spellID, JUDGE)
    local on = (hasTarget or O.unlocked) and true or false
    local pulse = rawget(judge, "pulse")
    if on then
      if not glowAG:IsPlaying() then glowAG:Play() end
      if pulse and not pulse:IsPlaying() then pulse:Play() end
    else
      if glowAG:IsPlaying() then glowAG:Stop() end
      if pulse and pulse:IsPlaying() then pulse:Stop() end
    end
    ReadyLook(judge, dur, on)
  else
    judge:Hide()
  end

  -- small cooldown row
  for i = 1, #small do
    local f = small[i]
    if f.known and active and OwlHUDDB.cues then
      f:Show()
      local dur = ShowCooldown(f.cd, f.spellID, f.spell)
      -- (259) gold when it can be pressed, as Judge is. Only where the game hands over the cooldown itself: without
      -- that there is nothing to tell ready from not, and it keeps its violet ring.
      ReadyLook(f, dur, dur ~= nil and (hasTarget or O.unlocked) and true or false)
    else
      f:Hide()
    end
  end

  -- buffs: only readable out of combat
  if not inCombat then ScanBuffs() end

  local now = GetTime()
  local sealText
  if inCombat or hasTarget then
    if OwlHUDDB.cues and now >= sealExpire then
      if inCombat and secretCasts then
        -- casts cannot be seen in combat on this client: remind for a few seconds, then assume it was recast
        if now < sealExpire + 5 then sealText = "SEAL?" else sealExpire = now + SEAL_TIME - 5 end
      else
        sealText = "NO SEAL"
      end
    end
  end
  -- (265) "some text over the top that says no seal where that is then command and the other color coded but in our
  -- style": with the box up, the seal's plate on its top edge says it (Owl.cluster reads row.sealText), and this
  -- plain red line stands down. The warning's sound is as it was: once as the warning begins, in a fight.
  row.sealText = sealText
  if sealText then
    if not sealOn then
      sealOn = true
      if inCombat and OwlHUDDB.sound and (now - lastSealSound) > 3 then
        lastSealSound = now
        pcall(PlaySound, 8959, "Master")
      end
    end
    if row.banner then
      sealWarn:Hide()
      if sealAG:IsPlaying() then sealAG:Stop() end
    else
      sealWarn:SetText(sealText)
      sealWarn:Show()
      if not sealAG:IsPlaying() then sealAG:Play() end
    end
  else
    sealOn = false
    sealWarn:Hide()
    if sealAG:IsPlaying() then sealAG:Stop() end
  end

  local lines
  if inCombat or hasTarget then
    if OwlHUDDB.warnBuffs and buffsKnown then
      if not blessingOK then lines = "NO BLESSING" end
      if not auraOK then lines = (lines and (lines .. "   ") or "") .. "NO AURA" end
    end
    if inCombat then
      local mana = ManaPercent()
      if mana and mana < 20 then
        lines = (lines and (lines .. "   ") or "") .. "|cff4da6ffLOW MANA|r"
      end
    end
  end
  if lines then
    infoWarn:SetText(lines)
    infoWarn:Show()
  else
    infoWarn:Hide()
  end
end

local running = false
local acc = 0
local function Start()
  if running then return end
  running = true
  root:SetScript("OnUpdate", function(self, e)
    acc = acc + e
    if acc < 0.1 then return end
    acc = 0
    local ok, err = pcall(Update)
    if not ok then
      self:SetScript("OnUpdate", nil)
      running = false
      O.cueRow.shown = false
      judge:Hide(); sealWarn:Hide(); infoWarn:Hide()
      for i = 1, #small do small[i]:Hide() end
      O.Print("|cffff4040combat cues stopped:|r " .. tostring(err))
    end
  end)
end

-- Her round look for the cue icons (once her pictures are there): each picture cut round, a ring round it, the
-- cooldown swept as a circle. The rest of the screen went round on 20 Dec; these were the last square ones of hers.
-- (259) "that whole area unified": the look itself is K.Cue in Owl.lua now, shared with the Hammer of Wrath sign
-- that stands at the left of this row. A ring is violet while its spell is cooling and gold, with a soft gold glow
-- under the circle, when it can be pressed; the game's square alert that lay over Judge is put away for the round
-- glow, and JUDGE is written like HAMMER! and as far under its circle.
local function Round()
  local K = O.Owl and O.Owl.look
  if not (K and K.Ready and K.Ready() and K.Cue) then return end
  local all = { judge }
  for i = 1, #small do all[#all + 1] = small[i] end
  for _, b in ipairs(all) do
    if not rawget(b, "round") then
      b.round = true
      pcall(function()
        local big = b == judge
        if not big then
          b.ready = CreateFrame("Frame", nil, b)
          b.ready:SetAllPoints(b)
          b.ready:Hide()
        end
        local c = K.Cue(b, big and 56 or SS, b.ready)
        if not c then return end
        c.under:Hide()
        if big then
          judge.glow:Hide()
          c.glow:SetSize(56 * 2.1, 56 * 2.1)
          K.Tint(c.glow, K.CUE_GOLD, 0.75)
          local ag = c.glow:CreateAnimationGroup()
          ag:SetLooping("BOUNCE")
          local an = ag:CreateAnimation("Alpha")
          an:SetFromAlpha(0.45); an:SetToAlpha(1); an:SetDuration(0.45)
          judge.pulse = ag
          judge.label:ClearAllPoints()
          judge.label:SetPoint("TOP", judge, "BOTTOM", 0, -11)
          pcall(judge.label.SetFont, judge.label, "Fonts\\FRIZQT__.TTF", 12, "OUTLINE")
          judge.label:SetTextColor(1, 0.82, 0.32)
        else
          c.glow:SetSize(SS * 1.9, SS * 1.9)
          K.Tint(c.glow, K.CUE_GOLD, 0.3)
        end
      end)
    end
  end
end

O.On("PLAYER_LOGIN", function()
  local _, class = UnitClass("player")
  if class ~= "PALADIN" then root:Hide(); return end
  -- hard against the bottom edge its label and half its icons were off the screen: lifted clear, once
  local p = OwlHUDDB.pos
  if type(p) == "table" and not OwlHUDDB.cuesLifted and type(p[1]) == "string" and p[1]:find("BOTTOM") and type(p[4]) == "number" and p[4] < 30 then
    p[4] = 30
    OwlHUDDB.cuesLifted = true
  end
  -- (200) "too big and odd place": where the game's squares stood was beside his head. Its home now is the middle
  -- of the screen just over her buff row, its small icons the size of a buff badge. Set once; he drags it after.
  -- (201) "a lil bigger and a lil more up": 0.65, and 325 up.
  if OwlHUDDB.cuesSpot ~= 3 then
    OwlHUDDB.cuesSpot = 3
    OwlHUDDB.scale = 0.65
    OwlHUDDB.pos = { "LEFT", "BOTTOM", -122, 500 }   -- the row is 244 wide: its middle on the screen's, 325 up
    OwlHUDDB.cuesWas = nil
  end
  O.Try("round cues", Round)
  if OwlHUDDB.pos then
    root:ClearAllPoints()
    root:SetPoint(OwlHUDDB.pos[1], UIParent, OwlHUDDB.pos[2], OwlHUDDB.pos[3], OwlHUDDB.pos[4])
  end
  if OwlHUDDB.scale then root:SetScale(OwlHUDDB.scale) end
  LayoutSmall()
  Start()
  O.Print("loaded. Type /owl for commands.")
end)

O.On("SPELLS_CHANGED", function() LayoutSmall() end)
O.commands.cuesextra = function()
  OwlHUDDB.cuesExtra = not (OwlHUDDB.cuesExtra == true)
  LayoutSmall()
  O.Print(OwlHUDDB.cuesExtra and "the bubble, Lay on Hands and Hammer of Justice are back on the cooldown row." or "the cooldown row shows your rotation only: Judgement, Holy Strike, Consecration.")
end

table.insert(O.unlockHooks, function(unlocked)
  if unlocked then root.bg:Show() else root.bg:Hide() end
end)

O.commands.scale = function(arg)
  local v = tonumber(arg)
  if v and v >= 0.4 and v <= 3 then
    OwlHUDDB.scale = v
    root:SetScale(v)
    O.Print("combat cue scale " .. v)
  else
    O.Print("use a number from 0.4 to 3, like /owl scale 1.2")
  end
end

-- (199) The six square cooldown icons that stand by the seal in a fight are the game's own Cooldown Manager
-- (EssentialCooldownViewer, the cooldownViewerEnabled setting), showing the same cooldowns as this row. One switch:
-- off, the game's squares go; on, they come back. (200: this row keeps its own place either way.)
O.GameCDsOn = function()
  local get = (C_CVar and C_CVar.GetCVar) or GetCVar
  if type(get) ~= "function" then return false end
  local ok, v = pcall(get, "cooldownViewerEnabled")
  return ok and Plain(v) == "1"
end
O.commands.gamecds = function()
  if InCombatLockdown and Plain(InCombatLockdown()) then O.Print("not in a fight. Try again when it is over.") return end
  local set = (C_CVar and C_CVar.SetCVar) or SetCVar
  if type(set) ~= "function" then O.Print("this game has no such setting to change.") return end
  if O.GameCDsOn() then
    local ok = pcall(set, "cooldownViewerEnabled", "0")
    if not ok or O.GameCDsOn() then O.Print("the game would not let me switch its cooldown squares off. Esc, Options, search for Cooldown Manager.") return end
    O.Print("the game's cooldown squares are off. My round row shows the same cooldowns. If the squares are still there in your next fight, /reload once.")
  else
    pcall(set, "cooldownViewerEnabled", "1")
    O.Print("the game's cooldown squares are back.")
  end
end

O.commands.reset = function()
  OwlHUDDB.pos, OwlHUDDB.scale = nil, nil
  root:SetScale(1)
  root:ClearAllPoints()
  root:SetPoint("CENTER", UIParent, "CENTER", 0, -260)
  O.Print("combat cues back to the default spot.")
end

O.commands.debug = function()
  if Plain(UnitAffectingCombat("player")) then
    print("  in combat: the game hides buffs from addons, showing remembered state")
  else
    for i = 1, 40 do
      local name, _, failed = ReadBuff(i)
      if failed or not name then break end
      print("  buff " .. i .. ": " .. tostring(name))
    end
    ScanBuffs()
  end
  local left = sealExpire - GetTime()
  print("  seal: " .. (left > 0 and (math.floor(left) .. "s left") or "none")
    .. " | blessing: " .. tostring(blessingOK) .. " | aura: " .. tostring(auraOK))
  print("  secret-safe cooldowns: " .. tostring(C_Spell ~= nil and C_Spell.GetSpellCooldownDuration ~= nil)
    .. " | casts hidden in combat: " .. tostring(secretCasts)
    .. " | Judgement id: " .. tostring(judge.spellID))
end

O.commands.cues = function()
  OwlHUDDB.cues = not OwlHUDDB.cues
  O.Print("Judgement / cooldown icons and seal warning" .. (OwlHUDDB.cues and ": |cff40ff40on|r" or ": |cffff4040off|r"))
end

-- ---------- ready ding: a small sound when a tracked ability comes off cooldown ----------
-- isActive / isOnGCD are plain booleans even in combat, so the global cooldown never dings.
O.defaults.ding = true
local DING_SPELLS = { JUDGE, "Holy Strike", "Consecration", "Hammer of Justice", "Divine Protection", "Lay on Hands" }
local DING_SOUNDS = { 3175, 3081, 8960 }
local dingIDs, dingWas, lastDing = {}, {}, 0

local function ResolveDingIDs()
  for i = 1, #DING_SPELLS do
    local name = DING_SPELLS[i]
    dingIDs[name] = SpellID(name) or dingIDs[name]
  end
end

-- true = on its own cooldown, false = ready (or only the global cooldown), nil = cannot tell
local function Cooling(id)
  if not (C_Spell and C_Spell.GetSpellCooldown) then return nil end
  local ok, info = pcall(C_Spell.GetSpellCooldown, id)
  if not ok or type(info) ~= "table" then return nil end
  if issecretvalue and (issecretvalue(info.isActive) or issecretvalue(info.isOnGCD)) then return nil end
  if info.isActive ~= nil then
    return (info.isActive and not info.isOnGCD) and true or false
  end
  local d = Plain(info.duration)
  if d == nil then return nil end
  return d > 1.6
end

local function PlayDing(force)
  local now = GetTime()
  if not force and now - lastDing < 0.3 then return end
  lastDing = now
  pcall(PlaySound, DING_SOUNDS[OwlHUDDB.dingSound or 1] or DING_SOUNDS[1], "Master")
end

local function CheckDings()
  local live = Plain(UnitAffectingCombat("player")) and true or false
  if not live and Plain(UnitExists("target")) then
    live = Plain(UnitCanAttack("player", "target")) and true or false
  end
  for i = 1, #DING_SPELLS do
    local name = DING_SPELLS[i]
    local id = dingIDs[name]
    if id then
      local cooling = Cooling(id)
      if cooling ~= nil then
        if dingWas[name] and not cooling and live and OwlHUDDB.ding then PlayDing() end
        dingWas[name] = cooling
      end
    end
  end
end

local dingAcc, dingDead = 0, false
local dingDriver = CreateFrame("Frame")
dingDriver:SetScript("OnUpdate", function(_, e)
  if dingDead then return end
  dingAcc = dingAcc + e
  if dingAcc < 0.1 then return end
  dingAcc = 0
  local ok, err = pcall(CheckDings)
  if not ok then
    dingDead = true
    O.Print("|cffff4040ready ding turned off:|r " .. tostring(err))
  end
end)

O.On("PLAYER_LOGIN", ResolveDingIDs)
O.On("SPELLS_CHANGED", ResolveDingIDs)

O.commands.ding = function(arg)
  local pick = tonumber(arg)
  if pick and DING_SOUNDS[pick] then
    OwlHUDDB.dingSound = pick
    OwlHUDDB.ding = true
    PlayDing(true)
    O.Print("ready ding sound " .. pick .. " of " .. #DING_SOUNDS .. ".")
    return
  end
  OwlHUDDB.ding = not OwlHUDDB.ding
  if OwlHUDDB.ding then PlayDing(true) end
  O.Print("ready ding" .. (OwlHUDDB.ding and ": |cff40ff40on|r" or ": |cffff4040off|r"))
end
