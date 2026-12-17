import {synthesize} from './voices.js'
// 五声音阶短句。点击后开启，无需网络或外部音频。
const airs=[
 [5,7,9,8,7,5,3,2,3,5,7,8,5,3,2,0],
 [2,5,7,10,9,7,8,5,3,5,8,7,5,2,3,0],
 [0,3,5,3,4,2,1,0,2,4,5,8,5,4,2,1],
 [3,7,8,7,5,3,5,7,8,10,12,10,7,8,5,3],
 [0,2,3,4,7,4,2,3,4,7,5,4,2,3,1,0],
 [2,2,4,5,2,4,5,7,5,4,2,1,0,3,2,4],
 [1,3,6,8,6,4,3,1,3,4,7,6,4,3,1,0],
 [8,10,12,10,9,8,5,4,5,7,8,10,8,7,5,3],
 [0,2,4,0,5,4,3,0,5,7,5,4,2,4,3,1],
 [0,2,4,7,9,12,10,9,7,8,9,8,7,5,4,5]
]
let ac,bus,beat=0,next=0,style='',enabled=true,mix,score
const samples=new Map()
let audition
const percussion=new Set()
export function stopDrums(){
 for(const o of percussion){try{o.stop()}catch{}}
 percussion.clear()
}
function beatNote(...args){
 const o=note(...args)
 if(o){percussion.add(o);o.onended=()=>percussion.delete(o)}
}
export function endSample(){
 if(!audition)return
 try{audition.stop()}catch{}
 audition=null
}
export function releaseAudio(){
 samples.clear()
}
function playSkill(detail){
 if(!enabled||!ac)return
 const k=detail.name+':'+detail.ms+':'+Number(detail.rare)
 let buffer=samples.get(k)
 if(!buffer){
  const data=synthesize(detail,24000,!!detail.fast)
  buffer=ac.createBuffer(1,data.length,24000)
  buffer.copyToChannel(data,0)
  if(samples.size>=60)samples.delete(samples.keys().next().value)
  samples.set(k,buffer)
 }
 const source=ac.createBufferSource(),pan=ac.createStereoPanner()
 source.buffer=buffer
 if(detail.demo){endSample();audition=source}
 const t=ac.currentTime,dir=detail.actor?-1:1
 pan.pan.setValueAtTime(-.36*dir,t)
 pan.pan.linearRampToValueAtTime((detail.power>0?.30:-.26)*dir,t+buffer.duration*.5)
 source.connect(pan);pan.connect(bus);source.start(t)
 source.onended=()=>{if(audition===source)audition=null;pan.disconnect();source.disconnect()}
}

export function soundOn(enable=true){
 enabled=enable
 if(!enable){stopDrums();endSample()}
 try{
  if(!ac&&enabled){
   ac=new AudioContext();bus=ac.createGain();bus.connect(ac.destination)
   const echo=ac.createDelay();mix=ac.createGain();score=ac.createGain();score.connect(bus)
   echo.delayTime.value=.32;mix.gain.value=.19;bus.connect(echo);echo.connect(mix);mix.connect(echo);mix.connect(ac.destination)
  }
  if(ac){bus.gain.setTargetAtTime(enabled?.47:0,ac.currentTime,.02);mix.gain.setTargetAtTime(enabled?.11:0,ac.currentTime,.02);if(enabled&&ac.state==='suspended')ac.resume().catch(()=>{})}
 }catch{}
}
function note(hz,dur=1,vol=.05,delay=0,kind='sine',end=1,channel=bus){
 if(!enabled||!ac)return
 const o=ac.createOscillator(),e=ac.createGain(),t=ac.currentTime+delay
 o.type=kind;o.frequency.setValueAtTime(hz,t);o.frequency.exponentialRampToValueAtTime(hz*end,t+dur)
 e.gain.setValueAtTime(.00001,t);e.gain.exponentialRampToValueAtTime(vol,t+Math.min(.022,dur*.14))
 e.gain.exponentialRampToValueAtTime(.00001,t+dur)
 o.connect(e);e.connect(channel);o.start(t);o.stop(t+dur+.01);return o
}
const chord=(a,d=.079,v=.112)=>a.forEach((f,i)=>{note(f,.96,v,i*d);note(f*2.008,.45,v*.29,i*d)})
export function sfx(n,el,detail={}){
 switch(n){
  case 'back':note(411,.19,.11,0,'sine',.57);break
  case 'item':chord([588,880,1174]);break
  case 'open':chord([330,494],.04,.075);break
  case 'fail':chord([292,220,146],.14);break
  case 'battle':note(176,.86,.18,0,'triangle',.24);chord([293,440,587,880],.065);break
  case 'collect':chord([440,588,660,880,1176,1320],.096,.16);break
  case 'win':chord([293,370,440,587,740,880],.14,.14);break
  case 'cast':note(144,.28,.16,0,'triangle',.35);note([392,196,550,330,660][el]||421,.36,.14,0,'sine',1.87);note(92,.27,.29,.14,'triangle',.4);break
  case 'skill':playSkill(detail);break
  case 'relay':chord([220,329.63,440],.074,.145);break
  case 'sandbell':chord([[523,1046],[659,1318],[784,1568]][el],.024,.12);break
  case 'drums':stopDrums();detail.forEach((i,j)=>{const f=[106,165,226][i];beatNote(f*1.7,.5,.32,j*.41,'triangle',.41);beatNote(f*3,.15,.11,j*.41,'sine',.65)});break
  case 'lantern':chord([196,294,392,494,587,784],.172,.135);break
  case 'miss':note(722,.53,.2,0,'sine',.27);break
  case 'heal':chord([525,660,784]);break
  default:note(740,.15,.09,0,'sine',.84);break
 }
}
function musicNote(hz,dur,vol,delay=0,kind='sine',end=1){note(hz,dur,vol,delay,kind,end,score)}
export function music(z,fight,hidden,muted=false){
 if(!ac||!enabled||ac.state!=='running'||hidden)return
 const code=z+':'+fight+':'+muted
 if(code!==style){style=code;beat=0;next=ac.currentTime+.3;score.gain.setTargetAtTime(muted?0:fight?.67:.86,ac.currentTime,.055)}
 if(muted)return
 const t=ac.currentTime
 if(t<next)return
 const key=[147,164.81,130.8,174.61,123.47,146.83,138.59,164.81,110,196][z],sp=fight?.287:[.58,.48,.51,.59,.54,.42,.45,.63,.45,.55][z]
 const i=beat%16,k=airs[z][i],mid=n=>key*2**((Math.floor(n/5)*12+[0,2,4,7,9][n%5])/12)
 if(i%2===0||fight||i===5||i===11){
  const f=mid(k)*(fight?1:.999)
  musicNote(f,sp*3.6,.056);musicNote(f*2.002,sp*1.52,.021,0,'triangle')
  if(!fight&&i%4===0)musicNote(mid(k+2),sp*1.7,.02,sp*.22)
 }
 if(beat%4===0){musicNote(mid([0,3,2,0][i>>2])*.5,sp*7,.063,0,'triangle');musicNote(key,sp*6,.032)}
 if(fight||z===5)musicNote(i%4?129:217,.22,i%4?.052:.12,0,'sine',.25)
 beat++;next=t+sp*((!fight&&i===15)?3:1)
}
