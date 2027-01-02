"""200年前の劇場。客席にまぎれた拍手のプロから、拍手が広がっていく"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../common"))
from person import *
RED, DRED, GOLD, WOOD = mat("C2263A", .55), mat("7E1426", .7), mat("FFC23A", .25, .8), mat("8A4B2C", .5)
BT = END / 64                                                       # 1拍。拍手はすべて曲の拍に合う
# 客席（手前が低く奥が高い）
NX, NY = 7, 5
def seat(i, r): return ((i - 3) * 1.3, r * 1.45, r * .72)
box((60, 60, .3), (0, 10, -.55), mat("5A2433", .8), bevel=0)
for r in range(NY): box((10.6, 1.45, .9), (0, r * 1.45 + .1, r * .72 - .46), WOOD); box((10.6, .07, .1), (0, r * 1.45 - .62, r * .72 - .04), GOLD, bevel=.02)
for r in range(NY):
    for i in range(NX): x, y, z = seat(i, r); box((1.06, .2, 1.35), (x, y + .5, z + .68), RED, bevel=.16)
# 奥の壁・カーテン・シャンデリア
box((40, .3, 30), (0, 9.2, 10), DRED, bevel=0)
for i in range(-9, 10): cyl(.42, 11, (i * .72, 8.8, 9.2), RED, bevel=0, v=20)
for z in (4.3, 12.6): box((16, .8, .35), (0, 8.5, z), GOLD, bevel=.1)
for x in (-6.3, 6.3): cyl(.55, 14, (x, 7.9, 6), mat("FFE9C9", .4), bevel=0); box((1.5, 1.5, .5), (x, 7.9, 12), GOLD)
CH = empty((0, 5.5, 10.6)); cyl(.03, 4, (0, 0, 2), GOLD, CH); GL = mat("FFF1B8", .4, emit=2.2)
for R_, z, n in ((1.9, 0, 12), (1.1, .7, 8)):
    line([(R_ * math.cos(a * math.pi / 16), R_ * math.sin(a * math.pi / 16), z) for a in range(33)], .07, GOLD, CH)
    for k in range(n): ball(.17, (R_ * math.cos(k * 2 * math.pi / n), R_ * math.sin(k * 2 * math.pi / n), z + .22), GL, CH, seg=12)
# お客さんとプロ
COLS = ["3A86FF", "2EC4B6", "FF8FAB", "8338EC", "7BC950", "FF9F1C", "F1E3C6"]; HAIR = ["5B3A29", "2B2320", "B5651D", "E3B55B", "8C8C94"]
PRO = {(3, 0): "main", (1, 0): "laugh", (5, 0): "cry"}
AUD = {}
for r in range(NY):
    for i in range(NX):
        if (i, r) in PRO: AUD[i, r] = Person("22222E", hair=None, hat="E5383B", mustache=PRO[i, r] != "cry")
        else: AUD[i, r] = Person(COLS[(i * 3 + r * 5) % 7], hair=HAIR[(i * 2 + r) % 5])
HERO = AUD[2, 0]
HK = box((.34, .05, .34), (0, 0, 0), mat("FFFFFF", .7), AUD[5, 0].b, .02)
TEAR = [ball(.07, HIDE, mat("5BC8FF", .1, emit=.3, coat=1), AUD[5, 0].h, (1, 1, 1.3), 12) for _ in range(4)]
def coin(r=.22):
    e = empty(); cyl(r, r * .3, (0, 0, 0), GOLD, e, rot=(math.pi / 2, 0, 0), bevel=.03); text("¥", r * 1.3, (0, -r * .17, 0), mat("A86A00", .5), e); return e
COIN = [coin() for _ in range(9)]
# 拍手会社（別の場所 x=40）
X0 = 40; EMP = empty((X0, 0, 0))
box((50, .3, 40), (0, 12, 10), mat("9FD8F5", .9), EMP, 0); box((50, 30, .3), (0, 0, -.15), mat("D9C7A8", .8), EMP, 0)
for k, (x, c, h) in enumerate(((-6.1, "F3C9A5", 8.5), (6.1, "BFD3C1", 7.6), (0, "FFF3DC", 9.6))):
    box((5.9, 3, h), (x, 5.5, h / 2), mat(c, .7), EMP, .05); prism([(-3.1, 0), (3.1, 0), (2.3, 1.7), (-2.3, 1.7)], 3.1, (x, 5.5, h), mat("54657E", .6), EMP)
    for zz in (5.2, 7.2):
        for xx in (-1.7, 0, 1.7):
            if zz + .8 < h: box((.95, .12, 1.3), (x + xx, 3.98, zz), mat("FFFFFF", .5), EMP); box((.75, .14, 1.1), (x + xx, 3.95, zz), mat("7FB4D6", .2, emit=.2), EMP)
box((1.9, .2, 2.9), (0, 3.95, 1.45), mat("3A2018", .6), EMP)
SIGN = empty((0, 3.7, 3.75), EMP); box((4.9, .25, 1.15), (0, 0, 0), RED, SIGN, .1); box((5.1, .2, 1.35), (0, .05, 0), GOLD, SIGN, .1); text("拍手します", .78, (0, -.16, -.02), WHITE, SIGN)
TEAM = [Person("22222E", hair=None, hat=c, mustache=k != 1, legs=True) for k, c in enumerate(("E5383B", "FFB400", "2EC4B6"))]
# 星の評価
ST = [star(.5, .24, (0, 0, 0), mat("FFC21A", .3, coat=.6, emit=.25)) for _ in range(5)]; Q = text("?", .62, (0, .14, -.02), mat("E5383B", .4), ST[3], (math.pi / 2, 0, math.pi))

area((-4, -9, 11), (0, 2, 1), 5, 1150, (1, .93, .82)); area((6, -7, 6), (0, 2, 1), 5, 420, (1, .8, .75)); area((0, 4, 13), (0, 3, 2), 5, 500, (1, .85, .6))
area((X0 - 5, -9, 12), (X0, 3, 2), 5, 1500, (1, .95, .86))

C0 = ((0, 0, 1.55), (0, -7.2, 2.3)); CO = ((X0, 2, 2.9), (X0 - 1.2, -14.5, 4.0)); CW = ((0, 2.5, 3.1), (0, -17.5, 7.6))
CL_, CC = ((-2.6, 0, 1.25), (-2.2, -6.6, 2.0)), ((2.6, 0, 1.25), (2.2, -6.6, 2.0)); CH_ = ((-1.3, 0, 1.35), (-1.3, -8.6, 2.1)); CS = ((0, 1.5, 3.2), (0, -15.2, 5.0))
CRY = S[3] + D[3] * .45; HOME = S[6] + D[6] * .57; FREEZE = S[5] - .22; LOOKR = S[5] + D[5] * .36
MOVES = [(S[1] - .2, .01, CO), (S[2] - .2, .01, CW), (S[3] - .15, .5, CL_), (CRY, .5, CC), (S[4] - .1, .9, CW), (S[5] - .2, .01, CH_), (S[6] - .1, .7, CS), (HOME, .6, C0)]
SIT = {(1, 0): S[2] + D[2] * .45, (3, 0): S[2] + D[2] * .60, (5, 0): S[2] + D[2] * .75}
WAVE0 = S[4] + .1; PAID = S[0] + D[0] * .55; JOIN = S[5] + D[5] * .82; STARS = S[6] + .05
def start(i, r):                                                     # 拍手が広がる順番
    return WAVE0 + .25 + .32 * min(math.hypot(i - a, r * 1.2) for a in (1, 3, 5)) + ((i * 7 + r * 3) % 5) * .05
json.dump(dict(bt=BT, sit=list(SIT.values()), cry=CRY, home=HOME, freeze=FREEZE, paid=PAID, join=JOIN, stars=STARS, wave=WAVE0, turn=LOOKR), open(f"{W}/events.json", "w"))

def update(t):
    look(*cams(t, C0, MOVES))
    beat = clapgap(t, BT); fast = clapgap(t, BT / 2); solo = t < S[1] or t > HOME + .1
    frozen = FREEZE <= t < JOIN; tt = FREEZE if frozen else t
    for (i, r), p in AUD.items():
        x, y, z = seat(i, r); pro = PRO.get((i, r)); ph = (i * 3 + r * 7) % 11; mood, hands, bob, tilt, turn = "flat", None, 0, 0, 0; loc = (x, y, z)
        if S[1] - .1 < t < S[2] - .25: p.at(HIDE); continue
        if solo:
            if pro == "main": mood, hands, bob = "laugh" if t < S[1] and (t > PAID) else "smile", beat, .05 * beat; tilt = .05 * math.sin(math.pi * t / BT)
            else: mood = "sleep"; tilt = .1 * math.sin(t * 1.5 + ph); 
        elif t < S[3] - .15:
            if pro:
                a = SIT[i, r]; e = ease(t, a - .55, .55); loc = (x, y - 3.4 * (1 - e), z + 1.7 * math.sin(math.pi * e) - .5 * (1 - e)); mood = "smile"
                if t < a - .6: loc = HIDE
                bob = hop(t, a + .05, .3, .12)
            turn = .45 * math.sin(t * .9 + ph) if not pro else .6 * math.sin(t * 4)
        elif t < S[4]:
            if pro == "laugh": mood, bob = "laugh", .13 * abs(math.sin(t * 11)); tilt = .13 * math.sin(t * 6); hands = [(-.3, -.5, .62), (.3, -.5, .62)]
            elif pro == "cry": mood, tilt = "sad", .07 * math.sin(t * 5); hands = [(-.5, -.3, .6), (.34, -.62, 1.28 + .05 * math.sin(t * 9))]; bob = .04 * abs(math.sin(t * 9))
            elif pro: mood = "smile"
            else: turn = (1 if x < (-2.6 if t < CRY else 2.6) else -1) * .6 if r < 2 else 0
        else:
            a = WAVE0 if pro else start(i, r)
            if (i, r) == (2, 0): a = JOIN
            if t >= a: mood = "laugh" if (i + r) % 2 or pro else "smile"; g = clapgap(tt, BT / 2, 0); hands = g; bob = .12 * clapgap(tt, BT) + hop(t, a, .3, .25); tilt = .06 * math.sin(tt * 6 + ph)
            elif (i, r) == (2, 0):
                turn = 0 if t < S[5] else keyed(t, [(S[5] + .1, (0, 0)), (S[5] + .4, (-.95, 0)), (LOOKR, (-.95, 0)), (LOOKR + .35, (.95, 0)), (JOIN - .35, (.95, 0)), (JOIN - .1, (0, 0))])[0]
        p.at(loc); p.set(t if not frozen or (i, r) == (2, 0) else FREEZE, mood, ph, hands, bob, tilt, turn)
    cry = CRY - .2 < t < S[4]
    HK.location = (.34, -.72, 1.33 + .05 * math.sin(t * 9)) if cry else HIDE
    for k, o in enumerate(TEAR):
        u = (t * 1.6 + k * .5) % 1; q = -1 if k % 2 else 1; o.location = (q * (.24 + .12 * u), -.47, -.08 - .7 * u * u) if cry else HIDE
    # 拍手のたびに小銭が飛び出す
    for k, c in enumerate(COIN):
        a = PAID + (k // 3) * BT; u = (t - a) / .75
        on = 0 < u < 1 and t < S[1] - .1; q = (-1, 1, -.8)[k % 3] * (1 if k // 3 != 1 else -1)
        c.location = (q * (.5 + 1.1 * u), -.75 - .3 * u, 1.1 + 2.4 * u - 2.9 * u * u) if on else HIDE; c.rotation_euler = (0, 0, u * 9)
    SIGN.location.z = 3.75 + hop(t, S[1] + D[1] * .55, .4, .25); SIGN.scale = (1 + .04 * math.sin(t * 5),) * 3
    for k, p in enumerate(TEAM):
        a = S[1] + .55 + k * .5; path = [(a, (X0, 4.3, 0)), (a + .8, (X0 + (k - 1) * .3, .8, 0)), (a + 1.7, (X0 + (k - 1) * 1.55, -.9 - .3 * (k == 1), 0))]
        v = keyed(t, path); w = 1 if a < t < a + 1.7 else 0; p.at(v if a - .1 < t and S[1] - .3 < t < S[2] - .1 else HIDE, 0, 1.2)
        p.set(t, "laugh" if t > a + 1.7 else "smile", k, clapgap(t, BT / 2) if t > a + 1.6 else None, .1 * abs(math.sin(t * 11)) * w, .06 * math.sin(t * 11) * w, 0, w)
    for k, s in enumerate(ST):
        a = STARS + k * .13; e = back(t, a, .3) if t > a else 0; out = 1 - ease(t, HOME - .05, .4)
        s.location = ((k - 2) * 1.02, -2.6, 5.0 + .12 * math.sin(t * 5 + k)) if e * out > .02 and t > a else HIDE; s.scale = (max(.01, e * out),) * 3
        s.rotation_euler = (0, 0, math.pi * ease(t, STARS + D[6] * .33, .45) if k == 3 else .2 * math.sin(t * 3 + k))
    CH.rotation_euler = (0, 0, t * .3)

run(update, dict(p1=(-2.6, 0, 2.7), p2=(0, 0, 2.7), p3=(2.6, 0, 2.7), sign=(X0, 3.7, 4.9), star=(1.02, -2.6, 5.9), hero=(-1.3, 0, 2.3)))
