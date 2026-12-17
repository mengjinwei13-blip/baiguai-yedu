from pet_brush import *
from pet_spirit import lotus

def spine(d,width=48,style=0,colour=None,shadow=None,bright=None,n=1):
    """Paint the articulated centre curve, then follow its tangent with scutes."""
    f=colour or q.b;z=shadow or q.c;g=bright or q.f
    for tone,radius in ((D,1.04),(z,.925),(f,.76),(mix(f,V,.26),.46)):
        L(d,tone,width*radius)
    measure=sk.PathMeasure(path(d),False,1)
    pitch=int(max(10,width*.42))
    for j,distance in enumerate(range(6,int(measure.getLength())-2,pitch)):
        (x,y),(u,v)=measure.getPosTan(distance)
        with tr(x,y,width/52,rot=degrees(atan2(v,u))):
            if style==0:
                P('M-12 -6L-3 -18 9 -6 -1 10Z',z)
                P('M-8 -5L-2 -13 5 -5 -1 2Z',g)
            if style==1:
                L('M-7 -17Q5 -8 -4 5 M-7 10L-10 17',z,3)
                leaf(2,-17,2,13,4,g,7)
            if style==2:
                P('M-8 -15Q19 -7 -9 7L-11 1 -2 -5Z',g)
                leaf(-8,8,5,17,3,V,-2)
            if style==3:
                for s in SIDES:
                    with tr(0,0,1,s):
                        shape('M-8 -10Q7 -2 8 -14L-4 -19Z',g,D,1.5)
                spark(1,0,6,V)
            if n and j%n==0:
                shape('M-13 -21L-20 -40 8 -22Z',g,D,2.3)
def feeler(x,y,k,angle=0,f=G):
    with tr(x,y,k,abs(k),angle):
        strand('M0 0C66 2 61 77 142 40C178 24 158 -6 142 2Q124 9 140 19',f,3.5)
        jewel(138,17,5,f)
def pillar(x,y,k=1):
    with tr(x,y,k):
        shape('M-31 -23L-27 -249 28 -253 39 -16Z',grad(-30,0,33,0,'856958','b4936c','634943'))
        for j in range(6):
            with tr(-8,-38-j*35):
                L('M-21 -3L4 4 39 0 M3 4L1 18 5 22','594038',2.8)
        for j in range(3):
            with tr(0,-249-9*j,1+.14*j):
                shape('M-39 -1L34 -5 38 9 -36 13Z',grad(-39,-2,36,8,'756252','dec690','9b6a4c'))
        curl(-3,-226,.84,-15,G,3.5)
        if q.r>=2:
            for j in range(5):blade(2,-265,.54+.07*(j%2),j*29-53,q.a,q.b,0)
def maw(x,y,k,angle=0):
    with tr(x,y,k,rot=angle):
        with pivot(4,18,11+18*q.h-9*q.p):
            shape('M-13 11Q42 -2 85 31Q53 81 3 43Z',grad(0,10,0,44,q.a,q.b),D,3)
            P('M1 16L82 25Q41 65 5 35Z','6c1825')
            for j in range(3):
                with tr(19+j*19,32):shape('M-5 5L4 -12 8 5Z',V,D,1.9)
        shape('M-34 23Q-45 -22 -17 -38Q27 -67 55 -24Q105 -14 94 16L69 22Q21 17 17 34L-11 43Z',grad(-19,-37,22,31,q.a,q.b,q.c))
        eye(23,-12,.93,q.f,1,-4,'fierce')
        E(77,2,6,4,D)
        shape('M46 22L61 20 51 46Z M73 21L86 20 79 40Z',V,D,2.1)

@paints(22)
def ringing_serpent():
    """Four wings and a hanging chime on a swift, airborne snake."""
    r=q.r;violet='623254';mint='7ff6db'
    with tr(-2,-148+q.s*12,rot=q.k*3+q.arc*4):
        tip=-218+18*q.k
        d=f'M{tip} {46+34*q.sway}C-274 -61 -143 -57 -134 23C-102 86 -9 33 4 -11Q42 -88 105 -66'
        wing(1,-22,-.72,53-q.sway*25,q.a,violet,4,1)
        wing(-59,5,-.61,21-q.sway*18,q.a,violet,4,1)
        spine(d,39,3,violet,q.c,mint,0)
        with tr(tip,47+34*q.sway,1,rot=q.sway*24):
            for j in range(3+r):
                with tr(0,14*j):
                    shape('M-11 -6Q0 -12 12 -6L9 8Q1 13 -10 7Z',G)
            bell(0,13*(3+r),1.31)
        with tr(-17,-14,1,rot=9+q.sway*27):
            wing(-66,16,.84+.024*r,-24,q.a,violet,5+r,1)
            wing(10,-5,.93+.067*r,44,q.a,violet,5+r,2 if r>1 else 1)
            for j in range(3+r):blade(-23-j*5,8,.48+j*.064,-4-j*21,G if j%2 else mint,violet,2)
            jewel(0,0,12,mint)
        with tr(93,-62,1,rot=q.p*-13+q.h*19+q.s*9):
            d='M-10 18Q-42 -3 -23 -31Q8 -62 68 -43Q125 -23 118 -7L77 26Q41 42 12 31Z'
            shape(d,grad(22,-45,49,38,q.a,violet,q.c))
            shape('M30 25L94 -14 119 -8Q120 32 30 36Z',V,D,2.5)
            eye(54,-11,1.24,mint,1,-13,'almond')
            O(105,-15,3.8,D)
            L('M90 12Q116 9 141 13L157 20 M142 13L157 6',Rb,3.8)
            for j in range(2+r):blade(-6+j*12,-18-j*4,.44+j*.06,-49+j*13,mint,q.b,0)
            jewel(-2,1,12,G)
            if r:charm(-5,5,.86,mint,q.sway*15)
            if r>=2:horn(46,-38,.58,r*9,G,2)
            if r==3:
                for j in range(3):
                    with tr(24+j*20,35+q.wave(j)*8,.93):
                        bell(0,0,1.02)
                        if q.flare>0:O(0,18,19+q.flare*16,None,a(mint,.87),2)
        if r==3:spangles(3,-30,201,140,11,mint,.3*q.arc,12)

@paints(26)
def drought():
    """One horned head branching naturally into two independent tails."""
    r=q.r;sun='ffbd40';red='e6401a';maroon='661427'
    with tr(0,-77-q.s*6):
        for s in SIDES:
            with tr(0,0,s,1):
                a1=q.wave(s*1.13)+s*q.arc
                px=173+q.k*s*14;py=-138+a1*31
                d=f'M{px} {py}C243 -22 166 83 77 41C-2 2 47 -62 18 -122'
                spine(d,54,1,red,maroon,sun,3)
                with tr(px,py,1,rot=-28+15*a1):
                    blaze(0,0,.79+.09*r+.15*q.flare,4)
                    if r:
                        for j in range(r):blade(0,0,.66-.067*j,44+j*27,sun,red,2)
                if r>=2:
                    for j in range(3):
                        with tr(75+j*33,34+9*sin(j)):
                            jewel(0,0,8,sun)
                            if r==3:charm(0,0,.71,red,q.sway*8)
        with pivot(0,-95,q.s*9+q.arc*12,dy=17*q.p-12*q.h):
            if r>=2:
                O(0,-154,96,radial(-7,-162,98,'ffe8af',sun,red),D,3)
                O(0,-154,86,None,V,3)
                for j in range(12):
                    h=pi*j/6
                    spark(89*cos(h),-154+89*sin(h),8,V)
            for s in SIDES:
                with tr(0,0,s,1):
                    for j in range(4+r):
                        blade(58,-139+j*9,.65+.041*j,39+j*13+q.wave(j)*6,sun if j%2 else red,maroon,2)
                    horn(45,-175,.72+.075*r,13,G,1)
            shape('M-80 -131Q-67 -195 0 -202Q83 -196 89 -146L73 -96Q77 -68 3 -55Q-68 -60 -76 -91Z',grad(0,-198,0,-61,red,q.b,maroon))
            for s in SIDES:
                eye(4+42*s,-130,1.3,sun,-s,s*11,'fierce')
                with tr(0,0,s,1):
                    L('M12 -150L45 -175 78 -164 M58 -103L86 -121',G,5)
            with tr(4,-90,1,1+.62*q.h):
                shape('M-43 4Q-8 -6 42 3Q18 40 -24 34Z',maroon)
                for s in SIDES:
                    with tr(0,0,s,1):shape('M14 1L37 2 29 28Z',V)
                L('M3 15L4 47 15 64 M4 47L-8 65',red,6.3)
            shape('M-36 -99Q-22 -129 3 -114Q43 -125 46 -90Q3 -74 -39 -88Z',grad(0,-113,2,-82,sun,red))
            for s in SIDES:O(2+18*s,-98,4.3,maroon)
            drop(3,-161,11,sun)
            if r:blaze(1,-183,.57+.11*r+q.flare*.18,11)
            if r==3:
                for j in range(5):
                    blaze(-32+j*16,-186,.69+.08*(1-j%2),j*20-30)
                jewel(0,-191,13,sun)
        if r==3:spangles(-2,-138,219,127,13,G,.23*q.sway,10)

@paints(29)
def elephant_eater():
    """A massive snake coiled around the weathered stone of the Gu drum tower."""
    r=q.r;z='123846';jade='31916e';light='a3e08f';gold='ffc462'
    with tr(-15,-10,rot=q.k*1.5):
        with tr(-117,0,1,rot=-8*q.k+4*q.arc):
            d=f'M-34 -119Q-147 {-151+14*q.s} -133 -39Q-94 -8 17 -46'
            spine(d,55,0,jade,z,gold,0)
            if r:blaze(-136,-49,.73+q.flare*.18,-22,'bfffa7',jade,z)
        pillar(-86,-13,.91+.05*r)
        for j in range(3):
            y=-43-j*55+q.wave(j)*6
            d=f'M32 {y-22}Q-219 {y-87} -155 {y-18}Q-93 {y+11} 29 {y}'
            spine(d,64-j,2,jade,z,light,0)
            if r>=2:
                jewel(-99,y-6,10+j,gold)
                if r==3:charm(-99,y+2,.64,jade,q.sway*11)
        with pivot(19,-79,7*q.k+12*q.arc,dy=q.p*18):
            spine('M4 -48C145 -57 10 -214 83 -208',83,1,jade,z,light,3 if r else 0)
            with tr(75,-207,1,rot=7*q.s-13*q.p+8*q.h):
                if r>=2:
                    for j in range(4):blade(14+j*8,-40,.82-j*.08,-38-j*18,light,z,0)
                with pivot(25,22,21-16*q.p+15*q.h):
                    d='M-16 6Q64 -5 171 3L156 43Q93 80 -16 30Z'
                    shape(d,grad(0,7,0,52,light,jade,z))
                    shape('M8 15Q64 2 167 8Q149 49 95 42L38 30Z','6d2431')
                    for j in range(4):
                        with tr(75+j*18,34-j*1.4):shape('M-7 3L1 -19 6 4Z',V,D,2)
                    leaf(42,16,136,33,11,'f36a61',6)
                shape('M-41 -11Q-23 -97 77 -72Q143 -62 177 -21L168 17Q120 -1 24 32Q-38 62 -41 -11Z',grad(2,-77,22,29,light,jade,z))
                eye(71,-26,1.33,gold,1,-8,'fierce')
                L('M3 19L34 -9 M-16 11L9 -9 M-20 -8L-1 -24 M119 -25L178 -14',gold,3.4)
                E(159,-16,7,4,z)
                for j in range(2):
                    with tr(118+j*30,7,1-j*.25,rot=8-j*16):
                        shape('M-10 1L14 0Q11 33 -11 44Q-2 24 -10 1Z',V)
                if r:
                    horn(58,-66,.77+.1*r,-32,G,1)
                    jewel(23,-40,11,G)
                if r==3:
                    strand('M7 -52L-17 25',G,8)
                    charm(-13,18,1.13,light,q.k*15)
                    for j in range(3):jewel(11-j*8,-44+20*j,7,'de4f37')
        if r==3:spangles(-35,-134,191,114,12,G,.26*q.sway,10)


def tower(x,y,k=1,tiers=2):
    with tr(x,y,k):
        for j in range(tiers):
            h=1-j*.14
            with tr(0,-31*j,h,h):
                shape('M-28 0L-29 -35 29 -38 28 0Z',grad(-27,2,29,-15,'8c302e','e2683d','7e2e2d'))
                for u in (-17,0,17):L([(u,-2),(u,-27)],V,5)
                shape('M-54 -38Q-17 -25 0 -62Q16 -28 57 -39Q46 -15 2 -24Q-39 -19 -54 -38Z',grad(0,-57,0,-29,M,'164f66'))
                L('M-43 -32Q-6 -26 0 -48Q19 -28 45 -31',G,3)
        strand([(0,-31*tiers-8),(0,-31*tiers-49)],G,4)
        jewel(0,-31*tiers-46,7,G)

@paints(20)
def palace_mirage():
    """Finned, bearded shen carrying a mirage of a flooded city on its back."""
    r=q.r;ice='99f9dd';blue='286691';teal='4166a3'
    with tr(0,-85-7*q.s,rot=q.k*2):
        # A floating lantern-lit silhouette resting on a curved back.
        tower(-91,-134,.91+.07*r,2+r//2)
        if r:tower(-152,-112,.71+.08*r,1+r//2)
        if r>=2:tower(-34,-124,.91,2)
        if r==3:
            silk(-92,-269,.69,4+q.k*11,'eb5a33',G,2)
            for j in range(3):lamp(-152+j*48,-110+12*sin(j+q.t),.73)
        with pivot(-201,-26,16*q.sway):
            spine('M-199 -18Q-268 67 -270 -78',41,1,blue,teal,ice,0)
            for j in range(3+r):blade(-270,-77,.81-j*.04,-74+j*26,ice,blue,3)
        d='M-222 7Q-221 -99 -149 -128Q-17 -179 59 -65Q103 28 163 4Q33 98 -44 55Q-132 38 -176 60Z'
        shape(d,grad(-21,-148,-61,69,ice,blue,'133450',ice))
        with clip(d):
            scales(-175,-104,9,6,1.26,5,ice,1.7)
            P('M-203 63Q-148 -18 -63 2Q48 27 70 -45L189 1 122 87 -174 75Z',grad(-159,-11,39,55,'cfead7','64d3cf',blue))
            L('M-212 35Q-162 -26 -69 -8Q23 5 74 -46',G,4)
        with tr(-78,-43,1,rot=14*q.sway):
            for j in range(4+r):blade(-9*j,4,.74+j*.01,-92-j*9,ice if j%2 else 'b9b6f1',blue,0)
            jewel(-3,0,13,G)
        with pivot(43,-55,11*q.arc+q.k*3,dx=q.h*15):
            spine('M-12 17Q98 41 58 -85Q37 -174 122 -173',76,2,blue,'184866',ice,3)
            with tr(108,-177,1,rot=8*q.k+7*q.h):
                for j in range(4+r):
                    blade(3,-24+j*9,.96+.06*(j%2),-35-j*13,ice,blue,3)
                if r:
                    antler(8,-44,.63+.09*r,14,G)
                    if r>=2:antler(65,-42,.8,24,'ea866b',r==3)
                d='M-32 17Q-43 -43 12 -53Q74 -71 91 -26Q165 -39 153 8Q144 55 72 34L46 49Q-12 55 -32 17Z'
                shape(d,grad(0,-43,14,48,'daffe2',ice,blue))
                eye(46,-11,1.21,G,1,-3,'soft')
                E(133,-12,7,5,q.c)
                L('M74 23Q121 32 154 9',D,3.2)
                shape('M92 24L112 22 98 43Z',V)
                feeler(114,3,.86,22+q.sway*11,G)
                feeler(85,26,-1.18,-33+q.k*9,ice)
                if r>=1:
                    for j in range(3):jewel(12-j*12,-28+16*j,5+j,G)
                if r>=2:crown(47,-52,1.06,7,'149b9b',.92,5 if r==3 else 3)
                if r==3:charm(12,39,1,'d14a39',q.sway*8)
                if q.flare:
                    orb(187,52,13+q.flare*15,ice)
                    if r>=2:tower(188,53,.41,1)
        for j in range(2+r):
            with tr(61-j*52,56+7*q.wave(j),1,rot=11*q.s):
                shape('M-63 16Q-12 20 -17 -6Q-21 -41 12 -31Q33 -21 16 -8Q6 -5 4 -13Q0 12 46 0Q0 34 -63 16Z',grad(-26,-31,16,22,'e2fff0',ice,blue),D,2.1)

@paints(45)
def time_eye():
    """A red, human-faced dragon looking through the wheel of daylight."""
    r=q.r;red='d4301c';dark='60152d';gold='ffb23c';pale='fff2da'
    with tr(0,-178):
        # Independent zodiac clock, revolving flame and closed night eyes.
        with tr(rot=9*q.k+q.arc*29):
            O(0,0,158,grad(-122,-79,143,44,'281e4e','4e3157','dc633a',gold),D,4)
            O(0,0,142,None,G,4);O(0,0,150,None,G,1.5)
            for j in range(12):
                with tr(rot=j*30):
                    L('M0 -137L0 -120',G,3)
                    if r:jewel(0,-147,8,red if j%2 else gold)
                    if r>=2:blade(0,-153,.42+.1*(j%2),17,gold,red,2)
            spangles(-55,-54,92,68,11,V,q.k*.35,9)
        with tr(0,8,rot=-6*q.s):
            d='M-62 -42C-165 -66 -164 124 -17 132C130 144 152 8 90 -31Q0 -88 5 -14'
            spine(d,64,3,red,dark,gold,3)
            for j in range(3+r):blaze(-94-j*9,-43-j*6,.78-.04*j,-23-j*15+q.k*6)
        with tr(11,-37+q.s*8+q.h*11,rot=q.k*4+12*q.arc):
            for s in SIDES:
                with tr(0,0,s,1):
                    for j in range(3+r):
                        blaze(43+j*6,-34+j*15,.65+.058*j,36+j*22+6*q.wave(j),gold,red,dark)
                    horn(57,-53,.86,37,gold,1)
            d='M-70 -45Q-36 -99 27 -82Q86 -72 75 -8Q70 53 6 73Q-71 42 -70 -45Z'
            shape(d,grad(-51,-44,37,55,'ed8066',pale,'ffe1aa'))
            for s in SIDES:
                with tr(5,1,s,1):
                    P('M15 -1Q42 -24 74 -21L61 1 42 15 29 10Z',red)
                    eye(36,2,.84,gold,-1,5,'closed' if q.h<.5 else 'fierce')
                    L('M41 21L66 4 M40 26L52 21',red,3.4)
                    if r>=2:charm(65,8,.84,red,-q.s*14)
            L('M2 17L-1 25 7 25 M-7 36Q6 41 17 34',dark,2.7)
            with tr(4,-42,1+.22*q.flare,rot=-86+5*q.s):
                eye(0,0,1.19,gold,1,0,'almond')
            with tr(4,-108,rot=5*q.s):
                blaze(0,34,.72+.085*r+.13*q.flare,17)
                if r:
                    for j in range(3+r):blade(0,20,.5+.05*j,j*23-43,red,dark,2)
                    orb(0,14,14+.8*r+q.flare*9,gold)
                if r==3:
                    O(0,11,39,None,G,3.3)
                    spangles(0,11,46,51,8,G,q.arc*.4,10)
            if r>=1:
                for j in range(3):jewel(5,52+12*j,4+j,red)
            if r==3:
                for s in SIDES:
                    with tr(6,0,s,1):silk(54,52,.87,-43+9*q.s,red,G,0)
        if r==3:spangles(0,-28,223,196,19,G,q.sway*.28,12)

def talon(x,y,k=1,angle=0):
    with tr(x,y,k,abs(k),angle):
        d='M-16 -23L21 -21Q17 25 58 34L47 67Q-11 68 -16 -23Z'
        shape(d,grad(0,-8,40,60,q.a,q.b,q.c))
        strand('M21 27L10 57',G,9)
        for j in range(3):
            with tr(47,37+12*j,.87,rot=j*17):
                shape('M-7 -6Q27 -23 40 8Q13 1 5 17L-9 12Z',V,D,2.5)

@paints(50)
def winged_rain():
    """Gold and turquoise rain dragon diving with antlers and four outstretched claws."""
    r=q.r;gold='fbd073';bronze='a3482b';aqua='36cabc';teal='116576'
    with tr(0,-169+9*q.s,rot=5*q.k+q.arc*8):
        wing(-3,-17,-.83-.09*r,-19-23*q.sway,aqua,teal,6,1)
        talon(-97,6,.74,12+q.k*17)
        talon(89,-2,.89,-27-q.k*17)
        d=f'M{-257+q.s*9} {-102-q.sway*20}C-193 -199 -137 -47 -207 16Q-252 68 -167 85Q-44 101 26 -40Q55 -127 147 -69'
        spine(d,66,0,'e7a345',bronze,aqua,2)
        with tr(-258+q.s*9,-102-q.sway*20,1,rot=-13*q.sway):
            for j in range(3+r):blade(0,4,.88-.057*j,-87+j*23,aqua if j%2 else G,teal,1)
        talon(-98,50,1.04,31+q.k*21)
        talon(41,-26,1.27,-18+q.k*13-28*q.h)
        with tr(2,-30,rot=3+24*q.sway):
            wing(-9,0,1.26+.13*r,18,aqua,teal,8+r,2 if r>=2 else 1)
            for j in range(3+r):
                blade(-2-j*11,0,1.11-j*.05,-27-j*12,gold,bronze,1)
            if r>=2:
                for j in range(2+r):
                    blade(-51-6*j,-16*j,1.15-j*.058,-14-11*j,G,teal,2)
            jewel(-6,-3,19,aqua)
        with pivot(123,-70,7*q.s+14*q.arc,dx=17*q.h):
            with tr(151,-77,1.29,rot=4):
                for j in range(5+r):
                    blade(-9,-38+j*10,.95-j*.03,-32-15*j,aqua if j%2 else gold,teal,1)
                antler(-11,-33,.84+.12*r,-8,G)
                antler(41,-37,.63+.07*r,14,G)
                maw(10,3,1.2,-3)
                shape('M65 1Q79 -31 125 -13L139 16Q91 2 71 17Z',grad(68,-18,91,20,G,bronze))
                E(115,-2,5,3,D)
                L('M-21 -23L19 -11 71 -26',aqua,5.2)
                feeler(100,2,-1.1,-12+9*q.k,aqua)
                feeler(85,5,.79,21+12*q.k,G)
                if r:
                    horn(75,-27,.71,23,G,2)
                    jewel(22,-44,9,aqua)
                if r>=2:charm(-9,29,.94,aqua,q.sway*12)
                if r==3:
                    crown(33,-67,1.05,-8,aqua,1,5)
                    silk(-4,37,.92,-19+8*q.k,aqua,G,1)
        if r>=2:
            for j in range(5):drop(9+j*39,95+18*sin(j+.6*q.sway),7+j,aqua)
        if r==3:spangles(39,-69,322,195,18,G,.29*q.sway,12)

@paints(54)
def nine_rivers():
    """Xiangliu's nine necks are bent and timed independently."""
    r=q.r;f='82f5d6';teal='13818e';navy='173259';gold='f6bc58'
    with tr(0,-41-q.s*5,rot=q.s*2):
        for side in SIDES:
            with tr(0,0,side,1):
                d='M-30 -16Q132 -91 192 -33Q220 25 35 8'
                spine(d,53,2,teal,navy,f,0)
        for n in (4,3,2,1,0):
            for s in (SIDES if n else [1]):
                i=n*s
                wave=q.wave(1.5*i)
                x=i*59+wave*11+(9-abs(i))*q.arc*3
                y=-284+n*n*11.2+13*q.wave(i)-q.h*10+q.p*22
                if not n:y+=99
                d=f'M{i*27} -23Q{i*51+q.s*17:.4f} {-67-11*(n%2)} {i*54+24*s} {(y-8)*.64}Q{x+s*17} {y+10} {x:.4f} {y:.4f}'
                spine(d,34 if n else 56,1,teal,navy,f,0)
                with tr(x,y,(-1 if i<0 else 1)*(.59 if n else 1.05),.59 if n else 1.05,rot=s*(5*wave+n*2+10*q.arc)):
                    for j in range(2+min(r,2)):
                        blade(-16,-17+j*14,.55,-37-23*j,f,teal,1)
                    maw(0,0,.88,4)
                    if r or n==0:horn(18,-34,.5+.1*r,4,G,2)
                    if r>=2:jewel(-7,-23,8,G)
                    if r==3 and n:charm(18,31,.86,teal,14*wave)
                    if n==0:
                        if r:crown(11,-51,1.05,0,teal,.8+.21*r,3 if r<3 else 5)
                        if r>=2:
                            for j in range(-1,2):drop(24*j,50-j*j*6,8,gold)
                        if q.flare:orb(121,29,13+12*q.flare,f)
        for s in SIDES:
            with tr(0,0,s,1,rot=3*q.k):
                shape('M-3 -27Q59 -80 125 -35Q217 9 253 -96Q282 -26 219 8L242 5Q177 61 54 21Z',grad(126,-62,136,39,V,f,teal,navy))
                L('M43 -18Q170 31 234 -37 M147 -17Q209 5 242 -69',V,2.6)
                if r>=2:
                    for j in range(r):fish(177+j*27,-25-j*25+q.wave(j)*6,1.12,j*19-43,G)
        lotus(0,-12,1.03,f,7,q.k*11)
        if r==3:spangles(0,-108,284,191,18,V,q.arc*.3,13)
