from pathlib import Path
import json, hashlib, re
d=Path(__file__).resolve().parent
out=d.parent/'reports'
root=d.parent.parent
def read(n):
    return json.loads((d/(n+'.json')).read_text('utf8'))
data={k:read(k) for k in ['offline','canvas','webgl','visibility','inputs','listen-test']}
o,v,i,l=[data[k] for k in ['offline','visibility','inputs','listen-test']]
a,b=[data[k]['runtime'] for k in ['canvas','webgl']]
m=o['mechanics']
for n,k in [('game','play.js'),('css','ui.css'),('media','media.js')]:
    assert v[n]==hashlib.sha256((root/'game/lib'/k).read_bytes()).hexdigest()[:16],k
for k,q in data.items():
    assert q.get('game',v['game'])==v['game'],k
    assert not q.get('errors'),k
for q in [a,b]:
    assert len(q['casts'])==24 and not q['errors'] and not q['skipped'] and not q['noAttack'] and not q['noWindup']
for q in v['results']:
    assert q['count']==31
assert len(v['results'])==68 and not i['findings'] and len(i['tests'])==15
assert l['tests']==[91]*3 and not any(q[1] for q in l['mobile'])
def timing(c,field):
    t=c['measurements'][field]
    return ' / '.join(f'{x:.2f}' for x in t)
def tr(c):
    return '| '+' | '.join([c['mode'],*[timing(c,x) for x in ['hitOffset','renderOffset','soundOffset']]])+' |'
def count(rows,n,trial=False):
    return next(q['max'] for q in rows if q['id']==n and q['trial']==trial)
def comparison(n,trial=False):
    old=read('visibility-2-before')['results']
    return str(count(old,n,trial))+'% → '+str(count(v['results'],n,trial))+'%'
s,f=[o['audio'][k] for k in ['standard','fast']]
best=o['motion']['nearest'][0]
worst=v['results'][0]
body=f"""# 百怪夜渡 · 战斗招式与声画审查

## 玩家可直接体验

[打开独立试听页《百声谱》](../sound-audit/百怪夜渡·百声谱.html)　[桌面预览](../sound-audit/preview.jpg)　[窄屏预览](../sound-audit/mobile.jpg)

试听页收录 64 个专属招式、27 个共用招式。点选招式或成对比较，右键停止。先听鲛人的「泪成珠」和河伯的「漩涡印」，再比较频谱最近的「驰风」「游圃」。页面使用原游戏的合成音源，单独播放时没有战斗混响和左右声像。常速、快进、慢放共 273 段均成功启动且头像可解码，试听页在 360 至 1440 像素间抽查的 11 个宽度均未横向溢出。

## 战斗与成长

- {m['species']} 种宠物各有 13 个可试演招式。每只宠物内部两两比较，共 {o['motion']['pairs']:,} 对，每对按施法进度采 {o['motion']['samples']} 个位置。把位移与半径 100 像素处的旋转距离合并后，最接近的一对是{best['name']}「{best['a']}」和「{best['b']}」，均方根差 {best['px']:.2f} 像素，全部比较的中位数为 {o['motion']['median']:.2f} 像素。该指标只量化运动轨迹。部分技能共用预备与发力图帧，另有节奏、路径和特效差异。
- {o['rare']['count']} 项重点专属技采样了各 15 个时刻。场景指令序列有 {o['rare']['distinct']} 种，覆盖稀有宠物与各地压轴伙伴。对同一动作阶段连续采样，相邻 1/500 周期的最大动作进度差为 {o['maxPoseJump']:.5f}。
- 无相宠物为{'、'.join(m['neutralPets'])}。32 级同级对阵共检查 {m['damageCases']:,} 种直伤组合，其中 {m['neutralDamageCases']:,} 组涉及无相，元素倍率都为 1，换为无属性招式时伤害不变。特性、护盾、等级与状态仍可影响伤害。
- 离线鼠标交互 15 项通过。太虚鲸在未结契时预览一星、二星、三星、初遇、三星，逐次验证了相应动作贴图。切慢放、换招与退出均未改变队伍、拥有数、物品或见闻。初遇讙试演三星后实际星级仍为零。反复切换、右键打断、关闭背景乐、标题静音后续档、关闭总音量、鼓谱中断、连点防重结算均正常。
- 灯花鬼测试中，全挡只显示盾 −73，破盾显示盾 −3 和气血 −70。安魂后显示的 45% 与计算一致。测试为预设关卡与护盾值，数值仅用于核对该回合。

## 画面可读性

以 1440 × 810 的游戏画面为准，按三分之一分辨率取样。检查透明度至少为 160/255 的主体像素与双方资料、意图、回合、先手及指令区矩形的交集。63 个敌方初遇形态和 5 个照影对手的专属技，每项取 31 帧，共 2,108 帧。修正后最高重叠为 {worst['max']}%。本项未覆盖其他招式、浮字和粒子，也未检测舞台外裁切。

| 对手 | 峰值重叠率 | 对照图 |
|---|---|---|
| 鲲鹏照影 | {comparison(60,True)} | [修前](../sound-audit/visibility/trial-60-before.jpg) / [修后](../sound-audit/visibility/trial-60.jpg) |
| 凤凰 | {comparison(49)} | [修前](../sound-audit/visibility/enemy-49-before.jpg) / [修后](../sound-audit/visibility/enemy-49.jpg) |
| 毕方 | {comparison(15)} | [修后](../sound-audit/visibility/enemy-15.jpg) |

[修前遮挡记录](../sound-audit/visibility-2-before.json)

## 音效差异与时序

{m['skills']} 个招式按 24 kHz 合成，各取 50 个时间窗和 32 个对数频带。常速、快进各比 {s['pairs']:,} 对。余弦相似度最高分别为 {s['max']}、{f['max']}，均为「{s['closest'][0]['a']}」与「{s['closest'][0]['b']}」。未发现相同频谱。该测量无法判定玩家能否闭眼分辨全部音效。

两种渲染模式各用鼠标操作 12 个预设战斗回合，涵盖双方 24 次施法，含常速、快进、标准和轻量画质。均记录到蓄力、发力、命中、音源调度，无重复结算，核对了伤害和回复飘字。下表按最小值、中间采样值、最大值列出偏差，单位为毫秒。前两列相对技能计划命中时刻，末列相对技能开始时刻。

| 渲染模式 | 界面结算 | 命中后首帧绘制 | 调用音源启动 |
|---|---|---|---|
{tr(a)}
{tr(b)}

测试使用 Windows 上的离线无头 Chrome {i['browser']}。WebGL 测试允许 SwiftShader 软件渲染，绘制延时受机器负载影响。浏览器报告输出延迟约 {a['measurements']['baseLatency'][1]:g} 毫秒。测试在静音浏览器内采样音源，未做实体耳机、音箱试听及跨设备帧率验证。

## 复核材料

本次使用开发版。SHA-256 前 16 位分别为程序 `{v['game']}`、媒体 `{v['media']}`、样式 `{v['css']}`、编舞 `{o['src']['choreography']}`。

[逐项记录](sound-audit.json) · [声画与无相测试](../sound-audit.mjs) · [交互脚本](../sound-audit/inputs.mjs) · [遮挡脚本](../sound-audit/visibility.mjs) · [试听页生成脚本](../sound-audit/listen.mjs) · [试听页复测脚本](../sound-audit/listen-test.mjs) · [报告生成脚本](../sound-audit/report.py)

在已构建游戏开发版的工程根目录依次运行下列命令。测试使用独立浏览器环境，不读取玩家存档。

```powershell
node qa/sound-audit.mjs --static
node qa/sound-audit.mjs --time
node qa/sound-audit.mjs --time --gpu
node qa/sound-audit/inputs.mjs
node qa/sound-audit/visibility.mjs
node qa/sound-audit/listen.mjs
node qa/sound-audit/listen-test.mjs
python qa/sound-audit/report.py
```
"""
(out/'sound-audit.json').write_text(json.dumps(data,ensure_ascii=False,indent=2),encoding='utf8')
for link in re.findall(r'\]\(([^)]+)\)',body):
    assert (out/link).is_file(),link
(out/'skill-audit.md').write_text(body,encoding='utf8')
print(v['game'],len(i['tests']),l['count'],worst['max'],tr(a),tr(b))
