"""掃除機と航空券：おまけの飛行機 → 赤いバス → 天びん → 書類の壁 → 申込書のなだれ → お金を吸う掃除機 → 電卓"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../common"))
from comic import *
import comic_cast
from comic_cast import *
P = json.load(open(f"{W}/phrases.json")); JA = len(P[1][0]) and any("ぁ" <= c <= "ん" for c in json.load(open(f"{W}/lines.json"))[0])
at = lambda i, j, k=0: S[i] + P[i][min(j, len(P[i]) - 1)][0] + k
W_, RED, DK, BL, YL, GY = M("FFFFFF"), M("FF4B4B"), M("2A2438"), M("7FD3FF"), M("FFD23F"), M("AEB6C8")
def floor(x, c): box((16, 15, .3), (x, -1.5, -.15), M(c), bevel=0)
class Vac:
    """顔のある掃除機。pts=ホースの通り道、noz=吸い口の (位置, 傾き)"""
    def __init__(s, pts, noz):
        s.o = empty(HIDE); s.b = empty((0, 0, 0), s.o); ball(1, (0, 0, .95), RED, s.b, (1.25, 1.1, .85), 40); ball(1, (0, .02, .72), M("C93232"), s.b, (1.31, 1.16, .32), 40); ball(.5, (0, .15, 1.62), W_, s.b, (1.1, 1, .5), 24)
        for q in (-1, 1): cyl(.42, .26, (q * 1.12, .25, .42), DK, s.b, rot=(0, math.pi / 2, 0)); cyl(.2, .3, (q * 1.13, .25, .42), YL, s.b, rot=(0, math.pi / 2, 0))
        s.f = Face(s.b, 0, -1.06, 1.02, 1.75); line(pts, .13, DK, s.b); s.n = empty(noz[0], s.b); s.n.rotation_euler = (0, noz[1], 0)
        box((1.0, .5, .3), (0, 0, 0), YL, s.n, .08); box((.86, .4, .06), (0, 0, -.15), DK, s.n, .01)
    def put(s, loc, t, k=1, sad=False, sq=0, rot=0):
        s.o.location = loc; s.b.scale = (k * (1 + sq * .6), k * (1 + sq * .6), k * (1 - sq)); s.b.rotation_euler = (0, rot, 0); s.f.set(t, sad)
arc = lambda x0, z0, x1, z1, h, n=16: [(x0 + (x1 - x0) * i / n, .15 - .5 * i / n, z0 + (z1 - z0) * i / n + h * math.sin(math.pi * i / n)) for i in range(n + 1)]
V0 = Vac(arc(.1, 1.75, 1.95, .35, 1.7), ((1.95, -.35, .2), 0)); V1 = Vac(arc(.1, 1.75, 1.95, .35, 1.7), ((1.95, -.35, .2), 0)); V2 = Vac(arc(.1, 1.75, 1.25, 3.0, .75), ((1.35, -.35, 2.95), -math.pi / 2 - .35))
class Plane:
    def __init__(s, c):
        s.o = empty(HIDE); c = M(c); ball(1, (0, 0, 0), W_, s.o, (1.25, 2.4, 1.2), 40)
        for q in (-1, 1): z = ball(1, (q * 1.9, .4, -.2), c, s.o, (1.7, .7, .14), 24); z.rotation_euler = (0, 0, q * .25)
        ball(1, (0, 2.0, 1.0), c, s.o, (.16, .65, 1.0), 20); s.f = Face(s.o, 0, -2.25, .02, 2.0)
    def put(s, loc, t, k=.4, rz=0, ry=0): s.o.location = loc; s.o.scale = (k,) * 3; s.o.rotation_euler = (-.12, ry, rz); s.f.set(t)
    def off(s): s.o.location = HIDE
PL = [Plane("3A86FF"), Plane("FF9F1C")]
_c = comic_cast.CL[0]; comic_cast.CL[0] = "2F3652"; BOSS = Person(0); comic_cast.CL[0] = _c
prism([(-.09, 1.02), (.09, 1.02), (.13, .62), (0, .5), (-.13, .62)], .08, (0, -.47, 0), RED, BOSS.b, .02); [ball(.13, (q * .1, -.52, 1.22), M("4A2E20"), BOSS.b, (1.1, .5, .5), 14) for q in (-1, 1)]
PP = [Person(i) for i in range(6)]
def joined(parts):
    bpy.ops.object.select_all(action="DESELECT")
    for o in parts: o.select_set(True)
    bpy.context.view_layer.objects.active = parts[0]; bpy.ops.object.convert(target="MESH"); bpy.ops.object.join(); o = bpy.context.object; bpy.ops.object.transform_apply(); o.location = HIDE; return o.data
def inst(me, loc=HIDE): o = bpy.data.objects.new("i", me); sc.collection.objects.link(o); o.location = loc; return o
def small(i):
    p = [ball(.36, (0, 0, .5), M(CL[i % 6]), None, (1, .85, 1.1), 16), ball(.37, (0, 0, 1.08), M(SKIN[i % 5]), seg=16), ball(.38, (0, .15, 1.2), M(HR[i % 6]), None, (1, 1, .85), 16)]
    p += [ball(.1, (q * .42, -.05, 1.35), M(SKIN[i % 5]), seg=10) for q in (-1, 1)]
    return joined(p + [ball(.065, (q * .15, -.35, 1.08), EYE, seg=8) for q in (-1, 1)])
SM = [small(i) for i in range(6)]
PAPER = joined([box((1.1, .82, .05), (0, 0, 0), W_, None, .01), box((.8, .07, .06), (0, .22, 0), M("5C6B8A"), None, 0), box((.8, .07, .06), (0, .04, 0), M("9AA7C0"), None, 0), box((.5, .07, .06), (-.15, -.14, 0), M("9AA7C0"), None, 0), box((.2, .16, .06), (.32, -.24, 0), RED, None, 0)])
THICK = joined([box((1.3, .95, .2), (0, 0, 0), W_, None, .02), box((1.32, .97, .05), (0, 0, 0), M("C9D2E3"), None, 0)])
TICK = joined([box((.72, .06, .4), (0, 0, 0), YL, None, .03), box((.42, .08, .09), (-.08, 0, .06), W_, None, 0), box((.1, .08, .36), (.24, 0, 0), RED, None, 0)])
COIN = joined([cyl(.26, .09, (0, 0, 0), YL, None, rot=(math.pi / 2, 0, 0), v=24), cyl(.17, .11, (0, 0, 0), M("FFB400"), None, rot=(math.pi / 2, 0, 0), v=20)])

# 0 ステージ
floor(0, "FFF3DC"); cyl(2.3, .5, (0, 0, .25), M("FF9BB0"), None, .08, v=64); cyl(2.05, .12, (0, 0, .53), W_, None, .03, v=64); T0 = [inst(TICK) for _ in range(2)]
# 1 赤い2階建てバス
BX = 100; box((30, 12, .3), (BX, -3, -.15), M("8C93A8"), bevel=0); [box((1.6, .2, .02), (BX - 12 + 3 * i, -2.0, .01), W_, bevel=0) for i in range(9)]
BUS = empty((BX, 0, 0)); box((5.6, 1.9, 3.3), (0, 0, 2.1), RED, BUS, .22); box((5.7, 1.98, .16), (0, 0, 2.05), W_, BUS, .02)
for i in range(4): box((1.02, .1, .8), (-1.95 + 1.3 * i, -.95, 3.05), BL, BUS, .05)
for x in (-1.95, 1.95): box((1.02, .1, .7), (x, -.95, 1.4), BL, BUS, .05)
BF = Face(BUS, 0, -1.02, 1.42, 1.9); WH_ = [cyl(.52, .3, (q * 1.75, -.85, .5), DK, BUS, rot=(math.pi / 2, 0, 0)) for q in (-1, 1)]; [cyl(.24, .34, (q * 1.75, -.86, .5), GY, BUS, rot=(math.pi / 2, 0, 0)) for q in (-1, 1)]
# 2 天びん
SX = 200; floor(SX, "E4F0FF"); cyl(.95, .3, (SX, .5, .15), M("3A6FD8"), None, .06); cyl(.13, 4.1, (SX, .5, 2.2), M("3A6FD8")); ball(.24, (SX, .5, 4.3), YL)
BEAM = empty((SX, .5, 4.2)); box((4.0, .18, .18), (0, 0, 0), YL, BEAM, .04); PAN = [empty((SX, 0, 0)) for _ in range(2)]
for p in PAN: cyl(1.12, .14, (0, 0, 0), YL, p, .04, v=48); [line([(q * 1.0, 0, .05), (0, .5, 1.95)], .03, DK, p) for q in (-1, 1)]
# 3 机の社長 ／ 書類の壁
DX = 300; floor(DX, "FFE7C2"); box((3.4, 1.0, 1.1), (DX, -1.0, .55), M("9C6A3E"), None, .08); box((3.7, 1.2, .18), (DX, -1.0, 1.15), M("B98250"), None, .05); box((2.0, .25, 2.7), (DX, 1.0, 1.7), M("7A3B3B"), None, .2)
FX = 400; floor(FX, "D9DEEE"); rs = random.Random(3); STK = [[inst(THICK) for _ in range(18)] for _ in range(3)]
# 4 なだれ
RX_ = 500; box((24, 60, .3), (RX_, 10, -.15), M("FFDFA8"), bevel=0); CR = [inst(SM[(i * 5 + i // 6) % 6]) for i in range(66)]; CP = [inst(PAPER) for _ in range(66)]
MX = 600; floor(MX, "F3E3FF"); PIL = []
for i in range(230):
    r = 3.4 * math.sqrt(rs.random()); a = rs.uniform(0, 6.283); x, y = r * math.cos(a), r * math.sin(a) * .8 + .4; PIL.append((inst(PAPER), x, y, max(.05, 1.75 * (1 - (r / 3.7) ** 2)) * rs.uniform(.75, 1), [rs.uniform(-.45, .45) for _ in range(2)] + [rs.uniform(0, 6.283)], rs.random()))
# 5 金庫とお金
KX = 700; floor(KX, "DDF3FF"); SAFE = empty((KX + 1.75, .6, 0)); box((1.9, 1.5, 2.0), (0, 0, 1.0), M("6E7F9E"), SAFE, .1); box((1.5, .1, 1.6), (0, -.75, 1.0), M("3E4A66"), SAFE, .03); SF = Face(SAFE, 0, -.86, 1.05, 1.5, ink=WHITE); MC = [inst(COIN) for _ in range(46)]
QX = 800; floor(QX, "C3C9DF"); CB = empty(); box((1.0, .7, .7), (0, 0, 0), M("C99A5B"), CB, .03); box((1.02, .16, .72), (0, 0, 0), M("E3C28C"), CB, .01)
# 6 電卓
EX = 900; floor(EX, "FFF0C9"); CAL = empty((EX, .8, 0)); box((3.4, .7, 4.7), (0, 0, 2.45), M("3A6FD8"), CAL, .22); box((2.8, .12, 1.35), (0, -.36, 3.9), M("D8F5C8"), CAL, .06); CF = Face(CAL, 0, -.46, 3.95, 2.0)
KEY = [box((.56, .22, .42), (-1.05 + .7 * i, -.4, 2.72 - .58 * j), M("FF7A3D" if i == 3 else "FFFFFF"), CAL, .06) for j in range(4) for i in range(4)]
EC = [((i - 2) * 1.12 + (.3 if j else -.25), -1.5 - 1.25 * j) for j in range(2) for i in range(5)]; EP = [inst(SM[i % 6]) for i in range(10)]; ET = [inst(TICK) for _ in range(20)]

CUT = [s - .12 for s in S]
PL0 = at(0, 1) if JA else at(0, 1, .05); PL1 = at(0, 2) if JA else at(0, 1, .65)
TIP = at(2, 1, .9) if JA else S[2] + D[2] * .6
F3 = at(3, 1) if JA else S[3] + D[3] * .45; G3 = at(3, 2) if JA else S[3] + D[3] * .62
B4 = at(4, 1, .95) if JA else at(4, 2, -.1)
N5 = at(5, 1) if JA else S[5] + D[5] * .16; B5 = at(5, 2) if JA else at(5, 1)
A6 = at(6, 1); C6 = at(6, 2) if JA else at(6, 1, 1.15); DROP = END - .3
json.dump(dict(cut=CUT, pl0=PL0, pl1=PL1, tip=TIP, f3=F3, g3=G3, b4=B4, n5=N5, b5=B5, a6=A6, c6=C6, drop=DROP, land=.2), open(f"{W}/events.json", "w"))
C0 = ((0, 0, 2.55), (0, -13.6, 4.4))
def off():
    for p in PP + [BOSS] + PL: p.off()
    for v in (V0, V1, V2): v.o.location = HIDE
    for o in T0 + CP + MC + ET: o.location = HIDE
    CB.location = HIDE
def stage(t, fall=None):
    q = t - .2; sq = .24 * math.exp(-q * 6) * abs(math.cos(q * 16)) if q > 0 and fall is None else 0
    V0.put((-.35, 0, .6 + (fall or 0) + (2.2 * (1 - ease(t, -.3, .5)) if fall is None else 0)), t, 1.12, sq=sq); return .09 * math.exp(-q * 5) * math.sin(q * 60) if q > 0 and fall is None else 0
def update(t):
    off()
    if t < CUT[1]:
        sh = stage(t); z = .8 * ease(t, 0, CUT[1])
        for i, (p, a) in enumerate(zip(PL, (PL0, PL1))):
            if t > a - .1:
                e = back(t, a - .1, .4); s = -1 if i == 0 else 1; p.put((s * 1.72 * e, .3, 2.2 + 2.5 * e + .14 * math.sin(t * 6 + i)), t, max(.01, .42 * e), rz=s * .25, ry=.12 * math.sin(t * 5 + i))
        return [dict(cam=((0, 0, 2.55 + sh), (0, -13.6 + z, 4.4)), poly=FULL, bg=("burst",), anc=dict(v=(0, -1, 3.6), a=(-1.72, .3, 3.95), b=(1.72, .3, 3.95)))]
    if t < CUT[2]:
        q = ease(t, CUT[1] - .25, .7); BUS.location = (BX - 8 * (1 - q), 0, .07 * abs(math.sin(t * 13))); BUS.rotation_euler = (0, .02 * math.sin(t * 13), 0); BF.set(t); b = BUS.location
        for i, x in enumerate((-2.1, -.95, 2.15)): PP[i].put((b[0] + x, 0, b[2] + 3.75), t, i, up=.1 * abs(math.sin(t * 9 + i)), arm=1, k=.72)
        V1.put((b[0] + .62, 0, b[2] + 3.75), t, .52)
        return [dict(cam=((BX, 0, 3.0), (BX, -13.6, 4.2)), poly=FULL, bg=("speed",), anc=dict(bus=(b[0], 0, 5.4)))]
    if t < CUT[3]:
        a = .30 * (1 - ease(t, TIP - .1, .25)) - .34 * back(t, TIP - .1, .5); a += .02 * math.sin(t * 5); BEAM.rotation_euler = (0, -a, 0)
        # a>0 で左が下がる
        for s, p in zip((-1, 1), PAN): p.location = (SX + s * 1.9 * math.cos(a), 0, 4.2 + s * 1.9 * math.sin(a) - 2.0)
        l, r = PAN[0].location, PAN[1].location; V1.put((l[0] - .12, 0, l[2] + .07), t, .58, sad=t > TIP)
        for i, p in enumerate(PL): y = 9 * (1 - ease(t, TIP - .45 + i * .08, .35)); p.put((r[0] + (.5 if i else -.42), -.15 + .4 * i, r[2] + .5 + .62 * i + y), t, .27, rz=.2 * (1 if i else -1))
        PP[4].put((SX - 1.9, -2.5, 0), t, 4, arm=1 if t > TIP else 0, k=.8); PP[5].put((SX + 1.9, -2.5, 0), t, 2, arm=1 if t > TIP else 0, k=.8, up=.3 * abs(math.sin(t * 9)) if t > TIP else 0)
        return [dict(cam=((SX, 0, 2.75), (SX, -13.4, 4.3)), poly=FULL, bg=("dots",) if t < TIP else ("burst",), anc=dict(l=(l[0], 0, l[2] + 1.6), r=(r[0], 0, r[2] + 1.9)))]
    if t < CUT[4]:
        e = ease(t, F3 - .05, .22); u, d = split(e, 900); BOSS.put((DX, .15, .45), t, 0, k=1.1, rot=.05 * math.sin(t * 4), hands=[(-.35, -.75, .85 + .05 * math.sin(t * 14)), (.35, -.75, .85 - .05 * math.sin(t * 14))])
        r = [dict(cam=((DX, 0, 2.0 + .15 * e), (DX, -11.4 - .8 * e, 3.3)), poly=u, bg=("dots", "FFD9A8", "FFB866"), anc=dict(b=(DX, 0, 3.4)))]
        if e > .02:
            for j, st in enumerate(STK):
                for i, o in enumerate(st): k = ease(t, F3 + .1 + i * .035 + j * .06, .12); o.location = (FX + (.15, 1.5, 2.6)[j] + .06 * math.sin(i * 2.3 + j), .6 + .1 * j, .1 + .2 * i + 6 * (1 - k)) if k > 0 and i < (15, 12, 9)[j] else HIDE; o.rotation_euler = (0, 0, .16 * math.sin(i * 1.7 + j))
            h = t > G3; PP[1].put((FX - 1.75, -.6, 0), t, 1, sad=True, rot=-.12 if h else 0, arm=1 if h else 0, k=1.05)
            r.append(dict(cam=((FX, 0, .7), (FX, -11.8, 2.2)), poly=d, bg=("gloom",), anc=dict(c=(FX - 1.75, -.6, 2.5))))
        return r
    if t < B4:
        for i, (o, p) in enumerate(zip(CR, CP)):
            x = (i % 6 - 2.5) * 1.3 + (.6 if i // 6 % 2 else 0) - .3; y = 26 - (26 - (i // 6) * 2.7 + (t - CUT[4]) * 9) % 29.7; z = .45 * abs(math.sin(t * 11 + i * 1.7)); o.location = (RX_ + x, y, z); o.scale = (1.25,) * 3; o.rotation_euler = (.12, .1 * math.sin(t * 11 + i), 0)
            p.location = (RX_ + x, y - .1, z + 2.15); p.rotation_euler = (1.0, .2 * math.sin(t * 13 + i), 0)
        return [dict(cam=((RX_, 0, 1.2 + .06 * math.sin(t * 50)), (RX_, -13.0, 7.4)), poly=FULL, bg=("burst", "FF9B8A", "FF6B5E"), anc={})]
    if t < CUT[5]:
        L_ = CUT[5] - B4
        for o, x, y, h, ro, u in PIL:
            k = (t - B4 - u * L_ * .62 + .25) / .35; g = cl(k); z = h * 1.0 + 9 * (1 - g); o.location = (MX + x + (1 - g) * math.sin(u * 40) * .8, y, z) if k > 0 else HIDE; o.rotation_euler = (ro[0] + (1 - g) * 3, ro[1], ro[2])
        s = ease(t, B4, L_ * .8); BOSS.put((MX, -.5, .1 + .55 * s), t, 0, sad=True, arm=1, k=1.35, rot=.13 * math.sin(t * 13))
        return [dict(cam=((MX, 0, 2.6), (MX, -13.0, 4.6)), poly=FULL, bg=("burst", "FFE03A", "FFB400"), anc=dict(b=(MX, -.5, 4.2)))]
    if t < CUT[6]:
        e = ease(t, B5 - .05, .22); u, d = split(e, 930); r = .03 * math.sin(t * 47); V2.put((KX - 1.35, 0, 0), t, 1.0, sq=.05 * math.sin(t * 30), rot=r); SAFE.rotation_euler = (0, .05 * math.sin(t * 40), 0); SF.set(t, True)
        a, b = Vector((KX + 1.75, -.35, 1.9)), Vector((KX + .35, -.35, 3.05))
        for i, o in enumerate(MC):
            v = (t * 1.5 + i / len(MC)) % 1; g = v * v * (3 - 2 * v); w = 1 - g; q = i * 2.4 + t * 7; p = a.lerp(b, g); o.location = (p.x + .75 * w * math.cos(q), p.y + .3 * w * math.sin(q), p.z + 1.5 * math.sin(math.pi * g) + .5 * w * math.sin(q)); o.scale = (.95 - .55 * g,) * 3; o.rotation_euler = (0, 0, t * 8 + i)
        R_ = [dict(cam=((KX, 0, 2.05 + .2 * e), (KX, -13.0, 3.4)), poly=u, bg=("burst", "A5F0E0", "5AD6C0"), anc=dict(s=(KX + 1.75, 0, 2.4)))]
        if e > .02:
            x = QX - 1.5 + (t - B5) * .5; BOSS.put((x, 0, 0), t, 0, sad=True, k=1.15, rot=.09 * math.sin(t * 7), hands=[(-.42, -.75, .8), (.42, -.75, .8)]); CB.location = (x, -1.0, .72 + .05 * abs(math.sin(t * 7)))
            R_.append(dict(cam=((QX, 0, .45), (QX, -11.0, 1.9)), poly=d, bg=("gloom",), anc=dict(b=(x, 0, 2.7))))
        return R_
    if t < DROP:
        h = .3 * abs(math.sin(t * 9)) if t > C6 else 0; CAL.location = (EX, .8, h); CF.set(t)
        for i, k in enumerate(KEY): k.location.y = -.4 + (.12 if t > C6 - .35 and int(t * 12) % 5 == i % 5 else 0)
        for i, (o, (x, y)) in enumerate(zip(EP, EC)):
            k = back(t, A6 - .05 + i * .06, .2); z = .28 * abs(math.sin(t * 9 + i)); o.location = (EX + x, y, z) if k > .02 else HIDE; o.scale = (max(.01, k),) * 3
            for j in (0, 1): m = back(t, A6 + .35 + i * .05, .2); ET[i * 2 + j].location = (EX + x + (.23 if j else -.23), y - .08, z + 1.85 + .1 * j) if m > .02 else HIDE; ET[i * 2 + j].scale = (max(.01, m * .85),) * 3; ET[i * 2 + j].rotation_euler = (0, .25 if j else -.25, 0)
        return [dict(cam=((EX, 0, 2.6), (EX, -13.4 + .5 * ease(t, CUT[6], 2), 4.6)), poly=FULL, bg=("dots", "FFE9A8", "FFC94D") if t < C6 else ("burst",), anc=dict(c=(EX, .4, 5.2)))]
    stage(t, 6 * (END - t)); return [dict(cam=C0, poly=FULL, bg=("burst",), anc=dict(v=(0, -1, 3.6)))]
run(update)
