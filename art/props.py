from paint import *
from world import *
from folio import rice
from atlas import hills,tail
from land import choose
import land
import sys
def props():
 seed(328)
 for name in ['herb','scroll','charm','coin','seal','stone','lotusdrop','pots','orb','key','flame','lotus','spark','shadow','leaf','gatefx']:
  blank(540,540,1.65)
  with tr(162,162):
   if name=='herb':
    E(0,92,125,19,'09192371')
    for i in range(23):
     k=U(-1.52,1.52)
     with tr(U(-35,35),90,U(.36,1.1),rot=degrees(k)):
      P('M0 0Q-68 -78 -4 -163 Q41 -53 0 0',grad(0,0,0,-158,'084647','21b57e','ddffa0'),ink,3)
      L('M0 -2 Q-18 -91 -4 -161',mint,2)
    for x,y,s in [(0,-69,1),(-65,-9,.5),(64,-21,.6)]:
     with tr(x,y,s):
      glow(0,0,90,'ffc241',.7)
      for k in range(5):
       with tr(rot=72*k):
        E(0,-23,18,23,grad(0,-34,0,0,cream,'ffc44c'),ink,2)
      O(0,0,11,red,ink,2)
    spark(61,-99,23,cream)
   if name=='scroll':
    with tr(0,0,1,rot=-18):
     R(-76,-85,152,170,grad(0,-85,0,85,'b57839','ffe2a1','fcdea3','bb8c48'))
     for y in [-88,88]:
      ln(-105,y,105,y,ink,44);ln(-105,y,105,y,'97361d',34)
      ln(-75,y,75,y,ink,53);ln(-75,y,75,y,'ffe09e',43);ln(-73,y-8,73,y-8,cream,12)
      ln(-72,y+17,72,y+17,'a07235',8)
     for i in range(3):R(-52,-43+i*14,53,4,'78381f')
     P('M-48 39L-9 -11 9 17 28 -17 61 39Z','24645a');O(25,-36,14,red)
     R(-114,-30,29,78,red);O(-101,-41,17,gold,ink,3)
   if name=='charm':
    with tr(0,0,1,rot=11):
     for k in [-1,1]:
      with tr(0,0,k,1):
       P('M-8 38 Q22 108 124 71 L104 93 122 115 Q9 131 -19 41Z',red,ink,3)
       L('M0 55Q44 112 113 86',gold,3)
     P('M0 -123L91 -25 0 75 -91 -25Z','ab391e',ink,7)
     P('M0 -112L81 -25 0 63 -81 -25Z',grad(0,-115,0,69,'ffda72','a95123','ffcd62'),gold,4)
     O(0,-24,53,ink,cream,4);O(0,-24,44,'107771',gold,3)
     spark(0,-24,43,'fffcb9')
     glow(0,-25,86,'51fbe5',.51)
   if name=='coin':
    O(0,0,105,'b76a29',ink,8);O(0,-9,105,grad(0,-120,0,93,'fff2a3','e79023'),ink,4)
    O(0,-9,82,'b57132','996235',6)
    R(-39,-48,78,78,gold);R(-26,-35,52,52,ink)
    for k in range(4):
     with tr(0,-9,rot=k*90):P('M0 -77L15 -61 0 -47 -15 -61Z',cream)
   if name=='seal':
    with tr(0,0,1,rot=19):
     P('M-57 -128L57 -128 57 106 22 122 -57 122Z',grad(0,-128,0,116,'fff5aa','ffc155','f5ae49'),ink,6)
     L('M-45 105L-45 -115 45 -115 45 104 -45 105','c03120',4)
     L('M-27 -86L27 -86 M-30 -67L24 -67 6 -46 29 -8 -29 -21 0 26 30 38 -29 58 M0 -100L2 -56 -24 -43 12 4 0 84 M-25 87L27 72',red,9)
   if name=='stone':
    P('M-91 39L-72 -67 24 -119 103 -56 73 57 -5 114Z','2c9f8e',ink,7)
    P('M-91 39L-72 -67 24 -119 -26 -23Z','93f9d5')
    P('M24 -119L103 -56 29 1 -26 -23Z','47dfc8')
    P('M103 -56L73 57 -5 114 29 1Z','185572')
    P('M-91 39L-26 -23 -5 114Z','127c7b');L('M-90 39L-26 -23 29 1 103 -56 M-26 -23L24 -119 M29 1L-5 114',cream,4)
    spark(-40,-66,31,cream)
   if name in ['lotusdrop','pots']:
    blue=name=='lotusdrop'
    E(0,92,72,9,'04172366')
    R(-28,-125,56,51,'af692a')
    q='M-48 -97L48 -97 36 -63 Q123 -7 78 79 Q67 105 0 104Q-70 105 -78 79Q-123 -7 -36 -63Z'
    P(q,grad(0,-91,0,108,'fff0bd','47dee5' if blue else 'ea7a41','3a7391' if blue else '921e24'),ink,6)
    R(-47,-91,94,26,gold);R(-40,-66,80,14,'a51f24')
    O(0,23,47,'133440',gold,7)
    if blue:
     P('M0 -13Q52 52 0 55Q-52 52 0 -13',mint);spark(-8,26,13,cream)
    else:
     R(-10,-7,20,60,cream);R(-30,13,60,20,cream)
    leaf(-63,-13,-39,-41,13,cream,5)
   if name=='orb':
    O(0,0,153,radial(0,0,154,'fffcebd9','fffbd153','ffffee12','fffde700'))
   if name=='key':
    for k in range(8):
     with tr(0,0,1,rot=k*45):
      P('M0 -132Q-71 -28 0 1 Q71 -28 0 -132',grad(0,-132,0,-2,'ffe899','d74517'),ink,4)
    O(0,0,67,ink,gold,5);O(0,0,54,'127067',cream,2);spark(0,0,46,cream)
   if name=='flame':flame(0,51,4.6)
   if name=='lotus':lotus(0,32,2.53)
   if name=='spark':spark(0,0,128,'ffffff')
   if name=='shadow':E(0,0,156,156,radial(0,0,157,'061423d9','051224bd','09132280','0c152300'))
   if name=='leaf':
    leaf(-95,101,90,-78,86,'ffffff',14);leaf(-66,61,79,-53,9,'ffdeb0',14)
   if name=='gatefx':
    for r,w in [(93,1),(105,4),(118,2),(129,1),(142,3)]:O(0,0,r,None,gold,w)
    for j in range(16):
     with tr(rot=j*22.5):
      if j%2==0:spark(0,-125,24,cream)
      else:O(0,-124,6,gold)
      for k in range(6):ln(k*3-8,-105,k*3-8,-115,cream,1)
      L('M0 -92L65 -65 92 0',cream,2)
      L('M-49 -49L49 -49',gold,1)
  dump(picture(540,540),name,330,0 if name in ['gatefx','orb','spark','shadow','leaf'] else 3,94)
def opening():
 seed(344);blank(0,0,1.6)
 sky(1110,389,185,119,(796,.96));water(389,1110);bridge(1432,421,.85)
 for i in range(70):
  x=U(26,1601);y=U(412,930)
  if 659<x<1285 and 532<y<776:continue
  lotus(x,y,(y-385)/700+U(.1,.44))
 for i in range(60):
  x=U(-20,610);y=U(390,530)
  rock(x,y,U(.42,2));grass(x,y,U(.4,1.4))
 inn(93,487,.74);maple(477,448,.78);maple(1606,462,1.06)
 for j in range(42):
  x=U(20,1580);y=U(430,807)
  if x>698:flame(x,y,U(.33,.79))
 for i in range(13):fol(i*40,-8,148,119,['112230','231d29','582021','a1371c','ed6422'],220)
 for i in range(20):fol(1309+i*30,-16,163,113,['230f22','5c1e23','b83220','fb6822'],207)
 for x,y,s in [(50,166,1.42),(1510,181,1.61),(1380,96,.81),(1556,308,.96),(78,308,.84)]:
  lantern(x,y,s,220)
 R(0,0,1010,900,grad(0,0,1010,0,'0616298e','071b2cce','061f2fa5','02223400'))
 R(0,0,1600,900,grad(0,630,0,900,'081c2e00','031422ae'))
 shade()
 dump(picture(2560,1440).convert('RGB'),'title',2100,5,94,False)
 blank(0,0,1.5);rice()
 dump(picture(2400,1350).crop((65,65,2335,1285)).convert('RGB'),'paper',1380,5,89,False)
def atlas():
 seed(9);blank(0,0,1.56)
 R(0,0,1002,682,grad(0,0,131,700,'e7cea2','dcc995','cab77f'))
 for i in range(2000):
  x=U(0,1000);y=U(0,680);leaf(x,y,x+U(-12,48),y+U(-4,3),U(.4,2.8),ch(['83532d1b','fdf1c34a']))
 for j in range(27):hills(U(0,1060),U(34,155),U(.37,.91))
 for j in range(18):hills(U(275,680),U(226,419),U(.31,.86))
 for j in range(14):hills(U(708,1024),U(475,631),U(.52,1.0))
 river='M-7 433Q226 508 226 414 Q270 365 331 419 Q499 562 562 414 Q634 236 763 340Q870 414 1060 151L1060 314Q878 478 812 423Q700 359 649 477 Q509 639 715 709L-13 711Z'
 P(river,grad(0,355,0,670,'598e7f','1e5a62'),ink,8);L(river,'ebd496',5)
 with clip(river):
  for j in range(1191):
   x=U(-23,1010);y=U(212,680);leaf(x,y,x+U(10,61),y+U(-2,3),U(.7,3.3),a(ch([cream,ink,gold]),.32),-1)
  for j in range(71):
   x=U(0,985);y=U(365,680);L([(x+k*2,y+sin(k*.39)*2.5) for k in range(21)],'f0ecaf86',1)
 P('M280 484Q277 430 330 440Q384 436 427 494Q440 525 355 548Q237 556 280 484Z','b5b47e',cream,4)
 for i in range(26):
  x=U(274,417);y=U(478,516);grass(x,y,U(.23,.55),'38624a')
 for i in range(8):hills(U(0,100),U(306,395),U(.25,.54))
 for i in range(22):tail(U(0,1000),U(0,640),U(30,145))
 for x,y in [(146,194),(756,178),(701,565),(86,410),(571,257),(941,273)]:
  for i in range(4):maple(x+U(-52,53),y+U(-23,8),U(.09,.23))
 for i in range(3):inn(85+i*48,444,U(.12,.21))
 pagoda(787,427,.51,'1a3236');bridge(505,529,.22)
 dump(picture(1560,1060).convert('RGB'),'atlas',1550,5,93,False)
if __name__=='__main__':
 props();opening();atlas()

