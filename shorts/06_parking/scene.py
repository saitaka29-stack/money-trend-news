"""ビルのすき間のコインパーキング。空き地→駐車場→空き地と、すぐ姿を変えられるようすを見せる"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../common"))
from kit import *

SKYB, ROAD, WALK = mat("A8E3FA", .9, emit=.6), mat("56607A", .8), mat("D9DEE8", .7)
box((300, .3, 160), (0, 95, 30), SKYB, bevel=0); box((200, 200, .3), (0, 30, -.35), mat("8FD19E", .9), bevel=0)
YEL, INK, SH, RED, STEEL = mat("FFC81E", .35, coat=.4), mat("1F2A44", .5), mat("FFFFFF", .4, coat=.3), mat("F0383E", .4, coat=.3), mat("C9CED6", .3, .7)
GLASS, LIT = mat("A9E4FF", .2, coat=.6), mat("FFF0A8", .4, emit=.5)
GW = 2.25                                                    # すき間の半分の幅
box((90, 4.2, .3), (0, -4.6, -.2), ROAD, bevel=0); box((90, 1.2, .3), (0, -1.95, -.13), WALK, bevel=.03)
for i in range(-14, 15): box((1.2, .16, .02), (i * 2.4, -4.6, -.04), SH, bevel=0)

ROOF = mat("C3CBDA", .7)
def building(x, y, w, d, h, col, face=None, win=True, cols=3):
    r = empty((x, y, 0)); m = mat(col, .55, coat=.2); box((w, d, h), (0, 0, h / 2), m, r, .12); box((w + .2, d + .2, .25), (0, 0, h), ROOF, r, .08)
    if win:
        n = int(h / 1.35)
        for a in range(n):
            for b in range(cols):
                if face and abs((a + .5) * 1.35 + .1 - face) < 1.1: continue
                box((w / cols * .55, .08, .72), ((b + .5) * w / cols - w / 2, -d / 2 - .02, .85 + a * 1.35), LIT if (a * 3 + b * 5 + int(x)) % 4 == 0 else GLASS, r, .03)
    return r, Face(r, .95 if x < 0 else -.95, -d / 2 - .06, face, 2.4) if face else None
BL, FL_ = building(-GW - 2.15, 1.5, 4.2, 5.6, 9.2, "FF8F6B", 6.3); BR, FR = building(GW + 2.15, 1.5, 4.2, 5.6, 8.0, "7E8CF0", 5.2)
box((4.9, .3, 3.2), (0, 4.3, 1.6), mat("E9D7C3", .8), bevel=.05)       # 奥の塀

# 土地：草の空き地と、駐車場
LOT = empty(); box((GW * 2, 5.6, .16), (0, 1.4, -.1), mat("B98A5E", .9), LOT, .02)
rnd = random.Random(3); G = [mat(c, .8) for c in ("4FAE57", "6CC55F")]; GRASS = []
for i in range(46):
    e = empty((rnd.uniform(-2.0, 2.0), rnd.uniform(-1.1, 3.8), 0))
    for q in (-1, 0, 1): ball(.09, (q * .1, 0, .16), G[i % 2], e, (.7, .7, 2.4 - abs(q) * .8), 10).rotation_euler = (0, q * .4, 0)
    GRASS.append(e)
PAVE = empty(); box((GW * 2 - .04, 5.5, .16), (0, 1.4, 0), mat("6A7690", .8), PAVE, .04)
SLOT = [-1.42, 0, 1.42]
for x in (-2.12, -.71, .71, 2.12): box((.08, 3.6, .02), (x, .9, .09), SH, PAVE, 0)
LOCK = [box((.8, .32, .12), (x, 1.0, .13), YEL, PAVE, .04) for x in SLOT]
# 看板
SIGN = empty(); cyl(.07, 3.2, (0, 0, 1.6), STEEL, SIGN); box((1.15, .24, 1.35), (0, 0, 3.25), YEL, SIGN, .1); text("P", 1.05, (0, -.14, 3.27), INK, SIGN)
# 精算機
MACH = empty(); box((.72, .6, 1.55), (0, 0, .78), SH, MACH, .1); box((.78, .66, .28), (0, 0, 1.62), RED, MACH, .08); box((.5, .06, .3), (0, -.31, .45), INK, MACH, .04); text("精算機", .2, (0, -.35, 1.62), WHITE, MACH)
MF = Face(MACH, 0, -.32, 1.1, .82)

def car(col, k=1):
    r = empty(); m = mat(col, .25, coat=1); b = empty(parent=r)
    box((1.16, 2.2, .62), (0, 0, .52), m, b, .2); box((.98, 1.25, .62), (0, .15, 1.02), m, b, .2); box((.84, .06, .4), (0, -.47, 1.06), GLASS, b, .08).rotation_euler = (-.22, 0, 0)
    for q in (-1, 1):
        for y in (-.68, .7): cyl(.25, .2, (q * .52, y, .25), EYE, r, .05, (0, math.pi / 2, 0), 20)
        ball(.1, (q * .43, -1.08, .38), LIT, b, (1, .4, 1), 14)
    return r, b, Face(b, 0, -1.12, .66, .95, cheeks=True)
CARS = [car(c) for c in ("FF5A5F", "3A86FF", "2EC4B6")]
COINS = [cyl(.24, .07, (0, 0, 0), mat("FFBE1A", .25, .7), rot=(math.pi / 2, 0, 0), v=24) for _ in range(6)]
# となりに建つかもしれない建物の「青写真」
BP = mat("6FB6FF", .3, emit=.5); GH = empty((0, 1.2, 0))
for x in (-1.9, 1.9):
    for y in (-1.6, 1.6): box((.1, .1, 6.2), (x, y, 3.1), BP, GH, .02)
for z in (.1, 1.6, 3.1, 4.6, 6.2):
    for y in (-1.6, 1.6): box((3.9, .1, .1), (0, y, z), BP, GH, .02)
    for x in (-1.9, 1.9): box((.1, 3.2, .1), (x, 0, z), BP, GH, .02)
XB = [box((4.6, .3, .5), (0, -1.0, 3.6), RED, None, .1) for _ in range(2)]; XB[0].rotation_euler = (0, .8, 0); XB[1].rotation_euler = (0, -.8, 0)
# 「使い道 考え中」の立て札
MEMO = empty(); box((.1, .1, 1.4), (0, 0, .7), mat("A9713F", .7), MEMO, .02); box((2.0, .12, 1.0), (0, 0, 1.6), mat("F3D9A8", .7), MEMO, .06); text("使い道", .36, (0, -.08, 1.8), INK, MEMO); text("考え中", .36, (0, -.08, 1.38), RED, MEMO)

# まわりの街：10か所→28か所
CITY = []; PAL = ["FFD08A", "FF9FB0", "A6D8C2", "B9B4F2", "FFB38A", "9CC9F5", "F4E3A1"]
cells = [(a, b) for b in range(6) for a in range(-3, 4) if not (b == 0 and abs(a) <= 1)]
rnd.shuffle(cells); cells = cells[:]
for n, (a, b) in enumerate(cells):
    x, y = a * 6.2, 1.5 + b * 7.6; h = rnd.uniform(2.6, 5.2) + (1.2 if b > 2 else 0)
    building(x - 1.4, y, 2.9, 3.6, h, PAL[n % 7], cols=2)
    box((2.2, 3.2, .1), (x + 1.5, y - .2, -.12), mat("6A7690", .8), bevel=.03)
    if n < 28:
        e = empty((x + 1.5, y - 1.2, 0)); cyl(.1, 2.6, (0, 0, 1.3), STEEL, e); box((1.7, .3, 1.8), (0, 0, 3.2), YEL, e, .14); text("P", 1.4, (0, -.17, 3.22), INK, e); CITY.append(e)
for b in range(1, 6): box((60, 1.6, .06), (0, 1.5 + b * 7.6 - 3.4, -.17), ROAD, bevel=0)

area((-8, -13, 17), (0, 1, 2), 6, 2900, (1, .95, .87)); area((9, -11, 9), (0, 1, 2), 6, 1300, (.88, .93, 1)); area((0, -4, 13), (0, 1, 0), 3, 300, (1, .95, .9)); area((-4, 4, 34), (0, 18, 0), 18, 6000, (1, .96, .9))

C0 = ((0, 0, 2.1), (0, -11.8, 4.7)); WIDE = ((0, .5, 3.9), (0, -19.6, 8.6)); LOW = ((0, .8, 2.3), (0, -13.4, 6.4)); TOWN = ((0, 14.5, 0), (0, -19, 37))
HOME = S[6] + D[6] * .42; a2, d2 = S[2], D[2]; a3, d3 = S[3], D[3]
MOVES = [(S[1] - .4, .9, WIDE), (S[2] - .1, .8, LOW), (S[5] - .15, 1.1, TOWN), (HOME - .2, 1.2, C0)]
CLEAR = a2 - .3; GHOST = (a2 + .1, a2 + d2 * .3); PV, MA, SG = a2 + d2 * .42, a2 + d2 * .66, a2 + d2 * .82      # 整地・機械・看板
OFF = a3 + d3 * .32; RE_ = S[4] + D[4] * .25                                                              # 片づける・また始める
CITYT = [S[5] + D[5] * .5 + i * .07 for i in range(18)]
THIRD = S[1] + .75
json.dump(dict(third=THIRD, clear=CLEAR, ghost=GHOST, pave=PV, mach=MA, sign=SG, off=OFF, re=RE_, city=CITYT, home=HOME), open(f"{W}/events.json", "w"))
def drop(t, on, off=None):
    """(高さ, 出ているか)：上から落ちてきて、上へ帰る"""
    if off is not None and t > off: e = cl((t - off) / .5); return 11 * e * e, e < 1
    e = cl((t - on) / .32); return 11 * (1 - e) ** 1.0 + (hop(t, on + .32, .25, .18)), t > on
def parts(t, kind):
    """場面ごとに、その部品の出入りの時刻を切り替える"""
    if t < CLEAR + .5: return drop(t, -9, CLEAR)
    if t < S[4]: return drop(t, dict(p=PV, m=MA, s=SG)[kind], OFF + dict(p=.3, m=0, s=.15)[kind])
    return drop(t, RE_ + dict(p=0, m=.2, s=.35)[kind])

def update(t):
    look(*cams(t, C0, MOVES)); beat = lambda p=0: abs(math.sin((t - (END if t > HOME else 0)) * math.pi / .5 + p)); far = S[5] + .7 < t < HOME
    z, on = parts(t, "p"); PAVE.location = (0, 0, 0) if on and z < .01 else ((0, 0, z * .6) if on else HIDE)
    paved = on and z < 2
    for i, e in enumerate(GRASS): 
        s = (0 if paved else 1) if t < S[2] - .6 or t > S[5] else ease(t, CLEAR + .1 + i * .008, .3) * (1 - ease(t, PV + .1, .2)) + ease(t, OFF + .55 + i * .01, .35) * (1 - ease(t, RE_ + .1, .2))
        e.scale = (max(.001, s * 1.25),) * 3; e.rotation_euler = (0, .12 * math.sin(t * 4 + i), 0)
    z, on = parts(t, "m"); MACH.scale = (1.35,) * 3; MACH.location = (0, 2.7, .08 + z + .06 * beat()) if on else HIDE
    MF.set(t, False, 1)
    z, on = parts(t, "s"); SIGN.location = (-2.05, -1.25, z) if on else HIDE; SIGN.rotation_euler = (0, .03 * math.sin((t - END * (t > HOME)) * 5), 0)
    # 青写真の建物：出てきて×で消える
    g = back(t, GHOST[0], .3) * (1 - ease(t, GHOST[1], .25)) if t > GHOST[0] else 0
    GH.scale = (1, 1, max(.001, g)); GH.location = (0, 1.2, 0) if g > .01 else HIDE
    for n, o in enumerate(XB): x = back(t, GHOST[0] + .45, .2) * (t > GHOST[0] + .45) * (1 - ease(t, GHOST[1], .25)); o.scale = (max(.001, x),) * 3; o.location = (0, -1.2 - .06 * n, 3.4) if x > .01 else HIDE
    m = ease(t, OFF + .8, .3) * (1 - ease(t, RE_ - .1, .25)); MEMO.location = (0, .3, 0) if m > .01 else HIDE; MEMO.scale = (1.35 * max(.01, m),) * 3; MEMO.rotation_euler = (0, .05 * math.sin(t * 5), 0)
    # 車：左右の2台は最初から。真ん中は空いていて、3台目が来る
    for i, (r, b, f) in enumerate(CARS):
        s = (0, 2, 1)[i]; x = SLOT[s]; go = CLEAR - .25 + i * .06; back_ = RE_ + .75 + i * .22
        if t < go: y = .1 if i < 2 else 0.1 - 9.5 * (1 - ease(t, THIRD, .75))
        elif t < S[3]: y = .1 - 11.5 * ease(t, go, .4)
        elif i < 2 or t < S[5] + .9: y = .1 - 11.5 * (1 - ease(t, back_, .55))
        else: y = -60
        vis = y > -9.0; r.location = (x, y, .09) if vis else HIDE; sq = beat(i * .8)
        b.scale = (1 + .03 * (1 - sq), 1, 1 + .06 * sq); b.location.z = hop(t, THIRD + .75, .3, .2) * (i == 2); f.set(t, False, i)
        LOCK[s].rotation_euler = (.5 if vis and abs(y - .1) < .1 else 0, 0, 0)
    # お金が生まれる
    for i, o in enumerate(COINS):
        s0 = RE_ + 1.05 + i * .22; e = (t - s0) / .75
        o.location = ((-1.5, 1.4, -.5, .7, -1.1, 1.1)[i] * e, 2.0 - 1.5 * e, 2.0 + 3.0 * math.sin(math.pi * min(1, e) * .62)) if 0 < e < 1 else HIDE; o.rotation_euler = (math.pi / 2, 0, t * 10 + i); o.scale = (1.4 * (1 - max(0, e - .7) / .3 if 0 < e < 1 else 1),) * 3
    for f, a in ((FL_, 0), (FR, 2)): f.set(t, False, a)
    # 街じゅうの看板
    for i, e in enumerate(CITY):
        g = 1 if i < 10 else back(t, CITYT[i - 10], .25) if CITYT[i - 10] < t < HOME + .6 else 0
        big = 1 + .45 * ease(t, S[5] - .2, .6) * (1 - ease(t, HOME - .1, .6)); e.scale = (max(.001, g * big),) * 3; e.location.z = 0 if g > .01 else -60

run(update, dict(slot=(0, -.8, 1.6), s0=(SLOT[0], -.9, 1.7), s1=(SLOT[1], -.9, 1.7), s2=(SLOT[2], -.9, 1.7), mach=(0, 2.7, 2.4)))
