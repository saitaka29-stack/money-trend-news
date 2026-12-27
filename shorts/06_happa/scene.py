"""山の葉っぱが、料理のお皿で飾りになる。もみじが主役。漫画風"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../common"))
from manga import *

sky("BDEBFF"); O = 80; SH = "6FA24E"
ink(0); box((70, 200, .2), (0, 0, -.1), mat("A9D66B", flat=True), bevel=0); box((3.2, 60, .02), (0, -16, .01), mat("F3E2A9", flat=True), bevel=0)
ink(.12)
for x, y, r, h, c in ((-8, 26, 9, 11, "5FAE5A"), (7, 30, 11, 15, "3F9360"), (0, 38, 12, 12, "7CC26A"), (17, 34, 9, 9, "5FAE5A"), (-19, 34, 10, 12, "3F9360")): ball(r, (x, y, 0), mat(c), scale=(1, .5, h / r), seg=32)
ink(.06); LEAFC = ["E8452C", "FF8A1F", "FFC02E", "D7352F"]
for i, (x, y, s) in enumerate(((-4.3, 5, 1.2), (4.4, 6, 1.4), (-6.5, 10, 1.5), (7.2, 11, 1.6), (-2.6, 13, 1.1), (3.1, 14, 1.2), (-9.5, 14, 1.6))):
    cyl(.2 * s, 1.8 * s, (x, y, .9 * s), WOOD, v=12); m = mat(LEAFC[i % 4])
    for dx, dz, r in ((0, 2.7, 1.05), (-.75, 2.1, .8), (.75, 2.15, .8)): ball(r * s, (x + dx * s, y, dz * s), m, seg=18)
ink(.05); HOUSE = []
for x, y, s in ((-3.2, 8.5, 1), (.6, 10, 1.1), (4.0, 9, .9)):
    e = empty((x, y, 0)); HOUSE.append(e); box((2.2 * s, 1.6, 1.3 * s), (0, 0, .65 * s), mat("FFF1D6"), e); prism([(-1.5 * s, 0), (1.5 * s, 0), (.9 * s, .95 * s), (-.9 * s, .95 * s)], 2.1, (0, 0, 1.3 * s), mat("5A6472"), e); box((.5 * s, .1, .8 * s), (0, -.82, .4 * s), WOOD, e)

def maple(col="E8452C", k=1, face=True):
    r = empty(HIDE); b = empty((0, 0, .95 * k), r); pts = []
    tips = [(-52, .72), (-8, .95), (40, 1.05), (90, 1.15), (140, 1.05), (188, .95), (232, .72)]
    for i, (a, q) in enumerate(tips):
        f = lambda d, z: (z * k * math.cos(math.radians(d)), z * k * math.sin(math.radians(d)))
        pts += [f(a - 9, q * .74), f(a, q), f(a + 9, q * .74)]
        if i < 6: pts.append(f((a + tips[i + 1][0]) / 2, .5))
    pts.append((0, -.42 * k))
    prism(pts, .2 * k, (0, 0, 0), mat(col), b, .03 * k); line([(0, 0, -.35 * k), (.03 * k, 0, -.7 * k), (.12 * k, 0, -.95 * k)], .045 * k, mat("9A3B1D"), b)
    return r, b, (Face(b, 0, -.13 * k, .1 * k, .95 * k) if face else None)
ink(.035); MO = maple(k=1.0)
def leaf(t, p, k=1, up=0, rz=0, tilt=0, sad=False):
    MO[0].location = (p[0], p[1], p[2] + up); MO[0].scale = (k,) * 3; MO[0].rotation_euler = (tilt, 0, rz); MO[1].rotation_euler = (0, .09 * math.sin(t * 5), 0); MO[2].set(t, sad)
SMALL = [maple(LEAFC[i % 4], .34, False)[0] for i in range(16)]
ink(.04)
def granny(col, ap):
    m = Man(col, None, pick=False, vest=ap, shad=SH); g = mat("D9DCE3")
    ball(.52, (0, .1, 1.6), g, m.b, (1.02, .95, .95)); ball(.25, (0, .12, 2.17), g, m.b); 
    kit.INKW = 0
    for q in (-1, 1): bpy.ops.mesh.primitive_torus_add(major_radius=.155, minor_radius=.018, location=(q * .24, -.55, 1.5), rotation=(math.pi / 2, 0, 0)); fin(bpy.context.object, mat("6B4A8E", flat=True), m.b)
    kit.INKW = .04
    m.bk = empty((0, -.62, .55), m.b); cone(.32, .45, .4, (0, 0, .1), mat("D39A4C"), m.bk)
    for i in range(5): ball(.14, (.2 * math.cos(i * 1.26), .2 * math.sin(i * 1.26), .32), mat(LEAFC[i % 4]), m.bk, seg=8)
    return m
GR = [granny("8E6BBF", "FFF4E0"), granny("3A86FF", "FFE08A"), granny("FF6FA3", "FFFFFF"), granny("2EC4B6", "FFF4E0")]
# 料亭（x=80）
ink(0); box((60, 100, .2), (O, 0, -.1), mat("C98F52", flat=True), bevel=0); box((40, .2, 30), (O, 6, 10), mat("F6E3BC", flat=True), bevel=0)
ink(.05)
for i in range(-3, 4): box((.14, .16, 14), (O + i * 1.6, 5.8, 6), mat("7A4A2A")); 
for z in (3.6, 5.6, 7.6): box((14, .16, .14), (O, 5.75, z), mat("7A4A2A"))
box((7, 2.6, .25), (O, -1.1, .95), mat("8A4B2A")); 
for x in (-3, 3): box((.3, .3, .9), (O + x, -1, .4), mat("6E3A1E"))
CHEF = Man("FFFFFF", None, pick=False, vest="2F5D8C", shad="9C6A38"); ball(.515, (0, .07, 1.56), mat("2B2D42"), CHEF.b, (1, .97, .95)); cyl(.5, .42, (0, 0, 2.02), mat("FFFFFF"), CHEF.b, bevel=.06)
PL = empty(HIDE); cyl(1.35, .14, (0, 0, .07), mat("2F5D8C"), PL, v=48); ink(0); cyl(1.15, .02, (0, 0, .15), mat("F4FAFF", flat=True), PL, bevel=0, v=48); ink(.035)
for i in range(5): o = box((.3, .75, .2), (-.75 + i * .27, -.25, .27), mat("FF7A6B" if i % 2 == 0 else "FFB4A2"), PL, .06); o.rotation_euler = (.35, 0, .2)
for i in range(6): ball(.2, (.62 + .16 * math.cos(i), -.35 + .16 * math.sin(i), .25), mat("F7FFF0"), PL, seg=10)
ball(.13, (.2, -.75, .24), mat("7BC950"), PL)
# トラック
ink(.04); TRU = empty(HIDE); box((1.9, 1.3, 1.1), (-.35, 0, 1.0), mat("FFFFFF"), TRU, .06); box((.9, 1.3, .95), (1.1, 0, .92), mat("2EC4B6"), TRU, .15); box((.5, 1.32, .4), (1.25, 0, 1.12), mat("CFF3FF"), TRU, .05)
WH4 = [cyl(.3, .22, (x, y, .3), mat("2B2D42"), TRU, rot=(math.pi / 2, 0, 0)) for x in (-.8, 1.0) for y in (-.62, .62)]
TF = Face(TRU, -.35, -.7, 1.05, .95)

A0 = ((0, 0, 1.95), (0, -12.4, 2.8)); A0Z = ((0, 0, 1.95), (0, -11.4, 2.7)); TOWN = ((0, 6, 2.6), (0, -15, 8.5)); TOWN2 = ((0, 6, 2.6), (0, -13, 7.6)); LONE = ((0, -1, 1.35), (0, -8.4, 1.9))
DISH = ((O, -1.0, 1.95), (O, -10.4, 4.0)); DISH2 = ((O, -1.0, 1.75), (O, -8.4, 3.4)); DISH3 = ((O, -1.0, 2.8), (O, -9.4, 4.4)); GRS = ((0, 0, 1.9), (0, -13.6, 2.8)); ROAD = ((0, -1, 1.7), (0, -12.4, 2.8))
SU = S[3] + D[3] * .52; OKU = S[4] + D[4] * .5; NEED = S[5] + D[5] * .5; DEL = S[6] + D[6] * .42; HOME = S[6] + D[6] * .72
CUT = [S[1] - .15, S[2] - .15, S[3] - .15, S[4] - .15, S[5] - .15, S[6] - .15, DEL, HOME]
json.dump(dict(cut=CUT, su=SU, oku=OKU, need=NEED, home=HOME, deli=DEL), open(f"{W}/events.json", "w"))
def plate(k=1.2): PL.location = (O, -1.25, 1.08); PL.scale = (k,) * 3
def on_plate(t, e, k=.8): leaf(t, (O + .82 + 1.6 * (1 - e), -.6, 1.25 + 3.4 * (1 - e) ** 2), k, 0, 0, -.12)

def update(t):
    n = sum(t >= round(c * FPS) / FPS - 1e-6 for c in CUT)
    for m in GR: m.hide()
    CHEF.hide()
    for o in (MO[0], PL, TRU, *SMALL): o.location = HIDE
    for o in HOUSE: o.scale = (1,) * 3
    for m in GR:
        for q in (0, 1): m.h[q].location = ((2 * q - 1) * .5, -.5, .72)
    if n in (0, 8):                          # 山で葉っぱを拾う
        tt = t if n == 0 else t - END; look(*cams(t, A0, [(.3, 3, A0Z)] if n == 0 else []))
        GR[0].pose(t, (-1.05, .1, 0), .25, k=1.18, jump=hop(tt, 1.2, .4, .25)); GR[0].h[1].location = (.72, -.4, 1.2)
        leaf(t, (.95, -.6, .75), 1.05, abs(math.sin(tt * math.pi / .75)) * .22)
        for i, o in enumerate(SMALL[:10]): s = (tt * .9 + i * 1.7) % 7; o.location = (-2.8 + i * .62 + .3 * math.sin(tt * 2 + i), 2.5 - (i % 3), 6.6 - s); o.rotation_euler = (.5, tt * 1.5 + i, i); o.scale = (1.1,) * 3
    elif n == 1:                             # 町
        e = (t - CUT[0]) / (CUT[1] - CUT[0]); look(*(mix(TOWN[k], TOWN2[k], e) for k in (0, 1)))
        for i, o in enumerate(HOUSE): g = max(.01, back(t, CUT[0] + .1 + i * .12, .25)); o.scale = (1, 1, g)
        for i, m in enumerate(GR[:3]): m.pose(t, (-2 + i * 2, 1.5 - (i % 2), 0), .3 - .3 * i, 0, i, jump=abs(math.sin(t * 6 + i)) * .2)
    elif n == 2:                             # だれが買うの？
        look(*LONE); leaf(t, (0, -1, .1), 1.05, 0, 0, 0, True)
        for i, o in enumerate(SMALL[:8]): o.location = (-1.9 + i * .52, -1.8 - .5 * (i % 2), .1); o.rotation_euler = (-1.45, 0, i); o.scale = (1,) * 3
    elif n == 3 or n == 5:                   # 料理のお皿へ
        look(*(cams(t, DISH, [(SU, .4, DISH2)]) if n == 3 else DISH3)); plate(); CHEF.pose(t, (O - .85, 1.1, .35), k=1.25, jump=hop(t, SU + .3, .4, .2) if n == 3 else hop(t, NEED, .4, .3) + hop(t, NEED + .5, .4, .3))
        if n == 3: on_plate(t, ease(t, SU, .3)) if t > SU else None
        else: on_plate(t, 1); CHEF.h[1].location = (.72, -.3, 1.35)
    elif n == 4:                             # おばあちゃんたち
        look(*GRS)
        for i, m in enumerate(GR): m.pose(t, ((i - 1.5) * 1.28, .2 - .7 * (i % 2), 0), .12 * (1.5 - i), 0, i, jump=abs(math.sin(t * 6 + i * 1.6)) * .3 * (1 if t < OKU else 1.5), k=1.05)
        if t > OKU:
            for i, o in enumerate(SMALL): u = t - OKU; s = u * 1.6 - (i % 4) * .25; o.location = (-2.6 + (i * 1.37) % 5.4, .9 - 2.5 * (i % 2), 1 + s * 2.6 - s * s * .75) if s > 0 else HIDE; o.rotation_euler = (.3, u * 4 + i, i); o.scale = (1.2,) * 3
    elif n == 6:                             # 山の葉っぱ
        look(*LONE); leaf(t, (0, -1, .1), 1.05, abs(math.sin(t * 5)) * .1, 0, 0, t < CUT[5] + .9)
    elif n == 7:                             # トラックで届ける
        look(*ROAD); x = -4.6 + 9.2 * ((t - DEL) / max(.1, HOME - DEL)); TRU.location = (x, -1, .05 * abs(math.sin(t * 20))); TRU.scale = (1.25,) * 3; TF.set(t)
        MO[0].location = (x - .5, -.9, 2.0 + .1 * abs(math.sin(t * 16))); MO[0].scale = (.8,) * 3; MO[0].rotation_euler = (0, -.15, 0); MO[2].set(t)

run(update, dict(leaf=(0, -1, 2.4), chef=(O - .55, 1, 3.6), dish=(O + .5, -.8, 2.6)))
