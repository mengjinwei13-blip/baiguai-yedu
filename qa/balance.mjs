/**
 * Run from repo root with node qa/balance.mjs.
 * Uses the original combat reducer directly. Only game resources awarded outside
 * battle are excluded. No UI, saved games or game sources are written here.
 */
import {writeFileSync,readFileSync} from 'node:fs'
import {createHash} from 'node:crypto'
import * as C from '../src/combat.js'
import * as S from '../src/state.js'
import {keepers} from '../src/keepers.js'
const {usableKit}=S
import {prediction} from '../src/ui.js'
import {areas,towns,secrets,species as D,elements as E} from '../src/lore.js'
const root=new URL('../',import.meta.url)
const digest=['combat','lore','state','ui','keepers','paths'].map(n=>n+' '+createHash('sha256').update(readFileSync(new URL('src/'+n+'.js',root))).digest('hex').slice(0,12)).join(', ')
const lines=[]
const say=(...x)=>lines.push(x.join(' '))
const pct=(v,n)=>(100*v/n).toFixed(1)+'%'
const avg=x=>x.reduce((a,b)=>a+b,0)/x.length
const q=(xs,p)=>[...xs].sort((a,b)=>a-b)[Math.floor((xs.length-1)*p)]
const skill=key=>({type:'skill',key})
const mp=(z)=>[...z.party,...(z.rivals||[z.enemy])].every(f=>Number.isInteger(f.mp)&&f.mp>=0&&f.mp<=4&&Number.isInteger(f.hp)&&f.hp>=0&&f.hp<=f.max&&Number.isInteger(f.shield)&&f.shield>=0)
const scored=(f,g)=>C.cycle(f.el,g.el)/C.cycle(g.el,f.el)*f.atk*(.3+.7*f.hp/f.max)
const available=t=>D.filter(d=>d.zone<=t.id&&d.id!==t.king)
function pool(ids,r,n){
 const a=[...ids],b=[]
 while(a.length&&b.length<n)b.push(a.splice(Math.floor(r()*a.length),1)[0])
 return b
}
function row(arr){say('| '+arr.join(' | ')+' |')}
function table(arr){row(arr);row(arr.map(()=>'---'))}
function pet(id,lv,trained=false){
 let p=C.makePet(id,lv)
 if(trained){
   p.kit=['hit','sig',lv>=4?'split':'paw',lv>=28?'nova':lv>=9?'blast':'ward']
 }
 if(!usableKit(p,p.kit))throw Error('不合法的参战招式 '+p.id+' / '+lv)
 return p
}
function best(b,smart=true){
 const a=C.active(b), g=b.enemy, n=C.moves(g)[b.next]
 let targets=b.party.map((p,i)=>({p,i})).filter(x=>x.i!==b.i&&x.p.hp>0)
 if(smart)targets.sort((x,y)=>scored(y.p,g)-scored(x.p,g))
 if(b.forced)return {type:'swap',to:targets[0].i}
 let list=Object.values(C.moves(a)).filter(m=>C.validAction(b,skill(m.k)))
 if(!smart){
   const m=list.find(m=>m.k==='sig')||list.find(m=>m.k==='hit')||list[0]
   return m?skill(m.k):{type:'run'}
 }
 let scoredMoves=list.map(m=>{
  const fst=C.first(a,g,m,n)
  const target={...g,guard:n.fx==='guard'&&!fst}
  let hit=C.damage({...a,actsFirst:fst},target,m)
  if(m.fx==='mercy'||(!g.used&&g.trait==='不屈'))hit=Math.min(hit,g.hp+g.shield-1)
  let risk=C.estimate(g,{...a,guard:m.fx==='guard'&&fst},n,!fst)
  if(m.fx==='daze'&&fst)risk*=.78
  let score=(hit>=g.hp+g.shield&&fst)?10000:hit
  if(!fst&&risk>=a.hp)score-=1600
  if(m.fx==='heal')score+=Math.min(a.max-a.hp,a.max*.32)*.86
  if(m.fx==='drain')score+=Math.min(a.max-a.hp,hit*.35)*.65
  if(m.fx==='shield')score+=Math.round(a.max*.18)*.68
  if(m.fx==='cut'&&!g.fx.cut)score+=a.atk*.25
  if(m.fx==='flame'&&!g.fx.flame)score+=g.max*.075
  if(m.fx==='daze'&&!g.fx.daze)score+=g.atk*.22
  if(a.mp<3&&m.cost<0)score+=a.atk*.094
  if(m.fx==='guard'&&n.mult>=1.5&&a.mp===0)score+=a.atk*.92
  return {key:m.k,score}
 }).sort((x,y)=>y.score-x.score)
 return scoredMoves.length?skill(scoredMoves[0].key):{type:'run'}
}

const duels=towns.map(t=>{
 const g=S.blank()
 g.z=t.id
 const e=S.sceneEntities(g).find(x=>x.type==='boss')
 if(e?.lv!==t.boss||e.mon!==t.king)throw Error('守灯师实体与地图不符 '+t.name)
 return e
})
const neutrals=secrets.map(s=>s.neutral).filter(i=>i!=null)
const checks=[]
const check=(s,res,detail='')=>checks.push([s,res?'通过':'待处理',detail])
const trio=(ids,lv,trained=true,star=0,awake=false)=>ids.map(id=>{
 let p=pet(id,lv,trained)
 p.star=star;p.awake=awake;p.hp=C.stats(p).max
 return p
})
const scene=(team,z,{mode=1,shield=false,rematch=false}={})=>{
 const g=S.blank(mode)
 g.z=z;g.puzzle[z]=shield;g.clear[z]=rematch
 g.team=team.map(p=>p.id)
 for(let p of team)g.pets[p.id]=p
 const e=rematch?S.sceneEntities(g).find(e=>e.type==='boss'):duels[z]
 return S.encounter(g,e)
}
let battles=0,stuck=0,bad=0,relays=0,duelCount=0,warps=0
// Arrival switches only answer a losing matchup. Rescue switches require
// imminent KO, a safe recipient, and no immediate first-strike KO.
function trySwap(b,pick,when){
 if(b.forced||!when||pick.type!=='skill')return null
 const a=C.active(b),g=b.enemy,n=C.moves(g)[b.next],m=C.moves(a)[pick.key],fst=C.first(a,g,m,n)
 if(fst&&C.estimate(a,g,m,true)>=g.hp)return null
 const strong=p=>C.estimate(g,p,n,false)<p.hp
 const reserve=b.party.map((p,i)=>({p,i})).filter(({p,i})=>i!==b.i&&p.hp>0&&strong(p))
 if(!reserve.length)return null
 if(when==='arrival'){
  if(!b.index||b.turn!==b.arrival||C.cycle(g.el,a.el)<=1)return null
  reserve.sort((x,y)=>scored(y.p,g)-scored(x.p,g))
  if(C.cycle(g.el,reserve[0].p.el)>1||scored(reserve[0].p,g)<scored(a,g)*1.35)return null
 }else if(when==='rescue'){
  if(C.estimate(g,{...a,guard:m.fx==='guard'&&fst},n,!fst)<a.hp)return null
  const surplus=p=>(p.hp-C.estimate(g,p,n,false))/p.max
  reserve.sort((x,y)=>surplus(y.p)-surplus(x.p))
  if(surplus(reserve[0].p)<.35)return null
 }else throw Error('未知的换宠策略')
 return {type:'swap',to:reserve[0].i}
}
function play(b,smart=true,when=''){
 let n=0,swaps=0,switched=-1,changes=0
 const keeper=b.keeper!=null
 if(keeper)duelCount++
 while(!b.result&&n++<64){
  const pick=best(b,smart)
  const replace=when&&switched!==b.index?trySwap(b,pick,when):null
  if(replace){swaps++;switched=b.index}
  const a=replace||pick
  if(!C.validAction(b,a)){bad++;break}
  const before=b.enemy,turn=b.turn
  const events=C.perform(b,a)
  if(!mp(b))bad++
  if(keeper){
   const relay=events.filter(e=>e.type==='relay')
   if(relay.length){
    relays++;changes++
    if(relay.length!==1||relay[0]!==events.at(-1)||relay[0].previous!==before.id||before.hp!==0||
       b.arrival!==b.turn||b.turn!==turn+1||b.enemy.hp!==b.enemy.max||b.result||
       events.some(e=>e.type==='cast'&&e.actor===1&&e.caster!==before.id))warps++
   }
   if(b.enemy!==b.rivals[b.index]||changes!==b.index||b.rivals.slice(0,b.index).some(x=>x.hp>0)||
      C.chance(b)!==0||b.result==='win'&&(changes!==2||b.rivals.some(p=>p.hp>0)))warps++
  }
 }
 if(!b.result||b.result==='run')stuck++
 battles++
 return {win:b.result==='win',turn:b.turn,left:b.party.filter(p=>p.hp>0).length,hp:avg(b.party.map(p=>p.hp/p.max)),swaps,index:b.index}
}
const wild=(team,id,lv)=>play(C.createBattle(team,pet(id,lv)))
function duel(team,t,{mode=1,shield=false,smart=true,when=''}={}){
 // Pick the opener against the first rival, before any first-slot buff.
 if(smart){
  const g=D[keepers[t.id].team[0]]
  team=[...team].sort((a,b)=>scored(C.fighter(b),g)-scored(C.fighter(a),g))
 }
 const b=shield?scene(team,t.id,{mode,shield}):C.createDuel(team,t.id,t.boss,{mode})
 return play(b,smart,when)
}
const stat=z=>pct(z.filter(x=>x.win).length,z.length)
const fmt=z=>stat(z)+' / '+q(z.map(x=>x.turn),.5)
const intact=z=>pct(z.filter(x=>x.win&&x.left===3).length,z.length)
const winFull=z=>stat(z)+' / '+intact(z)
const phase=z=>[0,1,2].map(i=>z.filter(x=>!x.win&&x.index===i).length).join('/')
const single=x=>(x.win?'胜':'负')+' / '+x.turn
say('# 三宠接力与野外战斗数值复核')
say('')
say('运行 `node qa/balance.mjs`。源码短哈希 '+digest+'。地图挑战调用 createDuel，解阵组经实际场景入口 encounter 开战。除特别说明外，均为首周目标准难度、开场满血、零星、未觉醒、不用药、无祈愿。实测比例来自确定性战斗和固定样本，不能直接推算真人玩家胜率。路线与奖励另见 campaign.md。')
say('')
say('## 十境野外与本地阵容')
say('')
say('百分数后为回合中位数。每境野外测四种物种各三个等级，初始讙为 2 级，随区讙为区间中值。无克制样本从本境及此前各境选与目标双向倍率均为 1 的物种，等级取本地中值。挑战守灯师时穷举本区四种可遇妖灵的 24 种三宠排列。直攻队取普通等级上限，用默认四招，按顺序先绝技再普攻。择优队按首只对手选首发，自备普攻、绝技、异系招式和高威力技，低级时用留爪和避凶补位。默认倒下才换。')
say('')
table(['区域','等级','初始讙野','随区讙野','无克制野','单讙挑战','直攻挑战','择优挑战','择优解阵'])
const detail=[]
for(const t of towns){
 const m=t.lo+1, ids=areas[t.id], ee=available(t).map(d=>d.id)
 let raw=[],solo=[],fair=[],brute=[],trained=[],solved=[],bs=[],co=[]
 for(const id of ids){
  for(let l=t.lo;l<=t.hi;l++){
   raw.push(wild([pet(0,2)],id,l))
   solo.push(wild([pet(0,m)],id,l))
   for(const i of ee)if(C.cycle(D[i].el,D[id].el)===1&&C.cycle(D[id].el,D[i].el)===1)fair.push(wild([pet(i,m)],id,l))
  }
 }
 for(const x of ids)for(const y of ids)for(const z of ids)if(x!==y&&x!==z&&z!==y){
  const group=[x,y,z]
  brute.push(duel(trio(group,t.hi,false),t,{smart:false}))
  trained.push(duel(trio(group,t.hi),t))
  solved.push(duel(trio(group,t.hi),t,{shield:true}))
  co.push(duel(trio(group,t.lo),t))
 }
 for(const i of ee)bs.push(duel([pet(i,t.hi,true)],t))
 const hu=duel([pet(0,t.hi)],t)
 row([t.name,t.lo+'–'+t.hi,fmt(raw),fmt(solo),fmt(fair),single(hu),fmt(brute),fmt(trained),fmt(solved)])
 const counters=ids.filter(i=>C.cycle(D[i].el,D[t.king].el)>1)
 detail.push([keepers[t.id].name,D[t.king].name,E[D[t.king].el],t.boss,fmt(co),stat(bs),ee.filter((i,j)=>bs[j].win).map(i=>D[i].name).join('、')||'无',counters.map(i=>D[i].name).join('、')||'无'])
}
say('')
say('低配组三只取本区最低普通等级。单挑样本逐一测试本区及已过区全物种中除本区压轴外的每一只，统一按本区普通等级上限折算。隐藏种和无相灵原始等级可能高于该值。')
say('')
table(['守灯师','压轴','属性','等级','三宠低配','单挑胜率','单挑可胜者','本地克制压轴者'])
detail.forEach(row)
say('')
say('## 守灯师实战属性与固定队')
say('')
say('敌方显示等级、最大气血及攻击。己方沿用首境可组的讙、灯花鬼、旋龟，均为当区普通等级上限，择优策略。三档难度均先测未解阵，另列标准解阵实测。')
say('')
table(['区域','守灯师','首发','次发','压轴','队伍等级','难度 0','标准','难度 2','标准解阵','解阵余血'])
for(const t of towns){
 const team=trio([0,3,2],t.hi)
 const rivals=C.createDuel(team,t.id,t.boss).rivals
 const group=[0,1,2].map(mode=>duel(team,t,{mode}))
 const solved=duel(team,t,{shield:true})
 row([t.name,keepers[t.id].name,...rivals.map(f=>f.name+' '+f.lv+' / '+f.max+' / '+f.atk.toFixed(1)),t.hi,...group.map(single),single(solved),pct(solved.hp,1)])
}

say('')
say('## 每境 200 组配对抽样')
say('')
say('种子为 240707 加区域编号。每组从当前及前两境的非无相物种中抽三个不同伙伴，含支线稀有种与前境守灯师的压轴宠。控制等级的理论样本忽略入手先后，实际路线另查 campaign.md。各列使用相同的物种和首发评分，以便比较。三宠同归按总场次中全员生还并取胜的比例计。落败阶段为败于首只、第二只、最后一只的场数。')
say('')
table(['区域','无盾胜 / 全活','解阵胜 / 全活','无盾败局','解阵败局','解阵回合 P50 / P90','解阵余血','解阵仅剩一宠胜'])
const growth=[],swapping=[],neutral=[],difficulty=[]
const adapt=(z,base)=>pct(z.filter(x=>x.swaps).length,z.length)+' / '+z.filter((x,i)=>x.win&&!base[i].win).length+' / '+z.filter((x,i)=>!x.win&&base[i].win).length
for(const t of towns){
 const r=C.rng(240707+t.id)
 const group=available(t).filter(d=>d.zone>=t.id-2&&d.el!==5).map(d=>d.id)
 const ghost=neutrals.filter(i=>D[i].zone<=t.id).at(-1)
 const base=[],solved=[],arrival=[],rescue=[],low=[],onestar=[],high=[],mix=[],born=[],easy=[],hard=[],cap=[]
 for(let j=0;j<200;j++){
  const ids=pool(group,r,3),mid=trio(ids,t.hi),ready={shield:true}
  const test=(team,opts)=>duel(team,t,{...ready,...opts})
  base.push(duel(mid,t))
  solved.push(test(mid))
  easy.push(test(mid,{mode:0}));hard.push(test(mid,{mode:2}))
  arrival.push(test(mid,{when:'arrival'}));rescue.push(test(mid,{when:'rescue'}))
  low.push(test(trio(ids,t.lo)))
  onestar.push(test(trio(ids,t.hi,true,1)))
  high.push(test(trio(ids,t.hi,true,2,true)))
  cap.push(test(trio(ids,t.boss)))
  const mixteam=trio([ids[0],ids[1],ghost],t.hi)
  mix.push(test(mixteam))
  mixteam[2]=pet(ghost,Math.max(t.hi,towns[D[ghost].zone].boss+1),true)
  born.push(test(mixteam))
 }
 row([t.name,winFull(base),winFull(solved),phase(base),phase(solved),[.5,.9].map(p=>q(solved.map(x=>x.turn),p)).join(' / '),pct(avg(solved.map(x=>x.hp)),1),pct(solved.filter(x=>x.win&&x.left===1).length,solved.length)])
 growth.push([t.name,t.lo+'–'+t.hi,winFull(low),winFull(solved),winFull(cap),winFull(onestar),winFull(high)])
 swapping.push([t.name,winFull(solved),winFull(arrival),adapt(arrival,solved),winFull(rescue),adapt(rescue,solved)])
 neutral.push([t.name,D[ghost].name,winFull(solved),winFull(mix),Math.max(t.hi,towns[D[ghost].zone].boss+1),winFull(born)])
 difficulty.push([t.name,winFull(easy),winFull(solved),winFull(hard)])
}
function section(title,desc,heads,rows){
 say('');say('### '+title);say('');say(desc);say('');table(heads);rows.forEach(row)
}
section('成长收益','以下表格均已解阵。百分数为胜率 / 三宠同归率。上限指本境普通野怪上限，压轴同级为上限加一级。升星组取普通上限。二星觉醒组用于估算投入后的收益，前期受素材、通关数、等级及羁绊限制。',
 ['区域','等级','下限','上限','压轴同级','上限一星','上限二星觉醒'],growth)
section('难度设置','相同物种与普通上限等级，比较三档难度的胜率 / 三宠同归率。',
 ['区域','难度 0','标准','难度 2'],difficulty)
section('主动换宠时机','默认仅阵亡换人。迎敌组仅在敌方刚接力、我方被克制且后备明显更优时主动换宠。救场组在预估承伤致命且后备能扛住时主动换宠。每只敌人至多主动换一次。两组都保留能先手击倒敌人的机会。操作栏为触发场次占比 / 由败转胜场数 / 由胜转败场数。此为两条简化战术，无药、无护铃，未穷举所有可行回合。',
 ['区域','阵亡才换','迎敌胜 / 全活','迎敌操作','救场胜 / 全活','救场操作'],swapping)
section('无相伙伴混搭','用本境或此前最近一境支线中的无相伙伴替换样本中的第三只，保留前两只伙伴。统一等级照上限折算。实级组遵循无相入手等级下限，较早地区的伙伴按本境上限培养。百分数为胜率 / 三宠同归率。',
 ['区域','无相伙伴','未替换','统一等级','实级','实级胜 / 全活'],neutral)

say('')
say('## 初始讙、捕捉与成长')
say('')
table(['落灯渡物种','1 级','2 级','3 级'])
for(let id of areas[0])row([D[id].name,...[1,2,3].map(l=>{let s=wild([pet(0,2)],id,l);return (s.win?'胜':'负')+' / '+s.turn+' 回合 / '+pct(s.hp,1)+' 余血'})])
const setup=(player=0,enemy=5,l=8,lv=l)=>C.createBattle([pet(player,l),pet(2,l)],pet(enemy,lv),{mode:1,seal:10})
const force=(b,key,p='hit')=>{b.next=p;return C.perform(b,skill(key))}
const probabil=[]
say('')
say('安魂概率采用讙的「知音」。检验落符是否执行面板显示概率，每档使用独立种子生成器调用原始 perform 10,000 次。')
say('')
table(['目标','实际气血','基础','安魂','实测','偏差'])
for(let [i,name,frac] of [[1,'普通',1],[1,'普通',.2],[4,'稀有',.2],[51,'秘境',.2],[61,'无相',1],[61,'无相',.2],[63,'无相',0]]){
 let b=setup(0,i,8)
 b.enemy.hp=Math.max(1,Math.round(b.enemy.max*frac))
 let plain=C.chance(b)
 force(b,'bell')
 let chance=C.chance(b), r=C.rng(20261217+i+Math.floor(1000*frac)),ok=0
 if(chance){
  for(let j=0;j<10000;j++){
   let z=structuredClone(b)
   C.perform(z,{type:'seal'},r)
   if(z.result==='capture')ok++
  }
  probabil.push(Math.abs(chance-ok/100))
 }
 row([name+' · '+b.enemy.name,b.enemy.hp+'/'+b.enemy.max,plain+'%',chance+'%',chance?pct(ok,10000):'不可落符',chance?(ok/100-chance).toFixed(2)+' 个百分点':'—'])
}
say('')
say('根据全队共享经验的规则，用 expFor 与 needed 估算同级伙伴从 2 级升到 5 级、再每区升 3 级所需场数。普通战统一采用区间中位等级，守灯师三宠战只在最终胜利时结算一次。计算时未加剧情和委托收益。')
say('')
table(['区域','起点','目标','普通战+守灯师','普通战经验首/末','同级击败所得/当级经验条'])
for(const t of towns){
 let n=0,p=pet(0,t.lo+1),target=t.lo+4
 let start=C.expFor(p.lv,t.lo+1),last=0
 for(;n<50;n++){
  let ck={...p};C.grow(ck,C.expFor(ck.lv,t.boss,true))
  if(ck.lv>=target)break
  last=C.expFor(p.lv,t.lo+1)
  C.grow(p,last)
 }
 row([t.name,t.lo+1,target,n+' + 1',start+' / '+last,pct(start,C.needed(t.lo+1))])
}
say('')
say('## 规则逐项检查')
say('')
const index=[...areas.flat(),...towns.map(x=>x.king),...secrets.map(x=>x.mon),...neutrals,0]
check('收录 64 种，各区四普通、一守境、一隐藏及三只无相',D.length===64&&new Set(index).size===64&&index.length===64&&index.every(i=>D[i]?.id===i)&&neutrals.length===3&&neutrals.every(i=>D[i].hidden&&D[i].el===5&&D[i].rare&&secrets[D[i].zone].neutral===i)&&towns.length===10&&towns.every(t=>{
 const h=D[secrets[t.id].mon]
 return h.hidden&&h.zone===t.id&&D[t.king].king&&D[t.king].zone===t.id&&areas[t.id].length===4&&areas[t.id].every(i=>D[i].zone===t.id&&!D[i].hidden&&!D[i].king)
}))
check('地图普通等级及压轴等级阶梯',towns.every((x,i)=>!i||x.lo>towns[i-1].hi&&x.boss>towns[i-1].boss))
let ok=true
for(let i=0;i<5;i++)for(let j=0;j<5;j++){
 let b=setup(1,4),p=C.active(b),g=b.enemy
 g.el=j
 let base=C.damage(p,g,{el:-1,mult:1}),v=C.damage(p,g,{el:i,mult:1})
 const map={木:'土',土:'水',水:'火',火:'金',金:'木'}
 if((map[E[i]]===E[j]?1:map[E[j]]===E[i]?-1:0)!==Math.sign(v-base))ok=false
}
check('五行 25 种攻防组合',ok,E.slice(0,5).map((x,i)=>x+'克'+E[(i+1)%5]).join('，'))
let neutralTests=0,neutralErrors=0
for(let id of neutrals)for(let el=0;el<6;el++){
 const other=D.find(d=>d.el===el).id
 for(let [u,v] of [[id,other],[other,id]]){
  const b=setup(u,v,30),a=C.active(b),g=b.enemy
  for(const m of Object.values(C.moves(a)).filter(m=>m.mult)){
   const same=C.damage(a,g,m)===C.damage(a,g,{...m,el:-1})
   if(C.cycle(m.el,g.el)!==1||!same||a.el===5&&m.el>=0&&m.el!==5)neutralErrors++
   neutralTests++
  }
 }
}
check('无相攻防全部倍率为 1，映月保留无相属性',neutralErrors===0&&E.length===6&&E[5]==='无相'&&neutrals.every(id=>C.moves(pet(id,4)).split.el===5),neutralTests+' 组含五行、无相内战与异系技，偏差 '+neutralErrors)
check('实测落符率偏差小于 2 个百分点',Math.max(...probabil)<2,'最大偏差 '+Math.max(...probabil).toFixed(2)+' 个百分点')
let over=setup(0,49,2,30)
const direct=C.chance(over)
force(over,'bell')
const impossible=C.chance(over)
check('跨区高等级满血捕捉的门槛',direct===0&&impossible===0,'2 级讙对 30 级'+D[49].name+'，首张 '+direct+'%，尝试安魂后 '+impossible+'%')
const high=setup(0,4,2,2+C.HIGH_GAP)
high.boon='结缘';high.soothe=30
const denied=!C.validAction(high,{type:'seal'})
high.enemy.hp=Math.floor(high.enemy.max*.5)
check('越级 '+C.HIGH_GAP+' 级需先压至半血，低一级可直接收服',denied&&C.chance(high)>0&&C.chance(setup(0,4,2,1+C.HIGH_GAP))>0)
const boosted=setup(0,1,8)
const base=C.chance(boosted)
boosted.boon='结缘'
const delta=C.chance(boosted)-base
boosted.soothe=30;boosted.enemy.hp=1
check('结缘加 8 个百分点，最高 98%',delta===8&&C.chance(boosted)===98)
let gates=0,invalidGate=0,wrongRelay=0,wrongShield=0,wrongRewards=0,duelPreviews=0
for(const t of towns){
 const z=t.id,team=trio([0,2,3],C.MAX,false)
 const normal=scene(team,z),solved=scene(team,z,{shield:true})
 const repeat=scene(team,z,{shield:true,rematch:true})
 const direct=C.createDuel(team,z,t.boss)
 if(!normal.party.every((f,i)=>solved.party[i].shield===f.shield+Math.ceil(f.max*.12)&&repeat.party[i].shield===f.shield)||
   JSON.stringify(normal.rivals)!==JSON.stringify(direct.rivals)||JSON.stringify(solved.rivals)!==JSON.stringify(direct.rivals)||
   !repeat.rematch||repeat.rivals.at(-1).lv!==Math.min(C.MAX,t.boss+2))wrongShield++
 for(const x of [normal,repeat]){
  if(x.keeper!==z||x.index!==0||x.rivals.length!==3||x.enemy!==x.rivals[0]||
    !x.rivals.every((p,i)=>p.id===keepers[z].team[i]&&p.lv===x.rivals[2].lv+i-2&&(i===2?p.id===t.king:areas[z].includes(p.id))))wrongRelay++
  C.active(x).speed=1e3
  for(let j=0;j<3;j++){
   const victim=x.enemy
   for(const hp of [victim.max,1]){
    victim.hp=hp
    for(const act of [skill('bell'),{type:'seal'}]){
     const snapshot=JSON.stringify(x)
     if(C.chance(x)!==0||C.validAction(x,act)||C.perform(x,act).length||JSON.stringify(x)!==snapshot)invalidGate++
     gates++
    }
   }
   // Isolate a lethal hit, including a rival whose passive can prevent its first knockout.
   victim.used=true;victim.shield=0;x.next='hit'
   const start=JSON.stringify(x),p=prediction(x,'hit'),same=start===JSON.stringify(x)
   const events=C.perform(x,skill('hit'))
   if(!same||!p.lethal||!p.first||p.dealt!==1||p.incoming||victim.hp!==0||events[0]?.dealt!==p.dealt)wrongRelay++
   duelPreviews++
   if(j<2){
    if(x.result||x.index!==j+1||x.enemy!==x.rivals[j+1]||x.turn!==j+2||x.arrival!==x.turn||
       events.length!==2||events[1]?.type!=='relay'||events[1]?.previous!==victim.id||
       events[1]?.snapshot?.enemy?.id!==x.enemy.id||events[1]?.snapshot?.index!==x.index||x.next!==C.chooseEnemy(x))wrongRelay++
   }else if(x.result!=='win'||events.length!==1||x.rivals.some(p=>p.hp))wrongRelay++
  }
 }
 for(const full of [false,true]){
  const g=S.blank();g.z=z;g.team=[0,2,3]
  for(const p of trio(g.team,C.MAX,false))g.pets[p.id]=p
  const e=duels[z],x=S.encounter(g,e),was=g.stone
  if(!full)x.party[2].hp=0
  C.active(x).speed=1e3
  for(let j=0;j<3;j++){
   x.enemy.hp=1;x.enemy.shield=0;x.enemy.used=true
   force(x,'hit')
   if(j<2&&(S.settle(g,x,e)!==null||g.clear[z]||g.pets[t.king]||g.stone!==was))wrongRewards++
  }
  S.settle(g,x,e)
  if(!g.clear[z]||!g.pets[t.king]||g.caught!==1||g.stone!==was+2+(full?1:0)||
    S.settle(g,x,e)!==null||g.stone!==was+2+(full?1:0))wrongRewards++
 }
}
check('守灯师首战及重试各三宠禁用安魂铃与落符，全血及残血不耗物品',!invalidGate&&gates===240,gates+' 次，偏差 '+invalidGate)
check('实际场景与对决一致，解阵为全员加 12% 护盾，重试无阵盾',!wrongShield,'10 境，偏差 '+wrongShield)
check('接力仅在击倒后触发，预览按原对手判定击倒，第三只倒下才获胜',!wrongRelay&&duelPreviews===60,duelPreviews+' 组，偏差 '+wrongRelay)
check('仅在首胜后结契压轴，三宠同归额外一颗灵石，重复结算无效',!wrongRewards,'首胜全活与二活各 10 组，偏差 '+wrongRewards)
let b=setup()
b.enemy.hp=1
force(b,'paw');force(b,'bell');force(b,'bell')
let boost=b.soothe
C.perform(b,{type:'seal'},()=>.9999)
check('留爪保命，安魂不叠加，失败后安魂清空、耗符',boost===30&&b.enemy.hp===1&&!b.soothe&&b.miss===1&&b.seal===9,'安魂 '+boost)
b=setup()
let pre=C.active(b).hp
C.perform(b,{type:'seal'},()=>0)
check('落符成功立即停手',b.result==='capture'&&C.active(b).hp===pre&&b.seal===9)
b=setup()
b.seal=0;let snapshot=JSON.stringify(b);C.perform(b,{type:'seal'})
check('无符不可落符且不改状态',JSON.stringify(b)===snapshot)
b=setup(0,5,8)
let e0=force(b,'sig')
let e1=force(b,'sig')
check('灵力耗尽拒绝施展绝技',C.active(b).mp===0&&!e1.length&&e0.length===2)
for(let i=0;i<3;i++)force(b,'bell')
check('回灵不超上限',C.active(b).mp===4)
b=scene(trio([0,2,3],3,false),0);b.party[0].hp=1;force(b,'hit')
let t=b.turn,valid=b.forced&&!C.validAction(b,{type:'run'})&&!C.validAction(b,skill('paw'))
const hp=b.party[1].hp,initialShield=b.party[1].shield
let exchange=C.perform(b,{type:'swap',to:1})
check('阵亡换人不消耗回合',valid&&b.i===1&&b.turn===t&&C.active(b).hp===hp&&C.active(b).shield===initialShield&&exchange.length===1&&exchange[0].type==='swap')
for(const to of [1,2]){
 b=scene(trio([0,2,3],3,false),0);b.next='hit'
 const incoming=b.party[to],previous=C.active(b)
 const oldSum=incoming.hp+incoming.shield,previousSum=previous.hp+previous.shield
 const amount=C.damage({...b.enemy,actsFirst:false},incoming,C.moves(b.enemy).hit)
 exchange=C.perform(b,{type:'swap',to})
 check('主动换宠用一回合，'+incoming.name+'承担攻击',b.i===to&&b.turn===2&&previous.hp+previous.shield===previousSum&&
  oldSum-incoming.hp-incoming.shield===amount&&amount>0&&exchange.length===2&&exchange[0].type==='swap'&&exchange[1].actor===1&&exchange[1].type==='cast',
  '气血与护盾合计减少 '+amount+'，气血实际损失 '+exchange[1]?.dealt)
}
b=setup(0,5,20)
b.party[0].kit=['hit','shift','sig','ward']
force(b,'shift','ward')
let old=b.party[1].shield;b.next='ward';C.perform(b,{type:'swap',to:1})
check('护铃换宠只触发一次',b.party[1].shield>old&&!b.shift)
b=setup(1,5,8)
let guard=force(b,'ward','sig')
check('避凶先于普通绝技且只生效一次',guard[0]?.actor===0&&!C.active(b).guard&&guard[1]?.dealt===Math.round(b.enemy.atk*1.23*.36*.88))
b=setup(0,5,20);b.party[0].kit=['swift','sig','paw','ward'];b.enemy.speed*=20
check('破晓先于快敌',force(b,'swift','hit')[0]?.actor===0)
b=setup(0,5,20);b.party[0].kit=['swift','sig','paw','ward'];b.enemy.speed*=20
check('避凶先于破晓',force(b,'swift','ward')[0]?.actor===1)
b=setup(0,5,20);b.enemy.hp=1
force(b,'hit')
let held=b.enemy.hp===1&&b.enemy.used
force(b,'hit')
check('不屈只触发一次',held&&b.result==='win')
b=setup(0,5,20)
b.party[0].fx={daze:2,grip:2,flame:2,cut:2}
b.party[0].id=9
force(b,'sig')
check('净化处理全部四种异常',Object.values(C.active(b).fx).every(x=>x===0))
b=setup(0,5,20)
b.party[0].fx.grip=2
check('迟缓影响实际先手',C.speed(C.active(b))===b.party[0].speed*.5&&force(b,'hit')[0]?.actor===1)
function effectTest(id,leader){
 let x=setup(id,18,15)
 C.active(x).speed=leader?1000:0
 C.active(x).hp=C.active(x).max=10000;x.enemy.hp=x.enemy.max=10000
 const impact=[]
 for(let n=0;n<4;n++){
  let events=force(x,n===0?'sig':'hit')
  impact.push(events.find(e=>e.actor===1).dealt)
 }
 return impact
}
let early=effectTest(0,true),late=effectTest(0,false)
check('虚弱的两回合说明与结算',early.filter(x=>x<early.at(-1)).length===2&&late.filter(x=>x<late.at(-1)).length===2,'四次受击，先手 '+early.join('/')+'，后手 '+late.join('/'))
b=setup(3,18,8)
b.enemy.hp=b.enemy.max=1000
C.active(b).hp=C.active(b).max=1000
const burns=[]
for(let j=0;j<3;j++){
 let events=force(b,j?'hit':'sig')
 burns.push(events.filter(x=>x.type==='burn').length)
}
check('一次灼烧在其后两个回合末生效',burns.join('')==='011',burns.join('/'))
b=setup(0,18,8)
b.enemy.hp=1;b.enemy.fx.flame=1
force(b,'paw')
check('留爪与持续伤害冲突',b.enemy.hp===1,'目标 1 血且灼烧 1 回合，留爪后 '+b.enemy.hp+' 血')
let previews=0,drift=0,lethal=0,interrupted=0,survived=0
const previewCases=[
 ['ward',()=>{}],
 ['hit',x=>{x.enemy.shield=77;C.active(x).fx.daze=2}],
 ['sig',x=>{C.active(x).hp=1;C.active(x).shield=0;C.active(x).speed=0}],
 ['hit',x=>{x.enemy.hp=1;x.enemy.shield=0;C.active(x).speed=1e3}],
 ['sig',x=>{C.active(x).hp=Math.floor(C.active(x).max*.6);x.enemy.fx.daze=1}],
 ['hit',x=>{x.enemy.hp=3;x.enemy.fx.flame=1;C.active(x).fx.flame=1}],
 ['blast',x=>{x.enemy.mp=4;x.enemy.fx.cut=2;C.active(x).fx.grip=1}]
]
for(const d of D)for(const [next,prepare] of previewCases)for(const key of Object.keys(C.moves(pet(d.id,30)))){
 let x=setup(d.id,towns[d.zone].king,30)
 x.next=next
 let f=C.active(x)
 f.kit=[...new Set(['hit',key,'sig','paw','ward'])].slice(0,4)
 f.mp=4
 prepare(x)
 if(!usableKit(f,f.kit)||!C.validAction(x,skill(key)))throw Error('预览技能不合法')
 const snapshot=JSON.stringify(x),p=prediction(x,key)
 if(JSON.stringify(x)!==snapshot)drift++
 const events=C.perform(x,skill(key))
 const attack=events.find(e=>e.type==='cast'&&e.actor===0)
 const defense=events.find(e=>e.type==='cast'&&e.actor===1)
 if(p.first!==(events[0].actor===0)||p.dealt!==(attack?.dealt??null)||p.incoming!==(defense?.dealt??0)||p.heal!==(attack?.restored??0)||p.loss!==(f.hp===0)||p.lethal!==(x.enemy.hp===0))drift++
 previews++
 if(!attack)interrupted++
 if(p.lethal)lethal++
 if(f.hp>0&&x.enemy.hp>0)survived++
}
check('界面预览与实际结算一致，预览不改变状态',!drift&&interrupted&&lethal&&survived,
 previews+' 组，含避凶、盾、先后手、虚弱、灼烧。出招前倒下 '+interrupted+'，击倒对手 '+lethal+'，偏差 '+drift)
let combinations=0,blocked=0,allowed=0,errors=0
for(let i=0;i<D.length;i++){
 let u=pet(i,30)
 let ms=Object.values(C.moves(u)).filter(m=>m.lv<=u.lv)
 for(let f=0;f<ms.length;f++)for(let j=f+1;j<ms.length;j++)for(let k=j+1;k<ms.length;k++)for(let l=k+1;l<ms.length;l++){
  const set=[ms[f],ms[j],ms[k],ms[l]]
  const ok=usableKit(u,set.map(m=>m.k))
  let canFinish=set.some(m=>m.cost<=0&&m.mult>0&&m.fx!=='mercy')
  if(ok!==canFinish)errors++
  if(ok)allowed++
  else blocked++
  combinations++
 }
}
check('自定义四招必须有零灵力仍能击倒对手的攻击',!errors&&allowed>0&&blocked>0,'30 级共 '+combinations+' 种组合，合法 '+allowed+'，拦截 '+blocked+'，误判 '+errors)
check('重复、未解锁、缺失和不存在的招式不可装备',[
 ['hit','hit','sig','ward'],['hit','nova','sig','ward'],['hit','sig','ward'],['hit','sig','ward','bad']
].every(keys=>!usableKit(pet(0,2),keys)))
check('所有自动对决接力顺序正确，接替者没有抢先行动',!warps&&relays>0,duelCount+' 场三宠对决，接力 '+relays+' 次，异常 '+warps)
check('自动战斗无超时、无异常操作或非法血蓝',!stuck&&!bad,'战斗 '+battles+' 场，超时 '+stuck+'，异常 '+bad)
table(['场景','结果','备注'])
checks.forEach(row)
say('')
say('数值对照组可主动指定等级、组队、行动顺序和异常状态，用于将规则拆开检查。界面预览通过调用 prediction 验证，未检查按钮排版或动画时序。效果隔离试验使用单只野生目标，灼烧和虚弱用高血量木桩。自动战斗不使用药品或祈愿。解阵与主动换宠见各自对照组。')

let report=lines.join('\n')+'\n'
writeFileSync(new URL('qa/reports/balance.md',root),report)
console.log(report)
if(checks.some(t=>t[1]!=='通过'))process.exitCode=1



