# 百怪夜渡 · 新手体验审查

默认夜渡难度，初见教学开启，正常战斗速度。离线 Chrome 158.0.8127.89，1280 × 720，兼容绘制模式，浏览器静音。每档从空白浏览器开始，使用鼠标点击游戏界面可见按钮，不读写游戏存档或内部状态，不固定随机数。这里记录的是自动化输入重放与画面观察，耗时不能代表真实玩家节奏，也未评估实际听感。

## 开局路径

**高优先级 · 阿婆委托原本会把新手引到逆属性首战，复测通过。** 旧版只有木系讙就直接追踪金系蚌精。照着提示用了三次留爪后，讙剩 13/63，蚌精仍有 57/79，落符率 26%。再摇铃时讙倒下，没来得及投符。败后提到灯祠，重生后目标仍指向蚌精。见[第一次接委托](../critic/opening/02-accept.jpg)、[三次留爪](../critic/opening/08-three-paws.jpg)、[败后提示](../critic/opening/10-loss-consequence.jpg)。

修订后，阿婆会解释木、金、火的相克关系，接委托先找灯花鬼。四次留爪后灯花鬼剩 6/53，安魂铃把落符率从 72% 提高到 98%，此时讙剩 15/63。结契后直接追踪蚌精，接战窗可选灯花鬼首发。三次流火后跟随提示改用留爪，蚌精剩 14/79，灯花鬼剩 19/53，首张符 63% 成功。见[接委托](../critic/retest/02-accepted.jpg)、[摇铃后](../critic/retest/08-bell.jpg)、[首发选择](../critic/retest/10-shell.jpg)、[改用留爪](../critic/retest/15-mercy.jpg)、[第二次结契](../critic/retest/17-capture.jpg)。

## 战斗信息复测

| 检查项 | 早期版本的表现 | 修改后实测 |
| --- | --- | --- |
| 首战建议 | 队伍只有木系讙时推荐水系 | 接战信息改为[先用留爪](../critic/strict/1-灯花鬼-encounter.jpg)。第四次留爪后[提示摇铃](../critic/strict/1-灯花鬼-5-act-bell.jpg)，摇铃后[明确显示 98%](../critic/strict/1-灯花鬼-6-seal.jpg)。 |
| 首捕反馈 | 先弹[编队教学](../critic/retest/09-lamp-capture.jpg)，遮住结果 | [结契成功页](../critic/strict/1-灯花鬼-success.jpg)直接展示新伙伴与编队说明，可查看图鉴、编队或继续行走。 |
| 护盾吸收 | 河伯剩 23 盾时三种攻击都显示 −0 | 蚌精剩 14 盾时，[流火预览](../critic/strict/1-蚌精-2-act-hit.jpg)为盾 −14、气血 −8，留爪仅显示盾 −11。[流火结算](../critic/strict/1-蚌精-3-act-hit.jpg)相符，蚌精由 57/79 降到 49/79。 |
| 安魂铃 | [安魂后落符率 42%](../critic/opening/35-amulet.jpg)，失手提示下次 +7%，[实际为 19%](../critic/opening/36-capture-result.jpg) | 独立新档提前摇铃，[落符率 45%](../critic/bell166/04-bell.jpg)。失手后明确提示安魂已耗、失败补正 +7 个百分点，[实际落符率 22%](../critic/bell166/05-result.jpg)。 |
| 低血量建议 | [五档记录](../critic/feedback/evidence.json)中第三档在蚌精战连续两次失手，气血只剩 11/53 仍被建议落符 | 新版[第二档](../critic/check166/evidence.json)首张 63% 失手，11/53 时明确提示[用药或换宠](../critic/check166/2-蚌精-6-pot.jpg)。用药后[气血 40/53](../critic/check166/2-蚌精-7-seal.jpg)，下一张 70% 成功。 |

编译版 166251f8c50630f7 的两档均按提示完成两次结契，第二档覆盖失手后用药的分支。另一个[独立档](../critic/bell166/first-run.json)用于提前摇铃与耗尽回春散测试。后续版本 df3f021a85d0a1c1 启用更严格的提示、护盾与结果页检查，[新档通过](../critic/strict/evidence.json)。

**耗尽回春散的特殊情况也已通过。** 单宠且回春散用完时，早期版本仍[建议用药](../critic/bell166/10-empty.jpg)。在 904b45eb778e4326 上，主动耗尽四份回春散、撤离后再接战。讙降到 9/63 时，[提示撤离后静修](../critic/empty904/02-low.jpg)。按提示撤离、点客栈静修，讙[恢复到 63/63](../critic/empty904/03-restored.jpg)且委托目标未变。见[操作记录](../critic/empty904/first-run.json)。

## 秘境、远行与养成

- 按指引交付蚌珠、进入月门、收集两件信物、选择结缘，河伯随即出现。此时队伍尚无土系，1 级火系灯花鬼由 36/53 一招降到 7/53。撤离后再接战出现[免费静修提示](../critic/retest/22-encounter.jpg)，点击可回满全队，保留秘境位置与任务。遇到这类相克风险时，建议在推荐土系之外说明当前首发受到水系克制。
- 从舆图前往[回声林](../critic/retest/25-forest.jpg)和[古烽台](../critic/retest/26-fort.jpg)再返回落灯渡，场景色调、建筑、人物和地形均易区分。任务切换到本境，回渡口可继续追踪灯谜卷。
- [灯花鬼四阶预览](../critic/retest/30-four.jpg)可见星阶逐次新增额饰、两侧灯火和火冠。花费一颗灵石后[升星结果](../critic/retest/31-star.jpg)列出气血、攻击、速度变化，能直接进入演武台。

## 重放与证据

[交互重放脚本](../critic/first-run.mjs)支持传入空格分隔的按钮指令。使用对应版本的 game/lib/play.js 可参考[旧档 ae7b1e3b3946ee7c](../critic/opening/first-run.json)和[复测档 2fc90f32038e999d](../critic/retest/first-run.json)中的逐步按钮、界面文本和等待时长，版本号取脚本 SHA-256 前 16 位。

在已构建的工程根目录运行 `node qa/critic/opening-check.mjs 5`。该[回归脚本](../critic/opening-check.mjs)读取屏幕上的战斗建议，用鼠标执行对应行动。最多运行五个新档，若已覆盖蚌精战用药分支，完成该档后提前结束。每次落符随机，重跑结果会变化。
