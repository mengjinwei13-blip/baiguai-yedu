import {colors} from './lore.js'
const {cos,sin,PI:pi,min,max}=Math
const clamp=t=>min(1,max(0,t)),sweep=t=>sin(pi*clamp(t))
const ease=t=>(t=clamp(t),t*t*(3-2*t))
const mix=(a,b,t)=>a+(b-a)*t
export function playEffect(stage,ev,u,s,low){
 const dir=ev.actor?-1:1,charge=sweep(u/s.beat),impact=sweep((u-s.beat+.035)/(1.035-s.beat))
 const ax=ev.actor?1057:428,ay=ev.actor?383:445,tx=1485-ax,ty=828-ay
 const hues=['#acffb4','#ffd693','#79eeff','#ff8245','#ffe486','#d4b6ff']
 const col=hues[ev.el]||'#fff4c9',aura=ev.el===5?'#90eaff':colors[ev.el]||'#ffcf81'
 const {path,glyph,featured,rare}=s,ink='ink_'+glyph
 const n=low?min(4,s.count):s.count
 const v=ease((u-.12)/(s.beat-.1)),p=clamp((u-s.beat)/(1-s.beat)),pulse=sin(u*pi)
 const w=(featured?1.26:rare?1.11:1)*(ev.key==='nova'?1.27:1)
 function stamp(x,y,width,r=0,opacity=1,key=ink,add=false,h=width){
  stage.put(key,x,y,width*dir,h,opacity,dir*r,'#ffffff',add)
 }
 function flash(x,y,r,alpha,c=col){stage.halo(x,y,r,c,alpha)}
 function ring(x,y,r,op,rot=u*4,h=1){
  stage.put('gatefx',x,y,r*2,r*2*h,op,rot,col)
 }
 function spark(x,y,r,angle,op=1,color=aura){stage.put('spark',x,y,r*.82,r*1.6,op,angle,color,true)}
 function thread(x1,y1,x2,y2,width,alpha,c=col){
  const l=Math.hypot(x1-x2,y1-y2)
  if(l<1)return
  stage.put('orb',(x1+x2)/2,(y1+y2)/2,2*l,width,alpha,Math.atan2(y2-y1,x2-x1),c,true)
 }
 if(featured&&!low){
  // Whorls orbit the summoner, then fire along their own tangent.
  ring(ax,ay,139+51*charge,charge*.56,.55*u)
  ring(ax,ay,114+42*charge,charge*.53,-.94*u)
  for(let i=0;i<min(8,s.count+2);i++){
   const k=i*2*pi/min(8,s.count+2)+u*3,r=(1-v*.47)*155
   stamp(ax+r*cos(k),ay+r*.8*sin(k),56*charge,dir*k+.64,.94*charge)
  }
 }
 flash(ax+dir*90,ay-40,108*w,charge*.41)
 const progress=i=>ease((u-.088-(i%6)*.027)/(s.beat-.095))
 const point=(j,d,arc=0,spread=0)=>[mix(ax+dir*65,tx,d),mix(ay-34,ty,d)-arc*sin(pi*d)+spread*sin(d*pi*.74)]
 function missile(j,d,arc,spread,angle,r=110){
  const [x,y]=point(j,d,arc,spread)
  const trail=low?2:rare?8:5
  for(let i=1;i<=trail;i++){
   let [cx,cy]=point(j,max(0,d-i*.037),arc,spread)
   flash(cx,cy,(1-i/(trail+1))*r*.67,.24*pulse*(1-p))
  }
  stamp(x,y,r*w,angle,pulse*(1-p))
 }
 switch(path){
  case 'chime':case 'shield':case 'heal':{
   const heal=path==='heal',shield=path==='shield'
   flash(ax,ay,253, .37*pulse,heal?'#75ffc9':aura)
   if(shield){
    ring(ax+dir*106,ay,159*pulse,.82*pulse,-u*2)
    stamp(ax+dir*103,ay,220*pulse,-u*.78,pulse)
   }
   for(let i=0;i<n;i++){
    const a=i*2*pi/n+u*3,r=106+53*p
    const x=ax+cos(a)*r,y=ay+sin(a)*51+(heal?130-u*290:0)
    stamp(x,y,(heal?60:78)*pulse,sin(a)*.46,pulse)
    if(!shield)ring(ax,ay+32-i*43,(i*22+90)*u*1.35,pulse*.72,u,.38)
   }
   break
  }
  case 'orbit':case 'cyclone':case 'echo':case 'swallow':{
   const whorl=path==='cyclone',echo=path==='echo',swallow=path==='swallow'
   for(let i=0;i<n;i++){
    const j=swallow?1-v:v
    let d=swallow?1-ease((u-s.beat+.06)/.45):echo?progress(i):v
    let alpha=swallow?sweep((u-.15)/.85):pulse
    const x=mix(ax+dir*40,tx,d), y=mix(ay-24,ty,d)
    const a=2*pi*i/n+u*(whorl?9:swallow?-6:4.2),r=(74+103*j)*(1-p*.47)
    if(echo){
     ring(x,y,36+d*(96+13*i),alpha*.46,0,1)
     stamp(x+cos(a)*d*118,y+sin(a)*d*110,(i===0?110:64)*alpha,0,alpha)
    }else{
     const y0=whorl?y+125-i*238/n:y
     const px=x+cos(a)*r,py=y0+sin(a)*r*(whorl?.24:.73)
     if(whorl||i===0)ring(x,y0,r,.68*alpha,dir*a,whorl?.21:.75)
     stamp(px,py,(68+20*sin(a))*w*alpha,whorl?-.3:a+pi/2,alpha)
     if(swallow&&i===0)stamp(tx,ty,188*w*pulse,.18,pulse)
     flash(px,py,44*w,.27*alpha)
    }
   }
   break
  }
  case 'fork':{
   // One head and two bodies. Mirrored waves close on the same contact frame.
   const d=ease((u-.073)/(s.beat-.073))
   for(const side of [-1,1]){
    for(let j=0;j<(low?3:10);j++){
     const q=clamp(d-j*.041), x=mix(ax+dir*49,tx,q)
     const y=mix(ay,ty,q)+side*(78+26*sin(pi*q))*sin(pi*q)
     const amp=(1-j*.079)*sweep((u-.042-j*.008)/.76)
     flash(x,y,56*amp,.31*amp,'#ff773d')
     stamp(x,y,(103-4*j)*amp,pi/2+side*.71*cos(pi*q),amp)
    }
   }
   break
  }
  case 'surge':case 'flame':case 'vine':case 'crack':{
   const surge=path==='surge',ground=path==='crack'
   for(let j=0;j<n;j++){
    const d=(j+.5)/n,dt=sweep((u-d*s.beat*.87)/.48)
    const x=mix(ax+dir*90,tx+dir*85,d),y=mix(ay+127,ty+118,d)
    const h=(96+112*d)*dt*w
    if(ground){
     thread(x-dir*85,y,x,y-22,20,dt)
     thread(x,y-22,x+dir*38,y+8,13,dt)
    }
    flash(x,y-6,120,dt*.5)
    stamp(x,y-h*.5,h*(surge?1.42:ground?.68:.86),sin(j*5)*.28,dt,ink,false,h)
   }
   if(surge)missile(0,v,32,0,0,170)
   if(ground)ring(tx,ty+114,187*p,impact,0,.28)
   break
  }
  case 'fountain':case 'fly':case 'lance':case 'beam':{
   const cascade=path==='fountain',pierce=path==='lance'
   if(path==='beam'){
    const b=mix(ax,tx,v),y=mix(ay-34,ty,v)
    thread(ax,ay-34,b,y,65,pulse*.84)
    thread(ax,ay-34,b,y,18,pulse,'#fffad9')
    ring(b,y,112*pulse,pulse,u*4)
   }
   for(let j=0;j<n;j++){
    const spread=(j-(n-1)*.5)*min(47,229/n)
    const angle=cascade?u*1.4:pierce?1.57+spread*.002:.3*sin(j+u*6)
    missile(j,progress(j),cascade?172:!pierce?67:0,spread,angle,j===0?119:68)
   }
   break
  }
  case 'thunder':case 'fall':case 'rain':{
   const thunder=path==='thunder'
   for(let i=0;i<n;i++){
    const q=(i+.5)/n,e=progress(i),x=tx+dir*(q-.5)*302,y=ty-277+e*335
    const alpha=sweep((u-.047*i)/.7)
    if(thunder){
     const a=x+sin(i)*68
     thread(a,162,x-26,y*.76,36,alpha)
     thread(x-26,y*.76,x+23,y*.69,30,alpha)
     thread(x+23,y*.69,x,y,22,alpha)
    }
    stamp(x-dir*87*(1-e),y,w*(path==='rain'?106:142)*alpha,thunder?0:glyph==='spear'||glyph==='blade'?2.9:e*1.68,alpha)
    ring(x,ty+97,91*e,alpha*e,0,.23)
   }
   break
  }
  case 'cut':
   for(let j=0;j<n;j++){
    const hitT=sweep((u-.23-j*.044)/.47),a=(j%2?1:-1)*(.78+j*.19)
    stamp(tx+dir*(j-(n-1)*.5)*52,ty,255*w*hitT,a,hitT)
    if(j===0||j===n-1)thread(tx+cos(a)*190,ty-sin(a)*170,tx-cos(a)*190,ty+sin(a)*170,21,hitT)
   }
   if(!low)missile(0,v,37,0,1.2,104)
   break
  case 'constellation':case 'nova':{
   const burst=path==='nova',xx=mix(ax,tx,v),yy=mix(ay,ty,v)-120*sin(pi*v)
   let prev
   for(let j=0;j<=n;j++){
    const i=j%n,r=(117+33*sin(i*17))*(burst?1-v*.7+p*1.7:1),a=i*2*pi/n-u*2
    const x=xx+cos(a)*r*1.3,y=yy+sin(a)*r*.8
    if(prev)thread(...prev,x,y,9,pulse)
    prev=[x,y]
    if(j<n)stamp(x,y,76*pulse,0,pulse)
   }
   stamp(xx,yy,(burst?237:156)*pulse,burst?u*5:0,pulse*.98)
   flash(xx,yy,124*w,pulse*.49)
   break
  }
 }
 if(ev.power>0&&impact>.012){
  flash(tx,ty,120*w,.32*impact)
  const many=low?6:featured?23:rare?16:10
  for(let j=0;j<many;j++){
   const a=j*2*pi/many+u*1.25,d=(70+(j%5)*32)*(1-(1-p)**3)
   const x=tx+cos(a)*d*w,y=ty+sin(a)*d*.74*w
   if(featured&&j%3===0)stamp(x,y,67*impact,u*3+j,impact)
   else spark(x,y,(18+11*(j%2))*impact,a+.3,impact)
  }
  if(featured||ev.key==='nova')ring(tx,ty,210*(1-(1-p)**3),.6*impact,u*.9)
 }
}
