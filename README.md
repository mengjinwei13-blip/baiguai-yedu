# 百怪夜渡 · 归灯卷

灯铺阿婆在水底听见了孩子的声音。抓鬼师沈灯带着能模仿百声的讙，从落灯渡出发，沿河去找守灯师江照。十盏灯魂散落在十境，还有一个声音，连讙也没能学会。

一款中国志怪题材的单人离线回合制 RPG。探索十境和十处秘境，结契 64 种妖灵，带三位伙伴挑战守灯师。全程只用鼠标左右键。

**[下载 v0.1.0 离线试玩包](https://github.com/mengjinwei13-blip/baiguai-yedu/releases/download/v0.1.0/baiguai-yedu-v0.1.0-offline.zip)** · [版本说明与校验值](https://github.com/mengjinwei13-blip/baiguai-yedu/releases/tag/v0.1.0) · [玩法说明](docs/玩法说明.txt) · [报告问题](https://github.com/mengjinwei13-blip/baiguai-yedu/issues)

![落灯渡、回合战斗、不夜坊、霜华岭、十境舆图和秘境实机画面](实机截图/游戏实机总览.jpg)

## 开始试玩

1. 解压离线包到固定目录，用桌面 Chrome 或 Edge 打开 **百怪夜渡.html**。建议窗口至少 1280 × 720。游玩无需安装开发工具。
2. 点击「启程」，任选空白灯簿。左键移动和互动，右键停步、查看目标或返回。跟随左上角的「引」去找灯铺阿婆。
3. 到「百怪录」选择妖灵，进入演武台。未结契也可预览四阶造型、试演招式和慢放。游戏有 91 种具名招式，五行之外还有中立属性「无相」。

**存档保存在本机浏览器。** 换设备、改路径或更新前先从设置导出灯簿。需要迁移时，在标题页进入「读取存档 → 导入灯簿」。反馈问题时，请提供版本号、浏览器、遇到问题的地图和复现步骤，避免公开个人存档。

## 开源范围

程序代码按 [MIT](LICENSE) 开源。原创角色、美术、剧情、音乐、音效等保留权利，可随本项目在本地构建、试玩和测试。使用代码开发其他游戏时，请替换原创素材或另行取得授权。详见 [代码与素材使用说明](ASSETS.md)。

An offline, mouse-driven RPG inspired by Chinese folklore. The game is in Simplified Chinese. Code is MIT licensed. Original creative assets are reserved. See [usage terms](ASSETS.md).

## 图鉴与测试记录

- [十境寻妖图谱，含剧透](docs/十境寻妖图谱.jpg)
- [初遇图鉴](qa/pet-art/rank-0.jpg)　[三星图鉴](qa/pet-art/rank-3.jpg)　[四阶外形与原画动作对照](qa/pet-art/灵兽形态与动作.html)　[百声谱](qa/sound-audit/百怪夜渡·百声谱.html)
- [发行验收与复测范围](qa/reports/发行验收.md)　[战斗数值](qa/reports/balance.md)　[首周目模拟](qa/reports/campaign.md)　[战斗声画](qa/reports/skill-audit.md)
- [主线、委托与旧档](qa/reports/journey.md)　[新手试玩](qa/reports/critic.md)　[交互与存档](qa/reports/interaction.md)　[画面与落点](qa/reports/visual-review.md)

## 构建

工程含可直接使用的图像和字体。构建游戏只需 Node.js 与 npm。本次在 Windows、Node.js 24 测试，依赖版本由 package-lock.json 锁定。已下载源码时可跳过前两行。

~~~powershell
git clone https://github.com/mengjinwei13-blip/baiguai-yedu.git
cd baiguai-yedu
npm ci --no-fund --no-audit
npm run build
npm run check
npm run release
~~~

开发入口是 `game/index.html`。发行入口是 `发行版/百怪夜渡.html`。正式文件内嵌资源和程序，关闭开发测试接口。若设置了美术环境变量 PYTHON_FOR_ART 或已创建 .venv，构建可能重新生成字体。使用下列命令可保留仓库里的字体，并用 Python 3 标准库在 `qa/github/v0.1.0/` 生成带许可说明的试玩 ZIP 和 SHA-256 校验文件。

~~~powershell
node build.mjs --fast --release
python -X utf8 qa/pack.py --github
~~~

不带参数的 qa/pack.py 用于复测，会生成两份同内容的本地包并验证解压结果。验收报告中记录的是这份五文件测试包。GitHub 试玩包另附 LICENSE 和 ASSETS.md，包内游戏文件与验收版一致。仓库中的 qa/tour 记录来自自动化测试，涉及结局剧透。

## 地图、妖灵和成长

| 模块 | 作用 |
| --- | --- |
| src/lore.js、paths.js、terrain.js | 物种、属性、十境与十处秘境、巡游范围、场景物件和天气 |
| src/state.js | 队伍、掉落、寻踪、谜卷、许愿、门槛、旧档迁移与三卷存储 |
| src/chronicle.js、keepers.js | 沈灯与讙的主线、守灯师接力、主支线过场、船铃分支 |
| src/errands.js、board.js、lessons.js | 十种协作委托、渡灯棋和可回看的初见教学 |
| src/combat.js | 招式、灵力、先手、五行与无相、状态、落符、接力和成长 |
| src/stage.js、forms.js | Three.js 正交场景、二维兼容模式、四阶形态、移动和战斗帧 |
| src/choreography.js、performance.js、effects.js、vision.js | 动作关键姿态、发力节奏、命中点、轨迹、专属演出 |
| src/audio.js、voices.js | Web Audio 合成、五声乐句、技能音色、声像与分离开关 |
| src/main.js、ui.js、编号 CSS 文件 | 左右键、场景状态、战斗交互、演武台、剧情与图鉴 |
| models、art、game/images、game/fonts | 两个 Blender 工程、绘制脚本、3,751 张 WebP 和运行时字体子集 |

64 种妖灵包含初始讙、各境 40 种沿途妖灵、10 位守灯师的压轴伙伴、10 种隐世妖灵和 3 种无相妖灵。主路宽 6,912，秘境宽 4,320，基准视口 1,440 × 810。野外等级逐境从 1–3 级提高到 28–30 级。守灯师压轴从 4 级升至 31 级，通关后的五行照影为 32–36 级。

五行克制倍率为 1.45，逆向为 0.73，其余为 1。无相与所有元素双向按 1 结算。无相妖灵的借系招式也保持中立。灯祠为首次战胜当地守灯师前的守灯师战提供护盾。守灯师不可落符，击败其三只伙伴后才取得压轴伙伴。先经古烽台到芦花洲带回船铃，还可在落灯渡和平结契。

## 复测

浏览器脚本使用 Playwright Core 与独立离线配置。默认浏览器为 Windows 的桌面 Chrome。可将环境变量 CHROME 设为本机浏览器的完整可执行文件路径。脚本将更新 qa 下的对应报告。测试数据独立于用户存档。

~~~powershell
npm run balance
node qa/skills.mjs
node qa/keepers/check.mjs
node qa/terrain/check.mjs
node qa/journey-review.mjs
node qa/interaction/schema.mjs
node qa/interaction/storage.mjs
node qa/interaction/review.mjs
node qa/critic/opening-check.mjs 3
node qa/rehearsal.mjs
node qa/rehearsal.mjs --gpu
node qa/story-smoke.mjs
node qa/act-smoke.mjs --gpu
node qa/stress.mjs
node qa/stress.mjs --gpu
~~~

浏览器中的全收集测试从开发版新档开始。脚本读取游戏状态选择行动，用实际鼠标完成全流程，自然落符有随机性。默认关闭初见教学并启用加速。初见与默认速度另有专测。发行版复测使用导出的通关灯簿，先运行打包脚本。执行顺序如下。

~~~powershell
npm run tour
python -X utf8 qa/pack.py
node qa/release.mjs
node qa/postgame.mjs
node qa/five-seals.mjs
~~~

画面尺寸、可点击性、站位及音效测量请按对应报告末尾的命令复测。演示视频脚本另需 ffmpeg 与 ffprobe，使用游戏开发版的演武台逐帧输出，按游戏合成器生成双声道音频。运行 node qa/showreel.mjs 即可重新制作。录制脚本需要 qa/tour/complete.json。视频作为单独的预览交付。

## 美术再生成

常规构建不必运行这些脚本。脚本会替换对应素材，改过原画时先保留副本。美术环境为 Windows、Python 3.13、Blender 5.2。部分脚本从 Windows 字体目录读取系统字体。两套书法字体源文件在 art/fonts，授权文本随游戏提供。

~~~powershell
python -m venv .venv
$env:PYTHON_FOR_ART = (Resolve-Path .venv/Scripts/python.exe).Path
& $env:PYTHON_FOR_ART -m pip install -r requirements-art.txt
~~~

仓库包含建模脚本和运行时素材。Blender 工程与渲染母版可在独立的空白 Blender 进程中重新生成，更新器物或莲灯画面前请先执行下面两条命令。渡口器物含六件正交模型，莲灯归舟含 48 帧开合与灯火动画。

~~~powershell
blender --background --factory-startup --python models/production.py
blender --background --factory-startup --python models/riverlight.py
~~~

按下列顺序更新角色、场景、技能图样、莲灯和字体。只重绘鲛人、河伯可使用 python art/pet_forms.py 4 51。只重绘第一境可执行 python art/wide_land.py 0。内部编号从零开始。旧画法的脚本保留为部分器物的依赖和参考，单独运行后要重新运行以下新版脚本。若更改物种表，先由 src/lore.js 更新 art/dex.json。

~~~powershell
node --input-type=module -e "import fs from 'node:fs';import {species as D} from './src/lore.js';fs.writeFileSync('art/dex.json',JSON.stringify(D))"
& $env:PYTHON_FOR_ART art/keepers.py all
& $env:PYTHON_FOR_ART art/pet_forms.py --jobs 3 --sheet skip
& $env:PYTHON_FOR_ART art/wide_land.py --jobs 2
& $env:PYTHON_FOR_ART art/cast_marks.py
& $env:PYTHON_FOR_ART art/font.py
& $env:PYTHON_FOR_ART qa/pet-art/check.py
& $env:PYTHON_FOR_ART qa/pet-art/preview.py
& $env:PYTHON_FOR_ART qa/plates.py --guide
node build.mjs --fast --release
~~~

在正式截图收集完成后，可用 qa/plates.py --screens 拼合总览。执行 python -X utf8 qa/pack.py --source 生成本地工程备份，随后运行 python -X utf8 qa/verify-source.py 可在新临时目录重建并比较全部发行文件 SHA-256。npm 缓存完整时可在后一个命令添加 --offline。工程备份会包含本机生成的美术母版，请勿将它当作公开试玩包上传。
