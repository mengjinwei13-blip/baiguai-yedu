"""Assemble unmodified game screenshot contact sheets for the QA report."""
from pathlib import Path
import hashlib
import json
import sys
from PIL import Image, ImageDraw, ImageFont

def version(name):
    return hashlib.sha256((Path('game/lib')/name).read_bytes()).hexdigest()[:12]

folder=Path(sys.argv[1]) if len(sys.argv)>1 else Path('qa/visualReview')/('inspect-'+version('play.js')+'-'+version('ui.css'))
scope,walk,sites=[json.loads((folder/(stem+'.json')).read_text('utf8')) for stem in ('scope','approach','landmarks')]
assert scope['hashes']==walk['hashes']==sites['hashes'], 'Build changed between checks'
assert all(not r.get('failure') and not r.get('errors') for r in (scope,walk,sites))
assert len(scope['tasks'])==10 and all(not r['errors'] for r in scope['layout'])
assert not sites['blocked'] and not walk['near']

def font(size):
    for f in [r'C:\Windows\Fonts\msyh.ttc',r'C:\Windows\Fonts\simhei.ttf','/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc']:
        if Path(f).is_file():
            return ImageFont.truetype(f,size)
    return ImageFont.load_default(size=size)

def sheet(file,title,entries,w=740):
    count=len(entries)
    cols=2
    h=w*9//16
    gap=16
    bg='#0c232d'
    frame=Image.new('RGB',(w*cols+3*gap,72+((count+1)//2)*(h+50)),bg)
    draw=ImageDraw.Draw(frame)
    draw.text((gap,12),title,font=font(28),fill='#edcca0')
    draw.text((frame.width-gap,21),'百怪夜渡   /   '+scope['hashes']['play.js'],font=font(17),fill='#9dd1c4',anchor='rt')
    for i,(stem,caption) in enumerate(entries):
        with Image.open(folder/(stem+'.jpg')) as src:
            x,y=gap+i%2*(w+gap),63+i//2*(h+50)
            frame.paste(src.resize((w,h),Image.Resampling.LANCZOS),(x,y))
        draw.text((x+3,y+h+7),caption,font=font(19),fill='#dfe3ca')
    frame.save(folder/(file+'.jpg'),quality=91,subsampling=0,optimize=True)
    print(file,frame.size)

tasks=['蚌珠压芯','青鸟送信','抢救烽册','文鳐引渡','沙海辨铃','夔牛合鼓','剪影合身','寒桂煎药','炉中分火','白泽题灯']
sheet('errands','十境委托 · 初见',[
  ('task'+str(r['z']),f"{r['z']+1:02d}    {r['name']}    /    {tasks[r['z']]}") for r in scope['tasks']])
sheet('solved','十境委托 · 解开后的小结与交付',[
  ('completed'+str(r['z']),f"{r['z']+1:02d}    {tasks[r['z']]}    /    本次解法 {len(r['steps'])} 步") for r in scope['tasks']],660)
sheet('cast','妖灵 · 四阶外形与无相招式',[
  ('star','鲛人    /    珠冠与鱼尾'),('river','河伯    /    官帽与舟桨'),
  ('filtered','无相    /    图鉴筛选'),('crown','太虚鲸    /    四阶形态'),
  ('listen','空桑客    /    空桑回响慢放'),('long-spell','空桑客    /    万灵归一试演')])
sheet('menus','手册、养成与战斗',[
  ('guide','初见手册    /    五行与灵力图标'),('reading','百怪录    /    空桑客'),
  ('change-kit','配招    /    道具与技能说明'),('companion','队伍    /    更换首发'),
  ('status','战斗    /    护盾和四个状态'),('swap','战斗    /    换宠')])
sheet('visits','主路与秘境 · 寻踪停步',[
  ('visit-'+r['id'],label) for r,label in zip(sites['controls'],['落灯渡    /    对话','落灯渡    /    渡船','听风径    /    许愿','芦花洲    /    静修','残垣宫    /    东月门','云中阙    /    守灯师','落灯渡    /    拾取莲灯印记后','赤熔渊    /    打开宝匣后'])])
sheet('routes','走近巡游妖灵 · 遭遇窗口关闭后',[
  ('approach-'+r['id']+'-'+str(r['side']),{1:('沉灯栈' if r['inside'] else '落灯渡')+' · 蚌精',4:'沉灯栈 · 鲛人',7:'回声林 · 迷谷',6:'听风径 · 山魈'}.get(r['mon'],r['id'])+'   /   '+('由东向西' if r['side'] else '由西向东')) for r in walk['controls']]+[('found','秘境    /    心愿回响')])

