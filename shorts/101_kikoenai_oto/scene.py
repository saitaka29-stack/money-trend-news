"""若者を追い払うスピーカーの音が、ケータイの着信音になる（最後は最初の画に戻る）"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../common"))
from people import *
BAR = END / T["bars"]; e8 = BAR / 8
BRK, WHT, RED, DARK = mat("F28C5B", .75), mat("FFF8EC", .5), mat("F0364B", .35, coat=.5), mat("22304F", .45)
SILV, GLASS, WOOD = mat("DDE3EE", .25, .8), mat("BDEBFF", .25, emit=.45), mat("D9924B", .5, coat=.3)
# ---- 店の前（x=0） ----
box((60, 60, .3), (0, 0, -.16), mat("6FC6D9", .9), bevel=0); box((14, 7, .1), (0, -1, -.02), mat("E8E2F4", .6), bevel=.03)
for i in range(-6, 7): box((.03, 7, .01), (i * 1.1, -1, .035), mat("CFC6E4", .6), bevel=0)
box((60, .2, 30), (0, 9, 10), mat("8ED8F8", .9, emit=.15), bevel=0)
for x, z, s in ((-3.2, 8.3, 1), (3.0, 9.4, 1.2)): [ball(.6 * s, (x + d * s, 8, z + h * s), WHITE, scale=(1, .4, .8)) for d, h in ((-.7, 0), (0, .3), (.7, 0))]
box((6.4, 1.6, 5.2), (0, 2.4, 2.6), BRK, bevel=.06); box((6.7, 1.8, .3), (0, 2.4, 5.3), WHT, bevel=.05)
for z in range(8):
    for i in range(7): 
        if (z + i) % 3 == 0: box((.7, .03, .22), (-2.7 + i * .9, 1.6, .4 + z * .62), mat("E0743F", .8), bevel=.01)
box((2.3, .1, 1.7), (-1.5, 1.58, 1.55), WHT); box((2.1, .08, 1.5), (-1.5, 1.54, 1.55), GLASS); box((1.25, .1, 2.3), (1.6, 1.58, 1.15), WHT); box((1.05, .08, 2.1), (1.6, 1.54, 1.15), GLASS); ball(.07, (1.2, 1.45, 1.1), SILV)
for i in range(9): box((.72, 1.1, .1), (-2.88 + i * .72, 1.15, 2.85), RED if i % 2 else WHT, bevel=.03).rotation_euler = (.35, 0, 0)
box((2.4, .14, .7), (-1.2, 1.5, 4.55), DARK, bevel=.08); text("SHOP", .5, (-1.2, 1.41, 4.55), WHITE)
def horn(k=1):
    """スピーカーのキャラ"""
    r = empty(); box((1.15, .55, 1.15), (0, .3, 0), RED, r, .14); cyl(.5, .1, (0, 0, 0), WHT, r, rot=(math.pi / 2, 0, 0)); cyl(.42, .12, (0, -.02, 0), mat("3B2A55", .6), r, rot=(math.pi / 2, 0, 0))
    cyl(.14, .2, (0, -.06, 0), mat("FFBE1A", .3, coat=.5), r, rot=(math.pi / 2, 0, 0), bevel=.06); [box((.1, .1, .3), (q * .3, .25, .7), DARK, r, .03) for q in (-1, 1)]
    for q in (-1, 1): ball(.2, (q * .3, -.02, .58), WHT, r, (1, .6, 1)); ball(.11, (q * .3, -.13, .58), EYE, r); ball(.035, (q * .3 - .04, -.23, .63), WHITE, r)
    for q in (-1, 1): box((.3, .07, .07), (q * .3, -.12, .83), EYE, r, .02).rotation_euler = (0, q * .35, 0)
    return r
HN = horn(); HN2 = horn()
WV = ring_wave("FFE03A", 6, .035); WP = ring_wave("FF4FA3", 5, .04)
KIDS = [Person(c, h, st, .92) for c, h, st in (("FFB400", "2B211C", "cap"), ("2EC4B6", "6B3F2A", ""), ("9B6BFF", "2B211C", "long"), ("FF7F11", "3A2A20", "bun"))]
KP = [(-1.55, -1.5), (-.5, -2.0), (.55, -1.6), (1.5, -2.1)]
DAD = Person("5D7A99", "9A9AA5", "", 1.15, glasses=True)
# ---- ケータイになる（x=20） ----
def room(x, wall, floor): box((18, .3, 18), (x, 3, 5), mat(wall, .85), bevel=0); box((18, 16, .3), (x, -2, -.15), mat(floor, .7), bevel=0)
room(20, "7B5CF0", "9C82FF")
for i in range(16): a = i * 2.4; ball(.16 + .05 * (i % 3), (20 + 3.2 * math.sin(a * 1.3), 2.75, 1 + i * .42), mat(("FFE03A", "FF8FAB", "8FE3FF")[i % 3], .5, emit=.3), scale=(1, .2, 1))
def keitai():
    r = empty(); c = mat("FF4FA3", .25, coat=.7); box((1.0, .24, 1.25), (0, 0, .62), c, r, .1); U = empty((0, .02, 1.3), r); box((1.0, .2, 1.3), (0, 0, .66), c, U, .1)
    box((.84, .04, 1.02), (0, -.1, .68), mat("C9F4FF", .4, emit=.5), U, .03); cyl(.07, 1.0, (0, 0, 1.3), SILV, r, rot=(0, math.pi / 2, 0)); cyl(.035, .5, (.38, 0, 1.45), SILV, U); ball(.07, (.38, 0, 1.72), c, U)
    for i in range(3):
        for j in range(4): box((.22, .06, .13), (-.28 + i * .28, -.13, .2 + j * .2), WHT, r, .03)
    cyl(.14, .06, (0, -.13, 1.08), SILV, r, rot=(math.pi / 2, 0, 0)); U.rotation_euler = (-.12, 0, 0)
    return r, Face(U, 0, -.14, .74, 1.0)
KT, KTF = keitai()
HERO = Person("FFB400", "2B211C", "cap", 1.15)
# ---- 教室（x=40） ----
room(40, "FFE9B8", "E0B27A")
box((5.6, .14, 2.5), (40, 2.75, 3.3), WOOD, bevel=.05); box((5.3, .1, 2.2), (40, 2.66, 3.3), mat("2F7D5B", .8), bevel=.02); text("1+1=", .8, (39.3, 2.58, 3.45), WHITE)
TEA = Person("3A86FF", "8A8A95", "", 1.25, glasses=True)
box((6, 1.6, .55), (40, 2.0, .27), WOOD, bevel=.05)
def desk(x, y):
    box((1.35, .8, .12), (x, y, .78), WOOD, bevel=.04); [cyl(.05, .75, (x + a * .55, y + b * .3, .38), SILV, v=12) for a in (-1, 1) for b in (-1, 1)]
for x in (38.7, 41.3): desk(x, -.9)
STU = [Person(c, h, st, .95) for c, h, st in (("2EC4B6", "6B3F2A", ""), ("9B6BFF", "2B211C", "long"))]
# ---- 変身（x=60） ----
room(60, "1FB8A6", "19A594")
DISC = cyl(1.75, .25, (60, 0, .12), WHT, bevel=.06); ARW = empty((60, -.3, 2.2)); AM = mat("FFE03A", .4, emit=.8)
box((.75, .18, .3), (-.2, 0, 0), AM, ARW); prism([(0, -.42), (.55, 0), (0, .42)], .18, (.12, 0, 0), AM, ARW)
for x in (0, 20, 40, 60): area((x - 4, -8, 9), (x, 0, 1.5), 4, 800, (1, .95, .88)); area((x + 5, -7, 5), (x, 0, 1.5), 5, 330, (.87, .93, 1))

C0 = ((0, 1, 3.55), (0, -5.2, 3.75)); SHOP = ((0, 0, 2.35), (0, -14.6, 4.2)); MID = ((.2, -1, 1.9), (.2, -11.2, 2.8))
KC = ((20, 0, 2.0), (20, -10.0, 2.6)); KZ = ((20, -.3, 2.3), (20, -7.6, 2.6)); CL = ((40, 0, 2.2), (40, -11.6, 3.9)); CLT = ((40, 1, 2.6), (40, -9.4, 3.6)); TR = ((60, 0, 1.9), (60, -10.8, 2.8))
CUT = .001; RUN = S[1] + D[1] * .56; CATCH = S[3] + D[3] * .45; RINGT = S[4] + .1; MORPH = S[5] + D[5] * .5; HOME = S[6] + D[6] * .5
MOVES = [(S[1] - .2, .9, SHOP), (S[2] - .1, .8, MID), (S[3] - .08, CUT, KC), (CATCH, .9, KZ), (S[4] - .08, CUT, CL), (S[4] + D[4] * .45, .8, CLT), (S[5] - .08, CUT, TR), (S[6] - .08, CUT, SHOP), (HOME, 1.1, C0)]
json.dump(dict(run=RUN, catch=CATCH, ring=RINGT, morph=MORPH, home=HOME), open(f"{W}/events.json", "w"))
def waves(t, arr, x, y, z, on, r=1.5, dy=-1.6, sp=1.0):
    for i, o in enumerate(arr):
        u = (t / (BAR / 2) * sp + i / len(arr)) % 1; o.location = (x, y + dy * u, z) if on else HIDE; o.scale = (.35 + r * u, 1, .35 + r * u)
def update(t):
    look(*cams(t, C0, MOVES)); shop = t < S[3] - .08 or t >= S[6] - .08; last = t >= S[6] - .08
    pu = 1 + .09 * abs(math.sin(math.pi * t / (BAR / 4)))
    HN.location = (0, 1.0, 3.55); HN.scale = (pu, 1, pu); HN.rotation_euler = (0, .06 * math.sin(2 * math.pi * t / BAR), 0)
    waves(t, WV, 0, .8, 3.55, shop, 1.9 if t < S[1] or t > HOME else 2.6, -2.2)
    for i, (k, (x, y)) in enumerate(zip(KIDS, KP)):
        q = -1 if i < 2 else 1; u = cl((t - RUN - .12 * i) / 1.1); hurt = t > S[1] + D[1] * .3
        if last:                                    # 最後はケータイを持って平気な顔で戻ってくる
            e = ease(t, S[6] + .1 * i, .8); k.at(t, x + q * 4.5 * (1 - e), y, rot=q * 1.2 * (1 - e), walk=1 if 0 < e < 1 else 0, up=beat(t + i * .1, BAR, .12), arms=(1, .2), ph=i)
        else:
            k.at(t, x + q * 5.5 * u * u, y, rot=q * 1.3 * cl(u * 4), up=(0 if hurt else beat(t + i * .13, BAR, .1)), arms=(2, 2) if hurt else (.2, .6), walk=1 if u > 0 else 0, sad=hurt, ph=i, tilt=.08 * math.sin(t * 30) * (hurt and u == 0))
        if t < S[1] - .2 or S[2] - .1 < t < S[6] - .08: k.r.location = HIDE
    # 大人は平気、若者はつらい
    w = ease(t, S[2] - .3, .9)
    if S[2] - .3 < t < S[3]:
        DAD.at(t, 5 - 3.75 * w, -1.2, rot=-.3, walk=1 if w < 1 else 0, arms=(.1, 1.0 if t > S[2] + D[2] * .4 else .2), ph=2)
        if t > S[2] - .05: KIDS[0].at(t, -1.1, -1.3, rot=.2, arms=(2, 2), sad=True, tilt=.08 * math.sin(t * 30))
    else: DAD.r.location = HIDE
    # 着信音にしてしまう
    c = S[3] - .08 <= t < S[4] - .08; g = ease(t, CATCH - .5, .5)
    HN2.location = (18.75, .2, 3.9) if c else HIDE; HN2.scale = (.8 * pu, .8, .8 * pu); HN2.rotation_euler = (0, .2, .35)
    if c:
        HERO.at(t, 19.05, .6, arms=(1.2, 1.2), up=beat(t, BAR, .07) + hop(t, CATCH + .2, .4, .3), ph=1)
        for i, o in enumerate(WV):
            u = (t / BAR * 1.6 + i / 6) % 1; p = mix((18.75, -.1, 3.9), (20.7, -1.0, 1.9), u); o.location = p if t < CATCH + .5 else HIDE; o.scale = (.55 - .42 * u,) * 3
        KT.location = (20.7, -1.15, .35 + beat(t, BAR, .08)); KT.scale = (1 + .15 * back(t, CATCH, .35) + .04 * math.sin(t * 50) * (t > CATCH),) * 3; KT.rotation_euler = (0, .12 * math.sin(t * 40) * (t > CATCH), .1)
        waves(t, WP, 20.7, -1.3, 2.3, t > CATCH + .3, 1.5, -.3)
    else: HERO.r.location = HIDE
    # 教室
    r = S[4] - .08 <= t < S[5] - .08
    if r:
        TEA.at(t, 40.1 + .25 * math.sin(t * 1.7), 1.7, .55, rot=.25 * math.sin(t * 1.7), arms=(.3, 1.5), ph=2, tilt=.04 * math.sin(t * 3)); on = t > RINGT
        for i, s in enumerate(STU): s.at(t, 38.7 + 2.6 * i, -.05, rot=(-.5 if i else .5), arms=(.3, .3) if not on else (.5, 1.2), up=hop(t, RINGT + .15 + .1 * i, .35, .3) + beat(t, BAR, .04), ph=i)
        KT.location = (38.35, -1.0, .84); KT.scale = (.52,) * 3; KT.rotation_euler = (0, .16 * math.sin(t * 45) * ((t * 2 / BAR) % 1 < .7), .15); waves(t, WP, 38.35, -1.2, 1.5, on, .85, -.2)
    KTF.set(t, ph=1)
    # 迷惑な機械 → 便利な道具
    m = S[5] - .08 <= t < S[6] - .08
    if m:
        u = back(t, MORPH, .5); v = ease(t, MORPH - .15, .35)
        HN2.location = (60, 0, 2.1 + beat(t, BAR, .15)) if v < 1 else HIDE; HN2.scale = (max(.01, 1.5 * (1 - v)),) * 3; HN2.rotation_euler = (0, 0, 9 * v * v)
        KT.location = (60, 0, .3 + beat(t, BAR, .15)) if t > MORPH else HIDE; KT.scale = (max(.01, 1.3 * u),) * 3; KT.rotation_euler = (0, .1 * math.sin(t * 40) * (t > MORPH + .6), 5 * (1 - cl((t - MORPH) / .6)) ** 2)
        waves(t, WV, 60, -.4, 2.1, v < .5, 2, -1); waves(t, WP, 60, -.4, 2.3, t > MORPH + .4, 2, -1)
    elif not c and not r: HN2.location = KT.location = HIDE
    if not (c or r or m): waves(t, WP, 0, 0, 0, False)
    ARW.location = HIDE
    if last and t < HOME + .9: KT.location = (.03, -3.0, .05 + beat(t, BAR, .1)); KT.scale = (.55,) * 3; KT.rotation_euler = (0, .15 * math.sin(t * 45), 0)
run(update, dict(kid=(-1.1, -1.3, 2.6), dad=(1.25, -1.2, 3.1), phone=(20.7, -1.15, 3.6), horn=(18.75, 0, 4.9), tea=(40.1, 1.7, 4.1), desk=(38.7, -1, 2.3), mid=(60, 0, 4.1)))
