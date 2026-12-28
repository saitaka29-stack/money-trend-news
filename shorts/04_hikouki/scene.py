"""飛行機の座席：3席の椅子取り合戦 → 100席の機内 → 来ない人 → 飛び立つ空席 → 予測メガネ → 便の変更"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../common"))
from comic import *
P = json.load(open(f"{W}/phrases.json")); JA = len(P[0]) > 1
at = lambda i, j, k=0: S[i] + P[i][j][0] + k          # 句の始まりの時刻
SKIN = ["FFD2A6", "F3B98A", "C98A5B", "FFDFBF", "8D5A3B"]; CL = ["FF5A5F", "3A86FF", "2EC4B6", "FFB400", "8338EC", "FF7BAC"]; HR = ["4A2E20", "221A1A", "D98A3D", "6B4226", "15151C", "B5482F"]

class Person:
    def __init__(s, i, staff=False):
        s.o = empty(); s.b = empty((0, 0, 0), s.o); sk, c, h = M(SKIN[i % 5]), M("26356B" if staff else CL[i % 6]), M(HR[i % 6])
        ball(.5, (0, 0, .62), c, s.b, (1, .85, 1.1), 32); ball(.52, (0, 0, 1.45), sk, s.b, (1, .95, .95), 32)
        ball(.55, (0, .1, 1.57), h, s.b, (1, .97, .9), 32)
        if i % 3 == 1: [ball(.2, (q * .52, .1, 1.7), h, s.b) for q in (-1, 1)]
        if i % 3 == 2: ball(.24, (0, .1, 2.12), h, s.b)
        s.f = Face(s.b, 0, -.47, 1.42, 1.1); s.h = [ball(.14, (q * .56, -.1, .75), sk, s.b) for q in (-1, 1)]
        s.ft = [ball(.17, (q * .22, -.05, .1), M("2A2438"), s.o, (1, 1.4, .8)) for q in (-1, 1)]
        if staff:
            cyl(.5, .22, (0, .02, 2.0), M("26356B"), s.b); cyl(.53, .07, (0, -.06, 1.89), M("FFD23F"), s.b); box((.16, .1, .16), (0, -.42, .95), M("FF4D4D"), s.b)
            s.g = empty((0, -.6, 1.42), s.b)
            for q in (-1, 1):
                bpy.ops.mesh.primitive_torus_add(major_radius=.2, minor_radius=.035, location=(q * .235, 0, 0), rotation=(math.pi / 2, 0, 0)); fin(bpy.context.object, M("FF3D3D"), s.g)
            box((.1, .05, .05), (0, 0, .03), M("FF3D3D"), s.g, 0)
    def put(s, loc, t, ph=0, sit=False, sad=False, up=0, k=1, rot=0, sq=0, arm=None):
        """arm: 0=ふつう 1=ばんざい"""
        s.o.location = loc; s.o.scale = (k * (1 + sq * .6), k * (1 + sq * .6), k * (1 - sq)); s.o.rotation_euler = (0, rot, 0)
        s.b.location.z = .05 * abs(math.sin(t * 7 + ph)) + up; a = up and 1 if arm is None else arm
        for q, h in zip((-1, 1), s.h): h.location = (q * (.56 + .1 * a), -.1 - .1 * a, .75 + 1.05 * a + a * .1 * math.sin(t * 22 + q))
        for q, f in zip((-1, 1), s.ft): f.location = (q * .22, -.62 if sit else -.05, .28 if sit else .1)
        s.f.set(t, sad, ph)
    def off(s): s.o.location = HIDE
class Seat:
    def __init__(s, x, c="3F7BFF", d="2C57C9"):
        s.o = empty((x, 0, 0)); s.b = empty((0, 0, 0), s.o); c, d = M(c), M(d)
        box((1.42, 1.15, .95), (0, 0, .52), c, s.b, .14); box((1.42, .34, 2.2), (0, .62, 1.75), c, s.b, .14); box((1.0, .36, .55), (0, .55, 3.0), M("FFFFFF"), s.b, .1)
        for q in (-1, 1): box((.17, 1.15, .24), (q * .74, -.02, 1.2), d, s.b, .06)
        s.f = Face(s.b, 0, -.6, .6, 1.35); s.t = [ball(.075, HIDE, M("7FE0FF"), s.b, (1, .6, 1.5)) for _ in range(4)]
    def put(s, t, sad=False, cry=False, j=0, sq=0, ph=0):
        s.f.set(t, sad, ph); s.b.location.z = j; s.b.scale = (1 + sq * .5, 1, 1 - sq)
        for i, b in enumerate(s.t):
            u = (t * 1.3 + i * .5) % 1; q = -1 if i % 2 else 1; b.location = (q * (.32 + .22 * u), -.68, .5 - .45 * u + .2 * math.sin(math.pi * u)) if cry else HIDE

# ---------- 3席 ----------
box((8.5, 12, .3), (0, -2.5, -.15), M("FFF3DC"), bevel=.05); box((1.0, 11.9, .02), (3.3, -2.5, .01), M("FF8A7A"), bevel=0)
SX = (-1.72, 0, 1.72); SEAT = [Seat(x) for x in SX]; PP = [Person(i) for i in range(5)]; NAV = Person(4, True)
def cabin(t, who=(0, 1, 2), sad=False, sq=0, jump=0):
    for i, x in enumerate(SX):
        SEAT[i].put(t, sad, j=0, sq=sq, ph=i)
        if i in who: PP[i].put((x, -.12, .82 - sq * .7 + jump * abs(math.sin(t * 9 + i))), t, i, sit=True, sad=sad, sq=sq, arm=jump and 1)
        else: PP[i].off()
# ---------- 100席の機内 ----------
GX = 200
def joined(parts):
    bpy.ops.object.select_all(action="DESELECT")
    for o in parts: o.select_set(True)
    bpy.context.view_layer.objects.active = parts[0]; bpy.ops.object.convert(target="MESH"); bpy.ops.object.join(); o = bpy.context.object; bpy.ops.object.transform_apply(); o.location = HIDE; return o.data
def small(i):
    c, h = M(CL[i % 6]), M(HR[i % 6]); p = [ball(.36, (0, 0, .5), c, None, (1, .85, 1.1), 16), ball(.37, (0, 0, 1.08), M(SKIN[i % 5]), seg=16), ball(.38, (0, .15, 1.2), h, None, (1, 1, .85), 16)]
    return joined(p + [ball(.065, (q * .15, -.35, 1.08), EYE, seg=8) for q in (-1, 1)])
def inst(me, loc=HIDE): o = bpy.data.objects.new("i", me); sc.collection.objects.link(o); o.location = loc; return o
SM = [small(i) for i in range(6)]
MS = joined([box((.84, .8, .4), (0, 0, .2), M("3F7BFF"), None, .06), box((.84, .2, 1.0), (0, .42, .6), M("2C57C9"), None, .06)])
CELL = [(GX + (1 if i > 4 else -1) * (.95 + (i - 5 if i > 4 else 4 - i) * 1.02), 6.9 - j * 1.42) for j in range(10) for i in range(10)]
for x, y in CELL: inst(MS, (x, y, 0))
TILT = -.55     # 上から見ても顔が見えるように、少し上を向かせる
CR = [inst(SM[(i * 7 + i // 10 * 3) % 6]) for i in range(100)]; EX = [inst(SM[i]) for i in (0, 3, 5)]
for o in CR + EX: o.rotation_euler = (TILT, 0, 0)
GONE = (43, 58, 76)
W_ = M("FFFFFF")
box((12.2, 17.2, .5), (GX, .5, -.3), W_, bevel=.2); box((11.4, 16.4, .1), (GX, .5, -.03), M("DDEBFA"), bevel=.02); box((.8, 16.4, .02), (GX, .5, .04), M("A9C4E8"), bevel=0)
ball(1, (GX, -8.0, -.45), W_, None, (6.1, 4.6, .7), 48); ball(1, (GX, 9.0, -.45), W_, None, (6.1, 3.4, .6), 48)
box((30, 5.4, .3), (GX, -.6, -.6), M("C9D6E8"), bevel=.1)
for q in (-1, 1):
    ball(.42, (GX + q * 1.5, -9.8, .2), EYE, None, (1, 1.15, .5)); ball(.13, (GX + q * 1.5 - .14, -9.6, .42), WHITE, None, (1, 1, .4)); ball(.4, (GX + q * 2.7, -10.2, .08), PINK, None, (1.2, .7, .4))
line([(GX + math.cos(math.pi * i / 12) * .55, -10.3 - math.sin(math.pi * i / 12) * .4, .3) for i in range(13)], .09, EYE)
EPOS = [(GX + 7.75, 3.0 - i * 2.9) for i in range(3)]
def cabin100(t, fill, extra, swap=None):
    for i, (o, (x, y)) in enumerate(zip(CR, CELL)):
        k = back(t, fill + (i // 10 + i % 10 * .35) * .055, .22) if fill else 1; z = .3 + .1 * abs(math.sin(t * 7 + i))
        if swap and i in GONE: g = ease(t, swap + GONE.index(i) * .1, .25); k = 1 - g; z += 1.8 * g
        o.location = (x, y, z) if k > .01 else HIDE; o.scale = (max(.01, k),) * 3
    for i, o in enumerate(EX):
        k = back(t, extra + i * .1, .25) * 2.2 if extra else 2.2; a = Vector((*EPOS[i], .0 + .55 * abs(math.sin(t * 9 + i)))); g = 0
        if swap: g = ease(t, swap + .5 + i * .13, .4); a = a.lerp(Vector((*CELL[GONE[i]], .3)), g); a.z += 4 * math.sin(math.pi * g)
        o.location = a if k > .01 else HIDE; o.scale = (max(.01, k - 1.2 * g),) * 3
GCAM = ((GX + 1.5, -1.3, 0), (GX + 1.5, -19.5, 31))
# ---------- ふとん ----------
BX = 400; box((12, 12, .3), (BX, 0, -.15), M("E9DAF7"), bevel=0); box((3.0, 4.2, .7), (BX, .4, .35), M("B98250"), None, .1); box((2.9, 4.0, .4), (BX, .3, .8), W_, None, .15)
box((3.2, .3, 2.3), (BX, 2.5, 1.0), M("9C6A3E"), None, .12); box((1.7, .95, .4), (BX, 1.55, 1.2), W_, None, .18)
ZZ = Person(2); ZZ.o.location = (BX, .95, 1.42); ZZ.o.rotation_euler = (-1.0, 0, 0); ZB = ball(1, (BX, -.6, 1.05), M("FF9FB2"), None, (1.52, 1.75, .8), 40)
CK = empty((BX + 2.2, .1, 0)); box((1.0, 1.0, 1.3), (0, .3, .65), M("9C6A3E"), CK, .08); CB = empty((0, .1, 1.85), CK); cyl(.5, .28, (0, 0, 0), M("FF4D4D"), CB, rot=(math.pi / 2, 0, 0)); cyl(.4, .3, (0, -.02, 0), W_, CB, rot=(math.pi / 2, 0, 0))
line([(0, -.2, .25), (0, -.2, 0), (.18, -.2, -.08)], .035, EYE, CB); [ball(.17, (q * .34, 0, .52), M("FFD23F"), CB) for q in (-1, 1)]
# ---------- 飛行機 ----------
AX = 600; AP = empty((AX, 0, 0)); ball(1, (0, 0, 0), W_, AP, (1.35, 2.9, 1.3), 48); [ball(1, (q * 2.0, .5, -.25), M("3F7BFF"), AP, (1.9, .75, .14), 32).__setattr__("rotation_euler", (0, 0, q * .25)) for q in (-1, 1)]
ball(1, (0, 2.45, 1.05), M("FF5A5F"), AP, (.16, .7, 1.05), 24); ball(1, (0, 2.5, .3), M("3F7BFF"), AP, (1.3, .4, .1), 24); AF = Face(AP, 0, -2.72, .02, 2.1)
for q in (-1, 1): AP_E = cyl(.36, .9, (q * 1.9, .1, -.62), M("FFB400"), AP, rot=(math.pi / 2, 0, 0))
CLD = []
for i in range(7):
    c = empty(); [ball(r, (x, 0, z), W_, c, seg=20) for r, x, z in ((.7, 0, 0), (.5, .75, -.12), (.52, -.72, -.1))]; CLD.append(c)
# ---------- 予測メガネの係員 ----------
DX = 800; ST = Person(1, True); box((14, 9, .3), (DX, 0, -.15), M("FFE7C2"), bevel=0); box((3.6, 1.0, 1.15), (DX, -1.0, .57), M("3F7BFF"), None, .12); box((3.9, 1.2, .18), (DX, -1.0, 1.2), W_, None, .06)
TK = []
for i in range(3):
    e = empty(); box((1.05, .06, .55), (0, 0, 0), M(("FF5A5F", "FFB400", "2EC4B6")[i]), e, .05); box((.7, .08, .12), (-.08, 0, .1), W_, e, .02); box((.45, .08, .1), (-.2, 0, -.12), W_, e, .02); TK.append(e)
# ---------- 便の変更 ----------
CX = 1000; box((14, 10, .3), (CX, 0, -.15), M("D9F2E6"), bevel=0); SB = Person(1, True); CU = Person(3)
EN = empty(); box((1.0, .07, .62), (0, 0, 0), W_, EN, .04); line([(-.45, -.05, .27), (0, -.05, -.03), (.45, -.05, .27)], .025, M("D65A5A"), EN)
COIN = [cyl(.25, .08, (-.3 + i * .3, .06, .4 + .1 * (i == 1)), M("FFD23F"), EN, rot=(math.pi / 2, 0, 0)) for i in range(3)]

# ---------- 時間割 ----------
FILL, EXT = S[1] - .1, at(1, 2 if JA else 1, 0 if JA else .15)
B2 = at(2, 1, .35) if JA else S[2] + D[2] * .55
B3 = at(3, 1) if JA else S[3] + D[3] * .52
G4 = at(4, 2, -.1) if JA else S[4] + D[4] * .52
B5 = at(5, 1, -.05); OK5 = at(5, 2, .25) if JA else at(5, 1, 1.05)
N6 = at(6, 1); DROP = END - .3
CUT = [s - .12 for s in S]
json.dump(dict(fill=FILL, ext=EXT, b2=B2, b3=B3, g4=G4, b5=B5, ok5=OK5, n6=N6, drop=DROP, cut=CUT, land=.2, glint=S[4] + D[4] * (.33 if JA else .2)), open(f"{W}/events.json", "w"))
C3 = lambda z=0: ((0, 0, 2.15 - .1 * z), (0, -13.6 + z, 4.3))
def update(t):
    for p in PP + [NAV, ST, SB, CU]: p.off()
    for o in CLD + TK: o.location = HIDE
    EN.location = HIDE
    if t < CUT[1]:       # 椅子取り合戦
        q = (t - .2); sq = .22 * math.exp(-q * 6) * abs(math.cos(q * 16)) if q > 0 else 0; cabin(t, sad=t > .2, sq=sq)
        PP[3].put((0, -.1, 2.95 - sq * 1.2 + 2.2 * (1 - ease(t, -.3, .5))), t, 3, sit=True, sad=t > .3, arm=1, rot=.12 * math.sin(t * 9))
        x = 3.6 - 2.3 * ease(t, .45, .45); PP[4].put((x, -2.3, .75 * abs(math.sin(max(0, t - .45) * 6.5))), t, 1, sad=True, arm=1) if t > .4 else None
        shake = .09 * math.exp(-q * 5) * math.sin(q * 60) if q > 0 else 0; c = C3(.6 * ease(t, 0, CUT[1])); c = ((c[0][0], c[0][1], c[0][2] + shake), c[1])
        return [dict(cam=c, poly=FULL, bg=("burst",), anc=dict(p4=(0, 0, 5), p5=(x, -2.3, 2.7)))]
    if t < CUT[2]:       # 100席に103人
        cabin100(t, FILL, EXT); z = ease(t, CUT[1], .5); return [dict(cam=(GCAM[0], (GX + 1.5, -19.5, 32.5 - 1.5 * z)), poly=FULL, bg=("dots", "FFE9A8", "FFC94D"), anc=dict(ex=(EPOS[1][0], EPOS[1][1], 1), exb=(EPOS[2][0], EPOS[2][1] - 1.4, 0)))]
    if t < CUT[3]:       # 来ない人
        e = ease(t, B2 - .05, .22); u, d = split(e); b = .04 * math.sin(t * 5); ZB.scale = (1.52, 1.75, .8 + b); ZZ.b.location.z = b; ZZ.f.set(0, False)
        for y in ZZ.f.eyes: y.scale = (1.3, .5, .14)
        CB.rotation_euler = (0, .22 * math.sin(t * 60), 0); CB.location = (.03 * math.sin(t * 70), .1, 1.85 + .06 * abs(math.sin(t * 40)))
        zy = 1 - e; r = [dict(cam=((BX + .55, .3, 1.25), (BX + .55, -10.2 - 2.0 * zy, 7.2 + 1.5 * zy)), poly=u, bg=("dots", "CDB9F2", "A98BE0"), anc=dict(z=(BX - .6, 1, 2.9), clk=(BX + 2.2, 0, 2.7)))]
        if e > .02: cabin(t, (0, 2)); SEAT[1].put(t, True, True); r.append(dict(cam=((0, 0, .7), (0, -12.6, 2.3)), poly=d, bg=("gloom",), anc=dict(em=(0, 0, 3.6))))
        return r
    if t < CUT[4]:       # 飛び立つ
        e = ease(t, B3 - .05, .22); u, d = split(e); q = ease(t, CUT[3] - .1, .9)
        AP.location = (AX - 1.4 + 1.5 * q, 3 - 3 * q, -1.4 + 1.5 * q + .12 * math.sin(t * 8)); AP.rotation_euler = (-.22, .12 * math.sin(t * 3), -.42); AF.set(t)
        for i, c in enumerate(CLD): x = 9 - (t * 7 + i * 2.6) % 18; c.location = (AX + x, 3.5 + i % 3, (-4.2, 3.4, -2.6, 4.6, -5.4, 2.4, 5.6)[i] * (1 - .35 * e)); c.scale = (.8 + .12 * i,) * 3
        r = [dict(cam=((AX, 0, .1), (AX, -14.5 + 1.2 * e, 1.2)), poly=u, bg=("speed",), anc=dict(ap=(AX, 0, 2.2)))]
        if e > .02: cabin(t, ()); SEAT[1].put(t, True, True, sq=.05 * math.sin(t * 8)); r.append(dict(cam=((0, 0, .45), (0, -9.2, 1.6)), poly=d, bg=("gloom", "7E88B8", "3D4576"), anc=dict(em=(0, 0, 2.2))))
        return r
    if t < G4:           # 予測メガネ
        ST.put((DX, .35, .35), t, sad=False, up=hop(t, S[4], .4, .3), arm=0, k=1.15); ST.g.location.z = 1.42 + .9 * (1 - ease(t, S[4] - .05, .3))
        for i, k in enumerate(TK): a = t * 2.4 + i * 2.094; k.location = (DX + 2.0 * math.cos(a), .3 + 1.0 * math.sin(a), 3.6 + .25 * math.sin(t * 5 + i)); k.rotation_euler = (0, .3 * math.sin(t * 4 + i), 0)
        z = ease(t, CUT[4], 1.4); return [dict(cam=((DX, 0, 2.1), (DX, -11.6 + 1.6 * z, 3.0)), poly=FULL, bg=("burst", "A5F0E0", "5AD6C0"), anc=dict(gl=(DX + .35, -.3, 2.2)))]
    if t < CUT[5]:
        cabin100(t, None, None, G4 + .15); return [dict(cam=GCAM, poly=FULL, bg=("dots", "FFE9A8", "FFC94D"), anc=dict(ex=(EPOS[1][0], EPOS[1][1], 1), **{f"g{i}": (*CELL[c], 2) for i, c in enumerate(GONE)}))]
    if t < CUT[6]:       # 予測が外れたら
        e = ease(t, B5 - .05, .22); u, d = split(e, 900); cabin(t, sad=False); PP[3].put((.86, -2.3, .5 * abs(math.sin(t * 8))), t, 3, sad=True, arm=1)
        r = [dict(cam=((0, 0, 2.15 - .1 * e), (0, -13.4 + .4 * e, 4.4)), poly=u, bg=("burst", "FF9B8A", "FF6B5E"), anc=dict(p4=(.86, -2.3, 2.7)))]
        if e > .02:
            g = ease(t, OK5 - .3, .4); SB.put((CX - 1.45, 0, 0), t, 1, arm=0); h = t > OK5; CU.put((CX + 1.45, 0, .55 * abs(math.sin((t - OK5) * 8)) if h else 0), t, 3, sad=not h, arm=1 if h else 0)
            EN.location = (CX - .45 + .9 * g, -1.0, 1.0 + .1 * math.sin(t * 9) + .9 * math.sin(math.pi * g)); k = back(t, B5 + .12, .3) * 1.15; EN.scale = (max(.01, k),) * 3; EN.rotation_euler = (0, .1 * math.sin(t * 7), 0)
            r.append(dict(cam=((CX, 0, .7), (CX, -11.8, 2.15)), poly=d, bg=("dots", "BDF5D3", "6FDD9C"), anc=dict(en=(CX - .45 + .9 * g, -1, 1.9), cu=(CX + 1.45, 0, 2.4))))
        return r
    # 満席 → 係員 → 最初へ
    dr = ease(t, DROP - .2, .3); cabin(t, jump=.22 * (1 - dr)); n = back(t, N6 - .1, .3) * (1 - dr)
    if n > .02: NAV.put((0, -3.0, -2.6 + 2.6 * n), t, 0, arm=1, k=1.0); NAV.g.location.z = 1.42
    if t > DROP: PP[3].put((0, -.1, 3.72 + 6 * (END - t)), t, 3, sit=True, arm=1)
    return [dict(cam=C3(.5 * (1 - dr)), poly=FULL, bg=("burst",), anc=dict(nav=(0, -3, 2.5)))]
run(update)
