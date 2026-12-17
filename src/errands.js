// Standalone, click-only tasks. The adventure is changed only after the final
// confirmation, so the player can safely leave, undo, or try again at any time.
export const tasks=[
 ['蚌珠压芯','灯芯浮在水面上。选几颗蚌珠，合计恰好六钱，让水面与金线相齐。','珠光透过灯纸，照出了水底的栈道。'],
 ['青鸟送信','点相邻的空格让青鸟飞行。先叼起竹简，再送到右下的家门。竹丛不能穿过。','信送到了，竹窗里有人挥了挥手。'],
 ['抢救烽册','点一块炭火，火鼠会翻动这格与上下左右的炭。让九格火星全部熄灭，取回残卷。','火鼠捧出了最后一张名册，纸上还留着两枚爪印。'],
 ['文鳐引渡','文鳐鱼带小船穿过四片雾。每次前进一格，可以向上或向下偏一行。避开暗礁，抵达船铃。','飞鱼在水上划了一条银线，岸上响起孩子的笑声。'],
 ['沙海辨铃','一次翻两枚沙印。相同的铃音会互相呼应，三对全部相认，驼队就能找到路。关闭声音也可以看符纹。','鸣蛇学着最后一声驼铃，把风里的答话送回关内。'],
 ['夔牛合鼓','按谱子从左往右敲鼓。三面鼓的音色各不相同，可以反复试听。敲错后从这一拍继续。','雨滴跟在最后一声鼓后面，轻轻落了地。'],
 ['剪影合身','被风吹散的剪纸分成了四片。点击纸片让它顺时针转动，拼出纸人原来的模样。','影子顺着红线滑下去，贴在了小徒弟脚边。'],
 ['寒桂煎药','用三盏杯和五盏壶量水。倒水时要么倒空，要么倒满。让大壶里恰好剩四盏水。','四盏净水和一枝桂花，正好够煎两碗药。'],
 ['炉中分火','点一座炉口，祸斗从中叼走两粒火种，给另外两炉各送一粒。把三炉调成一样暖。','三炉火候相同，一阵暖风吹开了封住日坠炉的灰。'],
 ['白泽题灯','白泽念出旧事。请替它从三位伙伴里认出故事的主人，依次补全四盏无名灯。','白泽最后留出一盏空灯，等着你亲手题名。']
]
export const pearls=[1,3,5,8],score=[0,2,1,0,1,2],bells=[2,0,1,2,1,0]
export const reeds=[4,5,7,9],rocks=[0,7,11,13]
export const poems=[
 ['手提灯盏，守着渡口，盼望失散的母女团聚。',[3,5,51],5],
 ['独脚赤羽，点燃古烽台，照亮水边的旧堤。',[15,9,49],15],
 ['背负星图，让人们从雪岭的冰下找回北辰。',[38,2,40],40],
 ['闭眼长夜不散，睁眼送出一线天光。',[45,50,20],45]
]
export function begin(z){
 return [[0],[0,0],[0b001010010],[5],[0,-1,-1],[0],[1,3,2,1],[0,0],[6,3,0],[0]][z].slice()
}
export const sum=v=>pearls.reduce((n,w,i)=>n+((v[0]&(1<<i))?w:0),0)
export const done=(z,v)=>[sum(v)===6,v[0]===11&&!!v[1],v[0]===0,v[0]===9,v[0]===63,v[0]===score.length,v.every(a=>!a),v[1]===4,v.every(n=>n===3),v[0]===poems.length][z]
export const choices=z=>[4,12,9,3,6,3,4,6,3,3][z]
export function step(z,v,i){
 if(done(z,v)||!Number.isInteger(i)||i<0||i>=choices(z))return null
 let [a,b,c]=v
 switch(z){
  case 0:return [a^(1<<i)]
  case 1:
   if(reeds.includes(i)||Math.abs(i%4-a%4)+Math.abs((i>>2)-(a>>2))!==1)return null
   return [i,i===3?1:b]
  case 2:{
   for(let j=0;j<9;j++)if(Math.abs(i%3-j%3)+Math.abs(Math.floor(i/3)-Math.floor(j/3))<=1)a^=1<<j
   return [a]
  }
  case 3:{
   const dest=a+1+(i-1)*5
   if(a%5===4||dest<0||dest>14||rocks.includes(dest)||dest%5===4&&dest!==9)return null
   return [dest]
  }
  case 4:
   if(a&(1<<i)||c<0&&i===b)return null
   if(b<0||c>=0)return [a,i,-1]
   return bells[i]===bells[b]?[a|(1<<i)|(1<<b),-1,-1]:[a,b,i]
  case 5:return score[a]===i?[a+1]:null
  case 6:return v.map((n,k)=>k===i?(n+1)%4:n)
  case 7:{
   const l=Math.min(a,5-b),r=Math.min(3-a,b)
   let u=[[3,b],[a,5],[a-l,b+l],[a+r,b-r],[0,b],[a,0]][i]
   return u[0]===a&&u[1]===b?null:u
  }
  case 8:return v[i]<2?null:v.map((k,j)=>k+(j===i?-2:1))
  case 9:return poems[a][1][i]===poems[a][2]?[a+1]:null
 }
}
// Breadth-first search from the current position. Backtracking by the player
// never consumes anything and an unrelated action does not invalidate a hint.
export function solution(z,v){
 let seen=new Set([v.join()]),queue=[[v,[]]]
 for(let n=0;n<queue.length;n++){
  const [state,path]=queue[n]
  if(done(z,state))return path
  for(let i=0;i<choices(z);i++){
   let next=step(z,state,i)
   if(!next||seen.has(next.join()))continue
   seen.add(next.join());queue.push([next,[...path,i]])
  }
 }
 return null
}

