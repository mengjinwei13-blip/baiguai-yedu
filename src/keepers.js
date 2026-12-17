// Each lantern keeper fights beside two local companions and their bonded guardian.
// Matchups are ordered, with the last arrival speaking through the local legend.
export const keepers = [
  {
    name:'江照', title:'摆渡人', team:[3,1,5],
    meet:'三盏灯逆流三回，我撑断了两根篙。沈灯，你和讙敢替我接这趟船么？',
    relay:'六郎，水底那一声，你再学给讙听！',
    after:'是孩子在喊娘。六郎肯领你去芦花洲，我在这儿接船。'
  },
  {
    name:'叶遥', title:'吹笛人', team:[6,9,10],
    meet:'我沿着哭声吹了一夜笛子，林里倒多了九个我。听，哪一声走了调？',
    relay:'九尾，收起八个回声，留一个给讙！',
    after:'听出来了，最后一声带着喘气。那孩子还活着！瞧，哨子里有片火羽。'
  },
  {
    name:'戚红缨', title:'烽骑校尉', team:[12,13,15],
    meet:'风朝着芦苇荡吹。想借我的烽火照路，先让我看看你能不能收住手。',
    relay:'毕方，只点石台上那一簇干柴！',
    after:'你看，火停在最后一根草前。让毕方领路，趁雾还没合拢。'
  },
  {
    name:'葛婆婆', title:'织雾人', team:[17,18,20],
    meet:'雾里那条街是我织的。水没过屋顶时，我把那娘儿俩托给了蜃龙。你来接谁？',
    relay:'老伙计，听见船铃再撤最后一道雾。',
    after:'岸上也有人摇铃呢。小丫头，你娘牵着你，往亮处走。沈灯，多谢！'
  },
  {
    name:'奚石', title:'巡关使', team:[24,21,25],
    meet:'风刮走了我家乡的名字。过关的人啊，若路引上一个字都没有，你如何认路？',
    relay:'穷奇，把关牒倒过来，叫他看背面！',
    after:'驳的蹄印，沙鬼的足迹，还有你的。原来走过这条路的人都签了名。'
  },
  {
    name:'阿澜', title:'铜鼓师', team:[26,27,30],
    meet:'我为旱地求了场雨，打断两根槌子都没叫它停。沈灯，借我一双听得清的耳朵。',
    relay:'雷公，慢半拍！让讙先领一句。',
    after:'嚯，雨点自己补上了最后一拍。那片水洼里，怎么有间没影子的铺子？'
  },
  {
    name:'吕绡', title:'影戏班主', team:[31,33,35],
    meet:'散戏了，客人的影子还坐着。我剪了百扇门，它们一扇也不肯进。劳你亮一回灯。',
    relay:'夜叉，挑开帘子，影子要认人了！',
    after:'灯一照，影子全跑回了主人脚下。只有镜上这枚爪印，讙，你认得么？'
  },
  {
    name:'白砚秋', title:'司星使', team:[36,39,40],
    meet:'我拿北辰给迷路的魂照了道。如今星盘空了一格，你敢循着冰下的倒影走么？',
    relay:'玄武，抬背！让他们瞧瞧旧星图。',
    after:'爪印正巧落在空格里。沈灯，讙认得这条路。循着那点焦痕去找烛龙吧。'
  },
  {
    name:'铁九', title:'炉主', team:[43,42,45],
    meet:'我敲过千百盏灯，头一回碰上怕天亮的龙。你来替我问问，它到底在等谁？',
    relay:'烛龙，睁眼瞧瞧他肩上那只独眼狸！',
    after:'它等的是讙！小家伙，把这一缕晨光叼稳了。天门上的字，该让沈灯看清了。'
  },
  {
    name:'司衡', title:'掌灯天官', team:[46,47,50],
    meet:'九盏灯，各有归处。第十盏写着沈灯的名字。讙，这回要你亲口告诉他。',
    relay:'应龙，开天门。让他听见当年的渡口。',
    after:'那夜你救下讙，自己却沉入水中。它学遍百声，才把你唤回岸上。今夜，换你唤它回家。'
  }
]

// Frame zero is the full-size portrait, each sequence has a common registration.
export function personFrame(key,phase=0){
  const i=Math.floor(10*(phase-Math.floor(phase)))
  return i&&/^(keeper|villager)[0-9]$/.test(key)?key+'_i'+i:key
}
