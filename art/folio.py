from actors import *
paper='f2dea9';grey='545549';ginger='9f2b18'
def rice():
 seed(4)
 R(0,0,W,H,radial(820,400,1080,'fff1c9','f7e8bf','ecd4a0','c8a36a'))
 for i in range(3650):
  x,y=U(-40,1600),U(-10,950)
  leaf(x,y,x+U(-30,43),y+U(-3,3),U(.3,1.4),ch(['80522512','ffe3c55d','9646270c','fffcd95d']))
 for i in range(186):
  x,y=U(0,1600),U(0,900);r=U(1,23);O(x,y,r,radial(x,y,r,'a4692d00','9f65280a','80491400'))
 for i in [20,27]:
  L([(i,i),(W-i,i),(W-i,H-i),(i,H-i),(i,i)],'885a23',1.5 if i==20 else .8)
 for x,y in [(23,23),(1577,23),(23,877),(1577,877)]:
  O(x,y,12,paper,'805125',1.2);spark(x,y,11,'9c5727')
def medal(x,y,r,cl):
 with tr(x,y,r/145):
  for j in range(2):O(0,0,142+j*8,None,a(cl,.46),.83)
  O(0,0,133,grad(-30,-116,26,140,a(cl,.68),a(cl,.12),a(cl,0)))
  for i in range(72):
   with tr(rot=i*5):ln(0,-150,0,-143,a(cl,.44),1.1)
  for i in range(4):
   with tr(rot=i*90):spark(0,-146,8,cl)
  for i in range(5):
   u=U(-166,44);v=U(-90,108)
   leaf(u,v,u+121,v,6,'fff8d6ae',1)
  for i in range(85):
   q=U(-2,2)*pi;v=U(135,189);O(sin(q)*v,cos(q)*v,U(.55,2.4),a(cl,U(.18,.6)))
def folio():
 rice()
 T(70,111,'百怪夜渡',71,ink,'zhi',sp=2)
 seal(367,49,'初稿',36)
 ln(441,92,914,92,'a18656',1.3);spark(441,92,7,'a67442')
 T(1518,86,'人物与妖怪设定',32,ink,'kai','r',6)
 T(1518,119,'卷一   /   落灯渡     ·     设色与轮廓',19,grey,'ui','r',1)
 for j in range(3):
  x=415+j*386;ln(x,184,x,818,'8569426b',1);spark(x,185,6,'885b35')
 for i,(x,role,name,sty,source,do,role2,cl) in enumerate([(228,'抓鬼师','沈灯','ma','原创主角','持灯寻鬼，落符结契','循灯追踪，查访异闻','bf3d20'),(610,'木 · 兽','讙','kai','《山海经》西山经','留爪不杀，铃声安魂','听出雾中藏着的岔路','c28b32'),(989,'水 · 鬼','王六郎','ma','《聊斋志异》王六郎','回潮退敌，护佑同伴','唤回渡船，重开水路','168786'),(1372,'火 · 禽','毕方','ma','《山海经》西山经','赤羽点火，灼伤对手','点燃古烽台，照出山径','d45429')]):
  medal(x,359,143,cl)
  E(x,551,135,11,'4f443029')
  if i==0:hunter(x+7,552,.93)
  if i==1:huan(x+51,549,1.13)
  if i==2:ghost(x,543,.89)
  if i==3:bifang(x-13,548,.83)
  T(x,613,role,21,ginger,'uiB','m',4)
  T(x,675,name,53,ink,sty,'m',4)
  if i==1:T(x+43,651,'huān',16,ginger,'ui','l')
  T(x,711,source,19,grey,'kai','m',2)
  ln(x-109,735,x+109,735,'ae8453',1.1);spark(x,735,7,'9f481f')
  T(x,777,do,23,ink,'uiB','m',1)
  T(x,814,role2,22,ink,'ui','m',1)
 finish('03-百怪夜渡·人物与妖怪设定',.9)
if __name__=='__main__':folio()
