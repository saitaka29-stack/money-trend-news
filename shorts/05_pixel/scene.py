"""1ドルの点：しゃべる点 → お金のない若者 → 100万個の広場 → 看板 → 広告で埋まる → 完売 → 大きい箱を小さく割る"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../common"))
from comic import *
from comic_cast import *
P = json.load(open(f"{W}/phrases.json")); JA = any("ぁ" <= c <= "ん" for c in json.load(open(f"{W}/lines.json"))[0])
at = lambda i, j, k=0: S[i] + P[i][min(j, len(P[i]) - 1)][0] + k
W_, RED, DK, BL, YL, GY = M("FFFFFF"), M("FF4B4B"), M("2A2438"), M("7FD3FF"), M("FFD23F"), M("C4CBDB"); PAL = ["FF5A5F", "3A86FF", "FFD23F", "2EC4B6", "FF7BAC", "8338EC", "FF9F1C", "7ED957"]
def floor(x, c): box((16, 15, .3), (x, -1.5, -.15), M(c), bevel=0)
class Dot:
    """顔のある四角い点"""
    def __init__(s, c="FFFFFF"): s.o = empty(HIDE); s.b = empty((0, 0, 0), s.o); box((1, 1, 1), (0, 0, .5), M(c), s.b, .07); s.f = Face(s.b, 0, -.52, .52, 1.15); s.h = [ball(.1, (q * .6, -.1, .4), M(c), s.b) for q in (-1, 1)]
    def put(s, loc, t, k=1, sq=0, sad=False, arm=0, rot=0, ph=0):
        s.o.location = loc; s.b.scale = (k * (1 + sq * .6), k * (1 + sq * .6), k * (1 - sq)); s.b.rotation_euler = (0, rot, 0); s.f.set(t, sad, ph)
        for q, h in zip((-1, 1), s.h): h.location = (q * .62, -.1, .4 + arm * (.45 + .1 * math.sin(t * 20 + q)))
    def off(s): s.o.location = HIDE
def joined(parts):
    bpy.ops.object.select_all(action="DESELECT")
    for o in parts: o.select_set(True)
    bpy.context.view_layer.objects.active = parts[0]; bpy.ops.object.convert(target="MESH"); bpy.ops.object.join(); o = bpy.context.object; bpy.ops.object.transform_apply(); o.location = HIDE; return o.data
def inst(me, loc=HIDE): o = bpy.data.objects.new("i", me); sc.collection.objects.link(o); o.location = loc; return o
def small(i):
    p = [ball(.36, (0, 0, .5), M(CL[i % 6]), None, (1, .85, 1.1), 16), ball(.37, (0, 0, 1.08), M(SKIN[i % 5]), seg=16), ball(.38, (0, .15, 1.2), M(HR[i % 6]), None, (1, 1, .85), 16)]
    return joined(p + [ball(.065, (q * .15, -.35, 1.08), EYE, seg=8) for q in (-1, 1)])
SM = [small(i) for i in range(6)]
COIN = joined([cyl(.26, .09, (0, 0, 0), YL, None, rot=(math.pi / 2, 0, 0), v=24), cyl(.17, .11, (0, 0, 0), M("FFB400"), None, rot=(math.pi / 2, 0, 0), v=20)])
def cube(c, h=1.0): return joined([box((.94, .94, h), (0, 0, h / 2), M(c), None, .04)])
CW, CC = cube("FFFFFF", .3), [cube(c, .55) for c in PAL]
ST = Person(0); SU = Person(0); PP = [Person(i) for i in range(1, 6)]; DT = Dot(); D2 = Dot()
def icon(k, p, y, z, s):
    """架空の広告の絵"""
    f = lambda *a: a
    if k == 0: prism([(math.cos(math.pi * (.5 + i / 5)) * s * (1 if i % 2 == 0 else .45), math.sin(math.pi * (.5 + i / 5)) * s * (1 if i % 2 == 0 else .45)) for i in range(10)], .1, (0, y, z), YL, p, .01)
    if k == 1: [ball(s * .5, (q * s * .4, y, z + s * .22), W_, p, (1, .25, 1), 20) for q in (-1, 1)]; prism([(-s * .82, s * .12), (0, -s * .85), (s * .82, s * .12)], .16, (0, y, z), W_, p, .02)
    if k == 2: [ball(s * .33, (q * s * .45 - s * .12, y, z - s * .55), DK, p, (1.2, .3, .9), 16) for q in (-1, 1)]; [box((s * .13, .1, s * 1.2), (q * s * .45 + s * .14, y, z + .05 * s), DK, p, .01) for q in (-1, 1)]; box((s * 1.03, .1, s * .28), (s * .14, y, z + s * .6), DK, p, .01)
    if k == 3: cyl(s * .85, .1, (0, y, z), M("FFB400"), p, .01, (math.pi / 2, 0, 0)); [cyl(s * .17, .14, (s * a, y, z + s * b), RED, p, .01, (math.pi / 2, 0, 0)) for a, b in ((-.35, .3), (.35, .25), (0, -.1), (-.3, -.45), (.4, -.4))]
class Sign:
    def __init__(s, k, c): s.o = empty(HIDE); cyl(.09, 1.2, (0, 0, .6), DK, s.o); box((1.75, .16, 1.5), (0, 0, 1.75), W_, s.o, .06); box((1.55, .1, 1.3), (0, -.07, 1.75), M(c), s.o, .04); icon(k, s.o, -.17, 1.75, .52)
    def put(s, loc, k=1, rot=0): s.o.location = loc if k > .02 else HIDE; s.o.scale = (max(.01, k),) * 3; s.o.rotation_euler = (0, rot, 0)
# 0 画面から出てきた点
floor(0, "FFE7B8"); box((6.2, .5, 4.6), (0, 3.2, 3.6), DK, None, .15); box((5.7, .1, 4.1), (0, 2.93, 3.6), BL, None, .05); box((1.0, .6, 1.4), (0, 3.3, .7), DK); box((3, 1.4, .2), (0, 3.2, .1), DK)
for i in range(1, 8): box((.03, .04, 4.1), (-2.85 + i * .7125, 2.87, 3.6), M("5BB4EA"), None, 0)
for i in range(1, 6): box((5.7, .04, .03), (0, 2.87, 1.55 + i * .683), M("5BB4EA"), None, 0)
C0 = [inst(COIN) for _ in range(6)]
# 1 机と古いパソコン ／ 大学
DX = 100; floor(DX, "FFE3D0"); box((4.6, 1.5, .2), (DX, -.6, 1.05), M("B98250"), None, .05); [box((.2, 1.2, 1.0), (DX + q * 2.0, -.6, .5), M("9C6A3E")) for q in (-1, 1)]
box((1.75, 1.3, 1.45), (DX + 1.05, -.45, 1.95), M("E8E0CC"), None, .12); box((1.35, .1, 1.0), (DX + 1.05, -1.12, 2.0), BL, None, .06); PCF = Face(None, DX + 1.05, -1.2, 2.02, 1.1); box((1.4, .5, .1), (DX + .9, -1.1, 1.2), W_, None, .03); box((3, .1, 2.2), (DX - 1.2, 2.6, 4.0), BL, None, .05); box((.1, .14, 2.2), (DX - 1.2, 2.55, 4.0), W_); box((3, .14, .1), (DX - 1.2, 2.55, 4.0), W_)
UX = 200; floor(UX, "BFE3B4"); UN = empty((UX + .95, 1.4, 0)); box((4.6, 1.6, .35), (0, -.2, .17), GY, UN); box((4.2, 1.4, .3), (0, 0, .48), W_, UN); box((3.8, 1.0, 2.1), (0, .3, 1.6), M("E7C9A0"), UN); [cyl(.17, 2.0, (-1.6 + i * .8, -.5, 1.6), W_, UN) for i in range(5) if i != 2]; box((4.3, 1.5, .28), (0, 0, 2.72), W_, UN); prism([(-2.25, 0), (2.25, 0), (0, 1.25)], 1.4, (0, 0, 2.86), M("D65A5A"), UN); UF = Face(UN, 0, -.32, 1.75, 1.7)
C1 = [inst(COIN) for _ in range(3)]
# 2・4・5 点の広場
GX, N, Q = 300, 24, .5; box((13.0, 13.0, .3), (GX, 0, -.2), M("5B6B9A"), bevel=.1); box((13.0, 11, .3), (GX, -12.15, -.25), M("7C8DBE"), bevel=.1)
CELL = [(GX + (i - (N - 1) / 2) * Q, ((N - 1) / 2 - j) * Q) for j in range(N) for i in range(N)]; WT = [inst(CW) for _ in CELL]; rs = random.Random(7); ORD = list(range(N * N)); rs.shuffle(ORD); RK = {c: r for r, c in enumerate(ORD)}; CT = []
for n in range(N * N): i, j = n % N, n // N; CT.append(inst(CC[(i // 3 * 5 + j // 2 * 3 + (i // 3 * j // 2) % 3) % 8]))
GS = [Sign(k % 4, PAL[(k * 3 + 1) % 8]) for k in range(9)]; GP = [(-4.2, 3.6), (0.2, 4.4), (4.2, 3.4), (-2.2, 1.2), (2.4, .9), (-4.5, -1.2), (.2, -1.7), (4.4, -1.6), (-2.3, -4.0)]
# 3 看板を立てる
AX = 400; box((16, 14, .3), (AX, 0, -.3), M("5B6B9A"), bevel=0); [box((.93, .93, .3), (AX - 5.5 + i, -4.5 + j, -.13), W_, None, .03) for i in range(12) for j in range(11)]
AS = [Sign(0, "3A86FF"), Sign(3, "2EC4B6"), Sign(1, "FF7BAC")]; C3 = [inst(COIN) for _ in range(3)]
# 4 うわさ
TX = 500; floor(TX, "E6DBFF"); CR = [inst(SM[(i * 5 + 1) % 6]) for i in range(15)]; box((5.4, .4, 3.6), (TX, 2.6, 4.2), DK, None, .12); box((5.0, .1, 3.2), (TX, 2.38, 4.2), W_, None, .04); [box((.3, .4, 2.6), (TX + q * 2, 2.8, 1.2), DK) for q in (-1, 1)]
for i in range(10):
    for j in range(6):
        if random.random() < .3: box((.46, .06, .48), (TX - 2.25 + i * .5, 2.31, 2.9 + j * .52), M(PAL[(i * 3 + j * 5) % 8]), None, .02)
# 5 コインの山
MX = 600; floor(MX, "FFE9B0"); PIL = []
for i in range(190): r = 3.3 * math.sqrt(rs.random()); a = rs.uniform(0, 6.283); PIL.append((inst(COIN), r * math.cos(a), r * math.sin(a) * .8 + .3, max(.08, 1.5 * (1 - (r / 3.5) ** 2)) * rs.uniform(.75, 1), [rs.uniform(-1.3, 1.3), rs.uniform(-.5, .5), rs.uniform(0, 6.28)], rs.random()))
# 6 大きい箱 → 小さい箱
BX = 700; floor(BX, "DDF3FF"); BIG = empty((BX, .8, 0)); box((3.3, 2.2, 3.3), (0, 0, 1.65), M("FFB400"), BIG, .12); BGF = Face(BIG, 0, -1.14, 1.9, 2.6)
LX = 800; floor(LX, "D9F7E3"); LD = [Dot(PAL[i]) for i in range(5)]; LP = [(-1.95, .3), (0, .9), (1.95, .3), (-1.0, -1.0), (1.0, -1.0)]

CUT = [s - .12 for s in S]
IN0 = at(0, 1) if JA else .55; D0 = at(0, 2, .1) if JA else at(0, 1, .15)
B1 = at(1, 2) if JA else at(1, 1, .3); W2 = at(2, 1, -.1) if JA else S[2] + .5; N2 = at(2, 1, .25) if JA else at(2, 1, .3)
B3 = at(3, 1, -.05); B4 = at(4, 1, -.1); B5 = at(5, 1) if JA else at(5, 2, -.1); N5 = at(5, 2, .1) if JA else at(5, 2, .35)
B6 = at(6, 1, -.05); G6 = at(6, 2) if JA else at(6, 1, 1.0); DROP = END - .3
json.dump(dict(cut=CUT, in0=IN0, d0=D0, b1=B1, w2=W2, n2=N2, b3=B3, b4=B4, b5=B5, n5=N5, b6=B6, g6=G6, drop=DROP, land=.2), open(f"{W}/events.json", "w"))
def off():
    for p in PP + [ST, SU, DT, D2] + LD: p.off()
    for o in C0 + C1 + C3: o.location = HIDE
    for s in GS + AS: s.put(HIDE)
CAM0 = ((0, 0, 2.7), (0, -13.6, 4.2))
def gcam(t, a=0, z=0): s = .10 * math.sin(a); return ((GX, -1.2, 0), (GX + 25 * s, -19.0 + z, 24.5 - z))
def ground(t, wave=None, fill=None):
    """fill=(開始, 長さ)：広告で埋まっていく"""
    for n, (x, y) in enumerate(CELL):
        r = math.hypot(x - GX, y); k = back(t, wave + r * .11, .22) if wave is not None else 1
        c = cl((t - fill[0]) / fill[1]) if fill else 0; m = ease(t, fill[0] + (RK[n] / (N * N)) ** .6 * fill[1], .12) if fill else 0
        WT[n].location = (x, y, 0) if k > .02 and m < .99 else HIDE; WT[n].scale = (max(.01, k) * Q,) * 3
        CT[n].location = (x, y, .28 * math.sin(math.pi * m)) if m > .02 else HIDE; CT[n].scale = (Q, Q, max(.01, m) * Q * (1 + .5 * math.sin(math.pi * m)))
def update(t):
    off()
    if t < CUT[1] or t >= DROP:
        end = t >= DROP; q = t - .2; sq = .26 * math.exp(-q * 6) * abs(math.cos(q * 16)) if q > 0 and not end else 0; g = ease(t, IN0 - .1, .35) if not end else 0
        DT.put((-1.0 * g, -1.2, 6 * (END - t) if end else 2.2 * (1 - ease(t, -.3, .5))), t, 2.55 - .5 * g, sq, arm=1 if t > D0 and not end else 0, rot=.05 * math.sin(t * 5))
        if g > .02: ST.put((4.6 - 2.95 * g, -1.4, .4 * abs(math.sin(t * 8)) if t > D0 else 0), t, 0, arm=1 if t > D0 else 0, k=1.3)
        if t > D0 and not end:
            for i, o in enumerate(C0): u = (t - D0) * 1.5 - i * .12; o.location = (-2.2 + i * .85, -1.7, 5.0 + 1.6 * math.sin(min(3.14, max(0, u) * 2.2)) - 1.2) if 0 < u < 1.6 else HIDE; o.scale = (1.5,) * 3; o.rotation_euler = (0, 0, t * 9 + i)
        sh = .09 * math.exp(-q * 5) * math.sin(q * 60) if q > 0 and not end else 0
        return [dict(cam=((0, 0, 2.7 + sh), (0, -13.6 + .5 * g, 4.2)), poly=FULL, bg=("burst",), anc=dict(d=(-1.0 * g, -1.7, 3.0 - .5 * g), s=(1.65, -1.4, 3.1)))]
    if t < CUT[2]:
        e = ease(t, B1 - .05, .22); u, d = split(e, 880); PCF.set(t); ST.put((DX - .85, .35, .3), t, 0, hands=[(-.3, -.85, .85 + .07 * math.sin(t * 25)), (.4, -.85, .85 - .07 * math.sin(t * 25))], k=1.15)
        r = [dict(cam=((DX, 0, 2.4), (DX, -12.2, 3.5)), poly=u, bg=("dots", "FFD9A8", "FFB866"), anc=dict(s=(DX - .85, .3, 3.3)))]
        if e > .02:
            UF.set(t, False); UN.scale = (1, 1, 1 + .03 * math.sin(t * 9)); SU.put((UX - 1.95, -1.6, 0), t, 0, sad=True, k=1.0, rot=.05 * math.sin(t * 30))
            for i, o in enumerate(C1): v = cl((t - B1 - .25 - i * .13) / 1.0); o.location = (UX - 1.95 + 1.9 * v, -1.7, 1.3 + 2.4 * math.sin(math.pi * .75 * v)) if 0 < v < 1 else HIDE; o.rotation_euler = (0, 0, t * 9)
            r.append(dict(cam=((UX - .1, 0, .8), (UX - .1, -12.4, 2.3)), poly=d, bg=("gloom",), anc=dict(s=(UX - 1.95, -1.6, 2.4), u=(UX + .9, .8, 4.3))))
        return r
    if t < CUT[3]:
        ground(t, wave=W2); k = 2.3; ST.put((GX - 3.3, -8.6, 0), t, 0, k=k, arm=1 if t > N2 else 0, up=.2 * abs(math.sin(t * 8)) if t > N2 else 0, turn=0); ST.o.rotation_euler = (-.6, 0, 0); DT.put((GX + 3.2, -8.6, .5 * abs(math.sin(t * 8))), t, 2.4, arm=1); DT.o.rotation_euler = (-.6, 0, 0)
        for n in range(N * N): CT[n].location = HIDE
        return [dict(cam=((GX, -2.6, 0), (GX, -21.0, 25.5 + 1.5 * ease(t, CUT[2], 1.5))), poly=FULL, bg=("dots",), anc=dict(s=(GX - 3.3, -8.6, 5.2)))]
    DT.o.rotation_euler = (0, 0, 0)
    if t < CUT[4]:
        z = ease(t, B3 - .05, .3)
        for i, x in enumerate((-2.0, 0, 2.0)):
            c = B3 + .12 + i * .3; j = hop(t, c - .25, .3, .7); PP[i].put((AX + x, -1.9 + .2 * (i == 1), j), t, i, arm=1, k=.88); AS[i].put((AX + x, .5 - .2 * (i == 1), 0), back(t, c, .25) * 1.28, .05 * math.sin(t * 9 + i))
            if t < c: u = cl((t - CUT[3] - .15 - i * .18) / .5); C3[i].location = (AX + x + .55, -2.3, 2.5 + .7 * math.sin(math.pi * u)); C3[i].scale = (1.25,) * 3; C3[i].rotation_euler = (0, 0, t * 6)
        return [dict(cam=((AX, 0, 1.9 + .4 * z), (AX, -12.4 - 1.0 * z, 5.6)), poly=FULL, bg=("dots", "FFE9A8", "FFC94D") if t < B3 else ("burst", "A5F0E0", "5AD6C0"), anc={f"s{i}": (AX + x, .4, 4.0) for i, x in enumerate((-2.0, 0, 2.0))})]
    if t < B4:
        for i, o in enumerate(CR): x, y = (i % 5 - 2) * 1.2 + (.35 if i // 5 % 2 else -.1), .6 - i // 5 * 1.35; o.location = (TX + x, y, .35 * abs(math.sin(t * 9 + i * 1.3))); o.scale = (1.15,) * 3; o.rotation_euler = (0, .08 * math.sin(t * 8 + i), 0)
        return [dict(cam=((TX, 0, 2.7), (TX, -13.2, 4.6)), poly=FULL, bg=("burst", "D9C6FF", "B79AF5"), anc=dict(a=(TX - 1.8, -2, 2.0), b=(TX + 1.6, -.7, 2.2)))]
    if t < B5:
        L_ = CUT[5] - B4; ground(t, fill=(B4, L_ * .92))
        for i, (s, (x, y)) in enumerate(zip(GS, GP)): k = back(t, B4 + .1 + i * L_ * .09, .25); s.put((GX + x, y, .2), k * 1.35, .06 * math.sin(t * 9 + i)); s.o.rotation_euler = (-.45, .06 * math.sin(t * 9 + i), 0)
        q = t - CUT[5]
        c = ((GX, -.6, 0), (GX, -19.5 + (1.5 * ease(t, CUT[5], .4)), 25.5 - 2.0 * ease(t, CUT[5], .4)))
        return [dict(cam=c, poly=FULL, bg=("burst",), anc={})]
    if t < CUT[6]:
        L_ = CUT[6] - B5
        for o, x, y, h, ro, u in PIL: k = (t - B5 - u * L_ * .7 + .3) / .32; g = cl(k); o.location = (MX + x, y, h + 9 * (1 - g)) if k > 0 else HIDE; o.rotation_euler = (ro[0], ro[1] + (1 - g) * 6, ro[2]); o.scale = (1.45,) * 3
        s = ease(t, B5, L_ * .7); ST.put((MX - .9, -.5, .1 + 1.1 * s), t, 0, arm=1, k=1.25, up=.25 * abs(math.sin(t * 9))); DT.put((MX + 1.25, -.7, .1 + 1.0 * s + .25 * abs(math.cos(t * 9))), t, 1.35, arm=1)
        return [dict(cam=((MX, 0, 2.7), (MX, -13.2, 4.6)), poly=FULL, bg=("burst", "FFE03A", "FFB400"), anc={})]
    e = ease(t, B6 - .05, .22); u, d = split(e, 900); BGF.set(t); BIG.scale = (1 + .02 * math.sin(t * 9), 1, 1 - .02 * math.sin(t * 9))
    PP[0].put((BX - 2.0, -1.7, 0), t, 1, sad=True, k=.95); PP[2].put((BX + 2.0, -1.7, 0), t, 3, sad=True, k=.95); r = [dict(cam=((BX, 0, 2.3), (BX, -13.2, 3.7)), poly=u, bg=("gloom",), anc=dict(b=(BX, -.3, 3.9), p=(BX - 2.0, -1.7, 2.2)))]
    if e > .02:
        h = t > G6
        for i, (o, (x, y)) in enumerate(zip(LD, LP)): g = back(t, B6 + .02 + i * .05, .35); o.put((LX + x * g, y, .5 * (1 - g) + (.35 * abs(math.sin(t * 9 + i)) + (1.8 if i < 3 else 0) * ease(t, G6 - .1, .2) if i < 3 else .2 * abs(math.sin(t * 9 + i)))), t, .95 * max(.3, min(1.1, g)), arm=1, ph=i)
        if h:
            for i in range(3): PP[(1, 3, 4)[i]].put((LX + LP[i][0], LP[i][1] - .1, .35 * abs(math.sin(t * 9 + i))), t, i, arm=1, k=.95)
        r.append(dict(cam=((LX, 0, 1.05), (LX, -13.0, 2.9)), poly=d, bg=("burst", "BDF5D3", "6FDD9C"), anc=dict(m=(LX, .9, 3.6))))
    return r
run(update)
