"""引き出しの中は小さな金山。眠っていた古いケータイが集まって、金とメダルに変わる"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../common"))
from kit import *

WOOD, WD2, DARK = mat("C98B52", .5, coat=.25), mat("B5773F", .55, coat=.2), mat("7A4B2B", .7)
GOLD, GOLD2, GLOW = mat("FFC21F", .25, .6, .12, .5), mat("FFDA5C", .3, .5, .2), mat("FFE27A", .6, emit=1.3)
STEEL, ROCK, ROCK2 = mat("C9CED6", .3, .8), mat("8A6A55", .95), mat("6E5243", .95)

# ---------- 引き出し（x=0） ----------
box((60, .2, 60), (0, 12, 8), mat("7FC8C2", .9), bevel=0); box((60, 40, .4), (0, 0, -3.6), mat("F0C987", .8), bevel=0)
box((8.6, 5, 5.6), (0, 5.9, -.6), WOOD, bevel=.1); box((9.4, 6.2, .35), (0, 5.4, 4.6), WD2, bevel=.08)   # 机の本体と天板
box((8.6, 5, 2.2), (0, 5.9, 3.4), WOOD, bevel=.06)
for s in (-1, 1): box((.9, 5, 3), (s * 3.8, 5.9, -2.0), WD2)
DR = empty()                                                       # 引き出し
box((5.4, 6.6, .2), (0, 0, .1), DARK, DR); box((5.9, .35, 2.1), (0, -3.3, .75), WD2, DR, .1); box((5.4, .2, 1.7), (0, 3.2, .85), WOOD, DR)
for s in (-1, 1): box((.22, 6.6, 1.7), (s * 2.7, 0, .85), WOOD, DR); ball(.1, (s * .55, -3.55, .75), GOLD, DR)
cyl(.09, 1.3, (0, -3.68, .75), GOLD, DR, .02, (0, math.pi / 2, 0))
box((5.2, 6.2, .3), (0, 0, .25), ROCK, DR)
# 金山
def rock(x, y, z, r, m): return ball(r, (x, y, z), m, DR, (1, .9, .85), 10)
for x, y, r, m in ((-1.75, 2.0, 1.15, ROCK2), (1.75, 2.1, 1.25, ROCK), (0, 2.5, 1.5, ROCK2), (-.9, 2.0, .9, ROCK), (.95, 1.9, .85, ROCK2), (-2.2, .7, .55, ROCK), (2.2, .8, .6, ROCK2)): rock(x, y, .5, r, m)
for x, y, z, r in ((-1.6, .98, 1.0, .2), (1.35, 1.0, 1.25, .22), (.75, 1.1, .75, .16), (-.75, 1.1, 1.0, .15), (2.0, .98, .9, .17), (-2.1, 1.15, 1.4, .16), (0, 1.12, 2.0, .2), (-.4, 1.25, 1.6, .13), (.55, 1.15, 1.7, .15)): ball(r, (x, y, z), GOLD, DR, (1.2, .8, 1), 8)
ball(.62, (0, 1.15, .75), EYE, DR, (1, .3, 1.15)); [box((.14, .3, 1.3), (s * .62, .95, .95), WOOD, DR) for s in (-1, 1)]; box((1.6, .34, .16), (0, .93, 1.65), WOOD, DR)
RL = [(1.55 * math.cos(a * math.pi / 24) * 1.15, -.75 + 1.05 * math.sin(a * math.pi / 24)) for a in range(49)]
for d in (.88, 1.12): line([(x * d, -.75 + (y + .75) * d, .46) for x, y in RL], .035, STEEL, DR)
for i in range(0, 48, 2): x, y = RL[i]; box((.5, .1, .05), (x, y, .42), WOOD, DR, .01).rotation_euler = (0, 0, math.atan2((y + .75) / 1.05, x / 1.78))
# トロッコと小人
CART = empty(parent=DR); box((.8, .55, .4), (0, 0, .42), mat("E4433B", .4, coat=.4), CART, .06); box((.7, .45, .1), (0, 0, .62), GOLD, CART)
for x, y, z in ((-.2, -.05, .72), (.12, .06, .75), (.27, -.08, .7), (-.02, -.1, .82)): ball(.14, (x, y, z), GOLD, CART, seg=8)
for x in (-.25, .25):
    for y in (-.28, .28): cyl(.11, .06, (x, y, .16), STEEL, CART, .01, (math.pi / 2, 0, 0), 16)
def miner(col):
    p = Person(col, k=.44); cyl(.53, .1, (0, .02, 1.66), mat("FFD23F", .35, coat=.5), p.b, .03); ball(.5, (0, .05, 1.7), mat("FFD23F", .35, coat=.5), p.b, (1, .97, .75)); ball(.11, (0, -.46, 1.86), GLOW, p.b); return p
MINE = [miner(c) for c in ("2F7BF6", "FF7F9F", "4CB07A")]
for m in MINE: m.r.parent = DR
RAY = rays(12, 6, mat("FFF0A0", .8, emit=1.0), (0, 3.25, 1.4), DR)

# ---------- 古いケータイ（二つ折り） ----------
def phone(col, face=True, k=1):
    r = empty(); r.scale = (k,) * 3; m = mat(col, .3, coat=.6)
    box((.8, .22, 1.0), (0, 0, .5), m, r, .09); up = empty((0, 0, 1.02), r); box((.8, .2, 1.05), (0, 0, .53), m, up, .09); box((.66, .04, .82), (0, -.1, .55), mat("BDEBFF", .3, emit=.35), up, .04)
    cyl(.035, .3, (.3, .02, 1.15), m, up, .01, v=12); ball(.05, (.3, .02, 1.32), m, up, seg=10)
    pad = empty(parent=r)
    for i in range(9): box((.17, .05, .11), (-.22 + (i % 3) * .22, -.12, .28 + (i // 3) * .17), WHITE, pad, .02)
    ball(.09, (0, -.12, .84), WHITE, pad, (1.3, .5, 1), 12)
    return dict(r=r, up=up, pad=pad, f=Face(up, 0, -.14, .6, .82) if face else None)
PC = ["FF7F9F", "5B8DEF", "F4F4F4", "FFB400", "7BC950", "B089E8", "E4433B", "3BA7A0"]
HP = phone("FF7F9F", k=1.0)                                        # 主役
HATCH = empty((-.34, -.13, .5), HP["r"]); box((.68, .05, .78), (.34, 0, 0), mat("FF9DB5", .3, coat=.6), HATCH, .03)
box((.66, .06, .78), (0, -.1, .5), mat("5A1E2E", .6), HP["r"], .02)
GR = ball(.075, HIDE, GOLD2, None, (1, .9, .8), 10); GRAY = rays(8, .5, GLOW, HIDE)
for c in list(HP["pad"].children): c.parent = HATCH; c.location = (c.location.x + .34, c.location.y + .08, c.location.z - .5)
SLP = [phone(c, k=.62) for c in ("5B8DEF", "7BC950")]              # 引き出しで寝ている
FALL = [phone(PC[(i * 3) % 8], i % 3 == 0, .6) for i in range(36)]

# ---------- 工場（x=X） ----------
X = 40
box((60, .2, 60), (X, 9, 8), mat("5FB7E5", .9, emit=.1), bevel=0); box((60, 40, .4), (X, 0, -.2), mat("8FD0C0", .85), bevel=0)
MC = empty((X, 1.2, 0)); box((4.0, 2.2, 2.9), (0, 0, 1.85), mat("FF7A4D", .35, coat=.5), MC, .2); box((4.2, 2.4, .35), (0, 0, .3), mat("22304F", .5), MC); MF = Face(MC, 0, -1.12, 2.3, 2.6)
prism([(-1.2, 0), (1.2, 0), (2.0, 1.1), (-2.0, 1.1)], 2.0, (0, 0, 3.3), STEEL, MC, .06); box((1.7, .1, .62), (0, -1.12, .92), EYE, MC, .08)
for s in (-1, 1): cyl(.16, 1.2, (s * 1.75, .6, 3.8), mat("E4433B", .4), MC); GEAR = None
BELT = empty((X, -1.0, 0)); box((1.9, 2.6, .3), (0, 0, .3), mat("33343A", .6), BELT, .1)
def ingot(k=1):
    r = empty(); prism([(-.62, 0), (.62, 0), (.46, .42), (-.46, .42)], .62, (0, 0, 0), GOLD, r, .06); r.scale = (k,) * 3; return r
ING = [ingot(.78) for _ in range(9)]
# メダル
RIB = mat("3A86FF", .6)
def medal(col, k=1, face=True):
    r = empty(); r.scale = (k,) * 3; m = mat(col, .25, .6, .1, .5)
    cyl(.55, .16, (0, 0, 0), m, r, .05, (math.pi / 2, 0, 0)); cyl(.46, .19, (0, 0, 0), mat(col, .35, .35, .18), r, .02, (math.pi / 2, 0, 0))
    for s in (-1, 1): prism([(0, 0), (.2 * s, 0), (.55 * s, .85), (.3 * s, .85)], .06, (0, .05, .46), RIB if s < 0 else WHITE, r, .01)
    return r, Face(r, 0, -.12, .04, .95) if face else None
MED = [medal("FFC21F", 1.45), medal("D5DCE6", 1.2), medal("D98A4B", 1.2)]
MINI = [medal(("FFC21F", "D5DCE6", "D98A4B")[(i + i // 7) % 3], .62, i % 2 == 0) for i in range(35)]
POD = empty((X, .6, -4))
for x, h, c in ((0, 1.5, "FFFFFF"), (-1.6, 1.0, "F2F2F2"), (1.6, .75, "F2F2F2")): box((1.56, 1.3, h), (x, 0, h / 2), mat(c, .4), POD, .05)
text("1", .7, (0, -.67, .8), RIB, POD); text("2", .55, (-1.6, -.67, .55), RIB, POD); text("3", .5, (1.6, -.67, .4), RIB, POD)
# 粒が集まって大きな玉に
BIG = empty(); ball(1, (0, 0, 0), GOLD, BIG, seg=40); BF = Face(BIG, 0, -.95, .08, 2.0, my=.03); BR = rays(14, 5, mat("FFF6C8", .8, emit=.9), HIDE)
DUST = [ball(.09, HIDE, GOLD2, None, (1, 1, 1), 8) for _ in range(90)]

area((-5, -9, 12), (0, 0, 1), 5, 1150, (1, .95, .87)); area((6, -8, 7), (0, 0, 1), 6, 520, (.88, .94, 1)); area((0, .3, 3.6), (0, 1.5, .4), 1.6, 90, (1, .8, .3))
area((X - 5, -9, 12), (X, 0, 1), 5, 1250, (1, .95, .87)); area((X + 7, -8, 6), (X, 0, 1), 6, 620, (.88, .94, 1))

C0 = ((0, -.35, .95), (0, -7.6, 7.6)); CP = ((0, -3.2, 2.55), (0, -11.2, 4.2)); CG = ((0, -3.3, 2.45), (0, -7.9, 3.0)); CW = ((0, -.8, 1.9), (0, -11.0, 8.8))
M1 = ((X, .3, 2.75), (X, -14.0, 4.6)); M2 = ((X, .3, 2.3), (X, -11.6, 3.4)); M3 = ((X, 0, 2.7), (X, -12.6, 3.0))
WAKE = q(1, .05); OPEN = q(1, .5); RAIN = q(2, .42); CUT = S[3] - .12; MEDT = q(4, .16); MANY = q(4, .5); GATH = S[5] - .1; BACK = q(6, .4)
json.dump(dict(wake=WAKE, open=OPEN, rain=RAIN, cut=CUT, ingots=q(3, .5), med=MEDT, many=MANY, gath=GATH, back=BACK), open(f"{W}/events.json", "w"))
MA = [(S[1] - .2, .7, CP), (OPEN, .6, CG), (S[2] - .1, .5, CP), (RAIN - .1, .8, CW)]; MB = [(S[4] - .1, .7, M2), (GATH, .7, M3)]

def pose(p, t, loc, k=1, rot=(0, 0, 0), sad=False, eye=1, ph=0, fold=0):
    p["r"].location = loc; p["r"].scale = (k,) * 3; p["r"].rotation_euler = rot; p["up"].rotation_euler = (fold, 0, 0)
    if p["f"]: p["f"].set(t, sad, ph, eye)

def update(t):
    room = t < CUT or t >= BACK; tt = t if t < CUT else t - END
    if t < CUT: look(*cams(t, C0, MA))
    elif t >= BACK: look(*C0)
    else: look(*cams(t, M1, MB))
    # 引き出し
    DR.location = (0, 0 if t < CUT else 5.6 * (1 - back(t, BACK, .55)), 0)
    RAY.rotation_euler = (0, 2 * math.pi / 12 * 3 * t / END, 0); g = 1 if t < S[1] - .3 else 1 - ease(t, S[1] - .3, .4) if t < CUT else back(t, BACK + .3, .4) if t > BACK + .3 else 0
    RAY.location = (0, 2.9, 1.5) if g > .02 and room else HIDE; RAY.scale = (max(.01, g),) * 3
    a = 2 * math.pi * 3 * (tt / END * 4) / 3; ca = lambda a: (1.78 * math.cos(a), -.75 + 1.05 * math.sin(a))
    x, y = ca(a); u, v = ca(a + .05); CART.location = (x, y, .42 + .02 * math.sin(tt * 30)); CART.rotation_euler = (0, 0, math.atan2(v - y, u - x))
    near = S[1] - .3 < t < CUT
    for i, m in enumerate(MINE):
        px, py = ((-.95, .35), (.95, .4), (.62, -.85))[i]
        m.put(t, (px, py, .4), (.35, -.35, -.2)[i], up=(.5 * abs(math.sin(math.pi * 2 * tt + i)) if not near else .1), arms=.5 + .5 * math.sin(math.pi * 4 * tt + i * 2)) if not (i == 2 and near) else m.put(t, (1.9, -2.3, .4), .5); m.f.set(tt, False, i)
    for i, p in enumerate(SLP): s = -1 if i == 0 else 1; pose(p, t, (DR.location.x + s * 1.85, DR.location.y - 2.35, .42) if room else HIDE, .62 + .015 * math.sin(math.pi * tt), (-.45, 0, s * .3), eye=.1, ph=i)
    # 主役のケータイ
    z = .42; k = 1.0; w = back(t, WAKE, .35)
    if t < CUT:
        up = hop(t, OPEN - .5, .35, .3); j = ease(t, WAKE + .15, .45); e = ease(t, WAKE - .3, .4); k = .75 + .4 * e; sad = S[2] < t < RAIN
        pose(HP, t, (0, -2.35 - .95 * j, z + 1.38 * j + 1.2 * math.sin(math.pi * j) + up), k, (-.45 * (1 - e), 0, .06 * math.sin(t * 5) * e), sad, .1 if t < WAKE else 1.35 if OPEN - .1 < t < S[2] or t > RAIN else 1)
    elif t >= BACK: pose(HP, t, (0, DR.location.y - 2.35, z), .75, (-.45, 0, 0), eye=.1)
    else: pose(HP, t, HIDE)
    op = ease(t, OPEN, .35) * (1 - ease(t, RAIN - .4, .3)) if t < CUT else 0; HATCH.rotation_euler = (0, 0, -2.3 * op)
    if OPEN < t < RAIN - .15:
        c = (0, -3.45 - .35 * ease(t, OPEN + .2, .4), 1.8 + .5 * k); GR.location = c; GR.scale = (1.0, .9, .8); GRAY.location = (c[0], c[1] + .06, c[2]); GRAY.rotation_euler = (0, t * 1.2, 0)
    else: GR.location = HIDE; GRAY.location = HIDE
    # ケータイの雨：引き出しへ → 工場のホッパーへ
    for i, p in enumerate(FALL):
        h = (i * .618) % 1; h2 = (i * .381) % 1
        if RAIN <= t < CUT:
            a = RAIN + i * .042; e = cl((t - a) / .5); gx, gy = -2.2 + 4.4 * h, -2.4 + 3.2 * h2; gz = .45 + .28 * (i // 9)
            pose(p, t, (gx, gy, gz + 9 * (1 - e * e) + hop(t, a + .5, .3, .4)) if t > a else HIDE, .6, (-.5 + .4 * h, 3 * (1 - e) + (h - .5), (h2 - .5) * 1.4), ph=i)
        elif CUT <= t < S[4] - .3:
            per = 1.5; u = ((t - CUT) / per + i / 36) % 1; n = (t - CUT) / per + i / 36
            ok = n >= 1 or u > .0; zz = 9.2 - 6.0 * u ** 1.5 * 1.0
            pose(p, t, (X + (h - .5) * (3.6 - 2.2 * u), 1.0 + (h2 - .5) * 1.2, zz), .55, (t * 3 + i, t * 2 + i, i), ph=i)
        else: pose(p, t, HIDE)
    if room:
        return
    wob = 1 + .04 * math.sin(t * 22) if t < S[4] else 1
    gone = ease(t, S[4] - .15, .5); MC.location = (X, 1.2 + 0 * gone, -7.5 * gone); MC.scale = (2 - wob, 1, wob); BELT.location = (X, -1.0, -7.5 * gone); MF.set(t, False, 1, 1.2)
    for i, g in enumerate(ING):                                    # 金のかたまりが積み上がる
        a = q(3, .3) + i * .27; e = ease(t, a, .35); r_, c_ = ((0, 0), (0, 1), (0, 2), (0, 3), (1, 0), (1, 1), (1, 2), (2, 0), (2, 1))[i]
        tgt = (X + (c_ - (3 - r_) / 2) * 1.05, -2.6, .02 + r_ * .35); p0 = (X, -.3, .75)
        g.location = (mix(p0, tgt, e)[0], mix(p0, tgt, e)[1], mix(p0, tgt, e)[2] + .9 * math.sin(math.pi * e) - 6 * gone) if t > a and gone < 1 else HIDE
    # 表彰台とメダル
    pd = back(t, S[4] + .05, .5) * (1 - ease(t, MANY + .05, .4)) if t > S[4] else 0; POD.location = (X, .6, -2.2 * (1 - pd)) if pd > 0 else HIDE
    for i, (r, f) in enumerate(MED):
        x, h, r0 = ((0, 1.5, 1.45), (-1.6, 1.0, 1.2), (1.6, .75, 1.2))[i]; a = MEDT + (0, .2, .4)[i]; e = 1 - (1 - cl((t - a) / .45)) ** 2
        r.location = (X + x, .45, h + .57 * r0 + 7 * (1 - e) + .16 * abs(math.sin(t * 7 + i)) - 6 * (1 - min(1, pd))) if t > a and t < GATH + .4 else HIDE
        shr = 1 - ease(t, GATH - .1, .4); r.scale = (r0 * max(.01, shr),) * 3; r.rotation_euler = (0, 0, 2 * math.pi * e); f.set(t, False, i)
    for i, (r, f) in enumerate(MINI):                              # たくさんのメダル
        col, row = i % 7, i // 7; a = MANY + .02 * ((i * 11) % 35); e = back(t, a, .3) if t > a else 0; shr = 1 - ease(t, GATH - .1 + .004 * i, .35)
        r.location = (X - 2.55 + col * .85, 1.9 + (.2 if row > 0 else 0), 4.75 + row * .78 - .0 + .08 * math.sin(t * 7 + i)) if e and shr > .02 else HIDE; r.scale = (.62 * max(.01, e * shr),) * 3
        if f: f.set(t, False, i)
    # 粒 → 大きな玉
    n = 0
    for i, d in enumerate(DUST):
        a = GATH - .5 + i * .026; e = cl((t - a) / .9); th = i * 2.4; R0 = 3.9 * (1 - e ** 1.6); 
        if t > a: n += e >= .95
        d.location = (X + R0 * math.cos(th + e * 2.5), -.2, 3.0 + R0 * 1.35 * math.sin(th + e * 2.5)) if t > GATH and 0 < e < 1 else HIDE; d.scale = (1.9,) * 3
    s = max(.16, 1.75 * (n / 90) ** .5) if t > GATH + .1 else 0; s *= 1 + .05 * math.sin(t * 14) * (t < q(5, .8))
    BIG.location = (X, 0, 3.0 + hop(t, q(5, .82), .45, .5)) if s > 0 else HIDE; BIG.scale = (max(.01, s),) * 3; BF.set(t, False, 0, 1.1); BIG.rotation_euler = (0, .06 * math.sin(t * 4), 0)
    e = ease(t, q(5, .7), .4); BR.location = (X, 2.5, 3.0) if e > 0 else HIDE; BR.scale = (max(.01, e),) * 3; BR.rotation_euler = (0, t * .5, 0)

run(update, dict(grain=(0, -3.8, 2.4), ph=(0, -3.3, 4.2)))
