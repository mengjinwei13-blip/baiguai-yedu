from pet_brush import *

@paints(4)
def weaver():
    """鲛人. A pearl diver with silk wrapped around a forked tail."""
    r=q.r;f='94f2ef';plum='303264';inkblue='143355';coral='fa8774'
    with tr(0,-6-q.s*6,1,rot=-q.p*5+q.h*5):
        # Coil and independent tail fan.
        with pivot(-102,-48,11*q.sway):
            n=2+r
            for j in range(n):
                ang=-47+(j-(n-1)/2)*34+q.wave(.55*j)*7
                blade(-131,-65,.75+.13*r-.07*(j%2),ang,f if j%2 else 'bba8f9',q.b,3 if j==1 else 0)
            shape('M-94 -28Q-160 -21 -165 -106Q-130 -65 -85 -75Z',grad(-99,-26,-167,-96,plum,q.b,f))
            if r:charm(-159,-77,.68,coral,37-8*q.sway)
        body='M-15 -163Q6 -132 42 -119C127 -10 -55 44 -134 -53Q-90 -35 -58 -57C-4 -90 -92 -122 -15 -163Z'
        shape(body,grad(9,-139,-13,6,inkblue,'187a9f','38b3b6',f))
        with clip(body):
            P('M36 -123Q80 -31 -111 -21L-95 21 106 16 90 -115Z','a1fbda')
            scales(-42,-114,5,6,.92,23,'dcffdd',1.7)
            L('M51 -122Q82 -29 -66 -16','eceba6',2.6)
        for j in range(3+r):
            blade(22+j*11,-96+j*8,.43+j*.031,111-j*15,coral if j==1 and r>=2 else 'a8daef',inkblue)
        # Sash tethers. The rear veil is held by the left hand.
        with pivot(-13,-155,-6*q.sway):
            silk(-4,-157,.94+.1*r,-1+7*q.k,'7fdad7',V,2)
            if r>=2:
                silk(-42,-148,.95,-11-q.k*7,'a48df8',V,1)
                silk(-32,-155,.83,-18+q.wave(.72)*7,coral,G,0)
        with pivot(-7,-140,-10*q.p+9*q.h+q.k*3):
            # Loose hair anchored under the cap.
            with pivot(-26,-251,11*q.sway):
                shape('M-10 -258C-143 -298 -102 -188 -183 -209Q-163 -188 -146 -191Q-173 -151 -223 -178Q-190 -137 -123 -156Q-178 -107 -199 -118Q-117 -92 -74 -151L-79 -129Q-21 -146 8 -192Z',grad(-126,-241,-99,-120,'112c4c',plum,'18939f'))
                L('M-38 -217Q-115 -144 -165 -171 M-60 -203Q-87 -155 -135 -126','86e8dc',2.5)
                if r>=1:
                    for j in range(7):jewel(-74-j*13,-184+11*sin(j*.47)+2*j,3+j*.54,f)
            with pivot(-26,-179,16*q.k-19*q.p+22*q.h):
                shape('M-24 -188Q-85 -186 -118 -142L-72 -106Q-12 -143 -24 -188Z',grad(-24,-166,-95,-134,q.b,'709dce',f))
                shape('M-86 -151L-139 -143Q-157 -152 -169 -146Q-190 -152 -177 -139Q-165 -125 -101 -121Z',V,D,2.5)
                L('M-109 -152L-109 -122 M-101 -155L-101 -123',G,3)
            shape('M-40 -193L-12 -215 23 -215Q56 -204 56 -161L29 -122Q-21 -105 -55 -151Z',grad(-27,-191,22,-117,'4473aa','18acb8',plum))
            L('M-32 -194Q-2 -163 34 -157L53 -189 M28 -158L-15 -127',V,6)
            L('M-51 -151Q-4 -135 42 -139',D,14);L('M-51 -151Q-4 -135 42 -139',coral,8)
            knot(-7,-141,1.6);jewel(-5,-138,10,f)
            # Head, ear fins, pearl comb.
            with pivot(4,-205,-7*q.sway):
                d='M-50 -248Q-40 -324 29 -311Q102 -309 90 -244Q91 -211 41 -192Q7 -180 -37 -201Q-59 -214 -50 -248Z'
                shape(d,grad(-31,-296,57,-200,'f3ab7d','ffedcc','fff5e0'))
                for j,x in enumerate([-9,60]):
                    eye(x,-235,1.03 if not j else .89,'45b5b0',1 if not j else -1,5 if j else -6,'almond' if r>=2 else 'soft')
                    E(x,-218,14,5,'fa87736c')
                L('M18 -210Q28 -204 36 -214','ac493d',2.7)
                shape('M-48 -218C-104 -260 -77 -327 -10 -328C18 -355 102 -325 108 -256Q70 -260 57 -290Q37 -254 -7 -260L9 -276Q-26 -263 -32 -228L-48 -246Z',grad(-7,-330,14,-210,plum,inkblue,'265d83'))
                P('M-43 -289Q-41 -319 2 -316L-1 -311Q34 -327 71 -300Q25 -312 7 -304L16 -303Q-7 -309 -43 -289Z','508fbb')
                L('M-12 -264Q34 -276 44 -303 M61 -304Q71 -280 94 -268',M,2.2)
                for j in range(3+r):
                    blade(-42,-231-j*4,.44+.048*r,-120+j*19,coral if j==1 else f,plum)
                jewel(-44,-230,12,f);drop(-45,-203,9,coral)
                if r:
                    # A deep-sea coral comb develops into a diadem.
                    for s in SIDES:
                        with tr(12+s*44,-293,s*(.44+.125*r),.49+.14*r,rot=11*s):
                            antler(0,-5,-.72,0,coral)
                            for j in range(3):jewel(8*j,-8-j*11,7.9,'fffaca')
                    if r==3:
                        crown(18,-317,1.12,-3,'88f4ff',1.2,5)
                        for j in range(7):jewel(-36+j*17,-306+10*sin(j*.53),4.4,V)
                else:
                    for j in range(5):jewel(-44+j*8,-285-10*sin(j*.7),5+j*.24,'f7ec9a')
                drop(31,-268,8,f)
                drop(73,-214+q.s*2,5.7,M)
            with pivot(31,-171,19*q.p-33*q.h+q.s*5):
                shape('M31 -183Q58 -141 103 -157L121 -102Q57 -68 23 -151Z',grad(53,-175,74,-96,'295496','558fc4',f))
                shape('M88 -155L134 -166Q145 -174 152 -168Q181 -181 172 -167Q164 -154 134 -149L96 -126Z',V,D,2.5)
                strand('M101 -158L118 -118',G,7)
                px=148+42*q.h;py=-195+q.k*11-19*q.h
                orb(px,py,14+3*r+11*q.flare,f)
                if r>=2:
                    for j in range(4):
                        u=j*pi/2+q.sway
                        jewel(px+cos(u)*42,py+sin(u)*23,5+j,f)
            if r==3:spangles(-39,-211,196,124,11,V,q.s*.32,13)

@paints(51)
def ferryman():
    """河伯. Sits on a dragon-headed ferry, one hand steadies the tiller."""
    r=q.r;dark='112a43';darkred='922f29';teal='16818c';foam='bcffed';white='fff0c9'
    # Keel and waves stay level while the oar and body move across it.
    for j in range(3):
        with tr(-12+q.s*8,6-5*j,.9+.12*j,rot=1.2*q.k):
            E(0,-5,171,15+j*4,None,a(foam,.84-j*.23),2+j*.7)
    with tr(0,-7+q.s*6,1,rot=-1.8*q.k-2*q.arc):
        for s in SIDES:
            with tr(-19+s*131,-23,s,1,rot=8*s*q.sway):
                shape('M-36 -5Q37 -18 8 -72Q37 -68 42 -34Q92 -46 53 -106C122 -102 114 -7 34 -3L72 -7Q19 22 -36 -5Z',grad(0,-99,10,-3,foam,'4acbbd',teal),dark,2.6)
                L('M-7 -6Q103 -22 75 -79 M-16 1Q29 8 52 -1',V,3)
                if r>=1:
                    fish(82,-80-q.wave(1.2)*9,1.28,-45,'ff9e4e')
                    for j in range(4):jewel(65+j*9,-65-j*j*6,3.5,M)
        if r>=2:
            # Lantern rack and roof of the floating shrine.
            with tr(-156,-69):
                strand('M0 0L-24 -229',G,10)
                silk(-22,-209,.73,-18+q.s*9,'f4502e',G,2)
                if r==3:
                    silk(-20,-188,.83,-29-q.k*4,'118690',G,2)
                    blade(-10,-231,.94,-10,foam,G,2)
                strand('M-74 -213L17 -225',G,6)
                with tr(-78,-205,1,rot=-9*q.sway):
                    lamp(0,0,1.21)
                jewel(-26,-232,10,Rb)
        # The lacquered hull.
        shape('M-205 -93Q-57 -45 174 -89L200 -69Q107 15 -118 -8Q-179 -17 -205 -93Z',grad(-1,-91,7,2,teal,dark,'29546e'))
        L('M-196 -85Q-60 -47 176 -82 M-164 -41Q-59 -3 147 -42',G,5)
        for j in range(-4,5):
            with tr(-1+j*32,-43-1.1*j*j,.76,rot=-j*5):
                P('M-17 -10L-3 -5 3 -15 15 -3 2 11Z',teal,G,2.8)
        # Arms, hair and beard follow three separate joints.
        with pivot(-10,-84,-7*q.p+9*q.h+q.s*2,1,1-.04*q.p):
            with pivot(-68,-173,14*q.sway):
                shape('M-51 -193Q-104 -193 -163 -133L-145 -90Q-89 -65 -32 -125Z',grad(-89,-167,-124,-92,teal,dark,teal))
                L('M-150 -146L-128 -87 M-143 -151L-117 -91',G,3.5)
                with tr(-144,-121,1,rot=11*q.k-14*q.p):
                    # Oar with a wheeled current-reading compass.
                    strand('M20 104L-42 -146',G,10)
                    shape('M6 48L29 44 57 124 26 132 5 72Z',grad(11,74,50,88,teal,dark),D,3)
                    L('M16 55L38 123',G,3)
                    jewel(-42,-146,17,teal)
                    if r:
                        with tr(-42,-146,.86+r*.06,rot=18*q.arc+9*q.s):
                            O(0,0,31,None,D,12);O(0,0,31,None,G,7)
                            for j in range(6):
                                with tr(rot=j*60):blade(0,-27,.22+q.evo*.063,0,foam,teal,2)
                            if r==3:
                                O(0,0,45,None,G,2);spangles(0,0,55,55,6,M,1.2*q.arc,8)
                    O(0,0,15,'eca25e',D,3);L('M-12 -3L6 -7 M-10 4L8 0',darkred,2)
            shape('M-68 -194L54 -187L88 -103 58 -65Q-25 -34 -117 -86Z',grad(-102,-94,45,-110,teal,dark,teal,dark))
            L('M-57 -184Q-48 -143 38 -96L56 -168 M-90 -86Q-27 -45 54 -88',G,6)
            scales(-91,-130,4,3,.83,13,foam,1.8)
            with pivot(56,-163,q.p*14-q.h*16+q.k*6):
                shape('M43 -175Q99 -133 138 -184L154 -98Q76 -31 31 -135Z',grad(39,-161,92,-81,dark,'237a86',dark))
                L('M113 -168Q115 -116 143 -93 M105 -162Q110 -116 134 -84',G,3.2)
                E(136,-140,16,44,dark,G,3)
                shape('M128 -160L159 -173Q164 -188 176 -185L199 -192Q215 -184 191 -172Q181 -158 137 -147Z','eaac72',D,2.5)
                x=184+q.h*27;y=-214-8*q.k-11*q.h
                with tr(x,y,1+r*.15+q.flare*.33,rot=12*q.sway):
                    O(0,0,25,'148898',G,3.3)
                    L('M-32 0Q-9 26 9 7Q22 -9 4 -14Q-11 -17 -11 -6Q-9 2 -5 -4',foam,4)
                    if r>=1:
                        for j in range(3):
                            with tr(rot=j*120):
                                drop(0,-34,6,foam,54);spark(21,-28,7,V)
            with pivot(10,-213,3*q.k-9*q.h):
                # Older masculine face, heavy white brows, full beard.
                shape('M-81 -209L-104 -253 Q-67 -328 16 -304Q109 -310 90 -215L100 -197L65 -174 -15 -136 -60 -164Z',grad(-91,-253,45,-157,'56999f',white,'84d7ce'))
                shape('M-57 -245Q11 -305 75 -254Q105 -222 65 -180L12 -156 -49 -182Z',grad(-44,-245,78,-188,'b95432','f7bb78','df893e'))
                eye(-3,-226,.85,'f8ad43',1,2,'fierce');eye(62,-225,.66,G,-1,3,'fierce')
                for s in SIDES:
                    with tr(28,-231,s if s<0 else .75,1):
                        shape('M3 6Q47 -20 65 -13Q75 -7 92 -12Q72 12 44 3Z',white,D,2.5)
                with pivot(-9,-188,5*q.k+14*q.h):
                    shape('M-50 -213 Q-37 -179 6 -184Q39 -199 62 -181L82 -193Q71 -143 41 -133L46 -115Q18 -128 15 -126Q1 -99 -53 -113Q-9 -120 -19 -138Q-79 -153 -50 -213Z',grad(13,-204,8,-99,white,'daefce','59bec7'))
                    shape('M-18 -174Q13 -198 28 -184Q4 -182 2 -157L-16 -139Q-14 -155 -18 -174 M29 -184Q70 -206 82 -158Q65 -165 52 -157Q45 -178 29 -184Z',V,D,2.4)
                    L('M2 -154Q8 -133 -31 -121 M30 -162Q24 -138 14 -137 M49 -157Q50 -149 46 -141','286268',2.1)
                    if r>=2:
                        for s in SIDES:
                            with tr(10,-161,s,1):strand('M10 -5Q48 14 71 -4Q104 -12 92 -25Q83 -33 75 -25',V,5)
                E(31,-208,15,10,'dc8746',D,2)
                # Court headdress tied with a beaded front curtain.
                shape('M-70 -249L-53 -311 61 -302 87 -250Q2 -268 -70 -249Z',grad(-32,-307,13,-251,dark,teal,dark))
                shape('M-103 -312L-12 -334 112 -310 66 -291 -82 -297Z',grad(-61,-326,-43,-295,dark,teal),G,4)
                strand('M-70 -252Q14 -278 83 -255',G,6)
                for j in range(8):
                    with tr(-77+22*j,-296,1,rot=-q.k*9+q.arc*4):
                        ln(0,0,0,24,G,1.9)
                        for k0 in range(3):O(0,8+k0*7,3.2,V,D,1.2)
                jewel(7,-260,11,Rb)
                if r:
                    for s in SIDES:
                        with tr(s*65,-297,s,1):
                            horn(0,0,.51+.09*r,40,foam,1)
                            if r>=2:blade(0,-3,.58,28,G,teal)
                if r==3:crown(3,-321,1.3,2,teal,1.08,5)
        # Carved prow in front of the seated figure.
        with tr(153,-65,.8+r*.047,rot=-8):
            shape('M-40 10Q-24 -14 -24 -55L-51 -93 -3 -72 14 -98 27 -59 78 -38Q88 -23 67 -16L21 -18 16 -6 -5 32Z',grad(0,-82,6,15,G,teal,dark))
            eye(16,-44,.54,G,1,-3,'fierce')
            curl(7,9,.78,-10,G,4)
            if r>=2:
                horn(-12,-67,-.57,-28,G)
                charm(60,-21,.72,Rb,q.k*8)
        jewel(-13,-40,14,teal)


@paints(1)
def pearl():
    """A little pearl exerts pressure on its hinged shell."""
    r=q.r;s=q.sway
    with tr(0,-6-abs(q.s)*8,1,rot=-3*q.k):
        if r>=1:
            for sign in SIDES:
                with tr(135*sign,-71,sign,1,rot=sign*(18+q.s*9)):
                    for j in range(1+r):
                        blade(0,0,.57+.09*j,45+j*20,'67efe2',q.b,0)
        with pivot(0,-52,0,1,.96-.44*q.p+.08*q.h+.085*q.s):
            for j in range(-5-r,6+r):
                with tr(0,-59,1+q.evo*.08,rot=j*64/(5+r)):
                    shape('M-10 -1Q-61 -139 -22 -184Q4 -203 22 -179Q43 -149 10 -1Z',grad(-14,-110,25,-141,q.a,q.b,q.c),D,2.4)
                    L('M-7 -51 Q-29 -154 -13 -181',V,3)
                    if r>=2:
                        jewel(0,-173,11,'53ebda')
                        L('M-16 -156Q-1 -131 15 -152',G,3)
                        if r==3:blade(-2,-180,.4,-3,'78ebd9',q.b,2)
            for j in range(-5,6):
                with tr(0,-59,1,rot=j*11.5):
                    leaf(0,-26,6,-175,13,V,-6)
        E(0,-56,162,49,q.c,D,3)
        glow(0,-84,142,q.f,.5)
        for i in range(-3,4):jewel(48*i,-50-i*i*2,13,q.f)
        with tr(5*q.sway,-103-11*q.s+23*q.p-57*q.h):
            O(0,0,66,radial(-23,-26,107,V,q.a,q.f),V,3.4)
            eye(-20,-5,.9,q.f,1,-2,'round');eye(27,-5,.9,q.f,-1,2,'round')
            L('M-10 20Q2 31 14 20',q.c,3)
            for sign in SIDES:E(41*sign,15,10,5,'f66b8888')
            if r>=1:drop(4,-37,7,q.f)
            if r>=2:crown(0,-61,.73,0,q.f,1,3 if r==2 else 5)
            if r==3:
                for sign in SIDES:
                    blade(54*sign,-4,sign*.4,sign*70,q.f,q.c,1)
        shape('M-161 -63Q-27 -28 161 -63Q157 -12 27 0Q-132 -6 -161 -63',grad(0,-63,0,-1,q.b,q.a,q.b))
        for i in range(-7,8):leaf(i*20,-32-(i*i/3),i*13,-9-(i*i/4),5,V,i*1.5)
        if r>=1:
            L('M-131 -54Q-8 -28 131 -54',G,4)
            for j in range(-r,r+1):jewel(j*29,-35-j*j,10-abs(j),q.f)
        spangles(0,-141,151,79,8+3*r,V,q.k*.34)
        
@paints(2,40)
def turtle():
    from pet_earth import legs
    r=q.r;twin=q.id==40
    scale=.94 if not twin else 1.16
    hips=((-106,-61),(16,-56)) if twin else ((-89,-53),(29,-46))
    legs(hips,True,q.c,1.1*scale,sock=q.b,pace=.84,sprint=.57)
    if twin:
        # High mountain citadel with the snake emerging from the left peak.
        with pivot(-98,-70,6*q.s-7*q.p+7*q.h,dx=-48):
            d='M-93 -69 C-216 -93 -217 -177 -157 -217 C-28 -289 -103 -327 -144 -310 C-215 -283 -184 -243 -124 -257'
            strand(d,q.b,47);L(d,q.f,11)
            with pivot(-126,-264,-8*q.sway):
                shape('M-147 -269Q-110 -304 -76 -268L-44 -240Q-112 -219 -139 -237Z',q.a)
                eye(-95,-255,.68,G);L('M-48 -240L-15 -232 -8 -237 M-15 -232L-8 -226',Rb,3)
                if r:horn(-116,-270,-.53,-18,q.f,2)
        with tr(-22,-89):
            d='M-143 -16L-135 -85 -92 -125 -60 -93 -22 -165 19 -91 49 -116 116 -80 127 -4Z'
            shape(d,grad(-53,-160,-55,-34,'7baec9',q.b,q.c))
            with clip(d):
                for j in range(6):L([(-139+46*j,-5),(-154+j*54,-121-j%2*40)],q.f,3.5)
                P('M-140 -96L-89 -82 -76 -92 -59 -77 -29 -120 -5 -117 29 -90 56 -86 102 -66 137 -98 8 -178 -125 -144Z',V)
            if r>=1:
                for n in range(r):
                    with tr(10,-122-n*30,1-.11*n):
                        shape('M-34 11L-31 -26 35 -26 34 11Z',q.b,G,3)
                        shape('M-69 -35Q-39 -20 -1 -58Q39 -18 72 -34L49 -12 -54 -13Z',q.c,q.f,3)
                        for k in (-18,1,21):R(k-5,-13,10,17,G)
                if r>=2:jewel(10,-154-r*30,11,G)
    else:
        with pivot(-82,-39,10*q.sway):
            d='M-78 -49Q-176 -23 -173 -95 Q-185 -142 -211 -104'
            strand(d,q.f,18)
            if r>=2:
                for j in range(3):blade(-206,-109,.4,-70+j*27,M,q.c)
    legs(hips,False,q.b,1.25*scale,sock=M if twin else q.a,pace=.84,sprint=.65)
    with pivot(-36,-41,3*q.k+5*q.p-4*q.h,scale,scale if not twin else .89):
        E(-29,-52,118,46,q.b,D,3)
        shape('M-145 -61Q-135 -177 -20 -177Q70 -180 95 -59Z',grad(0,-177,0,-51,q.a,q.c,q.b))
        for j in range(-2,3):
            with tr(-25+43*j,-108+5*j*j,.9,rot=10*j):
                shape('M-21 17L-26 -23 1 -42 24 -22 18 15 0 27Z',q.c,G,2.8)
                if twin:
                    O(0,-8,12,None,q.f,2)
                    L('M-13 -8L12 -8 M0 -21L0 4',V,2.1)
                else:
                    P('M-14 -16 L0 -29 13 -13 3 9Z',q.b);spark(0,-8,11,q.f)
                if not twin and r:
                    blade(0,-34,.18+r*.11,5,'9fe4c7',q.b,2)
        strand('M-156 -51Q-29 -88 98 -51',G if not twin else q.f,9)
        if r>=2:
            for j in range(3):jewel(-96+59*j,-48+5*(j-1)**2,10,q.f)
        if r==3 and not twin:
            with tr(-24,-203,.93,rot=16*q.sway):
                O(0,0,47,q.c,G,5);O(0,0,35,None,M,2.5)
                for j in range(8):
                    with tr(rot=j*45):P([(0,-29),(-7,-10),(5,-11)],V)
                jewel(0,0,15,G)
    with pivot(68,-69,-5*q.k-7*q.arc,dx=q.h*31-19*q.p,dy=q.s*4):
        if twin:
            shape('M27 -33Q79 -65 74 -120Q109 -206 172 -140L199 -85Q206 -51 160 -41L94 -21Z',grad(136,-145,146,-35,q.a,q.b,q.c))
            shape('M93 -79Q89 -105 158 -90L205 -82Q212 -41 172 -38L113 -38Z',M,D,2.7)
            for s in SIDES:horn(131+s*33,-142,s*(.67+.07*r),s*15,q.f)
            eye(141,-110,1.16,G,1,-6,'fierce')
            E(187,-77,9,6,q.c)
            if r>=2:antler(99,-117,.68,13,M)
            if r==3:
                for j in range(3):blade(80,-106+j*25,.5,-68-j*17,M,q.b,2)
            L('M153 -64Q182 -60 199 -66',D,3)
        else:
            shape('M57 -70Q102 -88 86 -135Q84 -183 137 -174Q214 -150 157 -77Q134 -61 126 -34Q78 -29 57 -70Z',grad(123,-161,145,-39,q.a,q.a,q.c))
            shape('M144 -116L199 -100 211 -72 135 -92Z',G);L('M163 -101L206 -80',q.c,2)
            eye(130,-124,1.04,q.f,1,-4,'fierce')
            if r>=1:blade(113,-148,.38+.12*r,-12,q.f,q.b,1)
            if r>=2:
                silk(100,-87,.8,-21+q.k*7,'216c75',G,0)
                jewel(98,-87,10,G)
            if r==3:horn(149,-143,.67,45,G)
        L('M84 -137Q96 -124 112 -127 M77 -122Q93 -109 108 -113',q.f,5)

@paints(16,19)
def fish_sprites():
    r=q.r;fin=q.id==16
    with tr(0,-30+q.s*6,rot=-8*q.arc+q.k*4):
        with pivot(-95,-93,19*q.sway):
            for j in range(2+r):
                blade(-100,-85,.94-.09*(j%2),(-92 if fin else -103)+(j-(1+r)/2)*28,q.a if j%2 else q.f,q.b,0 if fin else 3)
            P('M-145 -121Q-94 -112 -68 -99L-85 -53 -151 -74Z',q.b,D,2)
        if fin:
            wing(2,-104,-.6,24-23*q.sway,q.a,q.c,4)
            d='M-131 -94Q-15 -125 48 -137Q166 -149 185 -81Q172 -39 126 -39Q0 -34 -131 -94Z'
            shape(d,grad(0,-136,0,-34,q.a,q.b,V))
            shape('M67 -96Q28 -81 67 -43L45 -47Q-1 -69 44 -98Z',q.f)
            eye(132,-89,1.12,q.f,1,-4,'round')
            L('M156 -61Q169 -59 182 -75',q.c,3)
            for j in range(3+r):
                blade(35,-75+j*2,.62+.04*r,-142+j*16+q.k*7,q.f,q.b,0)
            wing(0,-89,.96+.067*r,12+25*q.sway,q.a,q.b,5+r,min(2,r),1+.07*r)
            if r:
                blade(87,-133,.34+.1*r,-21-q.s*5,q.f,q.b,1)
                jewel(31,-102,13,q.f)
            if r>=2:horn(146,-123,.48,48,q.a)
            if r==3:
                for j in range(3):silk(-103,-85,.79,-10-j*13+q.k*3,q.f if j%2 else q.a,V,2)
        else:
            for j in range(3+r):blaze(-82+j*33,-125-j*5,.56+j*.03,-20+q.k*7,G,q.a,q.c)
            d='M-132 -91Q-94 -149 -53 -169Q52 -234 149 -161Q197 -122 171 -74Q133 -12 32 -6Q-66 -5 -132 -91Z'
            shape(d,grad(57,-183,39,-5,q.c,q.b,q.a,G))
            with clip(d):scales(-123,-172,7,7,1.28,3,G,2.8)
            shape('M60 -158Q13 -122 69 -37Q102 -15 164 -69L167 -144Z',grad(122,-149,122,-42,q.a,q.b,'ffb15d'))
            eye(126,-115,1.39,G,1,-6,'fierce')
            L('M139 -79Q156 -92 178 -86 M84 -111L68 -92 94 -77',q.c,4)
            if r:
                horn(121,-163,.54+.13*r,22,G,2)
                for j in range(2+r):jewel(-69+j*35,-69,11,q.f)
            with pivot(27,-71,-30*q.sway):
                shape('M26 -85Q-31 -116 -90 -39 Q-43 -4 26 -57Z',grad(-20,-69,-20,-12,q.b,q.a))
                for j in range(3):leaf(21,-70,-76+j*23,-43,5,q.f,7+j*3)
                if r>=2:
                    for j in range(3):blade(20,-72,.57,-118+j*15,G,q.b,2)
            if r>=2:
                strand('M135 -69Q171 -39 197 -59Q216 -80 191 -81',G,4)
            if r==3:
                for j in range(4):
                    with tr(-20,-78,rot=19*j-33):
                        blaze(-115,-14,.65,-24+10*q.k,G,'ff6425')
        for j in range(4+r):O(-147+51*j,-61-48*sin(j*.8+q.s),3+j%3*2,None,M,2)

