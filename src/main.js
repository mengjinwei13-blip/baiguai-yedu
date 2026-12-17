import * as A from './errands.js'
import * as P from './board.js'
import * as S from './state.js'
import * as C from './combat.js'
import * as UI from './ui.js'
import {towns as zones,species as D,phases,secrets} from './lore.js'
import {direction} from './performance.js'
import {lessons,triggers} from './lessons.js'
import {script} from './chronicle.js'
import {Stage,prepare,prepareZone,size,warmActors,loadBloom,dismissBloom} from './stage.js'
import {sfx,soundOn,music,endSample,stopDrums} from './audio.js'
const $=k=>document.getElementById(k)
const stage=$('stage'),panel=$('panel'),hud=$('hud'),labels=$('labels'),hover=$('hover'),notice=$('notice')
const m={g:null,slot:0,b:null,stack:[],audio:true,entities:[],walk:false,face:1,to:null,cx:0,pace:0,hover:'',ready:false,busy:false,event:null,ticker:'',shifting:false}
let scale=1,timeout=0,lastFrame=0,lastSaved=0,lastFresh=0,lastTick=0,t=0
const wait=ms=>new Promise(r=>setTimeout(r,ms))
const top=()=>m.stack.at(-1)
function fit(){
 scale=Math.min(innerWidth/1440,innerHeight/810)
 stage.style.transform='translate(-50%, -50%) scale('+scale+')'
}
addEventListener('resize',fit);fit()
function mouse(e){
 let b=stage.getBoundingClientRect()
 return {x:(e.clientX-b.x)/scale,y:(e.clientY-b.y)/scale}
}
function toast(msg,ms=2450){
 clearTimeout(timeout);notice.textContent=msg;notice.className='active'
 timeout=setTimeout(()=>{notice.className=''},ms)
}
function persist(){
 if(!m.g||m.b||m.shifting)return
 let ok=S.save(m.g,m.slot)
 if(!ok&&!m.saveFail)toast('自动存档不可用，可在设置里导出灯簿。',5800)
 m.saveFail=!ok;lastSaved=m.g.seconds
 return ok
}
addEventListener('pagehide',persist)
document.addEventListener('visibilitychange',()=>{
 if(document.hidden)persist()
 soundOn(!document.hidden&&m.audio&&m.touched);lastFrame=performance.now()
})
function readSlots(){
 m.slots=[1,2,3].map(i=>{try{return S.load(i)}catch{return null}})
}
function home(){
 Object.assign(m,{stack:[],b:null,g:null,slot:0,to:null,walk:false})
 readSlots();render()
}
function board(){
 const g=m.g
 if(!g||m.b){labels.innerHTML='';return}
 const old=new Map(m.entities.map(e=>[e.id,e]))
 m.entities=S.sceneEntities(g)
 for(const ent of m.entities){
  const prev=old.get(ent.id)
  if(prev&&ent.mon===prev.mon)for(const k of ['rx','ry','clock','dir'])ent[k]=prev[k]
 }
 warmActors(g,m.entities)
 labels.innerHTML=UI.worldLabels(m)
 m.entities.forEach((e,i)=>{
  const el=e.node=labels.children[i]
  let [w,h]=size(e.asset,e.width,e.type==='boss'?202:e.mon!=null?144:e.width*1.5)
  e.ax=(e.rx??e.x)-m.cx;e.ay=e.ry??e.y;e.w=w;e.h=h
  el.style.width=Math.round(Math.max(w,68))+'px';el.style.height=Math.round(h+8)+'px'
  el.style.zIndex=Math.floor(e.y)
 })
 positionLabels()
}
function positionLabels(){
 for(const e of m.entities){
  const show=Math.abs(e.x-m.cx-720)<1120&&e.ax>=-135&&e.ax<=1575
  const s=e.node.style
  if(!show){if(s.display!=='none')s.display='none';continue}
  if(s.display)s.removeProperty('display')
  const caption=e.node.firstElementChild
  const head=e.ay-e.h-24
  const covered=e.type==='wild'&&Math.abs(e.ax-(m.g.x-m.cx))<95&&head>m.g.y-176&&head<m.g.y-68
  const hidden=e.ax<95||e.ax>1345||covered&&m.hover!==e.id
  if(caption&&caption.hidden!==hidden){caption.hidden=hidden;caption.style.visibility=hidden?'hidden':''}
  if(e.type==='wild'){
   let w=Math.ceil(Math.max(e.w,68))+'px',h=Math.ceil(e.h+8)+'px'
   if(s.width!==w)s.width=w
   if(s.height!==h)s.height=h
   s.zIndex=Math.floor(e.ry??e.y)
  }
  s.transform='translate3d('+Math.round(e.ax-Math.max(e.w,68)*.5)+'px,'+Math.round(e.ay-e.h-6)+'px,0)'
 }
 const line=$('trackpos')
 if(line)line.style.left=100*m.g.x/S.worldWidth(m.g)+'%'
}
function render(updateBoard=true){
 hover.style.display='none'
 if(updateBoard)board()
 hud.innerHTML=!m.g?UI.home(m):m.b?UI.battle(m):UI.worldHud(m)
 stage.className=!m.g?'titleScene':m.b?'fighting':'explore'
 display()
}
function display(){
 const p=top()
 if(p){clearTimeout(timeout);notice.className=''}
 stage.classList.toggle('cinema',p?.type==='storyline'||p?.type==='rehearsal')
 hover.style.display='none';m.hover=''
 panel.className=!p?'':p.type==='storyline'?'show film':p.type==='rehearsal'?'show rehearsal':p.type==='npc'||p.type==='ferry'||p.type==='finish'?'show talk':'show'
 panel.innerHTML=p?UI.modal(m,p):''
}
function educate(list=[],note=''){
 const g=m.g
 if(!g?.tutorial||m.busy||top()?.type==='lesson')return false
 const pages=[...new Set(list)].filter(k=>lessons[k]&&!g.lessons.includes(k))
 if(!pages.length)return false
 g.lessons.push(...pages)
 m.stack.push({type:'lesson',pages,note,auto:true})
 persist();return true
}
function open(type,arg,more={}){
 const exists=['dex','pet','team','map','log','bag','shop','inn','settings','form','help','wardrobe','trials'].includes(type)?m.stack.findIndex(p=>p.type===type&&(type!=='pet'&&type!=='form'||String(p.arg)===String(arg))):-1
 if(exists!==-1){
  m.stack.length=exists+1
  if(arg!==undefined)top().arg=arg
 }else m.stack.push({type,arg,...more})
 const e=more.entity
 const help=type==='result'&&e?.type==='boss'?['relic','stone']:type==='meet'?(e.type==='boss'?['keeper']:['meet',D[e.mon].hidden?'rare':'',D[e.mon].el===5?'neutral':'','seal']):triggers[type]
 if(type==='intro'){
  for(const key of ['travel','save'])if(!m.g.lessons.includes(key))m.g.lessons.push(key)
 }else if(type==='pet')educate([...help,...D[arg]?.el===5?['neutral']:[]])
 else if(type!=='board'||m.g.pets[zones[m.g.z].want])educate(help)
 display()
}
function showStory(kind,z=m.g.z,replay=false){
 const p=Object.assign(script(m.g,kind,z),{replay,start:t})
 m.stack.push(p)
 loadBloom(['ending','prologue'].includes(kind)?null:z)
 display();sfx('lantern')
}
function conclude(p){
 const g=m.g
 m.stack.pop()
 if(!p.replay&&p.kind==='memory'&&g.ending&&!g.watched)return showStory('ending')
 dismissBloom(g)
 if(p.replay)return display()
 switch(p.kind){
  case 'prologue':g.flags.intro=true;persist();open('intro');break
  case 'arrival':open('npc');break
  case 'thanks':open('unlocked');break
  case 'ending':g.watched=true;persist();open('finish');break
  default:render();break
 }
}
function back(){
 const p=top()
 if(m.b?.forced&&p?.type==='swap'){toast('请选择一位清醒的伙伴');return}
 if(p?.type==='aid')stopDrums()
 if(p?.type==='rehearsal'){endSample();warmActors(m.g,m.entities)}
 if(p?.type==='storyline')return conclude(p)
 if(p?.type==='intro'){m.g.flags.intro=true;persist()}
 if(p?.type==='finish'){m.g.watched=true;persist()}
 if(p?.type==='result'&&p.entity?.type==='boss'&&!p.entity.rematch&&p.result!=='loss'){
  m.stack=[];return showStory('memory')
 }
 if(p){m.stack.pop();display();sfx('back')}
}
function close(){m.stack=[];display()}
const confirm=(head,words,action,label)=>open('confirm',null,{head,words,action,label})
const info=(head,words,action,label)=>open('info',null,{head,words,action,label})
function change(msg,sound='item'){
 persist();render();if(msg)toast(msg)
 if(sound)sfx(sound)
}
function sync(){
 let g=m.g
 m.cx=C.clamp(g.x-664,0,S.worldWidth(g)-1440);m.petX=g.x-121;m.petY=g.y+26
 m.entities=[];m.petFace=1;m.chase=false;m.face=1;m.to=null;m.walk=false;m.hover='';m.pace=0
 lastSaved=g.seconds;lastFresh=g.seconds
 m.painter.quality(g.low)
}
async function arrive(g,slot,intro=false){
 if(m.shifting)return
 m.shifting=true
 $('curtain').className='active'
 $('curtain').textContent=S.place(g)
 try{
  await Promise.all([prepareZone(g.z,g.inner),wait(210)])
  if(m.titleAudio!=null){g.audio=m.titleAudio;m.titleAudio=null}
  Object.assign(m,{g,slot,stack:[],audio:g.audio,b:null,busy:false})
  soundOn(m.audio);sync();render()
  if(intro)showStory('prologue')
  else if(g.ending&&!g.watched)showStory('ending')
  else toast(g.inner?'秘境　·　'+secrets[g.z].title:zones[g.z].style+'　·　'+zones[g.z].title)
  m.painter.worldFrame(t,m);positionLabels();sfx('open')
 }catch(e){
  console.error(e);toast('地图加载失败，请用完整游戏文件重新打开。')
 }finally{
  m.shifting=false;$('curtain').className='';persist()
 }
}
function travel(z){
 let g=structuredClone(m.g)
 if(!S.travel(g,z))return toast(S.lock(g,z))
 return arrive(g,m.slot)
}
function nearest(fn){
 return m.entities.filter(fn).sort((a,b)=>Math.abs(a.x-m.g.x)-Math.abs(b.x-m.g.x))[0]
}
function follow(e){
 if(!e)return toast('此处暂时无人。去客栈静修后再来吧。')
 close()
 const g=m.g
 const ex=e.rx??e.x,ey=e.ry??e.y
 let dir=g.x<=ex?1:-1
 if(ex<225)dir=-1
 const gap=Math.max(106,e.width*.54+61)
 let best=null
 for(const sign of [dir,-dir])for(const dx of [0,42,-24])for(const dy of [e.dy<0?46:-37,92,-98,0]){
  let x=C.clamp(ex-sign*(gap+dx),73,S.worldWidth(g)-73),y=S.walkY(x,ey+dy,g.z)
  let cost=(sign!==dir?58:0)+Math.abs(dx)*.82+Math.abs(dy)*.14+Math.abs(x-g.x)*.016
  if(Math.abs(ex-x)<gap-18)cost+=72
  for(const o of m.entities){
   if(o===e||Math.abs(o.x-x)>210)continue
   let d=Math.hypot(x-(o.rx??o.x),(y-(o.ry??o.y))*.78)
   cost+=Math.max(0,69+o.width*.44-d)*(o.mon!=null?3:1.9)
  }
  if(!best||cost<best.cost)best={x,y,cost,dir:sign,id:e.id}
 }
 m.to=best
 sfx('click')
}
function stop(){
 m.to=null;m.walk=false;m.hover=''
}
function encounter(e){
 let g=m.g
 switch(e.type){
  case 'sign':case 'exit':open('map',e.type==='exit'?Math.min(g.z+1,9):g.z);break
  case 'npc':{
   const met=g.met[g.z]
   g.flags.start=true;g.met[g.z]=true;persist();render()
   if(!met)showStory('arrival')
   else open('npc')
   break
  }
  case 'portal':open('passage',e.n);break
  case 'story':open('story');break
  case 'altar':open('shrine',null,{order:[]});break
  case 'ferry':open('ferry');break
  case 'well':open('inn');break
  case 'boss':case 'wild':
   if(!g.seen.includes(e.mon)){g.seen.push(e.mon);persist()}
   open('meet',null,{entity:e});break
  default:{
   let msg=S.collect(g,e)
   if(msg){
    if(e.type==='clue')open('clue')
    else educate([e.type,...(e.type==='chest'?['bag','seal',e.n===1?'stone':'']:e.type==='herb'?['pots']:[])],msg)
    change(top()?.type==='lesson'?'':msg)
   }
  }
 }
}
function tick(dt){
 let g=m.g
 if(m.b||!g||m.shifting)return
 const to=m.to
 if(top()||!to)m.walk=false
 else{
  let dx=to.x-g.x,dy=to.y-g.y,dist=Math.hypot(dx,dy)
  const step=Math.min(dt*(to.id&&Math.abs(dx)>1180?735:466),dist)
  if(dist>.01){
   g.x+=step*dx/dist;g.y=S.walkY(g.x,g.y+dy*step/dist,g.z)
   if(Math.abs(dx)>1)m.face=dx>0?1:-1
   m.walk=true;m.pace+=step*.030
  }
  if(dist<=step+1){
   g.x=to.x;g.y=to.y
   stop();persist()
   if(to.id){
    let e=m.entities.find(e=>e.id===to.id)
    if(e){m.face=to.dir;encounter(e)}
   }
  }
 }
 // Let the companion drift to a free spot beside the player when a wild creature is in the way.
 // Compare the silhouette of the companion against each landmark. Where two
 // sites flank the player, let the pet step forward or back on the path.
 const width=S.worldWidth(g)
 let best=null
 function consider(delta,offset){
  const x=C.clamp(g.x+m.face*delta,45,width-45),y=S.walkY(x,g.y+offset,g.z)
  const home=Math.abs(Math.abs(delta)-114)
  let cost=(delta>0?39:0)+home*.48+Math.abs(offset-34)*.49
  if(Math.abs(g.x-x)<85)cost+=130
  for(const e of m.entities){
   const ex=e.rx??e.x,ey=e.ry??e.y
   const dx=Math.abs(ex-x)
   if(dx>205)continue
   const gap=ey>=y?Math.max(0,ey-y-(e.h||94)*.89):Math.max(0,y-ey-71)
   const dist=Math.hypot(dx,gap)
   const margin=53+(e.w||e.width)*.38
   cost+=Math.max(0,margin-dist)*(e.mon!=null?2.8:2)
   if(dx<36+(e.w||e.width)*.29&&gap<4)cost+=95
  }
  if(!best||cost<best.cost)best={x,y,cost}
 }
 consider(-114,34)
 if(!m.walk&&best.cost>0){
  for(const delta of [-149,-92,114,151,-206,206,-259,259])consider(delta,34)
  if(best.cost>22)for(const offset of [104,-48,-118])for(const delta of [-114,-159,114,151])consider(delta,offset)
 }
 const px=best.x,py=best.y
 m.chase=Math.hypot(px-m.petX,py-m.petY)>14
 m.petFace=m.chase&&Math.abs(px-m.petX)>12?Math.sign(px-m.petX):m.face
 m.petX+=(px-m.petX)*(1-Math.exp(-dt*7))
 m.petY+=(py-m.petY)*(1-Math.exp(-dt*9))
 m.cx+=(C.clamp(g.x-677,0,S.worldWidth(g)-1440)-m.cx)*(1-Math.exp(-dt*7.6))
 if(!top()&&g.seconds-lastFresh>1){
  lastFresh=g.seconds
  if(Object.values(g.gone).some(n=>n<=g.seconds)){
   for(let k in g.gone)if(g.gone[k]<=g.seconds)delete g.gone[k]
   render()
  }
 }
 if(g.seconds-lastSaved>=25)persist()
}
function loop(now){
 requestAnimationFrame(loop)
 if(!m.ready||m.shifting||document.hidden)return
 const limit=m.g?.low?33:16
 if(now-lastFrame<limit-.8)return
 let dt=Math.min(.115,(now-lastFrame)/1000);lastFrame=now;t+=dt
 if(m.g)m.g.seconds+=dt
 music(m.g?.z||0,!!m.b,document.hidden,m.g?.music===false||top()?.type==='rehearsal')
 if(top()?.type==='rehearsal'){
  const demo=top()
  if(demo.event&&performance.now()>demo.event.start+demo.event.ms)demo.event=null
  return m.painter.battleFrame(t,demo)
 }
 if(top()?.type==='storyline')return m.painter.cinema(t,m,top())
 if(top()&&!m.busy&&now-lastTick<48)return
 lastTick=now
 if(!m.g)return m.painter.home(t)
 if(m.b)return m.painter.battleFrame(t,m)
 tick(dt);m.painter.worldFrame(t,m);positionLabels()
}
async function rehearse(id,key='sig',slow=false,rank){
 const g=m.g,d=D[id]
 if(!d||m.b)return
 const last=top(),base=g.pets[id]||C.makePet(id,1)
 const star=rank??(last?.type==='rehearsal'&&last.arg===id?last.star:base.star)
 if(!Number.isInteger(star)||star<0||star>3)return
 const q={...base,star},spell=C.moves(q)[key]
 if(!spell)return
 if(last?.type==='rehearsal'){endSample();m.stack.pop()}
 const shown=C.createBattle([{...q,hp:C.stats(q).max}],C.makePet(id===31?3:31,Math.min(q.lv+1,36)))
 const p={type:'rehearsal',arg:id,spell,slow,star,g,cx:m.cx,shown,event:null}
 m.stack.push(p);display()
 await warmActors(g,m.entities,shown)
 if(top()!==p)return
 const ev={type:'cast',actor:0,key,name:spell.name,caster:id,el:spell.el,power:spell.mult,rare:d.rare,shape:d.shape,fx:spell.fx,demo:true}
 ev.ms=Math.round(direction(ev).ms*(slow?2:1))
 sfx('skill',ev.el,ev);ev.start=performance.now();p.event=ev
 if(!document.hidden)m.painter.battleFrame(t,p)
}
function fight(e){
 const g=m.g
 m.stack=[];stop();persist()
 m.b=e.type==='trial'?S.trialBattle(g,e.id):S.encounter(g,e);m.foe=e;m.shown=structuredClone(m.b);m.event=null
 m.ticker=e.type==='trial'?e.name+'照影 · '+e.rule:(m.b.boon?'「'+m.b.boon+'」'+S.boonNames[m.b.boon]+'　':'')+(m.b.boss&&g.puzzle[g.z]&&!e.rematch?'灯祠庇护 · 全队获得护盾':'先看敌方意图，再选招式')
 m.actorsReady=warmActors(g,m.entities,m.b)
 educate(['fight','cycle'])
 render();sfx('battle')
}
async function round(action){
 const b=m.b
 if(!b||m.busy||!C.validAction(b,action))return
 close();m.busy=true
 await m.actorsReady
 const events=C.perform(b,action)
 for(const e of events){
  const score=e.type==='cast'?direction(e):null
  const length=score?.ms??({capture:960,miss:880,burn:460,relay:1760,swap:670,pot:600,run:350})[e.type]??605
  const fast=m.g.fast,ms=fast?Math.round(length*(e.type==='relay'?.54:.39)):length
  m.event={...e,ms,fast,landed:!score}
  if(!score)m.shown=e.snapshot
  sfx(e.type==='cast'?'skill':({burn:'cast',capture:'collect',swap:'open',pot:'heal'})[e.type]||e.type,e.el,m.event)
  m.event.start=performance.now()
  render(false)
  if(score){
   // Render both pivotal poses even if a frame callback is delayed by a texture upload.
   if(!document.hidden)m.painter.battleFrame(t,m)
   await wait(Math.max(0,ms*score.beat+ m.event.start-performance.now()))
   m.event.landed=true;m.shown=e.snapshot
   render(false)
   if(!document.hidden)m.painter.battleFrame(t,m)
  }
  await wait(Math.max(0,ms+m.event.start-performance.now()))
 }
 m.event=null;m.busy=false
 if(!b.result){
  m.shown=structuredClone(b);m.ticker=events.map(q=>q.text).join('　·　')
  if(b.forced){m.stack=[{type:'swap'}];educate(['swap'])}
  render(false)
 }else{
  let e=m.foe,completed=!m.g.ending,lines=S.settle(m.g,b,e)
  m.b=null;m.shown=null;m.foe=null;persist()
  if(b.result==='loss')sync()
  if(b.result==='run'){toast('已脱离战斗');render();return}
  m.stack=[{type:'result',entity:e,lines,result:b.result,completed:completed&&m.g.ending}]
  const gained=[]
  if(b.boss&&!e.rematch&&b.result==='win')gained.push('relic')
  if(b.result==='loss')gained.push('loss')
  if(lines.some(x=>x.includes('灵石')))gained.push('stone')
  if(lines.some(x=>x.includes('灵露')))gained.push('lotus')
  educate(gained)
  render();sfx(b.result==='loss'?'fail':'win')
 }
}
function toFile(){
 const link=document.createElement('a')
 const obj=new Blob([JSON.stringify({...m.g,t:Date.now()})],{type:'application/json'})
 link.href=URL.createObjectURL(obj);link.download='百怪夜渡-卷'+m.slot+'-'+zones[m.g.z].name+'.json';link.click()
 setTimeout(()=>URL.revokeObjectURL(link.href),10000)
}
$('file').addEventListener('change',async e=>{
 const file=e.target.files[0]
 if(!file)return
 e.target.value=''
 try{
  if(file.size>300000)throw Error('文件过大')
  m.imported=S.readData(await file.text())
  let i=m.slots.findIndex(x=>!x)
  if(i<0)i=m.slots.indexOf(m.slots.slice().sort((a,b)=>a.t-b.t)[0])
  confirm('导入灯簿','将「'+zones[m.imported.z].name+'」的进度写入卷'+phases[i]+(m.slots[i]?'，覆盖此卷原有的进度。':'。'),'restore:'+(i+1),'导入并出发')
 }catch{toast('无法读取这份灯簿，请选取本游戏导出的 JSON 存档。')}
})


async function act(id){
 if(m.shifting||!m.ready||m.busy)return
 const [k,a,b,c]=id.split(':'),i=Number(a),j=Number(b)
 const {g}=m,p=top(),z=g?.z,zone=zones[z]
 m.touched=true;soundOn(m.audio)
 if(!['demo','slomo','demoStar','drums','aidTap'].includes(k))sfx('click')
 if(m.to&&!p&&k!=='go')stop()
 if(p?.type==='intro'&&k==='find'){g.flags.intro=true;persist()}
 if(p?.type==='finish'&&k==='travel'){g.watched=true;persist()}
 switch(k){
  case 'back':return back()
  case 'demo':return rehearse(i,b||'sig',!!p?.slow)
  case 'demoStar':if(p?.type==='rehearsal')return rehearse(p.arg,p.spell.k,p.slow,i);return
  case 'slomo':return rehearse(p.arg,p.spell.k,!p.slow)
  case 'handbook':return open('handbook')
  case 'lookup':if(lessons[a])return open('lesson',a,{pages:[a]});return
  case 'noLesson':g.tutorial=false;persist();back();toast('已关闭初见教学，可在设置中重新开启。');return
  case 'tell':
   if(p?.type!=='storyline')return
   if(p.step===p.lines.length-1)return conclude(p)
   p.step++;if(p.lines[p.step].key===0)sfx('open')
   return display()
  case 'rewind':
   if(p?.type==='storyline'&&p.step>0){p.step--;display()}
   return
  case 'replay':return showStory(a,j,true)
  case 'sound':m.audio=!m.audio;m.titleAudio=m.audio;soundOn(m.audio);return render(false)
  case 'restore':return arrive(m.imported,i)
  case 'import':return $('file').click()
  case 'resume':{
   let latest=m.slots.slice().sort((a,b)=>(b?.t||0)-(a?.t||0))[0]
   return arrive(latest,m.slots.indexOf(latest)+1)
  }
  case 'load':return arrive(m.slots[i-1],i)
  case 'start':
   if(m.slots[i-1])return confirm('重写卷'+phases[i-1],'将用新旅途覆盖这份存档，原先的进度将丢失。','create:'+i+':'+j,'覆盖并启程')
  case 'create':{let fresh=S.blank(j);fresh.audio=m.audio;return arrive(fresh,i,true)}
  case 'quit':return confirm('返回标题','离开前会再保存一次进度。','home','回到标题')
  case 'home':if(!persist())return confirm('自动存档不可用','返回标题会丢失尚未保存的进度。建议先取消，回到设置导出灯簿。','discard','放弃未存进度');return home()
  case 'discard':return home()
  case 'manual':return toast(persist()?'灯簿已写入 · 卷'+phases[m.slot-1]:'保存失败，请改用导出灯簿。')
  case 'export':return toFile()
  case 'toggle':
   if(!['audio','music','fast','hints','low','tutorial'].includes(a))return
   g[a]=!g[a];m.audio=g.audio;soundOn(m.audio)
   if(a==='low')m.painter.quality(g.low)
   persist();return render()
  case 'walk':{
   let x=a==='left'?83:S.worldWidth(g)-83
   m.to={x,y:S.center(x,z)};return
  }
  case 'route':{
   g.track=a;g.sideFrom=null
   if(a==='side'&&g.quests[z]===2)g.track='secret'
   persist();render()
   if(b!=='go')return
  }
  case 'track':{
   const q=UI.guide(g,m.entities)
   if(q.type==='rest')return open('inn')
   if(q.type==='map')return open('map',q.z)
   if(q.type==='trials')return open('trials')
   if(q.type==='main')return act('route:main:go')
   return follow(q.e)
  }
  case 'go':return follow(m.entities.find(e=>e.id===a))
  case 'find':{
   let e=nearest(q=>q.type===a)
   if(!e&&g.inner&&['npc','boss','altar','clue','rune','exit'].includes(a))e=nearest(q=>q.type==='portal')
   return follow(e)
  }
  case 'locate':{
   const d=D[i],e=nearest(q=>q.mon===i)
   if(e)return follow(e)
   if(d.zone!==z)return open('map',d.zone)
   if(d.el===5&&g.quests[z]!==2)return act('route:side:go')
   if(d.hidden&&!g.inner&&!S.openPath(g))return act('route:side:go')
   if(d.hidden&&!g.inner||!d.hidden&&g.inner)return follow(nearest(q=>q.type==='portal'))
   if(d.hidden&&!g.wish[z])return act('route:secret:go')
   return info(d.name+'尚未现身','静修后再来寻找，气血和野外妖灵都会恢复。','rest','免费静修')
  }
  case 'cross':{
   const next=structuredClone(g)
   if(S.cross(next,i))return arrive(next,m.slot)
   return
  }
  case 'wish':{
   const first=!g.wish[z]
   if(S.wish(g,i)){
    close();open('echo',i,{first});change('已获「'+S.blessing(g)+'」· 本境生效','collect')
   }
   return
  }
  case 'travel':return travel(i)
  case 'zone':case 'journal':case 'helpTab':p.arg=i;return display()
  case 'learnPage':case 'dexPage':case 'kitPage':p.page=i;return display()
  case 'filter':p.page=0;p.filter=i;return display()
  case 'accept':
   if(g.quests[z])return
   g.track='side';g.sideFrom=null;g.quests[z]=1;S.log(g,'接下委托 · '+zone.npc+'在找'+D[zone.want].name)
   return change('已记入见闻 · '+S.cue(g).text)
  case 'errand':case 'remind':{
   if((k==='remind'?g.quests[z]!==2:g.quests[z]!==1)||!g.pets[zone.want])return
   return open('aid',z,{steps:[A.begin(z)],replay:k==='remind',hint:null,say:''})
  }
  case 'aidUndo':case 'aidReset':case 'aidHint':case 'aidTap':case 'aidFinish':case 'drums':{
   if(p?.type!=='aid')return
   if(z===5)stopDrums()
   const v=p.steps.at(-1)
   p.say='';p.hint=null
   if(k==='aidFinish'){
    if(!A.done(z,v))return
    if(p.replay)return back()
    if(S.errand(g)){close();change('','collect');showStory('thanks')}
    return
   }
   if(k==='drums'){sfx('drums',0,A.score);return}
   if(k==='aidUndo'&&p.steps.length>1)p.steps.pop()
   if(k==='aidReset')p.steps=[A.begin(z)]
   if(k==='aidHint'){
    const route=A.solution(z,v)
    p.hint=route?.[0]??null;p.say=route?'试试发光的位置。':'前路不通了，退一步再试。'
   }
   if(k==='aidTap'){
    const next=A.step(z,v,i)
    if(next){
     p.steps.push(next)
     if(p.steps.length>160)p.steps.splice(1,1)
     if(z===4)sfx('sandbell',A.bells[i])
     else if(z===5)sfx('drums',0,[i])
     else sfx('open')
     if(A.done(z,next))sfx('collect')
    }else{
     p.say=z===5?'这一拍没对上，看一眼亮起的鼓谱。':z===9?'这盏灯在等另一位伙伴。':'这一步行不通。'
     sfx('fail')
    }
   }
   return display()
  }
  case 'rest':
   S.rest(g);close();return change('灯火回暖 · 全队已恢复，郊野再现生机','heal')
  case 'buy':{
   let [key,name,price]=UI.ware(i)
   if(g.money>=price){g.money-=price;g[key]++;change(name+' +1　·　铜钱 −'+price)}
   return
  }
  case 'use':{
   const q=S.roster(g)[i],max=C.stats(q).max
   if(!g.pots||q.hp>=max)return
   g.pots--;q.hp=Math.min(max,q.hp+Math.round(max*.55))
   return change(D[q.id].name+' 气血回复至 '+q.hp,'heal')
  }
  case 'resetRune':p.order=[];return display()
  case 'rune':
   p.order.push(i)
   if(p.order.length===3){
    if(S.solve(g,p.order)){
     educate(['lotus','seal'])
     return change('灯祠已点亮 · 灵露 +1　缚灵符 +1','collect')
    }
    p.order=[];toast('顺序有误，重读谜卷再试试。');sfx('fail')
   }
   return display()
  case 'board':return open('board',z,{past:P.reset(z)})
  case 'undo':if(p.past.length>1&&!p.solved)p.past.pop();p.hint=0;return display()
  case 'retry':p.past=P.reset(z);p.solved=false;p.hint=0;return display()
  case 'suggest':p.hint=P.solution(P.boards[z],p.past.at(-1))?.[0]||0;return display()
  case 'slide':{
   if(p.solved||!g.pets[zone.want])return
   const h=P.boards[z],to=P.slide(h,p.past.at(-1),i)
   if(!to)return
   p.hint=0;p.past.push(to)
   if(P.solved(h,to)){
    p.solved=true;p.first=!g.lantern[z];p.steps=p.past.length-1
    if(!g.lantern[z]||p.steps<g.lantern[z])g.lantern[z]=p.steps
    if(p.first){
     g.pets[zone.want].bond+=4
     S.log(g,'渡灯棋 · '+P.lore[z][0]+'　'+p.steps+' 步 · '+D[zone.want].name+'羁绊 +4')
    }
    persist();sfx('collect')
   }
   return display()
  }
  case 'dress':
   if(!S.canDress(g,i)||g.coat===i)return
   if(!(g.clothes&(1<<i))&&S.outfits[i][2])return confirm('置办行装','花费 '+S.outfits[i][2]+' 铜钱购入「'+S.outfits[i][0]+'」，随后可免费换穿。','tailor:'+i,'买下换穿')
  case 'tailor':
   if(k==='tailor')back()
   if(S.dress(g,i))return change('换上「'+S.outfits[i][0]+'」','open')
   return
  case 'test':
   if(g.ending&&S.trials[i])return open('challenge',i,{entity:S.trials[i]})
   return
  case 'fight':return fight(p.entity)
  case 'act':return round({type:'skill',key:a})
  case 'seal':case 'pot':return round({type:k})
  case 'swapTo':return round({type:'swap',to:i})
  case 'run':return confirm('暂避锋芒','已使用的符和药不会返还，伙伴会保留当前气血。','escape','撤离')
  case 'escape':return round({type:'run'})
  case 'peace':
   if(S.peace(g)){
    close();change('船铃还愿 · 王六郎自愿结契','collect')
    return open('result',null,{entity:{type:'boss',mon:5,title:'王六郎',lv:4},result:'capture',lines:['母女平安，是他等了多年的消息。','王六郎收下船铃，与你结契。','灵石 +2 · 灵露 +2 · 缚灵符 +4 · 铜钱 +80']})
   }
   return
  case 'finish':return showStory('ending',9,true)
  case 'lead':
   if(g.pets[i].hp===0)return toast('伙伴已经倒下，请先静修或用药。')
   if(S.bring(g,i,0))return change(D[i].name+' 设为首发')
   return
  case 'place':
   if(S.bring(g,+p.arg,i)){
    back();return change('同行伙伴已调整')
   }
   return toast('首发伙伴需保持清醒，请先静修或用药。')
  case 'improve':
   if(S.improve(g,i,b)){
    change(b==='star'?'':D[i].name+(b==='train'?' 获得阅历与羁绊':' 已觉醒'),'collect')
    if(b==='star')open('evolve',i,{star:g.pets[i].star})
   }
   return
  case 'skillset':return open('kit',i,{slot:j})
  case 'equip':{
   const q=g.pets[p.arg],keys=[...q.kit];keys[p.slot]=a
   if(S.usableKit(q,keys)){q.kit=keys;back();return change('已携带「'+C.moves(q)[a].name+'」')}
   return
  }
  case 'rivals':case 'showForms':case 'wardrobe':case 'trials':case 'slots':case 'new':case 'help':case 'settings':case 'about':case 'team':case 'form':
  case 'map':case 'inn':case 'bag':case 'shop':case 'log':case 'dex':case 'pet':case 'treat':case 'swap':case 'inspect':
   if(p?.type===k&&p.arg===a)return
   if(k==='shop'&&p?.type==='bag'||k==='bag'&&p?.type==='shop')m.stack.pop()
   return open(k,a)
  default:throw Error('未知操作 '+id)
 }
}
function button(ev){return ev.target.closest('[data-do]')}
stage.addEventListener('click',ev=>{
 if(!m.ready||m.shifting||m.busy)return
 const node=button(ev)
 if(node){if(!node.disabled)act(node.dataset.do);return}
 if(top()?.type==='storyline')return act('tell')
 if(top()||!m.g||m.b)return
 let {x,y}=mouse(ev);x=C.clamp(x+m.cx,75,S.worldWidth(m.g)-75)
 m.to={x,y:S.walkY(x,y,m.g.z)}
 m.touched=true;soundOn(m.audio);sfx('click')
})
document.addEventListener('contextmenu',ev=>{
 ev.preventDefault()
 if(!m.ready||m.shifting||m.busy)return
 if(top())return back()
 if(!m.g)return
 if(m.b)return open('help',2)
 const node=button(ev),go=node?.dataset.do
 if(m.to){stop();persist();sfx('back');return}
 if(go?.startsWith('go:')){
  const e=m.entities.find(e=>e.id===go.slice(3))
  if(e.type==='boss')return open('keeper',e.keeper,{entity:e})
  if(e.mon!=null)return open('pet',e.mon)
  return info(e.title,({clue:'记有解阵之法，读过后可随时在见闻中回顾。',herb:'集齐 3 株，自动合成两包回春散。',chest:'里面装着路费和符纸。每口宝匣仅可开启一次。',rune:'收集三枚印记，可在灯祠解阵。',npc:'打听本境的传闻与委托。',well:'免费恢复全队与野外生物。',exit:'打开舆图，去往其他境。',altar:'解开三枚印记的顺序，取得镇守战护盾。',sign:'从这里前往十境。',ferry:'前往水路另一端。',portal:'穿过月门，往返主路与秘境。两端出口相通。',light:'寻回两件信物，在莲灯前许愿。',story:'集齐信物后可唤来隐世妖灵，并选择本境的加成。'})[e.type]||'走近查看。',go,'走近')
 }
 open('settings')
})
stage.addEventListener('pointermove',ev=>{
 const el=button(ev),key=el?.dataset.do
 if(!m.g||m.shifting||m.busy)return
 m.hover=key?.startsWith('go:')?key.slice(3):''
 if(!el?.dataset.tip){hover.style.display='none';return}
 const {x,y}=mouse(ev)
 hover.textContent=el.dataset.tip;hover.style.display='block'
 const w=hover.offsetWidth,h=hover.offsetHeight
 hover.style.left=C.clamp(x+16,10,1430-w)+'px'
 hover.style.top=(m.b&&el.closest('.commands')?610-h:y-h>31?y-h-23:y+26)+'px'
})
stage.addEventListener('pointerleave',()=>{m.hover='';hover.style.display='none'})
async function init(){
 await Promise.all([prepare(),document.fonts.load('28px ma','百怪夜渡'),document.fonts.load('90px zhi','百怪夜渡')])
 m.painter=new Stage($('scene'),location.search.includes('compat'))
 home();m.ready=true
 if(__QA__)window.__night={m,S,C,UI,arrive,act,render,follow,open,back,sync,home,loop}
 m.painter.home(0);$('boot').remove()
 lastFrame=performance.now();requestAnimationFrame(loop)
}
init().catch(err=>{console.error(err);document.querySelector('#boot p').textContent='加载失败 · '+err.message})

