// Logical pixels. The illustrated riverbanks in art/wide_land.py use the same curves.
export const WIDTH=6912
export const INNER=4320
export const center=(x,z)=>513+Math.sin(x/535+z*1.1)*23+Math.sin(x/207-z*1.33)*12
export const radius=(x,z)=>194+Math.sin(x/391+z*.53)*12+Math.sin(x/166-z*.94)*5
export function walkY(x,y,z){
 const mid=center(x,z),r=radius(x,z)-7
 return Math.min(mid+r,Math.max(mid-r,y))
}

// Small animated landmarks are painted before the actors. They never receive
// mouse input. Rain rings are world-locked while the high flock has parallax.
const {sin,cos,PI}=Math
const cycle=(v,n)=>((v%n)+n)%n
const phase=(stem,t,hz)=>'air'+stem+cycle(Math.floor(t*hz),8)
const shimmer=(s,v)=>sin(PI*Math.min(1,Math.max(0,v)))**s
export function drawWeather(stage,t,z,cx,inside=false,low=false){
 const sx=cx*(inside?.85:.44)
 if((z===0&&!inside)||(z===6&&inside)){
  for(let i=0;i<(low?2:6);i++){
   const v=cycle(t*(.066+.009*(i%3))+.177*i+.1,1)
   const x=cycle(501+i*669+24*sin(.77*t+i)-sx,1632)-96
   const y=291-v*312
   const w=(20+5*(i%4))*(1-v*.18),a=.93*shimmer(.47,v)
   if(!low)stage.halo(x,y,w*1.5,'#ff8121',a*.36)
   stage.put('airLamp',x,y,w,w*1.56,a,.13*sin(t*1.37+i))
  }
  return
 }
 if((z===0&&inside)||(z===6&&!inside)||(z===9&&inside)){
  for(let i=0;i<(low?2:4);i++){
   const dir=i===3?-1:1,f=t*(.78+.086*i)+i*4.7
   const x=cycle(325+i*433+dir*t*(63-i*4)-sx,1740)-150
   const y=131+26*(i%3)+34*sin(f)+23*sin(f*.63),w=97-i*13
   if(!low)stage.halo(x,y,w*.74,'#ffa240',.28,.7)
   stage.put(phase('Fish',f,8),x,y,w*dir,w*.66,.91,.21*cos(f))
  }
  return
 }
 if(z===1){
  for(let i=0;i<(low?2:7);i++){
   const f=t*(.83+i*.113)+3.1*i
   const x=cycle(215+i*327+47*cos(f)+t*24-sx,1620)-90
   const y=145+(i%4)*37+38*sin(f*1.7)
   const w=29+3*(i%5)
   if(!low)stage.halo(x,y,w*1.24,'#7aeab9',.33)
   stage.put(phase('Moth',f,23),x,y,w,w*.826,.9,cos(f)*.53)
  }
  return
 }
 if(z===2||z===3&&!inside||z===9){
  const speed=z===2?109:z===3?81:72
  const direction=z===2?-1:1
  const leader=cycle(586+speed*t*direction-sx,2180)-302
  for(let i=0;i<(low?3:z===9?5:4);i++){
   const f=t*(1+i*.052)+i*2.75
   const x=leader-direction*(i*65+sin(f)*10)
   const y=113+i*12+28*sin(t*.64)+13*sin(f)+9*cos(4*f)
   const w=(z===2?71:z===3?101:131)-i*11
   stage.put(phase('Crane',f,8),x,y,w*direction,w*.895,.91,.11*cos(f),z===2?'#452939':'#ffffff')
  }
  return
 }
 if(z===3){
  for(let i=0;i<(low?4:14);i++){
   const v=cycle(.331*i+t*(.124+.03*(i%3)),1)
   const x=cycle(321+i*517+12*sin(t*2+i)-sx,1536)-48
   const y=327-343*v,w=12+i%6*4
   stage.put('airBubble',x,y,w,w,.79*shimmer(.54,v))
  }
  return
 }
 if(z===4){
  for(let i=0;i<(low?3:8);i++){
   const f=t*(.82+.09*i)+2.4*i
   const x=cycle(222+354*i+t*(147+9*i)+31*cos(f)-sx,1710)-132
   const y=132+32*(i%4)+58*sin(1.6*f)
   const w=46+7*(i%3)
   stage.put(phase('Scroll',f,9),x,y,w,w*.72,.84,.44*cos(1.6*f))
  }
  return
 }
 if(z===5){
  // Ripples remain fixed in space while the camera moves.
  const step=low?536:91,first=Math.ceil((cx-76)/step)
  for(let i=first;i<=Math.floor((cx+1516)/step);i++){
   const v=cycle(t*(1.31+.23*sin(3*i))+i*.491,1)
   const u=i*step+29*sin(18*i),x=u-cx
   const y=center(u,z)+144*cos(1.51*i)
   const w=9+v*78
   stage.put('airRipple',x,y,w,w*.32,.47*shimmer(1.42,v))
  }
  return
 }
 if(z===7){
  for(let i=0;i<(low?1:3);i++){
   const v=cycle(t*.215+i*.371,1)
   if(v>.35)continue
   const progress=v/.35,a=.82*shimmer(.9,progress)
   const x=cycle(1740+i*513-sx-575*progress,1860)-209
   const y=13+202*progress
   stage.put('orb',x+84,y-28,221,8,a,-.337,'#b3e5ff',true)
   stage.put('spark',x,y,23,23,a,t*.4,'#efffff',true)
   stage.halo(x,y,27,'#99dbff',a*.68)
  }
  return
 }
 if(z===8){
  for(let i=0;i<(low?2:12);i++){
   const v=cycle(.324*i+t*(.24+.03*(i%4)),1)
   const x=cycle(214+i*477+23*sin(6*v+i)-sx,1670)-99
   const y=322-v*268,w=(13+i%4*5)*(1-v*.4),a=shimmer(.64,v)
   stage.put('leaf',x,y,w*.49,w,a,.35*cos(i+5*v),i%3?'#ffac38':'#ffe398',true)
   stage.halo(x,y,w*1.96,'#ff581e',a*.73,.98)
  }
 }
}
