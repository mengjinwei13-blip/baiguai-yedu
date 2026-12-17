// Repeat the opening with isolated browsers. Inputs are mouse clicks selected from visible controls, without fixing RNG.
import {launch,select} from '../browser.mjs'
import fs from 'node:fs'
import {createHash} from 'node:crypto'
import assert from 'node:assert/strict'
const rounds=Number(process.argv[2]||3)
const rev=createHash('sha256').update(fs.readFileSync('game/lib/play.js')).digest('hex').slice(0,16)
const folder='qa/critic/'+(process.env.RUN||'check-'+rev)
fs.mkdirSync(folder,{recursive:true})
const batch=[]
const save=()=>fs.writeFileSync(folder+'/evidence.json',JSON.stringify(batch,null,2))
for(let run=1;run<=rounds;run++){
 const {browser,page,click,shot,wait,errors}=await launch({folder,width:1280,height:720})
 const row={run,rev,browser:browser.version(),turns:[],clicks:[],lessons:[],captures:[],errors}
 batch.push(row)
 const text=async()=>await page.locator('#panel.show').count()?await page.locator('#panel').innerText():await page.locator('#hud').innerText()
 const screenshot=async label=>shot(run+'-'+label)
 const visible=async key=>page.locator('#panel.show '+select(key)+':enabled, #hud '+select(key)+':enabled').last().isVisible()
 const tap=async key=>{
  const scope=await page.locator('#panel.show').count()?'#panel':'#hud'
  await page.locator(select(key,scope)+':enabled').last().waitFor({state:'visible',timeout:25000})
  await click(key,scope);row.clicks.push(key);await wait(125)
 }
 const step=async str=>{for(let key of str.split(' '))await tap(key)}
 const expect=async selector=>page.locator(selector).first().waitFor({state:'visible',timeout:25000})
 const closeLessons=async()=>{
  while(await visible('noLesson')){
   row.lessons.push((await text()).replace(/\s+/g,' '))
   await tap('back')
  }
 }
 const duel=async name=>{
  await expect('#panel.show '+select('fight')+',#panel.show '+select('noLesson'))
  await closeLessons()
  if(!row.encounters)row.encounters=[]
  const encounter=(await text()).replace(/\s+/g,' ')
  row.encounters.push(encounter)
  assert(encounter.includes(name))
  if(name==='灯花鬼')assert(encounter.includes('留爪')&&!encounter.includes('推荐水系'),encounter)
  if(run===1)await screenshot(name+'-encounter')
  if(name==='蚌精')await tap('lead:3')
  await tap('fight');await closeLessons()
  for(let i=1;i<=14;i++){
   await expect('#panel.show '+select('back')+',.actionBar '+select('act:hit')+':enabled')
   if(name==='灯花鬼'&&row.turns.at(-1)?.act==='seal')assert(!await visible('noLesson'),'First capture obscured by tutorial')
   await closeLessons()
   const hud=(await text()).replace(/\s+/g,' ')
   if(hud.includes('结契成功')){
    if(name==='灯花鬼')assert(hud.includes('三只伙伴')&&await visible('team'),hud)
    assert(hud.includes(name));row.captures.push(hud)
    await screenshot(name+'-success');await tap('back');await closeLessons()
    return
   }
   const cue=(await page.locator('.battleInfo span').innerText()).trim()
   if(name==='蚌精'&&i===2){
    assert(hud.includes('盾 −14')&&hud.includes('气血 −8')&&hud.includes('盾 −11'),hud)
   }
   if(name==='蚌精'&&i===3)assert(hud.includes('49 / 79'),hud)
   if(name==='蚌精'&&hud.includes('11 / 53'))assert(/药|换宠/.test(cue),cue)
   let act
   if(/已可尝试落符|点右下角落符|现在可以落符/.test(cue))act='seal'
   else if(/气血偏低|气血告急/.test(cue))act='pot'
   else if(/先摇一次安魂铃/.test(cue))act='act:bell'
   else if(/留爪/.test(cue))act='act:paw'
   else if(/用流火/.test(cue))act='act:hit'
   assert(act,'unrecognized tutorial hint '+cue+' | '+hud)
   if(act==='pot'||act==='act:bell'||row.turns.at(-1)?.act==='act:bell'||hud.includes('盾 −')||hud.includes('失败补正'))await screenshot(name+'-'+i+'-'+act.replace(':','-'))
   row.turns.push({name,i,cue,act,hud});save()
   await tap(act)
  }
  throw new Error('No success after 14 turns')
 }
 try{
  await step('slots:new new:1 start:1:1')
  await expect('#panel.show '+select('tell'));await step('tell tell tell tell tell')
  await expect('#panel.show '+select('find:npc'));await tap('find:npc');await expect('#panel.show '+select('tell'))
  await step('tell tell tell tell');await closeLessons();await tap('accept')
  row.accept=(await text()).replace(/\s+/g,' ');assert(row.accept.includes('灯花鬼'))
  await tap('route:side:go')
  await duel('灯花鬼');await tap('track');await duel('蚌精')
  assert.equal(errors.length,0)
  row.result='pass'
 }catch(e){
  await screenshot('stop');row.exitView=await text();row.result=String(e);process.exitCode=1
 }finally{save();await browser.close();console.log(run,row.rev,row.result,row.turns.map(x=>x.act).join(' '))}
 if(row.result!=='pass')break
 if(row.turns.some(q=>q.name==='蚌精'&&q.act==='pot'))break
}

