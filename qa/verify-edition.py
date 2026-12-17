"""Verify the local tested game and assemble a manifest for the matching source package."""
from pathlib import Path
from zipfile import ZipFile
from hashlib import sha256
import json
root=Path(__file__).resolve().parent.parent
qa=root/'qa'
reports=qa/'reports'
def load(p):return json.loads(p.read_text('utf-8-sig'))
def digest(p):return sha256(p.read_bytes()).hexdigest()
def read(k):return load(reports/(k+'.json'))
prod=root/'发行版'
single=prod/'百怪夜渡.html'
arc=root/'百怪夜渡-归灯卷-离线版.zip'
html=digest(single)
media=digest(root/'game/lib/media.js')
runtime=digest(root/'game/lib/play.js')
stylesheet=digest(root/'game/lib/ui.css')
assert digest(root/'百怪夜渡-离线游戏.zip')==digest(arc)
with ZipFile(arc) as z:
    assert z.testzip() is None and len(z.namelist())==5
    for entry in z.namelist():
        assert sha256(z.read(entry)).hexdigest()==digest(prod/entry)==digest(qa/'验包'/entry)
assert len(list((root/'game/images').glob('*.webp')))==3751
assert digest(qa/'独立文件'/'夜渡 离线验证.html')==html
assert (root/'docs/玩法说明.txt').read_bytes()==(prod/'玩法说明.txt').read_bytes()
offline=read('standalone')
assert sorted(q['gpu'] for q in offline)==[False,True]
for item in offline:
    assert item['hash']==html and not item['errors'] and not item['debug'] and not item['urls'] and not item['online']
    assert all(item[k] for k in ('firstBattle','gateLocked','gateOpened','resume','ranks','keepers','import','export'))
    assert item['dex']==64
tour=load(qa/'tour/trace.json')
end=load(qa/'tour/complete.json')
assert tour['progress'][-1]['tag']=='complete' and not tour['errors']
assert all(end['pets']) and len(end['pets'])==64 and end['watched'] and all(end['clear']) and all(end['lantern'])
assert all(n==2 for n in end['quests']) and all(end['wish'])
assert tour['assets'][0]==media[:12] and tour['assets'][2]==stylesheet[:12]
seals=read('five-seals')
assert not seals['errors'] and seals['progress']==digest(qa/'tour/complete.json') and seals['release']==html
assert seals['afterReload']['coat']==4 and all(seals['afterReload']['marks'])
post=read('postgame')
assert post['imported']==64 and not post['errors']
quest=read('journey')
assert not quest['failures'] and not quest['errors'] and len(quest['tests'])==23 and quest['lessons']==37
checks=load(qa/'interaction/findings.json')
assert not checks['errors'] and not checks['failures'] and len(checks['log'])==18
assert not load(qa/'interaction/schema-result.json')
assert not load(qa/'pet-art/audit.json')['errors']
skills=read('skills')['summary']
assert skills['files']==skills['expected']==3224 and skills['skills']==skills['motion']==skills['effects']==91
assert not skills['missing'] and not skills['dupes']
sound=read('sound-audit')
assert sound['offline']['game']==runtime[:16]
assert sound['offline']['mechanics']['neutralDamageCases']==3375
assert all(x['count']==31 and not x['max'] for x in sound['visibility']['results']) and len(sound['visibility']['results'])==68
for mode in ['webgl','canvas']:
    x=sound[mode]['runtime']
    assert len(x['casts'])==24 and not x['noAttack'] and not x['noWindup'] and not x['errors']
    demo=read('rehearsal-'+mode)
    assert demo['names']==91 and not demo['errors']
    stress=read('stress-'+mode)
    assert stress['game']==runtime[:16] and not stress['errors'] and stress['samples'][-1]['pinned']==0
video=root/'实机截图/百怪夜渡-招式与无相.mp4'
reel=read('showreel')
assert digest(video)==reel['hash'] and reel['assets']['media.js']==media
assert len(reel['clips'])==12 and float(reel['streams'][0]['duration'])==float(reel['streams'][1]['duration'])
manifest={
 'offline':{'sha256':digest(arc),'bytes':arc.stat().st_size},
 'files':{str(p.relative_to(prod)):digest(p) for p in prod.rglob('*') if p.is_file()},
 'program':runtime,'media':media,'css':stylesheet,'tourAssets':tour['assets'],
 'tourSave':seals['progress'],'reel':reel['hash'],'verifiedReportHashes':{
    p.name:digest(p) for p in sorted(reports.glob('*.json')) if p.name!='edition.json'}}
(reports/'edition.json').write_text(json.dumps(manifest,indent=2,ensure_ascii=False),'utf8')
print('PASS',html,digest(arc),len(manifest['verifiedReportHashes']))

