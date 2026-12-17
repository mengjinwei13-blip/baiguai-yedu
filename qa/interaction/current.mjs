import {build} from 'esbuild'
import fs from 'node:fs/promises'
export async function latest(file=process.env.TEST_GAME||'game/index.html'){
 if(!process.argv.includes('--latest'))return file
 const base=await fs.readFile('game/index.html','utf8'),entry='qa/interaction/current.html'
 const {outputFiles:[compiled]}=await build({entryPoints:['src/main.js'],bundle:true,target:'chrome105',format:'iife',legalComments:'none',minify:true,write:false,define:{__QA__:'true'}})
 await fs.writeFile(entry,base.replace('href="lib/','href="../../game/lib/').replace('src="lib/media','src="../../game/lib/media').replace('<script src="lib/play.js"></script>',()=>'<script>'+compiled.text.replace(/<\/script/gi,'<\\/script')+'</script>'))
 return entry
}
