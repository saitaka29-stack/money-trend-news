"""金を掘らずに大金持ち：金を採りに行く小舟の群れと、皿を売る店に積もる金貨"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../common"))
from sea import *
import sea as SEAM

WOD, WD2, WD3, STL = paint("wood", "8A5A36", "5E3A22"), paint("wood2", "A87448", "7C5230"), mat("4A2F20", .7), mat("8E96A0", .28, .9)
CRM, NVY, GLW = mat("EADFC8", .6), mat("27304E", .55), mat("FFC46A", .4, emit=4)
# ---------- 桟橋の店 ----------
DK_Z = 1.7
for i in range(24): box((.97, 13, .28), (5.2 + i * 1.0, -4, DK_Z - .14), WOD if i % 3 else WD2, None, .04)
for x in (6, 12, 18, 24, 28): [cyl(.32, 6, (x, y, -1.4), WD3, v=16) for y in (-9.8, -4, 1.8)]
HS = empty((21.5, -1.2, DK_Z))
box((11, 6, 6.2), (0, 0, 3.1), WD2, HS, .06)
for i in range(11): box((.08, .1, 6.2), (-5 + i, -3.03, 3.1), WD3, HS, 0)
box((7.6, .3, 3.0), (-.3, -2.95, 3.4), mat("FFCB82", .6, emit=.9), HS, .04); box((8.6, 1.5, .3), (-.3, -3.4, 1.8), WOD, HS, .05)
for x in (-4.1, -1.6, 1.0, 3.5): box((.22, .4, 3.2), (x, -3.05, 3.4), WD3, HS, .03)
for q in (-1, 1): o = box((13, 4.9, .3), (0, q * 2.0, 7.25), NVY, HS, .05); o.rotation_euler = (-q * .52, 0, 0)
prism([(-3.0, 0), (3.0, 0), (0, 1.8)], 10.8, (0, 0, 6.1), WD2, HS, .03).rotation_euler = (0, 0, math.pi / 2)
for i in range(9): o = box((1.02, 2.3, .1), (-4.4 + i * 1.02, -4.0, 5.35), [mat("C8402E", .6), CRM][i % 2], HS, .03); o.rotation_euler = (.32, 0, 0)
box((4.6, .35, 2.1), (0, -3.6, 7.9), WD3, HS, .06); tx = text("皿", 1.9, (0, -3.82, 7.85), GOLD, HS); tx.data.font = bpy.data.fonts.load(SC, check_existing=True)
for x in (-5.2, 5.2): ball(.55, (x, -4.3, 4.6), GLW, HS, (1, 1, 1.25), 16); line([(x, -4.3, 5.3), (x, -3.3, 6.2)], .05, WD3, HS)
def pan(r, m=STL, parent=None, n=40): return lathe([(0, 0), (r * .60, .0), (r * .64, r * .05), (r * .72, r * .09), (r * .76, r * .14), (r * .84, r * .18), (r * .97, r * .32), (r * 1.02, r * .32), (r * .87, r * .13), (r * .62, -r * .05), (0, -r * .05)], m, parent, n)
for i in range(4): o = pan(.62, STL, HS, 24); o.location = (-2.9 + i * 1.75, -3.1, 4.0); o.rotation_euler = (math.pi / 2, 0, 0)
# 店の男
MAN = empty((14.6, -8.3, DK_Z)); MAN.scale = (1.15,) * 3; SKN = mat("E9B48C", .55); VE = mat("7E2D34", .55)
for q in (-1, 1): box((.55, .6, 1.5), (q * .42, 0, .75), NVY, MAN, .12); box((.6, .95, .3), (q * .42, -.15, .15), WD3, MAN, .1)
ball(1.02, (0, 0, 2.35), VE, MAN, (1, .85, 1.12), 28); ball(.72, (0, 0, 4.0), SKN, MAN, seg=28)
for i in range(3): ball(.09, (0, -.9 + i * .03, 2.75 - i * .42), GOLD, MAN, seg=10)
cyl(1.15, .12, (0, 0, 4.48), WD3, MAN, .04); cyl(.72, .85, (0, 0, 4.9), WD3, MAN, .1); cyl(.74, .2, (0, 0, 4.62), VE, MAN, .02)
for q in (-1, 1): ball(.085, (q * .25, -.67, 4.08), EYE, MAN, (1, .6, 1.25), 12); o = ball(.2, (q * .19, -.68, 3.78), WD3, MAN, (1.35, .5, .5), 14); o.rotation_euler = (0, q * .3, 0)
ARM = []
for q in (-1, 1):
    e = empty((q * .95, 0, 2.95), MAN); line([(0, 0, 0), (q * .5, -.35, -.55), (q * .35, -1.0, -.35)], .24, CRM, e); ball(.27, (q * .35, -1.1, -.33), SKN, e, seg=14); ARM.append(e)
# 金貨
CO = cyl(.62, .17, HIDE, GOLD, bevel=.04, v=28); G2 = gold_mat("g2", .22, .06)
def coin(p=None, m=GOLD):
    q = bpy.data.objects.new("c", CO.data); sc.collection.objects.link(q); q.parent = p
    if m is not GOLD: q.material_slots[0].link = "OBJECT"; q.material_slots[0].material = m
    return q
PILE = empty((9.2, -6.6, DK_Z)); HP_, RP = 6.4, 4.3
bpy.ops.mesh.primitive_cone_add(radius1=RP * .93, radius2=.2, depth=HP_ * .93, location=(0, 0, HP_ * .46), vertices=40); fin(bpy.context.object, G2, PILE)
for i in range(520):
    u = 1 - math.sqrt(r3.random()); a = r3.random() * 6.283; r_ = RP * (1 - u) * r3.uniform(.93, 1.03); q = coin(PILE, G2 if i % 3 == 0 else GOLD); q.location = (r_ * math.cos(a), r_ * math.sin(a), max(.1, HP_ * u + r3.normal(0, .06)))
    sl = math.atan2(HP_, RP) * r3.uniform(.2, .8); q.rotation_euler = (r3.normal(0, .2), sl, a)
RAIN = [coin() for _ in range(46)]; rr = r3.random((46, 5))
# 皿の山
ST = []
for k in range(4):
    for i in range(13): o = pan(1.0, STL, None, 32); ST.append((o, k, i))
HERO = empty(HIDE); pan(1.75, STL, HERO, 64); HC = [coin(HERO) for _ in range(34)]; hr = r3.random((34, 4))
for o in HC: o.scale = (.5,) * 3
# 小舟
B_L, B_P, B_N = boat(True, False), boat(True, True), boat(False, False)
def dup(o): q = bpy.data.objects.new("f", o.data); sc.collection.objects.link(q); return q
BO = [(dup(B_L), r3.random(4)) for _ in range(130)]
FRONT = [(-9.5, -14.5, .1), (-3.2, -19, .25), (3.6, -23, .15), (-15, -20.5, .2), (-6.8, -26.5, .35)]
FR = [(dup(B_L), dup(B_P), dup(B_N)) for _ in FRONT]; FC = [(pan(.95, STL, None, 24), [coin() for _ in range(5)]) for _ in FRONT]
area((40, -50, 30), (15, -5, 5), 22, 26000, (1, .8, .55))

f = lambda i, k: S[i] + D[i] * k
UPT = f(3, .50); BUY = f(4, .62); TOOL = f(6, .52); FROM = f(2, .48)
json.dump(dict(upt=UPT, buy=BUY, tool=TOOL, stack=FROM), open(f"{W}/events.json", "w"))
HP = Vector((2.2, -27, 6.6))
C0 = ((11.4, 0, 9.6), (8.8, -39, 4.6)); C0b = ((11.8, 0, 9.4), (10, -36, 4.6))
A1 = ((0, 60, 0), (-6, -88, 42)); A2 = ((2, 70, 0), (4, -70, 36)); M1 = ((14.6, -6, 7.6), (9.5, -33, 5.8)); M2 = ((15.0, -6, 7.4), (12, -30, 5.4))
H1 = ((2.2, -27, 6.6), (2.2, -34.6, 8.0)); H2 = ((2.2, -27, 6.5), (2.8, -33.6, 8.4)); F1 = ((-3.4, -14, 6.6), (-7.5, -50, 8.6)); F2 = ((-3.0, -14, 6.4), (-5.5, -47.5, 8.2)); W1 = ((6.2, -6, 8.0), (-1, -56, 12)); W2 = ((6.6, -6, 8.0), (1, -54, 11))
P1 = ((10.6, -6, 9.0), (5, -29, 3.6)); P2 = ((10.8, -6, 9.0), (7, -28, 3.8)); L1 = ((7.0, -4, 8.6), (3, -60, 9))
def lerpc(a, b, e): return mix(a[0], b[0], e), mix(a[1], b[1], e)
def camera(t):
    if t < S[1] - .1: return lerpc(C0, C0b, t / S[1])
    if t < S[2] - .1: return lerpc(A1, A2, (t - S[1]) / 4.6)
    if t < S[3] - .1: return lerpc(M1, M2, (t - S[2]) / 4.6)
    if t < S[4] - .1: return lerpc(H1, H2, (t - S[3]) / 3.8)
    if t < S[5] - .1: return lerpc(lerpc(F1, F2, (t - S[4]) / 3), lerpc(W1, W2, (t - BUY) / 2), ease(t, BUY - .3, .7))
    if t < S[6] - .1: return lerpc(P1, P2, (t - S[5]) / 2)
    return lerpc(L1, C0, ease(t, S[6] - .1, END - S[6]))
def place(o, x, y, t, i, rz, k=1.9): o.location = (x, y, float(sea_z(x, y, t)) + .15); o.scale = (k,) * 3; o.rotation_euler = (.05 * math.sin(t * 2 + i), .04 * math.sin(t * 1.7 + i), rz)
def update(t):
    look(*camera(t)); RIP.clear()
    SEAM.sea(t) if not SEAM.ANCHOR_ONLY[0] else None
    s1, s2, s3, s4, s5, s6 = [S[i] - .1 for i in range(1, 7)]
    # 金貨の山：最初と最後は満杯、店のシーンでは少しだけ、皿が売れるたびに増える
    k = 1. if t < s1 else .0 if t < s4 else .22 + .5 * ease(t, BUY + .35, 1.6) if t < s5 else .72 + .28 * ease(t, s5, 1.2)
    PILE.scale = (max(.01, k),) * 3; PILE.location = (9.2, -6.6, DK_Z) if k > .01 else HIDE
    for o, (a, b, c, d, e) in zip(RAIN, rr):
        on = t < s1 or t >= BUY + .3 and t < s5 or t >= s5; u = (t * .85 + a) % 1; r_ = RP * k * 1.0 * math.sqrt(b); an = c * 6.28; z0 = DK_Z + HP_ * k * (1 - r_ / (RP * k + .001)); z = z0 + (1 - u * u) * 15
        o.location = (9.2 + r_ * math.cos(an), -6.6 + r_ * math.sin(an), z + .1) if on else HIDE; o.rotation_euler = (d * 6 + t * 7, e * 6 + t * 5, 0)
    # 男
    MAN.location = (14.6, -8.3, DK_Z + .10 * abs(math.sin(t * 5)) * (1 if t < s1 or t > BUY else .4)); MAN.rotation_euler = (0, 0, -.22 + .05 * math.sin(t * 2))
    up = (.9 + .25 * math.sin(t * 9)) if t < s1 or t > BUY else (.35 + .3 * math.sin(t * 8) if s2 < t < s3 else 0)
    for q, e in zip((-1, 1), ARM): e.rotation_euler = (-up * 1.5, 0, 0)
    # 皿の山
    for o, k_, i in ST:
        n = k_ + i * 4; x, y, z = 18.0 + k_ * 2.25, -8.9 + .25 * (k_ % 2), DK_Z + .06 + i * .19; o.rotation_euler = (0, 0, i); o.location = (x, y, z)
        if s2 <= t < s3:
            u = cl((t - (FROM - .35) - n * .032) / .42); o.location = (x - 9 * (1 - u), y - 3 * (1 - u), z + 14 * (1 - u) ** 1.4) if u > 0 else HIDE; o.rotation_euler = ((1 - u) * 5, (1 - u) * 3, i)
        elif t >= BUY and t < s6 + 9 and i >= 13 - 9 * ease(t, BUY, 1.6): o.location = HIDE
    # 主役の皿：20セント → 15ドル
    on = s3 <= t < s4; HERO.location = HP + Vector((0, 0, .08 * math.sin(t * 2.4))) if on else HIDE; g = back(t, s3, .4); HERO.scale = (max(g, .01) * (1 + .12 * math.sin(math.pi * cl((t - UPT) / .3))),) * 3; HERO.rotation_euler = (.52, .06 * math.sin(t * 1.5), t * .5)
    for i, (o, (a, b, c, d)) in enumerate(zip(HC, hr)):
        v = cl((t - UPT - a * .55) / .5); r_ = 1.05 * math.sqrt(b); o.location = (r_ * math.cos(c * 6.28), r_ * math.sin(c * 6.28), .1 + .42 * (1 - b) * d + 6 * (1 - v) ** 1.5) if on and v > 0 else HIDE; o.rotation_euler = ((1 - v) * 8 + (d - .5) * .7, (a - .5) * .7, c * 6)
    # 押し寄せる小舟
    for i, (o, (a, b, c, d)) in enumerate(BO):
        if s1 <= t < s2:
            x = -62 + 118 * a + 2 * math.sin(t + i); y = -72 + 230 * b + (t - S[1]) * (6 + 4 * c)
            if abs(x) < 9 and abs(y) < 9 or 0 < x < 34 and -16 < y < 9: o.location = HIDE; continue
            place(o, x, y, t, i, math.pi / 2 + .25 * (d - .5), 2.1)
        elif BUY - .3 <= t < s5 and i < 46:
            x = -44 + 46 * a; y = 14 + 80 * b; place(o, x, y, t, i, -.3 + .5 * d) if not (abs(x) < 10 and abs(y) < 9) else setattr(o, "location", HIDE)
        else: o.location = HIDE
    # 手前の舟：皿を買い、最後は灯りの消えた舟で帰る
    for i, ((x, y, rz), (l, p, n), (pn, cs)) in enumerate(zip(FRONT, FR, FC)):
        for o in (l, p, n, pn, *cs): o.location = HIDE
        if s4 <= t < s5:
            a = BUY + .1 + i * .16; got = t > a + .55; place(p if got else l, x, y, t, i, rz)
            u = cl((t - a) / .55); src = Vector((21, -8.9, DK_Z + 2)); dst = Vector((x, y, 5.6))
            if 0 < u < 1: pn.location = src.lerp(dst, u) + Vector((0, 0, 5 * math.sin(math.pi * u))); pn.rotation_euler = (u * 6, u * 4, 0); pn.scale = (1.5,) * 3
            for j, o in enumerate(cs):
                u = cl((t - a - .45 - j * .06) / .55)
                if 0 < u < 1: o.location = dst.lerp(Vector((9.2, -6.6, DK_Z + 3)), u) + Vector((0, 0, 5 * math.sin(math.pi * u))); o.rotation_euler = (u * 9 + j, u * 7, 0)
        elif t >= s6: v = t - s6; place(n, x - 3 - v * 3.2, y + 1.5, t, i, math.pi - .1 + rz)
film(update, dict(b0=lambda t: (-9.5, -14.5, 8.8), b1=lambda t: (-3.2, -19, 8.8), b2=lambda t: (3.6, -23, 8.8), pile=(9.2, -6.6, 9.5), hero=tuple(HP)))
