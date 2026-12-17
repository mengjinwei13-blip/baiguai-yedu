// Verify player-facing transitions. The browser audio graph is instrumented
// in a disposable Playwright context while the renderer and event loop run.
import fs from 'node:fs'
import assert from 'node:assert/strict'
import {createHash} from 'node:crypto'
import {launch} from '../browser.mjs'
const folder='qa/sound-audit/input'
const game=createHash('sha256').update(fs.readFileSync('game/lib/play.js')).digest('hex').slice(0,16)
const {browser,page,click,right,wait,shot,errors}=await launch({folder})
const report={game,browser:browser.version(),errors,tests:[],findings:[]}
const ok=(name,passed,details={})=>{
 let q={name,passed:!!passed,...details}
 report.tests.push(q)
 if(!q.passed)report.findings.push(q)
 console.log(name,q.passed,JSON.stringify(details).slice(0,250))
}
const action=async(...targets)=>{for(let t of targets){
 if(t==='~')await right()
 else await click(t)
}}
const graph=()=>page.evaluate(()=>globalThis.audioRecords)
const hero=()=>page.evaluate(()=>{const {m}=window.__night,g=m.g;return {audio:m.audio,setting:g?.audio,music:g?.music,lessons:g?.lessons,top:m.stack.at(-1)?.type,event:m.stack.at(-1)?.event?.name,active:m.stack.at(-1)?.spell?.name,main:m.stack.map(q=>q.type),owned:g?.pets.filter(Boolean).length,seen:g?.seen,items:g&&[g.money,g.lotus,g.stone,g.pots,g.seal],selected:m.stack.at(-1)?.pages,activeRound:m.b?.turn,moves:g?.pets[0].kit}})
const status=()=>page.evaluate(()=>window.__night.m.stack.at(-1)?.type)
const lesson=async()=>{
 const a=[]
 while(await status()==='lesson'){a.push((await hero()).selected);await right()}
 return a.flat()
}
try{
 await page.evaluate(()=>{
  globalThis.audioRecords={casts:[],notes:[]}
  const start=AudioBufferSourceNode.prototype.start,stop=AudioBufferSourceNode.prototype.stop
  const note=OscillatorNode.prototype.start,end=OscillatorNode.prototype.stop
  const q=globalThis.audioRecords
  window.__auditClock=()=>window.__auditContext?.currentTime||0
  AudioBufferSourceNode.prototype.start=function(...a){
   window.__auditContext=this.context
   const rec={start:this.context.currentTime,duration:this.buffer.duration,at:a[0],label:window.__night.m.stack.at(-1)?.spell?.name}
   q.casts.push(rec);this.__trace=rec
   const r=start.apply(this,a)
   this.addEventListener('ended',()=>{rec.end=this.context.currentTime},{once:true})
   return r
  }
  AudioBufferSourceNode.prototype.stop=function(...a){
   if(this.__trace)this.__trace.stop=a[0]||this.context.currentTime
   return stop.apply(this,a)
  }
  OscillatorNode.prototype.start=function(...a){
   window.__auditContext=this.context
   const rec={start:this.context.currentTime,at:a[0],shape:this.type}
   this.__trace=rec
   q.notes.push(rec)
   this.addEventListener('ended',()=>{rec.end=this.context.currentTime},{once:true})
   return note.apply(this,a)
  }
  OscillatorNode.prototype.stop=function(...a){
   if(this.__trace)this.__trace.stop=a[0]||this.context.currentTime
   return end.apply(this,a)
  }
 })
 await action('slots:new','new:1','start:1:1')
 await page.waitForFunction(()=>window.__night.m.stack.at(-1)?.type==='storyline')
 await action('~','~')
 let st=await hero()
 ok('新档默认设置',st.music&&st.setting&&st.audio&&st.owned===1&&st.seen.length===1,{audio:st.audio,music:st.music,lessons:st.lessons})
 await action('dex')
 const notes=await lesson()
 await action('filter:5','pet:63')
 const basis=await lesson(),stateA=await hero()
 await action('demo:63:sig')
 const began=await lesson()
 await wait(80)
 await shot('unowned',160)
 const inspect=await page.evaluate(()=>({subtitle:document.querySelector('.rehearsalTop')?.innerText,tip:document.querySelector('.demoMoves')?.innerText.slice(0,120),count:document.querySelectorAll('.demoMove').length}))
 ok('未结契宠物可进入演武台',inspect.count===13&&inspect.subtitle?.includes('待结契')&&inspect.tip?.includes('不消耗'),{notes,basis,began,...inspect})
 await page.evaluate(()=>{
  const {m}=window.__night,stamp=m.painter.stamp.bind(m.painter)
  window.__observedKeys=[]
  m.painter.stamp=function(k,...args){
   if(m.stack.at(-1)?.type==='rehearsal'&&/^mot/.test(k))window.__observedKeys.push(k)
   return stamp(k,...args)
  }
 })
 const rankTrial=async(id,n)=>{
  await page.evaluate(()=>window.__observedKeys=[])
  await action('demoStar:'+n)
  await page.waitForFunction(([id,n])=>{
   const p=window.__night.m.stack.at(-1)
   return p?.arg===id&&p?.event&&p.star===n&&__observedKeys.some(k=>k.startsWith('mot'+String(id).padStart(2,'0')+'s'+n))
  },[id,n])
  await wait(190)
  return await page.evaluate(()=>{
   const {m}=window.__night,p=m.stack.at(-1)
   return {id:p.arg,title:p.spell.name,actual:m.g.pets[p.arg]?.star??null,shown:p.shown.party[0].star,requested:p.star,selected:document.querySelector('.demoStar.current')?.innerText,keys:[...new Set(__observedKeys.filter(k=>k.startsWith('mot'+String(p.arg).padStart(2,'0')+'s'+p.star)))]}
  })
 }
 const forms=[]
 for(let n of [1,2,3,0,3])forms.push(await rankTrial(63,n))
 ok('太虚鲸四阶预览均调用对应动作帧，未写入未结契宠物',forms.every(q=>q.shown===q.requested&&q.selected===['初遇','一星','二星','三星'][q.requested]&&q.actual===null&&q.title==='天游'&&q.keys.length>0),{forms})
 const coords=await page.locator('.demoMove[data-do="demo:63:sig"]').boundingBox()
 for(let i=0;i<8;i++)await page.mouse.click(coords.x+20,coords.y+15)
 await action('slomo','demo:63:split','demo:63:nova','demo:63:ward','demo:63:heal','demo:63:sig')
 await wait(100)
 const peak=await hero()
 const refreshed=await page.evaluate(()=>{const {m}=window.__night,p=m.stack.at(-1); return {star:p.star,shown:p.shown.party[0].star,slow:p.slow,actual:m.g.pets[63]?.star??null}})
 ok('慢放和换招后仍为预览形态',refreshed.star===3&&refreshed.shown===3&&refreshed.slow&&refreshed.actual===null,refreshed)
 await right();await wait(125)
 const pending=await graph(),stateB=await hero()
 const active=pending.casts.filter(x=>!x.end)
 const overlap=pending.casts.filter((x,i,a)=>i>0&&a[i-1].start+a[i-1].duration>x.start+.012&&(!a[i-1].stop||a[i-1].stop>x.start+.012))
 ok('切换或退出演武时不叠加旧招式',peak.event==='天游'&&pending.casts.length>=12&&active.length===0&&overlap.length===0,{count:pending.casts.length,ended:pending.casts.filter(x=>x.end).length,overlap:overlap.length,active:active.length})
 ok('退出试演后保留完整队伍、物品及见闻',stateB.top==='pet'&&JSON.stringify(stateA.seen)===JSON.stringify(stateB.seen)&&stateB.owned===stateA.owned&&JSON.stringify(stateA.items)===JSON.stringify(stateB.items)&&JSON.stringify(stateA.moves)===JSON.stringify(stateB.moves))
 await action('~','~','settings','toggle:music','~')
 const before=(await graph()).casts.length
 await action('pet:0','demo:0:sig');await lesson()
 await wait(180)
 const musicOff=await graph()
 ok('背景乐关闭时技能照常播放',!(await hero()).music&&musicOff.casts.length===before+1)
 const owned=await rankTrial(0,3)
 ok('已结契讙试演三星时保留本体星级',owned.actual===0&&owned.shown===3&&owned.keys.length>0,{owned})
 const nPlayed=(await graph()).casts.length
 await action('~','~','settings','toggle:audio','~','pet:0','demo:0:sig')
 await wait(120)
 const silent=await graph()
 ok('声音总开关闭后没有启动技能音源',!(await hero()).audio&&silent.casts.length===nPlayed)
 await action('~','~','settings','toggle:audio','quit','home')
 await action('sound')
 const mutedHome=await hero()
 await action('resume')
 await page.waitForFunction(()=>!!window.__night.m.g&&!window.__night.m.shifting)
 const loaded=await hero()
 ok('从标题静音后继续游戏不会突然恢复声音',!mutedHome.audio&&!loaded.audio,{mutedHome:mutedHome.audio,loaded:loaded.audio})
 if(!loaded.audio)await action('settings','toggle:audio','~')
 await page.evaluate(()=>{
  const {C,S,m,open,render}=window.__night
  const g=m.g;g.tutorial=false;g.music=false
  S.contract(g,0,19);g.pets[0].hp=C.stats(g.pets[0]).max
  render();open('meet',null,{entity:{type:'wild',mon:51,lv:19,title:'河伯',id:'0-wild-1'}})
 })
 await action('fight');await lesson()
 const total=(await graph()).casts.length
 const d=await page.locator('[data-do="act:sig"]').boundingBox()
 for(let i=0;i<6;i++)await page.mouse.click(d.x+15,d.y+15)
 await right()
 await page.waitForFunction(()=>!window.__night.m.busy)
 st=await hero()
 const after=(await graph()).casts.length-total
 ok('双击和右键不会在回合内多结算',st.activeRound===2&&after===2&&!st.top,{turn:st.activeRound,after,menu:st.top})
 await action('run','escape')
 await page.waitForFunction(()=>!window.__night.m.b)
 for(const sample of [300,3,'bell']){
  await page.evaluate(async(sample)=>{
   const {C,S,m,open,render,act}=window.__night,g=m.g
   g.tutorial=false;g.fast=true;g.team=[0];g.pets[0].hp=C.stats(g.pets[0]).max
   m.stack=[];m.event=null;m.busy=false
   render();open('meet',null,{entity:{type:'wild',mon:3,lv:18,title:'灯花鬼',id:'0-wild-2'}})
   await act('fight')
   for(let b of [m.shown,m.b]){b.next='hit';b.enemy.shield=Number.isInteger(sample)?sample:0}
   render()
   window.__marks=[]
   const probe=new MutationObserver(()=>{
    const q=m.event
    if(!q||q.actor!==0||!q.landed||q.type!=='cast')return
    window.__marks.push({absorb:q.absorbed,damage:q.dealt,shield:document.querySelector('.dmg.block')?.textContent||null,hp:document.querySelector('.dmg:not(.block):not(.mend)')?.textContent||null})
    probe.disconnect()
   })
   probe.observe(document.getElementById('hud'),{childList:true})
  },sample)
  const key=sample==='bell'?'bell':'hit'
  const tip=await page.locator('[data-do="act:'+key+'"] small').innerText()
  await action('act:'+key)
  await page.waitForFunction(()=>!window.__night.m.busy&&window.__marks.length)
  const details=await page.evaluate(()=>{const {m,C}=window.__night;return {mark:__marks[0],status:document.querySelector('.battleInfo span').innerText,rate:C.chance(m.b),soothe:m.b.soothe}})
  const {mark:v,status:label,rate,soothe}=details
  if(sample==='bell')ok('安魂状态随落符率显示',soothe>0&&label.includes('安魂已生效')&&label.includes(rate+'%'),details)
  else ok(sample===300?'全挡只显示减盾':'破盾同时展示盾和气血变化',v.absorb>0&&tip.includes('盾 −'+v.absorb)&&v.shield==='盾 −'+v.absorb&&(sample===300?!v.damage&&!v.hp:v.damage>0&&tip.includes('气血 −'+v.damage)&&v.hp==='−'+v.damage),{tip,...details})
  await action('run','escape')
  await page.waitForFunction(()=>!window.__night.m.b)
 }
 await page.evaluate(()=>{
  const {m,S,render,open}=window.__night,g=m.g
  m.stack=[];g.z=5;S.contract(g,28,19);g.quests[5]=1
  open('npc')
 })
 await action('errand')
 const hits=(await graph()).notes.length
 await action('drums','drums','drums','~')
 const time=await page.evaluate(()=>__auditClock())
 await wait(2400)
 const score=(await graph()).notes.slice(hits).filter(x=>x.shape==='triangle'&&x.end)
 const pendingHits=score.filter(x=>x.at>time+.10&&x.end>x.at&&(!x.stop||x.stop>x.at))
 ok('试听鼓谱可打断、退出后停播',!pendingHits.length,{beats:score.length,pending:pendingHits.length,remainingSeconds:Math.max(0,...pendingHits.map(x=>x.at-time))})
 assert.deepEqual(errors,[])
 assert.deepEqual(report.findings,[])
}finally{
 fs.writeFileSync('qa/sound-audit/inputs.json',JSON.stringify(report,null,2))
 await browser.close()
}
