from paint import *
from actors import flame
def bake():
 for k in range(6):
  blank(700,700,2)
  seed(443)
  with tr(175,175):
   if k==0:
    for j in range(7):
     with tr(rot=360*j/7):
      p='M0 -24Q-73 -62 0 -151Q55 -91 0 -24Z'
      P(p,grad(0,-151,0,-17,'eaff99','5bcd6c','05897400'),'cdff97',2.4)
      L('M0 -141Q-21 -71 0 -19 M-7 -68L-29 -99 M-8 -82L14 -106',cream,2)
    O(0,0,36,'fff7b9');spark(0,0,46,cream)
   if k==1:
    for j in range(6):
     with tr(rot=j*60):
      P('M0 -159L35 -82 0 -24 -39 -87Z',grad(0,-157,0,-35,'fff58a','dda641','964326'),gold,4)
      P('M0 -159L4 -80 -39 -87Z','fffed2')
      P('M0 -24L-39 -87 4 -80Z','d0832b')
      L('M-39 -87L4 -81 34 -82 M4 -81L0 -24',cream,2)
   if k==2:
    for j in range(3):
     with tr(rot=j*120):
      P('M0 -12Q33 -78 117 -57Q99 -123 10 -151Q53 -135 61 -90 C-75 -114 -79 21 0 -12Z',grad(0,-148,0,-13,'e5fffd','66edf9','097aca'),mint,2)
      L('M-22 -24Q-37 -82 79 -73 M-30 -56Q0 -94 95 -72','fff9d4',3)
      for i in range(4):O(U(0,38),U(-141,-112),U(4,10),'cdffff')
   if k==3:
    for j in range(9):
     with tr(rot=j*40):
      flame(0,-7,U(3.2,4.9),'ff521e',True)
      leaf(2,-4,18,-99,12,'ffb929',6)
    O(0,0,48,radial(0,0,48,'ffffff','ffffb7','ffa31e'))
   if k==4:
    for j in range(8):
     with tr(rot=j*45):
      P('M0 -164L14 -86 5 -36 -14 -76Z',grad(0,-154,0,-27,'fffde3','fad26c','cd8e19'),gold,3)
      P('M0 -164L2 -38 -13 -76Z',cream)
      spark(3,-101,18,'ffffff')
      L('M-17 -51L3 -58 23 -51',cream,4)
   if k==5:
    for j in range(3):
     with tr(j*42-45,0,.9,rot=-18):
      P('M-113 -109Q-16 -78 52 141Q31 -35 -113 -109Z',grad(0,-110,0,107,'fff7d8','fafeff','85d2dd65'))
  dump(picture(700,700),'spell'+str(k),408,0,94,False)
if __name__=='__main__':bake()
