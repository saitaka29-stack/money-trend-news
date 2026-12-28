import os, sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "common"))
from cast2 import *
R_ = ink("FF6A55", "B5281A"); GD = ink("FFD21F", "E89A00"); sin = math.sin
class Shed:
    """顔つきの物置。fancy() で高級店の変装をつける"""
    def __init__(s, sign=None):
        s.r = empty(); s.b = empty((0, 0, .35), s.r); box((1.7, 1.2, 1.7), (0, .6, .85), G2, s.b, .02)
        with thin(.012): [box((.02, .03, 1.6), (-.62 + .31 * i, -.005, .85), G3, s.b, 0) for i in range(5)]
        prism([(-1.08, 0), (1.08, 0), (0, .72)], 1.5, (0, .55, 1.68), G3, s.b, .02); box((.7, .05, .3), (.45, -.03, .16), G1, s.b, .01)
        with thin(0): [line([(x, -.21, z), (x + .1, -.21, z + .13), (x + .02, -.21, z + .22)], .012, BLK, s.b) for x, z in ((-.5, 1.75), (.35, 1.8))]
        s.f = Mug(s.b, -.04, 1.05, 1.5); s.a = [Limb(s.r, .055, BLK, WHT, .12) for _ in (0, 1)]; s.l = [Limb(s.r, .06, BLK, BLK, .13) for _ in (0, 1)]
        s.x = empty((0, 0, 0), s.b)            # 変装：ちょびひげ・蝶ネクタイ・看板・赤い屋根布
        for q in (-1, 1): prism([(0, 0), (.3, .17), (.3, -.17)] if q > 0 else [(0, 0), (-.3, -.17), (-.3, .17)], .1, (0, -.1, .34), R_, s.x, .02); o = ball(.1, (q * .11, -.08, .92), BLK, s.x, (1.5, .5, .6), 14); o.rotation_euler[1] = q * .3
        ball(.09, (0, -.14, .34), GD, s.x, seg=14)
        for i in range(7): prism([(-.16, .3), (.16, .3), (.16, 0), (.08, -.08), (-.08, -.08), (-.16, 0)], .12, (-.93 + .31 * i, -.24, 1.5), R_ if i % 2 == 0 else WHT, s.x, .01)
        box((1.9, .1, .5), (0, -.35, 2.15), BLK, s.x, .03)
        with thin(0): text(sign or "RESTAURANT", .27, (0, -.42, 2.15), GD, s.x)
        s.pose()
    def pose(s, L=(-1.2, -.2, .8), R=(1.2, -.2, .8), walk=0, face="calm", tilt=0, dz=0, fancy=1., sx=1):
        s.f.set(face); s.b.location[2] = .35 + dz; s.b.rotation_euler = (0, tilt, 0); s.b.scale = (sx, 1, 2 - sx); s.x.scale = (max(.001, fancy),) * 3; s.x.location = (0, 0, (1 - fancy) * 1.0)
        for q, l, h in zip((-1, 1), s.a, (L, R)): l.set((q * .85, 0, 1.15 + dz), h)
        for q, l in zip((-1, 1), s.l): l.set((q * .4, .1, .4 + dz), (q * .42, .1 - .25 * q * sin(walk), .12 + max(0, q * math.cos(walk)) * .18 * (walk != 0)))
hut = Shed("高級レストラン" if JA else None); man = Guy(R_, "short"); pals = [Guy(c, h, skirt=(h == "bob")) for c, h in ((G3, "bob"), (G1, "bald"), (WHT, "short"))]
gnd = box((90, 70, .1), (0, 8, -.05), WHT, None, 0); fence = group(*[prism([(-.3, 0), (.3, 0), (.3, 1.5), (0, 1.8), (-.3, 1.5)], .1, (-7 + .7 * i, 2.6, 0), WHT, None, 0) for i in range(21)]); bush = group(*[ball(.6, (x, 2.1, .3), G1, None, (1.2, .8, .9), 18) for x in (-2.6, -1.9, 2.0, 2.8)])
# 1位のバッジ
badge = empty(); cyl(.62, .14, (0, 0, 0), GD, badge, .03, (math.pi / 2, 0, 0), 40); [prism([(-.16, 0), (.16, 0), (.24, -.75), (.05, -.6), (-.12, -.78)], .06, (q * .25, .05, -.45), R_, badge, .01) for q in (-1, 1)]
with thin(0): arc(0, -.08, 0, .5, .5, 0, 2 * math.pi, .022, badge, flat("B87400"), 32); text("1位" if JA else "#1", .55 if JA else .68, (0, -.1, 0), BLK, badge)
desk = empty(); box((2.6, 1.0, .12), (0, 0, .95), G1, desk, .02); [box((.14, .8, .95), (q * 1.15, 0, .47), G3, desk, .01) for q in (-1, 1)]; box((1.1, .06, .75), (.25, -.05, 1.4), G3, desk, .03); ball(.1, (.25, -.09, 1.4), WHT, desk, (1, .3, 1), 16)
bub = [star(.24, GD) for _ in range(15)]
# 料理の写真
dish = empty(); cyl(1.35, .1, (0, 0, .05), WHT, dish, .03, v=48); cyl(1.0, .04, (0, 0, .11), G1, dish, .01, v=48)
foam = [ball(k, (x, y, z), WHT, None, (1, 1, .85), 18) for x, y, z, k in ((-.35, 0, .3, .33), (.3, .1, .3, .35), (0, -.2, .3, .36), (0, .1, .62, .32), (-.12, -.05, .88, .24), (.02, -.02, 1.1, .16))]
cherry = ball(.14, (0, 0, 1.32), R_, None, seg=16); leaf = prism([(0, 0), (.2, .12), (.42, 0), (.2, -.12)], .04, (.05, -.05, 1.4), G3, None, .01)
can = Prop(-.36, .05, 1.0, lambda b: (cyl(.35, 1.25, (0, 0, 0), R_, b, .03, v=32), cyl(.36, .22, (0, 0, -.52), WHT, b, .01, v=32), cyl(.2, .18, (0, 0, .7), G1, b, .02, v=24), cyl(.09, .3, (-.12, 0, .84), WHT, b, .01, (0, math.pi / 2, 0), 16)), h=.95, arms=.36, legs=.15)
with thin(0): text("ひげそり用" if JA else "SHAVING", .15 if JA else .16, (0, -.375, .42), flat("FFFFFF"), can.b)
jet = [ball(.1, (0, 0, 0), WHT, None, seg=12) for _ in range(9)]
steps = [box((1.15, 1.6, .6 + .55 * i), (-2.3 + 1.15 * i, .4, (.6 + .55 * i) / 2), (WHT, G1)[i % 2], None, .02) for i in range(5)]
class Ph(Prop):
    def __init__(s, m):
        def b(e):
            prism([(-.6, -.42), (.6, -.42), (.45, .32), (-.45, .32)], .6, (0, 0, 0), m, e, .06); cyl(.12, 1.25, (0, 0, .52), BLK, e, .03, (0, math.pi / 2, 0), 18); [ball(.2, (q * .58, 0, .46), BLK, e, (.8, 1, 1.1), 16) for q in (-1, 1)]
        Prop.__init__(s, -.33, .0, .95, b, h=.55, arms=0, legs=.25)
phones = [Ph((R_, WHT, G2)[i % 3]) for i in range(12)]
pod = empty(); box((2.6, 1.6, .9), (0, .4, .45), GD, pod, .03); [box((2.3, 1.5, h), (q * 2.45, .5, h / 2), G1, pod, .03) for q, h in ((-1, .55), (1, .35))]
with thin(0): text("1", .8, (0, -.44, .45), BLK, pod); text("2", .45, (-2.3, -.3, .28), BLK, pod)
conf = [box((.16, .03, .1), (0, 0, 0), (R_, GD, WHT)[i % 3], None, 0) for i in range(26)]
fork, knife = empty(), empty(); box((.09, .04, 1.5), (0, 0, 0), G2, fork, .01); [box((.06, .04, .4), (-.12 + .12 * i, 0, .9), G2, fork, .01) for i in range(3)]; box((.32, .04, .1), (0, 0, .7), G2, fork, .01); box((.1, .04, 1.2), (0, 0, -.1), G2, knife, .01); prism([(-.08, 0), (.1, 0), (.12, .7), (0, .85), (-.08, .6)], .04, (0, 0, .4), G2, knife, .01)
fly = ball(.07, (0, 0, 0), BLK, None, (1.3, 1, 1), 12)
front = empty(); box((2.1, .06, 2.7), (0, 0, 1.35), GD, front, .02); box((1.8, .08, .5), (0, -.02, 2.3), BLK, front, .02); box((.7, .08, 1.3), (0, -.02, .7), R_, front, .02); [box((.4, .08, .5), (q * .72, -.02, 1.3), WHT, front, .02) for q in (-1, 1)]
with thin(0): text("★★★★★", .3, (0, -.07, 2.3), GD, front)
lens = empty(); arc(0, 0, 0, .62, .62, 0, 2 * math.pi, .07, lens, BLK, 36); cyl(.08, .9, (.72, 0, -.72), R_, lens, .02, (0, -math.pi / 4, 0), 16)
C0 = q4(S[0] + D[0] * (.5 if JA else .5)); M1 = q4(S[1] + D[1] * (.5 if JA else .45)); A3 = q4(S[3] + D[3] * (.56 if JA else .62)); A5 = q4(S[4] + D[4] * (.36 if JA else .3)); M6 = q4(S[6] + D[6] * (.5 if JA else .42)); SLIP = END - .75
def confetti(t):
    for i, c in enumerate(conf): v = (t * .5 + i * .37) % 1; c.location = (-2.6 + (i * 53 % 52) / 10, -1.6 + (i % 5) * .5, 6 - 6.3 * v); c.rotation_euler = (t * 4 + i, t * 3 + i * 2, i)
def f_drop(t):
    k = cl(t / .5); hit = .5; sq = hop(t, hit, .3, .22); put(hut, (0, 0, 0)); hut.pose((-1.2, -.3, 1.0 + .9 * (t > hit)), (1.2, -.3, 1.0 + .9 * (t > hit)), 0, "calm" if t < hit else "shock", fancy=0, sx=1 + sq)
    put(badge, (0, -.75, 5.9 - 2.55 * k * k + .9 * sq), .0, 1.1, 0, .2 * (1 - k)); return (0, 0, 1.75), (0, -9.8 + .5 * ease(t, .45, .4), 2.0)
def f_real(t):
    put(hut, (0, 0, 0)); hut.pose((-1.15, -.5, 1.3), (1.15, -.5, 1.3), 0, "shock" if t < C0 + .7 else "sad", .03 * sin(t * 30) if t < C0 + .7 else .05 * sin(t * 4), fancy=0); put(badge, (.95, -.7, 2.35), 0, .75, 0, .3 + .1 * sin(t * 6)); return (0, 0, 1.6), (0, -7.8 + .3 * (t - C0), 1.9)
def f_list(t):
    put(desk, (0, -.4, 0)); put(man, (.1, .5, .22), 0, 1.12); man.pose((-.4, -.45, 1.0 + .08 * abs(sin(t * 16))), (.4, -.45, 1.0 + .08 * abs(sin(t * 16 + 1.5))), 0, "calm" if t < S[1] + 1 else "happy", lean=.12, head=.05 * sin(t * 4)); return (0, 0, 1.7), (0, -7.6, 2.0)
def f_disg(t):
    k = back(t, M1 + .35, .25); put(hut, (0, 0, 0)); hut.pose((-1.2, -.3, .9 + 1.0 * k), (1.2 - .5 * k, -.5, .9 + .1 * k), 0, "calm" if k < .5 else "spark", .05 * sin(t * 7), fancy=max(0, k)); return (0, 0, .95), (0, -8.8, 1.5)
def f_foam(t):
    u = t - S[2]; put(can, (1.35, -.2, .15 * abs(sin(t * 12))), .0, 1.15); can.pose((-.72, -.3, 1.35), (.72, -.2, 1.5), 0, "happy", -.25)
    put(dish, (-.7, .2, 0)); n = 1 + 6 * cl(u / 1.05)
    for i, (o, h) in enumerate(zip(foam, foamh)): o.location = (h[0] - .7, h[1] + .2, h[2]); o.scale = (max(.001, back(t, S[2] + .02 + .17 * i, .15)),) * 3
    k = ease(t, S[2] + 1.1, .2); cherry.location = (-.7, .2, 1.32 + 2.5 * (1 - k)); leaf.location = (-.65, .15, 1.4 + 2.5 * (1 - k))
    for i, o in enumerate(jet): v = (t * 4 + i / 9) % 1; on = u < 1.1; o.location = (.95 - 1.4 * v, -.1, 1.95 - .9 * v * v); o.scale = ((.8 + v) * on + .001,) * 3
    return (-.1, 0, 1.45), (-.1, -10.2, 3.9)
def f_pals(t):
    for i, g in enumerate(pals): put(g, ((i - 1) * 1.45, .2 + .3 * (i == 1), 0), 0, 1.05); a = .1 * abs(sin(t * 14 + i)); g.pose((-.2, -.6, 1.0 + a), (.25, -.6, 1.05 - a), 0, "happy" if (t * 2 + i) % 3 > 1 else "calm", head=.08 * sin(t * 5 + i))
    for i, s_ in enumerate(bub): c, j = i % 3, i // 3; k = back(t, S[3] + .3 + .12 * j + .35 * c, .2); s_.location = ((c - 1) * 1.45 + (j - 2) * .23, -.4, 2.85 + .3 * (c == 1)); s_.scale = (max(.001, .45 * k),) * 3; s_.rotation_euler = (0, 0, 0)
    return (0, 0, 1.65), (0, -9.2, 1.9)
def f_climb(t):
    u = (t - A3) / max(.1, S[4] - A3 - .1) * 4.4; i = min(4, int(u)); q = cl((u - i) * 1.6); a = -2.3 + 1.15 * i; hz = lambda n: .6 + .55 * n; j = min(4, i + 1)
    x = a + 1.15 * q * (j - i); z = hz(i) + (hz(j) - hz(i)) * q + .5 * sin(math.pi * q) * (j > i); put(hut, (x, -.3, z), 0, .72); hut.pose((-1.2, -.2, 1.9), (1.2, -.2, 1.9), t * 12, "spark", fancy=1); return (0, 0, 1.75), (0, -13.4, 2.6)
def f_ring(t):
    u = t - S[4]
    for i, p in enumerate(phones):
        k = back(t, S[4] + (-.3 if i == 0 else .25 + .09 * i), .2); x, y, z = ((0, -1.1, 0), (-1.55, 0, 0), (1.55, 0, 0), (0, .6, 1.25), (-1.5, .9, 1.4), (1.5, .9, 1.4), (-.8, 1.2, 2.6), (.8, 1.2, 2.6), (-2.2, 1.4, 2.7), (2.2, 1.4, 2.7), (0, 1.5, 3.7), (-1.5, 1.6, 3.9))[i]
        put(p, (x + .05 * sin(t * 60 + i), y, z + .06 * abs(sin(t * 45 + i))), 0, max(.001, k) * (1.25 if i == 0 else 1.05), 0, .1 * sin(t * 55 + i)); p.pose(face=("shock", "angry", "shock")[i % 3])
    return (0, 0, 1.95), (0, -10.2, 2.4)
def f_top(t):
    u = t - A5; put(pod, (0, 0, 0)); k = ease(t, A5, .3); put(hut, (0, -.1, .9 + 4 * (1 - k) + .2 * abs(sin(t * 6.28)) * (k >= 1)), 0, 1.0); hut.pose((-1.25, -.2, 2.1), (1.25, -.2, 2.1), 0, "spark", .06 * sin(t * 6.28), fancy=1, sx=1 + hop(t, A5 + .3, .25, .2)); put(badge, (0, -1.0, 1.0 + .95), 0, .001); confetti(t); return (0, 0, 2.3), (0, -10.4 + .4 * u, 2.6)
def f_empty(t):
    put(dish, (0, 0, 0), 0, 1.15); put(fork, (-1.75, 0, .1), 0, 1, 1.4); put(knife, (1.75, 0, .1), 0, 1, 1.4); a = t * 5; fly.location = (.9 * math.cos(a), .5 * sin(a), .8 + .25 * sin(a * 2.3)); return (0, 0, .3), (0, -7.0 + .3 * (t - S[5]), 5.8)
def f_front(t):
    u = t - S[6]; a = S[6] + D[6] * .22; k = cl((t - a) / .45); put(hut, (0, .6, 0), 0, .95); hut.pose((-1.0, -.4, 1.1), (1.0, -.4, 1.1), 0, "sad" if t < a + .9 else "shock", .03 * sin(t * 28), fancy=0); put(front, (0, -.75, 0), 0, 1.15, 1.5 * k * k + 0); return (0, 0, 1.6), (0, -9.0, 2.2)
def f_look(t):
    s = ease(t, SLIP, .4); put(hut, (.75, .7, 0), 0, 1.0); hut.pose((-1.1, -.3, 1.3), (1.1, -.3, 1.3), 0, "shock" if t > SLIP + .3 else "sad" if t < M6 + 1.2 else "calm", .03 * sin(t * 6), fancy=0); put(man, (-1.25, -.5, 0), .5, 1.1); man.pose((-.6, -.1, .8), (.75, -.6, 1.35), 0, "calm", lean=.1, head=.06 * sin(t * 4)); put(lens, (-.1 + .1 * sin(t * 3), -1.3, 1.75), 0, .9); put(badge, (.75, -.35, 8.4 - 5.35 * s), 0, 1.15); return (0, 0, 1.65), (0, -9.0 + .3 * cl(t - M6), 2.0)
foamh = [tuple(o.location) for o in foam]; YD = [gnd, fence, bush]; FU = (1080, 1920)
run({"drop": dict(t=(0, C0), wh=FU, use=[hut, badge], f=f_drop), "real": dict(t=(C0, S[1]), wh=FU, use=YD + [hut, badge], f=f_real),
    "list": dict(t=(S[1], S[2]), wh=FU, use=[desk, man], f=f_list), "disg": dict(t=(M1, S[2]), wh=(1080, 1060), use=YD + [hut], f=f_disg),
    "foam": dict(t=(S[2], S[3]), wh=FU, use=[can, dish, cherry, leaf] + foam + jet, f=f_foam),
    "pals": dict(t=(S[3], S[4]), wh=FU, use=pals + bub, f=f_pals), "climb": dict(t=(A3, S[4]), wh=(1080, 1120), use=steps + [hut], f=f_climb),
    "ring": dict(t=(S[4], A5), wh=FU, use=phones, f=f_ring), "top": dict(t=(A5, S[5]), wh=FU, use=[pod, hut] + conf, f=f_top), "empty": dict(t=(S[5], S[6]), wh=FU, use=[dish, fork, knife, fly], f=f_empty),
    "front": dict(t=(S[6], M6), wh=FU, use=[hut, front], f=f_front), "look": dict(t=(M6, END), wh=FU, use=[hut, man, lens, badge], f=f_look)})
