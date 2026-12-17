import {launch,select} from './browser.mjs'
import assert from 'node:assert/strict'
import fs from 'node:fs'
import {createHash} from 'node:crypto'
const base='发行版/百怪夜渡.html',folder='实机截图',diary=[]
const hash=f=>createHash('sha256').update(fs.readFileSync(f)).digest('hex')
const full='qa/tour/complete.json'
for(let gpu of [false,true]){
 const file=gpu?'qa/验包/百怪夜渡.html':'qa/独立文件/夜渡 离线验证.html'
 assert.equal(hash(file),hash(base))
 const {browser,page,errors,click,right,wait,shot}=await launch({gpu,file,folder:gpu?folder:'qa/compat',width:1440,height:810})
 const panel=page.locator('#panel')
 const trail=[]
 const expect=async str=>assert.match(await panel.innerText(),str)
 const commands=async(...seq)=>{
  for(let v of seq){
   trail.push(v)
   if(v==='~')await right()
   else if(typeof v==='number')await wait(v)
   else if(v.startsWith('!'))await shot(v.slice(1),360)
   else if(v.startsWith('?'))await panel.locator(select(v.slice(1))).last().waitFor({timeout:26000})
   else{
    if(['settings','act:paw','run','map','log','inn'].includes(v)){
     await page.locator('#hud '+select(v)+':enabled').last().waitFor({timeout:25000})
    }
    await click(v)
   }
  }
 }
 const restore=async(f,n)=>{
  await commands('settings','quit','?home','home','slots:load')
  const chooser=page.waitForEvent('filechooser');await click('import')
  await (await chooser).setFiles(f)
  await commands('?restore:'+n,'restore:'+n,1050)
 }
 try{
  const info=await page.evaluate(()=>({debug:!!window.__night,online:navigator.onLine,urls:[...performance.getEntriesByType('resource')].map(i=>i.name).filter(q=>q.startsWith('http')||q.startsWith('file:'))}))
  assert(!info.debug&&!info.online&&!info.urls.length)
  await commands('!01-夜渡','slots:new','new:1','start:1:1','?tell','!20-开篇','tell','rewind','~','?find:npc','find:npc','?tell','!21-初见阿婆','~','?noLesson','!22-初见教学','noLesson','accept','~',1500,'!02-落灯渡','map','!03-十境舆图','~','dex','!04-百怪录','pet:0','!05-讙与招式','~','filter:5','!23-无相三灵','pet:63','!24-太虚鲸','demo:63:sig','slomo','demoStar:3',710,'!25-无相演武')
  await expect(/三星试演/)
  await commands('demo:63:blast','demoStar:2')
  await expect(/空明/)
  await expect(/二星试演/)
  await commands('~','~','~','track','?fight')
  await expect(/灯花鬼/)
  await commands('fight',430,'!06-回合战斗','act:paw','run','?escape','escape','settings')
  await expect(gpu?/Three.js 场景/:/二维兼容模式/)
  const download=page.waitForEvent('download')
  await click('export')
  const tmp='qa/release-'+(gpu?'webgl':'canvas')+'.json'
  await (await download).saveAs(tmp)
  const save=JSON.parse(fs.readFileSync(tmp))
  assert.equal(save.z,0);assert.equal(save.quests[0],1);assert.equal(save.pets.length,64)
  assert(!save.pets[63]);assert(!save.tutorial)
  await page.reload()
  await page.waitForSelector('#boot',{state:'detached',timeout:30000})
  await commands('resume',1050,'log','journal:4','?route:side:go','!07-秘境线索','journal:1')
  const locked=await panel.locator('[data-do^="go:0-portal-"]').first().getAttribute('data-do')
  await commands(locked,'?route:side:go','!26-月门未启')
  await expect(/月门未启/)
  assert.equal(await panel.locator('[data-do^="cross:"]').count(),0)
  await commands('~')
  await restore(tmp,2)
  await commands('log','journal:0')
  await expect(/已接委托/)
  await commands('~')
  const g=JSON.parse(fs.readFileSync(full))
  assert(g.quests.every(x=>x===2)&&g.pets.filter(Boolean).length===64)
  await restore(full,3)
  await commands('map','zone:0','travel:0',1600,'log','journal:4','find:portal','?cross:0','cross:0',1700,'!08-沉灯栈','inn','wardrobe','!09-衣箱','~','~')
  assert.match(await page.locator('#hud').innerText(),/沉灯栈/)
  await commands('dex','filter:5','!27-无相全收集','pet:61','demo:61:sig','slomo',670,'!28-无相灵','~','~','~')
  await commands('map','zone:0','travel:0',1450,'log','journal:1')
  const duel=await panel.locator('[data-do^="go:0-boss-"]').first().getAttribute('data-do')
  await commands(duel,'?fight','!29-江照三宠','fight',540,'!30-守灯师战','rivals','!31-守灯师阵容','~','run','?escape','escape')
  await page.locator('#hud '+select('settings')).waitFor()
  assert.deepEqual(errors,[])
  diary.push({gpu,chrome:browser.version(),hash:hash(file),bytes:fs.statSync(file).size,errors,...info,export:true,import:true,firstBattle:true,resume:true,gateLocked:true,gateOpened:true,dex:64,ranks:true,keepers:true,commands:trail.length})
  console.log('PASS',gpu)
 }catch(e){console.log(trail.slice(-10),(await panel.innerText()).slice(-280));await shot('error');throw e}
 finally{await browser.close();fs.writeFileSync('qa/reports/standalone.json',JSON.stringify(diary,null,2))}
}
