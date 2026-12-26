"""5円玉の穴。A＝主役の舞台、B＝昔のお店（そっくりで混乱）、C＝穴のいいこと。本物の絵柄は再現しない"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../common"))
from kit import *
A_, B_, C_ = empty(), empty(), empty()
GOLD, RIM, INK = mat("FFC02E", .28, .15, emit=.1, coat=.6), mat("E89A12", .3, .15, coat=.6), mat("B96F00", .5)
FAKE, FRIM, SHW = mat("9A7BC8", .4, coat=.3), mat("6E4FA0", .4), mat("FFFFFF", .45, emit=.08)
R0, H0, TK = 1.6, .36, .3                         # 半径・穴の半径・厚み（中心が原点、-yが正面）
def ring(parent, r, h, m):
    n = 64; vs, fs = [], []
    for y in (-TK / 2, TK / 2):
        for q in (h, r): vs += [(q * math.cos(2 * math.pi * i / n), y, q * math.sin(2 * math.pi * i / n)) for i in range(n)]
    for i in range(n):
        j = (i + 1) % n; a, b, c, d = 0, n, 2 * n, 3 * n
        fs += [(a + i, b + i, b + j, a + j), (c + j, d + j, d + i, c + i), (b + i, d + i, d + j, b + j), (a + j, c + j, c + i, a + i)]
    me = bpy.data.meshes.new("r"); me.from_pydata(vs, [], fs); me.update(); me.validate(); o = bpy.data.objects.new("r", me); sc.collection.objects.link(o)
    return fin(o, m, parent, .035)
def torus(parent, r, w, m, y=-TK / 2):
    bpy.ops.mesh.primitive_torus_add(major_radius=r, minor_radius=w, location=(0, y, 0), rotation=(math.pi / 2, 0, 0), major_segments=64, minor_segments=10); return fin(bpy.context.object, m, parent)
def coin(parent, label="5円", hole=True, r=R0, fake=False, big=False, gray=False):
    """戻り値：根元, 顔, 穴をふさぐ丸(plug)"""
    g, rm = (FAKE, FRIM) if fake else (mat("A9B4C6", .5), mat("7F8CA3", .5)) if gray else (GOLD, RIM); o = empty(parent=parent); s = r / R0; q = empty(parent=o); q.scale = (s,) * 3
    ring(q, R0, H0, g); torus(q, R0 - .1, .07, rm); torus(q, H0 + .07, .05, rm) if hole else 0
    p = cyl(H0 + (0 if hole else .02), TK * (.98 if hole else 1), (0, 0, 0), g, q, .02, (math.pi / 2, 0, 0))
    if label: text(label, 1.0 if big else .62, (0, -TK / 2 - .01, -.72 if big else -.93), rm if fake else mat("5C677D", .5) if gray else INK, q)
    f = Face(q, 0, -TK / 2 - .02, .83, 1.75)
    if fake:
        for e in (-1, 1): line([(e * .62, -.27, 1.2), (e * .2, -.32, 1.0)], .05, EYE, q)
    return o, f, p
RAY = [backdrop(A_, "3E7BFA", "5C91FF", "9DBEFF"), backdrop(B_, "3FAE86", "57BF99", "A6E3C8"), backdrop(C_, "FF7FA8", "FF97B9", "FFC3D6")]

# ---------- A ----------
CO, COF, PLG = coin(A_); SA = [star(A_, .17) for _ in range(12)]
MC = empty(parent=A_); ST = mat("DCE3EC", .35, .2); RD = mat("FF4034", .35, coat=.4)
for q in (-1, 1): box((.6, 1.6, 5.2), (q * 2.45, .8, 2.6), mat("5A6B85", .4), MC, .12)
box((5.6, 1.7, .9), (0, .8, 5.4), mat("5A6B85", .4), MC, .15); box((5.6, 2.4, .35), (0, .5, .17), mat("3E4C63", .5), MC, .1); text("あなあけマシン", .5, (0, -.08, 5.4), SHW, MC)
LMP = [ball(.16, (q * 2.45, -.05, 4.4), mat("FFE03A", .3, emit=1), MC) for q in (-1, 1)]
ROD = cyl(H0 * .92, 3, HIDE, ST, A_, .03, (math.pi / 2, 0, 0))
CRW = [coin(A_, "1円", False, .62, gray=True) for _ in range(14)]

# ---------- B 昔のお店 ----------
KEEP, KB_, KF, KH, KM = person(B_, "D9534F", "2E2320"); WD = mat("B9793F", .6)
box((7.2, 1.5, .25), (0, -.2, 1.55), WD, B_, .05); box((7.0, .2, 1.5), (0, -.7, .75), mat("D79A5B", .6), B_, .04)
for x in (-3.2, 3.2): box((.25, .25, 6), (x, .9, 3), WD, B_, .03)
for i in range(8): box((.9, 1.7, .12), (-3.15 + i * .9, .35, 6.1), mat("FF5A5F", .5) if i % 2 else SHW, B_, .03).rotation_euler = (.35, 0, 0)
NC = 5; SHUF = [coin(B_, "5円" if i % 2 == 0 else "1円", False, .62 if i % 2 == 0 else .58, big=True) for i in range(NC)]
QS = [text("？", 1.15, HIDE, mat("FFE03A", .4, emit=.5), B_) for _ in range(3)]

# ---------- C いいこと ----------
KID, KDB, KDF, KDH, _ = person(C_, "FFB400", "4A2E22", cap="2F80ED"); BND = box((1.32, 1.3, .3), HIDE, mat("2B2F4A", .6), C_, .1)
C5, C5F, C5P = coin(C_, "5円", True, .95); C1, C1F, _ = coin(C_, "1円", False, .88); SC = [star(C_, .15) for _ in range(12)]
PLUGS = [cyl(.24, .2, HIDE, GOLD, C_, .03, (math.pi / 2, 0, 0), 24) for _ in range(20)]
CC, CCF, CCP = coin(C_, "5円", True, 1.25); FK, FKF, FKP = coin(C_, "5円", False, 1.1, True); NEW, NF, NP = coin(C_, None, True, .9)
BOX = empty(parent=C_); bm = mat("4FC3E8", .4, coat=.3); box((2.9, .12, 1.0), (0, -.6, .55), bm, BOX, .04); box((2.9, .12, 1.0), (0, .6, .55), bm, BOX, .04); [box((.12, 1.3, 1.0), (x, 0, .55), bm, BOX, .04) for x in (-1.4, 1.4)]; text("材料", .5, (0, -.68, .55), SHW, BOX)
lights()

# ---------- 時間 ----------
FILL = S[0] + D[0] * .56; OLD = S[1] - .12; PRE = S[2] - .12; PUN = S[2] + D[2] * .52; SEE = S[3] - .12; TCH = S[3] + D[3] * .36; HITT = S[3] + D[3] * .72
MAT_ = S[4] - .12; NIS = S[4] + D[4] * .5; BYE = S[4] + D[4] * .75; THR = S[5] - .12; T3 = [S[5] + D[5] * q for q in (.42, .57, .72)]; CR_ = S[6] - .12; HOME = S[6] + D[6] * .5
json.dump(dict(fill=FILL, old=OLD, pre=PRE, pun=PUN, see=SEE, tch=TCH, hit=HITT, mat=MAT_, nis=NIS, bye=BYE, thr=THR, t3=T3, crowd=CR_, home=HOME), open(f"{W}/events.json", "w"))
C0 = ((0, 0, 2.65), (1.9, -13.2, 3.7)); PER = .36
SEQ = [list(range(NC))]; _r = random.Random(3)
for _ in range(20): a = SEQ[-1][:]; i = _r.randrange(NC - 1); j = _r.randrange(i + 1, NC); a[i], a[j] = a[j], a[i]; SEQ.append(a)

def show(o, on, loc, k=1, rot=(0, 0, 0)):
    o.location = loc if on else HIDE; o.scale = (k,) * 3; o.rotation_euler = rot
def update(t):
    st = "B" if OLD <= t < PRE else "C" if SEE <= t < CR_ else "A"
    stages(st, dict(A=A_, B=B_, C=C_)); wob = math.sin(t * 5); end = t >= HOME; tt = t - END if end else t
    for r in RAY: r.rotation_euler = (0, tt * .06, 0)
    if st == "A":
        mode = "loop" if t < OLD or end else "press" if t < SEE else "crowd"
        show(MC, mode == "press", (0, 0, 0)); SAc = (0, -1.2, 2.7)
        for l in LMP: l.scale = (1 + .4 * (math.sin(t * 25) > 0),) * 3
        if mode == "loop":
            look(*C0); b = abs(math.sin(tt * math.pi * 2)); f = ease(t, FILL, .3) if not end else 0
            sh = .06 * math.sin(t * 45) if FILL + .3 < t < FILL + .6 and not end else 0
            show(CO, True, (sh, 0, 2.55 + .15 * b + (hop(t, HOME + .15, .45, .7) if end else 0)), 1.45, (0, .07 * math.sin(tt * math.pi * 2), .18 * math.sin(tt * math.pi) if not end else .18 * math.sin(tt * math.pi) + 2 * math.pi * (ease(t, HOME, .7) - 1)))
            PLG.location = (3.2 * (1 - f), -6 * (1 - f), 2.0 * (1 - f)); PLG.scale = (1, 1, 1) if f > 0 else (0, 0, 0); COF.set(tt % END, ph=1)
            for c, _, _ in CRW: c.location = HIDE
            burst(SA, t, FILL + .28 if not end else HOME + .35, SAc, 2.2, 2.2)
            ROD.location = HIDE
        elif mode == "press":
            look(*cams(t, ((0, 0, 3.0), (2.4, -13.5, 4.3)), [(PUN - .5, .45, ((0, 0, 2.8), (2.6, -9.8, 3.8)))]))
            j = .03 * math.sin(t * 50) if PUN - .45 < t < PUN else 0; h = hop(t, PUN, .35, .3)
            show(CO, True, (j, -.6, 2.35 + h), 1.15 * (1 + .12 * math.sin(math.pi * cl((t - PUN) / .25))), (0, 0, .1)); COF.set(t, sad=t < PUN, ph=1)
            u = t - PUN; PLG.scale = (1, 1, 1)
            PLG.location = (0, 0, 0) if u < 0 else (.9 * u, -5.5 * u, 2.2 * u - 5 * u * u)
            p = ease(t, PUN - .09, .09) * (1 - ease(t, PUN + .3, .3)); ROD.location = (0, 2.2 - 2.0 * p, 2.35)
            for c, _, _ in CRW: c.location = HIDE
            burst(SA, t, PUN, (0, -1.4, 2.4), 2.2, 2.2)
        else:
            look(*cams(t, ((0, 1, 2.6), (0, -13.4, 4.6)), [(CR_ + .5, 1.2, ((0, 0, 2.5), (0, -10.8, 3.6)))])); ROD.location = HIDE; PLG.scale = (0, 0, 0)
            show(CO, True, (0, -1.2, 1.7 + .4 * abs(math.sin(t * 6))), .85, (0, .1 * wob, 0)); COF.set(t, ph=1)
            for i, (c, f, _) in enumerate(CRW):
                r_, k = divmod(i, 5); show(c, not (r_ == 0 and k in (1, 2, 3)), (-2.9 + k * 1.45 + (.6 if r_ % 2 else 0), 1.6 + r_ * 1.5, 1.0 + r_ * 1.35), 1.15); f.set(t, ph=i * .3)
            burst(SA, t, CR_ + .5, (0, -2, 1.9), 1.9, 1.9)
    elif st == "B":
        look((0, 0, 2.9), (0, -13.6, 4.3)); show(KEEP, True, (0, 1.1, 1.35), 1.5)
        KB_.rotation_euler = (0, .1 * math.sin(t * 7), .5 * math.sin(t * 5)); KF.set(t, sad=True, ph=1); KM.location = (0, -.6, 1.55); KF.m[1].hide_render = True
        for q, h in zip((-1, 1), KH): h.location = (q * .68, -.35, 1.75 + .06 * math.sin(t * 20))
        u = max(0, (t - OLD - .35) / PER); n = min(int(u), 19); x = ease(u - n, 0, .85); a, b = SEQ[n], SEQ[n + 1]
        for i, (c, f, _) in enumerate(SHUF):
            p, q = a.index(i), b.index(i); X = lambda s: -2.6 + s * 1.3; d = q - p; y = (1 if d > 0 else -1 if d < 0 else 0) * .55 * math.sin(math.pi * x)
            show(c, True, (X(p) + (X(q) - X(p)) * x, -.35 - y, 2.35 + .45 * math.sin(math.pi * x) * (d != 0)), 1, (0, .1 * math.sin(t * 8 + i), 0)); f.set(t, ph=i)
        for i, o in enumerate(QS): g = grow(t, S[1] + D[1] * (.45 + .12 * i)); show(o, g > 0, ((-1.75, 0, 1.75)[i], .2, (5.0, 5.55, 5.0)[i] + .12 * math.sin(t * 6 + i)), g, (math.pi / 2, .2 * math.sin(t * 5 + i), 0))
    else:
        a, b, c = t < MAT_, MAT_ <= t < THR, t >= THR; look(*(((0, 0, 2.6), (0, -13.2, 3.8)) if a else ((0, 0, 2.6), (0, -13.4, 4.2)) if b else ((0, 0, 2.8), (0, -13.6, 3.6))))
        # 見ても、さわっても
        show(KID, a, (0, .9, .2), 1.75); KDF.set(t, ph=1); KDB.location = (0, 0, hop(t, HITT, .4, .3) + hop(t, HITT + .42, .35, .2)); KDB.rotation_euler = (0, 0, .25 * math.sin(t * 3) if t < TCH else 0)
        g = ease(t, TCH - .1, .3); show(BND, a and g > 0, (0, .88, .2 + 1.75 * (1.74 + KDB.location.z) + 3 * (1 - g)), 1.75 * .98)
        P5, P1 = Vector((1.5, -1.5, 1.45)), Vector((-1.5, -1.5, 1.4)); hj = hop(t, S[3] + .1, .35, .4) + hop(t, HITT, .4, .7)
        show(C5, a, P5 + Vector((0, 0, hj)), 1.1 * (1 + .12 * ease(t, HITT, .2)), (0, .06 * wob, 0)); C5P.scale = (0, 0, 0); C5F.set(t); show(C1, a, P1, 1.1, (0, -.06 * wob, 0)); C1F.set(t, ph=2)
        for q, h in zip((-1, 1), KDH):
            p = P1 if q < 0 else P5; e = ease(t, TCH, .25); w = Vector(((p.x + .3 * math.sin(t * 14)) / 1.75, (-1.95 - .9) / 1.75, (1.0 + .2 * math.cos(t * 14)) / 1.75 - KDB.location.z)); h.location = Vector((q * .62, -.4, 1.15)).lerp(w, e)
        # 材料がへる → ニセモノ退散
        e = ease(t, NIS - .1, .4); show(BOX, b and e < 1, (-7 * e, -.8, 0), 1.25)
        show(CC, b, (0, .9 - 1.4 * e, 4.35 - 1.9 * e + .06 * wob + hop(t, BYE, .4, .5)), 1 + .25 * e, (0, .06 * wob, 0)); CCP.scale = (0, 0, 0); CCF.set(t, ph=1)
        if c: show(CC, True, (0, 0, 2.6 + sum(hop(t, q, .35, .35) for q in T3)), 1.35, (0, .06 * wob, 0))
        for i, o in enumerate(PLUGS):
            r_ = random.Random(i); u = t - MAT_ - .15 - i * .055; h = .75 + .16 * (i // 5); z = max(h, 4.3 - 6.5 * u * u); show(o, b and u > 0 and e < 1, (r_.uniform(-1.2, 1.2) * min(1, u * 2) - 7 * e, -.8 + .1 * (i % 3), z + .25), 1.15, (0, 0, r_.uniform(-.5, .5)))
        x = ease(t, NIS, .4); y = ease(t, BYE, .5); show(FK, b and x > 0, (6 - 4.45 * x + 6 * y, -1.6, 1.55 + .2 * abs(math.sin(t * 9))), 1.05, (0, 5 * y, 0)); FKF.set(t, sad=t > BYE - .1, ph=2)
        NEW.location = HIDE
        burst(SC, t, HITT if a else BYE if b else T3[2], (1.5, -2, 1.8) if a else (0, -1.6, 2.6), 1.5 if a else 2.2, 1.5 if a else 2.2)
run(update, dict(c5=(1.5, -1.5, 3.1), c1=(-1.5, -1.5, 3.1)))
