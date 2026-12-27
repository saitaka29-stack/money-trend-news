"""閉店前のスーパー。売れ残ったお弁当のひとり語りドラマ"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../common"))
from drama import *

COL = [mat(c, .4, coat=.3) for c in ("FF5A5F", "FFB400", "2EC4B6", "3A86FF", "8338EC", "FF8FAB", "7BC950", "FF7F11")]
WOOD, SH, DARK = mat("C98B53", .5, coat=.2), mat("F4F4F0", .45), mat("1C1B22", .4, coat=.4)
# ---------- 売り場 ----------
box((24, 26, .2), (0, 6, -.1), mat("6F8F95", .35, coat=.3), bevel=0)
box((24, .2, 16), (0, 10, 8), mat("F3D9B8", .8), bevel=0)
box((24, .3, .7), (0, 9.8, 5.6), mat("2EA86B", .5, emit=.05), bevel=0)
for x in (-4.6, 0, 4.6):
    box((4.0, .3, 4.0), (x, 8.6, 2.0), SH)
    for z in (.3, 1.35, 2.4, 3.45):
        box((3.9, .9, .09), (x, 8.1, z), SH, bevel=.02)
        for i in range(8): box((.36, .3, .62), (x - 1.65 + i * .47, 7.95, z + .36), COL[(i * 3 + int(z * 5) + int(x)) % 8], bevel=.07)
box((6.4, 2.1, .16), (0, 0, .95), WOOD, bevel=.05); box((6.1, 1.8, .87), (0, .05, .43), mat("2EA86B", .5), bevel=.04)
box((6.4, .08, .3), (0, -1.06, .98), SH, bevel=.02)
for x in (-2.35, 2.35):                                   # 空っぽになったトレー
    for y in (-.4, .45): box((1.3, .7, .05), (x, y, 1.06), DARK, bevel=.02); box((1.18, .58, .05), (x, y, 1.075), mat("34323D", .4), bevel=.02)
TUBE = [mat(c, .5, emit=1) for c in ("FFFDF1", "FFFDF2", "FFFDF3")]
for i, y in enumerate((1.5, 4.5, 7.5)):
    for x in (-2.6, 2.6): box((3.2, .3, .12), (x, y, 7.0), TUBE[i], bevel=.03)
# 時計（8時50分）
CL = empty((0, 9.6, 6.9)); cyl(.75, .15, (0, 0, 0), DARK, CL, rot=(math.pi / 2, 0, 0)); cyl(.66, .17, (0, -.02, 0), SH, CL, rot=(math.pi / 2, 0, 0))
def hand(a, l, r): line([(0, -.14, 0), (l * math.sin(a), -.14, l * math.cos(a))], r, DARK, CL)
hand(2 * math.pi * (8 + 5 / 6) / 12, .34, .05); hand(2 * math.pi * 50 / 60, .52, .035)

# ---------- お弁当 ----------
def bento(k=1):
    r = empty(); r.scale = (k,) * 3
    box((1.7, .34, 1.26), (0, 0, .63), DARK, r, .07); box((1.56, .1, 1.12), (0, -.15, .63), mat("B3262E", .4, coat=.3), r, .03)
    box((1.46, .2, .74), (0, -.16, .78), mat("FFFDF6", .6), r, .09)
    for i in range(9): ball(.022, (-.6 + i * .15, -.265, 1.05 + .035 * math.sin(i * 2.2)), DARK, r, (1, .5, 1.5), 8)
    for q in (0, 1): box((.2, .16, .28), (-.6 + q * .22, -.17, .25), mat("FFCB3D", .5), r, .06)
    for q in (0, 1): ball(.17, (-.1 + q * .27, -.19, .25), mat("B5651D", .75), r, (1, .8, .9), 16)
    for q in (-1, 0, 1): ball(.1, (.56 + q * .09, -.2, .3 + .06 * (q == 0)), mat("3FA34D", .8), r, seg=12)
    cyl(.045, .16, (.56, -.18, .17), mat("9BD770", .7), r, v=10)
    f = Actor(r, 0, -.27, .82, 1.0)
    for q in (-1, 1): ball(.13, (q * .4, -.08, .02), DARK, r, (1, 1.3, .7), 14)
    return r, f
def seal(k=1):
    r = empty(); r.scale = (k,) * 3; e = (math.pi / 2, 0, 0)
    cyl(.36, .035, (0, 0, 0), mat("FFE03A", .4, emit=.25), r, .008, e); cyl(.32, .04, (0, -.003, 0), mat("E3212B", .4, emit=.2), r, .008, e)
    text("半額", .27, (0, -.035, .015), mat("FFFFFF", .4, emit=.6), r); return r
BENTO, BF = bento(); SEAL = seal(1.0)
MINI = [bento(.55) for _ in (0, 1)]; MSEAL = seal(.5)
# 値札（600円→300円）
TAG = empty((0, -1.14, 1.0)); box((1.15, .05, .46), (0, 0, 0), mat("FFFFFF", .5, emit=.15), TAG, .03)
P600 = text("600円", .34, (0, -.035, 0), DARK, TAG); P300 = text("300円", .34, (0, -.035, 0), mat("E3212B", .4, emit=.2), TAG)

# ---------- 人 ----------
CK = Person("FFFFFF", k=1.9); AP = mat("1F8A57", .6)       # 店員さん
ball(.5, (0, -.035, .56), AP, CK.b, (.86, .84, 1.1), 32); cyl(.47, .2, (0, .02, 1.86), AP, CK.b, .06); box((.7, .4, .06), (0, -.5, 1.79), AP, CK.b, .03)
OL = Person("3C4A6B", hair="2A211F", k=1.9)                # 残業帰りのお客さん
prism([(-.13, 0), (.13, 0), (0, -.3)], .05, (0, -.42, 1.0), SH, OL.b, .01); prism([(-.05, 0), (.05, 0), (.075, -.32), (0, -.4), (-.075, -.32)], .05, (0, -.46, .95), mat("E3212B", .5), OL.b, .01)

# ---------- 回想（厨房） ----------
X1 = 40
box((14, 14, .2), (X1, 2, -.1), mat("FFB26B", .5), bevel=0); box((14, .2, 12), (X1, 5, 5), mat("FFE0B0", .8), bevel=0)
box((5, 2.2, .9), (X1, 0, .45), SH)
cyl(.75, .8, (X1 - 1.55, 2.0, 1.3), mat("C9CED6", .25, .6), bevel=.05); cyl(.8, .1, (X1 - 1.55, 2.0, 1.72), mat("9AA2AE", .25, .6)); ball(.1, (X1 - 1.55, 2.0, 1.85), DARK)
box((3.6, 1.4, .9), (X1, 2.2, .45), WOOD)
STEAM = [ball(.2, (0, 0, 0), mat("FFFFFF", .9, emit=.3), seg=14) for _ in range(4)]
for i in range(4): cyl(.05, .9, (X1 - 1 + i * .75, 4.8, 4.2), DARK, bevel=0); ball(.24, (X1 - 1 + i * .75, 4.75, 3.7), COL[i], scale=(1, .5, 1), seg=16)
DROP = [ball(.2, (0, 0, 0), mat("B5651D", .75), scale=(1, .8, .9), seg=16), box((.26, .2, .34), (0, 0, 0), mat("FFCB3D", .5), bevel=.07), ball(.2, (0, 0, 0), mat("3FA34D", .8), seg=14), ball(.24, (0, 0, 0), mat("FFFDF6", .6), scale=(1.2, 1, .8), seg=16)]
PAY = [coin() for _ in range(6)]                            # コイン1枚=60円

# ---------- 損くらべの舞台 ----------
X2 = 80; NV = mat("2B2F52", .6)
box((24, 20, .2), (X2, 4, -.1), NV, bevel=0); box((24, .2, 20), (X2, 7, 8), mat("23264A", .8), bevel=0)
for q in (-1, 1): cyl(.95, .25, (X2 + q * 1.12, 0, .12), mat("FF6B6B" if q < 0 else "39C07B", .4, coat=.3), bevel=.05)
BIN = empty((X2 - 1.12, 1.5, 0)); cyl(.62, 1.25, (0, 0, .85), mat("7B8496", .4, .3), BIN, .05)
for i in range(5): cyl(.035, 1.0, (-.4 + i * .2, -.63 + .09 * abs(i - 2), .85), mat("5C6476", .5), BIN, 0, v=8)
LID = empty((X2 - 1.12, 2.1, 1.5)); cyl(.68, .12, (0, -.6, 0), mat("5C6476", .4, .3), LID, .04); ball(.1, (0, -.6, .12), mat("5C6476", .4, .3), LID)
BAG = empty((X2 + 1.12, 1.5, 0)); box((1.15, .7, 1.05), (0, 0, .75), mat("FFFFFF", .5), BAG, .08)
for q in (-1, 1): line([(q * .18 + math.cos(math.pi * i / 10) * .0 + q * (.16 * math.sin(math.pi * i / 10)), -.2 + .4 * i / 10, 1.25 + .32 * math.sin(math.pi * i / 10)) for i in range(11)], .045, mat("FFFFFF", .5), BAG)
ball(.09, (-.14, -.36, .82), mat("39C07B", .5), BAG, (1, .3, 1), 12); ball(.09, (.14, -.36, .82), mat("39C07B", .5), BAG, (1, .3, 1), 12)
LOSS = [[coin("E3212B") for _ in range(6)] for _ in (0, 1)]; GAIN = [coin() for _ in range(5)]

# ---------- 光 ----------
L = Lights()
for i, y in enumerate((0.5, 4.5, 7.5)): L.area(f"r{i}", (0, y - 1.0, 6.8), (0, y, 0), 4, (1, .96, .88))
L.spot("key", (-1.6, -3.2, 6.2), (0, -.3, 1.4), (1, .9, .75), .5); L.spot("rim", (2.6, 2.6, 5), (0, 0, 1.4), (.5, .68, 1), .9)
L.area("face", (1.5, -6, 4), (0, 1, 2.4), 3, (1, .92, .82))
L.area("k1", (X1 - 3, -5, 7), (X1, 0, 1), 4, (1, .82, .58)); L.spot("k2", (X1 + 2.5, 2.5, 6), (X1, 0, 1), (1, .7, .4), .9)
for q, n in ((-1, "s0"), (1, "s1")): L.spot(n, (X2 + q * 1.4, -4, 8), (X2 + q * 1.12, .5, .8), (1, .95, .88), .55)
L.area("s2", (X2, -8, 6), (X2, 0, 1.5), 5, (.75, .82, 1))

# ---------- 時間 ----------
CUT = 1.5; OFF = [S[0] + D[0] * .52, S[0] + D[0] * .7, S[0] + D[0] * .88]
STICK = S[1] + D[1] * .74; FLIP = S[2] + D[2] * .42
MEM = S[3] + D[3] * .14; GO = S[3] + D[3] * .56
A5, D5 = S[4], D[4]; TOSS = A5 + .1; HIT = A5 + D5 * .22; SELL = A5 + D5 * .5
B2 = S[5] + D[5] * .62; TAKE = S[6] + D[6] * .3; UP = S[6] + D[6] * .52
json.dump(dict(cut=CUT, off=OFF, stick=STICK, flip=FLIP, mem=MEM, go=GO, hit=HIT, sell=SELL, b2=B2, take=TAKE, up=UP), open(f"{W}/events.json", "w"))
HOME = Vector((0, -.35, 1.05))
CLOSE = ((0, -.3, 1.62), (0, -5.6, 2.35))
SH_T = [(0, ((0, -.3, 1.62), (.25, -5.0, 2.2)), ((0, -.3, 1.62), (.15, -4.6, 2.1)), CUT),
        (CUT, ((0, 1, 2.7), (0, -12.5, 4.6)), ((0, .5, 2.5), (0, -11.0, 4.3)), S[1] - CUT),
        (S[1] - .1, ((.1, .5, 1.95), (0, -9.2, 3.6)), ((.05, 0, 1.75), (0, -7.6, 3.0)), D[1]),
        (S[2] - .1, ((0, -.4, 1.42), (-.5, -5.6, 1.9)), ((0, -.4, 1.42), (-.25, -4.7, 1.75)), D[2] + .3),
        (MEM, ((X1, 0, 1.6), (X1 + .6, -8.0, 3.0)), ((X1, 0, 1.7), (X1 - .4, -7.2, 2.8)), S[4] - MEM),
        (S[4] - .1, ((X2, .3, 1.35), (X2, -9.1, 3.6)), ((X2, .3, 1.25), (X2, -8.4, 3.4)), D[4]),
        (S[5] - .1, ((0, -.3, 1.6), (.9, -6.6, 2.3)), ((0, -.3, 1.6), (.4, -5.8, 2.2)), B2 - S[5]),
        (B2, ((.45, .8, 2.05), (0, -8.8, 2.7)), ((.4, .8, 2.05), (0, -8.0, 2.6)), S[6] - B2),
        (S[6] - .1, ((0, .6, 2.15), (0, -9.4, 3.0)), ((0, .4, 2.15), (0, -7.4, 2.8)), D[6] + .9)]

def update(t):
    n = shots(t, SH_T); shake(t, STICK, .12); shake(t, HIT, .1)
    for o in (CK.root, OL.root, SEAL, MSEAL, *STEAM, *DROP, *PAY, *GAIN, *LOSS[0], *LOSS[1], MINI[0][0], MINI[1][0]): o.location = HIDE
    on = [1 - .97 * cl((t - a) / .08) if n < 2 else .03 for a in OFF[::-1]]
    if n == 0: on = [.05, .05, .05]
    BENTO.location = HOME; BENTO.rotation_euler = (-.12, 0, 0); BENTO.scale = (1, 1, 1)
    P600.hide_render = t >= FLIP; P300.hide_render = t < FLIP
    TAG.rotation_euler = (math.pi * 2 * ease(t, FLIP - .15, .35), 0, 0)
    sealed = t >= STICK
    mood, gaze, cry = "sad", (0, 0), False
    if n == 0:                                           # 半額シールが迫る
        world((.25, .35, .7), .12); L.set(key=520, rim=420)
        u = ease(t, 0, CUT); h = Vector((.62 - .22 * u, -1.3, 2.36 - .16 * u)); SEAL.location = h; SEAL.rotation_euler = (0, .15 * math.sin(t * 9), 0); SEAL.scale = (1.0,) * 3
        CK.pose(t, (1.7, 1.9, 0), (None, h + Vector((.32, .16, .28)))); mood = "shock"; gaze = (.6, .5); CK.face.act(t, "happy")
        BENTO.location.x = .03 * math.sin(t * 60)
    elif n == 1:                                         # 照明が1列ずつ消える
        world((.35, .45, .75), .1 + .1 * sum(on)); L.set(r0=330 * on[0], r1=380 * on[1], r2=380 * on[2], key=330 + 330 * (1 - on[0]), rim=160)
        gaze = (0, .7) if t < OFF[2] + .2 else (-.6 if t % 1 < .5 else .6, 0); BENTO.location.z += hop(t, OFF[0], .3, .12) + hop(t, OFF[2], .3, .2)
        mood = "shock" if OFF[2] < t < OFF[2] + .5 else "sad"
    elif n == 2:                                         # 店員さんがシールを貼る
        world((.35, .45, .75), .16); L.set(key=560, rim=260, face=110)
        w = ease(t, S[1] - .1, D[1] * .4); x = 4.2 - 2.75 * w; hand0 = Vector((x + .2, .6, 2.6))
        tgt = HOME + Vector((.62, -.36, 1.12)); e = ease(t, S[1] + D[1] * .4, D[1] * .24); s2 = ease(t, STICK - .16, .16)
        h = hand0.lerp(tgt + Vector((.25, -.5, .55)), e).lerp(tgt, s2); b = ease(t, STICK + .25, .5); h2 = h.lerp(Vector((x + .3, .4, 2.4)), b)
        CK.pose(t, (x, 1.9, 0), (None, h2 + Vector((.26, .1, .2))), walk=1 if .02 < w < .98 else 0, turn=-.25); CK.face.act(t, "happy", (-.6, -.5), ph=1)
        if not sealed: SEAL.location = h; SEAL.scale = (1.0,) * 3; SEAL.rotation_euler = (0, 0, 0)
        gaze = (.7, .6); mood = "shock" if S[1] + D[1] * .4 < t < STICK + .6 else "sad"
        if STICK <= t < STICK + .4: u = (t - STICK) / .4; BENTO.scale = (1 + .16 * (1 - u) * math.cos(u * 9), 1, 1 - .2 * (1 - u) * math.cos(u * 9))
    elif n == 3:                                         # 僕の価値は半分？
        world((.2, .3, .7), .1); L.set(key=430, rim=420); cry = t > S[2] + .3; gaze = (.1, -.5); BENTO.rotation_euler = (-.12, .05 * math.sin(t * 5), 0)
        if t >= MEM - .5: gaze = (0, .4)
    elif n == 4:                                         # 回想：作ってもらった日
        world((1, .85, .65), .4); L.set(k1=620, k2=420); sealed = False
        BENTO.location = (X1, -.2, .92 + hop(t, GO - .1, .3, .15)); mood = "happy" if t < GO + .3 else "sad"; gaze = (0, .8) if t < GO else (.7, .6)
        for i, o in enumerate(DROP):
            a = MEM + .1 + i * .28; u = cl((t - a) / .42)
            if 0 < u < 1: o.location = (X1 - .5 + i * .35, -.3, 4.6 - 2.7 * u * u)
            if u >= 1: BENTO.scale = (1 + .1 * cl(1 - (t - a - .42) / .2), 1, 1 - .12 * cl(1 - (t - a - .42) / .2))
        for i, o in enumerate(STEAM): u = (t * .5 + i / 4) % 1; o.location = (X1 - 1.55 + .15 * math.sin(i * 2 + t * 2), 2.0, 2.0 + 1.6 * u); o.scale = (.4 + u * .9,) * 3
        for i, o in enumerate(PAY):                       # 360円ぶんのコインが去っていく
            p0 = Vector((X1 + 1.35, -.45, .97 + i * .15)); u = ease(t, GO + i * .15, 1.3)
            o.location = p0.lerp(Vector((X1 + .9 + .5 * math.sin(i * 2), -.6, 5.6 + i * .35)), u); o.rotation_euler = (u * 7, u * 4, 0); o.scale = (1 - .55 * u,) * 3
        x = X1 - 1.0
        CK.pose(t, (X1 + .75, 1.35, 0), (None, None), turn=.15, bow=0); CK.face.act(t, "happy", (-.4, -.6), ph=2)
    elif n == 5:                                         # 捨てる／半額で売る
        r = t >= SELL - .1; world((.45, .5, .85), .4); L.set(s0=1500 if not r else 750, s1=1500 if r else 150, s2=420)
        u = ease(t, TOSS, HIT - TOSS); m, f = MINI[0]
        m.location = Vector((X2 - 1.12, -.1, 1.4)).lerp(Vector((X2 - 1.12, 1.45, .75)), u) + Vector((0, 0, 1.9 * math.sin(math.pi * u))); m.rotation_euler = (0, u * 6.28, 0); f.act(t, "shock")
        if t > HIT + .1: m.location = HIDE
        LID.rotation_euler = (-1.5 * (1 - ease(t, HIT - .05, .15)), 0, 0)
        for i, o in enumerate(LOSS[0]): 
            a = HIT + .1 + i * .07; u = ease(t, a, .2); o.location = (X2 - 1.12, -.35, .32 + i * .15 + 1.2 * (1 - u)) if t > a else HIDE; o.rotation_euler = (0, 0, i)
        m, f = MINI[1]; u = ease(t, SELL, .55)
        m.location = Vector((X2 + 1.12, -.1, 1.75)).lerp(Vector((X2 + 1.12, 1.5, .98)), u) + Vector((0, 0, 1.0 * math.sin(math.pi * u))); f.act(t, "happy" if r else "sad", ph=1)
        if t < A5 + D5 * .4: m.location = HIDE
        MSEAL.location = m.location + Vector((.36, -.17, .6)) if m.location.z > -10 else HIDE
        BAG.location.z = hop(t, SELL + .5, .3, .15)
        g0 = SELL + .6
        for i, o in enumerate(LOSS[1]):                   # 6枚の損のうち、5枚ぶんが戻る
            o.location = (X2 + 1.12, -.35, .32 + i * .15) if t > A5 + D5 * .42 else HIDE; o.rotation_euler = (0, 0, i)
            if i > 0 and t > g0 + (i - 1) * .13 + .2: o.location = HIDE
        for i, o in enumerate(GAIN):
            a = g0 + i * .13; u = ease(t, a, .22); o.location = (X2 + 1.12, -.35, .47 + i * .15 + 1.6 * (1 - u)) if t > a else HIDE
        BENTO.location = HIDE
    elif n == 6:                                         # 過去のコインより、これから
        world((.35, .42, .7), .16); L.set(key=560, rim=330); e = ease(t, S[5] + D[5] * .28, .4)
        for i, o in enumerate(PAY):
            u = ease(t, S[5] + D[5] * .16 + i * .06, .9); o.location = (-1.15 - .8 * u, .2 + 2.6 * u, 1.75 + .42 * (i % 3) + (i // 3) * .25 + 1.3 * u); o.rotation_euler = (1.57 + t, 0, t * 1.5 + i); o.scale = (.62 * (1 - u) + .001,) * 3
        gaze = (-.8 * (1 - e), .5 * (1 - e)); mood = "sad" if e < .5 else "happy"; BENTO.rotation_euler = (-.12, 0, -.35 * (1 - e)); BENTO.location.z += hop(t, S[5] + D[5] * .34, .35, .22)
    elif n == 7:                                         # 店員さんと目が合う
        world((.6, .6, .7), .26); L.set(key=430, face=330, r0=90, rim=200)
        CK.pose(t, (1.15, 1.7, 0), (HOME + Vector((1.0, .3, .62)), None), turn=-.2, bow=.1 * hop(t, B2 + .45, .7, 1)); CK.face.act(t, "happy", (-.7, -.6), ph=1); mood = "happy"; gaze = (.7, .7); BENTO.rotation_euler = (-.12, 0, .22)
    else:                                                # お迎え
        k = ease(t, UP, .8); world((.75, .7, .7), .2 + .1 * k); L.set(r0=60 + 110 * k, r1=60 + 260 * k, r2=60 + 260 * k, key=360 - 110 * k, face=200 + 20 * k); on = [.05 + .95 * k] * 3
        w = ease(t, S[6] - .1, D[6] * .26); x = -4.4 * (1 - w); u = ease(t, TAKE, .4); v = back(t, UP, .5) if t > UP else 0
        BENTO.location = HOME + Vector((0, -.15 * v, .16 * v)); BENTO.rotation_euler = (-.12, .04 * math.sin(t * 4) * v, 0)
        hs = [BENTO.location + Vector((q * .9, .05, .45)) for q in (-1, 1)]; r0 = [Vector((x + q * 1.1, 1.3, 1.3)) for q in (-1, 1)]
        OL.pose(t, (x, 1.45, .5), [a.lerp(b, u) for a, b in zip(r0, hs)], walk=1 if w < .98 else 0, turn=.25 * (1 - w)); OL.face.act(t, "sad" if t < TAKE else "happy", (0, -.7), ph=2)
        mood = "shock" if TAKE - .1 < t < UP - .1 else "happy"; cry = t > UP + .3; gaze = (0, .6) if t < UP else (0, 0)
    BF.act(t, mood, gaze, cry)
    for m, o in zip(TUBE, on): glow(m, 1.6 * o)
    if sealed and n != 5:
        SEAL.scale = (1.0 if n == 2 else .95,) * 3; SEAL.rotation_euler = BENTO.rotation_euler
        SEAL.location = BENTO.location + BENTO.rotation_euler.to_matrix() @ Vector((.62 * BENTO.scale.x, -.3, 1.12 * BENTO.scale.z))
        if n == 2: SEAL.rotation_euler = (-.12, .15, 0)

run(update, dict(bento=(0, -.5, 2.6), binn=(X2 - 1.12, 0, 3.4), bag=(X2 + 1.12, 0, 3.4), pay=(X1 + 1.35, -.45, 2.3), seal=(.62, -.8, 2.2)))
