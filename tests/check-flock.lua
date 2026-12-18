local file=assert(io.open(arg[1] or "OwlHUD/Owl.lua","rb"))
local s=file:read("*a"):gsub("\r\n","\n")
file:close()
local function part(a,b)
 local i=assert(s:find(a,1,true),a)
 return s:sub(i,assert(s:find(b,i,true),b)-1)
end
local code=[[
local db,rec,now={}, {}, 4*86400+8*604800
local OwlHUDDB,Owl,Num,MEDIA,friends=db,{Record=function() return rec end,cos={}},tonumber,"",{}
local function Me() return "Nel" end
local function Clock() return now end
local function Level() return 43 end
local stage={Key=tostring,Notice=function()end}
local function Whisper() end
local function Now() return 300 end
]]..part("local function Gold(copper)","local lastMoney = nil")..part("local KEYS_A =","-- ---------- the board ----------")..[[
local function obj()
 local t={}
 local function nop() end
 for _,k in ipairs({"SetPoint","SetScript","SetTextColor","SetDrawLayer","SetSize","SetJustifyH","SetColorTexture","SetHeight","SetWidth","SetWordWrap"}) do t[k]=nop end
 function t:SetText(v) self.text=v end
 function t:Show() self.visible=true end
 function t:Hide() self.visible=false end
 t.CreateTexture=obj
 return t
end
local buttons,labels={},{}
local function Button(page,text,w,fn)
 local b=obj()
 b.panel={Color=function() end} b.Mark=function(on) b.on=on end
 b.click=fn
 b.label=obj()
 b.label.text=text
 buttons[#buttons+1]=b
 return b
end
local function Text() local l=obj() labels[#labels+1]=l return l end
]]..part("local FLOCK_TABS =", "local function BuildPost(page)")..[[
local board
local function receive(kind,sender,extra)
 if false then
]]..part('elseif kind == "FLK" and type(extra)', 'elseif kind == "POST" and type(extra)')..[[
 end
end
assert(WeekId()==8)
Week().kills=5000
db.flock={Old={week=7,kills=99999,level=55}}
CheckChallenge()
assert(not db.feathers and select(3,Progress())==1)
receive("FLK","Jake","1;8;42;0;5000;0;0;0;1")
receive("FLK","Jake","1;7;42;0;20;0;0;0;1")
assert(db.flock.Jake.week==8 and db.feathers==1)
CheckChallenge()
assert(db.feathers==1)
local people=Members()
local r,m=Ranked(people,{"Kills","kills"})
assert(#r==2 and m.rank==1 and r[1].rank==1 and r[2].rank==1 and people[1].me)
assert(Shown(1000001,"money")=="100g 00s 01c")
for i=1,10 do db.flock["Owl"..i]={week=8,kills=5000+i} end
local p=obj()
BuildFlock(p)
p.Fill()
assert(labels[4].text:find("#11",1,true))
buttons[20].click()
assert(p.first==9 and not buttons[20].visible)
buttons[19].click()
assert(p.first==1)
local n=0
for i,t in ipairs(TABS) do
 buttons[i].click()
 assert(p.tab==i)
 for j in ipairs(t[2]) do
  buttons[6+j].click()
  assert(p.pick==j and labels[3].text==t[2][j][1])
  n=n+1
 end
end
assert(n==60)
now=now+604800-1
assert(WeekId()==8)
now=now+1
assert(Week().id==9 and rec.lastWeek.id==8)
db.flock={Jake={week=8,kills=0,gold=100}}
assert(CloseWeek() and not Hall().crown and not next(Hall().wins))
db.hall={}
rec.lastWeek.runs=2
assert(CloseWeek()=="Nel" and Hall().wins.Nel==1 and not CloseWeek())
now=now+3*604800
Week()
assert(not CloseWeek())
Week().bosses=59
receive("FLK","Jake","1;12;42;0;0;0;0;0;1")
assert(db.feathers==1)
receive("FLC","Jake","1;12;1;0;0;0;0")
assert(db.feathers==2)
print("Flock passed: 60 stats, paging, ties, rollover, rewards, delayed reports")
]] 
assert((loadstring or load)(code))()

