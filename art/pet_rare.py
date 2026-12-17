from pet_brush import *
from pet_spirit import lotus

def dipper(x,y,k=1,angle=0,f='fff7cb'):
    with tr(x,y,k,rot=angle):
        points=[(-66,-21),(-37,-18),(-23,-1),(1,4),(23,27),(63,23),(68,-4),(1,4)]
        L(points,f,2.4)
        for j,(u,v) in enumerate(points[:-1]):spark(u,v,9 if j%2 else 6,f)

def constellations(x,y,r,amount,angle=0,f=V):
    with tr(x,y,1,rot=angle):
        for j in range(amount):
            with tr(rot=360*j/amount):
                spark(0,-r,5+4*(j%3),f if j%2 else q.a)
                if j%4==0:
                    L([(0,-r-19),(0,-r-8)],f,1.8)
                    jewel(0,-r-20,4.8,f)

@paints(61)
def stillness():
    """An empty hood whose face holds a chart instead of features."""
    r=q.r;dusk='212242';f='dcd3ff';violet='7150a5';white='fffaf2';gold='ffe5aa'
    with tr(0,-160+9*q.s,rot=2*q.s):
        with tr(rot=q.k*12+q.arc*48):
            for s in SIDES:
                with tr(0,0,s,1):
                    d='M12 -149C166 -131 212 45 36 148'
                    L(d,D,11);L(d,f,6)
                    jewel(36,148,8.4,gold);jewel(12,-149,6.3,gold)
                    if r>=1:
                        L('M55 -147Q166 -113 169 7 M160 40Q144 105 67 142',gold,3)
            constellations(0,0,151,8+r*4,q.sway*9,gold)
            if r>=2:
                for j in range(4):
                    with tr(rot=j*90):
                        blade(0,-146,.43+.1*r+q.flare*.09,7,white,violet,2)
                        jewel(0,-148,11,violet)
        if r>=2:
            for s in SIDES:
                with tr(0,0,s,1):
                    silk(9,17,.86,-18+q.s*11,'8ab7d5',white,1)
        # The lower folds trail independently while the shoulders lift.
        for s in SIDES:
            with tr(0,0,s,1):
                with pivot(0,-32,8*q.k+q.arc*11):
                    d='M7 -21Q28 -49 62 -32Q73 34 124 81Q88 104 70 84L73 98Q26 103 -12 65Z'
                    shape(d,grad(10,-13,84,112,f,violet,dusk))
                    L('M26 72Q67 74 93 65 M89 88L103 82',gold,2.4)
                    if r:charm(97,82,.72,violet,16*q.sway)
        with pivot(0,36,-6*q.s+q.arc*8,1,1-.1*q.p+.05*q.h):
            shape('M-91 65Q-63 16 -78 -12Q-91 -77 0 -127Q85 -76 77 -15Q72 34 87 67Q-12 117 -91 65Z',grad(-19,-107,59,69,white,f,'ae95ea',violet))
            d='M-62 54Q-37 11 -50 -20Q-61 -55 0 -104Q60 -52 56 -27Q49 10 65 54Q7 80 -62 54Z'
            shape(d,grad(0,-94,8,66,dusk,dusk,'372e72',violet),white,3)
            with clip(d):
                spangles(0,-6,55,71,16,gold,q.sway*.31,7)
                dipper(6,21,.65,-9,gold)
            with tr(2,-30,1+.19*q.flare,rot=26*q.k+q.arc*65):
                O(0,0,32,None,f,2)
                for s in SIDES:
                    with tr(0,0,s,1):
                        L('M4 -17L17 -34 23 -10 41 0 23 10 15 32 2 16',gold,1.9)
                        jewel(35,0,4.6,gold)
                orb(0,0,12+10*q.flare,'aa97ff',.6)
                spark(0,0,28+q.flare*11,white)
            if r:drop(0,-100,9,gold)
            if r==3:
                for s in SIDES:
                    with tr(0,0,s,1):
                        for j in range(3):blade(31+j*7,-79+j*6,.77+.1*j,31+13*j,f,'514786',2)
                        jewel(34,-78,9,gold)
            for j in range(-2,3):
                drop(22*j,78-j*j*3,5+int(j==0)*7,gold if j else f)
        # Cloth sleeves open like paper fans rather than rigid sticks.
        for s in SIDES:
            with tr(39*s,-12,s,1):
                with tr(rot=-10*q.wave(s)+18*q.p-47*q.h):
                    shape('M-5 -11Q26 -31 56 -8L104 35Q78 69 43 66L6 17Z',grad(9,-13,36,71,f,white,violet))
                    L('M52 54L92 26 M46 48L84 18',gold,2.5)
                    with tr(77,47,rot=12*q.k+36*q.arc):
                        orb(5,-2,10+2*r+q.flare*8,'d1abff')
                        if r>=2:spark(5,-2,26,white)
        if r==3:spangles(0,0,196,192,19,gold,.26*q.sway,10)

@paints(62)
def hollow_mulberry():
    """A walking ancient stump. Star dust lives in the hollow and follows a cane."""
    r=q.r;bark='794831';root='412c38';mint='76d3ac';leafgreen='27726a';dust='fff5b9'
    for s in SIDES:
        with tr(42*s,-49,s,1):
            with pivot(0,0,19*q.gait*s-q.arc*9,dy=-max(0,q.s*s)*16):
                shape('M-21 -9L16 -6Q17 14 45 22L28 27Q42 34 57 34Q48 52 -19 46L-9 31Z',grad(-14,10,40,48,bark,root))
                L('M-3 9L7 29 18 36',G,2.8)
                leaf(9,22,35,-1,9,mint,-4)
    with tr(7*q.s,-118-6*q.breath,rot=4*q.k+7*q.arc):
        with pivot(-55,-36,5*q.k+q.arc*11):
            # Knotted bough supporting the new crown of leaves.
            strand('M-44 -12Q-134 -65 -111 -147L-119 -188M-115 -135L-172 -157 -175 -189',bark,23)
            for j in range(3+r):
                with tr(-128+j*22,-164-9*(j%2),1,rot=-54+j*24+7*q.wave(j)):
                    d='M0 0Q-42 -49 -5 -101Q40 -35 0 0Z'
                    shape(d,grad(0,-86,12,-14,dust,mint,leafgreen))
                    L('M0 -7L-4 -86 M0 -35L-18 -58 M-2 -56L11 -70',G,2.1)
            if r>=1:
                for j in range(2+r):
                    x=-179-j*10;y=-153-j*9
                    leaf(x+18,y+12,x-31,y-28,27,mint if j%2 else dust,4)
                    jewel(x,y,9+j,'df7c62')
            if r>=2:lamp(-173,-144,1.24)
            if r==3:
                dipper(-155,-222,.79,q.s*6,dust)
                for j in range(3):lotus(-99-j*41,-228-j*11,.62,mint,5,34,q.k*12)
        shape('M-89 -128Q-58 -111 -9 -105L59 -153L92 -51Q130 18 73 34L103 62Q68 82 14 54Q-40 72 -96 52L-72 32Q-113 -32 -89 -128Z',grad(-101,-58,87,1,root,bark,'bd9460',bark))
        shape('M-89 -128Q2 -100 59 -153Q-13 -170 -89 -128Z',grad(-47,-110,-26,-148,'e6b873','895640'))
        L('M-68 -127Q-21 -137 28 -145 M-43 -135Q-17 -136 3 -136',G,2.6)
        for j in range(3):
            with tr(-77+j*16,-94+.3*j):
                L('M0 0Q-7 68 22 126 M-1 34L13 65',root,3.6)
        with pivot(10,-22,-8*q.k):
            d='M-32 -17Q-61 -88 10 -109Q75 -111 82 -40Q92 28 21 32Q-21 29 -32 -17Z'
            shape(d,grad(-26,-51,26,29,root,'956d46'),root,3.5)
            with clip(d):
                for j in range(3):
                    E(23,-36,54-5*j,63-6*j,None,G if j%2 else root,3)
                E(24,-38,41,50,grad(17,-84,17,12,'112132','19424c','368275'),root,3)
                spangles(24,-43,40,47,14,dust,q.sway*.21,6)
                dipper(22,-54,.48,32,mint)
                glow(22,-26,40,dust,.36)
                for s in SIDES:E(31+s*15,-28,5,10*q.eyes,dust)
                L('M25 -13Q31 -7 37 -14',mint,2.8)
        with pivot(-73,-48,11*q.gait+23*q.arc):
            strand('M-75 -41L-119 -15 -105 34',bark,20)
            for j in range(3):leaf(-105,34,-131+j*28,51+10*(j%2),14,mint,5)
        with pivot(76,-31,13*q.sway-14*q.h):
            strand('M81 -35L111 7 150 -13',bark,18)
            with tr(149,-14,rot=5*q.k+21*q.h-19*q.p):
                strand('M-3 118L7 -91Q49 -129 16 -166Q-34 -186 -39 -131Q-33 -107 -13 -120',bark,12)
                orb(-7,-139,14+3*r+q.flare*6,mint)
                if r:charm(27,-152,.9,'db5f35',9*q.sway)
                if r>=2:
                    for j in range(3):blade(-15,-171,.4+.12*j,-42+37*j,mint,leafgreen,0)
                if r==3:
                    constellations(-7,-139,48,8,q.s*25+q.arc*60,dust)
                    glow(-7,-139,106,dust,.27*q.flare)
            jewel(83,-36,9,mint)
            jewel(151,-14,14,mint)
        if r:
            strand('M-67 7Q-1 58 79 18','64ae86',9)
            for j in range(8):jewel(-58+j*18,15+20*sin(j*.42),4.2,dust)
            if r>=2:charm(9,35,.84,'d16755',11*q.sway)
        if r==3:spangles(-13,-101,180,161,13,dust,q.sway*.38,10)

@paints(63)
def void_whale():
    """A celestial whale curls into a revolving sky, lights reflected in its baleen."""
    r=q.r;night='272450';f='f2e0ff';cool='85dbef';gold='ffdea1';indigo='525499'
    with tr(0,-198+q.s*10,rot=q.k*5+q.arc*4):
        if r:
            with tr(rot=q.k*11+q.arc*47):
                O(0,0,163,None,'e8d9ff',2.7)
                constellations(0,0,165,12+r*4,13,gold)
                if r==3:
                    for j in range(7):
                        with tr(rot=j*360/7):
                            blade(0,-165,.51+.11*(j%2)+.14*q.flare,17,gold,indigo,2)
        # Upper body is open inside, showing the playable backdrop.
        with pivot(-52,39,6*q.sway,1,1+.04*q.s):
            d='M-67 134C-203 69 -158 -150 -3 -148C131 -151 188 -12 104 82L85 66C122 -34 68 -84 5 -79C-81 -74 -114 25 -13 46Z'
            shape(d,grad(-67,-124,77,67,'aecfff',indigo,night,'9a8eca'),D,4)
            with clip(d):
                for j in range(4):
                    E(4,2,143-j*9,138-j*12,None,a(cool,.43-j*.07),2)
                spangles(1,-13,130,132,31,gold,.12*q.k,10)
                dipper(4,-111,.68,-16,f)
                for j in range(16):
                    with tr(0,0,1,rot=j*22.5):
                        spark(4,-119,10+3*(j%2),f)
            with tr(100,66,1,rot=-17+22*q.sway):
                for s in SIDES:
                    with tr(0,0,s,1):
                        shape('M-8 -4Q12 -54 86 -39Q57 -17 49 14Q19 35 -8 0Z',grad(82,-36,10,27,f,indigo,night))
                        leaf(1,1,75,-31,5,gold,-14)
                        if r>=1:jewel(46,-16,7,cool)
        # A blunt snout and independently flapping pectoral fins.
        for s in SIDES:
            with tr(67*s,90,s,1):
                with tr(rot=-16+22*q.s-32*q.h+16*q.p):
                    d='M-11 6Q32 -51 87 -32Q146 -13 195 -62Q159 45 72 44Q29 44 -11 6Z'
                    shape(d,grad(120,-38,61,46,f,'a599d4',indigo,night))
                    L('M13 6Q44 -15 95 -10L130 -12 153 -20 M61 -10L85 14 M92 -10L102 -22',gold,2.4)
                    for j in range(4):spark(47+j*29,-8+4*sin(j*2),6,cool)
                    if r>=2:
                        for j in range(3):blade(40+j*20,24,.42+j*.1,133-j*18,cool,indigo,2)
        with pivot(0,91,-6*q.sway,1+.08*q.h,1-.13*q.p,dy=8*q.h):
            for j in range(-3,4):
                with tr(24*j,130-j*j,1,rot=q.wave(j*.5)*13+q.arc*20):
                    if r>=1 and j%2:lamp(0,6,.73)
                    else:
                        strand('M0 0L0 46',cool,2.5)
                        drop(0,45,7,gold)
            d='M-119 111C-128 4 -45 20 3 28Q78 25 109 84C139 146 -14 186 -119 111Z'
            shape(d,grad(-32,25,18,138,indigo,night,'443779'),D,3.2)
            spangles(0,85,106,45,12,f,.2*q.k,7)
            shape('M-101 104Q10 80 104 103Q-7 174 -101 104Z',grad(0,95,0,147,f,'aca4e1'),D,3)
            for j in range(-3,4):
                with tr(23*j,104,1,rot=-j*7):leaf(0,0,0,27-j*j*1.5,3.7,indigo,2)
            for s in SIDES:
                with tr(79*s,83,s,1):
                    O(0,0,14,D,gold,2.6);O(1,-4,5.6,gold);O(-5,2,2.2,'ffffff')
                    leaf(-16,-8,24,-27,4.2,cool,-9)
            if r>=1:
                for j in range(-2,3):drop(23*j,53+3*j*j,6+3*(j==0),gold)
            if r>=2:
                for j in range(-2,3):
                    with tr(19*j,49,.48+.11*r,rot=j*23):
                        blade(0,0,.58,0,f,indigo,2)
                jewel(0,46,12,cool)
        if r>=2 or q.flare:
            orb(0,-19,10+4*r+16*q.flare,cool)
            with tr(0,-19,rot=q.k*13+q.arc*37):
                E(0,0,32+r*7,10,None,gold,2.5)
                if r==3:
                    E(0,0,23,50,None,cool,2.3)
                    jewel(24,0,5.6,gold)
        if r==3:spangles(0,-47,197,134,13,f,q.sway*.33,12)

def cracker(x,y,k=1,angle=0):
    with tr(x,y,k,rot=angle):
        strand('M0 -9L0 80',G,4)
        for j in range(6):
            with tr(0,j*12,1,rot=46 if j%2 else -46):
                shape('M-7 0L7 0 7 35 -7 35Z',grad(-7,0,7,0,'a41822','ff6534','bd171d'),D,2.2)
                L('M-7 4L7 4 M-7 29L7 29',G,3)
        jewel(0,0,9,q.f)
        if q.flare:
            spark(0,86,14+q.flare*11,G)
            spangles(0,86,37,34,9,G,q.arc*.7,8)

@paints(57)
def new_year_beast():
    """A lion dancer, with articulated jaw, firecrackers and a drumbeat gait."""
    r=q.r;scarlet='ee3426';gold='ffd881';jade='21dbc8';maroon='73112b';cream='fff4d8'
    lift=13*q.breath
    def foot(x,y,phase,back=False):
        v=q.wave(phase);k=q.wave(phase+pi/2)
        with tr(x,y,1,rot=18*v+(17 if back else -15)*q.arc):
            shape('M-24 -15Q-14 -34 24 -12L16 39Q46 49 35 71L-35 69Q-33 39 -24 -15Z',grad(-30,3,27,58,maroon,scarlet,maroon))
            with tr(0,47-12*max(0,k)):
                for j in (-1,0,1):E(23*j,17,17,14,cream,D,2.6)
                strand('M-29 -3L23 -6',G,10)
                curl(18,7,.52,3,scarlet,3)
    foot(-97,-90,pi,True);foot(99,-99,0)
    with tr(-3,-86-lift,rot=2*q.s+5*q.arc):
        with tr(-117,-37,1,rot=17*q.sway):
            silk(-4,-6,.76,17,scarlet,G,1)
            strand('M-8 -3Q-104 -13 -67 -88Q-39 -141 -111 -136',scarlet,22)
            for j in range(4):
                with tr(-108,-138,1,rot=j*90):
                    O(0,-19,27,cream,D,2.8)
                    curl(14,-10,.87,0,scarlet,5)
            jewel(-107,-135,22,jade)
            if r:cracker(-122,-119,.86,15*q.sway)
        shape('M-152 26Q-213 -81 -109 -113Q5 -126 86 -64L85 30Q19 47 -152 26Z',grad(-170,-26,95,-64,maroon,scarlet,maroon))
        for j in range(4):
            with tr(-138+j*31,-33-j*5,1,rot=-12):
                shape('M-8 -46L23 -36Q44 -26 13 24L-11 36Q-1 -3 -25 -1L-9 -7 -34 -17Z',grad(8,-26,6,37,scarlet,maroon),gold,3)
                curl(15,12,.84,12,cream,4.2)
        if r>=2:cracker(-126,-73,.94,18*q.sway)
    foot(-144,-87,0,True);foot(34,-85,pi)
    with tr(58+q.arc*17,-183-lift+22*q.p-10*q.h,rot=6*q.k+q.arc*13):
        for s in SIDES:
            with tr(82*s,-91,s,1):
                with tr(rot=q.s*7+q.arc*18):
                    shape('M-14 20Q3 -46 76 -28Q61 25 24 47Z',grad(5,-33,13,36,gold,scarlet,maroon))
                    L('M7 12Q36 -19 58 -11Q57 20 28 26',cream,4.7)
                    if r>=2:horn(4,-7,.68+.09*r,25,gold,1)
        shape('M-104 -63Q-89 -132 -18 -117Q59 -131 92 -72L114 -10Q135 42 83 74Q24 120 -77 81Q-123 66 -118 -9Z',grad(-91,-63,71,47,scarlet,'fb752b',maroon))
        for s in SIDES:
            with tr(0,0,s,1):
                for j in range(3):
                    with tr(95+j*4,-19+31*j,.84,rot=j*16):
                        O(0,0,30,cream,D,2.8);curl(15,15,1.04,0,scarlet,6)
                with tr(59,-34,1,rot=q.k*3):
                    O(0,0,56,maroon,D,3.6);O(0,0,52,scarlet,G,4.2)
                    O(0,0,40,cream,D,3.5)
                    O(1,1,31,jade,D,3.7);O(0,-4,24,D)
                    O(7,-14,10.5,V);spark(-8,8,11,V)
                    P('M-48 -15Q-28 -85 58 -60L44 -42 68 -37Q12 -39 -48 -15Z',cream,D,3.4)
                    L('M-37 -30Q16 -74 50 -48',G,3.6)
                if r>=1:charm(108,18,1,jade,8+q.sway*14)
                if r==3:cracker(122,15,1.06,-24+q.k*8)
        with pivot(0,43,3*q.sway,dy=18*q.h-6*q.p):
            shape('M-72 37Q-4 13 81 36Q87 98 -7 98Q-72 94 -72 37Z',maroon,D,3.6)
            shape('M-50 38L-16 37 -41 68Z M51 38L18 36 44 68Z',cream)
            P('M-34 78Q0 57 41 74Q4 102 -34 78Z','fb6371')
            L('M-75 59Q-8 121 82 61',gold,10)
            for j in range(-4,5):
                with tr(16*j,96-j*j*1.4,1,rot=6*j+4*q.s):
                    leaf(0,-7,0,36+4*cos(j),15,cream,7)
        shape('M-91 30Q-73 4 -33 13Q-6 -8 23 7Q66 -1 90 36L67 34Q19 59 -20 47Q-68 51 -91 30Z',cream,D,3.4)
        for s in SIDES:curl(84*s,31,s*.94,0,scarlet,5)
        shape('M-30 12Q-13 -3 7 1Q45 -10 45 15Q41 36 9 39Q-31 34 -30 12Z',grad(0,2,0,36,scarlet,maroon))
        for s in SIDES:E(9+s*16,17,6,4,D)
        horn(0,-105,.64+.1*r,-16,G,2)
        if r>=1:
            for j in range(3+r):
                h=j-(2+r)/2
                with tr(26*h,-107+4*h*h,1,rot=h*19+q.k*5):
                    if r==3:blaze(0,-18,.47+q.flare*.17,8)
                    lotus(0,0,.59,jade if j%2 else scarlet,6)
        jewel(0,-77,27,jade)
        if r>=2:spangles(0,-53,154,125,13,G,q.sway*.25,11)

@paints(58)
def moon_toad():
    """Three-legged toad measures its jumps by the osmanthus moon it cradles."""
    r=q.r;leafgreen='234b48';lime='85bf6a';pale='fff4c4';flower='ffa065';jade='4d9c86'
    lift=q.breath*24+36*q.h
    with tr(0,-59-lift,rot=q.k*3+q.arc*3):
        if r:
            with tr(-43,-113,1+.065*r):
                moon='M-31 -128C-164 -111 -173 55 -56 84C35 111 106 51 104 -31Q81 61 4 44Q-116 32 -31 -128Z'
                shape(moon,grad(-60,-119,23,60,pale,'ffc463','e48847'))
                L('M-50 -111Q-169 -31 -82 56',V,3)
                if r>=2:
                    with pivot(-92,17,5*q.sway):
                        strand('M-75 52Q-171 -57 -112 -155L-130 -181M-123 -121L-174 -157M-129 -89L-100 -129M-107 -144L-94 -165',leafgreen,11)
                        for j in range(4+r):
                            x=-117-38*sin(j*1.3)-j*4;y=-123-11*j
                            leaf(x,y,x+33*(-1 if j%2 else 1),y-41,19,lime,4)
                            lotus(x,y,.36+.06*(j%2),flower,5,j*42)
                if r==3:spangles(-82,-68,119,111,11,G,q.sway*.37,11)
        # Visible off-centre third hind foot, two arms around the pearl.
        with pivot(-103,17,-13*q.gait+q.arc*16,dx=-19):
            shape('M-47 47Q-102 66 -171 43L-127 29Q-180 -55 -114 -71Q-62 -92 -38 1Z',grad(-97,-80,-154,37,lime,leafgreen))
            L('M-117 31Q-54 13 -97 -32 M-156 -17Q-131 -28 -130 -50',G,3.2)
            for j in range(3):
                strand([(-131,34),(-165-9*j,18+j*17)],jade,10)
                jewel(-165-9*j,18+j*17,9,pale)
        with pivot(0,33,0,1+.06*q.p,1-.16*q.p+.06*q.h):
            d='M-126 -57Q-154 -101 -112 -140Q-40 -199 72 -154Q147 -123 122 -55Q124 49 14 55Q-101 64 -126 -57Z'
            shape(d,grad(-10,-162,-4,59,'d9efa0',lime,leafgreen))
            shape('M-86 -53Q-46 -77 102 -85Q135 -9 79 26Q-26 95 -86 -53Z',grad(-1,-56,13,37,flower,pale))
            for s in SIDES:
                with tr(13+73*s,-138,s,1):
                    O(0,0,49,lime,D,3.5);O(0,-4,38,pale,leafgreen,3.2)
                    eye(-5,-4,1.54,'f59559',-s,-4,'round')
                    E(-6,52,17,7,'e87962')
                    for j in range(3):jewel(17+j*13,20,4+j,pale)
            L('M-79 -91Q-61 -72 14 -83Q107 -79 113 -101',D,4)
            for s in SIDES:E(15+s*11,-107,4,3,leafgreen)
            if r:drop(9,-140,10,G)
            if r>=2:
                with tr(6,-181,.85,rot=6*q.s):
                    for j in range(-1,2):blade(16*j,0,.54+.14*r,39*j,lime,leafgreen,0)
                    lotus(0,-7,.86,flower,5,31)
        with tr(24+q.h*24,-25-q.k*6-q.h*35):
            O(0,0,40+5*r+5*q.flare,radial(-10,-18,87,'fffdf2',pale,'ffc961','d17432'),D,2.8)
            O(-3,-1,32+5*r,None,'fffceb',2.5)
            lotus(3,0,.65,flower,5,q.s*13)
            glow(-4,-5,79,G,.23+q.flare*.39)
            if r==3:
                spangles(0,0,78,75,9,V,q.sway*.4,12)
                for j in (-1,0,1):
                    with tr(0,0,rot=120*j+q.arc*25+q.s*13):lotus(0,-71,.39,flower,5)
        for s in SIDES:
            with tr(20,-25,s,1):
                with pivot(78,-17,13*q.s+q.arc*25*s,dx=12*q.h*s):
                    shape('M68 -31Q121 -50 119 2Q119 66 8 39L32 18Q88 23 68 -31Z',grad(103,-33,86,46,lime,leafgreen))
                    for j in range(3):
                        strand([(46,31),(11+7*j,21+j*11)],lime,9)
                        jewel(11+7*j,21+j*11,6.7,pale)
                    if r>=1:strand('M55 19L65 54',G,7)

@paints(60)
def roc_of_the_north():
    """Kunpeng, ocean blue whale with an eagle beak and two enormous wings."""
    r=q.r;ink='103350';sea='14789c';aqua='8bf9f4';mist='ddf5df';orange='fa9455'
    with tr(0,-167-q.s*13,rot=4*q.k+q.arc*8):
        wing(47,-12,-.87-.16*r,-44-31*q.sway,aqua,sea,6+r,2 if r>=2 else 1)
        with pivot(-117,3,-14*q.sway):
            shape('M-84 -18Q-154 -21 -190 -64Q-202 -96 -207 -91Q-202 -69 -240 -54Q-245 16 -173 32L-112 63Z',grad(-127,-34,-181,51,aqua,sea,ink))
            with tr(-202,-64,1,rot=19*q.wave(.8)-11*q.arc):
                for j in range(2+r):
                    with tr(0,0,1-.08*j,rot=-j*28):
                        d='M8 18Q-83 30 -154 -103Q-93 -61 -61 -73Q-14 -97 8 18Z'
                        shape(d,grad(-145,-91,4,9,mist,aqua,sea,ink))
                        leaf(-128,-80,-8,4,5,G,-9)
                        if r>=1:curl(-58,-39,.94,-17,G,3)
        body='M-150 34Q-163 -47 -50 -79Q178 -169 225 -36Q258 86 68 121Q-98 138 -150 34Z'
        shape(body,grad(4,-100,18,124,sea,ink,'154d70',aqua))
        with clip(body):
            P('M-128 89Q-4 -4 141 7L239 -13 227 92 -17 161Z',grad(3,12,2,128,mist,'a2e5ea','2e86a5'))
            for j in range(6):
                with tr(19+j*26,0,1-j*.03,rot=-7*j):
                    L('M-7 13Q-41 61 8 139',sea,3)
            L('M-157 -32Q61 -28 100 -102 M-113 23L-49 31 12 12Q-8 74 -80 43',G,3)
            spangles(6,-44,127,49,12,mist,.29*q.k,10)
        with pivot(165,-9,12*q.arc+6*q.k):
            shape('M130 -35Q221 -80 266 -30L278 26Q232 -13 198 25L160 27Q196 -16 130 -35Z',grad(132,-33,255,26,V,G,'b36a40'))
            L('M206 5Q234 -23 267 4 M201 -25L215 -31',D,3.6)
            eye(141,-37,1.51,G,1,-12,'almond')
            L('M105 -58L54 -83 76 -50 50 -57Q69 -36 102 -37',aqua,6.6)
            for j in range(2+r):blade(151+j*11,-76,.83+.04*j,-51+j*12,aqua,sea,1)
            if r>=1:charm(115,2,.93,orange,11*q.sway)
            if r>=2:crown(154,-102,1.17,-9,orange,1.18,3+r//2)
        with tr(-61,-17,1,rot=11+33*q.sway):
            wing(0,0,1.32+.17*r,21,aqua,sea,7+r,1 if r<2 else 2)
            for j in range(4+r):blade(-11*j,-9,1.16-.064*j,-10-11*j,G if j%2 else aqua,ink,1)
            jewel(-10,-8,17,orange)
            if r==3:
                for j in range(3):
                    silk(-61-j*25,-60+j*19,.94,4-13*j+q.k*7,aqua if j%2 else orange,G,1)
        with tr(17,37,rot=17*q.sway):
            shape('M13 -6Q-22 9 -59 16Q-160 51 -177 131Q-130 91 -65 109Q-3 120 13 -6Z',grad(-127,128,0,0,mist,sea,ink))
            L('M-8 11Q-17 84 -127 95 M-18 6Q-48 74 -113 80',G,2.8)
            if r:curl(-32,47,.83,-26,G,3)
        if r>=2:
            for j in range(3+r):
                fish(-196+j*41,136+18*sin(.84*j+q.s),1.16-j*.09,-12+q.k*9,orange if j%2 else G)
            spangles(-72,-13,257,169,16,V,q.sway*.38,12)
