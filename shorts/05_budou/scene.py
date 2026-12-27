"""1房130万円のぶどう。競りの舞台(x=0) → 畑(16) → 選別ライン(32) → 舞台 → ニュース(60) → 舞台。場面はカットで切り替える"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../common"))
from kit import *

WH, GOLD, RED, DARK = mat("FFFFFF", .4), mat("FFC21A", .25, .3, coat=.6), mat("E8372E", .4, coat=.3), mat("2A2140", .4, coat=.4)
RUBY = [mat(c, .16, coat=1) for c in ("C4123A", "D61F45", "AE0F36")]; LEAF, STEM = mat("4FB04A", .5), mat("7A5230", .7)
COL = [mat(c, .45, coat=.2) for c in ("3A86FF", "FFB400", "2EC4B6", "FF5A5F", "8338EC", "7BC950")]
SK = [mat(c, .5) for c in ("FFCF9E", "C98A5B", "8A5A3C", "F5C08F")]; HAIR = [mat(c, .6) for c in ("5B3A29", "1F1A1A", "E0A84A", "3A2A22")]
def star(r, m, parent, loc):
    return prism([(math.sin(k * math.pi / 5) * r * (1 if k % 2 == 0 else .45), math.cos(k * math.pi / 5) * r * (1 if k % 2 == 0 else .45)) for k in range(10)][::-1], .08, loc, m, parent, 0)

def leaf(p, loc, s, rot):
    pts = [(0, -.5), (.3, -.55), (.62, -.2), (.45, .05), (.6, .4), (.25, .35), (0, .75), (-.25, .35), (-.6, .4), (-.45, .05), (-.62, -.2), (-.3, -.55)]
    o = prism(pts[::1], .08, loc, LEAF, p, .03); o.scale = (s,) * 3; o.rotation_euler = rot; return o
def bunch(crown=False, seg=28):
    """ぶどう1房。まん中の大きな1粒が顔"""
    r = empty(); b = empty((0, 0, 0), r); c = Vector((0, -.5, 1.42)); n = 0
    for z, rad, k in ((2.3, .48, 6), (1.95, .74, 8), (1.5, .8, 8), (1.08, .68, 7), (.68, .44, 5), (.32, .14, 2)):
        for i in range(k):
            a = 2 * math.pi * (i + (n % 2) * .5) / k; p = Vector((rad * math.cos(a), rad * math.sin(a) * .8, z)); n += 1
            if (p - c).length > .56: ball(.31, p, RUBY[n % 3], b, seg=seg)
        n += 1
    ball(.52, c, RUBY[1], b, seg=48); f = Face(b, 0, -.985, 1.46, 1.0)
    line([(0, 0, 2.3), (.03, 0, 2.8), (.1, 0, 3.0)], .07, STEM, b); line([(-.4, 0, 2.95), (.5, 0, 3.05)], .06, STEM, b)
    leaf(b, (-.62, .05, 2.72), .75, (.2, -1.0, 0)); leaf(b, (.66, .05, 2.75), .7, (.2, 1.0, 0))
    if crown:
        k = empty((0, -.1, 2.62), b); cyl(.42, .2, (0, 0, .1), GOLD, k, .04)
        for i in range(7):
            a = 2 * math.pi * i / 7 - math.pi / 2; x, y = .37 * math.cos(a), .37 * math.sin(a)
            bpy.ops.mesh.primitive_cone_add(radius1=.17, radius2=.02, depth=.42, location=(x, y, .36)); fin(bpy.context.object, GOLD, k); ball(.065, (x, y, .6), RED if i % 2 else WH, k, seg=16)
    return r, b, f

# ---------- 舞台（x=0） ----------
box((18, 26, .3), (0, 2, -.15), mat("F2B8C6", .5, coat=.3), bevel=0)
CUR = [mat("3D2C96", .6), mat("4A37AE", .6)]
for i in range(27): cyl(.42, 13, (-8.4 + i * .65, 6 + (i % 2) * .18, 6.4), CUR[i % 2], None, 0, v=28)
for i in range(13): ball(.75, (-8.4 + i * 1.4, 5.5, 10.2), GOLD if i % 2 else mat("FFE08A", .4), None, (1, .5, .8))
cyl(3.3, .3, (0, .4, .15), WH, None, .08, v=80); cyl(3.35, .1, (0, .4, .12), GOLD, None, .03, v=80)
box((2.9, 1.9, 1.0), (0, 0, .8), DARK, bevel=.14); box((3.0, 2.0, .16), (0, 0, 1.3), GOLD, bevel=.06)
box((2.62, .1, .66), (0, -.97, .78), WH, bevel=.1); text("¥1,300,000", .43, (0, -1.04, .78), mat("C4123A", .4))
HERO, HB, HF = bunch(True, 40); HZ = 1.36
def coin():
    o = empty(); cyl(.3, .1, (0, 0, 0), GOLD, o, .03); cyl(.22, .112, (0, 0, 0), mat("FFE08A", .3, .2), o, .01); return o
COINS = [coin() for _ in range(26)]
CP = [(random.uniform(-3.4, 3.4), random.uniform(-.2, 4.2), random.random(), random.uniform(2, 6)) for _ in COINS]
for i, (x, y, p, s) in enumerate(CP):
    if abs(x) < 1.7 and y < 1.6: CP[i] = (x, y + 2, p, s)

def person(i):
    r = empty(); b = empty((0, 0, 0), r); c = COL[i % 6]
    ball(.5, (0, 0, .62), c, b, (1, .85, 1.15), 32); ball(.47, (0, 0, 1.45), SK[i % 4], b, seg=32); ball(.5, (0, .08, 1.57), HAIR[i % 4], b, (1, .97, .92), 32)
    a = empty((.52, 0, 1.0), b); ball(.13, (0, 0, .5), SK[i % 4], a, seg=16); line([(0, 0, 0), (0, 0, .5)], .08, c, a)
    cyl(.04, .5, (0, 0, .75), STEM, a); cyl(.34, .07, (0, 0, 1.2), WH, a, .02, (math.pi / 2, 0, 0)); cyl(.26, .09, (0, 0, 1.2), c, a, .02, (math.pi / 2, 0, 0))
    r.scale = (.92,) * 3; return r, b, a
BID = [person(i) for i in range(5)]; BP = [(-2.35, -2.3), (2.35, -2.2), (-1.35, -3.5), (1.4, -3.5), (0, -4.3)]
def photo(i):
    r = empty(); b = empty((0, 0, 0), r); m = COL[(i * 2 + 1) % 6]; box((1.15, .55, .8), (0, 0, 1.1), m, b, .13); box((.45, .4, .2), (-.2, 0, 1.55), DARK, b, .05)
    cyl(.32, .3, (0, .35, 1.08), DARK, b, .04, (math.pi / 2, 0, 0)); box((.3, .12, .2), (.32, .26, 1.58), WH, b, .04)
    for a in range(3): line([(0, 0, .75), (.4 * math.cos(a * 2.1), .4 * math.sin(a * 2.1), 0)], .045, DARK, r)
    return r, b
PHO = [photo(i) for i in range(4)]; PP = [(-2.3, -1.8), (2.3, -1.8), (-1.75, -3.1), (1.75, -3.1)]
def mega():
    r = empty(); prism([(-.55, -.2), (.55, -.62), (.55, .62), (-.55, .2)], .5, (0, 0, 0), RED, r, .1); box((.16, .62, 1.4), (.6, 0, 0), WH, r, .06); cyl(.17, .4, (-.6, 0, 0), WH, r, .04, (0, math.pi / 2, 0)); box((.16, .2, .5), (-.2, 0, -.5), DARK, r, .05)
    return r, Face(r, .02, -.27, .1, .62)
MEG = [mega() for _ in (0, 1)]

# ---------- 畑（x=16） ----------
FX = 16
box((16, 30, .3), (FX, 6, -.15), mat("8CCB5E", .8), bevel=0); box((16, .2, 22), (FX, 15, 9), mat("9ADCF7", .9, emit=.25), bevel=0)
for i, (x, r) in enumerate(((-5, 3.6), (0, 4.4), (5, 3.4))): ball(r, (FX + x, 13, -.8), mat(("6DBB55", "5CAE4C", "7CC660")[i], .8), None, (1.4, .4, 1), 40)
ball(1.0, (FX + 2.2, 14, 10.2), mat("FFD84A", .4, emit=.7), None, (1, .3, 1), 32)
for q in (-1, 1):
    for y in (0, 4, 8): cyl(.14, 5.2, (FX + q * 3.0, y, 2.6), STEM, None, .02)
for y in (-.2, 4, 8): box((7, .2, .2), (FX, y, 5.2), STEM, bevel=.03)
for k in range(5): box((.12, 9, .12), (FX - 3 + k * 1.5, 4, 5.35), STEM, bevel=0)
for i in range(46): leaf(None, (FX + random.uniform(-3.4, 3.4), random.uniform(-.7, 8), 5.35 + random.uniform(-.15, .4)), random.uniform(.7, 1.15), (random.uniform(-1.2, .3), random.uniform(-1, 1), random.uniform(-1, 1)))
VINE = [bunch(seg=16) for _ in range(5)]; VP = [(0, -.2, 2.15, 1.05), (-2.05, 2.4, 3.05, .7), (2.05, 2.4, 3.05, .7), (-1.0, 5.6, 3.1, .7), (1.2, 5.6, 3.1, .7)]

# ---------- 選別（x=32） ----------
CX = 32; G1, G2 = CX - 1.5, CX + 1.5
box((16, 26, .3), (CX, 4, -.15), mat("CFE8F5", .5, coat=.2), bevel=0); box((16, .2, 22), (CX, 7, 9), mat("FFDDB0", .9), bevel=0)
for k in range(6): box((1.3, .1, 16), (CX - 7.5 + k * 3, 6.9, 8), mat("FFD197", .9), bevel=0)
box((16, 1.5, .34), (CX, 0, 1.0), DARK, bevel=.1); box((16, 1.62, .16), (CX, 0, .86), GOLD, bevel=.05)
for k in range(6): box((.25, 1.2, .9), (CX - 7.5 + k * 3, 0, .4), WH, bevel=.05)
BLT = [box((.12, 1.4, .05), (0, 0, 0), mat("4B3F6B", .6), bevel=0) for _ in range(20)]
OK, NG = mat("1FBF5B", .4, emit=.5), mat("FF3B3B", .4, emit=.5)
def gate(x, m, good, bad):
    cyl(.16, 4.2, (x, 1.0, 2.1), WH, None, .03); h = empty((x, .3, 3.75)); box((2.35, 1.0, 1.75), (0, 0, 0), m, h, .22); box((1.95, .1, .78), (0, -.5, -.32), DARK, h, .08)
    f = Face(h, 0, -.52, .48, 1.0); box((.5, .5, .5), (0, -.1, -1.05), WH, h, .1); lamp = [ball(.2, (0, -.1, 1.05), z, h, seg=20) for z in (OK, NG)]
    return h, f, lamp, [text(s, .62, (0, -.57, -.33), z, h) for s, z in ((good, OK), (bad, NG))]
GA = [gate(G1, COL[0], "22g", "15g"), gate(G2, mat("FF8FAB", .45, coat=.2), "19%", "14%")]
KIND = [0, 1, 0, 2, 0, 1, 0, 0]     # 0=合格 1=軽い 2=甘くない
def one(k):
    r = empty(); q = .27 if k == 1 else .46; ball(q, (0, 0, q), mat("B9C96A", .3, coat=.6) if k == 2 else RUBY[1], r, seg=36); line([(0, 0, q * 1.95), (.04, 0, q * 2.35)], .04, STEM, r); return r, Face(r, 0, -q * .95, q * 1.05, .85 * q / .46)
ONE = [one(k) for k in KIND]; V = 2.7; GT = [S[2] + .05 + i * .6 for i in range(len(KIND))]

# ---------- ニュース（x=60） ----------
TX = 60
box((16, 26, .3), (TX, 4, -.15), mat("F6E3A1", .6), bevel=0); box((16, .2, 22), (TX, 7, 9), mat("FF9F5A", .9), bevel=0)
for k in range(12):
    a = math.pi * k / 12; prism([(0, 0), (12 * math.cos(a), 12 * math.sin(a)), (12 * math.cos(a + .13), 12 * math.sin(a + .13))], .05, (TX, 6.8, 2.8), mat("FFB06F", .9), None, 0)
def ryokan():
    r = empty(); wd_, wl, rf = mat("6B4226", .6), mat("FFF4DC", .6), mat("2F4A6D", .45, coat=.3)
    box((1.7, .8, .95), (0, 0, .48), wl, r, .05); box((1.2, .7, .6), (0, .05, 1.5), wl, r, .05)
    for x in (-.82, .82): box((.12, .84, .95), (x, 0, .48), wd_, r, .02)
    for w, z in ((1.15, .95), (.85, 1.8)): prism([(-w, 0), (w, 0), (w * .62, .42), (-w * .62, .42)], 1.05, (0, 0, z), rf, r, .06)
    for x in (-.24, 0, .24): box((.22, .04, .26), (x, -.43, .36), RED, r, .02)
    for x in (-.62, .62): ball(.13, (x, -.45, .7), mat("FF6B4A", .4, emit=.5), r, (1, 1, 1.25), 18)
    return r, Face(r, 0, -.42, .74, .62)
def tv(m, w, h):
    r = empty(); box((w, .7, h), (0, 0, h / 2 + .35), m, r, .22); box((w - .5, .1, h - .5), (0, -.34, h / 2 + .35), mat("BDEBFF", .4, emit=.35), r, .1)
    for q in (-1, 1): line([(0, .1, h + .3), (q * w * .2, .1, h + .3 + w * .22)], .05, DARK, r); ball(.11, (q * w * .2, .1, h + .3 + w * .22), RED, r, seg=16); cyl(.13, .4, (q * w * .3, 0, .18), DARK, r, .03)
    return r
BT = tv(DARK, 5.0, 4.3); BT.location = (TX, 0, .9); box((4.4, 1.6, .9), (TX, .1, .5), WH, bevel=.12); box((4.3, .1, .72), (0, -.5, .98), RED, BT, .06); text("NEWS", .62, (0, -.57, .97), WHITE, BT)
TB, TBB, TBF = bunch(True, 18); TR, TRF = ryokan()
ST = [(tv(COL[i], 2.3, 1.9), ryokan()) for i in range(4)]; SP = [(-1.75, 1.2, 7.1), (1.75, 1.2, 7.1), (-1.8, -3.0, 0), (1.8, -3.0, 0)]

RIG = empty()
for loc, tg, sz, pw, c in (((-5, -7, 11), (0, 1, 1.5), 5, 1250, (1, .95, .88)), ((6, -4, 8), (0, 1, 2), 5, 560, (.9, .94, 1)), ((0, 1.5, 12.5), (0, 5.5, 4), 6, 520, (1, .96, .95))):
    area(loc, tg, sz, pw, c); sc.collection.objects[-1].parent = RIG

# カット割り: (開始, 場面x, 始まりの視点, 終わりの視点, 動きの秒数)
CUT2 = S[4] + D[4] * .5; HOME = S[6] - .08; c0 = ((0, 0, 2.8), (0, -9.1, 3.5))
CUTS = [(0, 0, c0, ((0, 0, 2.8), (0, -8.5, 3.4)), 3.5), (S[1] - .15, FX, ((0, 0, 4.6), (-.8, -12.5, 2.2)), ((0, 0, 3.5), (.3, -9.8, 2.6)), 2.4),
    (S[2] - .15, CX, ((0, 0, 2.3), (-.8, -12.9, 4.3)), ((0, 0, 2.3), (.8, -12.3, 4.1)), 4.5), (S[3] - .15, 0, ((0, 0, 2.3), (0, -14.8, 6.2)), ((0, 0, 2.5), (0, -13.4, 5.6)), 3),
    (S[4] - .15, 0, ((0, 0, 2.3), (1.6, -12.5, 4.6)), ((0, 0, 2.4), (.6, -11.6, 4.4)), 1.6), (CUT2, TX, ((0, 0, 3.2), (0, -11.5, 4)), ((0, 0, 3.3), (0, -13.5, 4.4)), 1.4),
    (S[5] - .1, TX, ((0, 0, 3.3), (0, -13.5, 4.4)), ((0, 0, 3.9), (0, -16.4, 5.6)), 1.0), (HOME, 0, ((0, 0, 2.6), (0, -12.4, 4.4)), c0, END - HOME - .5)]
BIDT = S[3] + .2; RYO = S[5] + .15
json.dump(dict(cuts=[c[0] for c in CUTS], bid=BIDT, tv=CUT2, ryo=RYO, gate=GT, kind=KIND, dg=(G2 - G1) / V, flash=[S[4] + .1 + k * .3 for k in range(int((CUT2 - S[4]) / .3))]), open(f"{W}/events.json", "w"))
YAW = lambda t: .1 * math.sin(2 * math.pi * t / END * 6)

def update(t):
    a, sx, v0, v1, d = [c for c in CUTS if t >= c[0] - 1e-6][-1]; e = ease(t, a, d)
    o = Vector((sx, 0, 0)); look(Vector(mix(v0[0], v1[0], e)) + o, Vector(mix(v0[1], v1[1], e)) + o); RIG.location.x = sx
    beat = abs(math.sin((t if t < HOME else t - END) * math.pi / .5))
    # 主役
    HERO.location = (0, 0, HZ + .1 * beat + hop(t, S[6] + .1, .5, .4)); HERO.scale = (1.12 + .03 * (1 - beat), 1.12, 1.09 + .04 * beat); HERO.rotation_euler = (0, .05 * math.sin((t - (END if t > HOME else 0)) * math.pi / .5), .35 * math.sin(t * 9) * (S[3] + .1 < t < S[3] + 1.2)); HF.set(t)
    for c, (x, y, p, s) in zip(COINS, CP):
        k = (p + t * round(END / 2.6) / END) % 1; c.location = (x, y, 10 - 10.4 * k); c.rotation_euler = (s * t if 0 else math.pi / 2 + .5 * math.sin(6.283 * (k * 2 + p)), 0, 6.283 * (k * 2 + p))
    # 競りの参加者
    for i, ((r, b, arm), (x, y)) in enumerate(zip(BID, BP)):
        if not S[3] - .2 < t < S[4] - .15: r.location = HIDE; continue
        r.location = (x, y, 0); r.rotation_euler = (0, 0, math.pi - x * .12); q = max(0, math.sin((t - BIDT) * 4.2 - i * 1.25)) if t > BIDT else 0
        b.location.z = .3 * q; arm.rotation_euler = (0, 1.9 - 1.9 * q, 0)
    for i, ((r, b), (x, y)) in enumerate(zip(PHO, PP)):
        if not S[4] - .2 < t < CUT2: r.location = HIDE; continue
        r.location = (x, y, 0); r.scale = (1.15,) * 3; r.rotation_euler = (0, 0, x * .3); b.location.z = hop(t, S[4] + .1 + i * .3, .28, .3)
    for q, (r, f) in zip((-1, 1), MEG):
        k = back(t, S[6] + .55, .4) * (1 - ease(t, END - .62, .3)) if t > S[6] + .55 else 0
        r.location = (q * 1.5, -.3, 5.4 + .05 * math.sin(t * 14)) if k > .02 else HIDE; r.scale = (max(.01, k) * .66 * q, .66 * max(.01, k), .66 * max(.01, k)); r.rotation_euler = (0, -q * .35 + .1 * math.sin(t * 14), 0); f.set(t)
    # 畑
    for i, ((r, b, f), (x, y, z, s)) in enumerate(zip(VINE, VP)):
        r.location = (FX + x, y, z); r.scale = (s,) * 3; r.rotation_euler = (.05 * math.sin(t * 3 + i), .1 * math.sin(t * 4 + i * 1.3), 0); f.set(t, ph=i)
    # 選別
    for i, o in enumerate(BLT): o.location = (CX - 8 + (i * .8 + t * V) % 16, 0, 1.17)
    st = [None, None]
    for i, ((r, f), k) in enumerate(zip(ONE, KIND)):
        x = G1 + (t - GT[i]) * V; r.rotation_euler = (0, .12 * math.sin(t * 12 + i), 0); r.location = (x, 0, 1.17) if CX - 8 < x < CX + 8 and S[2] - .3 < t < S[3] else HIDE
        f.set(t, k > 0 and t > GT[i] + (0 if k == 1 else (G2 - G1) / V), ph=i)
        for g, gx in enumerate((G1, G2)):
            u = t - GT[i] - g * (G2 - G1) / V
            if g == 1 and k == 1: continue
            if -.12 < u < .42: st[g] = 1 if k == g + 1 else 0
            if k == g + 1 and u > .12:
                w = u - .12; r.location = (gx + .12 * V + .5 * w, -3.0 * w, 1.17 + 4.2 * w - 9 * w * w); r.rotation_euler = (7 * w, 0, 0)
                if w > 1: r.location = HIDE
    for (h, f, lamp, tx), s in zip(GA, st):
        f.set(t, s == 1); h.location.z = 3.75 + (-.12 if s is not None else 0)
        for j in (0, 1): tx[j].location = (0, -.57, -.33) if s == j else HIDE; lamp[j].scale = (1.35 if s == j else .8,) * 3; lamp[j].location.z = 1.05 if j == (s or 0) else .3
    # ニュース
    m = ease(t, RYO - .1, .35); TB.location = (TX - 1.05 * m, -.75, 2.45 + .06 * beat); TB.scale = (.78 - .06 * m,) * 3; TBF.set(t)
    k = back(t, RYO, .35) if t > RYO else 0; TR.location = (TX + 1.1, -.75, 2.6 + .06 * beat) if k > .02 else HIDE; TR.scale = (.98 * max(k, .01),) * 3; TRF.set(t)
    BT.scale = (1, 1, 1 + .03 * math.sin(t * 10) * (t < CUT2 + .5))
    for i, ((o, (r, f)), (x, y, z)) in enumerate(zip(ST, SP)):
        a = RYO + .55 + i * .2; k = back(t, a, .3) if t > a else 0
        o.location = (TX + x, y, z) if k > .02 else HIDE; o.scale = (max(k, .01),) * 3; r.location = (TX + x, y - .75 * k, z + .68) if k > .02 else HIDE; r.scale = (.62 * max(k, .01),) * 3; f.set(t, ph=i)

run(update, dict(g1=(G1, 0, 5.3), g2=(G2, 0, 5.3), ryo=(TX + 1.1, -.8, 5.0)))
