// Continue the exported all-collection run inside a fresh, offline RELEASE profile.
// The player is controlled only through visible menus. A local copy of the combat rules
// is used to pick moves. No page state is assigned and no random value is replaced.
import fs from 'node:fs'
import assert from 'node:assert/strict'
import {createHash} from 'node:crypto'
import {launch,select} from './browser.mjs'
import * as S from '../src/state.js'
import * as C from '../src/combat.js'
import {species as D} from '../src/lore.js'
import {prediction} from '../src/ui.js'
const input='qa/tour/complete.json',file='qa/验包/百怪夜渡.html'
const sha=f=>createHash('sha256').update(fs.readFileSync(f)).digest('hex')
const data=S.readData(fs.readFileSync(input,'utf8')),ids=[...data.team]
assert(data.watched&&data.records.every(k=>!k)&&data.pets.every(Boolean))
assert.equal(sha(file),sha('发行版/百怪夜渡.html'))
const {browser,page,click,right,wait,shot,errors}=await launch({file,gpu:true,folder:'实机截图'})
const report={release:sha(file),progress:sha(input),lotus:data.lotus,team:ids.map(n=>D[n].name),actions:[],trials:[],errors}
const read=async()=>S.readData(await page.evaluate(k=>localStorage.getItem(k),S.key+1))
const cmd=async(...acts)=>{
 for(const a of acts){
  if(a==='~')await right()
  else{
   const scope=await page.locator('#panel.show').count()?'#panel':'#hud'
   await page.locator(scope+' '+select(a)+':enabled').last().waitFor({state:'visible',timeout:12000})
   await click(a,scope)
  }
  report.actions.push(a)
 }
}
function route(g,k){
 const options=[]
 for(const n of g.team){
  let tmp=structuredClone(g)
  S.bring(tmp,n,0)
  let board=S.trialBattle(tmp,k),plan=[]
  for(let j=0;j<38&&!board.result;j++){
   let p=C.active(board)
   if(board.forced){
    const score=f=>f.hp>0?C.cycle(f.el,board.enemy.el)*f.atk:-1
    const to=board.party.map((f,i)=>[i,score(f)]).sort((a,b)=>b[1]-a[1])[0][0]
    plan.push('swapTo:'+to)
    C.perform(board,{type:'swap',to})
   }else{
    const actions=p.kit.filter(key=>C.validAction(board,{type:'skill',key})).map(key=>{
     const e=prediction(board,key),power=C.damage(p,board.enemy,C.moves(p)[key])
     return {key,value:(e.lethal?1e6:0)+(e.dealt??0)*3+power-(e.incoming||0)*.5}
    })
    const key=actions.sort((a,b)=>b.value-a.value)[0].key
    plan.push('act:'+key)
    C.perform(board,{type:'skill',key})
   }
  }
  if(board.result==='win')options.push({n,plan,turn:board.turn})
 }
 assert(options.length,'无可用路线 '+k)
 return options.sort((a,b)=>a.plan.length-b.plan.length)[0]
}
try{
 assert(await page.evaluate(()=>!window.__night&&!navigator.onLine))
 await cmd('slots:load')
 const fileChooser=page.waitForEvent('filechooser')
 await cmd('import')
 await (await fileChooser).setFiles(input)
 await page.locator(select('restore:1')).waitFor()
 await cmd('restore:1')
 await page.locator('#hud '+select('inn')).waitFor()
 await cmd('inn','rest')
 const cost0=(await read()).lotus
 for(const id of ids){
  await cmd('pet:'+id)
  const feed='improve:'+id+':train'
  for(let q=0;q<22&&await page.locator(select(feed)+':enabled').count();q++)await cmd(feed)
  for(let [j,key] of [[2,'blast'],[3,'nova']]){
   await cmd('skillset:'+id+':'+j)
   if(!await page.locator(select('equip:'+key)).count())await cmd('kitPage:1')
   await cmd('equip:'+key)
  }
  await cmd('~')
 }
 const trained=await read()
 report.spent=cost0-trained.lotus
 assert(S.roster(trained).every(p=>p.lv===36))
 assert.deepEqual(trained.money,data.money)
 for(const k of [0,1,2,3,4]){
  const g=await read()
  const {n,plan,turn}=route(g,k)
  if(g.team[0]!==n)await cmd('pet:'+n,'lead:'+n,'~')
  await cmd('inn','trials','test:'+k,'fight')
  for(let step of plan){
   await page.locator(select(step)+':enabled').waitFor({timeout:6000})
   await cmd(step)
  }
  await page.locator('#panel.show .outcome').waitFor({timeout:8000})
  let after=await read()
  assert.equal(after.records[k],turn)
  assert.deepEqual(after.pets,g.pets)
  assert.equal(after.stone,g.stone+2)
  assert.equal(after.lotus,g.lotus+3)
  report.trials.push({name:S.trials[k].name,turn,lead:D[n].name,plan})
  console.log('Seal',k,turn)
  await cmd('~')
 }
 await cmd('inn','trials')
 await shot('20-照影五印',510)
 await cmd('~','wardrobe')
 for(const id of [2,3])await cmd('dress:'+id,'tailor:'+id)
 await cmd('dress:4')
 await wait(3010)
 await shot('21-长明行装')
 assert.equal((await read()).clothes,31)
 await page.reload()
 await page.waitForSelector('#boot',{state:'detached',timeout:22000})
 await cmd('resume')
 await page.locator('#hud '+select('inn')).waitFor()
 await wait(3050)
 await shot('22-长明归来')
 const final=await read()
 assert.equal(final.coat,4)
 assert(final.records.every(Boolean))
 await cmd('settings')
 const download=page.waitForEvent('download')
 await cmd('export')
 await (await download).saveAs('qa/tour/seals.json')
 assert.equal(S.readData(fs.readFileSync('qa/tour/seals.json','utf8')).coat,4)
 assert.deepEqual(errors,[])
 report.export=sha('qa/tour/seals.json')
 report.afterReload={marks:final.records,coat:final.coat,wardrobe:final.clothes,levels:S.roster(final).map(p=>p.lv),lotus:final.lotus,coins:final.money}
 report.clicks=report.actions.length
 fs.writeFileSync('qa/reports/five-seals.json',JSON.stringify(report,null,2))
 console.log('PASS',report.clicks,report.afterReload)
}catch(e){await shot('seals-error');console.error(report.actions.slice(-12));console.error(await page.locator('#panel').innerText());throw e}
finally{await browser.close()}

