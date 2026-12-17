import {chromium} from 'playwright-core'
import {pathToFileURL} from 'node:url'
import fs from 'node:fs'
import path from 'node:path'
export const gameURL=(file='game/index.html')=>pathToFileURL(path.resolve(file)).href
export const select=(act,scope='')=>(scope?scope+' ':'')+'[data-do="'+act+'"]'
export const chromePath=process.env.CHROME||'C:/Program Files/Google/Chrome/Application/chrome.exe'
export async function launch({gpu=false,folder='qa/shots',width=1440,height=810,file,release=false,verbose=false}={}){
 let browser=await chromium.launch({executablePath:chromePath,headless:true,args:[gpu?'--enable-unsafe-swiftshader':'--disable-webgl','--no-first-run','--mute-audio']})
 let context=await browser.newContext({viewport:{width,height},locale:'zh-CN',offline:true})
 const errors=[]
 const page=await context.newPage()
 page.on('console',msg=>{if(['warning','error'].includes(msg.type())||verbose)console.log(msg.type(),msg.text().slice(0,310))})
 page.on('pageerror',e=>{console.error(e);errors.push(String(e))})
 page.setDefaultTimeout(6650)
 await page.goto(gameURL(file||(release?'发行版/百怪夜渡.html':'game/index.html')))
 await page.waitForSelector('#boot',{state:'detached',timeout:25000})
 fs.mkdirSync(folder,{recursive:true})
 const wait=ms=>page.waitForTimeout(ms)
 const shot=async (n,delay=260)=>{
   await page.mouse.move(22,10)
   await wait(delay)
   await page.screenshot({path:folder+'/'+n+'.jpg',type:'jpeg',quality:94,timeout:10000})
 }
 const click=async(a,scope='',button='left')=>{
  const target=page.locator(select(a,scope)).last()
  await target.waitFor({state:'visible'})
  const b=await target.boundingBox()
  if(!b)throw Error('Missing '+a)
  await page.mouse.click(b.x+b.width/2,b.y+b.height/2,{button})
 }
 const right=async()=>page.mouse.click(width*.68,41,{button:'right'})
 return {browser,context,page,click,right,wait,shot,errors}
}

