"""シーソーで値段くらべ → 貯金箱に入るコイン → 大容量タンク機 → 足し算 → 安い入り口の奥にもうけ。舞台を横に並べてカメラが移る"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../common"))
from kit import *

SHIRO, DARK, GOLD, RUB = mat("FFFFFF", .35, coat=.5), mat("3B4058", .4, coat=.4), mat("FFC21A", .25, .35, emit=.25), mat("22242E", .6)
G = 14; X = [i * G for i in range(5)]     # 舞台の中心
for x, w, f in zip(X, ("FFDF8E", "A9D6FF", "B8EBC4", "DCC8FF", "FFC9B8"), ("FFEFC4", "D2E9FF", "D8F5DE", "ECE0FF", "FFE3DA")):
    box((G + .02, .3, 14), (x, 5, 6), mat(w, .9, emit=.28), bevel=0); box((G + .02, 34, .3), (x, -12, -.15), mat(f, .7, emit=.12), bevel=0)

def printer(tank=False):
    r = empty(); b = empty((0, 0, 0), r)
    box((2.3, 1.5, .98), (0, 0, .56), SHIRO, b, .16); box((2.1, 1.35, .14), (0, 0, 1.08), DARK, b, .06)
    fd = empty((0, .62, 1.1), b); fd.rotation_euler = (-.28, 0, 0); box((1.6, .1, .75), (0, 0, .35), DARK, fd, .04); box((1.25, .04, 1.0), (0, -.08, .5), mat("F4F7FF", .6), fd, .01)
    box((1.6, .08, .2), (0, -.74, .27), RUB, b, .03); box((1.6, .7, .06), (0, -1.05, .13), DARK, b, .03)
    for i, c in enumerate(("2EC4B6", "FF5A5F")): cyl(.05, .04, (.88 + 0 * i, -.755, .78 - i * .17), mat(c, .4, emit=.6), b, .01, (math.pi / 2, 0, 0), 14)
    p = empty((0, 0, .19), b); box((1.2, .95, .02), (0, 0, 0), SHIRO, p, 0)
    for q, c in ((-.3, "1FB6E8"), (.02, "F0479A"), (.33, "FFC800")): cyl(.15, .012, (q, -.12, .015), mat(c, .5), p, 0, v=20)
    box((.9, .08, .012), (0, .2, .012), mat("9AA3BD", .6), p, 0)
    if tank:
        box((.62, 1.4, 1.05), (1.42, 0, .6), DARK, b, .1)
        for i, c in enumerate(CMYK): box((.11, .06, .7), (1.21 + i * .14, -.7, .62), mat(c, .25, emit=.5, coat=1), b, .02)
    return r, b, Face(b, 0, -.77, .74, 1.45), p
CMYK = ("1FB6E8", "F0479A", "FFC800", "4A4A5E")
def ink(c):
    r = empty(); b = empty((0, 0, 0), r); m = mat(c, .3, coat=.7)
    box((.66, .46, .78), (0, 0, .41), m, b, .09); box((.5, .36, .1), (0, 0, .84), SHIRO, b, .03); cyl(.09, .1, (.12, 0, .92), DARK, b, v=14)
    box((.5, .02, .16), (0, -.232, .19), SHIRO, b, .01); ball(.05, (0, -.245, .19), m, b, (1, .4, 1.3), 12)
    return r, b, Face(b, 0, -.24, .56, .72, ink=WHITE if c == CMYK[3] else EYE)
def coin(k=1):
    r = empty(HIDE); cyl(.24 * k, .07 * k, (0, 0, 0), GOLD, r, .015, (math.pi / 2, 0, 0), 24); cyl(.16 * k, .09 * k, (0, 0, 0), mat("FFE07A", .3, .2, emit=.2), r, .01, (math.pi / 2, 0, 0), 24)
    return r
def pig():
    r = empty(); m = mat("FF9DB5", .4, coat=.5); d = mat("F77C9B", .5)
    ball(.95, (0, 0, 1.05), m, r, (1.08, 1, .92), 36); cyl(.27, .22, (0, -.98, .92), d, r, .06, (math.pi / 2, 0, 0))
    for q in (-1, 1):
        ball(.045, (q * .09, -1.1, .93), DARK, r, seg=10); prism([(-.18, 0), (.18, 0), (0, .34)], .12, (q * .55, -.2, 1.72), d, r, .04).rotation_euler = (0, q * .35, 0)
        for y in (-.45, .45): cyl(.17, .4, (q * .5, y, .2), d, r, .05)
        ball(.1, (q * .33, -.86, 1.28), EYE, r, (1, .5, 1.2), 18); ball(.03, (q * .33 - .03, -.925, 1.34), WHITE, r, seg=10); ball(.1, (q * .62, -.78, 1.02), PINK, r, (1.2, .3, .7), 14)
    box((.5, .1, .04), (0, 0, 1.925), DARK, r, .01)
    br = [box((.2, .04, .05), (q * .33, -.86, 1.47), DARK, r, .01) for q in (-1, 1)]
    return r, br

# 1 シーソー
SAW = empty((0, 0, 1.15)); box((5.5, 1.5, .16), (0, 0, 0), mat("FF8A5C", .4, coat=.5), SAW, .06); prism([(-.75, 0), (.75, 0), (.12, 1.1), (-.12, 1.1)], 1.0, (0, 0, 0), mat("5B6BD6", .4, coat=.5), None, .06)
P0 = printer(); I0 = ink(CMYK[1])
# 2 メーカーの貯金箱
P1 = printer(); INK = [ink(c) for c in CMYK]; PIG, BROW = pig(); FLY = [coin() for _ in range(10)]; PILE = [coin() for _ in range(14)]
# 3 大容量タンク
P2 = printer(True); BOT = []
for i, c in enumerate(CMYK):
    r = empty(); m = mat(c, .25, coat=.8); cyl(.24, .72, (0, 0, .38), m, r, .08, v=28); cyl(.12, .2, (0, 0, .82), SHIRO, r, .03, v=20); BOT.append((r, Face(r, 0, -.23, .46, .62, ink=WHITE if i == 3 else EYE, cheeks=False)))
# 4 足し算
def block(h, s, c):
    r = empty(); box((1.9, 1.2, h - .04), (0, 0, h / 2), mat(c, .4, coat=.4), r, .07); text(s, min(.46, h * .72), (0, -.615, h / 2), SHIRO, r); return r
STL = [(block(.9, "本体", "3A86FF"), .9)] + [(block(.6, "インク", "F0479A"), .6) for _ in range(4)]
STR = [(block(2.6, "本体", "3A86FF"), 2.6), (block(.7, "インク", "F0479A"), .7)]
for x in (-1.45, 1.45): box((2.3, 1.6, .2), (X[3] + x, 0, .1), SHIRO, None, .06)
TOP = box((5.4, .06, .08), HIDE, mat("FF2D6F", .4, emit=1), None, 0)
# 5 安い入り口と、奥のもうけ
WALLC = mat("FF7F6B", .6, coat=.2)
for q in (-1, 1): box((3.2, .5, 5.4), (X[4] + q * 2.95, -7, 2.7), WALLC, None, .06)
box((2.75, .5, 1.9), (X[4], -7, 4.45), WALLC, None, .02); box((2.5, .2, .95), (X[4], -7.3, 4.2), SHIRO, None, .08); text("安い!", .72, (X[4], -7.42, 4.2), mat("E8263C", .5), None)
DOOR = []
for q in (-1, 1):
    h = empty((X[4] + q * 1.34, -7.2, 0)); box((1.32, .14, 3.45), (-q * .67, 0, 1.74), mat("6A7BEB", .4, coat=.5), h, .04); ball(.09, (-q * 1.14, -.13, 1.7), GOLD, h); DOOR.append((h, q))
P4 = printer(); PIG2, BROW2 = pig(); HILL = []; ball(3.0, (X[4], .8, 0), GOLD, None, (1, .75, .27), 48)
for o in BROW2: o.hide_render = True
for i in range(150):
    o = coin(1.25); a = random.uniform(0, 2 * math.pi); d = math.sqrt(random.random()) * 3.1; o.location = (X[4] + d * math.cos(a), .8 + .75 * d * math.sin(a), .06 + .81 * math.sqrt(max(0, 1 - (d / 3) ** 2))); o.rotation_euler = (random.uniform(.9, 2.2), random.uniform(-.5, .5), random.uniform(0, 3)); HILL.append(o)

LT = []
for a in (((-6, -9, 10), (0, 0, .5), 5, 850, (1, .95, .88)), ((6, -7, 8), (0, 0, 1), 5, 450, (.88, .94, 1)), ((0, -13, 5), (0, 0, 1.2), 5, 260, (1, .97, .94))):
    area(*a); LT.append((sc.collection.objects[-1] if sc.collection.objects[-1].type == "LIGHT" else next(o for o in reversed(list(sc.collection.objects)) if o.type == "LIGHT" and o not in [l for l, _ in LT]), a[0]))

C0 = ((0, 0, 1.95), (0, -14.2, 4.0)); C1 = ((X[1], 0, 1.3), (X[1], -12.2, 4.2)); C1B = ((X[1] + .05, -.2, 1.2), (X[1] + .6, -12.0, 4.7)); C2 = ((X[2] + .15, 0, 1.0), (X[2] - .5, -12.2, 3.9)); C3 = ((X[3], 0, 1.95), (X[3], -13.8, 3.6))
C4A = ((X[4], -7, 2.35), (X[4], -20.5, 3.4)); C4B = ((X[4], 0, 1.5), (X[4], -14.2 + .4, 4.4)); C4C = ((X[4], 0, 1.3), (X[4], -5.9 - 4.6, 3.1))
FALL = S[0] + D[0] * .36; BACK = S[6] + D[6] * .56
MOVES = [(S[1] - .25, .55, C1), (S[3] - .1, .8, C1B), (S[4] - .3, .55, C2), (S[5] - .3, .55, C3), (S[6] - .35, .55, C4A), (S[6] + .75, .95, C4C)]
ANS = S[2] + D[2] * .42; DROP = [ANS + .12 * i for i in range(4)]
EAT = [S[3] + .75 + .48 * i for i in range(6)]; COIN1 = S[1] + D[1] * .42
STK = [S[5] + .1 + .2 * i for i in range(5)] + [S[5] + .3, S[5] + .85]; SUM = S[5] + D[5] * .6
json.dump(dict(fall=FALL, back=BACK, ans=ANS, drop=DROP, eat=EAT, coin1=COIN1, stk=STK, sum=SUM, open=S[6] + .2), open(f"{W}/events.json", "w"))

POS = dict(p0=Vector((0, 0, 0)), i0=Vector((0, 0, 0)), pig=Vector((0, 0, 0)))
def pr(m, t, x, y, z, k=1, sad=False, ph=0, out=0, shake=0, rot=(0, 0, 0)):
    r, b, f, p = m; r.location = (x, y, z); r.scale = (k,) * 3; r.rotation_euler = rot; b.rotation_euler = (0, .02 * math.sin(t * 40) * shake, 0); f.set(t, sad=sad, ph=ph); p.location.y = -.2 - 1.0 * out
def update(t):
    cut = t >= BACK; look(*(C0 if cut else cams(t, C0, MOVES)))
    for l, p in LT: l.location = (p[0] + (cam.location.x if not cut else 0), p[1], p[2])
    # 1 シーソー：小さなインクのほうが沈む。最後は最初の画に戻る
    w = -.13 + .015 * math.sin(t * 2 * math.pi / END * 14)
    if cut: th = .25 + (w - .25) * ease(t, END - 1.0, .85)
    else: e = back(t, FALL, .4); th = w + (.25 - w) * e
    SAW.rotation_euler = (0, th, 0); c, s = math.cos(th), math.sin(th)
    jp = hop(t, FALL + .05, .55, .5) + hop(t, FALL + 1.0, .4, .2) if not cut else hop(t, BACK + .3, .4, .25)
    px, pz = -1.45, .1 + jp; pr(P0, t, px * c + pz * s, 0, 1.15 - px * s + pz * c, 1.0, sad=False, rot=(0, th, 0))
    ij = hop(t, FALL - .32, .34, .9) if not cut else hop(t, END - 1.0, .5, .35); qx, qz = 1.95, .1 + ij
    I0[0].location = (qx * c + qz * s, -.1, 1.15 - qx * s + qz * c); I0[0].rotation_euler = (0, th, 0); I0[0].scale = (1.15,) * 3; I0[2].set(t, ph=1)
    POS["p0"], POS["i0"] = Vector((-1.45, 0, 1.15 - px * s + 2.35 + jp)), Vector((1.95, 0, 1.15 - qx * s + 1.75 + ij))
    # 2 貯金箱
    n = sum(t > a + .62 for a in EAT); fat = .82 + .03 * (t > COIN1 + .5) + sum(.085 * ease(t, a + .55, .25) for a in EAT); bounce = sum(hop(t, a + .55, .25, .07) for a in EAT + [COIN1])
    gx = X[1] + 1.55; PIG.location = (gx, .4, 0); PIG.scale = (fat + bounce, fat + bounce, fat - bounce); PIG.rotation_euler = (0, .05 * math.sin(t * 5) * (S[2] < t < ANS), -.12)
    for q, o in zip((-1, 1), BROW): o.rotation_euler = (0, q * .45, 0); o.hide_render = t > ANS
    POS["pig"] = Vector((gx, 0, 2.15 * fat + .35)); slot = Vector((gx, .4, 1.98 * fat))
    pop1 = sum(hop(t, a + .22, .3, .16) for a in EAT) + hop(t, S[1] + .4, .45, .4); busy = 1 if EAT[0] < t < S[4] else 0
    out = ((t - EAT[0]) / .96) % 1 if busy else 0; pr(P1, t, X[1] - 1.25, .5, pop1, 1.02, ph=2, out=min(1, out * 1.6), shake=busy)
    for i, (r, b, f) in enumerate(INK):
        f.set(t, ph=i * .7); x, y = X[1] - 2.1 + i * .8, -1.95; home = Vector((x, y, 0)); mouth = Vector((X[1] - 1.25, .3, 1.35))
        if t < DROP[i]: r.location = HIDE; continue
        z = 6 * (1 - cl((t - DROP[i]) / .3) ** 2) + hop(t, DROP[i] + .3, .3, .35) + hop(t, S[2] + D[2] * .84 + i * .07, .35, .35); k = 1.0; pos = home + Vector((0, 0, z))
        for a in [a for j, a in enumerate(EAT) if j % 4 == i]:
            if a <= t < a + .34: e = (t - a) / .34; pos = home.lerp(mouth, e) + Vector((0, 0, 1.5 * math.sin(math.pi * e))); k = 1 - .65 * e
            elif a + .34 <= t < a + .6: pos = Vector(HIDE)
            elif a + .6 <= t < a + .9: k = max(.01, back(t, a + .6, .3))
        r.location = pos; r.scale = (k,) * 3
    for i, o in enumerate(FLY):
        a = COIN1 if i == 0 else EAT[i - 1] + .22 if i <= len(EAT) else 99; e = (t - a) / .42
        if 0 < e < 1: o.location = Vector((X[1] - 1.1, 0, 1.4)).lerp(slot, e) + Vector((0, 0, 1.5 * math.sin(math.pi * e))); o.rotation_euler = (0, 0, t * 9); o.scale = (1.35 if i else .8,) * 3
        else: o.location = HIDE
    for i, o in enumerate(PILE):                         # こぼれたコイン
        a = EAT[2] + .6 + i * .15; k = back(t, a, .25); o.scale = (max(.01, k),) * 3; o.location = (gx - 1.0 + (i % 7) * .33, -1.15 - .32 * (i // 7), .1 + (0 if i < 7 else 0)) if t > a else HIDE; o.rotation_euler = (math.pi / 2 - .15, 0, i)
    # 3 大容量タンク
    k = max(.01, back(t, S[4] - .15, .45)); pr(P2, t, X[2] - .3, .5, hop(t, S[4] + D[4] * .3, .45, .35), 1.12 * k, ph=1, out=ease(t, S[4] + D[4] * .75, .7))
    for i, (r, f) in enumerate(BOT): a = S[4] + D[4] * .5 + i * .1; r.scale = (1.08 * max(.01, back(t, a, .35)),) * 3; r.location = (X[2] - 1.25 + i * .82, -1.7, hop(t, a + .4, .35, .3)) if t > a else HIDE; f.set(t, ph=i * .6)
    # 4 足し算
    for sx, ST, T0 in ((-1.45, STL, STK[:5]), (1.45, STR, STK[5:])):
        z = .2
        for (r, h), a in zip(ST, T0):
            e = cl((t - a) / .22); r.location = (X[3] + sx, 0, z + 5 * (1 - e * e) + hop(t, SUM + .1, .4, .0)) if t > a else HIDE; q = hop(t, a + .22, .18, .12); r.scale = (1 + q, 1 + q, 1 - q); z += h
    e = ease(t, SUM, .4); TOP.location = (X[3], -.3, 3.58) if t > SUM else HIDE; TOP.scale = (max(.01, e), 1, 1)
    # 5 入り口
    op = ease(t, S[6] + .2, .55)
    for h, q in DOOR: h.rotation_euler = (0, 0, -q * 1.75 * op)
    pr(P4, t, X[4] - 1.95, -8.7, hop(t, S[6] + .25, .4, .3), .68, ph=1)
    g = 1.12 + .05 * math.sin(t * 9); PIG2.location = (X[4], .3, .68 + .1 * abs(math.sin(t * 8))); PIG2.scale = (g, g, 2.24 - g)

run(update, dict(p0=lambda: POS["p0"], i0=lambda: POS["i0"], pig=lambda: POS["pig"], p1=(X[1] - 1.25, 0, 2.6), inks=(X[1] - 1.0, -1.95, 1.4), p2=(X[2], 0, 2.75), bot=(X[2], -1.7, -.1), l=(X[3] - 1.45, 0, -.05), r=(X[3] + 1.45, 0, -.05), top=(X[3], 0, 4.1)))
