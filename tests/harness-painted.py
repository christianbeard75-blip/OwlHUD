# Her painted look, a preview (build 273): the part of Owl.lua that names her pictures, run against made-up textures.
# What a standing and a flying picture become with the preview off and on, a painting the game cannot find, and the
# wardrobe layers put away and brought back.
from lupa import lua51
lua = lua51.LuaRuntime(unpack_returned_tuples=True)
src = open('OwlHUD/Owl.lua', encoding='utf-8').read()
a = src.index('local PLUMES = { "Night Warden"'); b = src.index('-- the pictures for the eyes he is about to wear', a)
lua.globals().BLOCK = src[a:b]
print(lua.execute(r'''
local out, said, logins, MISSING = {}, {}, {}, {}
MEDIA = "M\\"
O = { On = function(ev, fn) logins[#logins + 1] = fn end, Print = function(m) said[#said + 1] = m end, commands = {} }
Owl = {}
OwlHUDDB = {}
function CreateFrame() return { SetSize = function() end, SetPoint = function() end, SetAlpha = function() end, CreateTexture = function() return { SetSize = function() end, SetPoint = function() end, SetTexture = function() end } end } end
UIParent = {}
local function tex(shown)
  local t = { _shown = shown and true or false }
  function t:SetTexture(p) self._tex = p end
  function t:GetTexture() if MISSING[self._tex] then return nil end return self._tex end
  function t:Show() self._shown = true end
  function t:Hide() self._shown = false end
  function t:IsShown() return self._shown end
  function t:SetShown(v) self._shown = v and true or false end
  return t
end
local chunk = assert(loadstring(BLOCK .. [[
  local owl, hat, cloak = ...
  Skin(owl)
  plume = 4
  return function(p) owl:SetTexture(p) return rawget(owl, "owlShown") end, function(n) plume = n end
]]))
local owl, hat, cloak = tex(true), tex(true), tex(false)
local show, setPlume = chunk(owl, hat, cloak)
local function S(s) out[#out + 1] = s end
Owl.paint.Tuck(hat) Owl.paint.Tuck(cloak)
S("preview off: standing -> " .. show("M\\owl_left.tga") .. ",  flying -> " .. show("M\\owl_fly1.tga"))
Owl.look = { Found = function(set) return FOUND end }
FOUND = false for _, fn in ipairs(logins) do fn() end
S("login, the paintings not found yet: on " .. tostring(Owl.paint.on) .. ", remembered " .. tostring(OwlHUDDB.painted) .. ", standing -> " .. show("M\\owl.tga") .. ", said " .. #said)
Owl.paint.Toggle() S("  the Settings line clicked then: " .. tostring(said[#said]))
FOUND = true for _, fn in ipairs(logins) do fn() end
S("login after a restart: on " .. tostring(Owl.paint.on) .. ", remembered " .. tostring(OwlHUDDB.painted) .. ", her picture now " .. tostring(owl._tex) .. "; hat " .. (hat._shown and "shown" or "put away") .. "  | " .. tostring(said[#said]):sub(1, 60))
S("  standing -> " .. show("M\\owl_blink.tga") .. ",  happy -> " .. show("M\\owl_happy.tga") .. ",  flying -> " .. show("M\\owl_glide2.tga") .. ",  another picture -> " .. show("M\\hat_santa.tga"))
setPlume(1) S("  plumage 1: standing -> " .. show("M\\owl.tga")) setPlume(4)
hat:Show() cloak:SetShown(true) S("  the wardrobe asks to show a hat and a cloak: hat " .. (hat._shown and "shown" or "put away") .. ", cloak " .. (cloak._shown and "shown" or "put away"))
MISSING["M\\nel2_4.tga"] = true S("  a painting the game cannot find: standing -> " .. show("M\\owl_left.tga")) MISSING = {}
local n = #said for _, fn in ipairs(logins) do fn() end S("  the next login says it again: " .. tostring(#said > n))
Owl.paint.Toggle() S("switched off: her picture " .. show("M\\owl_left.tga") .. "; hat " .. (hat._shown and "shown" or "put away") .. ", cloak " .. (cloak._shown and "shown" or "put away") .. "  | " .. tostring(said[#said]))
hat:Hide() Owl.paint.Toggle() Owl.paint.Toggle() S("  a hat taken off, the preview on and off again: hat " .. (hat._shown and "shown" or "put away"))
for _, fn in ipairs(logins) do fn() end S("a login with the preview switched off: on " .. tostring(Owl.paint.on) .. ", standing -> " .. show("M\\owl.tga"))
return table.concat(out, "\n")
'''))
