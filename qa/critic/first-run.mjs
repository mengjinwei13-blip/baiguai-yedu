// Inspect only screen-visible state in an isolated offline browser session. Use left and right mouse buttons throughout.
import {launch,select} from '../browser.mjs'
import fs from 'node:fs'
import readline from 'node:readline'
import {createHash} from 'node:crypto'
const rev=createHash('sha256').update(fs.readFileSync('game/lib/play.js')).digest('hex').slice(0,16)
const folder='qa/critic/'+(process.env.RUN||rev)
const {browser,page,context,click,shot,right,wait,errors}=await launch({folder,width:1280,height:720})
const trail={rev,browser:browser.version(),screen:[1280,720],steps:[],errors}
const out=()=>fs.writeFileSync(folder+'/first-run.json',JSON.stringify(trail,null,2))
const active=async()=>await page.locator('#panel.show').count()?'#panel':'#hud'
const inspect=async()=>page.evaluate(()=>{
 const panel=document.querySelector('#panel.show')||document.querySelector('#hud')
 const actions=[...panel.querySelectorAll('button[data-do]')].filter(b=>b.getBoundingClientRect().height>0).map(q=>(q.disabled?'·':'')+q.dataset.do)
 const text=panel.innerText.replace(/\s+/g,' ')
 const cue=document.querySelector('.quest')?.innerText
 const pop=document.querySelector('#notice.active')?.innerText
 return {text,cue,pop,actions}
})
const show=async()=>{const s=await inspect();console.log(s.text,s.cue,s.pop,s.actions.join(' '))}
const execute=async token=>{
 let start=Date.now()
 if(token==='~')await right()
 else if(token==='?')return show()
 else if(token==='*')return console.log(await page.locator('#labels').innerText(),await page.locator('#labels button').evaluateAll(els=>els.filter(b=>b.getBoundingClientRect().width>0).map(b=>b.dataset.do+' '+b.innerText)))
 else if(token.startsWith('!'))await shot(token.slice(1))
 else if(token.startsWith('.'))await wait(+token.slice(1))
 else if(token.startsWith('@'))await page.locator(select(token.slice(1))+':enabled').last().waitFor({state:'visible',timeout:25000})
 else if(token.startsWith('xy')){let [x,y]=token.slice(2).split(',').map(Number);await page.mouse.click(x,y)}
 else if(token==='reload'){await page.reload();await page.waitForSelector('#boot',{state:'detached',timeout:25000})}
 else if(token.startsWith('/')){const el=page.locator((await active())+' '+select(token.slice(1))).last(); await el.hover();console.log(await page.locator('#hover').innerText())}
 else if(token.startsWith('go:'))await click(token,'#labels')
 else await click(token,await active())
 await wait(100)
 trail.steps.push({action:token,ms:Date.now()-start,view:await inspect()});out()
}
const run=async str=>{for(const token of str.trim().split(/\s+/).filter(Boolean))await execute(token)}
console.log('started',folder)
try{
 if(process.argv[2])await run(process.argv[2])
 if(!process.argv.includes('--exit')){
 const cli=readline.createInterface({input:process.stdin,output:process.stdout,terminal:false})
 for await(const line of cli){if(line.trim()==='quit')break;try{await run(line);await show()}catch(e){console.log(e.message);await show()}}
 }
}finally{out();process.stdin.pause();await browser.close()}

