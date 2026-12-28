import os, sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "common"))
from cast2 import *
GD, GDD = ink("FFD21F", "E89A00"), flat("B87400"); SEA = ink("B9B5C2", "8E8A99"); sin, cos = math.sin, math.cos
class Isle:
    """顔つきの島。海面が z=0。bling=お金持ちの飾り、holes=掘られた穴(0〜1)"""
    def __init__(s, palms=True):
        s.r = empty(); s.b = empty((0, 0, 0), s.r); ball(1.5, (0, .2, .15), G1, s.b, (1, .8, 1.05), 40); cyl(1.85, .22, (0, .2, .02), WHT, s.b, .06, v=48)
        s.p = empty((0, .3, 1.55), s.b)
        for x, a, h in ((-.45, .25, .85), (.42, -.3, 1.05)):
            line([(x - a * (i / 5) ** 2 * 1.3, 0, h * i / 5) for i in range(6)], .06, G3, s.p); q = (x - a * 1.3, 0, h)
            for th in (0, .75, 1.6, 2.4, 3.14):
                o = prism([(0, .07), (.35, .16), (.68, -.12), (.35, .02), (0, -.07)], .1, q, G3, s.p, .01); o.rotation_euler = (0, -th * .75 + (.2 if th < 1.6 else 0), 0) if th < 1.7 else (0, 0, 0)
                if th > 1.7: o.rotation_euler = (0, (3.14 - th) * .75, math.pi)
        s.f = Mug(s.b, -1.03, .72, 1.75); s.a = [Limb(s.r, .065, BLK, WHT, .15) for _ in (0, 1)]
        s.x = empty((0, 0, 0), s.b)
        for q in (-1, 1): prism([(-.27, .14), (.27, .14), (.22, -.14), (0, -.2), (-.22, -.14)], .06, (q * .34, -1.22, .76), BLK, s.x, .02)
        with thin(0): [prism([(-.18, .08), (-.08, .08), (-.14, -.08), (-.2, -.08)], .02, (q * .34, -1.26, .76), WHT, s.x, 0) for q in (-1, 1)]
        box((.2, .05, .06), (0, -1.22, .84), BLK, s.x, 0); [ball(.085, (.95 * cos(math.pi * (1 + i / 12)), -1.1 - .1 * sin(math.pi * i / 12), .5 + .42 * sin(math.pi * (1 + i / 12))), GD, s.x, seg=12) for i in range(13)]; cyl(.2, .08, (0, -1.27, -.02), GD, s.x, .02, (math.pi / 2, 0, 0), 24)
        s.h = [ball(1, (0, 0, 0), BLK, s.b, seg=18) for _ in range(9)]; s.hp = [(-.85, -.72, .95, .24), (.8, -.78, 1.0, .22), (-.5, -.6, 1.33, .2), (.42, -.62, 1.36, .24), (-1.05, -.7, .42, .2), (1.08, -.68, .45, .22), (0, -.55, 1.48, .2), (-.72, -.98, .25, .17), (.7, -1.0, .22, .17)]
        s.pose()
    def pose(s, L=(-1.9, -.4, .5), R=(1.9, -.4, .5), face="calm", tilt=0, dz=0, bling=0., holes=0., sx=1, palm=1.):
        s.f.set(face); s.b.location[2] = dz; s.b.rotation_euler = (0, tilt, 0); s.b.scale = (sx, 1, 2 - sx); s.x.scale = (max(.001, bling),) * 3; s.x.location = (0, -1.2 * (1 - bling), 2.5 * (1 - bling)); s.p.scale = (max(.001, palm),) * 3
        for i, (o, p) in enumerate(zip(s.h, s.hp)): k = cl(holes * 9 - i); o.location = p[:3]; o.scale = (max(.001, p[3] * k), max(.001, .12 * k), max(.001, p[3] * .8 * k))
        for q, l, h in zip((-1, 1), s.a, (L, R)): l.set((q * 1.3, -.2, .75 + dz), h)
class Bird:
    def __init__(s):
        s.r = empty(); s.b = empty((0, 0, 0), s.r); ball(.34, (0, 0, 0), WHT, s.b, (1, 1.25, .95), 24); prism([(-.1, .06), (.1, .06), (0, -.1)], .3, (0, -.52, -.02), GD, s.b, .02); prism([(-.16, 0), (.16, 0), (.1, .3), (-.1, .3)], .08, (0, .5, .02), G3, s.b, .01)
        s.f = Mug(s.b, -.42, .12, .8); [show(o, True) for o in ()]; s.w = [empty((q * .28, 0, .08), s.b) for q in (-1, 1)]
        for q, w in zip((-1, 1), s.w): prism([(0, .1), (q * .45, .2), (q * .85, .02), (q * .5, -.1), (0, -.1)][::q], .12, (0, 0, 0), G2, w, .02)
    def pose(s, t, face="calm", sp=16): a = .7 * sin(t * sp); s.f.set(face); s.w[0].rotation_euler = (0, a, 0); s.w[1].rotation_euler = (0, -a, 0); s.b.location[2] = -.08 * sin(t * sp)
def poop(k=1, m=WHT):
    g = empty(); [ball(r * k, (x * k, 0, z * k), m, g, (1, 1, .72), 20) for r, x, z in ((.3, 0, .16), (.22, .02, .38), (.13, -.02, .55))]; cyl(.05 * k, .16 * k, (.02 * k, 0, .68 * k), m, g, 0, (0, .3, 0), 10); return g
isle = Isle(); birds = [Bird() for _ in range(6)]; plop = [poop(.8) for _ in range(7)]; heap = [poop(1.15, (WHT, G1)[i % 2]) for i in range(15)]
sea = empty(); box((90, 70, .1), (0, 10, -.05), SEA, sea, 0)
with thin(0): waves = [group(line([(x + .13 * i, y, .02 + .05 * sin(i * 1.57)) for i in range(9)], .025, flat("FFFFFF"), None)) for x, y in ((-2.8, -1.8), (1.4, -2.0), (-1.0, -2.8), (2.4, -.8), (-3.4, -.4), (.8, -3.4))]
sun = group(cyl(.8, .1, (0, 0, 0), GD, None, .02, (math.pi / 2, 0, 0), 40), *[prism([(-.14, 1.0), (.14, 1.0), (0, 1.35)], .08, (0, 0, 0), GD, None, .01) for _ in range(10)])
for i, o in enumerate(list(sun.children)[1:]): o.rotation_euler[1] = i * math.pi / 5
coins = [disc(GD, GDD, .34) for _ in range(46)]
gnd = box((90, 70, .1), (0, 10, -.05), WHT, None, 0)
sack = Prop(-.5, .05, 1.1, lambda b: (ball(.72, (0, 0, 0), GD, b, (1, .7, 1.05), 28), cyl(.3, .3, (0, 0, .78), GD, b, .04, v=24), cyl(.34, .1, (0, 0, .68), BLK, b, .02, v=24)), h=.8, arms=.72, legs=.0)
with thin(0): text("肥料" if JA else "FERTILIZER", .26 if JA else .16, (0, -.56, .38), BLK, sack.b)
def sprout(m):
    g = empty(); line([(.0, 0, 0), (.03, 0, .3), (0, 0, .62)], .05, m, g); prism([(0, 0), (.22, .2), (.5, .16), (.3, -.02)], .08, (0, 0, .55), m, g, .02); prism([(0, 0), (-.3, -.02), (-.5, .16), (-.22, .2)], .08, (0, 0, .55), m, g, .02); return g
sprs = [sprout(G2) for _ in range(3)]
# ショベルカー
ex = empty(); box((1.3, .9, .6), (0, 0, .75), GD, ex, .05); box((.6, .8, .7), (.25, 0, 1.35), WHT, ex, .04); cyl(.26, .95, (-.45, 0, .27), BLK, ex, .03, (math.pi / 2, 0, 0), 20); cyl(.26, .95, (.45, 0, .27), BLK, ex, .03, (math.pi / 2, 0, 0), 20); box((.95, .93, .5), (0, 0, .27), BLK, ex, .05); exf = Mug(ex, -.48, .82, .75)
arm = [Limb(ex, .1, GD) for _ in (0, 1)]; buck = prism([(-.32, .2), (.28, .24), (.22, -.22), (-.1, -.3), (-.38, -.12)], .5, (0, 0, 0), G3, ex, .03)
rock = [ball(.14, (0, 0, 0), (G1, GD, WHT)[i % 3], None, seg=8) for i in range(12)]
# 貯金箱
PK = ink("E3E1E8", "8E8A99")
def _pig(b):
    ball(1.0, (0, .3, 0), PK, b, (1.1, 1, .92), 36); cyl(.3, .22, (0, -.74, -.12), WHT, b, .05, (math.pi / 2, 0, 0), 28); [prism([(-.16, 0), (.16, 0), (q * .1, .34)], .12, (q * .6, -.05, .72), PK, b, .02) for q in (-1, 1)]; [cyl(.2, .4, (q * .5, y, -.95), PK, b, .03, v=18) for q in (-1, 1) for y in (-.1, .8)]
pig = Prop(-.74, .22, 1.7, _pig, h=1.15, arms=0, legs=0); mouth_down(pig.f, .0, -.17)
with thin(0): [ball(.055, (q * .1, -.87, -.12), BLK, pig.b, (1, .4, 1.3), 10) for q in (-1, 1)]; box((.5, .3, .03), (0, .3, .93), BLK, pig.b, 0)
crack = group(*[line(p, .03, BLK, None) for p in ([(-.75, -.58, .55), (-.55, -.68, .3), (-.72, -.64, .1), (-.5, -.72, -.2)], [(.7, -.6, .6), (.58, -.68, .35), (.75, -.62, .15)])]); crack.parent = pig.b
fcoin = [disc(GD, GDD, .3) for _ in range(12)]; fw = []
for c in fcoin:
    w = [empty((q * .28, .02, .05), c) for q in (-1, 1)]; fw.append(w)
    for q, e in zip((-1, 1), w): prism([(0, .06), (q * .3, .26), (q * .5, .1), (q * .32, -.05), (0, -.08)][::q], .05, (0, 0, 0), WHT, e, .01)
last = Coin(GD, GDD, "$")
tree = empty(); line([(0, 0, 0), (.06, 0, .5), (-.03, 0, 1.0), (.02, 0, 1.5)], .1, G3, tree); [ball(r, (x, .05, z), G2, tree, (1, .8, .85), 24) for x, z, r in ((0, 1.9, .62), (-.55, 1.6, .45), (.55, 1.62, .47))]
fruit = [disc(GD, GDD, .19) for _ in range(6)]
for f, (x, z) in zip(fruit, ((-.7, 1.55), (-.25, 1.95), (.3, 2.1), (.65, 1.6), (.12, 1.55), (-.35, 1.4))): f.parent = tree; f.location = (x, -.55, z)
C0 = q4(S[0] + D[0] * (.45 if JA else .5)); M1 = q4(S[1] + D[1] * (.3 if JA else .38)); A3 = q4(S[2] + D[2] * (.4 if JA else .42)); A4 = q4(S[3] + D[3] * (.45 if JA else .52)); M6 = q4(S[6] + D[6] * .45); SLIP = END - .75
def ocean(t): sea.location[2] = .02 * sin(t * 2); [setattr(w, "location", (.25 * sin(t * 1.6 + i), 0, .03 * sin(t * 3 + i))) for i, w in enumerate(waves)]
def f_plop(t):
    ocean(t); k = cl((t - .1) / .5); hit = .6; sq = hop(t, hit, .3, .12); put(isle, (0, 0, 0)); isle.pose((-1.9, -.4, .9 + .8 * (t > hit)), (1.9, -.4, .9 + .8 * (t > hit)), "calm" if t < hit else "shock", sx=1 + sq)
    put(birds[0], (-.9 + 1.2 * t, -.3, 3.75), .5, 1.1); birds[0].pose(t, "happy"); put(plop[0], (0, -.45, (3.4 - 1.75 * k * k) - sq), 0, 1.35); return (0, 0, 1.4), (0, -9.8 + .4 * ease(t, .55, .4), 2.3)
def f_rich(t):
    ocean(t); u = t - C0; b = back(t, C0 + .15, .25); put(isle, (0, 0, 0)); isle.pose((-1.9, -.5, 1.8 + .2 * sin(t * 12)), (1.9, -.5, 1.8 - .2 * sin(t * 12)), "happy", .04 * sin(t * 6.28), bling=max(0, b))
    for i, c in enumerate(coins[:26]): v = (u * 1.1 + i * .37) % 1.0; put(c, (-2.4 + (i * 53 % 48) / 10, -.9 - .1 * (i % 5) + 1.6 * (i % 2), 6.4 - 6.6 * v), t * 6 + i, 1)
    return (0, 0, 1.35), (0, -9.4 + .3 * u, 2.2)
def f_intro(t):
    ocean(t); put(isle, (0, 0, 0)); isle.pose((-1.95, -.4, .6), (1.8, -.5, 1.7 + .2 * sin(t * 12)), "happy", .03 * sin(t * 4)); put(sun, (1.6, 6, 5.2), 0, 1.1, 0, t * .6)
    for i, b in enumerate(birds[:3]): put(b, (-1.9 + 1.5 * i + .3 * sin(t + i), .8, 3.7 + .3 * sin(t * 2 + i)), .3, .75); b.pose(t + i, "happy", 12)
    return (0, 0, 1.5), (0, -9.8, 2.6)
def f_heap(t):
    u = t - M1; d = max(.6, S[2] - M1); n = 0; tr = M1 + d * .62
    for i, h in enumerate(heap): r = 0 if i < 5 else 1 if i < 9 else 2 if i < 12 else 3; j = i - (0, 5, 9, 12)[r]; w = (5, 4, 3, 2)[r]; a = M1 + .06 + i * d * .5 / 15; k = ease(t, a, .16); put(h, (((j - (w - 1) / 2) * .62 if i < 14 else 0), .15 * (j % 2), r * .42 + 3 * (1 - k)), 0, max(.001, (k > 0) * (1 if t < tr else 1 - ease(t, tr, .15))))
    b = back(t, tr, .25); put(sack, (0, -.2, 0), 0, max(.001, b) * 1.25); sack.pose((-1.0, -.3, 1.4), (1.0, -.3, 1.4), 0, "spark", .06 * sin(t * 6), .05 * abs(sin(t * 6.28)))
    for i, s_ in enumerate(sprs): put(s_, ((-1.75, 1.75, 2.35)[i], (-.1, -.1, .6)[i], 0), 0, max(.001, 1.5 * back(t, tr + .25 + .12 * i, .25)))
    for i, q in enumerate(birds[:2]): put(q, (-1.5 + 3 * i, .5, 2.75), .3 - .6 * i, .8); q.pose(t + i, "happy", 13)
    return (0, 0, .75), (0, -9.4, 1.6)
def f_dig(t):
    ocean(t); u = t - S[2]; ph = (u * 2) % 1; k = sin(math.pi * ph); put(isle, (.75, 0, 0), 0, 1); isle.pose((-1.75, -.4, .4), (1.75, -.5, 1.7), "happy" if t < 1e9 else "calm", .03 * sin(t * 12), holes=.12 * int(u * 2), sx=1 + .05 * k)
    put(ex, (-1.4, -1.6, .02), .25, 1.05); exf.set("angry"); e = (.75, .0, 2.0 + .25 * k); g = (1.35 + .25 * k, .05, 1.35 - .5 * k); arm[0].set((.35, 0, 1.1), e); arm[1].set(e, g); buck.location = g; buck.rotation_euler = (0, .6 * k, 0)
    for i, c in enumerate(coins[:14]): v = (u * 1.5 + i / 14) % 1; a = 1.0 + 1.3 * ((i * 37 % 14) / 14); put(c, (.3 + 3.8 * v * cos(a), -1.7, 1.4 + 4.4 * v * sin(a) - 3.4 * v * v), t * 8 + i, .8)
    return (0, 0, 1.4), (0, -11.2, 2.5)
def f_wealth(t):
    u = t - A3
    for i, c in enumerate(coins):
        r = 0 if i < 11 else 1 if i < 20 else 2 if i < 27 else 3 if i < 32 else 4; st = (0, 11, 20, 27, 32)[r]; w = (11, 9, 7, 5, 14)[r]; j = i - st
        if r < 4: k = ease(t, A3 + .012 * i, .15); put(c, ((j - (w - 1) / 2) * .5, .1 * (j % 2) - .1 * r, .3 + .36 * r + 5 * (1 - k)), .2 * sin(i * 2.1), 1)
        else: v = (u * .9 + j / 14) % 1; put(c, (-2.4 + (j * 53 % 48) / 10, -.8, 5.4 - 6 * v), t * 6 + j, .85)
    put(isle, (0, .5, 1.35), 0, .78); isle.pose((-1.9, -.5, 2.0 + .1 * sin(t * 12)), (1.9, -.5, 2.0 - .1 * sin(t * 12)), "happy", .05 * sin(t * 6.28), .1 * abs(sin(t * 6.28)), bling=1); return (0, 0, 1.55), (0, -10.6, 2.4)
def f_shrink(t):
    ocean(t); u = cl((t - S[3]) / max(.1, S[4] - S[3])); n = int((t - S[3]) * 2); ph = ((t - S[3]) * 2) % 1; k = (1 - ph) ** 3; put(isle, (0, 0, 0), 0, 1.05 - .035 * n); isle.pose((-1.75, -.6, .9 - .3 * u), (1.75, -.6, .9 - .3 * u), "calm" if t < S[3] + .5 else "shock" if t < A4 else "sad", .05 * sin(t * 28) * k, holes=.1 + .13 * n, bling=1 if t < S[3] + 1 else 0, palm=1 if t < A4 else 0)
    for i, q in enumerate(rock): a = i * 2.4 + n; q.location = (.3 * cos(a) + 2.4 * ph * cos(a), -1.2, 1.4 + 2.6 * ph * (.4 + .6 * abs(sin(a))) - 3 * ph * ph); q.scale = (1.5 * sin(math.pi * ph) + .001,) * 3
    return (0, 0, 1.25), (0, -9.8 + .4 * u, 2.2)
def f_pig(t):
    u = t - S[4]; put(pig, (0, 0, 0), .0, 1.1 - .12 * cl(u / 2.5)); pig.pose(face="shock" if u < 1.5 else "sad", tilt=.05 * sin(t * 24) * (u < 1.5), dz=.05 * abs(sin(t * 12)) * (u < 1.5)); crack.scale = (max(.001, back(t, S[4] + .8, .2)),) * 3
    for i, (c, w) in enumerate(zip(fcoin, fw)): v = (u - .12 - .16 * i) / 1.3; a = (i * 1.9) % 3.14; on = 0 < v < 1.3; put(c, (2.7 * v * cos(a), -.2 - .5 * v, 2.2 + 3.6 * v * (.55 + .45 * sin(a))), 0, .001 if not on else 1.05, 0, .3 * sin(t * 8 + i)); f = .8 * sin(t * 26 + i); w[0].rotation_euler = (0, f, 0); w[1].rotation_euler = (0, -f, 0)
    return (0, 0, 1.55), (0, -10.0 + .3 * u, 2.0)
def f_bare(t):
    ocean(t); u = t - S[5]; put(isle, (0, 0, 0), 0, .86); isle.pose((-1.6, -.9, .3), (1.6, -.9, .3), "sad", .02 * sin(t * 3), holes=1, palm=0); put(birds[0], (2.6 - 2.6 * u, -.2, 3.6 + .2 * sin(t * 3)), -.9, .8); birds[0].pose(t, "sad", 9); return (0, 0, 1.15), (0, -10.0 + .5 * u, 2.1)
def f_last(t):
    ocean(t); u = t - S[6]; put(isle, (0, 0, 0), 0, .95); isle.pose((-.75, -1.7, .75), (.75, -1.7, .75), "calm" if u < .9 else "spark", .04 * sin(t * 4), holes=.55, palm=0); put(last, (0, -1.9, .1 + .12 * abs(sin(t * 5))), 0, .85); last.pose((-1.0, -.1, 1.1), (1.0, -.1, 1.1), 0, "calm" if u < .9 else "happy"); return (0, 0, 1.3), (0, -9.4 + .4 * u, 2.2)
def f_grow(t):
    ocean(t); k = back(t, M6 + .1, .4); hit = SLIP + .38; f = ease(t, SLIP, .38); put(isle, (0, 0, 0), 0, 1.0); isle.pose((-1.9, -.4, 1.6 + .2 * sin(t * 10)), (1.9, -.4, 1.6 - .2 * sin(t * 10)), "happy" if t < hit else "shock", .04 * sin(t * 6.28) * (t < hit), holes=.35 * (1 - ease(t, M6, .8)), palm=0, sx=1 + hop(t, hit, .25, .1)); put(tree, (.35, .25, 1.55), 0, max(.001, k) * 1.15, 0, .05 * sin(t * 5))
    put(birds[0], (-2.6 + 1.7 * ease(t, SLIP - .5, .6), -.6, 3.7), .5, 1.0); birds[0].pose(t, "happy"); put(plop[0], (-.55, -.75, 3.4 - 2.0 * f * f), 0, max(.001, 1.2 * (f > 0))); return (0, 0, 1.45), (0, -10.4 + .3 * cl(t - M6), 2.2)
OC = [sea] + waves; FU = (1080, 1920)
run({"plop": dict(t=(0, C0), wh=FU, use=OC + [isle, birds[0], plop[0]], f=f_plop), "rich": dict(t=(C0, S[1]), wh=FU, use=OC + [isle] + coins[:26], f=f_rich),
    "intro": dict(t=(S[1], S[2]), wh=FU, use=OC + [isle, sun] + birds[:3], f=f_intro), "heap": dict(t=(M1, S[2]), wh=(1080, 1060), use=[gnd, sack] + heap + sprs + birds[:2], f=f_heap),
    "dig": dict(t=(S[2], S[3]), wh=FU, use=OC + [isle, ex] + coins[:14], f=f_dig), "wealth": dict(t=(A3, S[3]), wh=(1080, 1120), use=[gnd, isle] + coins, f=f_wealth),
    "shrink": dict(t=(S[3], S[4]), wh=FU, use=OC + [isle] + rock, f=f_shrink), "pig": dict(t=(S[4], S[5]), wh=FU, use=[gnd, pig] + fcoin, f=f_pig), "bare": dict(t=(S[5], S[6]), wh=FU, use=OC + [isle, birds[0]], f=f_bare),
    "last": dict(t=(S[6], M6), wh=FU, use=OC + [isle, last], f=f_last), "grow": dict(t=(M6, END), wh=FU, use=OC + [isle, tree, birds[0], plop[0]], f=f_grow)})
