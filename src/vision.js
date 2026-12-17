// Layered behind the fighters. Motifs borrow from the spirit's homeland.
// Each scene has one sweep in, a held silhouette, and a short fall-off.
import {clamp} from './combat.js'
const {sin,cos,PI}=Math
const wave=n=>sin(PI*clamp(n,0,1))
const ramp=n=>(n=clamp(n,0,1),n*n*(3-2*n))
export function vision(stage,ev,u,score,low){
 if(!score?.featured)return
 const id=ev.caster,me=ev.actor?-1:1,lit=wave(u)**.7,r=ramp(u/score.beat)
 const flip=x=>ev.actor?1440-x:x
 const cast=(img,x,y,w,h=w,opacity=1,ang=0,col='#ffffff',add=false)=>stage.put(img,flip(x),y,w*me,h,opacity*lit,ang*me,col,add)
 const glow=(x,y,s,c,a=.36,h=.73)=>stage.halo(flip(x),y,s,c,a*lit,h)
 const mark=(icon,x,y,w,rotation=0,alpha=.7)=>cast('ink_'+icon,x,y,w,w,alpha,rotation)
 const star=(x,y,size,alpha=1,col='#ffe5b0')=>cast('spark',x,y,size*.78,size*1.5,alpha,0,col,true)
 const thread=(x,y,X,Y,col,alpha=.8,w=4)=>{
  // A soft light filament, centered on the two endpoints.
  const dx=X-x,dy=Y-y
  cast('orb',(x+X)*.5,(y+Y)*.5,Math.hypot(dx,dy)*1.91,w,alpha,Math.atan2(dy,dx),col,true)
 }
 const run=(n,f)=>{for(let i=0;i<n;i++)f(i,i/n)}
 cast('shadow',720,389,2750,1830,low?.5:.84)
 if(low){mark(score.glyph,673,284,227,.1,.34);return}
 const p=wave((u-.09)/.86)
 const sky=(c,h=257)=>glow(732,h,573,c,.36,.42)
 const wheel=(x,y,rx,ry,tint,op=.65)=>cast('gatefx',x,y,rx,ry,op,.08*sin(u*5),tint)
 const orbit=(x,y,rad,n,fn)=>run(n,(i,t)=>{
  const f=t*2*PI+u*2
  fn(x+cos(f)*rad*1.36,y+sin(f)*rad*.76,f,i)
 })
 const fan=(glyph,x,y,n,rad,alpha,scale=1)=>{
  run(n,(i,t)=>{
   const a=(t-.5+.5/n)*2.43*(.55+.45*r)
   const length=rad*(.9+.1*cos(i*5))
   mark(glyph,x+sin(a)*length,y-cos(a)*length*.84,(87+42*p)*scale,a,alpha)
  })
 }
 const sea=(col,base=503,n=10)=>{
  glow(709,base,820,col,.46,.21)
  run(n,(i,v)=>{
   const x=-155+v*1750+u*179,y=base+cos(v*3*PI-u*6)*31-i%2*18
   cast('ink_wave',x,y,227,124,.32+.12*sin(v*16+u*6),-.15+sin(v*11+u*4)*.22)
  })
 }
 switch(id){
  case 4:{
   sky('#65d9ed')
   let prev
   run(14,(i,v)=>{
    const x=280+v*949,y=380-114*sin(v*PI)-54*sin(v*PI*2+u*6)
    if(prev)thread(...prev,x,y,'#ffeecc',.67)
    mark('pearl',x,y,20+18*sin((1-v)*PI),u,.91)
    prev=[x,y]
   });break
  }
  case 5:case 20:case 51:{
   sea('#45beff')
   if(id===5){
    cast('boat',710+r*81,362,291,137,.69,-.1*r)
    run(5,(i,v)=>cast('lotus',296+v*878+r*176,404+sin(v*4+u*4)*27,62,53,.69))
   }else if(id===20)run(5,(i,v)=>mark('boat',259+v*1050+u*114,268+sin(i+u*3)*55,92+33*i%36,-.11,.54))
   else{
    run(4,(i,v)=>cast('gatefx',750+116*r,497-268*v,879-i*130,193-i*21,.62-.22*v,0,'#74feff'))
    run(6,(i,v)=>mark('drop',771+cos(i*2+u*5)*290,446-v*251,47,cos(i*2+u*5)*.9,.82))
   }
   break
  }
  case 9:case 15:case 49:case 60:{
   const warm=id===49||id===15
   sky(warm?'#f97828':'#69eaff')
   if(id===60)sea('#2eb2ff',521,9)
   if(id===49)mark('sun',698,293,334*r,u*.86,.46)
   if(id===9)run(4,(i,v)=>mark('letter',241+829*clamp(u*1.3-v*.45,0,1),233+v*122+26*sin(u*6+i),70+40*v,v-.4,.55))
   for(const d of [-1,1])run(id===15?4:6,(i,v)=>{
    const x=596+d*(130+310*v)*(.56+.44*r)
    const y=369-v*132-82*r+sin(PI*v)*59
    mark('feather',x,y,136-44*v,d*(.57+v*.84),id===9?.35:.68)
   });break
  }
  case 10:case 39:case 52:case 58:{
   const x=id===39?868:684,y=273
   sky(id===10?'#ff638b':'#8bb1ff')
   glow(x,y,215,'#ffe9b5',.37,1);mark('moon',x,y,259,0,.85)
   if(id===39){cast('shadow',x-141+237*r,y,381,388,.99);mark('fang',x+79,y+80,143,-.8,.71)}
   if(id===10)fan('flame',x,459,9,288,.67,.79)
   if(id===52)run(9,(i,v)=>mark('leaf',268+v*943+125*u,195+v*219+sin(u*3+i*3)*67,52,u*3+i,.49))
   if(id===58)orbit(x,y,202,11,(a,b,f,i)=>mark(i%2?'petal':'drop',a,b,59,f,.68))
   break
  }
  case 14:case 24:case 25:case 35:case 55:{
   if(id===55){
    run(9,(i,v)=>{let h=123+81*wave(v*1.2),x=284+i*110
     cast('door4',x,429-h*.5-67*p,99,h,.61)
     star(x,398-h-65*p,16)
    })
   }else if(id===24)run(10,(i,v)=>mark('shard',290+v*940,519-171*wave(u*1.26-v*.4),158,1.55*i,.52))
   else if(id===25)run(4,(i,v)=>mark('gust',407+215*i,316+65*sin(i*.7),288,u*4+i,.53))
   else fan(id===14?'fang':'spear',589,449,id===14?5:7,284,.68,1.33)
   break
  }
  case 19:case 40:{
   if(id===40)sea('#258dd5',502,8)
   const x=464+66*r,y=396
   wheel(x,y,430,378,'#a6faff')
   orbit(x,y,159,id===40?8:6,(a,b,f,i)=>mark(i===0&&id===19?'pearl':'shell',a,b,95,f,.72))
   break
  }
  case 29:case 34:case 54:{
   if(id===29){
    mark('fang',700,307,283,.2,.6);mark('fang',746,364,228,PI+.2,.6)
   }else if(id===34){
    for(const k of [-1,1])run(6,(i,v)=>mark('chain',349+v*781,324+k*(94+28*cos(u*5+v*10)),133,k*.56,.59))
   }else{
    sky('#2ad7bf',382)
    run(9,(i,v)=>{let x=245+v*1066,y=291+68*cos(i*.7+3*u)
     thread(x-73,509,x,y,'#73ffd9',.64,23);mark('wave',x,y,122,i*.13-.56,.77)})
   }
   break
  }
  case 30:case 44:case 45:case 59:{
   const bolt=id===30
   sky(bolt?'#a499ff':'#ff7d42')
   if(!bolt){
    const x=id===44?734+u*220:714,y=id===44?180+u*226:257
    glow(x,y,236,'#ffba4b',.5,1);mark('sun',x,y,290,u*1.72,.67)
    if(id===45)thread(x-481,y,x+481,y,'#fff090',1,51)
    if(id===59)orbit(x,y,170,3,(a,b,f)=>mark('blade',a,b,162,f,.8))
   }else run(6,(i,v)=>mark('bolt',348+168*i,249+29*sin(i+u*9),204,sin(v*6)*.27,.72))
   break
  }
  case 50:{
   // Yinglong opens a gate. Two wings unfurl a beat before the lances land.
   sky('#ecbd4d',301)
   const cx=710+63*r,cy=348-38*p
   glow(cx,cy,240,'#ffd95c',.3,.87)
   wheel(cx,cy,396*r,379*r,'#ffe1a1',.65)
   wheel(cx,cy,336*r,324*r,'#ffba50',.46)
   cast('door9',cx,cy+11,190*r,215*r,.86)
   for(const side of [-1,1]){
    let prev
    run(7,(i,v)=>{
     const span=ramp((u-.047*i)/.342)
     const x=cx+side*(83+(97+289*v)*span)
     const y=cy+75-(124*v+72*v*v)*span+13*sin(i*.8+u*3)
     if(prev)thread(...prev,x,y,'#ffe087',.67,8)
     const f=.79*side*(.51+v)
     mark('feather',x,y,span*(124-v*39),f,.86)
     star(x,y,23*span,.77)
     if(i%2===1)mark('spear',x,y+76,96*span,2.88,.57)
     prev=[x,y]
    })
   }
   break
  }
  case 53:
   sea('#3497d0',504);run(7,(i,v)=>mark('shard',258+v*1040,496-255*wave(u+.29*v),91,2*i+u*3,.82));break
  case 56:
   sky('#a4efff');run(4,(i,v)=>cast('ink_gust',685+83*cos(i*4+u*7),466-v*262,(821-447*v)*p,172,.61,0));break
  case 57:
   run(4,(i,v)=>{const x=294+i*248,y=288+sin(v*13)*54,burst=wave(u*1.35-.34*v)
    run(7,(j,h)=>star(x+cos(PI*2*h)*99*burst,y+sin(PI*2*h)*99*burst,24*burst,1,j%2?'#ff7565':'#ffd074'))})
   break
  case 61:{
   sky('#a893ff',335)
   cast('gatefx',659,351,470,470,.52,-u*1.4,'#d4cbff')
   for(let i=0;i<3;i++)cast('gatefx',659,351,488,135,.73,i*PI/3+u*.72,'#9febff')
   orbit(659,351,168,6,(a,b,f,i)=>mark(i%2?'comet':'jade',a,b,63,f,.79))
   break
  }
  case 62:{
   sky('#8effd8',294)
   run(14,(i,v)=>{
    const d=sin(PI*v),x=208+v*1120,y=241+94*(1-d)+41*cos(v*4*PI+u*6)
    thread(x,503,x,y,'#45e3bc',.33,7)
    mark('leaf',x,y,58+34*d,sin(i+u*5),.72)
    if(!(i%3))cast('lotus',x,y+58,59,50,.73)
   })
   break
  }
  case 63:{
   sky('#927cf7');sea('#6b54ca',540,8)
   let prev
   run(14,(i,v)=>{
    const x=89+v*1374,y=328-109*sin(v*PI)+38*sin(i*23+u*3)
    if(prev)thread(...prev,x,y,'#a1d8ff',.83)
    star(x,y,15+19*(.5+.5*sin(i*4+u*6)),.98)
    prev=[x,y]
   })
   break
  }
 }
}

