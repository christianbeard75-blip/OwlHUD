local f=assert(io.open(arg[1] or "OwlHUD/Owl.lua","rb"))
local s=f:read("*a"):gsub("\r\n","\n")
f:close()
local function part(a,b)
 local i=assert(s:find(a,1,true),a)
 return s:sub(i,assert(s:find(b,i,true),b)-1)
end
local code=[[
local peers={Jake={kills=2,obj={}},Lyle={kills=5,obj={}}}
local O,Num,sessKills,raid,out={commands={},Print=function() end},tonumber,4,false,{}
local function Me() return "Nel" end
local function Plain(x) return x end
local function UnitName(unit) return unit=="party1" and "Jake" or unit=="raid40" and "Lyle" or nil end
local function Q(k,u) if k=="IsInRaid" then return raid end return UnitName(u)~=nil end
local function Soc() return {} end
local function Grouped() return false end
local function print(t) out[#out+1]=t end
]]..part("local function Board(roster)", "local function Recap()")..part("O.commands.party = function()", "-- ---------- showing off,")..[[
O.commands.party()
assert(#out==2 and out[2]:find("Jake") and #Board()==3)
raid,out=true,{}
O.commands.party()
assert(#out==2 and out[1]:find("Lyle"))
local OwlHUDDB,Owl,announcedAt,rows={},{},{},{}
local function Now() return 300 end
local function Clock() return 300 end
local function Say() end
]]..part("local function Announce(dungeon)","local function Begin(byHand)")..[[
rows.test={Jake={deaths=2,low=9,blows=2,levels=0},Lyle={deaths=2,low=9,blows=2,levels=0}}
Announce("test")
local line=OwlHUDDB.awardLog[1].line
assert(line:find("Floor Inspector: Jake, Lyle") and line:find("Closest Shave: Jake, Lyle"))
]]
assert((loadstring or load)(code))()
print("Party, raid, session recap roster and shared award checks passed")
