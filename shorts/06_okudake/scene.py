"""置くだけレジ。服屋のレジ（x=0）→ 値札の中（x=100）→ 電波 → もやし（x=200）→ 水と金属（x=300）→ スーパーのレジ（x=400）"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../common"))
from kit import *
from cast import *
P = json.load(open(f"{W}/ph.json")); at = lambda i, j: S[i] + D[i] * P[i][j]
sun()
def stage(x, floor, wall):
    box((70, 60, .3), (x, 5, -.15), mat(floor, .9), bevel=0); box((70, .3, 60), (x, 11, 15), mat(wall, .9), bevel=0)
stage(0, "F7B2C4", "FFD3DE"); stage(100, "4C6FE0", "7D9BF5"); stage(200, "7CC66B", "A9E09A"); stage(300, "7A5CC7", "A58CE8"); stage(400, "FFB84D", "FFD591")
WH = mat("FFFFFF", .35, coat=.4); DARK = mat("1F2A44", .2, coat=.8); GRN = mat("33E08A", .4, emit=1.4); METAL = mat("C9D2DE", .22, .75)

# ---------- 置くだけレジ ----------
def register(x):
    r = empty((x, 0, 0)); box((4.0, 2.2, 1.0), (0, 0, .5), WH, r, .15)
    box((3.4, 1.7, .08), (0, -.05, 1.02), mat("AEBBD0", .5), r, .1)
    for y, h in ((.95, .9), (-.95, .28)): box((3.7, .16, h), (0, y, 1.0 + h / 2), WH, r, .06)
    for q in (-1, 1): box((.16, 1.9, .55), (q * 1.8, 0, 1.28), WH, r, .06)
    box((.2, .2, 1.4), (0, 1.1, 2.3), METAL, r); box((2.5, .2, 1.6), (0, 1.05, 3.5), DARK, r, .12); return r
REG = register(0); RF = Face(REG, 0, .92, 3.55, 2.3, ink=mat("7CF5C4", .4, emit=1.5), cheeks=False)
CLO = [shirt("FF6B6B", False, k=1.25), shirt("4D96FF", False, k=1.25), shirt("FFB703", False, k=1.25)]
TAGS = []
for s, b, f in CLO:
    g = empty((.42, -.16, -.1), b); box((.3, .03, .42), (0, 0, -.25), WH, g, .03); box((.2, .02, .14), (0, -.02, -.3), DARK, g, .01); line([(0, 0, -.05), (-.1, .06, .1)], .012, DARK, g); TAGS.append(g)
RING = []
for i in range(4):
    bpy.ops.mesh.primitive_torus_add(major_radius=1, minor_radius=.045, major_segments=48, minor_segments=8, location=HIDE); RING.append(fin(bpy.context.object, mat("35C9FF", .4, emit=1.2)))

# ---------- 値札とICタグ ----------
TAGX = 100; TG = empty((TAGX, 0, .5)); box((3.6, .12, 5.2), (0, 0, 2.6), WH, TG, .18)
COVER = empty((0, 0, 0), TG); box((3.6, .12, 5.2), (0, -.2, 2.6), mat("FFFDF7", .6), COVER, .18)
text("¥1,990", .82, (0, -.3, 3.5), mat("E63946", .5), COVER)
for i in range(22): box((.05 + .05 * (i * 7 % 3), .03, .9), (-1.3 + i * .125, -.28, 1.5), DARK, COVER, 0)
cyl(.16, .4, (0, -.06, 4.85), DARK, TG, .01, (math.pi / 2, 0, 0), 20)
AN = mat("E8A33D", .25, .7)
for i in range(4):
    a, b = 1.5 - i * .17, 1.9 - i * .17; line([(-a, -.1, 2.3 - b), (a, -.1, 2.3 - b), (a, -.1, 2.3 + b), (-a, -.1, 2.3 + b), (-a, -.1, 2.3 - b + .17)], .035, AN, TG)
def chip(k=1, parent=None):
    r = empty(HIDE if parent is None else (0, 0, 0), parent); r.scale = (k,) * 3
    box((1.0, .3, 1.0), (0, 0, 0), mat("27324F", .3, coat=.7), r, .1)
    for i in range(4):
        z = -.33 + i * .22
        for q in (-1, 1): box((.18, .1, .09), (q * .56, 0, z), AN, r, .02)
    return r, Face(r, 0, -.16, .06, 1.0, ink=mat("FFFFFF", .3, emit=.8))
CHIP, CHF = chip(1.35); CH2, CF2 = chip(1.6)
CO = [coin(1.5, True) for _ in range(2)]

# ---------- もやし・ペットボトル・缶詰 ----------
def moyashi():
    r = empty(HIDE); bag = mat("DFF3D0", .25, coat=.8); box((1.7, .6, 1.7), (0, 0, .95), bag, r, .28); box((1.6, .1, .2), (0, 0, 1.92), bag, r, .04)
    sp, hd = mat("FFFDF0", .5), mat("FFE066", .5)
    for i in range(9):
        x = -.62 + i * .155; z = 1.36 + .1 * math.sin(i * 2.4); line([(x, -.3, z), (x + .05, -.34, z + .22), (x + .02, -.3, z + .42)], .04, sp, r); ball(.075, (x + .02, -.32, z + .45), hd, r, seg=10)
    box((1.25, .06, .4), (0, -.3, .3), mat("2EA86B", .5), r, .05); text("もやし", .3, (0, -.35, .3), WHITE, r)
    return r, Face(r, 0, -.33, .95, 1.2)
def pet():
    r = empty(HIDE); w = mat("6FC8F5", .12, coat=1, emit=.1); cyl(.62, 1.9, (0, 0, .97), w, r, .18, v=36); cyl(.26, .35, (0, 0, 2.05), w, r, .05); cyl(.29, .26, (0, 0, 2.28), WH, r, .04)
    cyl(.635, .5, (0, 0, .5), mat("3A86FF", .4), r, .02, v=36); text("お水", .34, (0, -.65, .5), WHITE, r); return r, Face(r, 0, -.6, 1.3, 1.15)
def can():
    r = empty(HIDE); cyl(.8, 1.4, (0, 0, .72), METAL, r, .05, v=40); cyl(.815, .95, (0, 0, .72), mat("FF7F11", .4, coat=.4), r, .01, v=40)
    for z in (.06, 1.4): cyl(.84, .09, (0, 0, z), METAL, r, .03, v=40)
    return r, Face(r, 0, -.8, .78, 1.3)
MO, MOF = moyashi(); PT, PTF = pet(); CN, CNF = can(); MO2, MOF2 = moyashi(); PT2, PTF2 = pet(); CN2, CNF2 = can(); MO3, MOF3 = moyashi()
PROF = [coin(1.05, True) for _ in range(3)]
STICK = empty(HIDE); box((1.0, .05, .7), (0, 0, 0), WH, STICK, .06); box((.3, .06, .3), (0, -.03, 0), mat("27324F", .3), STICK, .03)
for i in range(2): line([(-.4 + i * .07, -.04, -.25 + i * .07), (.4 - i * .07, -.04, -.25 + i * .07), (.4 - i * .07, -.04, .25 - i * .07), (-.4 + i * .07, -.04, .25 - i * .07), (-.4 + i * .07, -.04, -.25 + i * .07)], .015, AN, STICK)
TW, TWF = chip(.8), None; TW2 = chip(.8)

# ---------- スーパーのレジ ----------
KX = 400; box((8.5, 2.2, 1.0), (KX, 0, .5), mat("2EA86B", .5, coat=.2), bevel=.12); box((8.2, 1.7, .08), (KX, 0, 1.03), mat("3A4258", .6), bevel=.02)
box((.5, .5, 2.6), (KX + 1.3, 1.0, 2.0), METAL, bevel=.08); box((1.5, .7, .8), (KX + .75, .8, 3.4), WH, bevel=.18); GUN = Face(empty((KX + .75, .8, 3.4)), 0, -.36, .05, 1.1)
BEAM = prism([(-.05, 0), (.05, 0), (.75, -2.0), (-.75, -2.0)], .05, HIDE, mat("FF2D2D", .4, emit=2.5), bevel=0)
CASH = Person("2EA86B", "5B3A29", 1.3, "FFFFFF")
GOODS = [(MO2, MOF2, 1.0), (PT2, PTF2, .9), (CN2, CNF2, 1.0), (MO3, MOF3, 1.0)]

R0 = ((0, 0, 2.1), (0, -14.0, 6.0)); R1 = ((0, 0, 1.6), (0, -11.0, 5.4)); T0 = ((TAGX, 0, 3.0), (TAGX, -14.5, 3.8)); T1 = ((TAGX, 0, 3.5), (TAGX, -11.5, 3.8)); T3 = ((TAGX + 20, 0, 1.9), (TAGX + 20, -11.5, 3.0))
M0 = ((200, 0, 1.7), (200, -11.5, 3.6)); W0 = ((300, 0, 1.9), (300, -17.0, 4.8)); K0 = ((KX, 0, 2.0), (KX, -14.0, 5.2))
ASK = at(0, 2) - .1; OPEN = at(1, 1) - .45; HIT = at(4, 0) + .75; LOSS = at(4, 1); BACK = S[6] + 1.75; BEEP = at(6, 3)
MOVES = [cut(ASK, K0), cut(S[1] - .12, T0), (OPEN, .8, T1), cut(S[2] - .12, R1), cut(S[3] - .12, T3), cut(S[4] - .12, M0), cut(S[5] - .12, W0), cut(S[6] - .12, R0), cut(BACK, K0)]
json.dump(dict(ask=ASK, open=OPEN, hit=HIT, loss=LOSS, back=BACK, beep=BEEP, ph=P, metal=at(5, 2)), open(f"{W}/events.json", "w"))
def scan(t):     # スーパー：1つずつレジを通す時刻
    return [ASK + .35, ASK + .95, ASK + 1.55] if t < S[1] else [BACK + .4, BACK + 1.1, BEEP + .05]

def update(t):
    look(*cams(t, R0, MOVES))
    # 服をまとめて置く
    first = t < ASK; wave = S[2] - .12 <= t < S[3] - .12; last = S[6] - .12 <= t < BACK
    for i, (s, b, f) in enumerate(CLO):
        a = [.12, .28, .44][i] + (S[6] if last else 0); e = ease(t, a, .45); x = -1.12 + i * 1.12
        z = 2.05 + 1.5 * (1 - e) + hop(t, a + .45, .25, .15); 
        if wave: z = 2.05 + sum(hop(t, at(2, 1) + .1 + i * .13 + k * .5, .4, .4) for k in range(4))
        show(s, first or wave or last, (x, -.25, z + .25)); b.rotation_euler = (0, .25 * (1 - e) + (.08 * math.sin(t * 7 + i) if wave else 0), 0); f.set(t, ph=i)
        TAGS[i].rotation_euler = (0, .25 * math.sin(t * 6 + i), 0); k = 1.5 if wave else 1; TAGS[i].scale = (k,) * 3
    REG.location.z = .06 * abs(math.sin(t * 9)) if first and t > 1.0 else 0; RF.set(t)
    for i, o in enumerate(RING):
        o.location = HIDE; q = 0
        if wave: q = ((t - S[2]) * .9 + i / 4) % 1; z = 1.1 + 2.2 * q
        elif S[5] - .12 <= t < S[6] - .12: q = ((t * 1.0) + i / 4) % 1
        if wave: o.location = (0, 0, z); o.rotation_euler = (0, 0, 0); o.scale = (1.1 + 1.0 * q,) * 2 + (1.0,)
        elif q: # 左右の商品に向かう電波。手前で止まる
            sd = -1 if i % 2 else 1; q2 = (t * 1.1 + (i // 2) * .5) % 1; o.location = (300 + sd * (.72 + .6 * q2), -.4, 1.35); o.rotation_euler = (0, math.pi / 2, 0); o.scale = (.3 + .35 * q2,) * 2 + (1,)
    # 値札をめくるとICタグ
    tg = S[1] - .12 <= t < S[2] - .12; TG.rotation_euler = (0, 0, .12 * math.sin(t * 2.5))
    e = ease(t, OPEN, .5); COVER.rotation_euler = (0, 0, 0); COVER.location = (5.5 * e * e, -.6 * math.sin(math.pi * e), 1.2 * e)
    if t < S[3] - .12: show(CHIP, tg and t > OPEN + .12, (TAGX, -.35, 2.8 + hop(t, OPEN + .5, .4, .35) + hop(t, OPEN + .95, .35, .2))); CHIP.rotation_euler = (0, 0, .12 * math.sin(t * 2.5))
    else: show(CHIP, False)
    CHF.set(t); CHIP.scale = (.95 if t > S[5] - .2 else 1.35,) * 3
    # タグの値段
    pr = S[3] - .12 <= t < S[4] - .12; show(CH2, pr, (TAGX + 20, 0, 1.75 + .1 * math.sin(t * 5))); CH2.rotation_euler = (0, 0, .25 * math.sin(t * 2.2)); CF2.set(t)
    for i, (o, fc) in enumerate(CO):
        a = at(3, 1) + .1 + i * .9; u = back(t, a, .35); show(o, pr and t > a, (TAGX + 20 + (-1.75 if i == 0 else 1.75), -.3, 1.0 + 3 * (1 - u) + hop(t, a + .8, .3, .2))); fc.set(t, ph=i)
    # もやしにタグを貼ると、もうけが消える
    mo = S[4] - .12 <= t < S[5] - .12; j = math.exp(-max(0, t - HIT) * 5) * math.sin((t - HIT) * 26) * .1 if t > HIT else 0
    show(MO, mo, (200, 0, .02)); MO.scale = (1.45 * (1 + j), 1.45, 1.45 * (1 - j)); MOF.set(t, sad=t > LOSS + .1)
    e = ease(t, HIT - .45, .45); show(STICK, mo and t > HIT - .5, mix((203.2, -2.5, 4.8), (200.72, -.52, 2.25), e)); STICK.rotation_euler = (0, .2 + 2 * (1 - e), 0); STICK.scale = (1.15,) * 3
    for i, (o, fc) in enumerate(PROF):
        g = t - LOSS - .1 - i * .17; k = 1 - ease(t, LOSS + .1 + i * .17, .35); show(o, mo and k > .02, (198.7 + i * 1.3, -.2, 3.75 + .1 * math.sin(t * 6 + i) + max(0, g) * 1.5)); o.scale = (1.05 * k,) * 3; o.rotation_euler = (0, 0, max(0, g) * 14); fc.set(t, sad=t > HIT, ph=i)
    # 水と金属は電波が苦手
    wm = S[5] - .12 <= t < S[6] - .12; h = hop(t, S[5] + .7, .35, .4), hop(t, S[5] + 1.0, .35, .4)
    show(PT, wm, (297.55, 0, h[0])); PT.scale = (1.35,) * 3; PTF.set(t, sad=t > at(5, 2), ph=1); show(CN, wm, (302.5, 0, h[1])); CN.scale = (1.4,) * 3; CNF.set(t, sad=t > at(5, 2), ph=2)
    for q, (r, f) in ((-1, TW), (1, TW2)): show(r, False)
    show(CHIP, wm, (300, -.1, 1.35 + .06 * math.sin(t * 7))) if wm else None
    if wm: CHIP.rotation_euler = (0, 0, .5 * math.sin(t * 3)); CHF.set(t, sad=t > at(5, 1) + .8)
    # スーパー：1つずつピッ
    kk = ASK <= t < S[1] - .12 or t >= BACK; sc_ = scan(t); GUN.set(t) if hasattr(GUN, "set") else None
    CASH.set(t, (KX - 1.7, 2.0, .25) if kk else None, .5, 0, 1, jump=max(hop(t, s, .3, .12) for s in sc_))
    fl = any(0 <= t - s < .22 for s in sc_); show(BEAM, kk and fl, (KX + .75, -.1, 3.05))
    for i, (o, fc, k) in enumerate(GOODS):
        n = keyed(t, [(sc_[0] - .5, (0,))] + [(s - .05, (m + 1,)) for m, s in enumerate(sc_)] + ([(sc_[-1] + .5, (3,))]))[0] if kk else 0
        # レジの真下(.75)で止まりながら流れる
        x = .75 + (i + 1 - n) * 2.35 * -1; show(o, kk and abs(x) < 4.6, (KX + x, -.15, 1.07 + hop(t, sc_[min(i, 2)] + .02, .3, .15))); o.scale = (k,) * 3; fc.set(t, ph=i)

run(update, dict(reg=(0, 0, 4.6), chip=(TAGX, -.4, 1.6), t0=(-1.12, -.3, 3.0), t1=(0, -.3, 3.0), t2=(1.12, -.3, 3.0), mo=(200, 0, .3), pet=(297.55, 0, 3.7), can=(302.5, 0, 3.7), gun=(KX + .75, .5, 4.1), mid=(300, 0, 2.4)))
