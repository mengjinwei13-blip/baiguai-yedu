"""Run from the project root with python qa/pet-art/check.py.

Validate the exact lists requested by the client against the actual wire files.
No writes to the game directory. Requires node plus the art Python dependencies.
"""
from pathlib import Path
from collections import Counter
from hashlib import sha256
import subprocess, json, re, io
from PIL import Image,ImageDraw,ImageFont

qa = Path(__file__).resolve().parent
root = qa.parent.parent
src = root/'game/images'
dex = json.loads((root/'art/dex.json').read_text(encoding='utf8'))
query="""
import {motionKeys, motionKey, formKey} from './src/forms.js';
const entries=[];
for(let i=0;i<64;i++){
 for(let s=0;s<4;s++){
  let a=motionKeys(i,s), b=motionKeys(i,s,'battle'), w=motionKeys(i,s,'walk');
  const f=formKey(i,s);
  if(f!==a[0]||w[0]!==f||b[0]!==f||new Set([...b,...w]).size!==a.length)throw Error(f);
  if(motionKey(i,s,'walk',0)!==motionKey(i,s,'walk',1))throw Error(f+' loop');
  if(motionKey(i,s,'attack',1)!==a[a.length-1])throw Error(f+' attack');
  for(let key of ['walk','windup','attack'])for(let p=-8;p<=105;p++)
    if(!(key==='walk'?w:b).includes(motionKey(i,s,key,p/100)))throw Error(key+' '+f);
  entries.push({i,s,a});
 }
}
console.log(JSON.stringify(entries))
"""
groups=json.loads(subprocess.check_output(['node','--input-type=module','-e',query],cwd=root))
assert [d['id'] for d in dex] == list(range(64))
required=[key for g in groups for key in g['a']]
assert len(set(required))==len(required)
counter=Counter()
errors=[];crop=[];shas={};bounds=[];sizes={}
for g in groups:
    base=None
    for key in g['a']:
        kind='still' if not key.startswith('mot') else {'w':'walk','p':'windup','a':'attack'}[key[-2]]
        p=src/(key+'.webp')
        if not p.is_file():
            errors.append('missing '+key); continue
        buf=p.read_bytes()
        sizes[key]=len(buf)
        sha=sha256(buf).hexdigest()
        if sha in shas:errors.append('repeat '+key+' '+shas[sha])
        shas[sha]=key
        counter[kind]+=1
        im=Image.open(io.BytesIO(buf))
        im.load()
        if im.mode!='RGBA':
            errors.append('bad-alpha '+key);continue
        w,h=im.size
        dim={'walk':176,'still':476,'windup':320,'attack':320}[kind]
        if max(w,h)!=dim:errors.append('wrong-scale '+key)
        if base is None:base=(w,h)
        if max(abs(w-base[0]*dim/476),abs(h-base[1]*dim/476))>.99:errors.append('frame-drift '+key)
        alpha=im.getchannel('A')
        box=alpha.point([0]*128+[255]*128).getbbox()
        if not box:errors.append('empty '+key);continue
        pads=[box[0],box[1],w-box[2],h-box[3]]
        if min(pads)==0:crop.append([key,pads])
        if kind=='still':
            scale=max(box[2]-box[0],box[3]-box[1])/dim
            bounds.append((round(scale,3),key))
            if scale<.55:errors.append('tiny '+key)
extra=[p.stem for p in src.glob('mot*.webp') if re.fullmatch('mot[0-9]+s[0-3][wpa][0-9]+',p.stem) and p.stem not in sizes]
report={'species':len(dex),'forms':len(groups),'frames':dict(counter),'files':len(sizes),'bytes':sum(sizes.values()),'MiB':round(sum(sizes.values())/1048576,3),'unique_files':len(shas),'smallest_poses':sorted(bounds)[:8],'edge_pixels':crop[:12],'edge_count':len(crop),'extra_frames':extra,'errors':errors}
(qa/'audit.json').write_text(json.dumps(report,ensure_ascii=False,indent=2),encoding='utf8')
print(json.dumps(report,ensure_ascii=False))
if errors or extra:raise SystemExit(1)

def montage():
    """Human-readable contact sheet of the shipped vector poses."""
    def font(size,bold=False):return ImageFont.truetype('C:/Windows/Fonts/msyh'+('bd' if bold else '')+'.ttc',size)
    for s,title in ((0,'初遇'),(3,'三星')):
        cell=230;pad=41;top=113
        image=Image.new('RGB',(cell*8+2*pad,top+cell*8+pad),'#0b1d2b')
        draw=ImageDraw.Draw(image)
        draw.text((pad+5,27),'百怪夜渡    /    '+title,fill='#ffe8ab',font=font(40,True))
        draw.text((image.width-pad,47),'六十四灵图鉴    ·    形态对照',fill='#a1d4c5',font=font(24),anchor='rt')
        for i in range(64):
            data=groups[i*4+s]
            x=pad+i%8*cell;y=top+i//8*cell
            draw.rounded_rectangle((x+3,y+3,x+cell-3,y+cell-3),14,fill='#153045' if (i+i//8)%2 else '#172e3f')
            im=Image.open(src/(data['a'][0]+'.webp')).convert('RGBA')
            im.thumbnail((cell-17,cell-52),Image.Resampling.LANCZOS)
            image.paste(im,(x+(cell-im.width)//2,y+10+(cell-49-im.height)//2),im)
            draw.text((x+cell//2,y+cell-31),f"{i:02}  "+dex[i]['name'],anchor='mm',font=font(21,True),fill='#ffe2a2' if i<51 else '#a2f1db')
        image.save(qa/('rank-'+str(s)+'.jpg'),quality=94,subsampling=0)
montage()

