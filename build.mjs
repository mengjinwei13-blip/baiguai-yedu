import {build} from 'esbuild'
import * as fs from 'node:fs'
import {execFileSync} from 'node:child_process'
import path from 'node:path'
import {createHash} from 'node:crypto'
const dist=process.argv.includes('--release'), dir='game/lib/', prod='发行版'
const read=f=>fs.readFileSync(f,'utf8'),write=(f,s)=>fs.writeFileSync(f,s)
const b64=f=>fs.readFileSync(f).toString('base64')
fs.mkdirSync(dir,{recursive:true})
const names=fs.readdirSync('game/images').filter(f=>f.endsWith('.webp')).sort()
const times=names.map(n=>n+fs.statSync('game/images/'+n).mtimeMs)
const hash=createHash('sha256').update(times.join()).digest('hex')
if(!fs.existsSync(dir+'media.js')||!fs.existsSync(dir+'sum')||read(dir+'sum')!==hash){
 const sprites=Object.fromEntries(names.map(f=>[f.slice(0,-5),b64('game/images/'+f)]))
 write(dir+'media.js','window.paintings='+JSON.stringify(sprites)+';')
 write(dir+'sum',hash)
}
const py=process.env.PYTHON_FOR_ART||path.resolve(process.platform==='win32'?'.venv/Scripts/python.exe':'.venv/bin/python')
if(!process.argv.includes('--fast')&&(fs.existsSync(py)||process.env.PYTHON_FOR_ART))execFileSync(py,['art/font.py'])
const fonts=['ma','zhi'].map(k=>'@font-face{font-family:'+k+';src:url(data:font/woff2;base64,'+b64('game/fonts/'+k+'.woff2')+') format("woff2");font-display:swap}').join('\n')
const css=fonts+'\n'+fs.readdirSync('src').filter(f=>f.endsWith('.css')).sort().map(f=>read('src/'+f)).join('\n')
write(dir+'ui.css',css)
const compile=debug=>build({write:false,entryPoints:['src/main.js'],bundle:true,target:'chrome105',format:'iife',legalComments:'none',minify:true,outfile:dir+'play.js',define:{__QA__:debug?'true':'false'}}).then(v=>v.outputFiles[0].text)
write(dir+'play.js',await compile(true))
const base=read('src/index.html')
write('game/index.html',base.replace('<!--STYLES-->','<link rel="stylesheet" href="lib/ui.css">').replace('<!--SCRIPTS-->','<script src="lib/media.js"></script><script src="lib/play.js"></script>'))
if(dist){
 fs.mkdirSync(prod+'/授权说明',{recursive:true})
 const scripts=[read(dir+'media.js'),await compile(false)].map(js=>'<script>'+js.replace(/<\/script/gi,'<\\/script')+'</script>').join('\n')
 write(prod+'/百怪夜渡.html',base.replace('<!--STYLES-->',()=>'<style>'+css+'</style>').replace('<!--SCRIPTS-->',()=>scripts))
 fs.copyFileSync('node_modules/three/LICENSE',prod+'/授权说明/Three.js-LICENSE.txt')
 for(const f of fs.readdirSync('game/fonts').filter(f=>f.endsWith('.txt')))fs.copyFileSync('game/fonts/'+f,prod+'/授权说明/'+f)
 if(fs.existsSync('docs/玩法说明.txt'))fs.copyFileSync('docs/玩法说明.txt',prod+'/玩法说明.txt')
}
console.log('百怪夜渡',names.length+' 张图像资源',dist?'已打包单文件':'已编译')

