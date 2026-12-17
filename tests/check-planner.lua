-- Offline Lua 5.1+ check. Run from a staging copy with lua check-planner.lua Owl.lua
-- Only execute selected helper definitions from your own trusted copy.
local f=assert(io.open(arg[1] or "Owl.lua","rb"))
local s=f:read("*a"):gsub("\r\n","\n")
f:close()
local function part(a,b)
 local i=assert(s:find(a,1,true),a)
 local j=assert(s:find(b,i+#a,true),b)
 return s:sub(i,j-1)
end
local program=[[
local P,A={},{}
local Owl={planner=P}
local OwlHUDDB={plans={Test={},Other={todos={{t="other character"}}}}}
local function Me() return "Test" end
]]..part("P.AimText = function(a)","P.AddAim = function(text)")..
 part("function A.Context(brief)","  local function plain(v)")..
 "  pcall(function()\n"..part("    local d = type(OwlHUDDB.plans)","  pcall(function() if type(date)")..
 "\n  return table.concat(out, '\\n')\nend\n"..
 part("function A.Wanted()","do\n  local watch\n  -- while the microphone")..
 "\nreturn A,OwlHUDDB\n"
local A,db=assert((loadstring or load)(program))()
local d=db.plans.Test
d.todos={{t="done",d=true},{t="open"},{t="legacy",done=true}}
d.aims={{kind="level",target=40},{kind="gold",target=500},{kind="item",target=20,name="Runecloth"},
 {kind="word",t="wing"},{kind="word",t="complete",d=true},{kind="gold",target=10,won=100},
 {kind="item",target=5},{text="old style"},false}
assert(A.Context(false)=="my to-do list: open\nmy goals: Reach level 40; Have 500 gold; 20 x Runecloth; wing; old style")
db.aiContext=false
assert(A.Context(false)=="")
db.aiContext=true
d.todos,d.aims={},{}
for i=1,12 do d.todos[i]={t="T"..i} d.aims[i]={kind="word",t="G"..i} end
assert(A.Context(true)=="my to-do list: T1; T2; T3; T4; T5; T6; T7; T8\nmy goals: G1; G2; G3; G4; G5; G6")
local sent=0
A.Done=function(p) assert(p==A.pending) A.pending=nil end
A.HandsFree=function() end
A.Send=function(_,_,_,_,mode) assert(mode=="beacon") if not A.pending then sent=sent+1 end end
Now=function() return 100 end
A.pending={chip=true}
A.Beacon(true)
assert(sent==1 and not A.pending)
db.aiOpenMic=true
A.pending={chip=true}
A.Beacon(true)
assert(sent==1 and A.beaconDue and A.pending.chip)
db.aiOpenMic=nil
A.pending={listen=true}
A.Beacon(true)
assert(sent==1 and A.beaconDue and A.pending.listen)
print("Planner and mic status checks passed")
