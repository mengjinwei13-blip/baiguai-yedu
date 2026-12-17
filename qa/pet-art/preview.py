"""Build a mouse-driven art review viewer from the exact client manifest."""
import subprocess,json
from pathlib import Path
qa=Path(__file__).resolve().parent
root=qa.parent.parent
dex=json.loads((root/'art/dex.json').read_text('utf8'))
script="""import {motionKeys} from './src/forms.js';
console.log(JSON.stringify(Array.from({length:64},(_,i)=>Array.from({length:4},(_,r)=>motionKeys(i,r)))));
"""
groups=json.loads(subprocess.check_output(['node','--input-type=module','-e',script],cwd=root))
data=[dict(name=sp['name'],skill=sp['sig'],lore=sp['lore'],art=group) for sp,group in zip(dex,groups)]
html=(qa/'preview.template').read_text('utf-8-sig').replace('/*PET_DATA*/',json.dumps(data,ensure_ascii=False,separators=(',',':')))
(qa/'灵兽形态与动作.html').write_text(html,encoding='utf-8')

