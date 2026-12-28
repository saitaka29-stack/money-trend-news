"""QRコード：タダで配って世界標準に。模様は飾りで、実際に読み取れるコードは作らない"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../common"))
from manga import *
O = lambda k: k * 40.
def at(o, k, x=0, y=0, z=0): o.location = (O(k) + x, y, z)
def boxes(lst, m, parent=None):
    """箱をまとめて1つの形にする [(x,y,z,幅,奥行,高さ), ...]"""
    vs, fs = [], []
    for x, y, z, a, b, c in lst:
        n = len(vs); vs += [(x + i * a / 2, y + j * b / 2, z + k * c / 2) for i in (-1, 1) for j in (-1, 1) for k in (-1, 1)]
        fs += [tuple(n + q for q in f) for f in ((0, 1, 3, 2), (4, 6, 7, 5), (0, 4, 5, 1), (2, 3, 7, 6), (0, 2, 6, 4), (1, 5, 7, 3))]
    me = bpy.data.meshes.new("b"); me.from_pydata(vs, [], fs); me.update(); o = bpy.data.objects.new("b", me); sc.collection.objects.link(o); me.materials.append(m); o.parent = parent; return o
c_ = .18; rr = random.Random(7); MOD = []
for i in range(-6, 7):
    for j in range(-6, 7):
        cor = (i < -2 and j > 2) or (i > 2 and j > 2) or (i < -2 and j < -2)
        if cor or (abs(i) < 4.2 and -3 < j < 3) or rr.random() < .5: continue
        MOD.append((i * c_, -.14, 1.35 + j * c_, c_, .05, c_))
F1, F2 = [], []
for x, z in ((-1, 1), (1, 1), (-1, -1)): F1.append((x * .81, -.14, 1.35 + z * .81, .72, .05, .72)); F2.append((x * .81, -.16, 1.35 + z * .81, .46, .05, .46)); MOD.append((x * .81, -.19, 1.35 + z * .81, .24, .05, .24))
PR = {}
def qr(face=True):
    r = empty(); b = empty(parent=r)
    if not PR: PR.update(a=box((2.6, .24, 2.6), (0, 0, 1.35), W1, None, .08), m=boxes(MOD, BLACK), f=boxes(F1, BLACK), g=boxes(F2, W1), e=ell(.13, .04, .2, (0, 0, 0), BLACK, None, 14)); [setattr(o, "location", (o.location.x, o.location.y, o.location.z)) for o in PR.values()]
    copy(PR["a"], (0, 0, 1.35), b); [copy(PR[k], (0, 0, 0), b) for k in "mfg"]
    if not face:
        for q in (-1, 1): copy(PR["e"], (q * .25, -.16, 1.4), b)
        return r
    f = MFace(b, 0, -.2, 1.4, 1.15); h, ft = limbs(r, 1.5, 1.2, "3A86FF", -.1, .5); r["b"] = 1
    return r, b, f, h, ft
class Q:
    def __init__(s): s.r, s.b, s.f, s.h, s.ft = qr()
    def set(s, t, mood="happy", up=0, walk=0):
        s.f.set(t, mood); w = math.sin(t * 12)
        for i, q in enumerate((-1, 1)): s.h[i].location = (q * 1.52, -.15, 1.15 + 1.4 * up + .07 * math.sin(t * 7 + i)); s.ft[i].location.z = .15 + .2 * max(0, w * q) * walk
        s.b.location.z = .2
class Reader:
    """読み取り機のキャラ"""
    def __init__(s):
        s.r = empty(); s.b = empty(parent=s.r); y = mat("FFC21A"); box((1.9, 1.5, 1.25), (0, 0, 2.05), y, s.b, .18); box((.75, .7, 1.3), (0, .15, .95), BLACK, s.b, .12); box((1.3, .9, .3), (0, .1, .2), BLACK, s.b, .1)
        box((1.5, .08, .2), (0, -.75, 1.6), RED, s.b, .03); s.f = MFace(s.b, 0, -.77, 2.2, 1.1); box((.22, .1, .3), (0, -.24, 1.15), RED, s.b, .04); s.h, _ = limbs(s.r, 1.2, 1.3, "FFC21A", -.1, .5); [setattr(x, "location", (x.location.x, .2, .1)) for x in _]
    def set(s, t, mood="happy", up=0):
        s.f.set(t, mood)
        for i, q in enumerate((-1, 1)): s.h[i].location = (q * 1.25, -.2, 1.5 + 1.2 * up + .07 * math.sin(t * 7 + i))
Q0, Q2, Q5 = Q(), Q(), Q(); MINI = [qr(False) for _ in range(26)]; RD = Reader(); COIN = [coin() for _ in range(44)]; CR = [(random.uniform(-1, 1), random.uniform(-1, 1), random.random()) for _ in COIN]
BEAM = box((3.0, .04, .09), (0, 0, 0), RED, None, 0)
for o in PR.values(): o.location = HIDE      # 元の形は見えない所へ
# 0: 読み取り
R0 = empty((O(0), 0, 0)); floor("8FD3FF", R0, 5)
PH = empty(); box((1.15, .2, 2.1), (0, 0, 0), BLACK, PH, .12); box((.98, .06, 1.8), (0, .1, 0), mat("5CC8FF"), PH, .06); ell(.52, .3, .4, (.45, -.3, -.75), mat("FFD2A6"), PH); ell(.2, .2, 1.2, (.75, -.4, -1.8), mat("3A86FF"), PH)
cyl(.12, .06, (-.3, -.12, .75), W1, PH, 0, (math.pi / 2, 0, 0), 20)
# 1: 工場
at(R1 := empty(), 1); floor("CBD5E6", R1); box((12, 1.5, .25), (0, .4, 1.0), mat("4A5570"), R1, .05); box((12, 1.52, .5), (0, .4, .6), mat("7C8FB5"), R1, .02)
for i in range(9): cyl(.13, .1, (-4 + i, -.4, .62), W1, R1, 0, (math.pi / 2, 0, 0), 16)
for x in (-3.2, 3.2): box((.5, .5, 6), (x, 2.6, 3), mat("7C8FB5"), R1, .03)
box((7, .5, .5), (0, 2.6, 4.7), mat("FFC21A"), R1, .03); CARGO = []
for i in range(5):
    e = empty(parent=R1); box((1.15, 1, .95), (0, 0, .48), mat("D9A066"), e, .03); boxes([(-.34 + k * .085, -.51, .5, (.05, .025, .06)[k % 3], .03, .5) for k in range(9)], BLACK, e); CARGO.append(e)
WK_ = [Person("3A86FF", "2B2B3A", "helmet", 1.0), Person("3CCB6A", "2B2B3A", "helmet", 1.0)]
# 2/3: 使用料の檻
at(R2 := empty(), 2); floor("FFD1E8", R2); CAGE = empty(parent=R2); GO = mat("FFC21A"); box((3.7, 2.2, .2), (0, 0, 3.95), GO, CAGE, .05)
for i in range(6): cyl(.07, 3.8, (-1.7 + i * .68, -1.0, 2.0), GO, CAGE, 0, v=14)
for q in (-1, 1): cyl(.07, 3.8, (q * 1.7, 1.0, 2.0), GO, CAGE, 0, v=14)
box((3.7, 2.2, .2), (0, 0, .1), GO, CAGE, .05); LOCK = empty(parent=R2); box((1.0, .4, .8), (0, 0, 0), RED, LOCK, .1); line([(math.cos(math.pi * i / 12) * .32, 0, .4 + math.sin(math.pi * i / 12) * .45) for i in range(13)], .08, mat("8E9BB3"), LOCK); cyl(.11, .1, (0, -.2, .06), BLACK, LOCK, 0, (math.pi / 2, 0, 0), 18); box((.09, .1, .28), (0, -.2, -.1), BLACK, LOCK, 0)
# 4: 読み取り機
at(R4 := empty(), 4); floor("B9F0D0", R4); cyl(1.5, .5, (0, .8, .25), W1, R4, .05, v=56)
# 5: 分ける
at(R5 := empty(), 5); floor("E3D4FF", R5); cyl(1.15, 1.0, (-1.4, 0, .5), mat("3A86FF"), R5, .05, v=48); cyl(1.15, 1.0, (1.4, 0, .5), mat("FFC21A"), R5, .05, v=48)
# 6: 世界
at(R6 := empty(), 6); GL = empty((0, 0, 0), R6); ball(1.75, (0, 0, 0), mat("3FA7F5"), GL, seg=48); ld = mat("5BD06B")
for a, b, k in ((0, .3, .9), (.7, -.35, .7), (1.7, .35, 1.0), (2.6, -.2, .75), (3.5, .45, .85), (4.4, -.4, .8), (5.4, .15, .7), (1.2, 1.1, .6), (4.0, 1.15, .6)):
    e = empty(parent=GL); e.rotation_euler = (0, -b, a); ell(.12, .62 * k, .5 * k, (1.7, 0, 0), ld, e, 20); ell(.1, .35 * k, .3 * k, (1.7, .45 * k, .3 * k), ld, e, 16)
# ---------- 時刻 ----------
BEEP = [.12, .75]; OUTT = S[0] + D[0] * .5; BORN = S[1] + D[1] * .52; RAIN = S[2] + D[2] * .35; OPEN = S[3] + D[3] * .38
SCAN = [S[4] + .15 + i * .42 for i in range(6) if S[4] + .15 + i * .42 < S[4] + D[4]]; LEFT = S[5] + D[5] * .42; RIGHT = S[5] + D[5] * .62; HERO = S[6] + D[6] * .5; LOOP = END - .42
CUT = [0, S[1] - .12, S[2] - .12, S[3] - .12, S[4] - .12, S[5] - .12, S[6] - .12, LOOP]
json.dump(dict(cut=CUT, beep=BEEP, out=OUTT, born=BORN, rain=RAIN, open=OPEN, scan=SCAN, left=LEFT, right=RIGHT, hero=HERO, loop=LOOP), open(f"{W}/events.json", "w"))
def view(k, tg, ps): look((O(k) + tg[0], *tg[1:]), (O(k) + ps[0], *ps[1:]))
SETS = [R0, R1, R2, R4, R5, R6]
def update(t):
    n = shot(t, CUT)
    for i, r in enumerate(SETS): show(r, {0: 0, 1: 1, 2: 2, 3: 2, 4: 3, 5: 4, 6: 5, 7: 0}[n] == i)
    for o in (Q0.r, Q2.r, Q5.r, RD.r, PH, BEAM, *MINI, *COIN, *[w.r for w in WK_]): o.location = HIDE; o.rotation_euler = (0, 0, 0)
    if n in (0, 7):
        tt = t if n == 0 else t - LOOP - .42; e = ease(t, OUTT, .5) if n == 0 else 0; bp = any(0 <= tt - b < .35 for b in BEEP)
        at(Q0.r, 0, 0, 0, sum(hop(tt, b, .35, .35) for b in BEEP) + (hop((t - OUTT) % .5, 0, .5, .35) if e else 0)); Q0.b.scale = (1, 1, 1); Q0.set(t, "joy" if e > .5 else "shock" if bp else "happy", up=.9 * e)
        if e < 1: PH.location = (O(0) + 1.45 + 3 * e, -1.7, 1.45); PH.rotation_euler = (0, -.12, .25)
        if e == 0: BEAM.location = (O(0), -.35, 1.5 + 1.15 * math.sin(tt * 8 - 1)); 
        if e > 0:
            for i, m in enumerate(MINI[:12]):
                a = (i % 4 - 1.5) * 1.75 + (.6 if i // 4 % 2 else 0); at(m, 0, a, 1.8 + i // 4 * 1.3, (1.25 * (i // 4 + 1)) * 1 + hop((t + i * .11) % .5, 0, .5, .35)); m.scale = (.5 * back(t, OUTT + .04 * i, .3),) * 3
        view(0, mix((.2, 0, 1.75), (0, 0, 2.6), e), mix((-.3, -7.6, 2.2), (0, -12.0, 3.6), e))
    if n == 1:
        for i, c in enumerate(CARGO): c.location = ((i * 1.75 + t * 1.5) % 8.75 - 4.4, .4, 1.13)
        for i, w in enumerate(WK_): at(w.r, 1, (-1.75, 1.75)[i], -1.4, hop(t, BORN + .1 + i * .12) + hop(t, BORN + .6 + i * .12)); w.set(t, "happy" if t < BORN else "joy", i, .3 + .15 * math.sin(t * 9 + i * 2) if t < BORN else .9)
        g = back(t, BORN, .4) if t > BORN else 0
        if t > BORN: at(Q0.r, 1, 0, -.4, 1.25 + 1.3 * math.sin(math.pi * cl((t - BORN) / .55))); Q0.r.scale = (.85 * max(.02, g),) * 3; Q0.set(t, "joy", up=.9)
        else: Q0.r.scale = (1, 1, 1)
        view(1, (0, 0, 2.4), (.6 - .15 * (t - CUT[1]), -12.6, 3.6))
    else: Q0.r.scale = (1, 1, 1)
    if n in (2, 3):
        o = ease(t, OPEN, .3); at(Q2.r, 2, 0, -.6 * o, .2 + (hop((t - OPEN) % .45, 0, .45, .5) if t > OPEN else 0)); Q2.r.scale = (.95,) * 3; Q2.set(t, "sad" if t < OPEN else "joy", up=.95 * o)
        CAGE.location = (0, 0, 9 * o); LOCK.location = (0, -1.3 - 1.5 * o, .5 + .06 * math.sin(t * 25) * (t > OPEN - .4) + 1.2 * math.sin(math.pi * o) - .1 * o); LOCK.rotation_euler = (0, 1.4 * o, 0)
        if n == 2:
            for i, (c, (x, y, p)) in enumerate(zip(COIN, CR)):
                z0 = .3 + .25 * (i // 14); q = cl((t - RAIN - p * .9) / .35); at(c, 2, x * 2.2, -1.75 + y * .55, z0 + 7 * (1 - q)) if q > 0 else None; c.rotation_euler = (0, 0, p * 6 + (1 - q) * 8)
        if t > OPEN:
            for i, m in enumerate(MINI):
                a = i * 2.4; v = max(0, t - OPEN - .05 * (i % 9)); 
                if v: at(m, 2, math.sin(a) * v * 3.2, .5 - v * (1 + i % 3), 1.4 + v * (3.6 + math.cos(a) * 2.2) - 1.9 * v * v); m.scale = (.38 * min(1, v * 5),) * 3; m.rotation_euler = (0, v * (3 if i % 2 else -3), 0)
        view(2, (0, 0, 2.2), (0, -11.8 + .6 * o, 3.0))
    if n == 4:
        k = sum(t > a for a in SCAN); b = min([t - a for a in SCAN if t >= a] or [9]); at(RD.r, 4, 0, .8, .5 + .25 * math.exp(-b * 9)); RD.r.scale = (1.1,) * 3; RD.b.scale = (1 + .1 * math.exp(-b * 9),) * 3; RD.set(t, "joy" if b < .28 else "happy", up=.8 * math.exp(-b * 5))
        for i, a in enumerate(SCAN):
            x = -(t - a) * 4.2; at(MINI[i], 4, x if abs(x) < 4 else 90, -1.5, .1 + hop((t + i * .1) % .42, 0, .42, .2)); MINI[i].scale = (.55,) * 3
            for j in range(6):
                q = cl((t - a - .04 * j) / .5); u = i * 6 + j; px, py, p = CR[u % 44]
                if q > 0: at(COIN[u], 4, px * 2.2 * q, .8 - q * (1.6 + py * .4) - .9 * q, 3.2 + 2.6 * math.sin(math.pi * q * .8) - (3.2 + 1.25) * q * q + .1 * i * q); COIN[u].rotation_euler = (0, 0, p * 6 + 6 * (1 - q))
        if b < .16: BEAM.location = (O(4), -1.9, 1.0)
        view(4, (0, 0, 2.1), (.4, -11.6, 3.2))
    if n == 5:
        at(Q5.r, 5, -1.4, 0, 1.0 + hop(t, LEFT, .4, .6)); Q5.r.scale = (.62,) * 3; Q5.set(t, "happy" if t < LEFT else "joy", up=.9 * ease(t, LEFT, .2)); at(RD.r, 5, 1.4, 0, 1.0 + hop(t, RIGHT, .4, .6)); RD.r.scale = (.72,) * 3; RD.b.scale = (1, 1, 1); RD.set(t, "happy" if t < RIGHT else "joy", up=.8 * ease(t, RIGHT, .2))
        for i in range(12):
            v = t - LEFT - i * .1
            if 0 < v: v = v % 1.2; a = -.9 + (i % 5) * .32; at(MINI[i], 5, -1.4 + math.sin(a) * v * 2.6, -.3, 2.6 + v * 4.2 - 1.2 * v * v); MINI[i].scale = (.22,) * 3
        for i in range(14):
            v = t - RIGHT - i * .08
            if 0 < v: v = v % 1.1; a = -.7 + (i % 6) * .3; at(COIN[i], 5, 1.4 + math.sin(a) * v * 2.4, -.4, 3.2 + v * 4 - 4.4 * v * v); COIN[i].rotation_euler = (0, 0, t * 6 + i)
        view(5, (0, 0, 2.5), (0, -11.6, 3.2))
    if n == 6:
        GL.location = (0, 0, 2.0); GL.rotation_euler = (0, 0, t * .7); u = t - CUT[6]
        for i, m in enumerate(MINI[:16]):
            a = i * 2 * math.pi / 16 + t * .35; g = back(u, .15 + .07 * i, .3) if u > .15 + .07 * i else 0; r = 1.78 + hop((t + i * .13) % .5, 0, .5, .2); at(m, 6, math.sin(a) * r, -.35, 2.0 + math.cos(a) * r); m.rotation_euler = (0, a, 0); m.scale = (.34 * max(.01, g),) * 3
        if t > HERO: at(Q5.r, 6, 0, -2.6, .1 + 1.1 * math.sin(math.pi * cl((t - HERO) / .5)) + (hop((t - HERO) % .5, 0, .5, .25) if t > HERO + .5 else 0)); Q5.r.scale = (.72 * min(1, (t - HERO) * 6),) * 3; Q5.set(t, "joy", up=.95)
        e = ease(t, HERO, .4); view(6, mix((0, 0, 2.1), (0, 0, 1.75), e), mix((0, -11.6, 2.9), (0, -12.2, 2.6), e))
A_ = lambda o, dz=0: (lambda: tuple(o.matrix_world.translation + Vector((0, 0, dz))))
run_manga(update, dict(q0=A_(Q0.f.root), q2=A_(Q2.f.root), lock=A_(LOCK), rd=A_(RD.f.root), q5=A_(Q5.f.root)))
