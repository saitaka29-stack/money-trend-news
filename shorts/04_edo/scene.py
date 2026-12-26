"""江戸の長屋を断面で。トイレの下にたまった「うんこ」が農家さんに買われ、お金は大家さんへ"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../common"))
from kit import *

WOOD, DARK, SOIL, SOIL2 = mat("C98B52", .6), mat("7A4B2B", .7), mat("9A6240", .9), mat("7B4A30", .9)
GRASS, GOLD, STRAW = mat("8CCB5E", .9), mat("FFC21F", .25, .55, .15), mat("E9C46A", .8)
SHOJI = mat("FFF6E0", .6, emit=.25)

# 地面（手前が断面）。中央に穴
box((60, .2, 60), (0, 16, 8), mat("8FD8F2", .9, emit=.25), bevel=0)
for x0, x1 in ((-15, -1.7), (1.7, 15)):
    c, w = (x0 + x1) / 2, x1 - x0
    box((w, 14, 12), (c, 5.7, -6.25), SOIL, bevel=.05); box((w, 14.1, .3), (c, 5.7, -.15), GRASS, bevel=.06)
box((3.6, 11, 6), (0, 7.2, -3.25), SOIL2); box((3.6, 11, .3), (0, 7.2, -.15), GRASS, bevel=0)
box((3.6, 4, 9), (0, .7, -7.95), SOIL)
for x, z, r in ((-2.6, -1.4, .16), (2.4, -2.3, .2), (-2.3, -3.1, .13), (2.9, -1.1, .11), (-3.1, -2.4, .1), (2.2, -3.4, .12)): ball(r, (x, -1.3, z), mat("D9A777", .8), None, (1, .5, .8))
for x in (-1.62, 1.62): box((.16, 2.7, 3.4), (x, .15, -1.85), WOOD)
box((3.4, 2.7, .16), (0, .15, -3.5), WOOD)

# 共同トイレ（扉は下半分だけ）
for x in (-1.15, 1.15): box((.2, .2, 3.6), (x, -.1, 1.8), DARK); box((.14, 1.9, 3.4), (x, .85, 1.7), WOOD)
box((2.4, .12, 3.4), (0, 1.8, 1.7), mat("A8703F", .7)); box((3.6, .35, .16), (0, -.15, .06), DARK)
DOOR = empty((-1.05, -.15, 0)); box((2.1, .1, 1.2), (1.05, 0, .8), WOOD, DOOR)
for x in (.35, .7, 1.05, 1.4, 1.75): box((.05, .12, 1.2), (x, -.01, .8), DARK, DOOR, .01)
for s in (-1, 1): box((1.75, 2.9, .16), (s * .78, .75, 3.95), DARK, None, .04).rotation_euler = (0, s * .42, 0)
# うしろの長屋
box((22, 2, 3.2), (0, 6.5, 1.6), WOOD); box((22.6, 3.4, .25), (0, 6.2, 3.7), mat("5C6B7A", .7)).rotation_euler = (.35, 0, 0)
for i in range(-5, 6):
    box((1.5, .1, 2.3), (i * 2.0, 5.45, 1.2), SHOJI, bevel=.02)
    for d in (-.5, 0, .5): box((.05, .14, 2.3), (i * 2 + d, 5.43, 1.2), DARK, bevel=.01)
    for z in (.7, 1.3, 1.9): box((1.5, .14, .05), (i * 2, 5.43, z), DARK, bevel=.01)
for x, y, z, k in ((-3.4, 14, 9.2, 1), (3.6, 14, 10.4, .8), (0, 14.5, 12.4, 1.1)):
    for d, r in ((-.9, .6), (0, .9), (.95, .65)): ball(r * k, (x + d * k, y, z), mat("FFFFFF", .9, emit=.4), None, (1.2, .5, .8))

# 主役のうんこ
def unko(col, k=1, m=None):
    r = empty(); r.scale = (k,) * 3; m = m or mat(col, .35, coat=.6)
    for z, a, h in ((.24, .62, .3), (.58, .47, .27), (.88, .31, .23)): ball(a, (0, 0, z), m, r, (1, 1, h / a), 28)
    line([(0, 0, 1.0), (.03, 0, 1.13), (.1, 0, 1.22), (.17, 0, 1.23)], .075, m, r)
    f = Face(r, 0, -.5, .54, 1.15, my=.1); return r, f
HERO, HF = unko("", 1.25, GOLD)
COLS = ["FF9EB5", "E79A5B", "FFB07C", "F28FB0", "D98A55", "FFC09A", "F7A072"]
UN = [unko(c, .62) for c in COLS]
GREY, GF = unko("8D8377", 1.0)

PED = empty((0, -.7, 0)); box((2.0, 1.1, .5), (0, 0, .25), mat("D7263D", .4, coat=.4), PED, .08); box((1.6, .9, .4), (0, 0, .7), mat("FFF3D6", .4), PED, .08)
ball(.72, (0, 0, .98), mat("7B2CBF", .5), PED, (1.1, .75, .22))
RAY = rays(14, 5.2, mat("FFF2A8", .8, emit=.9), (0, 0, 0))

# 人
FARM = [Person("4C9F70", style="towel", sash="E9C46A") for _ in range(3)]
RES = [Person("5B8DEF", style="mage", sash="22304F"), Person("FF7F9F", style="bun", sash="FFE066"), Person("B089E8", style="mage", sash="FFFFFF")]
LORD = Person("B3262E", style="mage", hair="B8B8C0", sash="FFC21F", k=1.12)
box((.95, .5, .06), (0, .05, 0), mat("7A1C22", .5), LORD.b).location = (0, .05, 1.0)
# てんびん棒と桶
YOKE = empty(); line([(-1.35, 0, 1.12), (0, 0, 1.22), (1.35, 0, 1.12)], .05, WOOD, YOKE)
for x in (-1.3, 1.3):
    cyl(.42, .6, (x, 0, .42), WOOD, YOKE, .04); cyl(.44, .07, (x, 0, .3), GOLD, YOKE); cyl(.44, .07, (x, 0, .58), GOLD, YOKE)
    for d in (-.35, .35): line([(x + d, 0, .7), (x, 0, 1.13)], .02, DARK, YOKE)
# 畑
FX = 8
for j in range(4): box((4.6, .55, .3), (FX, -.6 + j * 1.15, .05), SOIL2, bevel=.12)
def daikon(k=1):
    r = empty(); ball(.42, (0, 0, .55), mat("FFFDF6", .4, coat=.4), r, (1, 1, 1.7), 28); ball(.3, (0, 0, 1.15), mat("BFE8A0", .5), r, (1, 1, .5))
    for a in range(5): ball(.13, (.2 * math.cos(a * 1.26), .2 * math.sin(a * 1.26), 1.6), mat("3FA34D", .6), r, (1, 1, 3.2)).rotation_euler = (.35 * -math.sin(a * 1.26), .35 * math.cos(a * 1.26), 0)
    r.scale = (k,) * 3; return r, Face(r, 0, -.4, .72, .95)
DAI = [(daikon(1.5 if i == 0 else .95), p) for i, p in enumerate([(FX, -.6), (FX - 1.5, .55), (FX + 1.5, .55), (FX - .7, 1.7), (FX + .8, 1.7)])]

KO = [koban() for _ in range(26)]              # 降る小判・渡す小判
TOWER = [cyl(.62, .2, HIDE, GOLD if i % 2 else mat("FFDA5C", .3, .5, .15), bevel=.05) for i in range(22)]
SIGN = [empty() for _ in range(2)]
for e, s in zip(SIGN, ("安く!", "値下げ!")): box((1.25, .08, .72), (0, 0, 0), WHITE, e, .05); text(s, .36, (0, -.06, 0), mat("D7263D", .5), e); box((.09, .07, 1.0), (0, .03, -.8), WOOD, e, .01)

area((-5, -9, 12), (0, 0, 1), 5, 1250, (1, .95, .87)); area((7, -9, 5), (0, 0, 0), 6, 620, (.88, .93, 1)); area((FX, -6, 9), (FX, 0, 0), 4, 420, (1, .95, .9))

C0 = ((0, -.6, 1.95), (0, -8.6, 2.7)); C1 = ((0, -.5, -.15), (0, -15.2, 2.3)); CF = ((FX, .2, 1.2), (FX, -10.0, 4.6)); C3 = ((0, -.3, 1.0), (0, -13.6, 3.2))
C4 = ((0, -.3, 2.6), (0, -14.6, 3.8)); C5 = ((0, -.6, 1.2), (0, -10.6, 2.8))
OUT = q(0, .82); LEAVE = q(2, .5); PAY = q(3, .16); SNATCH = q(3, .72); RISE = q(4, 0); PROT = q(4, .52); SWAP = q(5, .52); UPP = q(6, .3); HOME = q(6, .3)
MOVES = [(OUT, .7, C1), (LEAVE - .1, .6, CF), (S[3] - .3, .65, C3), (RISE - .1, .9, C4), (S[5] - .25, .7, C5), (HOME, .9, C0)]
DROPS = [q(1, .1) + k * .33 for k in range(7)]
json.dump(dict(out=OUT, drops=DROPS, leave=LEAVE, pay=PAY, snatch=SNATCH, prot=PROT, swap=SWAP, up=UPP, sprout=LEAVE + .75), open(f"{W}/events.json", "w"))
PIT = [(-.95, -2.95), (0, -2.95), (.95, -2.95), (-.5, -2.3), (.5, -2.3), (0, -1.65), (.95, -1.7)]
BUCK = [(-1.3, .45), (1.3, .45), (-1.3, .75), (1.3, .75), (-1.3, 1.05), (1.3, 1.05), (1.3, 1.3)]

def update(t):
    look(*cams(t, C0, MOVES))
    # 台座と後光
    g = 1 - ease(t, OUT, .45) + (back(t, UPP, .5) if t > UPP else 0)
    PED.location = (0, -.7, -1.35 * (1 - g)) if g > .01 else HIDE
    RAY.location = (0, .0, 2.0); RAY.scale = (max(.001, g),) * 3; RAY.rotation_euler = (0, 2 * math.pi / 14 * round(END * 1.5) * t / END, 0)
    if g < .02: RAY.location = HIDE
    bob = .5 * abs(math.sin(math.pi * 2 * t)) * .22
    # 主役：最初=台座 / 5文目=木箱の上で値上がり / 最後=台座
    HERO.rotation_euler = (0, .07 * math.sin(t * 2 * math.pi), 0); HERO.scale = (1.25,) * 3
    if t < OUT: HERO.location = (0, -.7, 1.0 + bob)
    elif t < OUT + .55: x = (t - OUT) / .55; HERO.location = (0, -.7, 1.0 + 2.2 * math.sin(math.pi * x * .9) - 3.6 * x * x); HERO.scale = (1.25 * (1 - .55 * x),) * 3
    elif t > UPP: 
        e = ease(t, UPP, .5); HERO.location = mix((1.15, -.9, .25), (0, -.7, 1.0), e); HERO.location.z += 1.1 * math.sin(math.pi * e) + bob * (e >= 1)
        HERO.scale = (mix((1.0,), (1.25,), e)[0],) * 3
    elif t > SWAP: HERO.location = (1.15, -.9, .02 + hop(t, SWAP + .1, .5, .7) + hop(t, SWAP + .9, .4, .3)); HERO.scale = (1.0 * back(t, SWAP, .3) if t < SWAP + .3 else 1.0,) * 3
    else: HERO.location = HIDE
    HF.set(t)
    # 穴にたまる → 桶へ
    fx = keyed(t, [(S[2] - .2, (4.6,)), (S[2] + .55, (2.9,)), (LEAVE - .1, (2.9,)), (LEAVE + .8, (FX + 3.2,))])[0] if t < S[3] - .3 else 2.0
    for k, ((u, f), a) in enumerate(zip(UN, DROPS)):
        u.scale = (.62,) * 3; u.rotation_euler = (0, .1 * math.sin(t * 6 + k * 2), 0)
        px, pz = PIT[k]; j = q(2, .1) + k * .09
        if t < a: u.location = HIDE
        elif t < j:
            e = cl((t - a) / .4); u.location = (px * e, -.55, .3 + (pz - .3) * e * e + hop(t, a + .4, .28, .25) + (hop(t, S[2] - .15 + k * .03, .3, .25)))
        elif t < S[3] - .3:
            e = ease(t, j, .45); bx, bz = BUCK[k]; b = (fx + bx, -.85 - .1 * (k % 3), bz)
            u.location = mix((px, -.55, pz), b, e); u.location.z += 2.2 * math.sin(math.pi * e); u.scale = (.62 - .16 * e,) * 3
        else: u.location = HIDE
        f.set(t, ph=k)
    # 農家さん
    F = FARM[0]
    if S[2] - .25 < t < S[3] - .3:
        mv = 1 if t < S[2] + .55 or t > LEAVE - .1 else 0
        F.put(t, (fx, -.55, 0), -.5 if t < S[2] + .55 else (.6 if t > LEAVE else 0), mv, arms=.75); YOKE.location = (fx, -.85, .12 + .05 * math.sin(t * 11) * mv)
    else: F.put(t, HIDE); YOKE.location = HIDE
    F.f.set(t, ph=1)
    # 畑：大根がポンポン
    for i, ((r, f), (x, y)) in enumerate(DAI):
        a = LEAVE + .75 + i * .13; e = back(t, a, .35) if t > a else 0
        r.location = (x, y, -1.6 + 1.65 * e + hop(t, a + .55, .35, .4)) if a < t < S[3] + .6 else HIDE; r.rotation_euler = (0, .1 * math.sin(t * 7 + i), 0); f.set(t, ph=i)
    # トイレの住人
    for i, r in enumerate(RES):
        pos, yaw, up, arms, sad, eye, lean = HIDE, 0, 0, 0, False, 1, 0
        if OUT - .2 < t < S[3] - .3:
            if i == 0: pos = (0, .55, .3 + .04 * math.sin(t * 40) * (t < DROPS[-1])); eye = .12 if t < DROPS[-1] else 1
            else: pos = (-1.95 - (i - 1) * 1.05, -.45, 0); yaw = .5; up = .12 * abs(math.sin(t * 9 + i)); sad = t < S[2]
        elif S[3] - .3 <= t < S[4] + .4:                            # お金をもらえると思ったら…
            pos = (-2.35 + i * .9, -.35 - .5 * (i == 1), 0); got = t > SNATCH + .25
            yaw = .35; arms = 0 if got else ease(t, PAY + .1 * i, .3); up = 0 if got else .3 * abs(math.sin(t * 8 + i * .8)) * (t > PAY); sad = got; eye = 1.4 if SNATCH < t < SNATCH + .5 else 1; lean = .18 * got
        elif S[5] - .25 <= t < UPP + .1 and i == 0: pos = (-1.65, -.1, 0); yaw = .25; sad = t < SWAP; arms = .0
        elif t > UPP + .1 and t < HOME + .5: pos = HIDE
        r.put(t, pos, yaw, up=up, arms=arms, lean=lean); r.f.set(t, sad, i, eye)
    DOOR.rotation_euler = (0, 0, 0)
    # 支払い → 大家さん登場 → 小判の塔でどんどん上へ
    if S[3] - .3 <= t < S[4] + .1: F.put(t, (2.15, -.3, 0), -.75, arms=.35); F.f.set(t, ph=1)
    h = 0
    if RISE <= t < S[5] - .1:
        h = 22 * (ease(t, RISE + .25, 1.5) * .7 + ease(t, RISE + 1.8, 1.0) * .3)
    for i, c in enumerate(TOWER): c.location = (.05 * math.sin(i * 2.1), -.5, .1 + i * .2) if i < h else HIDE
    if t < SNATCH - .15 or t >= S[5] - .1: LORD.put(t, HIDE)
    else:
        e = back(t, SNATCH - .15, .35); x = 4.2 - 3.55 * e if t < RISE else keyed(t, [(RISE, (.65,)), (RISE + .25, (0,))])[0]
        LORD.put(t, (x, -1.0 + .5 * ease(t, RISE, .25), .2 * h), -.3 * (t < RISE), up=hop(t, SNATCH + .6, .35, .35) + hop(t, SNATCH + 1.05, .35, .35) + (.12 * abs(math.sin(t * 8)) if t > RISE else 0), arms=1 if t > SNATCH else .5)
    LORD.f.set(t, ph=2)
    if RISE <= t < S[5] - .1:
        for i, p in enumerate(FARM):
            x, y = [(1.9, -.7), (-1.9, -.7), (2.5, .7)][i]; a = ease(t, RISE + .1 * i, .4)
            p.put(t, (x + (3 * (1 if x > 0 else -1)) * (1 - a), y, 0), -.5 if x > 0 else .5, 1 - a, up=.25 * abs(math.sin(t * 9 + i)) * (t > PROT), arms=1 if t > PROT else .3); p.f.set(t, t > PROT, i)
    else:
        for p in FARM[1:]: p.put(t, HIDE)
    for i, e in enumerate(SIGN):
        x = (1.75, -1.75)[i]; e.location = (x, -1.35, 2.75 + .25 * abs(math.sin(t * 9 + i)) - 3 * (1 - back(t, PROT + i * .12, .3))) if PROT + i * .12 < t < S[5] - .1 else HIDE; e.rotation_euler = (0, .12 * math.sin(t * 9 + i), 0)
    # 6文目：左ではゴミ、右では宝
    if S[5] - .25 <= t < UPP + .1: F.put(t, (2.0, .1, 0), -.25, up=.3 * abs(math.sin(t * 8)) * (t > SWAP), arms=1 if t > SWAP else .1); F.f.set(t, ph=1)
    e = ease(t, SWAP - .5, .5); GREY.location = (-.95 + 2.1 * e, -.9, .02 + 1.4 * math.sin(math.pi * e)) if S[5] - .25 <= t < SWAP else HIDE; GREY.rotation_euler = (0, 2 * math.pi * e, 0); GF.set(t, True)
    # 小判：冒頭と最後は降る、4文目は農家→大家
    for i, k in enumerate(KO):
        k.rotation_euler = (t * 3 + i, 0, t * 4 + i * 1.7); k.scale = (1,) * 3
        if t < OUT + .3 or t > UPP + .5:
            tt = t if t < OUT + .3 else t - END; z = 6.6 - ((tt * 2.6 + i * .77) % 6.6)
            k.location = ((-1 if i % 2 else 1) * (.95 + (i * .37) % 1.0), -.9 + (i * .53) % 1.6, z) if i < 16 else HIDE
        elif PAY - .1 < t < S[4] and i < 7:
            a = PAY + i * .05; e = back(t, a, .3); hx = Vector((1.35 + .22 * (i % 3) - .2, -1.15, 1.1 + .24 * (i // 3) + .1 * math.sin(t * 5)))
            m = ease(t, SNATCH + i * .03, .3); k.location = hx.lerp(Vector((.65 + (i % 3 - 1) * .4, -1.2, 2.75 + .3 * (i // 3) + .15 * abs(math.sin(t * 8)))), m); k.scale = (max(.01, e),) * 3; k.rotation_euler = (0, .3 * math.sin(t * 4 + i), .2)
        else: k.location = HIDE

run(update, dict(res=(-1.1, -.5, 2.6), lord=(.65, -1, 2.9), grey=(-1.0, -.9, 1.7), gold=(1.2, -.9, 1.8), pit=(0, -.5, -2.3)))
