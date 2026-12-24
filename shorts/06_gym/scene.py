"""誰も来ないジムで待つダンベルくん。月会費・研究・未来への期待・売っている物・1回あたりの値段を、場面を横に並べて見せる"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../common"))
from kit import *

X1, X2, X3, X4 = 18.0, 36.0, 54.0, 72.0                # 研究・寝室・商品台・コインの山
W_, DARK, STEEL = mat("FFFFFF", .4, coat=.2), mat("22304F", .5), mat("C9CED6", .3, .7)
RED, YEL, TEAL, BLUE = mat("FF4B55", .35, coat=.4), mat("FFC21A", .35, coat=.4), mat("16B8A6", .35, coat=.4), mat("3A86FF", .35, coat=.4)
GOLD, RIM = mat("FFC629", .25, .45, .06), mat("E89B0C", .3, .4)
GREY, WOOD, SK = mat("A9B1C4", .5), mat("E9B57B", .6), mat("FFCF9E", .5)
box((160, .2, 60), (36, 9, 8), mat("7FD6C2", .9), bevel=0); box((160, 44, .4), (36, 0, -.2), mat("5DBFA9", .8), bevel=0)

def dumbbell(k=1):
    r = empty(); b = empty((0, 0, 0), r)
    cyl(.52, 1.5, (0, 0, .95), BLUE, b, .08, (0, math.pi / 2, 0))
    for q in (-1, 1):
        cyl(.95, .5, (q * .98, 0, .95), DARK, b, .1, (0, math.pi / 2, 0), 8); cyl(.72, .3, (q * 1.36, 0, .95), mat("33456B", .45), b, .08, (0, math.pi / 2, 0), 8)
    f = Face(b, 0, -.53, 1.0, 1.35); r.scale = (k,) * 3
    return r, b, f
def coin(r_=.42):
    o = empty(); cyl(r_, .13, (0, 0, .065), GOLD, o, .03, v=28); cyl(r_ * .7, .02, (0, 0, .135), RIM, o, .005, v=28)
    return o

# ---------- ジム ----------
box((11, .2, 12), (0, 3.2, 6), mat("FFE7C2", .8)); box((11, 9, .1), (0, -.9, .0), mat("3B4A6B", .8), bevel=.03)
DB, DBB, DF = dumbbell(1.05)
for x in (-2.2, 2.2): box((.2, .5, 3.4), (x, 2.4, 1.7), STEEL, bevel=.04)
for j, z in enumerate((1.5, 3.1)):
    box((4.6, .7, .14), (0, 2.4, z), STEEL, bevel=.03)
    for i in range(4):
        x = -1.6 + i * 1.07; c = (RED, YEL, TEAL, BLUE)[(i + j) % 4]; cyl(.13, .7, (x, 2.3, z + .42), STEEL, None, .02, (0, math.pi / 2, 0))
        for q in (-1, 1): cyl(.33, .2, (x + q * .3, 2.3, z + .42), c, None, .05, (0, math.pi / 2, 0), 8)
text("GYM", .85, (0, 3.02, 5.9), RED)
# 会費の箱
PIG = empty((1.95, -1.3, 0)); box((1.35, 1.1, 1.25), (0, 0, .68), RED, PIG, .12); box((.75, .16, .06), (0, 0, 1.32), DARK, PIG, .01); text("会費", .46, (0, -.57, .75), W_, PIG)
DROP = [coin() for _ in range(3)]
# カレンダー
CAL = empty((-1.0, -1.0, 4.1)); box((2.5, .16, 2.4), (0, .1, 0), DARK, CAL, .06)
PAGE = []
for i in range(4):
    p = empty((0, 0, 1.15), CAL); box((2.3, .05, 2.2), (0, 0, -1.15), W_, p, .03); box((2.3, .07, .5), (0, -.01, -.28), RED, p, .03)
    text(f"{(i % 3) + 1}月", .85, (0, -.05, -1.05), DARK, p); text("来た回数 0", .4, (0, -.05, -1.82), RED, p); PAGE.append(p)

# ---------- 研究：10人の会員 ----------
box((11, 9, .1), (X1, -.9, 0), mat("FFF1D6", .8), bevel=.03); box((11, .2, 12), (X1, 3.6, 6), mat("FFDFA0", .8)); box((6, 1.2, 1.5), (X1, .5, .75), W_, bevel=.08); box((6, 1.2, 3.0), (X1, 1.7, 1.5), W_, bevel=.08)
def person(wear, hair):
    r = empty(); b = empty((0, 0, 0), r); ball(.5, (0, 0, .6), wear, b, (1, .85, 1.15), 20); ball(.5, (0, 0, 1.45), SK, b, seg=20); ball(.53, (0, .08, 1.56), hair, b, (1, .97, .92), 20)
    return r, b, Face(b, 0, -.46, 1.4, 1.05)
HA = [mat(c, .6) for c in ("5B3A29", "2B2B33", "A0522D", "6B4A2B")]
PPL = []
for i in range(10):
    r, b, f = person(TEAL if i < 8 else GREY, HA[i % 4]); r.scale = (.95,) * 3
    c = coin(.3); PPL.append((r, b, f, (X1 - 1.95 + (i % 4) * 1.3, -.8 + 1.2 * (i // 4), 1.5 * (i // 4)) if i < 8 else (X1 - .65 + (i - 8) * 1.3, 1.6, 3.0), c))

# ---------- 寝室：未来の自分に期待 ----------
box((11, .2, 12), (X2, 3.2, 6), mat("6C63C9", .8)); box((11, 9, .1), (X2, -.9, 0), mat("8E86E0", .8), bevel=.03)
box((4.3, 2.0, .7), (X2, .3, .45), WOOD, bevel=.1); box((4.1, 1.9, .4), (X2, .3, .95), W_, bevel=.15); box((.25, 2.1, 1.9), (X2 - 2.15, .3, .95), WOOD, bevel=.08)
ball(.55, (X2 - 1.45, .3, 1.3), W_, None, (1, 1.4, .5)); SLEEP = empty((X2 - 1.35, .1, 1.72)); ball(.52, (0, 0, 0), SK, SLEEP); ball(.55, (-.1, .1, .1), HA[0], SLEEP, (.98, .97, .98)); SFc = Face(SLEEP, .02, -.47, -.04, 1.05)
BLK = empty((X2 + .65, .2, 1.2)); ball(1.0, (0, 0, 0), BLUE, BLK, (1.45, 1.05, .55), 32)
CLOUD = empty((X2 + .35, .4, 5.3))
for x, z, s in ((0, 0, 1.45), (-1.3, -.1, 1.0), (1.3, -.1, 1.05), (-.7, .75, 1.0), (.75, .7, 1.05), (-.65, -.7, .95), (.7, -.7, .95)): ball(s, (x, .5, z), W_, CLOUD, (1, .45, 1))
BUB = [ball(s, (X2 + dx, .2, z), W_) for dx, z, s in ((-1.1, 2.55, .16), (-.8, 3.0, .24))]
DRM, DRB, DRF = person(RED, HA[0]); DRM.parent = CLOUD; DRM.location = (0, -.55, -1.15); DRM.scale = (.95,) * 3
ARM = empty((0, 0, 1.0), DRM); [ball(.17, (q * .62, 0, .3), SK, ARM, (1, 1, 2.0)) for q in (-1, 1)]; cyl(.07, 2.2, (0, -.05, 1.35), STEEL, ARM, .01, (0, math.pi / 2, 0)); [cyl(.45, .2, (q * 1.0, -.05, 1.35), DARK, ARM, .05, (0, math.pi / 2, 0), 20) for q in (-1, 1)]

# ---------- 商品台：売っているのは「1回」ではなく「いつでも」 ----------
box((11, 9, .1), (X3, -.9, 0), mat("FFD7DE", .8), bevel=.03); box((11, .2, 12), (X3, 3.2, 6), mat("FF9FB2", .8))
cyl(1.75, .5, (X3, 0, .25), W_, bevel=.08, v=48); cyl(1.45, .4, (X3, 0, .68), YEL, bevel=.08, v=48)
def card(c, big, small, w=3.4, h=2.1):
    r = empty(); box((w, .16, h), (0, 0, 0), c, r, .1); box((w - .25, .1, h - .25), (0, -.06, 0), W_, r, .07); f = Face(r, 0, -.14, .42, 1.25)
    text(big, .62, (0, -.13, -.28), DARK, r); text(small, .34, (0, -.13, -.74), c, r); return r, f
TK, TF = card(GREY, "1回分", "の運動"); PASS, PF = card(RED, "いつでも", "行ける会員証", 3.7)
RAY = [box((.13, .05, 1.0), (0, 0, 0), mat("FFF0A0", .5, emit=.8), bevel=.03) for _ in range(12)]
HEART = [ball(.13, (0, 0, 0), mat("FF4B7D", .4, emit=.3), seg=12) for _ in range(8)]

# ---------- コインの山：使った回数で割る ----------
box((11, .2, 12), (X4, 3.2, 6), mat("BFE3FF", .8)); box((11, 9, .1), (X4, -.9, 0), mat("8FC8F2", .8), bevel=.03)
SX = [X4 - 1.75, X4, X4 + 1.75]; NC = [1, 4, 8]; SIGN = ["8回", "2回", "1回"]
ST = [[coin(.62) for _ in range(n)] for n in NC]; SFACE = []
for x, s, n in zip(SX, SIGN, NC):
    box((1.5, 1.5, .5), (x, 0, .25), W_, bevel=.08); text(s, .48, (x, -.78, .26), DARK)
    e = empty(); SFACE.append((e, Face(e, 0, 0, 0, 1.05)))

area((-4, -10, 13), (0, 0, 3), 5, 1200, (1, .96, .9)); area((6, -11, 6), (0, 0, 3), 5, 700, (.92, .95, 1)); area((0, 1.5, 14), (0, 0, 3), 5, 300, (1, .95, .85))
RIG = empty()
for o in list(sc.collection.objects):
    if o.type == "LIGHT": o.parent = RIG

G0 = ((0, -.3, 2.6), (0, -13.6, 4.0)); G1 = ((0, -.3, 2.8), (0, -14.0, 3.9))
RS = ((X1, 0, 2.6), (X1, -13.2, 4.4)); BD = ((X2, 0, 3.3), (X2, -13.4, 4.3)); PD = ((X3, 0, 2.3), (X3, -11.6, 3.6)); CN = ((X4, 0, 1.75), (X4, -11.8, 4.2))
s0, d0, s1, d1, s2, d2, s3, d3, s4, d4, s5, d5, s6, d6 = [v for p in zip(S, D) for v in p]
HOME = s6 + d6 * .56
MOVES = [(s1 - .2, .7, G1), (s2 - .3, .55, RS), (s3 - .3, .55, BD), (s4 - .3, .55, PD), (s6 - .3, .55, CN), (HOME - .15, .6, G0)]
FLIP = [s1 + .15 + d1 * k for k in (.18, .48, .78)]     # 月がめくれて、会費が落ちる
CO = [s0 + d0 * .55] + FLIP + [HOME + 1.5]
EIGHT = s2 + d2 * .5; KNOCK = s4 + d4 * .55; SHOWP = s5 - .1; ST0 = s6 + d6 * .06
json.dump(dict(coin=CO, flip=FLIP, eight=EIGHT, knock=KNOCK, show=SHOWP, stack=ST0, home=HOME), open(f"{W}/events.json", "w"))

def update(t):
    c = cams(t, G0, MOVES); look(*c); RIG.location.x = c[0][0]
    # ダンベルくん：入口をきょろきょろ見て待っている
    away = s2 < t < s6
    DB.location = (-1.0, -1.0, .05 + hop(t, HOME + .9, .4, .25)); u = t if t < s1 else t - END
    DBB.rotation_euler = (0, .05 * math.sin(u * 3), .3 * math.sin(u * 2.2)); DF.set(t, t < s2 or t > HOME and t < HOME + 1.0 or t > END - .6, 1)
    # 会費コイン
    for o in DROP: o.location = HIDE
    for k, a in enumerate(CO):
        v = (t - a) / .5
        if -.3 < v < 1: o = DROP[k % 3]; q = cl(v); o.location = (1.95, -1.3, 5.6 - 4.4 * q * q); o.rotation_euler = (math.pi / 2, 0, t * 9); o.scale = (1.15,) * 3
    PIG.scale = (1, 1, 1 + sum(.12 * math.sin(math.pi * cl((t - a - .45) / .3)) for a in CO))
    # カレンダー
    k = back(t, s1 - .15, .4) * (1 - ease(t, s2 - .3, .2)); CAL.scale = (max(.001, k),) * 3; CAL.location = (-1.0, -1.0, 4.35) if s1 - .2 < t < s2 else HIDE
    for i, p in enumerate(PAGE):
        e = ease(t, FLIP[i] - .1, .4) if i < 3 else 0; p.location = (0, -.06 - (3 - i) * .06, 1.15); p.rotation_euler = (2.6 * e, 0, 0); p.scale = (1, 1, 1) if e < 1 else (.001,) * 3
        if i == 3: p.scale = (.001,) * 3
        if i == 2: p.rotation_euler = (0, 0, 0); p.scale = (1, 1, 1)
    # 研究
    for i, (r, b, f, p, cn) in enumerate(PPL):
        on = s2 - .4 < t < s3; r.location = p if on else HIDE; b.location.z = hop(t, s2 + .15 + i * .05, .35, .3); a = EIGHT + (i % 8) * .06
        if i < 8: b.location.z += hop(t, a, .4, .5); q = back(t, a, .3) if t > a else 0; cn.location = (p[0], p[1] - .55, p[2] + .62 + .04 * math.sin(t * 6 + i) + b.location.z) if on and q > 0 else HIDE; cn.scale = (max(.001, q),) * 3; cn.rotation_euler = (math.pi / 2, 0, .3 * math.sin(t * 4 + i))
        else: cn.location = HIDE
        f.set(t, i >= 8 and t > a, i * .4)
    # 寝室
    br = math.sin(t * 2.6); BLK.scale = (1, 1, 1 + .08 * br); SLEEP.location.z = 1.72 + .03 * br; SFc.set(t)
    for e in SFc.eyes: e.scale = (1.1, .5, .12)          # 寝ている
    k = back(t, s3 + .1, .5) if t > s3 + .1 else 0; k *= 1 - .0 * t; CLOUD.scale = (max(.001, k),) * 3; CLOUD.location.z = 5.3 + .08 * math.sin(t * 2)
    for i, o in enumerate(BUB): o.scale = (max(.001, k),) * 3
    ARM.location.z = .95 + .16 * math.sin(t * 7); DRB.location.z = .03 * math.sin(t * 7); DRF.set(t, ph=2)
    # 商品台
    a = back(t, s4 - .2, .4) if t > s4 - .2 else 0; g = ease(t, KNOCK, .5)
    TK.location = (X3 + 4.2 * g, -.2, 2.35 + 1.4 * math.sin(math.pi * g)) if s4 - .3 < t and g < 1 else HIDE; TK.rotation_euler = (0, 1.8 * g, .15 * math.sin(t * 3)); TK.scale = (max(.001, a),) * 3; TF.set(t, True)
    p = back(t, SHOWP, .45) if t > SHOWP else 0; PASS.location = (X3, -.2, 2.55 + .1 * math.sin(t * 3)) if 0 < p and t < s6 else HIDE; PASS.scale = (max(.001, p),) * 3; PASS.rotation_euler = (0, 0, .22 * math.sin(t * 2.4)); PF.set(t, ph=1)
    for i, o in enumerate(RAY):
        an = i * math.pi / 6 + t * .7; rr = 2.75 * p; o.location = (X3 + rr * math.cos(an), .9, 2.7 + rr * math.sin(an)) if p > 0 and t < s6 else HIDE; o.rotation_euler = (0, math.pi / 2 - an, 0)
    for i, o in enumerate(HEART):
        v = (t * .6 + i * .37) % 1; o.location = (X3 - 2.1 + (i * 1.9 % 4.2), .5, 1 + 4 * v) if p > 0 and t < s6 else HIDE; o.scale = (1.2 * math.sin(math.pi * v) + .01,) * 3
    # コインの山
    for j, st in enumerate(ST):
        top = 0
        for i, o in enumerate(st):
            a = ST0 + j * d6 * .13 + i * .07; e = ease(t, a, .22); o.location = (SX[j], 0, .5 + i * .3 + 3 * (1 - e)) if e > 0 else HIDE; o.scale = (1, 1, 2.2)
            if e >= 1: top = i + 1
        e, f = SFACE[j]; e.location = (SX[j], -.66, .5 + max(1, top) * .3 - (.12 if j else -.42)) if top == len(st) and j else HIDE; f.set(t, j == 2, j)

run(update, dict(pig=(1.95, -1.3, 1.9), db=(-1.0, -1, 2.6), s0=(SX[0], -.6, .95), s1=(SX[1], -.6, 1.8), s2=(SX[2], -.6, 3.0), card=(X3, -.2, 3.7), cloud=(X2 + .3, 0, 7.0)))
