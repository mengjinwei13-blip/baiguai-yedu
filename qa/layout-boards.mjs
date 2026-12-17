import {rng} from '../src/combat.js'
import {solution,moves,slide} from '../src/board.js'
const r=rng(341516),output=[]
for(const min of [3,4,5,6,7,8,9,10,11,12]){
 for(let i=0;i<30000;i++){
  let a=Array.from({length:25},(_,i)=>i)
  for(let j=24;j>0;j--){let k=~~(r()*(j+1));[a[k],a[j]]=[a[j],a[k]]}
  const board={start:a[0],end:a[1],fires:a.slice(2,min>=6?5:4),rocks:a.slice(7,10+~~(r()*5))}
  let st={pos:board.start,bits:0},route=solution(board,st)
  if(!route||route.length!==min)continue
  let frontier=[st],seen=new Set(),ok=true
  for(let x of frontier){
   let k=x.pos+x.bits*32
   if(seen.has(k))continue
   seen.add(k)
   if(!solution(board,x)){ok=false;break}
   for(let d of moves){let n=slide(board,x,d);if(n)frontier.push(n)}
  }
  if(!ok||seen.size<12)continue
  output.push(board);break
 }
}
console.log(JSON.stringify(output))

