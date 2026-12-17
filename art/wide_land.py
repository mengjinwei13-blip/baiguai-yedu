"""Wider illustrated roads, with distance and collision shared with src/terrain.js.

Run python art/wide_land.py to bake all twenty maps, or pass a list of region
numbers. The game reads three 2304x810 road and foreground tiles, a 2688x810
parallax sky and two 2160x810 secluded path tiles per region. A 1440x270
miniature of each secluded path is used only on the quest and game boards.
"""
import argparse
import os
from pathlib import Path
import sys
import math
from functools import lru_cache
import base
from PIL import Image
import numpy as np

WIDTH, INNER, SKY, HEIGHT = 6912, 4320, 2688, 810
AA = 1.5
# A single drawing surface per process keeps land and sky seams continuous.
base.slab = base.sk.Surface(round(WIDTH * AA), round(HEIGHT * AA))
base.c = base.slab.getCanvas()
from base import ROOT, OUT, c, slab, sk, grad, radial, a, mix, seed, U, I, ch, tr, clip
from base import P, L, ln, E, O, R, T, vt, leaf, glow, spark, cream, red, gold, ink, black, ivory
from math import pi, sin, cos
import land as land
import grotto as cave
from world import pagoda, maple, mountain, grass, rock, fol, lotus, bridge, lantern, roof, inn, bell, knot
from ferry import song
from actors import flame
import wide_scenes as scenic

# These curves are also sampled by qa/terrain/check.mjs.
def middle(x, z):
    return 513 + sin(x / 535 + z * 1.1) * 23 + sin(x / 207 - z * 1.33) * 12

def width_at(x, z):
    return 194 + sin(x / 391 + z * .53) * 12 + sin(x / 166 - z * .94) * 5

def center(x):
    return middle(x, z)

def radius(x):
    return width_at(x, z)

def top(x):
    return center(x) - radius(x)

def bottom(x):
    return center(x) + radius(x)

def clear():
    c.resetMatrix()
    c.clear(0)
    c.scale(AA, AA)

def picture(w):
    data = slab.makeImageSnapshot().toarray(colorType=sk.ColorType.kRGBA_8888_ColorType,
                                              alphaType=sk.AlphaType.kUnpremul_AlphaType)
    return Image.fromarray(data[:, :round(w * AA)].copy()).resize((w, HEIGHT), Image.Resampling.LANCZOS)

def paper(image, grain):
    """Fine ink tooth plus slow, hand-laid paper fibres. Keep alpha unmodified."""
    w, h = image.size
    pixel = np.asarray(image).copy()
    noise = np.random.default_rng(130991 + z)
    fibres = noise.normal(0, grain * .63, (h // 2, w // 7)).astype(np.float32)
    low = np.asarray(Image.fromarray(fibres).resize((w, h), Image.Resampling.BILINEAR))
    high = noise.normal(0, grain, (h, w)).astype(np.float32)
    jitter = low + high
    for chan in range(3):
        pixel[:, :, chan] = np.clip(pixel[:, :, chan] + jitter, 0, 255).astype(np.uint8)
    return Image.fromarray(pixel)

def export(image, key, grain=2.2, quality=88):
    if grain:
        image = paper(image, grain)
    dst = target / (key + '.webp')
    tmp = dst.with_suffix('.pending')
    image.save(tmp, 'WEBP', quality=quality, method=4)
    tmp.replace(dst)

def select_region(n):
    global z, bright, face, shade, terra, accent, light, haze, near, rockcolor, water, trim
    z = n
    cave.choose_grotto(n)
    land.GROUND = WIDTH
    land.center = center
    land.dist = radius
    cave.GW = INNER
    terra, shade, accent, light, haze = land.dirt, land.edge, land.trim, land.moon, land.haze
    near, rockcolor, water, trim = land.near, land.far, land.water1, land.trim
    scene = scenic.Theme(z, terra, shade, accent, light, haze, near, rockcolor, water)
    scenic.select(scene, center, radius)

def sky():
    clear()
    seed(251 + z)
    R(0, 0, SKY, HEIGHT, grad(0, 415, 0, 810, water, near))
    with tr(0, 0, 1, .868):
        land.skyart()
    R(0, 648, SKY, 170, grad(0, 648, 0, 794, a(near, 0), near))
    for j in range(610):
        x, y = U(-32, SKY), U(665, 816)
        leaf(x, y, x + U(11, 111), y + U(-2, 1), U(.3, 3), a(ch([trim, haze, water, near]), .16))
    # Wispy layers of atmospheric perspective above the back edge of the road.
    for j in range(79):
        x, y = U(-430, SKY), U(130, 315)
        leaf(x, y, x + U(69, 391), y + U(-13, 2), U(1, 17), a(haze, U(.025, .12)), U(-14, 17))
    scenic.horizon()
    return picture(SKY).convert('RGB')

def banks(w, extra=0):
    xs = list(range(-40, w + 55, 8))
    rear = [(x, top(x) - extra - 7 + U(-2.8, 1)) for x in xs]
    front = [(x, bottom(x) + extra + 6 + U(-1, 3)) for x in reversed(xs)]
    return rear, front

def basin(rear, front, inner=False):
    dark = cave.deep if inner else near
    warm = cave.stone if inner else terra
    lip = cave.edge if inner else shade
    shape = rear + front
    width = INNER if inner else WIDTH
    with tr(0, 29):
        P(shape, dark, ink, 4)
    with clip(front + [(-55, 839), (width + 60, 839)]):
        for u in range(-26, width + 20, 53):
            b = bottom(u)
            h = U(39, 67)
            path = [(u, b - 6), (u + 55, b - 11), (u + 48, b + h), (u - 6, b + h + 4)]
            P(path, mix(lip, dark, U(.2, .76)), a(ink, .75), 2.2)
            ln(u + 2, b + 5, u + 49, b + 3, a(warm, .8), 1)
    P(shape, warm, dark, 5)
    L(rear, a(ink, .67), 3.2)
    with tr(0, 4):
        L(rear, a(cave.accent if inner else haze, .63), 1.4)
    return shape

def tessellate(w, mid, dark, hi, spacing, height, inkline, inner=False):
    """Run broken flagstones round each bend without horizontal repetition."""
    rows = int(240 / height)
    for j in range(-rows - 1, rows + 2):
        x = -spacing * (.85 + (j % 2) * .5)
        while x < w + spacing:
            span = spacing * U(.75, 1.19)
            y = center(x) + j * height + U(-2, 2)
            y2 = center(x + span) + j * height + U(-2, 2)
            n = U(4, 11)
            shape = [(x + 2, y + n), (x + n, y + 1), (x + span - 11, y2 + 1),
                     (x + span - 1, y2 + 7), (x + span - 3, y2 + height - 6),
                     (x + span - n, y2 + height - 1), (x + 9, y + height), (x + 2, y + height - n)]
            color = mix(mid, ch([dark, dark, hi, hi, mid]), U(.03, .26 if inner else .18))
            P(shape, a(color, .78), a(inkline, .55), 1.25)
            ln(x + n + 1, y + 2, x + span - 12, y2 + 2, a(hi, .42), 1.5)
            if I(0, 4) == 0:
                u = x + span * U(.2, .5)
                L([(u, y + height - 2), (u + 14, y + height - 10), (u + 8, y + height - 15),
                   (u + 34, y + height - 21)], a(inkline, .36), 1.4)
            if I(0, 5) == 0:
                pts = [(x + U(11, span - 14), y + U(1, height)) for _ in range(3)]
                P(pts, a(hi, .053))
            x += span

def brush_floor(w, stripe, dark, hi, rain=False):
    for i in range(int(w / 3)):
        x = U(-70, w)
        y = center(x) + U(-227, 236)
        u = x + U(42, 203)
        leaf(x, y, u, y + U(-15, 13), U(6, 74), a(ch([stripe, hi, dark]), U(.03, .13)), U(-21, 17))
    if rain:
        for i in range(round(w / 168)):
            x = i * 168 + U(-30, 49)
            y = center(x) + U(-138, 101)
            E(x, y, U(41, 127), U(13, 34), a(water, .28))
            for j in range(8):
                u = x + U(-73, 53)
                leaf(u, y - 3 * j, u + U(12, 58), y - 3 * j, 1.3, a(hi, .33))

def weathered_wood(w):
    ds, ms, hi = cave.deep, cave.stone, cave.accent
    for x in range(-38, w + 56, 71):
        y = center(x)
        with tr(x, y, rot=U(-.31, .31)):
            R(-35, -251, 69, 502, a(ch([ds, cave.mid, hi, ms]), U(.06, .14)))
            ln(-35, -240, -35, 240, a(ds, .61), 3.8)
            ln(-32, -240, -32, 240, a(hi, .27), 1.4)
            for j in range(33):
                u, v = U(-30, 32), U(-247, 204)
                leaf(u, v, u + 1, v + U(19, 123), U(.5, 3.2), a(ch([ds, hi]), U(.06, .24)), U(-5, 6))
            for sign in (-1, 1):
                v = (radius(x) - 36) * sign
                for u in (-23, 23):
                    O(u, v, 4.2, mix(ms, ds, .77), ds, 1.4)
                    O(u - 1, v - 1.4, 2.1, a(hi, .55))

def street():
    clear()
    seed(z + 3501)
    rear, front = banks(WIDTH, 2)
    area = basin(rear, front)
    with clip(area):
        R(0, 208, WIDTH, 574, grad(0, 260, 0, 783, shade, terra, terra, shade))
        if z in (0, 2, 5, 6, 9):
            tessellate(WIDTH, terra, shade, haze, [113, 0, 133, 0, 0, 107, 97, 0, 0, 165][z],
                       [37, 0, 51, 0, 0, 41, 28, 0, 0, 49][z], mix(near, shade, .2))
        brush_floor(WIDTH, terra, shade, haze, z in (1, 3, 5))
        for i in range(6821):
            x = U(-55, WIDTH)
            y = center(x) + U(-221, 221)
            leaf(x, y, x + U(4, 27), y + U(-4, 5), U(.4, 2.4), a(ch([near, terra, light, trim]), U(.08, .31)))
        scenic.route_detail()
        # Cool shadows under the bank and warm glints on the crest of the stones.
        for edge in (-1, 1):
            band = [(x, center(x) + edge * radius(x)) for x in range(-45, WIDTH + 87, 13)]
            for thick, alpha in ((146, .105), (93, .115), (51, .119), (21, .14)):
                L(band, a(near, alpha), thick)
            for j in range(401):
                x = U(0, WIDTH)
                y = center(x) + edge * (radius(x) - U(-9, 32))
                E(x, y, U(22, 72), U(5, 18), a(ch([near, shade]), .11))
        R(0, 220, WIDTH, 589, grad(0, 240, 0, 790, a(near, .39), a(near, .05), a(near, .015), a(near, .43)))
    L(front, a(shade, .87), 6.1)
    with tr(0, -3):
        L(front, a(haze, .48), 1.5)
    scenic.landmarks()
    scenic.verges()
    return picture(WIDTH)

def foreground():
    clear()
    seed(7008 + z)
    scenic.foreground()
    return picture(WIDTH)

def inside():
    clear()
    seed(1128 + z)
    R(0, 0, INNER, HEIGHT, grad(0, 310, 0, 728, cave.mid, cave.edge, cave.deep))
    with tr(0, 0, 1, .865):
        cave.backdrop()
    scenic.inner_horizon()
    rear, front = banks(INNER, 1)
    area = basin(rear, front, True)
    with clip(area):
        R(0, 220, INNER, 580, grad(0, 264, 0, 777, cave.edge, cave.stone, mix(cave.edge, cave.stone, .75), cave.deep))
        if z in (0, 1, 5, 6):
            weathered_wood(INNER)
        elif z not in (3, 7):
            tessellate(INNER, cave.stone, cave.edge, cave.mid, 172, 61, cave.deep, True)
        else:
            for j in range(90):
                x = U(-36, INNER)
                y = center(x) + U(-164, 182)
                L([(x, y), (x - 16, y - 33), (x + 25, y - 42), (x + 8, y - 64)], a(cave.accent, .23), 1.5)
        brush_floor(INNER, cave.stone, cave.deep, cave.accent, False)
        for j in range(1307):
            x = U(-30, INNER)
            y = center(x) + U(-214, 214)
            leaf(x, y, x + U(2, 33), y + U(-2, 3), U(.4, 2.6), a(ch([cave.deep, cave.accent, cave.mid]), .26))
        scenic.inner_road()
        R(0, 240, INNER, 544, grad(0, 282, 0, 754, a(cave.deep, .49), a(cave.mid, .12), a(cave.deep, .15), a(cave.deep, .61)))
    with tr(0, 3):
        L(front, cave.accent, 1.8)
    scenic.inner_verges()
    return picture(INNER).convert('RGB')

def preview(im, key, size):
    qa.mkdir(parents=True, exist_ok=True)
    im.resize(size, Image.Resampling.LANCZOS).convert('RGB').save(qa / (key + '.jpg'), quality=92, subsampling=0)

def weather(folder):
    global target
    target = folder
    target.mkdir(parents=True, exist_ok=True)
    select_region(0)
    def draw(name, w, h, build):
        # Build the sprite in a small corner of the shared canvas, with
        # 2x supersampling for the fine details of the plumage.
        c.resetMatrix()
        c.clear(0)
        with tr(w, h, 2):
            build()
        data = slab.makeImageSnapshot(sk.IRect.MakeWH(w * 2, h * 2)).toarray(
            colorType=sk.ColorType.kRGBA_8888_ColorType, alphaType=sk.AlphaType.kUnpremul_AlphaType)
        img = Image.fromarray(data).resize((w,h), Image.Resampling.LANCZOS)
        export(img,name,0,94)
    scenic.ambient_items(draw)
    print('ambient frames ready', flush=True)

def bake(n, folder, part):
    global target, qa
    qa = ROOT / 'qa' / 'terrain'
    target = folder
    target.mkdir(parents=True, exist_ok=True)
    select_region(n)
    if part in ('all', 'main'):
        far = sky()
        export(far, f'sky{n}', 2.3, 89)
        path, leaves = street(), foreground()
        for j in range(3):
            crop = (j * 2304, 0, (j + 1) * 2304, HEIGHT)
            export(path.crop(crop), f'land{n}_{j}', 2.6, 90)
            export(leaves.crop(crop), f'leaf{n}_{j}', 1.6, 88)
        row = far.resize((WIDTH, HEIGHT)).convert('RGBA')
        row.alpha_composite(path)
        row.alpha_composite(leaves)
        preview(row, f'road{n}', (1728, 203))
        for k, x in enumerate([0, 2254, 4408, WIDTH - 1440]):
            cam = round(x * (SKY - 1440) / (WIDTH - 1440))
            frame = far.crop((cam, 0, cam + 1440, HEIGHT)).convert('RGBA')
            frame.alpha_composite(path.crop((x, 0, x + 1440, HEIGHT)))
            frame.alpha_composite(leaves.crop((x, 0, x + 1440, HEIGHT)))
            preview(frame, f'frame{n}-{k}', (960, 540))
        print(f'region {n} main road ready', flush=True)
    if part in ('all', 'inner'):
        secret = inside()
        for j in range(2):
            export(secret.crop((2160 * j, 0, 2160 * (j + 1), HEIGHT)), f'inner{n}_{j}', 2.4, 90)
        export(secret.resize((1440, 270), Image.Resampling.LANCZOS), 'inner' + str(n), 0, 84)
        preview(secret, f'inner{n}', (1728, 324))
        preview(secret.crop((INNER - 1440, 0, INNER, HEIGHT)), f'alcove{n}', (960, 540))
        print(f'region {n} secluded path ready', flush=True)

if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('regions', type=int, nargs='*')
    parser.add_argument('--draft', action='store_true')
    parser.add_argument('--part', choices=['all', 'main', 'inner', 'motion'], default='all')
    parser.add_argument('--jobs', type=int, default=1)
    opt = parser.parse_args()
    folder = ROOT / 'qa' / 'terrain' / 'draft' if opt.draft else OUT
    if opt.part in ('motion', 'all'):
        weather(folder)
    if opt.part == 'motion':
        raise SystemExit
    work = [(n, folder, opt.part) for n in opt.regions or range(10)]
    if opt.jobs > 1:
        from multiprocessing import Pool
        with Pool(opt.jobs) as pool:
            pool.starmap(bake, work)
    else:
        for args in work:
            bake(*args)
