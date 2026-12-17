"""Separate sets of hand-drawn silhouettes for the main and hidden region in each chapter."""
from dataclasses import dataclass
from math import pi, sin, cos, atan2, hypot, degrees
from base import a, mix, seed, U, I, ch, tr, clip, grad, radial
from base import P, L, ln, E, O, R, T, vt, leaf, glow, spark, cream, red, gold, ink, black, ivory
from world import pagoda, maple, mountain, grass, rock, fol, lotus, bridge, lantern, roof, inn, bell, knot
from ferry import song
from actors import flame, tag
import land as l
import grotto as g

W, GW, SKY = 6912, 4320, 2688
pi2 = pi * 2

@dataclass(frozen=True)
class Theme:
    zone: int
    earth: str
    shadow: str
    accent: str
    light: str
    haze: str
    near: str
    far: str
    water: str

def select(theme, mid, rad):
    global p, z, center, radius, back, front
    p = theme
    z = theme.zone
    center = mid
    radius = rad
    back = lambda x: mid(x) - rad(x)
    front = lambda x: mid(x) + rad(x)

def rim(x, y, r, material, bright, n=24):
    """Bronze hoop with small nail heads."""
    O(x, y, r, None, ink, r * .095)
    O(x, y, r, None, material, r * .063)
    O(x, y, r - 2, None, a(bright, .56), r * .018)
    for j in range(n):
        v = j * pi2 / n
        O(x + r * cos(v), y + r * sin(v), max(1.7, r * .016), bright)

def post(x, y, h, thickness, wood, glint):
    R(x - thickness * .51, y - h, thickness, h, grad(x - thickness * .45, 0, x + thickness * .46, 0,
                                                        ink, wood, mix(wood, glint, .23), wood, ink))
    for v in (-h + 19, -31):
        R(x - thickness * .62, y + v, thickness * 1.24, 10, ink)
        R(x - thickness * .62, y + v + 2, thickness * 1.24, 3, glint)
    R(x - thickness * .84, y - 12, thickness * 1.68, 13, ink)
    R(x - thickness * .84, y - 11, thickness * 1.68, 2.5, mix(glint, ink, .42))

def hang(x1, x2, y1, y2, dip, n, mode, scale=1):
    x = lambda j: x1 + j * (x2 - x1)
    y = lambda j: y1 + j * (y2 - y1) + 4 * j * (1 - j) * dip
    L([(x(j / 60), y(j / 60)) for j in range(61)], ink, 3.4 * scale)
    L([(x(j / 60), y(j / 60) - 1.3 * scale) for j in range(61)], a(gold, .55), 1.2 * scale)
    for j in range(n):
        f = (j + .5) / n
        xx = x(f)
        yy = y(f)
        s = U(.78, 1.1) * scale
        with tr(xx, yy, s, rot=U(-6, 4)):
            if mode == 'lantern':
                lantern(0, 48 + j % 2 * 4, .7, 42)
            elif mode == 'banner':
                tone = ['8c2b24', 'bd4a28', 'cf6a2b', '116568'][j % 4]
                P('M-16 2L16 2 19 48 4 42 -4 58 -9 37 -19 55Z', tone, ink, 1.4)
                L('M-12 5L-14 43 M12 5L14 39', a(gold, .8), 1.6)
                spark(0, 19, 10, gold)
            elif mode == 'tag':
                knot(0, -4, 1.1)
                ln(0, 3, 0, 17, '7c281e', 2)
                tag(0, 19, U(.88, 1.3), U(-14, 18))
            elif mode == 'bell':
                ln(0, 0, 0, 24, red, 2.5)
                knot(0, 9, .75)
                bell(0, 34, .95)
                tail = U(28, 74)
                leaf(0, 44, tail * .3, 44 + tail, 8, 'dc2e1b', -16)
                leaf(0, 44, tail * .42, 47 + tail, 5, 'f7872f', -22)
            elif mode == 'chime':
                ln(0, 0, 0, 17, ink, 1.6)
                knot(0, 6, .66)
                h = U(45, 109)
                R(-7, 17, 14, h, grad(-7, 0, 7, 0, '422729', 'af7744', 'f8e29e', '6e4732', '281a21'))
                for d in (19, 31, h + 9, h + 14):
                    R(-8, d, 16, 3, '563929')
                    R(-8, d, 16, .9, cream)
                E(0, 17 + h, 6.5, 3.5, '1a1315', gold, 1.1)

def wheel(x, y, s):
    """Waterwheel with staggered carved paddles and a separate timber trestle."""
    with tr(x, y, s):
        dark, cedar, sun = '201c25', '87442b', 'e3a65d'
        L('M-93 125L-8 -14 94 125', dark, 23)
        L('M-93 124L-8 -14 94 124', cedar, 13)
        post(-7, 133, 155, 16, cedar, sun)
        for dx in (-11, 8):
            with tr(dx):
                rim(0, 0, 118, cedar, sun)
                rim(0, 0, 91, cedar, sun)
                for j in range(16):
                    with tr(rot=j * 22.5):
                        R(-5, -116, 10, 116, dark)
                        R(-3, -116, 5, 113, cedar)
                        ln(-2, -113, -2, -25, sun, 1.7)
                        P('M-21 -141L21 -133 18 -107 6 -107 -4 -121 -21 -121Z', cedar, dark, 2)
                        ln(-19, -139, 19, -131, sun, 2)
                        ln(-13, -128, 8, -122, a(cream, .45), 1.5)
        O(9, 2, 26, cedar, dark, 8)
        O(9, 2, 18, '30424b', sun, 3)
        O(9, 2, 8.6, 'ba8542', dark, 3)
        L('M-50 123L11 4 69 123', dark, 20)
        L('M-50 123L11 4 69 123', cedar, 12)
        L('M-53 120L9 3 66 120', sun, 2.4)
        for j in range(24):
            ux = U(-144, 99)
            v = U(112, 136)
            leaf(ux, v, ux + U(19, 92), v + 1, U(.7, 3), a('82ece0', U(.2, .63)))
        for j in range(26):
            v = U(-87, 111)
            xx = -max(33, (150 * 150 - v * v)**.5) + U(-23, 18)
            leaf(xx, v, xx - 2, v + U(9, 33), U(.9, 3.4), a('c5f3ff', U(.21, .77)))

def willow(x, y, s, mirror=1):
    with tr(x, y, s * mirror, s):
        trunk = '102838'
        for j in range(7):
            u = j * 58 - 109
            L([(12, -74), (17, -165), (u * .41, -226), (u * .85, -259), (u, -271)], trunk, 11 - j * .64)
            L([(15, -76), (21, -163), (u * .41, -222), (u * .85, -256)], a('db9959', .5), 1.3)
        P('M-79 4Q-6 -27 -7 -77L0 -169 -41 -227 -7 -220 21 -185 57 -229 36 -157 23 -96Q9 -21 75 4L5 -9 19 7 -22 -3Z',
          grad(-25, 0, 37, 0, '0e2030', '485048', '182331'), ink, 3.2)
        for i in range(12):
            x0 = U(-166, 247)
            y0 = -262 + .00073 * (x0 - 37)**2 + U(-44, 29)
            fol(x0, y0, U(43, 111), U(12, 33), ['8cab72', '547c55', '315741', '173539'], 78)
            for j in range(6):
                u = x0 + U(-57, 54)
                h = U(91, 223)
                w = U(21, 52)
                arc = lambda f: u - w * f * (1 - f) + w * f**2
                L([(arc(i / 20), y0 + i / 20 * h) for i in range(21)], '325649', 1.7)
                for k in range(13):
                    f = k / 13
                    t = arc(f)
                    d = y0 + f * h
                    leaf(t, d, t + (-1 if k % 2 else 1) * U(6, 19), d + U(23, 40), U(3, 7.5),
                         ch(['63824c', '447852', '224d45', '4c9e6a', 'aec771']), -6)

def koi(x, y, s, tone, side=1):
    with tr(x, y, side * s, s, rot=U(-8, 4)):
        P('M-52 -3Q-94 -49 -128 -37Q-113 -13 -83 4Q-109 12 -127 39Q-93 46 -53 10Z',
          grad(-91, -42, -90, 42, 'fcad51', tone, '931e29'), ink, 2)
        for k in (-1, 1):
            with tr(0, 0, 1, k):
                L('M-63 8Q-92 9 -114 37 M-64 4Q-98 10 -114 32', a(gold, .88), 2)
        P('M-23 -18Q-3 -60 38 -51L34 -21Z', tone, ink, 2.6)
        P('M-82 5Q-10 -46 57 -32Q88 -20 95 1Q80 34 33 35Q-18 37 -82 5Z',
          grad(0, -41, 0, 38, tone, 'ffdc83', tone, '7a1c23'), ink, 3)
        for i in range(6):
            v = -42 + 14 * i
            for j in range(3):
                h = (j - 1) * (8 + i * 1.6)
                L([(v + 6, h - 5), (v - 3, h), (v + 6, h + 5)], a('a02e29', .76), 2)
        O(56, -7, 18, cream, ink, 2)
        O(60, -6, 11, '141926')
        O(63, -10, 3, 'f6e6af')
        L('M31 -24Q14 2 31 30 M81 1L97 1 M86 6Q132 -20 131 7 Q128 18 118 14', ink, 2)
        for j in range(4):
            v = -63 + j * 38
            ln(v, -7, 8, -68, a('f5d18c', .75), 1.7)
        knot(8, -72, .87)
        glow(12, -3, 157, tone, .32)

def skiff(x, y, s, sails=False):
    with tr(x, y, s):
        E(11, 0, 151, 9, a(near(), .54))
        if sails:
            for sign in (1, -1):
                b = (1 if sign == 1 else .61)
                with tr(sign * 38, 0, b * sign, b):
                    R(-4, -226, 8, 214, ink)
                    d = 'M-7 -207Q107 -165 78 -48L-57 -51Q-37 -171 -7 -207Z'
                    P(d, grad(-49, 0, 87, 0, 'ce8342', 'ffedbe', 'e99961'), ink, 2.3)
                    with clip(d):
                        for j in range(11):
                            y0 = -199 + 14 * j
                            L([(-76, y0 + 4), (12, y0 - 6), (94, y0 + 7)], '875345', 2.8)
                    if sign == 1:
                        T(6, -101, '归', 41, '883426', 'ma', 'm')
                    else:
                        P('M0 -145L25 -117 0 -89 -25 -117Z', '921f22', gold, 2.5)
                        spark(0, -117, 19, cream)
                    L('M0 -220L-99 -14 M0 -213L89 -16', a(ink, .74), 1.8)
                    P('M0 -221L53 -219 38 -208 62 -198 -1 -204Z', 'a42721', ink, 1.6)
        else:
            P('M-91 -21 Q-95 -95 -40 -92L19 -92Q56 -84 49 -19Z',
              grad(0, -90, 0, -18, 'fead5e', '9a4931', '392228'), ink, 3)
            for j in range(8):
                y0 = -81 + j * 7
                ln(-69, y0, 26, y0 + 2, '55182a', 2.1)
            E(21, -47, 32, 43, grad(8, -45, 57, -42, '331926', 'bf4828', '331b28'), ink, 2)
            lantern(23, -53, .48, 29)
        P('M-163 -47Q-109 -19 -27 -25Q128 -25 153 -51Q112 4 55 3L-100 1Q-138 -6 -163 -47Z',
          grad(0, -53, 0, 0, '963b23', '643022', '161828'), ink, 2)
        L('M-154 -40Q-67 -4 147 -44 M-131 -19Q19 2 119 -25', gold, 2.4)
        for i in range(33):
            x0=U(-153,94)
            v=U(1,18)
            leaf(x0,v,x0+U(24,71),v-1,U(.52,2.1),a(p.light,U(.27,.72)))
        post(99,-27,61,6,'794132',gold)
        lantern(100, -99, .44, -42)

def near():
    return p.near

def tea_house(x, y, s, title):
    with tr(x, y, s):
        post(-159, -2, 200, 23, '84332a', gold)
        post(159, -2, 200, 23, '84332a', gold)
        for u in range(-139, 140, 41):
            R(u, -164, 39, 104, grad(0, -164, 0, -60, '7d2317', 'ffba41', 'c03a1d'))
            for j in range(4):
                R(u + j * 9, -164, 3, 104, '451524')
                R(u, -163 + j * 26, 39, 3, '481625')
        R(-150, -62, 300, 66, '311d29')
        roof(0, -183, .91)
        R(-94, -169, 188, 42, '3b1a20')
        R(-90, -166, 180, 36, 'c06633')
        R(-87, -163, 174, 30, '172230')
        T(0, -138, title, 28, gold, 'ma', 'm', 3.1)
        for j in range(3):
            R(-184 - 18 * j, -12 + 8 * j, 368 + 36 * j, 9, ink)
            R(-184 - 18 * j, -12 + 8 * j, 368 + 36 * j, 2.6, '9e695a')
        R(-166, -77, 329, 12, '56232a')
        R(-166, -76, 329, 2.7, 'bc7347')
        for j in range(11):
            u = j * 28 - 140
            E(u, -81, 12, 4, '118489', ink, 1.7)
            E(u, -84, 10, 3, '75cfb8', ink, 1.1)
        for u in (-194, 194):
            lantern(u, -125, 1.16, 27)
            lantern(u, -47, .85, 11)
        if z == 6:
            for i in range(5):
                with tr(i * 50 - 100, -109, .64, rot=U(-15, 14)):
                    mask(0, 0, 1, i)

def mask(x, y, s, variant):
    with tr(x, y, s):
        dark = '241526'
        shade = ['8d181e', '161b3e', '9d453c', '105555', '502052'][variant % 5]
        cream1 = ['ffeac2', 'f7c77d', 'b2efee'][variant % 3]
        P('M-21 9L-32 -31 -13 -22 0 -26 13 -22 32 -31 21 9 12 22 0 29 -12 22Z',
          grad(-31, -19, 23, 17, cream1, cream1, 'eb9062'), dark, 3)
        for sign in (-1, 1):
            with tr(0, 0, sign, 1):
                P('M3 -3L12 -15 28 -18 22 -7 14 3 6 5Z', shade)
                P('M7 0L22 -7 15 1Z', dark)
                L('M6 9L20 4 11 15', shade, 2.4)
                O(14, -4, 2.1, gold)
        P('M-5 8L5 8 0 14Z', dark)
        P('M0 -22L5 -14 0 -10 -5 -14Z', shade)
        L('M-7 18Q0 22 7 18', dark, 2)

def wind_arch(x, y, s):
    with tr(x, y, s):
        for k in (-1, 1):
            with tr(0, 0, k, 1):
                post(199, 2, 359, 24, '472423', 'eb984e')
                L('M195 -221L136 -298', '261c25', 15)
                L('M199 -218L141 -296', '97482e', 5)
                R(175, -311, 50, 23, '593121')
                P('M187 -352L199 -386 211 -352Z', gold, ink, 2)
                for j in range(6):
                    R(178, -69 + j * 8, 42, 3, 'a8673d')
                lantern(245, -278, .88, 25)
        R(-281, -337, 562, 29, '371b23')
        R(-284, -333, 568, 3, gold)
        R(-280, -314, 560, 3, gold)
        hang(-200, 200, -302, -301, 21, 11, 'chime', 1.03)
        hang(-194, 198, -192, -203, 23, 9, 'bell', .9)
        hang(-206, 202, -111, -97, 25, 13, 'tag', .84)
        R(-68, -354, 136, 50, '482721')
        R(-64, -350, 128, 43, 'db8644')
        R(-61, -347, 122, 37, '202a2e')
        T(0, -319, '听竹', 32, gold, 'ma', 'm', 7)

def drum(x, y, s, sky=False):
    with tr(x, y, s):
        color = '8ad0c1' if not sky else 'ffcd80'
        dark = '102731' if not sky else '4e1822'
        side = '304645' if not sky else '973b25'
        for sign in (-1, 1):
            L([(sign * 104, 0), (-sign * 34, -122)], dark, 26)
            L([(sign * 104, -2), (-sign * 34, -122)], '96512e', 16)
            post(sign * 134, -1, 284, 15, side, color)
            P([(sign * 134, -339), (sign * 151, -286), (sign * 131, -262), (sign * 113, -283)], color, dark, 3)
        for v in (2, -12):
            R(-162, v - 13, 324, 16, side)
            R(-162, v - 11, 324, 3, gold)
        O(3, -169, 139, grad(-76, -281, 78, -63, side, dark, side), ink, 6)
        O(3, -169, 108, radial(5, -186, 118, 'dbc39a', 'aa6640', side), ink, 4)
        for r in [128, 113, 86]:
            rim(3, -169, r, dark, color, 32)
        with tr(3, -169):
            for k in range(12):
                with tr(rot=k * 30):
                    P('M-11 -82Q-8 -31 -42 -24L-21 -53 -34 -52 -21 -76 -13 -59 -16 -65Z',
                      dark, gold, 1.1)
            for k in range(8):
                with tr(rot=k * 45):
                    P('M0 0L-7 -15 0 -53 8 -15Z', color, dark, 2)
            O(0, 0, 12, 'f8d760', dark, 3)
        for sign in (-1, 1):
            with tr(113 * sign, -227, sign * .94, .94):
                L('M0 2Q53 37 91 -13 M81 -25Q121 10 158 -14', dark, 11)
                L('M0 2Q53 37 91 -13 M81 -25Q121 10 158 -14', color, 2)
                P('M62 -32Q88 -44 102 -23L87 -4 69 -4 75 -13 53 -13Z', side, gold, 2)
                O(78, -23, 4, cream)
                O(139, -54, 28, color, dark, 3)
                O(139, -54, 18, dark, gold, 2)
                for j in range(3):
                    bell(84 + j * 34, 31 + 14 * j, .91)
                    ln(84 + j * 34, -7, 84 + j * 34, 21 + j * 14, red, 2.6)
                L('M142 -21Q185 77 135 169 Q198 129 171 3', 'a71d1b', 10)
                L('M145 -18 Q189 76 143 163', gold, 2)

def astrolabe(x, y, s, zenith=False):
    with tr(x, y, s):
        bright = 'ffe4a0' if zenith else 'bef7ff'
        dark = '493455' if zenith else '193459'
        brass = 'c67b49' if zenith else '6486b7'
        glow(0, -156, 293, bright, .3)
        for j in range(4):
            R(-86 + j * 9, -15 * (j + 1), 172 - j * 18, 16, dark)
            R(-86 + j * 9, -15 * (j + 1), 172 - j * 18, 3, brass)
        post(0, -51, 123, 24, brass, bright)
        for sign in (-1, 1):
            with tr(0, 0, sign, 1):
                L('M0 -48Q123 -44 177 -154Q185 -176 150 -179Q136 -153 178 -152', dark, 16)
                L('M0 -53Q123 -51 171 -157Q180 -176 153 -175Q145 -158 177 -156', brass, 6)
        with tr(0, -172):
            rim(0, 0, 125, brass, bright, 42)
            rim(0, 0, 147, dark, bright, 36)
            for b in (-63, -16, 36):
                with tr(rot=b):
                    E(0, 0, 158, 47, None, dark, 10)
                    E(0, 0, 158, 47, None, brass, 5)
                    E(0, -1.5, 158, 47, None, bright, 1.4)
                    O(0, -47, 6.1, bright, dark, 1.5)
            for j in range(12):
                with tr(rot=j * 30):
                    P('M0 -161L7 -140 0 -128 -7 -140Z', brass, dark, 1.5)
                    spark(0, -142, 6, cream)
            glow(0, 0, 114, bright, .74)
            O(0, 0, 22, radial(6, -8, 32, cream, bright, brass), bright, 2.2)
            spark(0, 0, 57, 'fffef4')
            for j in range(39):
                sv = U(0, pi2)
                r = U(38, 117)
                O(cos(sv) * r, sin(sv) * r, U(.7, 2.6), bright)
        for sign in (-1, 1):
            ln(167 * sign, -155, 167 * sign, -112, '8a3a23', 2)
            bell(167 * sign, -106, .88)
            leaf(167 * sign, -100, 161 * sign, -35, 9, 'c13a29', 4)

def wall(x, y, s, extent=560):
    with tr(x, y, s):
        face, dark, side = p.far, p.near, mix(p.shadow, p.far, .44)
        for dx in range(0, extent-57, 74):
            h = 117 + 18 * cos(dx / 110)
            R(dx - 2, -h, 78, h + 4, grad(dx, -h, dx, 0, face, side, dark))
            R(dx - 2, -h - 8, 78, 14, dark)
            R(dx - 3, -h - 7, 79, 3.7, p.accent)
            for j in (0, 40):
                R(dx + j, -h - 34, 24, 29, side)
                R(dx + j - 2, -h - 34, 29, 5, mix(p.accent, p.shadow, .36))
            for j in range(1, 6):
                v = -h + j * 20
                R(dx + (j % 2) * 11, v, 32, 18, a(ch([p.haze, ink]), .12))
                ln(dx + 1, v, dx + 73, v, a(ink, .45), 1.1)
        for xx in range(68, extent - 50, 244):
            l.flag(xx, -120, .7)

def siege(x, y, s):
    with tr(x, y, s):
        def beam(points, thickness):
            L(points, '241925', thickness + 5)
            L(points, '773629', thickness)
            L([(xx, yy - thickness * .28) for xx, yy in points], 'e8843d', 2.7)
        for xx in (-106, 98):
            O(xx, -32, 34, '4b2124', ink, 5)
            rim(xx, -32, 28, 'bd623c', gold, 11)
            for i in range(5):
                with tr(xx, -32, rot=36 * i):
                    ln(0, -26, 0, 26, ink, 5)
                    ln(1, -26, 1, 26, 'd17944', 1.3)
            O(xx, -32, 7.5, gold, ink, 2)
        beam([(-157, -44), (149, -44)], 22)
        beam([(-117, -49), (-11, -219), (97, -50)], 20)
        beam([(-223, -314), (130, -146)], 20)
        beam([(89, -53), (-10, -210)], 13)
        for xx in (-108, 99):
            for k in range(4):
                ln(xx + k * 5, -54, xx + k * 5, -32, gold, 2)
        for i in range(4):
            ln(-221+i*11, -307+i*5, -229+i*11, -285+i*5, p.accent, 3)
        ln(-217, -307, -243, -215, ink, 3)
        ln(-217, -307, -166, -222, ink, 3)
        rock(-202, -211, .7)
        P('M-247 -230Q-201 -205 -155 -235Q-172 -178 -218 -194Z', '54312b', ink, 4)
        L('M104 -155L77 -104M122 -142L150 -114', gold, 4)
        P('M74 -110L155 -115 142 -49 83 -46Z', grad(0,-111,0,-47,p.far,p.shadow), ink, 3)
        for j in range(5):
            ln(84,-100+j*9,146,-104+j*9,ink,1.6)
        O(-8, -209, 20, '6e4129', gold, 4)
        O(-8, -209, 12, '463335', ink, 3)

def heron(x, y, s, side, flying=False):
    with tr(x, y, s*side, s):
        if flying:
            P('M-46 -2Q-98 -60 -169 -62Q-103 -86 -56 -67L2 -27 23 -29Q66 -87 151 -51Q80 -48 36 -4L16 4 -7 2 -35 11Z',
              grad(0,-27,0,-68,'dfd7bb','fff3de','b6c5d0'), ink, 1.8)
            P('M-86 -41L-171 -58Q-152 -75 -77 -69L-125 -64 -61 -51 -110 -56Z', ink)
            P('M53 -47Q119 -75 165 -50L128 -51 148 -43 100 -50 127 -39Z', ink)
            P('M-45 -7 Q-22 -25 -5 -16Q22 -14 42 -14 L94 -26L39 -6 7 5 -23 6Z', ivory, ink, 1.6)
            P('M39 -6L98 -26 47 -22Z', 'bb5928')
            O(36,-15,5,red)
            ln(-33,3,-103,27,ink,4)
            ln(-27,4,-90,29,ink,3)
        else:
            for i in (-10, 12):
                L([(i-12,1),(i-2,-32),(i,-83)],ink,4.2)
                ln(i-12,0,i+6,-3,'d79a55',2.4)
            E(-13,-83,43,21,grad(-14,-102,-14,-54,cream,'c9caa9'),ink,2)
            P('M-49 -86L-81 -62 -47 -73 -55 -67 -19 -81Z',ink)
            neck='M14 -94 Q82 -100 53 -136 Q36 -158 52 -180 L66 -181'
            L(neck,ink,18)
            L(neck,ivory,13)
            E(63,-182,14,9,cream,ink,2)
            E(63,-188,9,4,red)
            O(68,-183,2.3,black)
            P('M74 -183L118 -174 72 -178Z','da7a28',ink,1.5)
            P('M-48 -88Q-21 -103 7 -85L-45 -63 -36 -76 -58 -71Z','fff6da',ink,1.4)
            L('M-16 -92L-43 -71 M-24 -97L-47 -79',a(ink,.46),1.2)

def lotuses(x, y, s):
    with tr(x, y, s):
        for j in range(6):
            v=U(-146,-64)
            u=U(-120,140)
            L([(u+29,12),(u+10,v*.5),(u,v)],'183342',4)
            E(u,v,43,12,'357167',ink,1.9)
            for j1 in range(-4,5):
                ln(u,v+2,u+j1*9,v-10+abs(j1)*1.3,'8faf7c',1.4)
        for j in range(5):
            v=U(-193,-84)
            u=U(-125,120)
            L([(u-25,14),(u+10,v*.63),(u,v)],'214436',3)
            for j1 in range(-3,4):
                leaf(u,v,u+j1*15,v-51+abs(j1)*12,20,grad(0,v,0,v-51,'eb7482','ffecb4','dc4479'),j1*4)
            for j1 in range(-4,5):
                leaf(u,v,u+j1*9,v-16+abs(j1)*3,13,'e87788')
            glow(u,v-11,62,'ffa677',.29)

def camel(x,y,s,side=1):
    with tr(x,y,side*s,s):
        dark='4d2524'
        body='b26437'
        for j in (-61,-44,17,33):
            L([(j,-69),(j+7,-32),(j-5,0)],dark,13)
            L([(j+2,-68),(j+9,-32),(j-3,-2)],'a95c31',6)
            E(j+2,0,12,3,dark)
        P('M-73 -39Q-91 -91 -71 -104L-55 -149Q-48 -157 -41 -147L-26 -115 -12 -113Q-11 -155 8 -137L25 -104Q39 -66 58 -102L68 -162 89 -165Q78 -92 62 -61Q18 -36 -68 -54Z',
          grad(0,-123,0,-54,'e3a05e',body,'693929'),dark,4)
        L('M-72 -97 Q-95 -84 -96 -54',dark,7)
        P('M65 -153L58 -178 73 -166 88 -168 112 -151 103 -142 81 -149Z',
          body,dark,3)
        O(84,-158,2.8,ink)
        L('M101 -158L96 -142 76 -144 65 -150 M72 -142L89 -105 53 -78',gold,2.5)
        R(-64,-94,87,39,'812220')
        R(-64,-63,87,4,'e1a54f')
        for i in range(5):
            P([(-54+i*15,-88),(-49+i*15,-80),(-54+i*15,-72),(-59+i*15,-80)],gold)
            leaf(-54+i*15,-60,-54+i*15,-50,4,'e7ac48')
        for i in (0,1,2):
            v=-117+i*10
            R(-61,v,76,10,'7c4c32')
            ln(-60,v+2,16,v+2,gold,1.4)
            O(15,v+4,4,'9e683e',dark,1)
        for i in (-48,-6):
            R(i,-121,5,39,dark)
        bell(53,-68,.51)

def wind_tower(x, y, s):
    with tr(x,y,s):
        for j in range(3):
            v=-129*j
            b=113-16*j
            P([(-b-8,v),(b+18,v),(b-17,v-145),(-b+17,v-136)],
              grad(-b,v,b,v,'90421f','d28e55','b26941','60302c'),p.near,3)
            for i in range(15):
                u=U(-b+21,b-21)
                k=U(v-116,v-5)
                R(u,k,U(6,35),2.6,a(p.near,.49))
            R(-b-8,v-136,2*b+22,14,p.near)
            R(-b-8,v-132,2*b+22,3,p.accent)
            for i in (-1,0,1):
                u=i*33
                P([(u-10,v-41),(u-10,v-85),(u,v-97),(u+10,v-85),(u+10,v-41)],p.shadow,ink,2)
                P([(u-6,v-45),(u-6,v-83),(u,v-91),(u+6,v-83),(u+6,v-45)],grad(u,v-40,u,v-92,'fff7bb','cc562b'))
        for j in (-1,1):
            P([(j*66,-389),(j*88,-462),(j*79,-397),(j*55,-354)],p.shadow,ink,3)
        O(0,-396,37,p.shadow,ink,4)
        O(0,-396,25,None,gold,3)
        spark(0,-396,17,cream)
        for j in range(9):
            x0=U(-89,84)
            P([(x0,-363),(x0+18,-364),(x0+16,-339),(x0+2,-344)],p.near)
        for k in (-1,1):
            with tr(71*k,-381,k,1):
                P('M1 17Q-4 138 109 183Q42 124 79 112Q4 62 18 0Z','912329',ink,2)
                L('M7 14Q4 109 86 164',gold,2.3)

def market_stall(x,y,s,kind):
    with tr(x,y,s):
        wine=['b1232c','2b696d','693753'][kind]
        dark='2d1525'
        post(-123,0,226,18,'69252d',gold)
        post(123,0,226,18,'69252d',gold)
        R(-124,-191,248,171,grad(0,-197,0,-31,dark,'a03a28','3b1924'))
        R(-143,-63,286,66,'461e2a')
        for u in range(-136,136,32):
            R(u,-62,30,63,wine)
            P([(u+2,-38),(u+15,-56),(u+26,-38),(u+15,-18)],'dba04c')
            P([(u+6,-38),(u+15,-50),(u+22,-38),(u+15,-23)],wine)
        for i in (0,1):
            R(-149,-69+i*58,298,11,dark)
            R(-146,-66+i*58,292,2,gold)
        P('M-183 -163 L-123 -241 119 -241 183 -168Z',wine,dark,6)
        for j in range(11):
            b=-179+j*32
            v=-122+j*22
            fill=wine if j%2==0 else mix(wine,'fbde92',.75)
            P([(b,-166),(v,-235),(v+22,-234),(b+33,-166),(b+32,-151),(b+16,-142),(b+2,-150)],fill,dark,2)
        for u in (-160,160):
            lantern(u,-96,.89,46)
        for i in range(6):
            xx=-92+36*i
            if kind==0:
                mask(xx,-115,.58,i)
                mask(xx,-84,.44,i+1)
            elif kind==1:
                R(xx-10,-113,21,47,grad(xx-11,0,xx+10,0,dark,wine,gold,dark))
                for v in (-110,-100,-79,-74):
                    R(xx-10,v,20,2,cream)
                spark(xx,-90,9,red)
            else:
                lantern(xx,-107,.45,45)
                E(xx,-72,15,5,'bbe8c8')
        R(-75,-247,150,47,dark)
        R(-71,-243,142,39,gold)
        R(-67,-239,134,31,'351527')
        T(0,-215,['百面堂','春雷记','长夜灯'][kind],27,cream,'ma','m',6)

def chain(x, y, side, links, s=1):
    with tr(x,y,side*s,s):
        for k in range(links):
            u=11*k
            v=29*k
            with tr(u,v,rot=-21):
                E(0,0,10 if k%2 else 5,21,None,'211424',8)
                E(-1,1,10 if k%2 else 5,20,None,'87413d',2.2)
                L('M-6 -14 L-8 -8 -8 6',a('ffac51',.55),1.4)

def volcanic_rock(x, y, s):
    with tr(x,y,s,rot=U(-8,9)):
        q='M-120 5L-93 -137 -118 -206 -81 -315 -26 -354 5 -328 51 -373 84 -283 56 -207 105 -131 94 -74 137 12Z'
        P(q,grad(-90,-151,128,-147,'2c2038','6e283b','38162d','211830'),ink,4)
        with clip(q):
            for i in range(36):
                xx=U(-147,120)
                yy=U(-360,32)
                leaf(xx,yy,xx+U(-30,52),yy+U(26,142),U(13,56),a(ch([p.shadow,p.far,p.accent]),.12))
            for i in range(3):
                xx=U(-82,71)
                points=[(xx+U(-25,42),-343+k*41) for k in range(11)]
                L(points,'7e1a2a',16)
                L(points,'f63c1e',9)
                L(points,'ffa43b',3)
                for u,v in points[1::3]:glow(u,v,92,'ff4c1a',.43)
        for i in range(4):
            flame(U(-92,101),5,U(1.6,3.1),'fe4d1c',True)

def floating_island(x,y,s,build=True):
    with tr(x,y,s):
        island='M-205 -4Q-119 -20 -35 -14L33 -21 187 -9 164 29 137 33 107 81 52 59 18 91 -20 161 -65 94 -112 96 -126 59 -175 50Z'
        P(island,grad(0,-31,0,129,'ce9576','765168','353c65'),ink,3)
        with clip(island):
            for i in range(40):
                xx=U(-180,164)
                yy=U(-41,63)
                leaf(xx,yy,xx-U(8,31),yy+U(31,121),U(7,38),a(ch(['ffb25b','57395b','6b5e89','efd2a7']),U(.09,.44)))
        E(-8,-9,202,13,'efce86',ink,2.2)
        for x0 in (-64,119):
            U1=U(8,24)
            P([(x0,-7),(x0+U1,-7),(x0+46,192),(x0+23,190)],grad(0,-4,0,189,'8ceeffcd','a7f6ff4b','a9ffff00'))
            ln(x0+6,-6,x0+12,59,a(cream,.56),1.7)
        if build:
            pagoda(4,-18,.72,'302b48')
            for xx in (-115,102):
                song(xx,-18,.35,1 if xx<0 else -1)
        else:
            song(-18,-11,.88)
        l.cloud(112,99,.87,'ffe5bf')
        l.cloud(-143,135,1.18,'c7dcff')

def hawk(x, y, s):
    with tr(x, y, s, rot=U(-13, 23)):
        P('M-71 -31Q-17 -30 -4 -3Q9 -26 77 -41L44 -25 60 -23 34 -17 24 -6 1 4 -2 16 -14 8 -29 -11 -44 -8 -36 -17Z',
          p.near)
        L('M-8 2 Q-16 22 -35 18M-4 0 L-23 30', p.near, 3.1)

def horizon():
    if z==0:
        skiff(933,318,.4,True)
        for i in range(13):
            x,y=U(157,2523),U(32,160)
            if abs(x-930)<150:continue
            s=U(.23,.68)
            P([(x-13*s,y-15*s),(x+13*s,y-15*s),(x+9*s,y+15*s),(x-9*s,y+15*s)],'ffb549')
            glow(x,y,42*s,'ff791e',.78)
    elif z==1:
        for i in range(12):
            x,y=U(67,2589),U(60,238)
            with tr(x,y,U(.5,1.3),rot=U(-30,30)):
                P('M-22 -14Q-3 -8 0 -1Q9 -19 25 -22Q21 -12 8 -3L36 9Q15 10 2 6L-6 11 -2 5Q-21 3 -22 -14Z',
                  ch(['75bbc2','4d8caa','bbecc7']),ink,1.2)
    elif z==2:
        for x in (824,1252,2064,2394):
            for j in range(5):
                leaf(x-22,236,x+U(21,117),U(-107,75),U(17,56),a('702935',.16),U(11,97))
        for i in range(9):hawk(475+149*i,92+U(-33,55),U(.2,.48))
    elif z==3:
        for j in range(5):
            heron(571+325*j,U(71,149),U(.26,.42),-1,True)
        for x in (213,1756,1988):
            skiff(x,307,.27,True)
    elif z==4:
        for x in (257,1466,1938,2267):
            wind_tower(x,305,.34)
        for i in range(11):
            camel(809+i*73,293+11*cos(i*.65),U(.23,.33))
    elif z==5:
        for x in (228,1278,2319):
            with tr(x,53,.68):
                L('M-102 -76L0 44 27 38 -9 158 45 137 14 206',a('c2fffc',.61),3.3)
                for i in range(4):leaf(-80,-50,23,230,U(74,206),a('8efff3',.076),-37)
    elif z==6:
        for i in range(5):
            koi(278+i*517,U(67,193),U(.3,.51),'f05131',-1 if i%2 else 1)
    elif z==7:
        stars=[(699,39),(764,82),(877,87),(992,101),(1044,161),(1124,123),(1119,30)]
        for d in (0,1092):
            with tr(d,17):
                L(stars,'cfffe08b',1.5)
                for x,y in stars:
                    glow(x,y,29,p.light,.74)
                    spark(x,y,9,p.light)
    elif z==8:
        for i in range(8):
            hawk(240+i*253,U(27,191),U(.27,.55))
        for x in (322,1523,2222):
            volcanic_rock(x,315,.38)
    elif z==9:
        for x in (443,1460,2385):
            floating_island(x,U(98,185),.51,True)
        for j in range(9):
            heron(150+j*281,U(51,150),U(.21,.36),-1,True)
    # The bank can rise above the old horizon; a light veil ties the depths together.
    R(0,245,SKY,95,grad(0,245,0,340,a(p.haze,0),a(p.haze,.2)))

def route_detail():
    if z==0:
        for j in range(535):
            sx=U(0,W)
            sy=center(sx)+ch([-1,1])*U(79,196)
            with tr(sx,sy,U(.24,.94),rot=U(0,360)):
                leaf(0,0,U(7,26),0,U(4,11),a(ch(['ff783a','d74623','f9984e','ed502c']),.55),3)
        for xx in (118,2438,4356,5927):
            glow(xx,center(xx),252,'ffc44c',.1,.66)
    elif z==1:
        for i in range(53):
            x,y=U(-50,W),U(274,429)
            for j in range(4):
                u,v=x+U(-100,78),y+U(-46,44)
                leaf(u,v,u-138,v+U(25,80),24,'14383629',U(4,33))
        for j in range(465):
            x,y=U(0,W),U(310,756)
            leaf(x,y,x+U(-33,37),y+U(-21,16),U(3,10),a(ch(['deeda4','fcf0b7','436932']),.37),U(-5,10))
    elif z==2:
        for x in range(-20,W,221):
            y=front(x)+8
            paths=[(x+U(-44,56),y-j*U(23,27)) for j in range(6)]
            L(paths,a(p.shadow,.73),4)
            L([(x0+2,y0) for x0,y0 in paths],a(p.haze,.47),1.3)
    elif z==3:
        for i in range(78):
            x=U(0,W)
            y=center(x)+U(-147,169)
            w=U(8,38)
            E(x,y,w,w*.29,None,a('ffeaa1',.27),1.4)
            E(x,y,w*1.51,w*.43,None,a('ffeaa1',.19),1.1)
        for x in (1600,3940,5505):
            for i in range(63):
                u=x+U(-144,106)
                v=center(u)+U(-191,161)
                leaf(u,v,u+U(30,133),v-1,U(1.2,4.3),a(p.haze,U(.12,.46)))
    elif z==4:
        for i in range(331):
            x=U(-148,W)
            y=center(x)+U(-222,212)
            w=U(52,314)
            leaf(x,y,x+w,y-U(12,64),U(3,23),a(ch([p.haze,p.shadow]),U(.04,.23)),U(11,42))
            leaf(x,y+3,x+w,y-U(7,51),2,a(cream,.17),18)
        for i in range(96):
            x=21+72*i
            y=center(x)+76*cos(x/233)
            E(x,y,8,4,a(p.near,.36))
            E(x+23,y+8,8,4,a(p.near,.28))
    elif z==5:
        for j in range(218):
            x=U(0,W)
            y=U(295,751)
            r=U(5,31)
            E(x,y,r,r*.31,None,a('c4ddea',.36),1)
            E(x,y,r*.65,r*.21,None,a('8af6b8',.21),1.3)
    elif z==6:
        for j in range(7):
            x=436+j*961
            glow(x,center(x),352,'ff511a',.17,.64)
        for i in range(381):
            x,y=U(-20,W),U(310,741)
            with tr(x,y,rot=U(1,180)):
                R(-5,-2,U(7,19),U(2.4,6.4),a(ch(['d8241e','fe734b','f93d5f','ffd782']),.61))
    elif z==7:
        for i in range(251):
            x=U(0,W)
            y=U(312,775)
            b=U(51,212)
            leaf(x,y,x+b,y+U(-27,20),U(7,39),a(cream,U(.07,.21)),U(-46,23))
        for i in range(81):
            x=251+i*79
            y=center(x)+76*sin(x/161)
            with tr(x,y,U(.8,1.4),rot=12*cos(x/161)):
                for s in (-1,1):
                    dx=33*s
                    v=8*s
                    E(dx,v,7.5,4.4,'50749775')
                    for k in range(3):E(dx+8+2.2*(k==1),v-5+k*5,3.1,2.1,'335a83a8')
    elif z==8:
        for x in range(-20,W,181):
            sign=ch([-1,1])
            y=center(x)+sign*(radius(x)+12)
            K=I(4,8)
            paths=[(x+U(-36,56),y-j*23*sign) for j in range(K)]
            L(paths,a('271527',.85),10)
            L(paths,'a92722',5)
            L(paths,'fa7539',2.3)
            for j in (0,2):glow(*paths[j],U(65,163),'ff6420',U(.23,.62),.51)
            xx,yy=paths[2]
            L([(xx,yy),(xx-39,yy+21),(xx-68,yy+9)],a('ff9847',.64),1.5)
    elif z==9:
        for j in (-1,1):
            band=[(x,center(x)+j*(radius(x)-42)) for x in range(-20,W+50,21)]
            L(band,a('845327',.76),18)
            L(band,a('ffdf93',.77),12)
            L(band,a('c89749',.82),5)
            for x in range(0,W,136):
                y=center(x)+j*(radius(x)-42)
                with tr(x,y):
                    P('M-42 0L-12 -6 0 -14 12 -6 42 0 12 6 0 14 -12 6Z',p.shadow,gold,2)
                    spark(0,0,12,cream)
        for i in range(51):
            x=U(0,W)
            v=center(x)+U(-152,152)
            leaf(x,v,x+U(83,211),v+2,U(5,24),a(cream,.19),27)

def mooring(x):
    """A shallow inlet cut into the northern shore at each transfer point."""
    y = back(x)-9
    with tr(x,y):
        inlet='M-211 -11Q-139 -14 -81 -13L121 -11 225 -18Q128 5 144 39Q140 87 27 92Q-91 87 -102 63Q-103 18 -211 -11Z'
        P(inlet,grad(0,-11,0,92,p.water,mix(p.water,p.near,.27),p.near))
        with clip(inlet):
            for i in range(116):
                u,v=U(-156,136),U(-5,113)
                leaf(u,v,u+U(5,52),v+U(-1,2),U(.75,2.2),a(ch([p.haze,p.light,p.water]),U(.19,.67)))
        for i in (-1,1):
            with tr(0,0,i,1):
                for j in range(6):
                    u=170-13*j
                    v=j*16
                    rock(u,v,U(.26,.48),True)
                post(124,73,95,14,'8d4632',gold)
                lantern(124,-48,.45,-66)
                L('M99 51L137 51 M100 59L136 58',gold,2)

def landmarks():
    get=lambda x: back(x)-4
    if z==0:
        for x,s,sign in ((-27,.64,1),(1145,.66,1),(2245,.52,-1),(3325,.54,-1),(4596,.79,-1),(6048,.59,1),(6969,.74,-1)):
            maple(x,get(x),s,0,sign)
        inn(266,get(266),.74)
        wheel(1867,get(1867)-56,.66)
        bridge(2498,get(2498),.63)
        skiff(2812,get(2812)-4,.82,True)
        skiff(3810,get(3810)-23,.52)
        tea_house(4260,get(4260),.83,'明月茶寮')
        willow(5291,get(5291),.74,-1)
        skiff(5559,get(5559),.87,True)
        wheel(6355,get(6355)-80,.8)
        hang(435,1128,174,111,52,5,'lantern',.78)
        hang(4550,5099,121,73,42,8,'tag',.81)
        mooring(3628)
    elif z==1:
        for x in (-80,114,610,1413,1618,2068,2340,2519,3162,3441,3720,3992,4314,4896,5012,5394,5733,6403,6793,6980):
            for j in range(I(2,4)):l.bamboo(x+j*24,get(x),U(.3,.96),1)
        for x in (98,1539,2565,3673,4838,5524,6818):
            song(x,get(x),U(.43,.81))
        wind_arch(369,get(369),.73)
        wheel(1215,get(1215)-97,.8)
        bridge(2100,get(2100),.52)
        tea_house(2840,get(2840),.71,'竹叶笙')
        hang(3150,3700,71,110,65,15,'chime',.89)
        wind_arch(4506,get(4506),.85)
        # Rest this ring on the rear bank instead of in the walking lane.
        rim_y=get(6141)
        g.moon_gate(6141,rim_y-153,.46)
        for j in range(3):
            R(5992+j*9,rim_y-12-j*10,298-j*18,13,p.near)
            R(5992+j*9,rim_y-12-j*10,298-j*18,2.5,p.accent)
        hang(5780,6427,117,43,31,9,'bell',.73)
    elif z==2:
        wall(-20,get(244),.91,770)
        l.fortress(383,get(383)-46,.99)
        siege(1420,get(1420),.82)
        l.profile(2023,get(2023),.86)
        for x in (1818,2315,2663,3877,4462,4901,5527,6098,6512):
            l.flag(x,get(x),U(.49,1.04))
        wall(2670,get(2983),1.03,779)
        l.fortress(3217,get(3217)-48,1.09)
        drum(4124,get(4124),.83,True)
        l.profile(4701,get(4701),.65)
        siege(5378,get(5378),.72)
        wall(6001,get(6337),.89,1120)
        l.fortress(6290,get(6290)-74,1.02)
        hang(6190,6677,103,159,38,10,'banner',.92)
    elif z==3:
        for x in range(-132,W+117,415):
            l.reeds(x,get(x)+6,U(.4,.72))
        for j in (71,1199,2498,3634,4510,5821,6979):
            willow(j,get(j),U(.62,1.04),ch([-1,1]))
        for x in (466,1430,3310,4989,6555):
            lotuses(x,get(x)+11,U(.56,.82))
        for x in (201,1555,2676,5381,6304):
            heron(x,get(x)-3,U(.53,.93),ch([-1,1]))
        skiff(806,get(806),.87,True)
        skiff(1822,get(1822),.68)
        bridge(2306,get(2306),.78)
        skiff(2981,get(2981),1.01,True)
        skiff(4114,get(4114)-14,.61)
        wheel(4823,get(4823)-73,.8)
        g.arch(6173,get(6173),.64)
        mooring(3873)
    elif z==4:
        wind_tower(212,get(212),.72)
        for x in (368,1776,3943,5168,5944,6718):l.flag(x,get(x),U(.59,1.11))
        for x in (1823,3630,4932,5875):l.profile(x,get(x),U(.52,.86))
        for x,s in ((841,.65),(1128,.79),(1433,.54),(2738,.52),(3100,.61),(3322,.48),(5151,.81),(5544,.61)):
            camel(x,get(x),s,1 if x<3700 else -1)
        wind_tower(2407,get(2407),.53)
        wind_tower(4141,get(4141),.81)
        hang(1838,2304,93,89,94,11,'banner',.9)
        hang(3994,4742,146,18,72,9,'chime',.89)
        wall(5967,get(6385),.79,1310)
        wind_tower(6438,get(6438),.62)
    elif z==5:
        for x in (-26,630,2094,3318,4444,5718,6760):
            for j in range(3):l.bamboo(x+32*j,get(x),U(.42,.83),1)
        for x in (146,1497,3314,4939,6391):
            drum(x,get(x),U(.61,.83))
        for x in (689,2191,3911,5627):
            v=get(x)
            for j in (-1,1):
                post(x+j*119,v,186,17,'732d2a',gold)
                lantern(x+j*138,v-91,.65,65)
            roof(x,v-165,.68)
            hang(x-117,x+120,v-147,v-143,19,6,'chime',.84)
        wheel(2651,get(2651)-99,.8)
        bridge(4533,get(4533),.83)
        hang(5718,6425,113,74,71,13,'bell',.78)
    elif z==6:
        for x in range(-133,W+412,458):
            post(x,get(x),get(x)-22,13,'63292d',gold)
            hang(x,x+458,32,31,52,6,'lantern',U(.73,1.19))
        for x in (48,2201,3809,4938,6651):maple(x,get(x),U(.44,.66),1,ch([-1,1]))
        for i,x in enumerate((365,1209,1541,2561,3424,4010,4592,5727,6325)):
            market_stall(x,get(x),U(.72,1.05),i%3)
        for i,x in enumerate((870,1938,3166,5205,6100)):
            koi(x,151+25*sin(i*2),U(.65,1.21),['f66928','ff5637','4cada6'][i%3],ch([-1,1]))
        tea_house(2888,get(2888),.71,'剪影楼')
    elif z==7:
        for x in range(-54,W+183,153):
            s=U(.35,1.07) if abs(x%910-411)>134 else .29
            l.snowy(x,get(x),s)
        for x in (375,2314,4183,6288):
            astrolabe(x,get(x),U(.66,.86))
        for x in (1285,2774,3468,5128,6752):
            for j in range(6):
                g.crystal(x+U(-106,88),get(x),U(.09,.63))
        tea_house(5630,get(5630),.59,'问星亭')
        for x in (1654,2976,4790):
            heron(x,get(x),U(.51,.76),-1)
    elif z==8:
        for i,x in enumerate((-40,624,1485,1810,2394,3424,4033,4986,5712,6144,6739)):
            volcanic_rock(x,get(x),U(.39,.85))
            if i%3==0:
                chain(x-112,-43,1,12,.87)
                chain(x+186,-72,-1,12,.97)
        for x in (314,1161,1982,2931,3678,4563,5487,6398):
            for j in range(13):
                xpos=x+U(-118,128)
                flame(xpos,get(xpos),U(1.33,4.74),'fe561e',True)
        for x in (306,2251,4188,6324):g.statue(x,get(x),.84)
    elif z==9:
        for i,x in enumerate((-28,597,1594,2847,3761,4516,5781,6543)):
            y=get(x)
            post(x,y,364,26,'b24d39','ffca62')
            l.cloud(x,y-240,1.18,ivory)
            song(x+34,y,U(.21,.6))
        for i,x in enumerate((374,1177,2059,3538,4977,5968)):
            floating_island(x,U(114,184),U(.48,.81),i%4!=1)
        for i,x in enumerate((690,1879,3197,4729,5545,6195)):
            heron(x,get(x),U(.51,.88),ch([-1,1]))
        astrolabe(2663,get(2663),.76,True)
        g.arch(4297,get(4297),.62)
        g.arch(6328,get(6328),.71)

def verges():
    for i in range(144):
        x=U(-32,W+40)
        y=back(x)+U(-8,8)
        if z in (0,3) and abs(x-({0:3628,3:3873}[z]))<215:continue
        if z in (0,1,3,5,7) and I(0,3):
            grass(x,y,U(.34,.91),ch([p.near,p.shadow,None]),I(0,12)==0)
        if z==7:
            E(x,y+4,U(27,81),U(6,17),a('e7fcff',.73))
        elif z==9:
            l.cloud(x,y+1,U(.12,.41),ivory)
        elif I(0,2)==0:
            rock(x,y,U(.27,.66),z in (0,3,5))
    for x in range(-52,W+105,92):
        y=front(x)+U(37,68)
        if z in (0,1,3,5):grass(x,y,U(.47,1.29),ch([p.shadow,p.near,None]),I(0,8)==1)
        if z==3 and I(0,3)==1:l.reeds(x,y+33,U(.37,.62))
        if z==4:rock(x,y,U(.51,.91))
        if z==7:E(x,y-16,U(20,84),U(8,19),'edf9ffbc')
        if z==8:glow(x,y,151,'ff431b',.42)
        if z==9:l.cloud(x,y,U(.3,.68),ivory)

def foreground():
    for x in range(-33,W+221,114):
        y=U(823,900)
        s=U(.86,1.51)
        if z!=9:rock(x,y,s*1.36)
        if z in (1,3,5,7):grass(x,y,s*1.09,p.near)
        if z in (0,2,6):
            fol(x,y,143,71,[mix(p.accent,p.near,.28),mix(p.accent,p.near,.55),p.near,ink],142)
        if z==7:
            xx=x+U(-35,25)
            yy=y-U(36,63)
            w=U(64,119)
            E(xx,yy,w,U(19,41),grad(xx,yy-24,xx,yy+36,'edf8fc','a0c8d8','7a95ad'))
            for j in range(4):
                leaf(xx-w*.74,yy-8-j*4,xx+w*.76,yy-7-j*5,3,a(cream,.32),-8)
        if z==8:glow(x,y,125,'ff6b24',.47)
        if z==4:
            for j in range(5):
                u=x+U(-74,66)
                leaf(u,y,u+U(-12,33),y-U(28,107),11,ch(['5c3025','a64f27','40212d']))
        if z==9:l.cloud(x,y-8,U(.51,.79),'aebdca')
    if z in (0,1,3,5,6,7):
        for x in (1,89,159,1152,1458,2064,2667,3098,3361,3978,4420,4928,5013,5534,6081,6593,6963):
            if z==6 and x%4==0:continue
            fol(x,-7,177,56,[ink,p.near,mix(p.accent,p.near,.74),mix(p.accent,p.near,.45)],181)
    for j in range(209):
        x=U(0,W)
        v=U(677,848)
        leaf(x,v,x+U(-19,29),v+U(-2,14),U(1,6),a(p.accent,.58))

def crane_relief(x, y, s):
    """Window in the observation wall, built around the lost red stone."""
    with tr(x,y,s):
        for j in range(2):
            sign=1 if j else -1
            with tr(0,0,sign,1):
                P('M36 -26L86 -121 95 -242 218 -266 241 -27 177 -12Z',
                  grad(0,-241,0,-14,g.stone,g.mid,g.edge),g.deep,5)
                R(80,-266,144,21,g.deep)
                R(80,-262,148,4,g.accent)
                for i in range(5):
                    L([(95,-60-i*39),(226,-65-i*38)],g.deep,3.2)
                    L([(96,-55-i*39),(178,-60-i*38)],g.haze,1.4)
                for i in range(5):
                    u=131+(i%2)*35
                    R(u,-96-39*i,2,33,g.deep)
                P('M43 -214L107 -213 110 -196 37 -185Z',g.deep)
                P('M123 -251L184 -219 173 -196 148 -234 126 -204Z',g.deep)
        O(0,-133,119,g.deep,g.stone,13)
        O(0,-133,104,None,g.accent,4)
        O(0,-133,95,grad(0,-224,0,-53,g.mid,g.haze,g.accent),g.deep,7)
        glow(0,-130,219,'ffb249',.66)
        with tr(7,-138,.73):
            hawk(0,0,1.3)
            P('M28 -4L47 -18 55 3 31 23Z','d02d1c',cream,1)
        for i in range(4):R(-204+i*11,-16-i*13,408-i*22,15,g.deep)
        for j in range(3):R(-201+j*11,-11-j*13,402-j*22,2,g.accent)

def scroll_tower(x,y,s):
    """Archive of travel warrants at the road's eastern limit."""
    with tr(x,y,s):
        for u in (-186,186):
            post(u,0,328,25,g.stone,g.accent)
        R(-228,-302,456,36,g.deep)
        R(-228,-298,456,4,g.accent)
        for i in range(9):
            u=34*(i-4)
            with tr(u,-247,rot=U(-6,3)):
                h=U(126,221)
                for a0 in (-7,7):ln(a0,-25,a0,0,g.accent,2.1)
                R(-15,-9,30,h,grad(-16,0,16,0,g.stone,cream,'f9c687',g.stone))
                R(-17,-9,34,3.5,g.deep)
                R(-18,h-10,36,4,g.deep)
                R(-10,-1,20,3,red)
                vt(1,26,['出关','归乡','归心','东渡','故园','鸣沙','长行','旧灯','兰舟'][i],18,'562124','ma',6)
                for j in range(7):
                    R(-8,78+j*8,U(7,17),2.1,'8a412a')
        for h,v in ((422,-48),(482,-23)):
            R(-h*.5,v,h,26,g.edge)
            R(-h*.5,v,h,4,g.accent)
        O(0,-288,45,g.deep,g.accent,3)
        T(1,-274,'关',49,g.accent,'ma','m')
        for u in (-211,211):
            lantern(u,-179,.78,81)

def censer(x, y, s):
    with tr(x, y, s):
        glow(0,-97,286,'ff4c13',.84)
        for j in range(4):
            R(-165+j*9,-22*j-3,330-j*18,23,g.deep)
            R(-165+j*9,-22*j,330-j*18,3,g.haze)
        for k in (-1,1):
            with tr(0,0,k,1):
                P('M31 -59L60 -109 105 -128 121 -78 86 -75 78 -65Z',g.stone,g.deep,5)
                L('M97 -131Q211 -148 177 -223Q171 -236 155 -203L135 -169',g.deep,17)
                L('M97 -135Q211 -150 177 -220Q171 -233 155 -203L134 -172',g.accent,3)
        P('M-131 -162Q-123 -75 0 -79Q123 -75 131 -162Z',grad(0,-163,0,-77,g.deep,g.stone,g.edge),g.deep,8)
        for j in range(6):
            with tr((-2.5+j)*31,-115,rot=(j-2.5)*10):
                P('M0 -12L13 1 0 13 -13 1Z',g.deep,g.haze,2.4)
                spark(0,0,6,g.accent)
        E(0,-162,139,19,g.edge,g.deep,7)
        E(0,-162,128,12,'fff3a8',g.haze,3)
        for j in range(25):
            u=U(-108,108)
            flame(u,-152,U(1,4.1),'ff6b14',True)
        for j in range(43):
            u=U(-114,101)
            v=U(-377,-164)
            leaf(u,v,u+U(2,19),v-U(8,32),U(1,6),ch([cream,g.haze,g.accent]))
        glow(0,-235,157,'ff7e27',.39)

def whale_dream(x,y,s):
    """A pale echo of Kun's great wing, painted behind its living counterpart."""
    with tr(x,y,s):
        glow(38,-34,254,'ffc875',.47,.64)
        tail='M-137 13Q-186 31 -223 17Q-239 5 -255 -15Q-233 -19 -195 -9Q-231 -59 -215 -97Q-192 -72 -181 -47Q-157 -3 -102 -28Z'
        P(tail,grad(0,-89,0,21,g.edge,g.mid,g.stone),g.deep,3)
        q='M-181 4Q-81 -91 32 -86C157 -81 197 -43 211 -5Q215 16 185 22Q127 81 42 65Q-30 63 -81 26Q-128 13 -181 4Z'
        P(q,grad(0,-96,0,66,g.deep,g.edge,g.mid,g.stone),g.deep,4)
        with clip(q):
            P('M-182 7Q-85 1 -43 19Q64 46 153 17L250 1 205 85 -81 89Z',
              grad(0,4,0,79,'fff1cc',g.haze,g.stone))
            for j in range(7):
                L([(-23+17*j,18),(31+19*j,36),(70+18*j,64)],a(g.edge,.61),2.2)
            for i in range(29):
                v=U(-177,168)
                u=U(-79,-2)
                spark(v,u,U(1.6,6.9),g.accent)
        O(144,1,9,g.deep,g.accent,2.1)
        O(146,-1,2.3,cream)
        L('M155 20Q190 14 208 3',g.deep,3.1)
        for i in range(5):
            with tr(4,-14,rot=8*i-18):
                P('M0 0Q-89 2 -143 77Q-66 62 3 29Z',mix(g.mid,g.haze,.29+i*.15),g.deep,2.6)
                L('M-11 12Q-60 19 -137 71',a(g.accent,.82),1.7)
        for j in range(6):
            u=U(-155,191)
            v=U(65,96)
            leaf(u,v,u+U(62,146),v,4,g.accent,3)

def inner_horizon():
    # The western path establishes the original motif. The eastern clearing
    # belongs to the rare companion and reveals the rest of its story.
    if z==0:
        for x in (345,891,1440,2088,2814,3301,4201):
            s=U(.41,.84)
            koi(x,U(97,218),s,'fda64b',1 if x<3000 else -1)
        willow(3224,back(3224),.74,-1)
        skiff(3709,back(3709),1.06,True)
        bridge(3938,back(3938),.66)
        for x in range(3048,4223,138):
            lotus(x,back(x)-7,U(.53,.96))
        hang(3021,3700,11,38,67,12,'lantern',.76)
        hang(3701,4383,34,17,69,12,'lantern',.74)
    if z==1:
        for j,x in enumerate((329,1235,2966,3955)):
            hang(x-179,x+159,31,18,34,11,'chime',U(.74,1.11))
        g.moon_gate(3650,back(3650)-164,.52)
        wind_arch(3650,back(3650),.74)
        for xx in (3167,4098):
            song(xx,back(xx),.92)
        for j in range(76):
            x=U(0,GW)
            with tr(x,U(54,295),.52,rot=U(-24,41)):
                leaf(-28,0,31,2,14,a(g.accent,.82),7)
    if z==2:
        wall(3036,back(3140),.74,1730)
        for x in (3098,3684,4227):
            crane_relief(x,back(x),.72 if x!=3684 else 1.01)
        for x in range(2849,4158,119):hawk(x,U(58,154),U(.2,.6))
    if z==3:
        for x in (3172,3737,4197):
            y=back(x)-115
            r=U(99,146)
            O(x,y,r,a('1cb8bd',.22),g.accent,4)
            O(x,y,r-7,None,a(cream,.62),2)
            glow(x-r*.53,y-r*.6,54,g.accent,.55)
            with tr(x,y,.83):
                g.jelly(0,0,.74)
                for j in range(10):
                    u=U(-98,97)
                    v=U(-71,72)
                    O(u,v,U(4,16),None,a(cream,.48),1.6)
        for x in range(-16,GW+182,298):
            for j in range(4):
                with tr(x+U(-69,53),back(x),rot=U(-14,11)):
                    h=U(74,162)
                    leaf(0,0,-54,-h,17,'14646a',31)
                    leaf(-7,0,33,-h*.65,9,'6ba387',-39)
                    leaf(-3,0,-11,-h,12,g.edge,47)
    if z==4:
        for x in (552,1088,1902,2526,3387,4002):g.ribbon(x,7,U(.42,.74))
        wind_tower(3229,back(3229),.63)
        scroll_tower(3760,back(3760),.84)
        wind_tower(4150,back(4150),.7)
        for i in range(30):
            x=U(41,4266)
            y=U(141,303)
            with tr(x,y,U(.84,1.41),rot=U(-32,18)):
                P('M-21 0Q-13 -11 7 -1L31 -1 22 11Q6 17 -4 9L-29 11Z',ivory)
                ln(-9,2,13,4,g.stone,1)
                R(12,0,4,5,'b52622')
    if z==5:
        hang(187,791,21,23,41,7,'bell',.97)
        hang(1672,2271,31,39,62,9,'chime',.74)
        for i in range(3):
            drum(3150+i*497,back(3150+i*497),.88 if i==1 else .58)
        for x in range(3114,4299,276):
            with tr(x,U(130,238),U(.31,.57),rot=U(-24,22)):
                ln(0,0,0,147,'582d2b',8)
                P('M-113 0Q-74 -68 0 -74Q51 -78 114 0Q73 -10 63 4Q34 -3 0 8Q-24 0 -61 10Q-92 -5 -113 0Z',
                  grad(0,-77,0,7,'ffe27e','fd8f3d','b12321'),ink,3.6)
                for i in range(-2,3):
                    L([(0,-74),(26*i,-49),(48*i,1)],ink,1.6)
    if z==6:
        hang(3100,3650,8,22,62,8,'lantern',.86)
        hang(3650,4337,22,2,36,9,'lantern',.9)
        market_stall(3240,back(3240),.84,2)
        tea_house(3652,back(3652),.69,'守岁坊')
        market_stall(4092,back(4092),.81,1)
        for x in (359,989,1413,2016,2388,2899,3401,3900,4272):
            with tr(x,U(75,143),U(.3,.48)):
                ln(0,-213,0,175,gold,5)
                for j in range(10):
                    with tr(0,j*15,rot=45*(-1)**j):
                        R(-9,-12,18,46,'cc2f22')
                        R(-9,-11,18,6,gold)
                        R(-9,24,18,5,gold)
                glow(0,18,159,'ff8a15',.27)
    if z==7:
        for x in (3257,3946):
            r=104 if x==3257 else 157
            y=back(x)-97
            glow(x,y,r*2.17,'ffc875',.69)
            O(x,y,r,grad(x,y-r,x,y+r,'fff9cd','f8c864',g.haze),cream,4)
            O(x,y,r+14,None,a(g.accent,.66),2)
            with tr(x,y):
                for k in range(11):
                    u=U(-67,60)
                    v=U(-67,59)
                    E(u,v,U(6,33),U(2,9),a('fbc37c',.47))
            for i in range(3):
                l.cloud(x+U(-136,101),back(x)-U(4,67),U(.65,1.17),cream)
        for x in (2912,3526,4201):
            l.snowy(x,back(x),1.17)
        for x in range(2788,GW+62,274):g.crystal(x,back(x),.43)
    if z==8:
        for x in (3123,3667,4191):
            for sign in (-1,1):chain(x+221*sign,-122,-sign,18,.86)
            censer(x,back(x),.81 if x!=3667 else 1.04)
        for i in range(46):
            x=U(0,GW)
            y=U(12,260)
            with tr(x,y,U(.37,.89),rot=U(-67,48)):
                leaf(-31,35,19,-36,22,g.deep,-17)
                ln(-36,42,17,-28,g.haze,1.3)
    if z==9:
        for j,x in enumerate((116,1062,2315,3108,4196)):
            floating_island(x,U(76,176),U(.43,.71),bool(j%2))
        whale_dream(3614,131,1.45)
        for i in range(3):
            whale_dream(3158+i*285,230+16*cos(i*3.26),.28)
        for i in range(27):
            x=U(-42,4371)
            l.cloud(x,back(x)+3,U(.26,1.12),ivory)

def inner_road():
    pigment=g.accent
    for s in (-1,1):
        for j in (13,19,36):
            line=[(x,center(x)+s*(radius(x)-j)) for x in range(-64,GW+63,12)]
            L(line,a(pigment,.42 if j<20 else .23),2.2 if j!=19 else 1.3)
    for i in range(6):
        x=327+i*733
        with tr(x,center(x),1,.45):
            for r in (99,108,119):O(0,0,r,None,a(pigment,.45),2)
            for j in range(16):
                with tr(rot=j*22.5):
                    O(0,113,3.6,a(pigment,.69))
                    if z in (0,3,6):
                        P('M0 -99Q-37 -62 0 -7Q38 -51 0 -99Z',a(pigment,.052),a(pigment,.46),1.9)
                    elif z in (2,5,8):
                        P('M0 -97L19 -49 36 -34 22 -16 9 -55 -11 -67Z',a(pigment,.36),a(pigment,.58),1.9)
                    elif z in (4,7,9):
                        P('M0 -98L14 -62 0 -8 -11 -69Z',a(pigment,.21),a(pigment,.53),1.9)
                    else:
                        L('M0 -9 Q35 -43 -2 -78 Q-13 -97 -21 -72 Q-16 -61 -11 -73',a(pigment,.61),2.9)
            O(0,0,15,None,a(pigment,.63),2.6)
            spark(0,0,13,a(pigment,.88))
    if z in (0,3):
        for j in range(72):
            x=U(0,GW)
            y=center(x)+U(-145,151)
            w=U(8,45)
            E(x,y,w,w*.31,None,a(g.accent,.16),1.2)
    elif z in (2,4,8):
        for x in range(66,GW+21,326):
            y=front(x)+6
            pts=[(x+U(-23,34),y-20*j) for j in range(7)]
            L(pts,g.deep,5)
            L(pts,a(g.accent,.61),1.9)
    elif z==7:
        for xx in range(484,GW,676):
            x0=xx+U(-42,80)
            for j in range(87):
                x=x0+U(-54,49)
                y=center(x)+U(-173,164)
                leaf(x,y,x+U(8,77),y+U(-1,3),U(1,4),a('fbe280',.48))

def inner_verges():
    for x in range(-14,GW+19,146):
        y=front(x)+U(72,130)
        rock(x,y,U(.69,1.57))
        if z in (3,7,8):
            g.crystal(x,y+31,U(.17,.55))
            with tr(x,0,1,-1):
                g.crystal(0,-7,U(.11,.42))
        elif z in (0,1,5,6,9):
            fol(x,y,146,81,[g.deep,g.edge,g.mid,mix(g.edge,g.stone,.52)],131)
            if z!=6:fol(x,-41,161,79,[g.deep,g.deep,g.edge,g.mid],127)
        elif z in (2,4):
            for k in range(3):
                u=x+U(-72,63)
                P([(u,y+16),(u+34,y-85),(u+64,y-66),(u+91,y+8)],g.edge,g.deep,3)
    if z in (0,1,5,6):
        for i,x in enumerate(range(37,GW+40,299)):
            for sign in (-1,1):
                u=x+sign*78
                y=center(u)+sign*(radius(u)+4)
                R(u-13,y-42,26,52,g.edge)
                E(u,y-43,16,8,g.stone,g.deep,2)
                for k in range(3):R(u-14,y-27+k*4,28,2,g.accent)
                if i%3==0 and sign<0:lantern(u,y-69,.48,-42)
    R(0,0,GW,810,grad(0,0,0,810,'05142647','06132800','04111100','0012289c'))

def wild_crane(phase):
    """The elbow and primaries change direction at different times."""
    for side in (1,-1):
        if side < 0:
            # Tail, two legs and a folded neck, all pointing to the right.
            ln(-61,10,-13,-1,'312738',2.7)
            ln(-55,15,-21,1,'312738',2.1)
            P('M-37 -6Q-11 -18 8 -7C16 -4 25 -5 28 -12Q28 -19 40 -17L39 -10Q27 -9 23 -2Q9 12 -15 4L-43 1 -28 -3Z',
                grad(0,-12,0,7,'fff5da','f5e6b7','afbdbb'),ink,1.6)
            P('M38 -16L63 -10 38 -10Z','de843d',ink,1.1)
            O(34,-16,4.7,red,ink,1.5)
            O(36,-14,1.7,ink)
        f=phase+side*.24
        # In projection, a downstroke sweeps in toward the tail.
        armx=7+side*15-7*cos(f)
        army=-19*sin(f)-4
        wristx=armx-12+side*7
        wristy=army-13*sin(f-.57)
        tipx=wristx-26+side*3
        tipy=wristy-13*sin(f-1)
        path=[(-18,2),(10,-4),(armx,army),(wristx,wristy),(tipx,tipy)]
        for j in range(6):
            path.append((tipx+3+j*3,tipy+4+j*1.7))
            path.append((tipx-2+j*3,tipy+5+j*1.7))
        path.extend([(wristx-7,wristy+14),(-17,3)])
        P(path,ink,ink,1.2)
        color='b0c5c3' if side>0 else cream
        P([(-18,0),(10,-4),(armx,army),(wristx,wristy),
            (tipx+8,tipy+1),(tipx+19,tipy+6),(tipx+10,tipy+5),
            (wristx-3,wristy+12),(-15,4)],color,ink,1.2)
        ln(armx,army+2,wristx,wristy+3,'fffef7',2.6)

def moth(phase):
    wing=.15+.8*(.5+.5*cos(phase))
    for side in (-1,1):
        with tr(0,0,side*wing,.8+.2*sin(phase)):
            P('M0 0Q-17 -28 -36 -23Q-34 -4 -21 3Q-35 13 -18 20Q-4 25 0 0Z',
              grad(0,-29,0,19,'f5fddd','3dd7b6','164e67'),ink,2.1)
            L('M0 0Q-17 -5 -32 -19 M-1 1L-20 4 M-1 1L-16 17',cream,1.8)
            O(-18,12,3.9,gold,ink,1.7)
    E(0,0,2.4,15,ink)
    L('M-7 -22L0 -10 7 -22',ink,1.7)

def sky_fish(phase):
    with tr(1,0,.85):
        for side in (-1,1):
            with tr(-37,0,.84+.2*cos(phase),side,rot=sin(phase)*16):
                P('M0 1Q-25 -40 -51 -36Q-46 -4 -29 0Q-21 9 0 1Z',
                   grad(-49,0,0,-26,'c42927','faae47','fff3a2'),ink,2)
                L('M-5 1Q-25 -21 -40 -23 M-4 0Q-25 -8 -38 -14',cream,1.7)
            with tr(-4,side*7,1,side,rot=sin(phase-.7)*10):
                P('M-13 2L-28 28 -15 19 -6 33 20 18 16 1Z',red,ink,2)
        P('M-47 -3Q-7 -40 40 -25Q68 -16 77 0Q62 18 34 24Q-1 31 -47 2Z',
          grad(0,-26,0,29,'ff6827','ffd36e','fff5b3','f65c17','942229'),ink,2.6)
        for j in range(4):
            u=-29+j*17
            for k in range(3):
                v=(k-1)*(6+j*2.8)
                L([(u+6,v-4),(u,v),(u+6,v+4)],'c74d2c',1.9)
        L('M34 -25Q16 0 36 23 M60 9Q72 8 75 1 Q84 -9 88 3',ink,2.1)
        O(48,-5,11,cream,ink,2.2)
        O(49,-6,7,ink)
        O(50,-10,3,cream)
        glow(12,0,47,'ffa320',.44,.7)

def lamp():
    q='M-17 20Q-29 0 -23 -26Q0 -33 23 -26Q29 0 17 20Z'
    P(q,grad(0,-27,0,23,'ee5732','ff9c2c','ffdf78','fffceb'),red,2.3)
    with clip(q):
        for u in (-19,19):ln(u,-28,u*.72,24,'ad382761',1.5)
        P('M-1 -16L10 -4 0 9 -10 -4Z','c23e1d')
        spark(0,-4,6.2,cream)
    E(0,20,17,3.9,gold,'9f3022',1.9)
    P('M-6 19L0 4 6 19Z',cream)
    knot(0,26,.7)
    L('M0 28L-6 35 -1 42 M0 29L5 36 2 42',red,2.4)

def paper_sail(phase):
    color=grad(-36,-4,31,15,'b0825f','ffefbc','d2a569','fcd798','a7713f')
    path=[]
    for x in range(-34,35,2):
        path.append((x,8*sin((x-7)*.083+phase)))
    P(path+[(x,v+13+cos(phase)*3) for x,v in reversed(path)],color,'773325',1.6)
    x,y=path[7]
    R(x,y+3,7,7,'b32918')
    for j in range(5):
        u,v=path[14+j*3]
        ln(u,v+1,u,v+8,'693825',1.5)

def ambient_items(draw):
    for i in range(8):
        f=i*pi/4
        draw('airCrane'+str(i),152,136,lambda:wild_crane(f))
        draw('airFish'+str(i),176,116,lambda:sky_fish(f))
        draw('airMoth'+str(i),92,76,lambda:moth(f))
        draw('airScroll'+str(i),88,64,lambda:paper_sail(f))
    draw('airLamp',64,100,lamp)
    def ripple():
        E(0,0,52,16,None,'d5effa',3)
        E(-2,3,37,9,None,'addfe1aa',2.7)
        leaf(-29,-15,21,-14,4,cream,-6)
    def bubble():
        O(0,0,27,radial(0,0,26,'98d3f300','abe8f643','9bffff96'),'adf4ff',2.1)
        L('M-18 -8Q-15 -19 -4 -20',cream,4.7)
        O(15,13,3.7,'90f2ff')
    draw('airRipple',116,56,ripple)
    draw('airBubble',72,72,bubble)
