// Run with Node 18+ from a test copy of OwlHUD. No live app resources.
const assert=require('node:assert/strict'), fs=require('node:fs'), path=require('node:path'), vm=require('node:vm')
const file=path.resolve(process.argv[2]||'Bridge/owl-bridge.js')
const source=fs.readFileSync(file,'utf8')
const tick=()=>new Promise(r=>setImmediate(r))
let failed=0,passed=0
async function check(label,fn){
 try {await fn();console.log('PASS',label);passed++}
 catch(e){console.log('FAIL',label,e.message.slice(0,190));failed++}
}
function fixture(saved=new Map()){
 const removed=[],calls=[],voices=[],logs=[],inputs=[]
 let serial=0,recordings=0
 const modules={
  path,os:{EOL:'\n',homedir:()=>'/test',tmpdir:()=>'/tmp'},
  child_process:{spawn(){throw Error('Simulated process launch failure')}},
  fs:{mkdirSync(){},existsSync:k=>saved.has(k),statSync:()=>({size:0}),appendFileSync(){},
    writeFileSync:(k,v)=>saved.set(k,v), readFileSync:k=>{if(!saved.has(k))throw Error('missing fixture');return saved.get(k)},
    renameSync:(a,b)=>{saved.set(b,saved.get(a));saved.delete(a)},unlinkSync:k=>{removed.push(path.basename(k));saved.delete(k)}}
 }
 const sandbox={require:k=>{if(!Object.hasOwn(modules,k))throw Error(k);return modules[k]},
  module:{exports:{}},__dirname:'/test/Bridge',process:{platform:'win32',env:{}},
  Buffer,console:{log:(...a)=>logs.push(a.join(' '))},setTimeout,clearTimeout}
 vm.runInNewContext(source+'\nmodule.exports._test={selftest,askClaude};',sandbox)
 const m=sandbox.module.exports
 const cfg={...m.DEFAULTS,voiceEngine:'windows'}
 const opts={memory:{history:[],notes:[]},agent:async(q,h,c,x)=>{calls.push({...q});return {ok:true,text:'All clear.'}},
  ear:async()=>{recordings++;if(!inputs.length)return new Promise(()=>{});return {spoke:true,wav:inputs.shift()}},
  words:async t=>({ok:true,text:t}),speak:t=>voices.push(t),shoot:async()=>'test.jpg'}
 const start=(extra={})=>m.createBridge(cfg,{...opts,...extra})
 const send=(b,flags,question='Report',context='public facts')=>{
  const id=++serial
  return b.onCells(m.encodeCells(id,['1','test'+id,'Owl',question,context,flags,'',''].join('\x1f')))
 }
 const wait=async b=>{await tick();await b.idle();await tick()}
 return {start,send,wait,cfg,m,opts,inputs,calls,voices,removed,saved,logs,sandbox,get recordings(){return recordings}}
}
async function main(){
 await check('Original bridge decoder, memory and parser self-tests',()=>{
  const f=fixture();f.m._test.selftest();assert.equal(f.sandbox.process.exitCode,0,f.logs.filter(s=>s.includes('FAIL')).join(' '))
 })
 await check('Spoken pause stops recording even after a heartbeat, persists after restart, and rearms only after off then on',async()=>{
  const f=fixture(), b=f.start();f.inputs.push('Owl, stop listening please.')
  f.send(b,'vmk'); await f.wait(b); f.send(b,'vmk');await f.wait(b)
  assert.equal(f.recordings,1);assert.equal(f.calls.length,0);assert.match(f.voices[0],/paused/i)
  const restarted=f.start(); f.send(restarted,'vmk');await f.wait(restarted);assert.equal(f.recordings,1)
  f.send(restarted,'vk');f.send(restarted,'vmk');await f.wait(restarted);assert.equal(f.recordings,2); restarted.onNoGame()
 })
 await check('A model pause instruction stops the mic without publishing game commands',async()=>{
  const f=fixture(),b=f.start({agent:async()=>({ok:true,text:'OK.\nDO: openmic off\nDO: todo test'})})
  f.inputs.push('Can you give me a minute of privacy?'); f.send(b,'vmk');await f.wait(b)
  assert.equal(f.recordings,1);assert.match(f.voices[0],/paused/i);assert.equal(b.replies.length,0);assert(![...f.saved.keys()].some(k=>k.endsWith('Inbox.lua')))
 })
 await check('Ordinary question mentioning stop listening stays a question',async()=>{
  const f=fixture(),b=f.start();f.inputs.push('Why did you stop listening?'); f.send(b,'vmk');await f.wait(b)
  assert.equal(f.calls.length,1);assert.equal(f.voices[0],'All clear.');assert.equal(f.recordings,2);b.onNoGame()
 })
 await check('Mic-off during transcription prevents a new AI request',async()=>{
  const f=fixture();let resume;const b=f.start({words:()=>new Promise(resolve=>resume=resolve)})
  f.inputs.push('test');f.send(b,'vmk');await tick();f.send(b,'vk');resume({ok:true,text:'Which way?'});await f.wait(b)
  assert.equal(f.calls.length,0);assert.equal(f.voices.length,0)
 })
 await check('A whisper never becomes the next voice prompt or context',async()=>{
  const f=fixture(),b=f.start();f.inputs.push('Where am I?'); f.send(b,'rm','Private message','private thread');await f.wait(b)
  const q=f.calls.find(x=>x.open);assert(q);assert(!q.flags.includes('r'));assert(!q.context.includes('private thread'));assert.equal(f.voices.length,0);b.onNoGame()
 })
 await check('Ambient remark flags do not trigger a screenshot for the next voice question',async()=>{
  const f=fixture();let shots=0;const b=f.start({shoot:async()=>{shots++;return 'test.jpg'}})
  f.inputs.push('When do we leave?');f.send(b,'vcem');await f.wait(b)
  assert.equal(shots,1);assert.equal(f.calls.find(q=>q.open).flags,'vm');b.onNoGame()
 })
 for(const mode of ['v','vce'])await check('Cleanup after rejected image request '+mode,async()=>{
  const f=fixture(),b=f.start({agent:async(q,h,c,x)=>{if(x.look)throw Error('simulated rejection');return {ok:true,text:'LOOK'}}})
  const reply=f.send(b,mode); await b.idle();assert.equal(reply.status,'error');assert(f.removed.includes('test.jpg'))
 })
 await check('Successful screenshot still returns a reply and cleans up',async()=>{
  const f=fixture(),b=f.start({agent:async(q,h,c,x)=>({ok:true,text:x.look?'The gate.':'LOOK'})})
  const reply=f.send(b,'v');await b.idle();assert.equal(reply.text,'The gate.');assert(f.removed.includes('test.jpg'))
 })
 await check('Failed Claude launch returns an error instead of throwing on an uninitialized timer',async()=>{
  const f=fixture();f.saved.set('mock.exe','')
  const r=await f.m._test.askClaude({owl:'Owl',flags:'',question:'test'},[],{...f.cfg,claudePath:'mock.exe'},{})
  assert.equal(r.ok,false);assert.match(r.text,/could not start/i)
 })
 await check('Manual game command handoff remains intact',async()=>{
  const f=fixture(),b=f.start({agent:async()=>({ok:true,text:'Saved.\nDO: todo visit town'})})
  const reply=f.send(b,''); await b.idle();assert.equal(reply.cmds[0],'todo visit town'); assert.equal(reply.text,'Saved.')
 })
 console.log('Passed',passed,'Failed',failed);process.exitCode=failed?1:0
}
main().catch(e=>{console.error(e);process.exitCode=1})
