import {formKey,motionKey,motionKeys} from './forms.js'
import {personFrame} from './keepers.js'
import * as terrain from './terrain.js'
import {gesture,direction} from './performance.js'
import {vision} from './vision.js'
import {playEffect} from './effects.js'
import * as THREE from 'three'
import {clamp,rng} from './combat.js'
import {colors,species} from './lore.js'
const W=1440,H=810,pi=Math.PI,si=Math.sin,co=Math.cos,abs=Math.abs
const roll=(x,w)=>(x%w+w)%w, ease=t=>t*t*(3-2*t)
const sheets=new Map(),src=new Map()
const hasKey=k=>sheets.has(k)||src.has(k)||!!globalThis.window?.paintings?.[k]
export function portrait(id,star=0){
 const form=formKey(id,star)
 return star&&hasKey(form)?form:formKey(id)
}
function frame(key,backup){
 if(!hasKey(key))return backup
 const {image}=load(key)
 return image.complete&&image.naturalWidth>0?key:backup
}
function human(key,t,z,low){
 return low?key:frame(personFrame(key,t/2.6+z*.13),key)
}
const dynamic=/^(mot\d|m\d\ds|(?:keeper|villager)\d+_i|bloom\d+)/
let assetsKey='',assetsReady=Promise.resolve()
export function warmActors(g,entities,b){
 const keys=new Set(),z=g.z
 function cache(id,star,kind){
  if(id==null)return
  for(const k of motionKeys(id,star,kind))keys.add(k)
 }
 if(!g.low)for(const k of ['keeper'+z,'villager'+z])for(let i=1;i<10;i++)keys.add(k+'_i'+i)
 for(const e of entities)if(e.type==='wild')cache(e.mon,0,'walk')
 for(const i of g.team)cache(i,g.pets[i].star,'walk')
 if(b)for(const f of [...b.party,...(b.rivals||[b.enemy])])cache(f.id,f.star,'all')
 const sig=Array.from(keys).join(',')
 if(sig===assetsKey)return assetsReady
 assetsKey=sig
 for(const [key,s] of sheets)if(dynamic.test(key)&&!keys.has(key)){
  s.tex?.dispose();sheets.delete(key)
 }
 assetsReady=ready([...keys].filter(hasKey))
 return assetsReady
}
export const loadBloom=z=>ready([...Array.from({length:48},(_,i)=>'bloom'+i),...(z==null?[]:zoneKeys(z))])
export function dismissBloom(g){
 for(const [key,s] of sheets)if(/^bloom/.test(key)){
  s.tex?.dispose();sheets.delete(key)
 }
 return prepareZone(g.z,g.inner)
}
export function bloomFrame(i){
 return frame('bloom'+clamp(Math.round(i),0,47),'lotus')
}
export function url(key){
 if(!src.has(key)){
  const data=window.paintings[key]
  if(!data)throw Error('缺少画面 '+key)
  const str=atob(data),a=new Uint8Array(str.length)
  for(let i=0;i<str.length;i++)a[i]=str.charCodeAt(i)
  src.set(key,URL.createObjectURL(new Blob([a],{type:'image/webp'})))
  delete window.paintings[key]
 }
 return src.get(key)
}
function load(n){
 if(!sheets.has(n)){
  let image=new Image()
  image.src=url(n)
  sheets.set(n,{image,ready:image.decode()})
 }
 return sheets.get(n)
}
export const size=(n,w,max=Infinity)=>{
 let {image}=load(n),r=(image.naturalHeight||1)/(image.naturalWidth||1)
 w=Math.min(w,max/r)
 return [w,w*r]
}
export const ready=(names)=>Promise.all(names.map(n=>load(n).ready))
export function prepare(){
 const props=Object.keys(window.paintings).filter(k=>!dynamic.test(k)&&! /^(sky|land|leaf\d|inner|rift|altar\d)/.test(k))
 for(let k of ['paper','atlas'])document.documentElement.style.setProperty('--'+k,'url("'+url(k)+'")')
 return ready(props)
}
const zoneKeys=z=>['sky'+z,...['land','leaf'].flatMap(k=>[0,1,2].map(i=>k+z+'_'+i))].filter(hasKey)
export async function prepareZone(z,inside=false){
 const keys=inside?(hasKey('inner'+z+'_0')?['inner'+z+'_0','inner'+z+'_1']:['inner'+z]):zoneKeys(z)
 await ready(keys)
 for(const [key,s] of sheets)if(/^(sky|land|leaf\d|inner)/.test(key)&&!keys.includes(key)){
  s.tex?.dispose();sheets.delete(key)
 }
}
const texture=n=>{
 const item=load(n)
 if(!item.tex){
  let t=item.tex=new THREE.Texture(item.image);t.colorSpace=THREE.SRGBColorSpace;t.needsUpdate=true
  if(item.image.naturalWidth>1800){t.generateMipmaps=false;t.minFilter=THREE.LinearFilter}
 }
 return item.tex
}
const seed=rng(117),drift=Array.from({length:80},()=>({x:seed()*1520,y:seed()*910,w:seed()*12+5,k:seed()*6,s:seed()+.42}))
const particleColor=['#ff7039','#e3ff99','#fdb14e','#ffd7ba','#ffc67c','#9ce9ff','#ef3f26','#efffff','#ff691b','#fff9c5']
const isFlying=id=>[3,4,5,9,12,15,16,17,19,20,21,22,27,30,31,32,33,34,35,37,44,45,49,50,51,53,56,59,60,61,62,63].includes(id)
const flipWild=id=>id!==1&&id!==3&&id!==31
const colorize=new Map()
function tint(image,n,color){
 if(color==='#ffffff')return image
 const key=n+color
 if(colorize.has(key))return colorize.get(key)
 const c=document.createElement('canvas');c.width=image.naturalWidth;c.height=image.naturalHeight
 const g=c.getContext('2d')
 g.drawImage(image,0,0)
 g.globalCompositeOperation='source-atop';g.fillStyle=color;g.fillRect(0,0,c.width,c.height)
 if(colorize.size>80)colorize.clear()
 colorize.set(key,c);return c
}
export class Stage{
 constructor(host,soft){
  this.host=host;this.list=[];this.pos=0;this.base=new THREE.PlaneGeometry(1,1)
  if(!soft){
   try{
    const c=document.createElement('canvas')
    let ctx=c.getContext('webgl2',{alpha:false,antialias:false,powerPreference:'low-power'})
    if(ctx){
     this.gpu=new THREE.WebGLRenderer({canvas:c,context:ctx,alpha:false,antialias:false})
     this.world=new THREE.Scene()
     this.cam=new THREE.OrthographicCamera(0,W,H,0,.1,30)
     this.cam.position.z=10
     c.addEventListener('webglcontextlost',ev=>{ev.preventDefault();this.fallback()})
     host.replaceChildren(c);this.quality(false)
    }
   }catch(e){console.warn('正在改用二维绘制',e)}
  }
  if(!this.gpu)this.fallback()
 }
 fallback(){
  const c=document.createElement('canvas')
  c.width=W;c.height=H;this.cpu=c.getContext('2d',{alpha:false});this.gpu=null
  this.host.replaceChildren(c)
 }
 quality(low){
  this.low=low
  if(this.gpu){
   const scale=low?.75:Math.min(1.4,Math.max(1,devicePixelRatio*innerWidth/W))
   this.gpu.setSize(Math.round(W*scale),Math.round(H*scale),false)
  }
 }
 put(key,x,y,w,h,a=1,r=0,col='#ffffff',add=false){
  if(a<=.001||abs(w)<.05||abs(h)<.05||!Number.isFinite(h))return
  if(this.gpu){
   let plane=this.list[this.pos]
   if(!plane){
    plane=new THREE.Mesh(this.base,new THREE.MeshBasicMaterial({transparent:true,side:THREE.DoubleSide,depthWrite:false,depthTest:false,toneMapped:false}))
    plane.material.forceSinglePass=true
    plane.frustumCulled=false;plane.renderOrder=this.pos;this.list.push(plane);this.world.add(plane)
   }
   plane.visible=true;this.pos++
   plane.position.set(x,H-y,0);plane.scale.set(w,h,1);plane.rotation.z=-r
   let m=plane.material
   m.map=texture(key);m.opacity=a;m.color.set(col);m.blending=add?THREE.AdditiveBlending:THREE.NormalBlending
  }else{
   const g=this.cpu,img=load(key).image
   if(!img.naturalWidth)return
   g.save();g.globalAlpha=a;g.translate(x,y)
   if(r)g.rotate(r)
   if(w<0)g.scale(-1,1)
   if(add)g.globalCompositeOperation='lighter'
   w=abs(w);g.drawImage(tint(img,key,col),-w/2,-h/2,w,h);g.restore()
  }
 }
 stamp(n,x,y,w,max=Infinity,flip=false,angle=0,a=1){
  let [u,v]=size(n,w,max)
  this.put(n,x,y-v*.5,flip?-u:u,v,a,angle)
 }
 halo(x,y,r,col,a=1,stretch=1){this.put('orb',x,y,r*2,r*2*stretch,a,0,col,true)}
 shadow(x,y,w,a=.83){this.put('shadow',x,y,w,w*.166,a)}
 end(){
  if(!this.gpu)return
  for(let i=this.pos;i<this.list.length;i++){
   const sprite=this.list[i]
   if(!sprite.visible)break
   sprite.visible=false
   // A pooled mesh must not pin a previous zone's atlas or a disposed actor.
   sprite.material.map=null
  }
  this.pos=0;this.gpu.render(this.world,this.cam)
 }
 air(t,z,cx,heavy=false){
  const snow=z===7,rain=z===5,sparks=[2,6,8,1,9].includes(z)
  let many=this.low?9:rain||snow?72:30
  for(let i=0;i<many;i++){
   let p=drift[i],d=t*p.s
   const x=roll(p.x+d*(rain?-157:z===4?130:30)+si(d+p.k)*26-cx*.12,1520)-40
   const y=roll(p.y+d*(rain?623:sparks?-39:z===4?12:44),876)-35
   let a=heavy?.37:.67
   if(rain){this.put('leaf',x,y,2,p.w*2.5,a*.55,.25,particleColor[z]);continue}
   if(snow||sparks){
    let w=p.w*(snow?.64:.55)
    this.halo(x,y,w,particleColor[z],a*(.81+.19*si(d)))
    if(i%4===1)this.put('spark',x,y,w*1.2,w*1.5,a,d,particleColor[z])
   }else{
    this.put('leaf',x,y,p.w*(.5+.5*co(d*3)),p.w*.72,a,d,particleColor[z])
   }
  }
 }
 home(t){
  this.put('title',720,405,1440,810)
  for(let p of drift.slice(0,18)){
   let x=815+p.x*.42+si(p.s*t+p.k)*33,y=403+p.y*.41+si(t*p.s)*5
   this.halo(x,y,18,'#57ffec',.19+.13*si(t+p.k))
   this.put('spark',x,y,6,9,.6+si(t+p.k)*.35,.2,'#cffff5')
  }
  const wave=si(t*1.28)*5
  this.halo(985,626,430,'#66fffa',.48,.22);this.shadow(993,627+wave,669,.66)
  this.stamp('hero',1014,563+wave,318,374,false,si(t)*.012)
  this.stamp('m00',1158,502+wave,155,146,false,-.01*si(t*2))
  this.stamp('boat',960,646+wave,602,290,false,.008*si(t))
  this.halo(1107,405+wave,78,'#ffa33e',.41+.07*si(t*4))
  this.stamp('lotus',1222+si(t*.5)*9,730+si(t)*5,126)
  this.stamp('lotus',747,672+si(t+.4)*5,89)
  this.stamp('lotus',1355,554+si(t)*5,65)
  this.air(t,0,0);this.end()
 }
 backdrop(g,cx,battle){
  const z=g.z
  if(g.inner){
   if(hasKey('inner'+z+'_0')){
    for(let i=0;i<2;i++)this.put('inner'+z+'_'+i,1080+2160*i-cx,405,2160.5,810)
   }else this.put('inner'+z,2160-cx,405,4320,810)
   return
  }
  this.put('sky'+z,1344-cx*1248/(terrain.WIDTH-W),405,2688,810)
  for(let i=0;i<3;i++){
   let x=1152+2304*i-cx
   if(x<-1152||x>2592)continue
   this.put('land'+z+'_'+(hasKey('land'+z+'_'+i)?i:1),x,405,2304.4,810)
  }
 }
 foreground(g,cx){
  if(g.inner)return
  for(let i=0;i<3;i++){
   let x=1152+2304*i-cx
   if(x<-1152||x>2592)continue
   this.put('leaf'+g.z+'_'+(hasKey('leaf'+g.z+'_'+i)?i:1),x,405,2304.4,810)
  }
 }
 worldFrame(t,m){
  let {g,cx,walk,face,petX,petY,entities,hover,to}=m
  this.backdrop(g,cx,false)
  terrain.drawWeather?.(this,t,g.z,cx,g.inner,g.low)
  if(to){
   let x=to.x-cx,y=to.y
   this.put('gatefx',x,y,75,33,.85,0);this.halo(x,y,60,'#fff8b1',.5,.29)
   let dx=x-g.x+cx,dy=y-g.y
   for(let i=28;i<Math.hypot(dx,dy)-36;i+=36){
    let l=i/Math.hypot(dx,dy);this.put('spark',g.x-cx+dx*l,g.y+dy*l,9,9,.69,0,'#ffe798')
   }
  }
  const visible=entities.filter(e=>abs(e.x-cx-720)<1120)
  // Slow at turning points. A hovered animal waits for the mouse so its hitbox
  // cannot slip away, and the art and label consume one set of coordinates.
  const dt=Math.min(.12,t-(this.lastWorld??t));this.lastWorld=t
  for(let e of entities){
   if(e.type!=='wild')continue
   const held=hover===e.id||to?.id===e.id||m.stack.length>0
   e.clock=(e.clock??(e.x*.013+e.mon))+(held?0:dt)
   const f=e.clock*(.52+(e.mon%4)*.048),r=e.roam||90
   e.rx=e.x+si(f)*r
   e.ry=terrain.walkY(e.rx,e.y+si(f*1.89+.9)*(g.inner?49:41),g.z)
   e.running=!held&&abs(co(f))>.13
   if(e.running||e.dir==null)e.dir=co(f)<0?-1:1
  }
  const id=g.team.find(i=>g.pets[i].hp>0)??0
  let all=[...visible,{x:g.x,y:g.y,type:'me'},{x:petX,y:petY,type:'follower',mon:id,asset:portrait(id,g.pets[id].star)}].sort((a,b)=>(a.ry??a.y)-(b.ry??b.y))
  for(let e of all){
   let x=(e.rx??e.x)-cx,y=e.ry??e.y,k=e.type,n=e.asset,p=t*2.5+e.x*.2,v=si(p)
   let glow=!!e.id&&(hover===e.id||to?.id===e.id)
   if(k==='me'){
    this.shadow(x,y,137)
    let phase=walk?si(m.pace):si(t*2)
    let foot=walk?abs(phase)*5:1.7*phase
    if(walk){
     this.halo(x-face*49,y-5,19,'#f8c580',.14,.43)
     this.put('leaf',x-face*60,y-7-abs(phase)*9,10,6,.54,m.pace,'#f8c787')
    }
    if(walk)this.stamp((g.coat?'walk'+g.coat+'_':'stride')+roll(Math.round(m.pace*6/pi),12),x+face*6,y+7-foot,217,179,face<0,.012*phase)
    else this.stamp(g.coat?'look'+g.coat:'hero',x,y+5-foot,193,177,face<0,.011*phase)
    this.halo(x+face*77,y-117-foot,43,'#ffad43',.4+.04*v)
    continue
   }
   let wild=k==='wild'||k==='follower',follow=k==='follower',king=k==='boss',float=wild&&isFlying(e.mon)
   let w=follow?104:e.width
   if(king||k==='npc')n=human(n,t,g.z,g.low)
   if(wild){
    let star=follow?g.pets[id].star:0
    if(follow)n=frame(n,portrait(id))
    if((follow?walk||m.chase:e.running)||float){
     const phase=follow&&walk?m.pace/5.3:(e.clock??t)*(float?1.35:1.55)
     n=frame(motionKey(e.mon,star,'walk',phase),n)
    }
   }
   let [u,h]=size(n,w,king?202:follow?98:wild?144:e.width*1.5)
   const off=float?15+v*8:follow&&walk?abs(si(m.pace*1.47))*10:k==='rune'||k==='clue'||k==='light'||k==='story'?8+v*6:k==='ferry'?v*3:wild||k==='npc'?v*2:0
   if(k==='ferry'){
    this.halo(x,y,156,'#60f0ff',.47,.125)
    for(let i=0;i<5;i++){
     this.put('orb',x-73+i*38+si(t+i*2)*24,y+5+co(i+t)*6,89+16*si(t+i),3,.63,0,'#9bffff',true)
    }
   }else this.shadow(x,y,u*1.18,float?.52:.75)
   if(glow||king||k==='rune'||k==='portal'||k==='light'||e.special||follow&&g.pets[id]?.awake){
    let c=king?'#ff7051':k==='portal'||e.special?'#47f3ed':'#ffde7a'
    this.halo(x,y-h*.45,u*.84,c,(glow?.58:.33)+v*.06)
    this.put('gatefx',x,y-2,u*1.34,u*.35,.71)
   }
   if(k==='chest'||k==='herb'||k==='rune'||k==='clue'||k==='light'){
    const a=.58+.41*si(t*3+e.x)
    this.put('spark',x+u*.34,y-h*.96-off,18*a,24*a,.98,t*.2,'#ffeda6')
    this.halo(x,y-h*.47-off,46,'#ffbb55',.12+a*.14)
   }
   let flip=wild&&(follow?m.petFace<0:e.dir<0&&flipWild(e.mon))
   let rot=wild?.027*v:k==='ferry'?.014*v:0
   this.stamp(n,x,y-off,u,h,flip,rot)
   e.ax=x;e.ay=y-off;e.h=h;e.w=u
  }
  this.foreground(g,cx);this.air(t,g.z,cx)
  this.end()
 }

 cinema(t,m,p){
  const {g}=m,{step,z,kind}=p,clock=Math.max(0,t-p.start),u=ease(clamp(clock/4,0,1)),up=kind==='ending',water=kind==='prologue'||up
  const tilt=si(clock*1.4),key=p.lines[step].key,lit=key==='hero',v=key===0
  const coat=g.coat?'look'+g.coat:'hero'
  const speak=(id,star=0)=>frame(portrait(id,star),portrait(id))
  const pal=speak(0,g.pets[0].star)
  const glint=(x,y,r,k)=>{
   this.halo(x,y-10,r,'#ff982e',.52+.11*si(clock*3+k),.63)
   this.halo(x,y+6,r*.86,'#f9e68b',.53,.088)
   this.stamp(bloomFrame((clock-k*.09)*15),x,y,r*1.16,r,false,.027*si(t+k))
  }
  if(water){
   const y=470+tilt*5, x=468+82*u+si(clock*.43)*13
   this.put('title',718-23*u,361,1550+48*u,872+27*u)
   if(up)this.halo(936,129,737,'#ffbc69',.1+.35*clamp((step+u)/5,0,1))
   for(let i=0;i<32;i++){
    const d=drift[i]
    this.put('orb',470+roll(d.x+clock*(up?23:-23),1000),354+d.y*.28,25+22*si(i+t),2,.04+.27*abs(si(i+t)),0,'#ffefad',true)
   }
   if(up){
    for(let i=0;i<10;i++){
     const d=drift[i]
     glint(130+roll(d.x*.97+clock*24,1270),356+roll(d.y*.27+clock*5,211),44+(d.w*1.8),i)
    }
   }
   this.shadow(x,y+40,662,.8)
   this.halo(x,y+25,358,'#5afade',.28,.18)
   this.stamp(coat,x-14,y-63+(lit?tilt*4:0),312,321,false,.013*tilt)
   this.stamp(pal,x+138,y-82+(v?tilt*7:0),190,159,true,-.02*tilt)
   this.stamp('boat',x,y+56,652,300,false,.009*tilt)
   this.halo(x+68,y-241,88,'#ffad42',.45)
   for(let i=0;i<3;i++)glint((up?861:977)+i*158+(up?1:-1)*(103*u+22*si(clock*.55+i)),[475,538,412][i]+5*si(i+t),[140,172,87][i],i)
  }else{
   const cx=kind==='memory'||kind==='peace'?terrain.WIDTH-1460-110*u:148*u
   if(zoneKeys(z).every(k=>sheets.get(k)?.image.naturalWidth)){
    this.backdrop({z,inner:false},cx)
    terrain.drawWeather?.(this,t,z,cx,false,g.low)
   }else this.put('title',720,405,1440,810)
   const other=kind==='arrival'||kind==='thanks'?'villager'+z:'keeper'+z
   const x=430+28*u,y=531,who=kind==='thanks'?p.lines[1].key:5+5*z
   this.halo(718,365,602,'#ffdaa5',.1,.45)
   for(let xx of [x,1003])this.shadow(xx,y,338,.89)
   this.stamp(coat,x,y+si(t*2)*(lit?4:1),331,329)
   this.stamp(other,1003-14*u,y+si(t*1.91)*(key===other?4:1),354,348)
   this.shadow(584,y+17,228,.83)
   this.stamp(pal,584,y+14+si(t*2)*(v?6:2),191,170)
   if(kind!=='arrival'){
    this.shadow(856,y+19,210,.79)
    this.stamp(speak(who,g.pets[who]?.star),856,y+12+si(t*2.1)*6,211,182,flipWild(who))
   }
   if(kind==='thanks'){
    this.halo(725,262,200,'#6fffe8',.34+.14*tilt)
    this.put('gatefx',725,279,180,180,.79,.25*clock)
    this.stamp('token'+z,725,315+9*tilt,113,103)
   }else if(kind!=='arrival')glint(717,336-35*u+6*tilt,160,0)
  }
  this.air(t,water?0:z,0)
  this.end()
 }
 battleFrame(t,m){
  let {g,cx,shown:b,event:ev}=m
  const u=ev?clamp((performance.now()-ev.start)/ev.ms,0,1):1,cast=ev?.type==='cast',seal=['capture','miss'].includes(ev?.type)
  const score=cast?direction(ev):null,motion=cast?gesture(score,u):null
  const hit=cast&&ev.power>0||ev?.type==='burn'
  const mark=score?.beat||.1, impact=si(pi*clamp((u-mark)/(1-mark),0,1))
  const flick=g.low?0:hit?impact*si(44*u)*(score?.featured?5:2.7):0
  this.backdrop(g,cx+flick,true)
  if(score?.featured)vision(this,ev,u,score,g.low)
  this.shadow(720,563,1630,.55)
  this.stamp(g.coat?'look'+g.coat:'hero',148,552+si(t*1.5)*1.5,222,241)
  if(b.keeper!=null){
   const n=human('keeper'+b.keeper,t,b.keeper,g.low)
   this.shadow(1291,485,224,.8)
   this.stamp(n,1291,484+si(t*1.5)*2,215,223)
  }
  for(let side=0;side<2;side++){
   const f=side?b.enemy:b.party[b.i],k=side?-1:1,v=si(t*2.3+side)
   const attack=cast&&side===ev.actor,hurt=hit&&side!==ev?.actor
   const arriving=side?ev?.type==='relay':ev?.type==='swap'
   let x=side?1057:428,y=side?530:579
   if(attack)x+=k*motion.x
   if(hurt)x-=k*impact*31
   if(arriving)x-=k*113*(1-ease(u))
   const floating=isFlying(f.id),w=side&&b.boss&&b.keeper==null?357:side?315:345
   const max=side&&b.boss&&b.keeper==null?280:side?255:277
   const fade=arriving?ease(clamp(u*2,0,1)):!f.hp?(ev?1-.76*impact:.32):1
   const col=colors[f.el]
   this.shadow(x,y,w*1.25,.83)
   this.halo(x,y-64,w*.76,col,.19,.7)
   this.put('gatefx',x,y,w*1.21,w*.278,.86)
   this.put('gatefx',x,y,w*.99,w*.22,.39)
   if(f.awake||f.boss)this.put('gatefx',x,y-121,w*.87,w*.87,.23,t*.08*k)
   const angle=attack?motion.r*k:hurt?impact*k*.14:.014*v
   // Keep the face below the intent strip, including the large trial spirits.
   const rise=attack?motion.y*(side&&motion.y>0?(b.trial!=null?.405:f.id===56?.30:.59):1):0
   const h=y-(floating?17+v*6:v*3)-rise-(arriving?49*si(u*pi):0)
   const rest=frame(portrait(f.id,f.star),portrait(f.id))
   let img=rest
   if(attack&&motion.phase)img=frame(motionKey(f.id,f.star,motion.phase,motion.amount),rest)
   else if(floating||arriving)img=frame(motionKey(f.id,f.star,'walk',arriving?u:t*.89),rest)
   const flip=side&&flipWild(f.id)
   if(attack&&score.rare&&!g.low&&motion.stroke>.1&&Math.abs(motion.x)>45){
    for(let i=3;i>0;i--)this.stamp(img,x-k*i*31*motion.stroke,h+i*8,w,max,flip,angle,.18*motion.stroke*(4-i)/3)
   }
   this.stamp(img,x,h,w,max,flip,angle,fade)
   if(f.shield>0||f.guard){
    this.halo(x,h-108,184,'#57f5ff',.14,.91)
    this.put('gatefx',x,h-108,338,287,.54,0,'#bbffff')
   }
   if(hurt&&impact>.1)this.halo(x,h-115,102,'#ffdec1',impact*.45)
   if(arriving)this.put('gatefx',x,h-111,321,321,si(pi*u),u*3,col)
  }
  if(ev&&u<1){
   const col=colors[ev.el]||'#ffdd85'
   const ax=ev.actor?1057:428,ay=ev.actor?403:462
   if(cast)playEffect(this,ev,u,score,g.low)
   else if(seal){
    let w=si(pi*u)
    this.halo(1057,392,w*304,ev.type==='capture'?'#ffb039':'#ff5954',w)
    this.put('gatefx',1057,392,w*435,w*435,w,u*4)
    this.put('gatefx',1057,392,w*357,w*357,w,-u*6)
    this.stamp('seal',417+640*ease(Math.min(1,u*2)),456-99*si(pi*u),108*w,208,false,pi*2*Math.min(1,u*2))
    for(let i=0;i<8;i++)this.put('spark',1057+co(i*.785+u*4)*w*186,392+si(i*.785+u*4)*w*186,w*28,w*61,w,u,'#fff4ae')
   }else if(ev.type==='pot'||cast||ev.type==='swap'){
    this.halo(ax,ay,208,ev.type==='pot'?'#72fc98':col,si(pi*u)*.8)
    this.put('gatefx',ax,ay,363,353,si(pi*u),u*3)
   }
  }
  this.foreground(g,cx);this.air(t,g.z,cx,true);this.end()
 }
}
