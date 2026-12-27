"""ギフト券。引き出しの中 → お店 → 数字 → 引き出しに戻る。
作業フォルダの名前が en なら海外版（コーヒー）、それ以外は日本版（アイス）"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../common"))
from kit import *
EN = os.path.basename(os.path.normpath(W)) == "en"
# 文の中の「きっかけ」の位置（0〜1）
P = dict(wake=.6, second=.53, turn=.64, num=.36, term=.56, back=.54) if EN else dict(wake=.5, second=.47, turn=.52, num=.36, term=.57, back=.46)
at = lambda i, k: S[i] + D[i] * k

GOLD, GOLD2 = mat("FFC21A", .28, coat=.6, emit=.12), mat("FFDE59", .3, coat=.5, emit=.15)
WOOD, WOOD2, WOOD3 = mat("B9713F", .5, coat=.2), mat("8A4F2A", .6), mat("D99A62", .55)
CREAM, RED, BLUE, GREEN = mat("FFF6E6", .5), mat("FF4F6D", .4, coat=.4), mat("3F9BFF", .4, coat=.3), mat("27B36A", .4, coat=.3)
PAPER, DARK, GREY = mat("FFFFFF", .5), mat("3A2230", .6), mat("A9A3B5", .95)
def cone(r1, r2, h, loc, m, parent=None, bevel=.03):
    bpy.ops.mesh.primitive_cone_add(radius1=r1, radius2=r2, depth=h, location=loc, vertices=40)
    return fin(bpy.context.object, m, parent, bevel)
def shut(f, on=True):
    if on:
        for e in f.eyes: e.scale = (1.25, .5, .2)

# ---------- キャラ ----------
def card():
    """下辺が原点。幅2.6・高さ1.75"""
    r = empty(); box((2.6, .14, 1.75), (0, 0, .875), RED, r, .1); box((2.36, .03, 1.51), (0, -.075, .875), mat("FF6F88", .4, coat=.4), r, .012)
    box((.24, .16, 1.76), (-.92, -.012, .875), GOLD2, r, .03)
    for q in (-1, 1): ball(.21, (-.92 + q * .2, -.1, 1.68), GOLD2, r, (1.15, .5, .75)).rotation_euler = (0, q * .45, 0)
    ball(.12, (-.92, -.16, 1.68), GOLD, r)
    text("GIFT", .42, (.3, -.1, .36), PAPER, r)
    return r, Face(r, .28, -.12, 1.16, 1.3)
def coin(r_=.5):
    r = empty(); q = (math.pi / 2, 0, 0)
    cyl(r_, .17, (0, 0, 0), GOLD, r, .05, q); cyl(r_ * .8, .2, (0, 0, 0), GOLD2, r, .02, q)
    return r, Face(r, 0, -.12, .06, r_ * 1.75)
def scoin(parent=None):
    r = empty(parent=parent); cyl(.24, .1, (0, 0, 0), GOLD, r, .025, v=24); cyl(.17, .115, (0, 0, 0), GOLD2, r, .01, v=24); return r
def product():
    """高さ約3"""
    r = empty()
    if EN:
        cone(.68, .92, 2.1, (0, 0, 1.05), PAPER, r, .05); cone(.775, .885, .95, (0, 0, 1.12), mat("C58A55", .7), r, .02)
        cyl(1.0, .16, (0, 0, 2.15), mat("5B3A29", .4, coat=.4), r, .05); cyl(.84, .24, (0, 0, 2.32), mat("5B3A29", .4, coat=.4), r, .08)
        return r, Face(r, 0, -.9, 1.22, 1.35)
    cone(.1, .72, 1.6, (0, 0, .8), mat("E3A052", .6), r, .03)
    for i in range(3): bpy.ops.mesh.primitive_torus_add(location=(0, 0, .55 + i * .38), major_radius=.32 + i * .165, minor_radius=.035); fin(bpy.context.object, mat("B97434", .6), r)
    ball(.88, (0, 0, 2.0), mat("FF9EC0", .45, coat=.3), r, (1, 1, .9), 32); ball(.68, (0, .05, 2.85), mat("FFF1D6", .45, coat=.3), r, (1, 1, .85), 32); ball(.17, (0, -.05, 3.5), mat("E8203A", .2, coat=1), r)
    for i in range(9): a = i * 2 * math.pi / 9; ball(.24, (.7 * math.cos(a), .7 * math.sin(a), 1.62), mat("FF9EC0", .45, coat=.3), r)
    return r, Face(r, 0, -.86, 2.05, 1.35)

# ---------- A: 夜の引き出し ----------
RA = empty()
box((4.4, 3.6, .15), (0, -.35, -.07), WOOD3, RA, .02)
for x in (-2.2, 2.2): box((.16, 3.6, 1.05), (x, -.35, .5), WOOD, RA)
box((4.4, .16, 1.05), (0, 1.4, .5), WOOD, RA); box((5.0, .24, 1.3), (0, -2.2, .2), WOOD, RA, .08)
ball(.24, (0, -2.45, .25), GOLD, RA)
box((6.6, 3, 3.2), (0, 3.0, 3.05), WOOD2, RA, .1); box((5.0, .2, 1.6), (0, 1.45, 2.35), WOOD, RA, .08); ball(.24, (0, 1.25, 2.35), GOLD, RA)
box((6.6, 3, 6), (0, 3.1, -3.3), WOOD2, RA, .1); box((40, 40, .2), (0, 0, -5), mat("2B2A55", .9), RA, 0)
ball(1.0, (0, .95, 1.0), mat("BFD4FF", .8), RA, (1.85, .5, .95), 32).rotation_euler = (-.7, 0, 0)     # まくら
def bunny(x, y, k, i):
    r = empty((x, y, .22 * k), RA); r.rotation_euler = (-.75, 0, 0); ball(.3 * k, (0, 0, 0), GREY, r)
    for j in range(16):
        a, b = random.uniform(0, 6.28), random.uniform(-1, 1); c = math.sqrt(1 - b * b)
        v = (.27 * k * c * math.cos(a), .27 * k * c * math.sin(a), .27 * k * b)
        if v[1] > -.12 * k: ball(.1 * k, v, GREY, r, seg=10)
    return r, Face(r, 0, -.29 * k, .03, .62 * k)
BUN = [bunny(-1.72, -.75, 1.1, 0), bunny(1.72, -.95, 1.0, 1), bunny(1.8, -.2, .7, 2)]
def key():
    r = empty((-.95, -1.35, .06), RA); r.rotation_euler = (0, 0, .5); m = mat("C9CEDA", .25, coat=.8)
    bpy.ops.mesh.primitive_torus_add(location=(0, 0, 0), major_radius=.15, minor_radius=.05); fin(bpy.context.object, m, r)
    box((.55, .09, .07), (.42, 0, 0), m, r, .02); box((.07, .16, .07), (.6, -.08, 0), m, r, .02); box((.07, .13, .07), (.47, -.07, 0), m, r, .02)
key()
PEN = empty((.55, -1.35, .1), RA); PEN.rotation_euler = (0, 0, -.18)
cyl(.075, 1.1, (0, 0, 0), mat("3FC6B8", .4, coat=.3), PEN, .01, (0, math.pi / 2, 0), 12); cyl(.08, .14, (-.6, 0, 0), PINK, PEN, .02, (0, math.pi / 2, 0), 12)
CA, CAF = card()
ZZ = [text("Z", s, HIDE, mat("BFE3FF", .4, emit=.9)) for s in (.5, .5, .5)]
QM = text("?", 1.0, HIDE, mat("FFE03A", .4, emit=.8))

# ---------- B: お店 ----------
XB = 60; RB = empty((XB, 0, 0))
box((60, 60, .3), (0, 8, -.15), mat("6CC9B2", .8), RB, 0); cyl(4.6, .08, (0, 1.3, .02), mat("A5E2CF", .8), RB, .02); box((60, .3, 40), (0, 15, 10), mat("8CCBFF", .8, emit=.25), RB, 0)
SHP = empty((0, 3.2, 0), RB)
box((3.7, 2.2, 3.0), (0, 0, 1.5), CREAM, SHP, .12); box((1.15, .1, 1.05), (0, -1.09, .52), DARK, SHP, .04)
for q in (-1, 1): box((.14, .2, 1.15), (q * .62, -1.12, .57), WOOD, SHP, .03)
box((1.4, .2, .14), (0, -1.12, 1.14), WOOD, SHP, .03)
for i in range(7):
    o = box((.56, 1.0, .13), (-1.68 + i * .56, -1.35, 2.86), RED if i % 2 == 0 else PAPER, SHP, .05); o.rotation_euler = (.42, 0, 0)
box((2.3, .3, .72), (0, -.6, 3.45), BLUE, SHP, .1); text("SHOP", .56, (0, -.78, 3.45), PAPER, SHP)
SHF = Face(SHP, 0, -1.16, 1.9, 1.75)
ARM = []
for q in (-1, 1):     # 力こぶ
    a = empty((q * 1.8, -.4, 1.35), SHP); ARM.append(a)
    ball(.34, (q * .3, 0, 0), CREAM, a, (1.5, 1, .9)); ball(.36, (q * .5, 0, .2), CREAM, a); ball(.27, (q * .8, 0, .45), CREAM, a, (.85, .9, 1.6)); ball(.32, (q * .72, 0, .98), RED, a)
def tray(x, m):
    r = empty((x, -.2, 0), RB); box((1.9, 1.3, .1), (0, 0, .06), m, r)
    for y in (-.6, .6): box((1.9, .1, .62), (0, y, .33), m, r)
    for q in (-.9, .9): box((.1, 1.3, .62), (q, 0, .33), m, r)
    return r
TB, TG = tray(-1.2, BLUE), tray(1.2, GREEN)
LID = empty((0, .62, .66), TG); box((1.96, 1.36, .1), (0, -.62, .03), mat("1E8F54", .4, coat=.3), LID)
LK = empty((0, -1.33, -.02), LID); box((.42, .16, .36), (0, 0, -.06), GOLD, LK, .06); ball(.06, (0, -.09, -.04), DARK, LK)
bpy.ops.mesh.primitive_torus_add(location=(0, 0, .14), rotation=(math.pi / 2, 0, 0), major_radius=.13, minor_radius=.04); fin(bpy.context.object, mat("C9CEDA", .3, coat=.5), LK)
CAL = empty((0, 1.5, 0), RB); box((1.7, .12, 1.6), (0, .02, .82), PAPER, CAL, .05); box((1.72, .16, .4), (0, 0, 1.46), RED, CAL, .05)
box((.12, .1, .8), (0, .05, -.38), WOOD, CAL, .02); box((.9, .5, .08), (0, .05, -.72), WOOD, CAL, .02)
MON = [text(str(i + 1), .95, (0, -.06, .72), DARK, CAL) for i in range(12)]
PG = empty((0, -.1, 1.28), CAL); box((1.6, .02, 1.15), (0, 0, -.58), PAPER, PG, .005)
CB, CBF = card(); CO, COF = coin(.52)
PR, PRF = product()
ROPE = [ball(.07, HIDE, mat("FF3D7F", .4, emit=.5), seg=12) for _ in range(20)]
SC = [scoin(RB) for _ in range(9)]
SLOT = [(-.6 + (i % 4) * .4, .3 - (i // 4) * .5, .17) if i < 8 else (.1, .1, .29) for i in range(9)]
MAN = empty((-1.75, .2, 0), RB); ball(.42, (0, 0, .5), mat("8338EC", .5), MAN, (1, .85, 1.15), 32); ball(.42, (0, 0, 1.2), mat("FFCF9E", .5), MAN, seg=32)
ball(.45, (0, .07, 1.3), mat("5B3A29", .6), MAN, (1, .97, .92), 32); MF = Face(MAN, 0, -.385, 1.18, .95)
for q in (-1, 1): ball(.14, (q * .19, -.05, .09), mat("22304F", .5), MAN, (1, 1.4, .7))

# ---------- C: 数字 ----------
XC = 120; RC = empty((XC, 0, 0))
C1, C2_ = (mat("BFE6D2", .8), mat("9AD6B9", .8)) if EN else (mat("FFE0B8", .8), mat("FFC98F", .8))
box((60, 60, .3), (0, 8, -.15), C1, RC, 0); box((60, .3, 40), (0, 11, 10), C2_, RC, 0)
PB, PBF = product(); PB.parent = RC
RAIN = []
for i in range(120):     # 足もとから積み上がる
    a = i * 2.399963; q = random.uniform(.75, 1.95 - .22 * (i // 24)); RAIN.append((scoin(RC), (q * math.cos(a), -.1 + q * .75 * math.sin(a), .06 + .11 * (i // 24) + random.uniform(0, .05)), a))

# ---------- 光 ----------
LT = []
for a in (((-4, -5, 8), (0, 0, 0), 4), ((5, -3, 7), (0, 1, 0), 4)): area(*a, 100, (1, 1, 1)); LT.append((bpy.context.scene.collection.objects[-1], a[0]))

# ---------- カメラ（場面ごとにカット。始まり→終わりへゆっくり寄る） ----------
def tr(x, c): return tuple((p[0] + x, p[1], p[2]) for p in c)
A0 = ((0, -.35, .75), (0, -6.6, 8.2)); A1 = ((.1, -.2, .85), (.1, -5.7, 7.1))
WAKE, BACK = at(0, P["wake"]), at(6, P["back"]); SEC, TURN = at(2, P["second"]), at(3, P["turn"])
SHOTS = [(0, WAKE, A0, A0), (WAKE, S[1] - .12, A0, A1),
    (S[1] - .12, S[2] - .12, tr(XB, ((0, 1.6, 1.75), (0, -11.5, 6.2))), tr(XB, ((0, 1.7, 1.75), (0, -10.4, 5.4)))),
    (S[2] - .12, S[3] - .12, tr(XB, ((0, -.35, .8), (0, -9.2, 6.4))), tr(XB, ((-.05, -.35, .8), (-.4, -8.6, 5.9)))),
    (S[3] - .12, S[4] - .12, tr(XB, ((0, .1, .95), (.3, -9.4, 6.6))), tr(XB, ((.05, .1, .95), (.5, -8.9, 6.1)))),
    (S[4] - .12, S[5] - .12, tr(XC, ((0, 0, 1.9), (0, -10.2, 2.9))), tr(XC, ((0, 0, 1.75), (0, -11.8, 4.2)))),
    (S[5] - .12, S[6] - .12, tr(XB, ((0, 1.6, 1.75), (-.6, -11.6, 5.4))), tr(XB, ((0, 1.7, 1.75), (.3, -10.8, 5.0)))),
    (S[6] - .12, BACK - .08, tr(XB, ((0, 2, 1.9), (0, -11.6, 2.8))), tr(XB, ((0, 2, 2.0), (0, -10.8, 2.0)))),
    (BACK - .08, END + 1, A1, A0)]
def shot(t): return next(s for s in SHOTS if s[0] <= t < s[1])

INN = at(1, .5); OUTC = at(1, .64); TUG = at(2, .1); HOPS = [TURN + .1 + i * (S[4] - .45 - TURN - .1) / 6 for i in range(7)]
R0, R1 = at(4, P["num"] - .06), at(4, .82); IN5, OUT5 = at(5, .28), at(5, .4)
json.dump(dict(wake=WAKE, back=BACK, sec=SEC, turn=TURN, inn=INN, outc=OUTC, tug=TUG, hops=HOPS, r0=R0, r1=R1, in5=IN5, out5=OUT5, term=at(5, P["term"]), num=at(4, P["num"])), open(f"{W}/events.json", "w"))
NZ = round(END / 2.1)     # いびきの回数（つなぎ目でぴったり合う）
BL, GL = Vector((-1.2, -.2, 0)), Vector((1.2, -.2, 0))

def arc(a, b, k, h): return tuple(p + (q - p) * k for p, q in zip(a, b))[:2] + (a[2] + (b[2] - a[2]) * k + h * 4 * k * (1 - k),)
def update(t):
    s = shot(t); k = (t - s[0]) / (s[1] - s[0])
    look(*(mix(s[2][i], s[3][i], ease(k, 0, 1) if s[0] else 0) for i in (0, 1)))
    if s is SHOTS[-1]: k = ease(t, BACK, (END - BACK) * .75); look(*(mix(A1[i], A0[i], k) for i in (0, 1)))
    inA = s[2][0][0] < 20; ox = 0 if inA else XB if s[2][0][0] < 90 else XC
    bg.inputs[0].default_value = (.32, .38, .8, 1) if inA else (.8, .88, 1, 1); bg.inputs[1].default_value = .42 if inA else .6
    for i, (o, p) in enumerate(LT):
        o.location = (p[0] + ox, p[1], p[2]); o.data.energy = ((620, 90) if inA else (760, 400))[i]
        o.data.color = ((1, .82, .6) if inA else (1, .95, .88)) if i == 0 else ((.55, .65, 1) if inA else (.88, .94, 1))
    # --- A
    if inA:
        ph = (t / END * NZ) % 1; br = math.sin(2 * math.pi * ph); awake = WAKE <= t < S[1]
        CA.location = (0, -.55, .2 + hop(t, WAKE, .4, .55)); CA.rotation_euler = (-.8, .05 if not awake else .05 + .06 * math.sin((t - WAKE) * 9) * math.exp(-(t - WAKE) * 2), 0)
        u = 1 + (.03 * br if not awake else 0); CA.scale = (1.12 / math.sqrt(u), 1.12, 1.12 * u)
        CAF.set(t, sad=awake, ph=1)
        if awake:
            for e in CAF.eyes: e.scale = (1.25, .5, 1.5)
        else: shut(CAF)
        for i, z in enumerate(ZZ):
            q = (ph + i / 3) % 1; z.location = (1.2 + .5 * q + .12 * math.sin(q * 7), .3 + .5 * q, 1.9 + 1.5 * q) if not awake else HIDE
            z.rotation_euler = (.75, .2 * math.sin(q * 6), 0); z.scale = (.35 + .85 * q,) * 3
            if q > .88: z.scale = (max(.01, 1.1 * (1 - q) / .12),) * 3
        QM.location = (1.62, .3, 1.85 + .1 * math.sin(t * 7)) if awake else HIDE; QM.rotation_euler = (.75, .15 * math.sin(t * 6), 0); QM.scale = (max(.01, back(t, WAKE + .1, .3)),) * 3
        for i, (b, f) in enumerate(BUN):
            b.location.z = .26 + hop(t, WAKE + .05 + i * .1, .35, .35); f.set(t, ph=i); shut(f, not awake)
    # --- B
    s1, s2, s3, s5, s6 = (S[i] - .12 <= t < S[i + 1] - .12 if i < 6 else t >= S[6] - .12 for i in (1, 2, 3, 5, 6))
    if ox == XB:
        TB.location, TG.location = (BL, GL) if s2 or s3 else (Vector(HIDE), Vector(HIDE)); CAL.location = (-1.15, 1.6, .75) if s3 else HIDE
        MAN.location = (-1.85, .2, hop(t, S[1], .35, .25) + hop(t, OUTC + .45, .35, .25)) if s1 else (-1.85, .2, hop(t, OUT5 + .5, .35, .3)) if s5 else HIDE
        MF.set(t, ph=2); MAN.rotation_euler = (0, 0, .5)
        q = max(math.exp(-(t - INN) * 7) * math.sin((t - INN) * 20) if t > INN and s1 else 0, math.exp(-(t - IN5) * 7) * math.sin((t - IN5) * 20) if t > IN5 and s5 else 0, key=abs) * .13
        fl = back(t, S[6] + .1, .35) if s6 else 0; g = 1 + .1 * fl + (.025 * math.sin(t * 13) if s6 and t > S[6] + .4 else 0)
        SHP.scale = (g * (1 + q), g * (1 + q), g * (1 - q)); SHP.location.y = 3.2 if not (s2 or s3) else 6.5
        SHF.set(t, ph=1)
        for i, a in enumerate(ARM): a.scale = (max(.01, fl),) * 3; a.rotation_euler = (0, (-1, 1)[i] * .16 * math.sin(t * 13), 0)
        # 主役のコイン
        rest = Vector((-1.2, -.2, .78)); cs = 1.0; ry = 0; CO.rotation_euler = (0, 0, 0); sad = False
        if s1:
            e = ease(t, INN - .7, .7); p = arc((-1.25, -.35, 1.35 + .1 * abs(math.sin(t * 8))), (0, 2.0, .6), e, 1.5); cs = 1.1 - .55 * e; ry = 2 * math.pi * e
            if t > INN: p = HIDE
        elif s2:
            e = ease(t, TUG, .45) - back(t, TUG + .6, .3) * (t > TUG + .6); p = (rest[0] + 1.25 * e, rest[1], rest[2] + .75 * e); sad = t > TUG + .55
            if t > TUG + .9: p = (rest[0] + .035 * math.sin(t * 9), rest[1], rest[2])
        elif s3:
            h = HOPS[-1]; e = ease(t, h, .4); p = arc(rest, (1.2, -.2, .78), e, 1.1); ry = 2 * math.pi * e; sad = t < TURN
        elif s5:
            e = ease(t, IN5 - .75, .75); p = arc((-1.0, -1.3, .75), (0, 2.0, .6), e, 1.7); cs = 1.15 - .55 * e; ry = 2 * math.pi * e
            if t > IN5: p = HIDE
        else: p = HIDE
        CO.location = (p[0] + XB, p[1], p[2]); CO.scale = (cs,) * 3; CO.rotation_euler = (0, 0, ry); COF.set(t, sad=sad, ph=.5)
        # ギフト券
        CB.rotation_euler = (-.12, 0, 0); CB.scale = (.5,) * 3; sl = False
        if s1: e = ease(t, OUTC, .5); c = arc((0, 2.0, .3), (.55, -.9, 0), e, 1.5) if t > OUTC else HIDE; CB.scale = (.62 * max(.3, e),) * 3
        elif s2: c = (0, -2.0, hop(t, SEC, .35, .3)); CB.scale = (.62,) * 3
        elif s3: c = (-.02, -2.1, 0); sl = t > S[3] + .3; CB.rotation_euler = (-.12 - .5 * ease(t, S[3], .4), .05 * math.sin(t * 3), 0); CB.scale = (.62,) * 3
        else: c = HIDE
        CB.location = (c[0] + XB, c[1], c[2]); CBF.set(t, ph=1); shut(CBF, sl)
        # 約束のひも
        a, b = Vector(CO.location) + Vector((.1, -.15, -.3)), Vector(CB.location) + Vector((-.5, -.1, 1.02))
        for i, o in enumerate(ROPE):
            u = (i + .5) / 20; tight = s2 and TUG + .3 < t < TUG + .75
            v = a.lerp(b, u) + Vector((0, -.25 * math.sin(math.pi * u), (.0 if tight else -.15) * math.sin(math.pi * u)))
            gone = ease(t, TURN - .35 + abs(u - .5) * .5, .2) if s3 else 0
            o.location = v + Vector((0, 0, -.8 * gone)) if s2 or (s3 and gone < 1) else HIDE
            o.scale = ((1 - gone) * (1.25 + .75 * max(0, math.sin(t * 9 - i * .5)) if s2 and t > SEC else 1.25) + .01,) * 3
        LID.rotation_euler = (-1.9 * back(t, TURN - .15, .35) if s3 else 0, 0, 0); LK.location.x = .06 * math.sin(t * 40) * (s2 and TUG + .3 < t < TUG + .8)
        LK.scale = (max(.01, 1 - ease(t, TURN - .3, .15)) if s3 else 1,) * 3
        # 小さなコインが少しずつ移る（2枚は残る）
        for i, o in enumerate(SC):
            x, y, z = SLOT[i]; a = (-1.2 + x, -.2 + y, z); j = i - 3
            e = ease(t, HOPS[j], .4) if s3 and 0 <= j < 6 else 0
            o.location = arc(a, (1.2 + x, -.2 + y, z), e, 1.3) if s2 or s3 else HIDE; o.rotation_euler = (2 * math.pi * e, 0, 0)
        n = (t - S[3] - .1) / .22; m = int(cl(n / 20) * 20) if s3 else 0; fr = n - int(n) if s3 and 0 < n < 20 else 0
        for i, o in enumerate(MON): o.hide_render = i != (m + 3) % 12
        PG.rotation_euler = (-2.7 * fr, 0, 0); PG.scale = (1 if fr > .05 else .01,) * 3
        # 商品
        if s5 and t > OUT5: e = ease(t, OUT5, .6); PR.location = arc((XB, 2.0, 0), (XB + .55, -1.0, 0), e, .9); PR.scale = (.18 + .32 * e,) * 3; PR.location.z += hop(t, OUT5 + .7, .35, .2)
        else: PR.location = HIDE
        PRF.set(t, ph=3)
    # --- C
    if ox == XC:
        b = back(t, S[4] - .1, .4); j = .04 * math.sin(t * 15) * (R0 < t < R1)
        PB.scale = (b * (1 + j), b * (1 + j), b * (1 - j)); PB.location = (0, 0, .25 * abs(math.sin((t - R1) * 7)) * (t > R1)); PBF.set(t, ph=2)
        for i, (o, p, a) in enumerate(RAIN):
            t1 = R0 + (R1 - R0) * (i / len(RAIN)) ** .85; e = cl((t - t1 + .45) / .45)
            o.location = (p[0], p[1], p[2] + 7 * (1 - e * e)) if e > 0 else HIDE; o.rotation_euler = (5 * (1 - e) + .12 * math.sin(a * 3), 3 * (1 - e) + .12 * math.cos(a * 5), 0)

run(update, dict(q=(1.4, .3, 2.6), card=(0, -.2, 2.2), blue=(XB - 1.2, -.85, .35), green=(XB + 1.2, -.85, .35), rope=(XB - .55, -1.3, .75), door=(XB, 1.9, .6), man=(XB - 1.8, 0, 2.0), prod=(XB + .55, -1, 1.8), cal=(XB, 1.5, 1.9), top=(XC, 0, 3.6)))
