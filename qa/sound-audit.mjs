// node qa/sound-audit.mjs [--gpu] [--static] [--time]
// Motion similarity, frequency-time fingerprints, observed battle audio and timing.
// Uses a disposable offline Chrome context. Never mutates player files.
import fs from 'node:fs'
import {createHash} from 'node:crypto'
import assert from 'node:assert/strict'
import {launch} from './browser.mjs'
import {species as D,elements} from '../src/lore.js'
import * as C from '../src/combat.js'
import {direction,gesture} from '../src/performance.js'
import {synthesize} from '../src/voices.js'
import {motionKey} from '../src/forms.js'
import {vision} from '../src/vision.js'
const gpu=process.argv.includes('--gpu'), mode=gpu?'webgl':'canvas'
const digest=f=>createHash('sha256').update(fs.readFileSync(f)).digest('hex').slice(0,16)
const game=digest('game/lib/play.js')
const r=(x,n=3)=>+x.toFixed(n)
const tag=(d,a)=>({name:a.name,key:a.k,caster:d.id,el:a.el,power:a.mult,rare:d.rare,shape:d.shape,fx:a.fx})
const report={game,src:Object.fromEntries(['performance','choreography','forms','audio','voices','combat','effects','vision','main','stage','ui','lore'].map(k=>[k,digest('src/'+k+'.js')]))}
const samples=120
function compareMotion(d,a,b){
 let sq=0,same=0,peak=0
 for(let i=0;i<samples;i++){
  const A=gesture(a.score,i/samples),B=gesture(b.score,i/samples)
  const dist=(A.x-B.x)**2+(A.y-B.y)**2+40000*Math.sin((A.r-B.r)/2)**2
  peak=Math.max(dist,peak)
  sq+=dist
  if(motionKey(d.id,0,A.phase,A.amount)===motionKey(d.id,0,B.phase,B.amount))same++
 }
 return {name:d.name,a:a.name,b:b.name,ms:[a.score.ms,b.score.ms],px:r(Math.sqrt(sq/samples)),peak:r(Math.sqrt(peak)),sameFrame:r(same/samples),pose:[a.score.pose,b.score.pose],fx:[a.score.path,b.score.path],voice:[a.score.voice,b.score.voice]}
}
function staticCombat(){
 let motions=[],checked=0,wasN=0
 const named=new Map(),fighters=D.map(d=>C.fighter(C.makePet(d.id,32)))
 for(let d of D){
  const kit=Object.values(C.moves(d)).map(a=>({...a,ev:tag(d,a),score:direction(tag(d,a))}))
  for(let [i,a] of kit.entries()){
   for(let b of kit.slice(i+1))motions.push(compareMotion(d,a,b))
   if(!named.has(a.name))named.set(a.name,a)
   if(a.k==='sig'&&(d.rare||d.king))assert(a.score.featured,d.name)
   if(a.mult===0)continue
   const f=fighters[d.id]
   if(d.el===5)assert([-1,5].includes(a.el))
   for(const target of fighters){
    checked++
    const direct=C.damage(f,target,a)
    if(d.el===5||target.el===5){
     assert.equal(C.cycle(a.el,target.el),1)
     assert.equal(direct,C.damage(f,target,{...a,el:-1}))
     wasN++
    }
   }
  }
 }
 motions.sort((a,b)=>a.px-b.px)
 const seen=new Set(),nearest=[]
 const rare=[]
 for(let {ev,score} of named.values())if(score.featured){
  let names=[],items=[]
  const stage={put(k,...v){names.push(k);items.push([k,...v])},halo(...v){this.put('halo',...v)}}
  for(let j=0;j<15;j++)vision(stage,ev,j/14,score,false)
  assert(names.some(k=>k!=='shadow'),D[ev.caster].name)
  rare.push({name:ev.name,species:D[ev.caster].name,items:names.length,fx:[...new Set(names)],scene:createHash('sha256').update(JSON.stringify(items)).digest('hex').slice(0,16)})
 }
 let maxJump=0
 for(const {score} of named.values()){
  for(let i=1,prev=gesture(score,0);i<=500;i++){
   const curr=gesture(score,i/500)
   if(prev.phase===curr.phase)maxJump=Math.max(maxJump,Math.abs(prev.amount-curr.amount))
   prev=curr
  }
 }
 report.maxPoseJump=r(maxJump,5)
 assert(maxJump<.15)
 report.rare={count:rare.length,distinct:new Set(rare.map(q=>q.scene)).size,scenes:rare}
 assert.equal(report.rare.count,33)
 assert.equal(report.rare.distinct,33)
 report.demoTests=motions.filter(m=>['蚌精','麒麟','肥遗','乘黄','鸣蛇','朱厌'].includes(m.name)&&['明珠照','麟角佑','旱火','驰风','磬音','兵燹'].includes(m.a)&&['回春','安魂铃','燎原','破晓','护铃','留爪'].includes(m.b))
 for(const m of motions){
  let key=m.a+'-'+m.b
  if(seen.has(key))continue
  nearest.push(m);seen.add(key)
  if(nearest.length>=18)break
 }
 report.mechanics={species:D.length,neutralPets:D.filter(d=>d.el===5).map(d=>d.name),attributes:elements,damageCases:checked,neutralDamageCases:wasN,skills:named.size}
 report.motion={samples,pairs:motions.length,min:motions[0].px,median:motions[Math.floor(motions.length*.5)].px,nearest}
 return Array.from(named.values())
}
// Hann-windowed radix-2 transform. Log-frequency quarter-octave bins.
function describeAudio(wave,sr=24000){
 const N=1024,nFrames=50,bins=32
 const h=Float64Array.from({length:N},(_,i)=>.5-.5*Math.cos(i*2*Math.PI/(N-1)))
 const binFor=Array.from({length:N/2},(_,i)=>C.clamp(Math.floor(4*Math.log2(Math.max(1,i)*sr/N/56)),0,bins-1))
 const order=Array.from({length:N},(_,i)=>parseInt(i.toString(2).padStart(10,'0').split('').reverse().join(''),2))
 const a=new Float64Array(N),b=new Float64Array(N),spec=new Float64Array(nFrames*bins)
 for(let f=0;f<nFrames;f++){
  const start=Math.round((f+.5)*wave.length/nFrames-N/2)
  for(let i=0;i<N;i++)a[order[i]]=(wave[i+start]||0)*h[i]
  b.fill(0)
  for(let size=2;size<=N;size*=2){
   const half=size/2
   for(let j=0;j<half;j++){
    const c=Math.cos(-2*Math.PI*j/size),s=Math.sin(-2*Math.PI*j/size)
    for(let i=j;i<N;i+=size){
     const k=i+half
     const R=c*a[k]-s*b[k],I=c*b[k]+s*a[k]
     a[k]=a[i]-R;b[k]=b[i]-I;a[i]+=R;b[i]+=I
    }
   }
  }
  for(let i=1;i<N/2;i++)spec[f*bins+binFor[i]]+=a[i]**2+b[i]**2
 }
 let sum=0,max=0,rms=0
 for(let i=0;i<spec.length;i++){spec[i]=Math.sqrt(spec[i]);sum+=spec[i]**2}
 for(let i=0;i<spec.length;i++)spec[i]/=Math.sqrt(sum)
 for(let x of wave){max=Math.max(max,Math.abs(x));rms+=x*x}
 return {spec,peak:r(max),rms:r(Math.sqrt(rms/wave.length)),ms:r(wave.length*1000/sr)}
}
function audioComparison(kit,fast=false){
 const waves=kit.map(a=>{
  const ms=fast?Math.round(a.score.ms*.39):a.score.ms
  return {name:a.name,voice:a.score.voice,...describeAudio(synthesize({...a.ev,ms},24000,fast))}
 })
 let pairs=[]
 for(let [i,a] of waves.entries())for(let b of waves.slice(i+1)){
  let v=0
  for(let j=0;j<a.spec.length;j++)v+=a.spec[j]*b.spec[j]
  pairs.push({a:a.name,b:b.name,voices:[a.voice,b.voice],ms:[a.ms,b.ms],cosine:r(v,5)})
 }
 pairs.sort((a,b)=>b.cosine-a.cosine)
 const rms=waves.map(q=>q.rms)
 const result={fast,unique:waves.length,pairs:pairs.length,rms:[Math.min(...rms),Math.max(...rms)],peak:Math.max(...waves.map(q=>q.peak)),median:pairs[Math.floor(pairs.length/2)].cosine,max:pairs[0].cosine,closest:pairs.slice(0,12)}
 assert(result.max<.999,JSON.stringify(result.closest[0]))
 return result
}
if(!process.argv.includes('--time')){
 const kit=staticCombat()
 report.audio={standard:audioComparison(kit),fast:audioComparison(kit,true)}
 console.log(report.mechanics, report.motion.min, report.audio.standard.closest.slice(0,6), report.audio.fast.closest.slice(0,4))
}
const folder='qa/sound-audit'
fs.mkdirSync(folder,{recursive:true})
if(process.argv.includes('--static')){
 fs.writeFileSync(folder+'/offline.json',JSON.stringify(report,null,2))
 process.exit(0)
}
const {browser,page,click,right,wait,errors}=await launch({folder:folder+'/'+mode,gpu})
try{
 report.runtime={browser:browser.version(),mode,errors,casts:[]}
 await page.evaluate(async()=>{
  const {S,m,arrive}=window.__night,g=S.blank(1)
  g.tutorial=false;g.flags.intro=true;g.audio=true;g.music=false
  for(const id of [0,1,4,5,20,26,31,48,50,51,61,62,63])S.contract(g,id,18)
  await arrive(g,1)
  const start=AudioBufferSourceNode.prototype.start
  const old=m.painter.battleFrame.bind(m.painter), stamp=m.painter.stamp.bind(m.painter)
  const trace=globalThis.observed={samples:[],draws:[],changes:[]}
  AudioBufferSourceNode.prototype.start=function(...args){
   const b=this.buffer,q=b?.getChannelData(0)
   let rms=0,peak=0
   for(let v of q||[]){rms+=v*v;peak=Math.max(peak,Math.abs(v))}
   trace.samples.push({t:performance.now(),scheduled:args[0],state:this.context.state,latency:this.context.outputLatency,gap:this.context.currentTime-args[0],ms:b?b.duration*1000:0,rms:b?Math.sqrt(rms/q.length):0,peak})
   return start.apply(this,args)
  }
  const seen=new Set()
  new MutationObserver(()=>{
   const ev=m.event
   if(!ev||ev.type!=='cast')return
   const time=performance.now()
   const key=ev.start+'_'+ev.landed
   if(seen.has(key))return
   seen.add(key)
   trace.changes.push({t:time,start:ev.start,name:ev.name,ms:ev.ms,landed:ev.landed,actor:ev.actor,el:ev.el,key:ev.key,rare:ev.rare,caster:ev.caster,weak:ev.weak,power:ev.power,damage:ev.dealt,healed:ev.restored,display:document.querySelector('.dmg:not(.mend)')?.textContent,shownHealing:document.querySelector('.dmg.mend')?.textContent,shown:m.shown.party[0].hp,foe:m.shown.enemy.hp,info:document.querySelector('.battleInfo b')?.innerText,tip:document.querySelector('.battleInfo span')?.innerText})
  }).observe(document.getElementById('hud'),{childList:true})
  let current
  m.painter.battleFrame=function(t,s){
   if(s.event?.type==='cast'){
    current={start:s.event.start,t:performance.now(),landed:s.event.landed,keys:[]}
    trace.draws.push(current)
   }
   old(t,s)
   if(current){current.end=performance.now();current=null}
  }
  m.painter.stamp=function(key,...args){
   if(current&&/^(mot|m\d\d)/.test(key))current.keys.push(key)
   return stamp(key,...args)
  }
 })
 const renderer=await page.evaluate(()=>window.__night.m.painter.gpu?'webgl':'canvas')
 assert.equal(renderer,mode)
 for(const [id,foe,key,fast,low] of [[0,4,'sig',false,false],[4,51,'sig',false,false],[61,4,'sig',false,false],[62,63,'sig',true,false],[63,61,'sig',false,true],[63,62,'hit',true,true],[0,61,'paw',true,true],[0,63,'bell',true,false],[0,63,'hit',true,false],[62,4,'sig',false,false],[50,48,'sig',false,false],[26,1,'sig',false,false]]){
  await page.evaluate(([id,foe,key,fast,low])=>{
   const {S,C,m,open,render}=window.__night,g=m.g
   m.b=null;m.shown=null;m.event=null;m.stack=[];m.busy=false
   g.fast=fast;g.low=low;g.team=[id]
   m.painter.quality(low)
   render()
   open('meet',null,{entity:{type:'wild',mon:foe,title:'对手',lv:18,id:'0-wild-1'}})
  },[id,foe,key,fast,low])
  await click('fight')
  await page.evaluate(()=>{
   const {m}=window.__night
   m.b.next=m.shown.next='sig'
   observed.samples.length=observed.draws.length=observed.changes.length=0
  })
  await click('act:'+key)
  await page.waitForFunction(()=>!window.__night.m.busy&&observed.changes.length>=2)
  const {samples:src,draws,changes}=await page.evaluate(()=>observed)
  assert.equal(src.length,2,JSON.stringify({id,key,foe,src,changes}))
  assert.equal(changes.length,4,JSON.stringify({id,key,foe,src,changes}))
  for(let i=0;i<2;i++){
   const start=changes[2*i],end=changes[2*i+1],sound=src[i],score=direction(start)
   const {actor,ms,name,caster}=start
   const time=score.beat*ms
   const frames=draws.filter(q=>q.start===start.start)
   const keys=Array.from(new Set(frames.flatMap(q=>q.keys.filter(k=>k.startsWith('mot'+String(caster).padStart(2,'0')+'s0')))))
   const renderAfter=frames.find(q=>q.landed)
   const row={name,caster,actor,fast,low,ms,frames:frames.length,keys,expectedHit:r(time),actualHit:r(end.t-start.start),hitOffset:r(end.t-start.start-time),soundOffset:r(sound.t-start.start),renderOffset:renderAfter?r(renderAfter.t-start.start-time):null,baseLatency:r(sound.latency*1000),soundMs:r(sound.ms),peak:r(sound.peak),rms:r(sound.rms),soundState:sound.state,damage:end.damage,buff:end.weak,tip:end.tip}
   assert.equal(start.landed,false);assert.equal(end.landed,true)
   assert.equal(start.display,undefined)
   assert.equal(start.shownHealing,undefined)
   if(end.healed)assert.equal(end.shownHealing,'+'+end.healed)
   row.healed=end.healed
   if(end.damage)assert.equal(end.display,'−'+end.damage)
   if(id>=61||foe>=61)assert.equal(end.weak,1)
   assert(sound.rms>.035&&sound.peak<=.96&&sound.ms>=ms)
   report.runtime.casts.push(row)
  }
  console.log(id,foe,key,'x',fast?'fast':'standard',low?'eco':'high',report.runtime.casts.slice(-2).map(q=>[q.name,q.frames,q.hitOffset,q.renderOffset,q.soundOffset,q.keys.length]))
 }
 assert.deepEqual(errors,[])
 const all=report.runtime.casts
 const extrema=k=>{const vals=all.map(q=>q[k]).filter(q=>q!=null).sort((a,b)=>a-b);return [vals[0],vals[Math.floor(vals.length/2)],vals.at(-1)]}
 report.runtime.measurements=Object.fromEntries(['hitOffset','renderOffset','soundOffset','frames','baseLatency'].map(k=>[k,extrema(k)]))
 report.runtime.skipped=all.filter(q=>q.renderOffset==null).map(q=>q.name)
 report.runtime.noWindup=all.filter(q=>!q.keys.some(k=>k.includes('s0p'))).map(q=>q.name)
 report.runtime.noAttack=all.filter(q=>!q.keys.some(k=>k.includes('s0a'))).map(q=>q.name)
 console.log('PASS',mode,report.runtime.casts.length,report.runtime.measurements,report.runtime.skipped,report.runtime.noAttack)
}finally{
 fs.writeFileSync(folder+'/'+mode+'.json',JSON.stringify(report,null,2))
 await browser.close()
}
