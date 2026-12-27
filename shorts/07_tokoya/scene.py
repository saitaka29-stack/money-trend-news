"""髪を洗わない床屋さん。はさみが主役。やめた物が去っていく。漫画風"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../common"))
from manga import *

sky("CFF5EA"); O, Q = 80, 160; SH = "8FB9B0"
ink(0); box((40, 60, .2), (0, 0, -.1), mat("BFE5DB", flat=True), bevel=0); box((40, .2, 30), (0, 5, 10), mat("FFF3D9", flat=True), bevel=0); box((40, .1, 2.2), (0, 4.85, 1.1), mat("FF8F6B", flat=True), bevel=0)
for i in range(-7, 8):
    for j in range(-6, 3):
        if (i + j) % 2: box((1.4, 1.4, .02), (i * 1.4, j * 1.4, .01), mat("A6D8CB", flat=True), bevel=0)
ink(.05); box((3.3, .15, 3.9), (0, 4.7, 4.3), mat("8A5A34")); ink(0); box((2.9, .05, 3.5), (0, 4.6, 4.3), mat("CDEBFA", flat=True), bevel=0)
for x in (-.7, .2): o = box((.25, .02, 3), (x, 4.55, 4.3), WHITE, bevel=0); o.rotation_euler = (0, .5, 0); o.scale = (1, 1, .8)
def pole(p, k=1):
    r = empty(p); r.scale = (k,) * 3; w = kit.INKW; kit.INKW = .035; cyl(.34, 2.2, (0, 0, 1.6), WHITE, r); cyl(.35, 2.2, (0, 0, 1.6), mat("FFFFFF"), r); 
    for z in (.42, 2.78): cyl(.44, .2, (0, 0, z), mat("C9D6E4"), r)
    ball(.3, (0, 0, 3.05), mat("C9D6E4"), r, seg=16); cyl(.12, .4, (0, 0, .2), mat("7F92AE"), r); kit.INKW = w
    h = empty((0, 0, 0), r)
    for j, c in enumerate(("E63946", "3A86FF")):
        for u in (0, 1): line([(.345 * math.cos(a := i / 24 * 4 * math.pi + math.pi * (u + j / 2)), .345 * math.sin(a), .56 + 2.1 * i / 24) for i in range(25)], .1, mat(c, flat=True), h)
    return r, h
POLES = [pole((-2.0, 2.2, 0), 1.35), pole((2.0, 2.2, 0), 1.35)]
# はさみ
ink(.035)
def scissors():
    r = empty(HIDE); hs = []
    for q in (-1, 1):
        h = empty((0, q * .05, 1.35), r); hs.append(h); prism([(-.1 * q, -.1), (.16 * q, 0), (.13 * q, .95), (.02 * q, 1.35), (-.1 * q, .95)][::q], .09, (0, 0, 0), STEEL, h, .02)
        line([(0, 0, 0), (-.2 * q, 0, -.35)], .08, mat("FF5A5F"), h); bpy.ops.mesh.primitive_torus_add(major_radius=.34, minor_radius=.11, location=(-.36 * q, 0, -.72), rotation=(math.pi / 2, 0, 0)); fin(bpy.context.object, mat("FF5A5F"), h)
    hd = empty((0, 0, 1.35), r); ball(.42, (0, -.05, 0), mat("FF5A5F"), hd, (1, .5, .9)); return r, hs, Face(hd, 0, -.27, .04, .85), hd
SC = scissors()
def snip(t, p, k=1, up=0, act=1, rot=0):
    a = .12 + .3 * abs(math.sin(t * 11)) * act; SC[0].location = (p[0], p[1], p[2] + up); SC[0].scale = (k,) * 3; SC[0].rotation_euler = (0, rot, 0); SC[3].rotation_euler = (0, -rot, 0)
    SC[1][0].rotation_euler = (0, -a, 0); SC[1][1].rotation_euler = (0, a, 0); SC[2].set(t)
# やめた物：シャンプー台・ひげそり
BAS = empty(HIDE); cone(.75, 1.0, .75, (0, 0, .8), mat("8FD0F5"), BAS); ink(0); cyl(.86, .02, (0, 0, 1.19), mat("E9F8FF", flat=True), BAS, bevel=0); ink(.035); cyl(.24, .45, (0, 0, .22), mat("7F92AE"), BAS); cyl(.07, .7, (.55, .5, 1.45), STEEL, BAS); line([(.55, .5, 1.75), (.3, .1, 1.95), (.12, -.15, 1.75)], .08, STEEL, BAS); BF = Face(BAS, 0, -.92, .85, 1.1)
for i in range(6): ball(.2, (-.5 + .2 * i, -.1 + .12 * (i % 2), 1.27), mat("FFFFFF"), BAS, seg=12)
RAZ = empty(HIDE); box((.34, .22, 1.3), (0, 0, .75), mat("FFC93C"), RAZ, .08); box((1.0, .3, .32), (0, -.05, 1.52), STEEL, RAZ, .05); RF = Face(RAZ, 0, -.13, .95, .75, )
# 人
ink(.04); BOSS = Man("FFFFFF", None, pick=False, vest="2EC4B6", shad=SH); hb = mat("4A3426"); ball(.52, (0, .1, 1.63), hb, BOSS.b, (1.02, .95, .9)); ball(.2, (.12, -.3, 2.03), hb, BOSS.b, (1.6, .8, .7))
HC = ["2B2D42", "8A4B2A", "E0A030", "5E3F8E"]; GU = []
for i in range(4):
    r = empty(HIDE); cone(.78, .36, 1.1, (0, 0, 1.0), mat("F4F7FF"), r); ball(.5, (0, 0, 1.95), SK, r); f = Face(r, 0, -.47, 1.93, 1.1); a = empty((0, .1, 2.12), r); m = mat(HC[i])
    for x, y, z, s in ((0, .05, .1, .56), (-.42, 0, .05, .36), (.42, 0, .05, .36), (0, -.12, .42, .36), (-.28, -.05, .33, .34), (.28, -.05, .33, .34)): ball(s, (x, y, z), m, a, seg=14)
    n = empty((0, .08, 2.1), r); ball(.53, (0, .05, -.02), m, n, (1, .92, .88), 20); GU.append((r, f, a, n))
def guest(i, t, p, k=1, cut=0, sad=False, up=0):
    r, f, a, n = GU[i]; r.location = (p[0], p[1], p[2] + up); r.scale = (k,) * 3; f.set(t, sad, i); c = cl(cut)
    a.location = (0, .1, 2.12) if c < .98 else HIDE; a.scale = (1 - .25 * c,) * 3; n.location = (0, .08, 2.1) if c >= .98 else HIDE
CH = empty(HIDE); box((1.7, 1.0, .3), (0, 0, .75), mat("E63946"), CH, .1); box((1.7, .3, 1.7), (0, .55, 1.5), mat("E63946"), CH, .12); cyl(.18, .6, (0, 0, .35), STEEL, CH); cyl(.6, .1, (0, 0, .06), STEEL, CH)
for q in (-1, 1): box((.2, .9, .2), (q * .92, 0, 1.15), mat("C9D6E4"), CH, .05)
BITS = [ball(.065, HIDE, mat("2B2D42", flat=True), seg=6) for _ in range(14)]
# 全国に広がる店（x=80）
ink(0); box((60, 80, .2), (O, 0, -.1), mat("9BDB7E", flat=True), bevel=0); ink(.04); SHOPS = []
for j in range(4):
    for i in range(3):
        e = empty((O - 2.5 + i * 2.5 + (.5 if j % 2 else -.1), 4.6 - j * 2.7, 0)); SHOPS.append(e); box((1.5, 1.1, 1.1), (0, 0, .55), mat("FFF3D9"), e); box((1.7, 1.3, .25), (0, 0, 1.2), mat(("E63946", "3A86FF", "2EC4B6", "FFB400")[(i + j) % 4]), e)
        box((.45, .05, .7), (-.3, -.56, .37), mat("8A5A34"), e, .02); cyl(.13, .6, (.45, -.64, .5), mat("FFFFFF"), e, v=14); cyl(.135, .14, (.45, -.64, .62), mat("E63946"), e, v=14); cyl(.135, .14, (.45, -.64, .34), mat("3A86FF"), e, v=14)
# 家（x=160）
ink(0); box((60, 80, .2), (Q, 0, -.1), mat("9BDB7E", flat=True), bevel=0); ink(.06); box((4.4, 2.5, 2.6), (Q, 2.5, 1.3), mat("FFF3D9")); prism([(-2.8, 0), (2.8, 0), (0, 1.9)], 3.2, (Q, 2.5, 2.6), mat("FF8F6B")); box((1.0, .12, 1.7), (Q, 1.2, .85), mat("8A5A34"))
for q in (-1, 1): box((.9, .12, .9), (Q + q * 1.45, 1.2, 1.5), mat("BFE9FF"))

F0 = ((0, 0, 2.15), (0, -13, 3.0)); MAPC = ((O, .4, .6), (O, -9.5, 13.5)); BYE = ((0, 0, 1.7), (0, -11.5, 2.5)); CUTC = ((0, 0, 2.0), (0, -9.6, 2.7)); FACE = ((0, 0, 2.15), (0, -6.6, 2.4)); HOUC = ((Q, 0, 2.0), (Q, -12.6, 3.0)); LINE = ((0, 0, 1.95), (0, -12, 2.8)); STAR = ((0, 0, 1.75), (0, -10, 2.2))
SPR = S[0] + D[0] * .52; RAZT = S[1] + D[1] * .5; TEN = S[2] + D[2] * .58; HOU = S[4] + D[4] * .25; PRI = S[5] + D[5] * .72; STP = S[6] + D[6] * .28; HOME = S[6] + D[6] * .72
CUT = [SPR, S[1] - .15, S[2] - .15, S[3] - .15, S[4] - .15, S[5] - .15, S[6] - .15, HOME]
json.dump(dict(cut=CUT, raz=RAZT, ten=TEN, hou=HOU, pri=PRI, stp=STP, home=HOME), open(f"{W}/events.json", "w"))

def update(t):
    n = sum(t >= round(c * FPS) / FPS - 1e-6 for c in CUT)
    BOSS.hide()
    for o in (SC[0], BAS, RAZ, CH, *[g[0] for g in GU], *BITS): o.location = HIDE
    for r, h in POLES: h.rotation_euler = (0, 0, t * 3)
    for i, (r, h) in enumerate(POLES): r.location = ((-2.0, 2.0)[i], 2.2, 0) if n in (0, 8, 7) else HIDE
    for q in (0, 1): BOSS.h[q].location = ((2 * q - 1) * .6, -.12, .8)
    if n in (0, 8):                              # シャンプー台をポイッ
        look(*F0); tt = t if n == 0 else 0; e = max(0, t - .75) if n == 0 else 0
        BOSS.pose(t, (-.75, 0, 0), .25, k=1.3, jump=hop(t, .7, .35, .2) if n == 0 else 0); BOSS.h[1].location = (.7, -.35, 1.0 + .5 * cl(e * 6)); BOSS.h[0].location = (-.1, -.6, .9)
        BAS.location = (1.0 + e * 4.2, -.5, .1 + e * 5.5 - e * e * 5); BAS.rotation_euler = (0, e * 5, 0); BF.set(t, e > 0); BAS.scale = (1.05,) * 3
        if n == 0 and e > .9: snip(t, (1.05, -.6, .0), 1.2 * max(.01, back(t, 1.7, .25)))
    elif n == 1:                                 # 全国へ
        look(*MAPC)
        for i, o in enumerate(SHOPS): o.scale = (max(.01, back(t, SPR + i * .07, .2)),) * 3
    elif n == 2:                                 # なし、なし
        look(*BYE); e = cl((t - CUT[1]) / .3); u = max(0, t - RAZT - .75)
        a = max(0, t - CUT[1] - .8); BAS.location = (-1.2 - a * a * 2.5, 0, .1 + abs(math.sin(t * 8)) * .12); BAS.scale = (1.05,) * 3; BAS.rotation_euler = (0, 0, 0); BF.set(t, True)
        RAZ.location = (1.25 + u * u * 8, -.2, .15 + abs(math.sin(t * 8 + 1)) * .12) if t > RAZT - .2 else HIDE; RAZ.rotation_euler = (0, .06 * math.sin(t * 6), 0); RAZ.scale = (1.35 * max(.01, back(t, RAZT - .2, .25)),) * 3; RF.set(t, True, 1)
    elif n == 3:                                 # 切るだけ
        look(*CUTC); CH.location = (0, .1, 0); c = (t - CUT[2]) / (TEN + .2 - CUT[2]); guest(0, t, (0, -.1, .55), 1.05, c)
        snip(t, (2.5 + .22 * math.sin(t * 5), -.5, 2.75 + .3 * math.sin(t * 3)), .75, 0, 1 if c < 1 else 0, -1.45); BOSS.hide()
        for i, o in enumerate(BITS):
            s = (t * 1.5 + i * .27) % 1.6
            if c < 1: o.location = ((1 if i % 2 else -1) * (.68 + (i * .23) % .55), -.9, 3.2 - s * s * 1.5)
    elif n == 4:                                 # 手抜き？
        look(*FACE); CH.location = (0, .1, 0); guest(0, t, (0, -.1, .3), 1.05, 1, True)
    elif n == 5:                                 # 家でできること
        look(*HOUC); e = lambda a: ease(t, a, .45)
        g = e(HOU); BAS.location = (Q - 4 + 2.75 * g, -.8, .1 + 1.2 * math.sin(math.pi * g) + hop(t, HOU + 1.0, .4, .25)); BAS.scale = (1,) * 3; BAS.rotation_euler = (0, 0, 0); BF.set(t)
        g = e(HOU + .35); RAZ.location = (Q + 4 - 2.7 * g, -.8, .15 + 1.2 * math.sin(math.pi * g) + hop(t, HOU + 1.2, .4, .25)); RAZ.scale = (1.35,) * 3; RAZ.rotation_euler = (0, .05 * math.sin(t * 5), 0); RF.set(t, ph=1)
    elif n == 6:                                 # つぎつぎ
        look(*LINE); CH.location = (0, .1, 0); u = (t - CUT[5]) / .95; j = int(u); f = u - j
        x = 4.2 * (1 - ease(f, 0, .22)) - 4.2 * ease(f, .8, .2); guest(j % 4, t, (x, -.1, .55), 1.05, cl((f - .25) / .4))
        snip(t, (2.5 + .2 * math.sin(t * 9), -.5, 2.8), .75, 0, 1, -1.45); BOSS.pose(t, (-1.75, .7, 0), .3, k=1.15, jump=abs(math.sin(t * 7)) * .15)
        for i, o in enumerate(BITS):
            s = (t * 2 + i * .27) % 1.5
            if .25 < f < .7: o.location = ((1 if i % 2 else -1) * (.68 + (i * .23) % .55), -.9, 3.1 - s * s * 1.5)
    elif n == 7:                                 # やめて残ったもの
        look(*STAR); u = max(0, t - STP)
        snip(t, (0, -.3, .1), 1.2 * (1 + .25 * (back(t, STP + .15, .25) if u else 0)), hop(t, STP + .15, .4, .3), .6 if u else .1)
        for o, q, f in ((BAS, -1, BF), (RAZ, 1, RF)): o.location = (q * (1.7 + u * u * 12), .3, .1); o.scale = (1.0 if q < 0 else 1.25,) * 3; o.rotation_euler = (0, q * u * 3, 0); f.set(t, u > 0)

run(update, dict(raz=(1.25, -.2, 2.6), bas=(-1.2, 0, 2.6)))
