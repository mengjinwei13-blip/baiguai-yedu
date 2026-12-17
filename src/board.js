// A regional lantern puzzle. Each click sends the companion to the end of one unobstructed line.
// The shortest path also provides an optional, one-step hint from a player's current position.
export const moves=[-5,1,5,-1]
export const arrows=['↑','→','↓','←']
export function slide(board,state,dir){
 let pos=state.pos,bits=state.bits
 if(!moves.includes(dir))return null
 while(true){
  let n=pos+dir
  if(n<0||n>24||Math.abs(dir)===1&&Math.floor(n/5)!==Math.floor(pos/5)||board.rocks.includes(n))break
  const i=board.fires.indexOf(n)
  if(i>=0)bits|=1<<i
  pos=n
 }
 return state.pos===pos?null:{pos,bits}
}
export const solved=(board,state)=>state.pos===board.end&&state.bits===(1<<board.fires.length)-1
export function solution(board,initial){
 let queue=[{...initial,route:[]}],seen=new Set()
 for(let j=0;j<queue.length;j++){
  const u=queue[j],key=u.pos+32*u.bits
  if(seen.has(key))continue
  seen.add(key)
  if(solved(board,u))return u.route
  for(let d of moves){
   let next=slide(board,u,d)
   if(next)queue.push({...next,route:[...u.route,d]})
  }
 }
 return null
}
export const lore=[
 ['归帆','灯铺阿婆每年都在水里留一盏灯。她怕旧时的船家不认得新铺的门。'],
 ['鸣竹','三根竹管恰好合成一个和弦。最细的那根，刻了小小的牙印。'],
 ['还雁','最后一列归雁划过长空。守台老卒把盔甲折好，终于下山了。'],
 ['系舟','船娘指着第三片芦苇，说那里也有一只小船。俯身一看，是折纸做的。'],
 ['过关','文牒上添了一行小字。「赶不上落日的旅人，请到城门下饮茶。」'],
 ['雨歇','织雨阿妹剪断最后一根丝。风穿过鼓楼，整条街同时抬头看天。'],
 ['留影','剪纸铺新添了一幅小像。戴斗笠的背后，悄悄伸出三条尾巴。'],
 ['寄月','星图上出现一颗无名小星，年年从南方来。白泽说那是盏寻人的河灯。'],
 ['听火','铸灯师吹了吹掌心的灰，里头留下一粒烧不化的米。那是灶神的谢礼。'],
 ['渡海','云端的小童终于等到了自己的灯。灯面上只写着两个字，回家。']
]

export const boards=[
 [5,14,[1,3],[17,12,15,13,19,16]],
 [6,4,[8,2],[0,20,24]],
 [11,19,[23,2],[14,16,13]],
 [6,4,[13,24,19],[15,0,7,23,8,10,18]],
 [3,0,[7,24,6],[17,19,14]],
 [18,23,[6,5,1],[9,12,2]],
 [8,22,[15,7,9],[19,0,21]],
 [12,23,[24,1,15],[0,5,4,18,22,13,10]],
 [9,15,[21,18,0],[22,10,19,14,8]],
 [3,7,[23,8,20],[11,2,21]]
].map(([start,end,fires,rocks],z)=>({start,end,fires,rocks,z}))
export const reset=z=>[{pos:boards[z].start,bits:0}]
