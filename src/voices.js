import {direction} from './performance.js'
// Offline sample synthesis. Each gesture uses a separate excitation, envelope,
// pitch curve, resonator and impact. Output samples are cached by the mixer.
const tau=2*Math.PI, sin=Math.sin,exp=Math.exp
const voiceMix={
 water:[.68,.19,.08,1.7],bamboo:[.59,.24,.07,1.36],fire:[.39,.16,.39,.65],
 drum:[.92,.18,.08,.49],steel:[.46,.35,.13,1.3],skin:[.48,.25,.21,.63],
 bell:[.69,.24,.03,1.57],gong:[.64,.27,.055,.71],wind:[.4,.18,.39,.98],
 flute:[.62,.21,.14,1.16],glass:[.65,.26,.045,1.79]
}
const pentatone=n=>196*2**((12*Math.floor(n/5)+[0,2,4,7,9][(n%5+5)%5])/12)
const lerp=(a,b,t)=>a+(b-a)*t
export function synthesize(ev,sr=24000,fast=false){
 const S=direction(ev),{voice,phrase,root,rare,featured}=S
 const duration=(ev.ms||S.ms)/1000, extra=fast?.09:rare?.32:.19
 const n=Math.ceil((duration+extra)*sr)
 const wave=new Float32Array(n)
 const hit=S.beat*duration
 let a=25213+root*607+parseInt(phrase,10)
 const rand=()=>((a=Math.imul(a,1664525)+1013904223>>>0)/2147483648-1)
 const [lead,rim,hiss,register]=voiceMix[voice]
 const base=pentatone(root)*register
 // A short noise transient, damped upper partials, and gliding fundamentals.
 function stroke(f0,f1,start,life,vol,part=2.01,nz=hiss,rise=.009,glide=.52){
  let phase=0,low=0,prev=0
  const count=Math.min(Math.floor(life*sr),n-Math.floor(start*sr))
  const pos=Math.round(start*sr)
  for(let i=0;i<count&&i+pos<n;i++){
   let t=i/sr,u=t/life, r=rand()
   let hz=lerp(f1,f0,exp(-u*5/glide))
   phase+=tau*hz/sr
   low+=Math.min(.75,hz*7/sr)*(r-low)
   prev+=.04*(low-prev)
   const noise=(low-prev)*2.1
   let k=phase
   if(voice==='flute'||voice==='wind')k+=.1*sin(33*t)
   if(voice==='steel'||voice==='bell'||voice==='gong')k+=.28*exp(-8*t)*sin(k*.943)
   let v=lead*sin(k)+rim*sin(k*part)*exp(-u*4)+noise*nz
   if(voice==='fire')v+=.15*r*(sin(t*251)+.66*sin(t*98))*exp(-u*2)
   if(voice==='water')v+=.16*sin(k*3.005)
   if(voice==='glass')v+=.15*sin(k*2.985)
   const envelope=Math.min(1,t/Math.max(.001,rise))*exp(-3.9*u)*Math.min(1,(1-u)*17)
   wave[i+pos]+=vol*v*envelope
  }
 }
 const strike=(start,f,v,life=duration*.68+extra*.63)=>{
  switch(voice){
   case 'water':stroke(f*.55,f*1.77,start,life*.7,v,2.12,.085,.004,1.6);break
   case 'fire':stroke(f*1.8,f*.41,start,life,v,2.36,.46,.007,2.1);break
   case 'bamboo':stroke(f,f*.88,start,life*.56,v,2.87,.22,.0018,.94);break
   case 'steel':stroke(f,f*.98,start,life,v,2.68,.23,.002);stroke(f*1.42,f*1.39,start+.016,life*.56,v*.45,3.57);break
   case 'bell':stroke(f,f*.99,start,life*1.29,v,2.71,.02,.002);stroke(f*1.505,f*1.49,start,life*.71,v*.35,4.02);break
   case 'flute':stroke(f*.78,f,start,life,v,2.0,.13,.034,1.13);break
   case 'gong':stroke(f*1.18,f,start,life*1.23,v,1.469,.05,.006,.94);stroke(f*2.27,f*2.12,start,life*.9,v*.32,2.87);break
   case 'drum':stroke(f*1.64,f*.57,start,life*.81,v,1.56,.22,.002,.47);break
   case 'skin':stroke(f*1.47,f*.33,start,life*.38,v,1.91,.66,.002,.84);break
   case 'wind':stroke(f*1.61,f*.68,start,life,v,1.88,.52,.037,1.69);break
   case 'glass':stroke(f,f*1.05,start,life*1.2,v,2.52,.025,.002);break
  }
 }
 const notes=[...phrase].map(Number)
 for(let i=0;i<notes.length;i++){
  const f=pentatone(root+notes[i])*register
  const time=i===notes.length-1?hit:hit*(i/(notes.length-1))**1.09
  strike(time,Math.min(2450,f),i===notes.length-1?.71:.5-.04*(i%3))
 }
 if(S.path==='cut'||S.path==='fly'||S.path==='lance'||S.path==='beam')stroke(160,1190,hit*.27,hit*.98,.32,1.54,.66,.035,2.76)
 if(['surge','cyclone','swallow','rain'].includes(S.path))stroke(1080,120,hit*.18,duration,.32,1.5,.78,.075,3.4)
 if(ev.power>0){
  stroke(S.path==='crack'?226:172,51,hit,duration*.45,.69,1.68,.1,.002,.66)
  if(['crack','thunder','fall','nova'].includes(S.path))stroke(246,61,hit+duration*.09,duration*.5,.46,1.56,.28,.004,.63)
 }
 if(rare){
  for(const [i,k] of [0,3,5].entries())stroke(pentatone(root+k)*2,pentatone(root+k)*2.006,hit+.06*duration*i,duration*.63+extra,.27,2.68,.025,.01)
  if(featured){
   const f=Math.min(1260,base*2)
   stroke(f*.25,f,0,hit*1.82,.34,2.1,.095,.062,3.6)
   strike(hit+duration*.2,base*1.496,.35,duration*.39+extra)
  }
 }
 // Shape to a consistent perceived volume while preserving the instrument's crest.
 let rms=0,peak=0
 for(const x of wave){rms+=x*x;peak=Math.max(peak,Math.abs(x))}
 const level=Math.min(.94/Math.max(.001,peak),.124/Math.max(.0001,Math.sqrt(rms/n)))
 for(let j=0;j<wave.length;j++)wave[j]*=level*Math.min(1,(n-j)/(.023*sr))
 return wave
}
