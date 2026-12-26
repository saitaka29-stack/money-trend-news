"""カニカマ誕生。A＝カニカマの舞台、B＝人工クラゲの研究所、C＝かまぼこの工場"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../common"))
from kit import *
A_, B_, C_ = empty(), empty(), empty()
RED, SHW = mat("FF4034", .35, coat=.4), mat("FFFFFF", .45, emit=.08)

def kanikama(parent, face=True):
    o = empty(parent=parent)
    box((1.25, .62, 2.5), (0, .16, 1.27), RED, o, .28)                       # 赤い皮（背中と横）
    for i in range(9):                                                      # 白いすじの束。上の端はほぐれて広がる
        x = -.48 + i * .12; y = -.12 - .3 * math.sqrt(max(0, 1 - (x / .62) ** 2)); h = 2.62 + .13 * math.sin(i * 2.4)
        line([(x, y, .1), (x, y, h - .35), (x * 1.18, y, h - .1), (x * 1.42, y - .02, h + .12)], .085, RED if i in (0, 1, 7, 8) else SHW if i != 4 else mat("FFE3DE", .5, emit=.08), o)
    for i in range(6): x = -.42 + i * .168; line([(x, .05, 2.3), (x * 1.2, .08, 2.62), (x * 1.5, .16, 2.86 + .06 * math.sin(i * 3))], .085, RED if i % 2 else SHW, o)
    return o, (Face(o, 0, -.5, 1.62, 1.3) if face else None)
def crab(parent):
    o = empty(parent=parent); ball(.8, (0, 0, .85), RED, o, (1.25, .8, .8), 32); cs = []
    for q in (-1, 1):
        cyl(.05, .4, (q * .3, -.15, 1.55), RED, o)
        for i in range(3): line([(q * .75, 0, .75 - i * .12), (q * (1.25 + .06 * i), -.1, .72 - i * .15), (q * (1.4 - .05 * i), -.15, .1)], .07, RED, o)
        c = empty((q * 1.2, -.3, 1.25), o); cs.append(c); line([(-q * .35, .1, -.3), (0, 0, 0)], .1, RED, c)
        ball(.27, (0, 0, .2), RED, c, (1.1, .7, 1))
        for r in (-1, 1): prism([(r * .03, .25), (r * .3, .22), (r * .4, .5), (r * .1, .92), (r * .17, .55)][::r], .3, (0, 0, 0), RED, c, .05)
    f = Face(o, 0, -.62, .95, 1.3)
    for e, q in zip(f.eyes, (-1, 1)): e.location = (q * .3, -.22, 1.8); 
    for q in (-1, 1): ball(.17, (q * .3, -.12, 1.8), SHW, o)
    for e in f.eyes: e.location.y = -.27
    return o, f, cs
def jelly(parent):
    o = empty(parent=parent); m = bpy.data.materials.new("j"); m.use_nodes = True; b = next(n for n in m.node_tree.nodes if n.type == "BSDF_PRINCIPLED").inputs
    b["Roughness"].default_value = .12; b["Coat Weight"].default_value = 1; b["Emission Strength"].default_value = .15
    ball(.95, (0, 0, 1.3), m, o, (1, .85, .8), 32)
    for i in range(9): a = i * 2 * math.pi / 9 + .17; ball(.24, (.76 * math.cos(a), .62 * math.sin(a), .95), m, o, seg=14)
    for x, y in ((-.55, -.2), (-.2, -.4), (.2, -.4), (.55, -.2), (0, .1)): line([(x + .1 * math.sin(k * 1.3 + x * 5), y, .95 - k * .09) for k in range(11)], .085, m, o)
    def col(k):
        c = mix(srgb("A9E4FF"), srgb("7A4B2C"), k); b["Base Color"].default_value = c; b["Emission Color"].default_value = c
    col(0); return o, Face(o, 0, -.79, 1.32, 1.5), col

# ---------- A ----------
RAY = [backdrop(A_, "4FC3E8", "74D3F0", "A5E6F5"), backdrop(B_, "A88BF0", "B9A1F5", "D9CBFF"), backdrop(C_, "FFC83D", "FFD768", "FFE29A")]
KA, KF = kanikama(A_); CA, CF, CC = crab(A_); JA, JF, JC = jelly(A_)
MINI = [kanikama(A_) for _ in range(6)]; SA = [star(A_) for _ in range(12)]

# ---------- B 研究所 ----------
DOC, DB, DF, DH, DM = person(B_, "2F80ED", "E8E8EE", glasses=True, coat=True)
WD = mat("C98B52", .6)
box((6.6, 1.8, .25), (0, 0, 1.5), WD, B_, .06); [box((.25, 1.4, 1.4), (x, 0, .7), WD, B_, .03) for x in (-2.9, 2.9)]
def flask(x, y, c, k=1):
    cyl(.32 * k, .5 * k, (x, y, 1.63 + .25 * k), mat(c, .2, emit=.25, coat=1), B_, .12); cyl(.12 * k, .4 * k, (x, y, 1.63 + .65 * k), mat("E9FBFF", .1, emit=.2), B_, .03); cyl(.16 * k, .06, (x, y, 1.63 + .86 * k), SHW, B_)
flask(-2.7, .35, "FF6FA3"); flask(-2.15, .5, "5BE08A", .8); flask(2.75, .45, "FFC533", 1.1)
box((3.2, .3, .14), (0, 8, 5.2), WD, B_); 
for i in range(6): cyl(.18, .5 + .12 * (i % 3), (-1.3 + i * .52, 8, 5.5), mat(("FF6FA3", "5BE08A", "4FC3E8", "FFC533")[i % 4], .3, emit=.3), B_)
JB, JBF, JBC = jelly(B_)
SOY = empty(parent=B_); sm = mat("3A1D12", .2, coat=1); cyl(.42, 1.0, (0, 0, 0), sm, SOY, .12); cyl(.2, .35, (0, 0, .62), RED, SOY, .05); prism([(-.1, 0), (.1, 0), (.1, .1), (-.35, .16)], .16, (-.1, 0, .72), RED, SOY, .02); box((.66, .06, .5), (0, -.4, -.05), SHW, SOY, .02)
SOF = Face(SOY, 0, -.45, -.02, .8)
DROP = [ball(.12, HIDE, sm, B_, (1, 1, 1.4), 12) for _ in range(12)]
KNF = empty(parent=B_); box((1.5, .06, .55), (0, 0, .28), mat("E6EDF5", .2, .3), KNF, .02); box((.75, .14, .26), (1.1, 0, .42), mat("5B3A29", .6), KNF, .06)
STR = [box((.9, .12, .12), HIDE, mat("FFE9E2", .5, emit=.1) if i % 3 else mat("FFB3A6", .5), B_, .04) for i in range(20)]
BRD = box((2.7, 1.3, .1), HIDE, mat("F3D9A8", .6), B_, .04)
CB, CBF, CBC = crab(B_); SB = [star(B_) for _ in range(12)]

# ---------- C 工場 ----------
MCH = empty(parent=C_); BL = mat("2F80ED", .3, coat=.5)
box((2.9, 1.8, 2.9), (0, .3, 1.75), BL, MCH, .25); box((3.1, 2.0, .35), (0, .3, .2), mat("1E4F9C", .5), MCH, .1); prism([(-.5, 0), (.5, 0), (1.0, .7), (-1.0, .7)], 1.5, (0, .3, 3.15), mat("FF8A1F", .4), MCH, .05)
MF = Face(MCH, 0, -.62, 2.35, 2.0); box((1.5, .1, 1.0), (0, -.6, 1.0), mat("173A73", .7), MCH, .08); text("カニカマ製造機", .3, (0, -.64, 2.93), SHW, MCH)
def kamaboko(parent):
    o = empty(parent=parent); n = 20
    arc = lambda r: [(r * math.cos(math.pi * i / n), r * .95 * math.sin(math.pi * i / n)) for i in range(n + 1)]
    prism(arc(.85), .8, (0, .05, .15), mat("FF8FB0", .4), o, .05); prism(arc(.72), .8, (0, 0, .15), SHW, o, .03); box((1.9, .95, .15), (0, .05, .075), WD, o, .03)
    return o, Face(o, 0, -.42, .55, 1.1)
KB, KBF = kamaboko(C_); KC, KCF = kanikama(C_); CS = [star(C_) for _ in range(12)]
BIN = empty(parent=C_); gm = mat("6B7B8C", .5, coat=.2); cyl(.95, 1.9, (0, 0, .95), gm, BIN, .08); cyl(1.05, .14, (0, 0, 1.9), mat("8FA0B2", .4), BIN)
for i in range(-2, 3): box((.07, .06, 1.4), (i * .33, -.96 + .07 * i * i * .9, .9), mat("566472", .6), BIN, .01)
JD, JDF, JDC = jelly(C_); JDC(.75); CD, CDF, CDC = crab(C_); QM = text("？", 2.2, HIDE, mat("FF3D7F", .4, emit=.4), C_)
D2, DB2, DF2, DH2, _ = person(C_, "2F80ED", "E8E8EE", glasses=True, coat=True)
lights()

# ---------- 時間 ----------
JIN = S[0] + D[0] * .46; LAB = S[1] - .12; BORN = S[1] + D[1] * .55; SOYT = S[2] + D[2] * .12; MELT = S[2] + D[2] * .48; FAIL = S[2] + D[2] * .74
CHOP = S[3] + .3; EAT = S[3] + D[3] * .42; IDEA = S[3] + D[3] * .74; FAC = S[4] - .12; INTO = S[4] + D[4] * .22; OUT = S[4] + D[4] * .66
TRASH = S[5] - .12; SAVE = S[5] + D[5] * .16; QUE = S[5] + D[5] * .42; CRB = S[5] + D[5] * .72; HOME = S[6] - .12; TURN = S[6] + D[6] * .2; HIT = S[6] + D[6] * .53
json.dump(dict(jin=JIN, lab=LAB, born=BORN, soy=SOYT, melt=MELT, fail=FAIL, chop=CHOP, eat=EAT, idea=IDEA, fac=FAC, into=INTO, out=OUT, trash=TRASH, save=SAVE, que=QUE, crb=CRB, home=HOME, turn=TURN, hit=HIT), open(f"{W}/events.json", "w"))
C0 = ((0, 0, 2.55), (0, -13.6, 3.6)); CL = ((0, 0, 2.7), (0, -13.2, 4.6)); TB = 1.63
OFF = (0, 0, 0)

def update(t):
    st = "A" if t < LAB or t >= HOME else "B" if t < FAC else "C"
    stages(st, dict(A=A_, B=B_, C=C_))
    for r in RAY: r.rotation_euler = (0, (t - END if t >= HOME else t) * .06, 0)
    wob = math.sin(t * 5)
    if st == "A":
        end = t >= HOME; tt = t - END if end else t; b2 = abs(math.sin(tt * math.pi * 2))       # 0.5秒で1回はねる
        jx = ease(t, JIN, .3) if not end else 0
        look(*(cams(t, ((0, 0, 1.9), (0, -10.2, 2.7)), [(TURN + .5, .7, C0)]) if end else C0))
        tn = ease(t, TURN, .7) if end else 1; sw = tn >= .5
        x = -.35 + 1.5 * jx if not end else -.35 * ease(t, HIT, .4)
        KA.location = (x, 0, .12 * b2 * (1 - jx) + (hop(t, JIN + .25, .4, .5) + hop(t, HIT, .4, .8))); KA.scale = (1.42,) * 3 if sw else OFF; KA.rotation_euler = (0, .06 * math.sin(tt * math.pi * 2), 2 * math.pi * (tn if end else 0)); KF.set(tt % END, ph=1)
        cx = 1.6 + 5 * (ease(t, JIN - .1, .35) if not end else 1 - back(t, HIT, .5) if t > HIT else 1)
        CA.location = (cx, -1.6, .1 * abs(math.sin(tt * math.pi * 2 + .8))); CA.scale = (.74,) * 3; CF.set(tt % END, ph=2)
        for c, q in zip(CC, (-1, 1)): c.rotation_euler = (0, q * .25 + .25 * math.sin(tt * math.pi * 4), 0)
        if end: JA.location = (0, 0, .1 * b2); JA.scale = (1.6,) * 3 if not sw else OFF; JA.rotation_euler = (0, 0, 2 * math.pi * tn); JC(.6)
        else:
            e = grow(t, JIN + .1, .45); JC(0); JA.location = (-1.35, -.4, 6 * (1 - min(1, e)) + .15 * abs(math.sin(t * 6)) + .35); JA.scale = (1.35 + .05 * wob, 1.35, 1.35 - .05 * wob) if t > JIN + .1 else OFF; JA.rotation_euler = (0, .08 * wob, 0)
        JF.set(t, sad=end)
        for i, (m, f) in enumerate(MINI):
            k = 1 - ease(t, JIN - .15 + i * .03, .25) if not end else grow(t, HIT + .1 + i * .07); p = ((-2.35, 2.6), (2.35, 2.6), (-1.5, 4.6), (1.5, 4.6), (-3.0, 5.6), (3.0, 5.6))[i]
            m.location = (p[0], p[1], .35 * abs(math.sin(tt * math.pi * 2 + i))); m.scale = (max(0, k) * .85,) * 3; f.set(tt % END, ph=i)
        burst(SA, t, TURN + .35 if end and t < HIT else HIT + .1, (0, -1.5, 2.2), 2.1, 2.4)
    elif st == "B":
        look(*cams(t, CL, [(S[2] - .1, .6, ((.1, 0, 2.7), (.1, -11.8, 4.3))), (S[3] - .1, .5, ((0, 0, 2.75), (0, -11.8, 5.0)))]))
        a = t >= S[3] - .02                                               # 3文目からは切る場面
        DOC.location = (-1.45 if not a else -1.5, 1.35, .55); DOC.scale = (1.35,) * 3
        hp = hop(t, BORN, .4, .3) + hop(t, IDEA, .4, .45) + hop(t, IDEA + .42, .35, .3); shock = FAIL < t < S[3]
        DB.location = (.04 * math.sin(t * 45) if shock else 0, 0, hp + .02 * wob); DF.set(t, sad=MELT < t < IDEA and not (EAT + .5 < t), ph=1)
        up = max(ease(t, BORN - .1, .2) * (1 - ease(t, S[2], .3)), ease(t, IDEA, .2)) if t < IDEA + 9 else 0
        for q, h in zip((-1, 1), DH): h.location = Vector((q * .62, -.45, 1.15 + .06 * math.sin(t * 9 + q))).lerp(Vector((q * .8, -.3, 1.95 + .1 * math.sin(t * 14))), up)
        # クラゲ
        ml = ease(t, MELT, .8); g = grow(t, BORN, .5)
        JB.location = (1.1, -.25, TB + (.12 * abs(math.sin(t * 5)) + .1) * (1 - ml) + (1.2 * math.sin(math.pi * cl((t - BORN) / .5)) if t < BORN + .5 else 0))
        k = 1.12 * g; j = .06 * math.sin(t * 12); JB.scale = (k * (1 + .35 * ml + j), k * (1 + .2 * ml), k * (1 - .58 * ml - j)) if not a and g > 0 else OFF; JBC(ease(t, SOYT + .55, 1.2)); JBF.set(t, sad=t > SOYT + .4, ph=2)
        # しょうゆ
        s = ease(t, SOYT - .3, .4) * (1 - ease(t, FAIL, .4)); SOY.location = (1.95 + 3 * (1 - s), -.4, 4.35 + 1.5 * (1 - s)); SOY.rotation_euler = (0, -1.9 * ease(t, SOYT, .35) * s, 0); SOY.scale = (1.05,) * 3; SOF.set(t, ph=3)
        for i, d in enumerate(DROP):
            u = t - SOYT - .3 - i * .09; z = 4.0 - 7 * u * u; d.location = (1.15 + .12 * math.sin(i * 2.3), -.5, z) if u > 0 and z > TB + .7 else HIDE
        # トントン切る
        BRD.location = (1.1, -.35, TB + .05) if a else HIDE; n = 5; per = (EAT - CHOP - .25) / n; u = (t - CHOP) / per; vis = a and t < EAT - .05
        ck = cl(u / n); KNF.location = (.4 + 1.5 * ck + .5, -.95, TB + .15 + .9 * abs(math.cos(math.pi * u))) if vis else HIDE; KNF.rotation_euler = (0, 0, .5)
        for i, o in enumerate(STR):
            r = random.Random(i); on = a and ck * 20 >= i; pile = Vector((1.1 + r.uniform(-.7, .7), -.35 + r.uniform(-.3, .3), TB + .16 + .035 * i))
            pop_ = hop(t, CHOP + per * n * i / 20, .3, .5) + hop(t, IDEA + .1, .3, .15); o.rotation_euler = (0, r.uniform(-.15, .15), r.uniform(-.7, .7)); o.location = pile + Vector((0, 0, pop_)) if on else HIDE
            if i == 19 and t > EAT:                                          # 1本食べる
                e = ease(t, EAT, .5); o.location = pile.lerp(Vector((-1.5, .35, 2.7)), e) + Vector((0, 0, 1.0 * math.sin(math.pi * e))) if e < 1 else HIDE
        if a and ck < 1: JB.scale = tuple(v * (1 - ck) for v in (1.5, 1.2, .4)); JB.location = (1.1 + .5 * ck, -.3, TB + .1); JBC(1); JBF.set(t, sad=True)
        op = EAT + .1 < t < EAT + .5; DM.location = (0, -.6, 1.55) if op or shock else HIDE
        if op or shock: DF.m[0].hide_render = DF.m[1].hide_render = True
        g = grow(t, IDEA, .45); CB.scale = (.86 * g,) * 3; CB.location = (1.2, .9, 3.05 + .12 * math.sin(t * 6)) if g > 0 else HIDE; CBF.set(t, ph=1)
        for c, q in zip(CBC, (-1, 1)): c.rotation_euler = (0, q * .2 + .3 * math.sin(t * 12), 0)
        burst(SB, t, BORN if t < S[2] else IDEA, (1.2, -.6, 3.0) if t < S[2] else (1.35, .2, 3.95), 1.7, 1.5)
    else:
        f = t < TRASH; look(*(cams(t, ((0, 0, 2.6), (0, -13.4, 4.0)), [(OUT, .5, ((0, 0, 2.3), (0, -12.2, 3.4)))]) if f else ((0, 0, 2.4), (0, -13.4, 3.7))))
        MCH.location = (0, 1, 0) if f else HIDE; shk = INTO + .55 < t < OUT
        MCH.rotation_euler = (0, .035 * math.sin(t * 40) if shk else 0, 0); q = .05 * math.sin(t * 25) if shk else .12 * math.sin(math.pi * cl((t - OUT) / .3)); MCH.scale = (1.2 * (1 + q), 1.2, 1.2 * (1 - q)); MF.set(t, ph=1)
        e = ease(t, INTO, .55); a = Vector((-1.7, -1.6, .35 * abs(math.sin(t * 7)))); KB.location = a.lerp(Vector((0, 1.3, 4.2)), e) + Vector((0, 0, 2.2 * math.sin(math.pi * e))) if f and e < 1 else HIDE; KB.scale = (1.15 * (1 - .4 * e),) * 3; KB.rotation_euler = (0, 6.28 * e, 0); KBF.set(t)
        e = back(t, OUT, .5) if t > OUT else 0; KC.location = (0, -.2 - 1.9 * e, .15 + 1.1 * math.sin(math.pi * cl((t - OUT) / .5)) + hop(t, OUT + .55, .35, .4) + hop(t, OUT + .95, .3, .25)) if f and e > 0 else HIDE; KC.scale = (.35 + .85 * e,) * 3; KC.rotation_euler = (0, .07 * wob, 0); KCF.set(t, ph=2)
        # 捨てない
        BIN.location = (-1.95, .3, 0) if not f else HIDE; BIN.rotation_euler = (0, .05 * math.sin(t * 20) * (t < SAVE + .3), 0); BIN.scale = (1.15,) * 3
        v = ease(t, SAVE, .55); JD.location = Vector((-1.95, -.1, 2.75 + .1 * math.sin(t * 9))).lerp(Vector((.35, -1.3, .1)), v) + Vector((0, 0, 1.5 * math.sin(math.pi * v) + hop(t, CRB, .4, .4))) if not f else HIDE
        JD.scale = (1.25, 1.1, 1.0); JD.rotation_euler = (0, .15 * wob * (1 - v), 0); JDF.set(t, sad=t < CRB, ph=1)
        D2.location = (2.25, .9, 0) if not f else HIDE; D2.scale = (1.35,) * 3; DB2.location = (0, 0, hop(t, SAVE, .4, .3) + hop(t, CRB, .4, .4)); DF2.set(t, ph=2)
        for q, h in zip((-1, 1), DH2): h.location = Vector((q * .62, -.45, 1.15)).lerp(Vector((q * .75, -.3, 1.95)), max(ease(t, SAVE - .1, .2) * (1 - ease(t, SAVE + .6, .3)), ease(t, CRB, .2))) if not (q < 0 and QUE < t < CRB) else Vector((-.3, -.7, 1.32))
        g = grow(t, QUE) * (1 - ease(t, CRB - .1, .15)); QM.location = (.3, -.9, 4.3 + .1 * wob) if g > 0 and not f else HIDE; QM.scale = (max(0, g),) * 3; QM.rotation_euler = (math.pi / 2, .15 * wob, 0)
        g = grow(t, CRB, .4); CD.location = (.2, -.6, 3.45 + .1 * wob) if g > 0 and not f else HIDE; CD.scale = (1.05 * g,) * 3; CDF.set(t)
        for c, q in zip(CDC, (-1, 1)): c.rotation_euler = (0, q * .2 + .3 * math.sin(t * 12), 0)
        burst(CS, t, OUT if f else CRB, (0, -1.8, 1.9) if f else (.2, -1, 4.4), 1.9, 1.9)
run(update, dict(crab=(2.1, -1.6, 2.4)))
