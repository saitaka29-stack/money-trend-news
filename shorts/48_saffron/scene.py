"""サフランはなぜ高い：花の山が赤い糸1本分に縮む → ごはんが黄色に → 花びらが飛んでめしべだけ → たった3本 → 150輪と1グラムの天びん → 花畑で大いそぎ＋手作業 → 手間ひま → また冒頭へ"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../common"))
from comic_shock import *
VI, VI2, RD, GRN = "9B5DE5", "7B3FC9", "F0282D", "4FA35A"
def petal(m, parent, a, k=1, tilt=.55, r=.42): e = empty((0, 0, 0), parent); e.rotation_euler = (0, 0, a); p = ball(.5 * k, (0, -r * k, .55 * k), m, e, (.72, .26, 1.25), 20); p.rotation_euler = (tilt, 0, 0); return e
def small():
    """山と花畑に使う小さな花（1つの形にまとめて使い回す）"""
    obs = []
    for i in range(6): a = math.pi * i / 3; o = ball(.2, (.17 * math.sin(a), -.17 * math.cos(a), .22), M(VI if i % 2 else VI2), None, (.72, .3, 1.25), 10); o.rotation_euler = (.55, 0, a); obs.append(o)
    obs += [ball(.05, (.05 * (q - 1), -.02, .42), M(RD), None, (.8, .8, 2.6), 8) for q in range(3)]
    bpy.ops.object.select_all(action="DESELECT"); [o.select_set(True) for o in obs]; bpy.context.view_layer.objects.active = obs[0]; bpy.ops.object.join(); o = bpy.context.object; bpy.ops.object.transform_apply(location=True, rotation=True, scale=True); o.location = HIDE; return o
BASE = small()
def inst(parent=None): o = bpy.data.objects.new("i", BASE.data); sc.collection.objects.link(o); o.parent = parent; return o
class Flower(Thing):
    """サフランの花。前の花びらに顔。s.p が花びら、s.th が赤いめしべ3本"""
    def __init__(s):
        s.base(.7, M(VI), hz=1.35, r=.15); cyl(.14, .9, (0, 0, .5), M(GRN), s.b); [line([(0, 0, .1), (q * .5, -.05, .6), (q * .95, -.05, .75)], .06, M(GRN), s.b) for q in (-1, 1)]; h = s.h = empty((0, 0, .9), s.b)
        s.p = [petal(M(VI if i % 2 else VI2), h, math.pi * i / 3, 1.25) for i in range(6)]; ball(.42, (0, 0, .4), M(VI2), h); s.f = SFace(h, 0, -1.02, .72, 1.35); s.th = [line([(q * .05, -.05, .6), (q * .2, -.1, 1.5), (q * .42, -.2, 2.05), (q * .5, -.25, 2.2)], .075, M(RD), h) for q in (-1, 0, 1)]
class Thread(Thing):
    """赤いめしべのキャラ"""
    def __init__(s): s.base(.3, M(RD), hz=.9, r=.12, fx=.18); ball(.38, (0, 0, 1.45), M(RD), s.b, (1, .8, 1.1)); cyl(.12, .5, (0, 0, .35), M("FFC61A"), s.b); cone(.12, .24, .75, (0, 0, .92), M(RD), s.b); cone(.3, .56, .5, (0, .02, 1.95), M(RD), s.b, 20); [cone(.11, .02, .3, (.45 * math.sin(a), .02 - .45 * math.cos(a), 2.3), M(RD), s.b, 10, 0) for a in [math.pi * i / 4 for i in range(8)]]; s.f = SFace(s.b, 0, -.3, 1.45, 1.05)
FL = Flower(); TH = [Thread() for _ in range(3)]; ME = Shock(3); WK = [Shock(i, c) for i, c in ((0, "2FA36B"), (1, "E8527A"), (2, "2F78A3"))]
# 150輪の山
HE = empty(HIDE); r_ = random.Random(5); n = 0; HP = []
for z, R0, c in ((0, 2.1, 56), (.42, 1.65, 40), (.84, 1.2, 27), (1.26, .8, 17), (1.66, .4, 8), (2.0, .08, 2)):
    for i in range(c): a = i * 2.39996; r = R0 * math.sqrt((i + .5) / c); o = inst(HE); o.location = (r * math.cos(a), r * math.sin(a), z + r_.uniform(-.05, .08)); o.rotation_euler = (r_.uniform(-.5, .5) + .3, r_.uniform(-.5, .5), r_.uniform(0, 6)); o.scale = (1.35,) * 3; HP.append((o, tuple(o.location))); n += 1
assert n == 150
DISH = empty(HIDE); cyl(1.5, .16, (0, 0, .08), M("FFFFFF"), DISH, .06); cyl(1.1, .06, (0, 0, .18), M("DDE8F5"), DISH, .02); TINY = empty((0, 0, .3), DISH); [line([(-.5 + .12 * j, -.1 + .1 * j, .02 + .04 * j), (0, -.15 + .1 * j, .1 + .05 * j), (.45 - .08 * j, .02 * j, .04)], .055, M(RD), TINY) for j in range(4)]
for i, x in enumerate((0, 200, 400, 600, 800, 1000, 1200, 1400)): floor(x, ("FFC94A", "FFD9A0", "D9F2C4", "FFD9DE", "FFE08A", "9CCB73", "FFE9B0", "C9A7E8")[i])
# ごはん
box((8.5, 2.6, 1.0), (200, .6, .5), M("B5743C"), bevel=.08); PAN = cyl(2.25, .5, (200, .4, 1.3), M("3A3F55"), None, .08); [cyl(.2, .9, (200 + q * 2.55, .4, 1.4), M("3A3F55"), None, .05, (0, math.pi / 2, 0)) for q in (-1, 1)]; WR = dome(2.0, 1.1, (200, .4, 1.45), M("FFFFFF")); YR = dome(2.04, 1.14, (200, .4, 1.45), M("FFC61A")); PF = [Face(None, 200, -1.78, 2.05, 2.2)]
PD = box((2.4, 1.6, 1.2), (600, .3, .6), M("FFD23F"), bevel=.08); CR = None
# 天びん
BA = empty((800, .5, 0)); cone(1.0, .22, 2.6, (0, 0, 1.3), M("6C5AA8"), BA); BM = empty((0, 0, 2.7), BA); box((5.4, .3, .2), (0, 0, 0), M("8E7BD0"), BM); ball(.28, (0, -.1, 0), M("FFD23F"), BM); PN = [empty(HIDE) for _ in (0, 1)]
for p in PN: cyl(1.35, .16, (0, 0, 0), M("FFFFFF"), p, .05); [line([(q * 1.2, 0, .05), (0, 0, 2.1)], .035, M("5B5488"), p) for q in (-1, 1)]
# 花畑
FD = []
for j in range(8):
    for i in range(9): o = inst(); o.location = (996.4 + .9 * i + .2 * (j % 2), -3.6 + 1.15 * j, 0); o.scale = (1.7,) * 3; o.rotation_euler = (.25, 0, r_.uniform(0, 6)); FD.append(o)
box((7.5, 2.4, 1.1), (1200, .4, .55), M("B5743C"), bevel=.08); PIL = [inst() for _ in range(26)]
for i, o in enumerate(PIL): o.location = (1198.0 + r_.uniform(-.75, .75), r_.uniform(-.5, .7), 1.15 + .32 * (i // 9)); o.scale = (1.4,) * 3; o.rotation_euler = (.3, r_.uniform(-.4, .4), r_.uniform(0, 6))
PT = [ball(.2, HIDE, M(VI), None, (.8, .3, 1.3), 14) for _ in range(7)]; SW = [drop(1.3) for _ in range(6)]
SH = tm(0, 1.0) - .5; YEL = tm(1, .55); TOP = tm(1, 1.0); BLOW = tm(2, 2.0); CNT = tm(3, 1.0); H150 = tm(4, 1.0); HND = tm(5, 3.0); LST = tm(6, 1.0); DROP = END - .3
events(sh=SH, yel=YEL, top=TOP, blow=BLOW, cnt=CNT, h150=H150, hnd=HND, lst=LST, drop=DROP)
ALL = [FL, TH, ME, WK, HE, DISH, PN, PT, SW]
def heap(loc, k, n=150, t=99, t0=0, d=1): 
    HE.location = loc; HE.scale = (k,) * 3
    for i, (o, p) in enumerate(HP): u = cl((t - t0 - d * i / 150) / .22); o.location = (p[0], p[1], p[2] + 6 * (1 - u) ** 2) if u > 0 else (0, 0, -90)
def sweat(x, y, z, t):
    for i, d in enumerate(SW): u = (t * 1.8 + i / 6) % 1; q = -1 if i % 2 else 1; d.location = (x + q * (.7 + .8 * u), y - .6, z + 1.0 * math.sin(math.pi * u) - .3 * u)
def hook(t):
    u = 0 if t >= DROP else t; s = 1 - ease(u, SH, .22); b = u > SH + .15
    if s > .02: heap((0, 0, .2), 1.32 * s)
    DISH.location = (0, -.3, 0); DISH.scale = (1.5 * (1 + bounce(u, SH + .2, .1)),) * 3; TINY.scale = (max(.001, 1.0 * b),) * 3
    ME.go((-2.0, 1.7, 0) if b else (-2.3, 2.8, 0), t, "shock" if b else "", k=1.35, arm=1 if b else 0, turn=.3)
    return [shot(0, 13.4 - 3.6 * ease(u, SH + .1, .35), 2.2 - .9 * b + shake(u, SH + .2, .2), 5.0, bg=("burst",), c=(0, -.8, .6))]
def update(t):
    gone(*ALL)
    if t < CUT[1] or t >= DROP: return hook(t)
    if t < CUT[2]:
        if t < TOP - .1:
            y = ease(t, YEL, .45); YR.scale = (max(.001, y),) * 3; PF[0].set(t); f = cl((t - CUT[1]) / (YEL - CUT[1])); TH[0].put((200 + .6 * math.sin(t * 6) * (1 - f), -.6, 7.2 - 4.2 * f * f), t, "", .7 * (1 - ease(t, YEL - .05, .12)) + .001, arm=1, rot=t * 6)
            return [shot(200, 12.8 - .8 * y, 2.9 + shake(t, YEL, .1), 4.6, bg=("dots", "FFE9C2", "FFC98A"), c=(200, -1, 4.4))]
        b = back(t, TOP, .3); TH[1].put((600, -.1, 1.2), t, "grin", 1.65 * max(.01, b), arm=1); ME.go((597.9, -.6, 0), t, "shock", k=1.15, arm=1, turn=.4); WK[1].go((602.1, -.6, 0), t, "shock", k=1.15, arm=1, turn=-.4)
        return [shot(600, 12.6, 2.9 + shake(t, TOP, .15), 3.6, bg=("burst",), c=(600, -1, 5.2))]
    if t < CUT[3]:
        w = max(0, t - BLOW); FL.put((400, 0, 0), t, "shock" if w else "", 1.5, arm=1 if w else .3, sq=bounce(t, BLOW, .12), rot=.05 * math.sin(t * 6))
        for i, p in enumerate(FL.p): a = i * math.pi / 3; p.location = (math.sin(a) * 5 * w, 0, 3.5 * w * (1 + .3 * (i % 2)) - 1.5 * w * w); p.scale = (max(.001, 1 - .75 * w) if w < 1.3 else .001,) * 3
        return [shot(400, 12.8 - 1.0 * ease(t, tm(2, 1.0), .5), 2.5 + .1 * ease(t, tm(2, 1.0), .5) + shake(t, BLOW, .15), 4.2, bg=("dots", "E3F7D0", "A9DB8A") if not w else ("burst",), c=(400, -.6, 5.4), th=(400, -.6, 4.4))]
    if t < CUT[4]:
        for p in FL.p: p.location = (0, 0, 0); p.scale = (1,) * 3
        b = t > CNT - .1; FL.put((1400, 2.6, 0), t, "" if not b else "sad", 1.7)
        for i, h in enumerate(TH): a = CNT - .1 + .22 * i; k = back(t, a, .25) if t > a else 0; h.put((1398.3 + 1.7 * i, -1.6, hop(t, a, .35, .9)), t, "", .95 * max(.001, k), arm=1, ph=i)
        return [shot(1400, 12.8, 2.3 + shake(t, CNT + .44, .15), 3.8, bg=("dots", "EBDDFB", "C3A4EE"), a=(1398.3, -1.6, 3.0), b=(1400, -1.6, 3.0), d_=(1401.7, -1.6, 3.0))]
    if t < CUT[5]:
        g = ease(t, H150 - .15, .75); a = .22 - .36 * 0 - .22 * g; BM.rotation_euler = (0, a, 0); dx, dz = 2.55 * math.cos(a), 2.55 * math.sin(a)
        PN[0].location = (800 - dx + .75, -.3, .75 + dz * .6); PN[1].location = (800 + dx - .35, -.3, .75 - dz * .6); z0 = PN[0].location.z; z1 = PN[1].location.z
        heap((800 - dx + .75, -.3, z0 + .1), .78, t=t, t0=H150 - .3, d=1.0); DISH.location = (800 + dx - .35, -.5, z1 + .05); DISH.scale = (.72,) * 3; TINY.scale = (1.9,) * 3
        return [shot(800, 13.6, 3.0 + shake(t, H150 + .8, .12), 4.4, bg=("dots", "FFF0B8", "FFD75E") if t < H150 + .7 else ("burst",), l=(800 - dx + .75, -.6, z0 + 2.7), r=(800 + dx - .35, -.6, z1 + 1.5))]
    if t < CUT[6]:
        if t < HND - .1:
            for i, p in enumerate(WK): s_ = t * 4.5 + i * 2.1; p.go((997.9 + 2.1 * i + .55 * math.sin(s_), (.9, -1.6, .4)[i], 0), t, "", k=1.4, turn=.5 * math.sin(t * 9 + i), rot=.25 * math.sin(t * 13 + i), arm=0, hands=[(-.45, -.62, .55 + .35 * abs(math.sin(t * 13 + i))), (.45, -.62, .55 + .35 * abs(math.cos(t * 13 + i)))]); 
            sweat(1000, -1.6, 3.3, t); return [shot(1000, 13.2, 2.6, 5.2, bg=("speed", "FFD9A8", "FFF3DC", "FFB46B"), c=(1000, -1, 4.6))]
        ME.go((1200, 1.9, .55), t, "hold", k=1.75, hands=[(-.42, -.95, .75 + .12 * abs(math.sin(t * 16))), (.42, -.95, .75 + .12 * abs(math.cos(t * 16)))]); DISH.location = (1202.2, -.3, 1.1); DISH.scale = (.72,) * 3; TINY.scale = (1,) * 3; sweat(1200, 1.4, 4.0, t)
        for i, p in enumerate(PT): u = (t * 1.3 + i / 7) % 1; p.location = (1200 - .3 - 2.2 * u, -.9, 1.9 + 1.5 * math.sin(math.pi * u) - .7 * u); p.rotation_euler = (0, t * 6 + i, 0)
        return [shot(1200, 11.6, 2.9, 4.2, bg=("dots", "FFE9C2", "FFC98A"), c=(1200, 1, 5.2))]
    b = t > LST; heap((-1.35, 1.6, 0), .85); ME.go((.9, -.8, 0), t, "shock" if not b else "laugh", k=1.55, arm=1 if b else 0, hands=None if not b else [(-.55, -.55, 1.3), (.7, -.45, 2.35)])
    TH[0].put((1.95 if b else 0, -1.3, 3.5 if b else -60), t, "", .6, arm=1)
    return [shot(0, 13.2 - 1.0 * ease(t, LST, .2), 2.9 + shake(t, LST, .2), 4.0, bg=("dots",) if not b else ("burst",), c=(1.5, -1, 5.0))]
if __name__ == "__main__": run(update)
