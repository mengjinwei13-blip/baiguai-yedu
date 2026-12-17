// The spell score is keyed by the visible move name. Each line is a deliberately
// chosen gesture, path, motif, number of fragments, voice and pentatonic phrase.
// Negative lifts describe a dive, not a flipped sprite.
import {poses} from './choreography.js'
import {species} from './lore.js'
const regular=`
藤刺 spring lance thorn 3 bamboo 2 247
碎岩 stamp fall shard 4 drum -1 420
涌泉 reel fountain drop 4 water 1 147
流火 flick flame flame 3 fire 3 523
飞刃 sweep cut blade 2 steel 3 742
素光 float beam comet 2 glass 4 260
留爪 pounce cut claw 3 skin 0 530
安魂铃 bow chime bell 3 bell 4 420
避凶 brace shield jade 2 gong -1 040
细雨 float rain drop 6 water 5 7531
萤火 wind fly flame 4 fire 4 2464
破阵 sweep lance blade 3 steel 1 642
惊枝 spring vine thorn 4 bamboo 3 3605
流沙 reel cyclone sand 5 drum 0 5240
映月 eclipse orbit moon 2 glass 2 635
回春 bow heal petal 6 flute 3 0245
万木生 rear vine thorn 7 bamboo 0 02457
地崩 leap crack shard 6 drum -3 6040
沧浪 dive surge wave 4 water -1 0357
燎原 rise flame flame 6 fire 0 1346
千锋 wind rain blade 8 steel 0 7562
空明 spin constellation comet 5 glass 2 42057
断念 chant echo chime 3 flute 0 7412
护铃 reel shield bell 4 bell 0 4035
破晓 flash lance sun 3 wind 4 075
蚀骨 dive cut fang 4 steel -2 6304
万灵归一 ascend nova jade 8 gong 1 025790
`
const signatures=`
百声啸 rear echo chime 4 flute 4 2472
明珠照 float orbit pearl 3 glass 3 427
旋甲击 spin cut shell 3 gong 0 5305
燃芯 flick flame flame 2 fire 4 375
泪成珠 float fountain pearl 7 water 5 75324
回潮 reel surge wave 3 water -1 3214
垒石 leap fall shard 3 drum -2 504
迷花 bow vine petal 5 bamboo 4 062
驰风 flash fly gust 3 wind 2 037
传书 dive fly letter 2 bamboo 6 72054
青丘梦 wind orbit moon 9 flute 3 76420
赤砂滚 spin flame sand 4 fire 1 625
飞叶斩 sweep cut leaf 4 bamboo 6 6042
五尾鸣 rear lance claw 5 steel 0 20257
独角裁 rush lance fang 3 gong 1 0417
赤羽烽 rise rain feather 5 fire 2 0574
凌波 dive surge drop 3 water 3 465
哀鸣 rear echo chime 3 flute -3 753
白首谣 spring fly petal 5 flute 4 0754
赤鳞盾 spin orbit shell 6 gong 2 34602
千帆幻 float surge boat 5 wind -2 04735
飞沙 wind cyclone sand 6 drum 1 406
磬音 reel echo bell 4 bell 1 2504
丰年 stamp vine leaf 5 bamboo 1 046
裂石 leap crack shard 5 drum 2 5307
逆风刃 dive cut gust 4 wind -1 7260
旱火 rise fork flame 4 fire -1 706
雨帘 bow rain drop 7 water 4 6420
雷鼓 stamp thunder bolt 3 drum -2 0260
吞象 eclipse swallow fang 4 skin -2 75200
震山雷 ascend thunder bolt 5 gong -1 02500
剪影 flick cut letter 3 bamboo 5 750
借容 spin swallow mask 2 glass 1 7424
九首焰 rise rain flame 9 fire -2 06036
勾魂 reel swallow chain 6 steel -2 62025
巡夜戟 rush lance spear 3 steel -1 4572
捣药 leap fountain petal 4 bamboo 4 4525
凝霜 chant rain snow 6 glass 3 7643
万灵图 wind constellation letter 5 bell 3 03672
食月 eclipse swallow moon 3 skin -3 74200
北冥潮 stamp surge shell 5 water -3 05247
吞焰 rush swallow flame 4 fire 0 6423
裂地 stamp crack shard 5 drum -1 0602
兵燹 pounce cut blade 3 steel 2 6720
金乌坠 dive fall sun 4 fire 5 87530
开天 ascend beam sun 6 gong -3 02479
四角泽 spring fountain thorn 4 water 3 2057
游圃 flash fly petal 5 wind 3 3026
麟角佑 leap constellation jade 6 bell 1 52603
涅槃炎 ascend nova feather 7 fire 3 025797
翼雨破 dive rain spear 7 steel 2 754203
漩涡印 reel cyclone wave 6 water -2 023672
松间月 flash cut moon 3 steel 4 57023
填海石 dive fall shard 5 bamboo 2 75302
九川缚 wind vine wave 9 water 1 012467
开明镇 stamp crack fang 9 gong -2 630045
卷云诀 spin cyclone gust 5 wind 0 25730
爆竹响 pounce flame letter 7 drum 2 030674
桂子露 leap fountain moon 5 glass 3 40572
日轮斩 spin cut sun 3 fire 1 75307
垂天翼 ascend surge feather 5 wind -3 047520
太初环 eclipse orbit jade 3 glass 0 057502
空桑回响 chant echo leaf 5 bamboo 1 252075
天游 dive constellation moon 7 flute -2 024752
`
const scores=new Map()
for(const line of [regular,signatures].join('\n').trim().split('\n').filter(Boolean)){
 const [name,pose,path,glyph,count,voice,root,phrase]=line.split(' ')
 scores.set(name,{name,pose,path,glyph,count:+count,voice,root:+root,phrase})
}
export const spellScores=scores
const speeds={hit:550,paw:575,bell:680,ward:535,split:665,blast:875,swift:560,heal:730,sunder:745,nova:1080,shift:660,trance:720,sig:805}
export function direction(ev){
 const score=scores.get(ev.name)||scores.get('素光')
 const featured=ev.key==='sig'&&(ev.rare||species[ev.caster]?.king)
 const plan=poses(score.name)
 if(!plan)throw new Error('缺少招式动作 '+score.name)
 const timing=(speeds[ev.key]||625)+(featured?335:ev.rare?72:0)
 const beat=({p:.449,d:.546,j:.49,f:.567,r:.509,c:.615,s:.535})[plan.style]
 return {...score,plan,featured,rare:ev.rare||featured,ms:timing,beat}
}
const unit=x=>Math.max(0,Math.min(1,x))
const smooth=x=>(x=unit(x),x*x*(3-2*x))
const wave=x=>Math.sin(Math.PI*unit(x))
// Each pet has two wind-up drawings and two or three extension drawings.
// Time keys use the technique's actual contact point, including at half speed.
const rhythms={
 // windup peak, follow-through, release pose, retract pose, rebound
 j:[.54,.52,.62,.79,.4], d:[.58,.44,.71,.89,.27],
 p:[.65,.33,.69,.63,.44], f:[.44,.61,.46,.91,.31],
 c:[.41,.55,.51,.74,.21], s:[.47,.66,.57,.83,.22],
 r:[.55,.57,.6,.85,.23]
}
export function gesture(score,t){
 const {beat,featured,count,plan:{a,style}}=score
 const [anticipate,follow,launch,hold,returnPose]=rhythms[style]
 const travel=t/beat,recover=(t-beat)/(1-beat),charge=wave(travel)
 const stage=travel<anticipate?0:t<beat?1:recover<follow?2:3
 let w=stage===0?travel/anticipate:stage===1?(travel-anticipate)/(1-anticipate):stage===2?recover/follow:(recover-follow)/(1-follow)
 if(style==='p'&&stage===1)w=w*w
 if(style==='d'&&stage===1)w=w**1.45
 const k=smooth(w),stroke=smooth((travel-launch*.6)/(1-launch*.6))*(1-smooth(recover))
 const axis=i=>(stage?a[(stage-1)*3+i]:0)*(1-k)+(stage===3?(i===2&&style==='s'?360:0):a[stage*3+i])*k
 let x=axis(0),y=axis(1),r=axis(2)*Math.PI/180
 // Continuous arcs between the key positions. Different action families have
 // recognisable gaits: leaping, stamping, lunging, floating, chanting or turning.
 const spring=wave(w)**2
 if(style==='j')y+=[8,34,13,6][stage]*spring
 if(style==='f')y+=spring*(stage===1?21:10)
 if(style==='r'){x+=26*wave(t)*Math.sin(t*6*Math.PI);r+=.19*wave(t)*Math.sin(t*4*Math.PI)}
 if(style==='p')y+=spring*(stage===1?8:3)
 if(style==='s')r=2*Math.PI*smooth((t-.105)/.77)
 if(style==='d'&&stage===2)y+=7*spring
 if(style==='c')x+=11*wave(t)*Math.sin(Math.PI*4*t)
 if(featured){
  const n=(count%3)+2
  const flow=wave(t)
  x+=17*flow*Math.sin((n+t)*t*Math.PI)
  y+=11*flow*Math.cos(t*n*Math.PI)
  switch(score.glyph){
   case 'wave':case 'drop':case 'pearl':
    y+=16*wave(t/.82)*Math.sin(2*Math.PI*t);r+=.11*flow*Math.sin(t*3*Math.PI);break
   case 'feather':case 'moon':case 'sun':
    y+=12*wave((t-.035)/.9);x+=26*flow*Math.sin(t*2*Math.PI);break
   case 'bolt':case 'shard':
    x+=12*flow*Math.sin(9*t*Math.PI);y+=8*charge;break
   case 'fang':case 'spear':
    x+=59*wave((travel-.68)/.64)**2;break
   default:r+=.17*wave(recover)
  }
 }
 const stretch=smooth((travel-launch)/(1-launch))
 let phase=travel<launch?'windup':'attack'
 let amount=phase==='windup'?smooth(travel/launch):recover>0?1-(1-returnPose)*smooth(recover/hold):stretch
 if(recover>hold){
  const q=(recover-hold)/(1-hold)
  if(q>.77)phase=null
  amount=returnPose*(1-smooth(q))
 }
 if(style==='r'&&stage===2)amount*=1-.72*spring
 return {x,y:Math.max(-21,Math.min(134,y)),r,charge,stroke,phase,amount:unit(amount)}
}
