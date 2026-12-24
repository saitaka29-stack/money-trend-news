"""1円玉の赤字ミステリー（映画風）。取調室 → 街を巡る → 大群 → レジ → 分解図 → 文字に集まる → 無罪"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../common"))
from cine import *

BLUE, RED, GOLD, CY = neon("3E7BFF", 5), neon("FF2E3E", 5), neon("FFC04A", 4), neon("8FC2FF", 4)
rng = np.random.default_rng(3)

# ---------- A 取調室 ----------
with stage("A"):
    floor(z=-1.9, rough=.8, spec=.05)
    box((5.4, 2.6, .16), (0, 0, -.08), mat("15171F", .18, coat=.6), bevel=.05)
    loop([(-2.7, -1.31, 0), (2.7, -1.31, 0), (2.7, 1.31, 0), (-2.7, 1.31, 0)], .012, neon("5C6FA8", 1.5))
    for x in (-2.4, 2.4): box((.12, .12, 1.8), (x, -1, -1), STEEL)
    LAMP = empty((0, 0, 8.5)); line([(0, 0, 0), (0, 0, -3.1)], .02, STEEL, LAMP)
    bpy.ops.mesh.primitive_cone_add(radius1=.75, radius2=.16, depth=.6, location=(0, 0, -3.3), vertices=48); fin(bpy.context.object, mat("1B3A34", .3, coat=.6), LAMP)
    ball(.2, (0, 0, -3.62), neon("FFE9B8", 12), LAMP)
    KEY = spot((0, 0, 4.7), (0, 0, 0), 900, (1, .86, .62), 62, .6)
    ONE, OF = coin(); OB = brows(ONE, -.2, .2, 1.1)
    TEC, TF = coin("500", 1.5, "E8B44A", "FFE09A"); HAT = fedora(TEC, 1.38, 1.15); TB = brows(TEC, -.3, .24, 1.6)
    COST = [empty() for _ in range(3)]
    for g in COST: cyl(.62, .2, (0, 0, 0), mat("B9C1CE", .3, metal=.6), g, .03); ring(.62, .02, (0, 0, .1), RED, g); ring(.62, .02, (0, 0, -.1), RED, g)
    FILL = light((-2.5, -8, 5), (0, 0, 1), 2, 330, (1, .87, .7)); RIM = light((3.8, 4, 3.4), (0, 0, 1), .5, 420, (.45, .62, 1), 4)
    RIM2 = light((-3.8, 4, 3.4), (0, 0, 1), .5, 420, (.45, .62, 1), 4)
    CONF = Swarm(lambda: box((.09, .02, .14), (0, 0, 0), neon("FFD25E", 1.6), bevel=0), 170); CD = rng.uniform(-1, 1, (170, 3))

# ---------- B 街 ----------
def shop(x, y, col, name):
    g = empty((x, y, 0)); box((2.2, 1.6, 2.0), (0, 0, 1.0), DARK, g); edges((2.24, 1.64, 2.0), (0, 0, 1.0), col, .025, g)
    box((1.5, .06, .9), (0, -.82, .75), neon("E8B870", .8), g); box((1.9, .1, .42), (0, -.86, 1.62), BLACK, g); text(name, .36, (0, -.93, 1.62), neon("FFFFFF", 1), g)
    return g
with stage("B"):
    floor(rough=.12); SH1 = shop(-1.5, 0, BLUE, "お店"); SH2 = shop(-1.35, 7.4, neon("FF5FA8", 5), "別のお店")
    P1, P1B, P1F = person("3A86FF"); P1.location = (1.35, 3.6, 0)
    BC, BF = coin(); BC.scale = (.42,) * 3
    HOPS = [Vector((-1.5, -1.5, .62)), Vector((.5, 2.4, .85)), Vector((-1.0, 5.9, .9))]
    TRAIL = [ball(.034, FAR, CY, seg=8) for _ in range(44)]
    for i in range(26):
        x = rng.choice((-1, 1)) * rng.uniform(4, 11); h = rng.uniform(1.5, 7); y = rng.uniform(4, 34)
        edges((1.6, 1.6, h), (x, y, h / 2), neon(["28407F", "3B2A6B", "1E5A6E"][i % 3], 2), .02)
    for o in (light((-4, -5, 7), (0, 2, 0), 4, 420, (.7, .8, 1)), light((4, 3, 6), (0, 4, 0), 3, 300, (1, .8, .6))): o.visible_glossy = False

# ---------- C 何度も：大群 ----------
def tiny():
    a = cyl(.4, .1, (0, 0, 0), mat("6F7C94", .3, metal=.4, coat=.3), None, .02, (math.pi / 2, 0, 0), 20); b = ring(.4, .022, (0, -.05, 0), neon("6FA4FF", 1.5), None, (math.pi / 2, 0, 0))
    return join([a, b])
def tiny2(): o = tiny(); o.scale = (.105,) * 3; return o
with stage("C"):
    SW = Swarm(tiny, 1800); gx, gz = np.meshgrid(np.arange(-15, 16), np.arange(-28, 29)); G0 = np.stack([gx.ravel(), 0 * gx.ravel(), gz.ravel()], 1).astype(float)
    RK = np.maximum(np.abs(G0[:, 0]), np.abs(G0[:, 2]) * .55); ORD = np.argsort(RK, kind="stable"); G0 = G0[ORD]; RK = RK[ORD]
    light((-5, -8, 6), (0, 0, 0), 3, 170, (.8, .88, 1)); C1, C1F = coin(); C1.scale = (.42,) * 3

# ---------- D レジ ----------
with stage("D"):
    floor(z=-1.4, rough=.8, spec=.05); box((7, 2.6, .2), (0, 0, -.1), mat("12141C", .2, coat=.5)); line([(-3.5, -1.31, 0), (3.5, -1.31, 0)], .015, BLUE)
    box((2.9, .2, 1.05), (0, .9, 3.62), mat("05060A", 1), bevel=.06); edges((2.94, .24, 1.08), (0, .9, 3.62), BLUE, .02); line([(0, 1, 0), (0, 1, 3.1)], .06, STEEL)
    text("おつり 2円", .5, (0, .77, 3.62), neon("FFFFFF", 1))
    KP, KB, KF = person("2EC4B6"); KP.location = (0, .75, -.35); KP.scale = (1.35,) * 3
    line([(0, 1, 0), (0, 1, 1)], .01, BLACK)
    TRAY = empty((0, -.75, .06)); box((2.7, 1.0, .08), (0, 0, 0), mat("0E1A3A", .3, coat=.5), TRAY, .04); loop([(-1.35, -.5, .05), (1.35, -.5, .05), (1.35, .5, .05), (-1.35, .5, .05)], .015, CY, TRAY)
    TC = [coin() for _ in range(2)]; HOLE = [ring(.52, .025, (q * .62, -.75, .66), RED, None, (math.pi / 2, 0, 0)) for q in (-1, 1)]
    light((-3, -6, 5), (0, 0, 1), 3, 330, (.85, .9, 1)); light((3.4, 3.5, 4), (0, 0, 1), .6, 420, (.4, .6, 1), 4); light((-3.4, 3.5, 4), (0, 0, 1), .6, 420, (.4, .6, 1), 4)

# ---------- E 分解図 ----------
with stage("E"):
    LAY = []; ROT = empty()
    for i, m in enumerate((RED, BLUE, BLUE, BLUE)):
        g = empty(parent=ROT); cyl(1.5, .12, (0, 0, 0), mat("141A2C", .22, coat=.6), g, .03, v=72); ring(1.5, .025, (0, 0, .06), m, g); ring(1.5, .025, (0, 0, -.06), m, g); LAY.append(g)
    text("3円", .95, (0, 0, .08), neon("FF8080", 1.2), LAY[0], (0, 0, 0))
    for q in (-1, 1): cyl(.4, .1, (q * .55, -.2, .14), mat("D5DCE6", .3, metal=.5), LAY[1]); ring(.4, .02, (q * .55, -.2, .2), CY, LAY[1])
    for q in (-1, 0, 1): box((.55, .5, .45), (q * .75, 0, .3), DARK, LAY[2]); edges((.57, .52, .46), (q * .75, 0, .3), CY, .015, LAY[2])
    ORB = empty(parent=LAY[3])
    for i in range(12): a = i * math.pi / 6; ball(.1, (1.05 * math.cos(a), 1.05 * math.sin(a), .22), neon("BFE0FF", 5), ORB, seg=12)
    POST = [cyl(.018, 1, FAR, neon("7FB0FF", 3), ROT, 0, v=8) for _ in range(4)]
    light((-4, -5, 7), (0, 0, 0), 3, 420, (.8, .88, 1)); light((4, 4, 3), (0, 0, 0), .6, 420, (.4, .6, 1), 4)

# ---------- F 文字に集まる ----------
with stage("F"):
    N2 = 2400; FS = Swarm(tiny2, N2); FP = glyph("回数", N2, 3.9); d_ = rng.normal(size=(len(FP), 3)); d_ /= np.linalg.norm(d_, axis=1)[:, None]
    FQ = d_ * rng.uniform(4, 13, (len(FP), 1)) + np.array([0, -4, 0]); FD = rng.uniform(0, .3, len(FP)); light((-3, -8, 5), (0, 0, 0), 5, 1100, (.85, .9, 1))

# ---------- 時間 ----------
T1 = S[0] + 2.0                                   # 約3円
T2 = S[1] + 2.15                                  # 赤字
LEAP = S[2] + 2.35
B0, B1, C0, D0 = S[3] - .25, S[3] + 1.6, S[3] + 2.85, S[4] - .12
GONE = S[4] + .75
E0, F0, G0T = S[5] - .15, S[6] - .15, S[6] + 2.35
WIN = S[6] + 4.08
json.dump(dict(cost=T1, red=T2, leap=LEAP, b0=B0, b1=B1, c0=C0, d0=D0, gone=GONE, e0=E0, f0=F0, g0=G0T, win=WIN), open(f"{W}/events.json", "w"))

def lens(foc=None, f=2.0): cd.dof.use_dof = foc is not None; cd.dof.focus_distance = foc or 10; cd.dof.aperture_fstop = f
def bez(a, b, e, h): return a.lerp(b, e) + Vector((0, 0, 4 * h * e * (1 - e)))

def room(t):
    use("A"); sw = .16 * math.sin(t * 1.5); LAMP.rotation_euler = (0, sw, 0); lx = -3.6 * math.sin(sw); aim(KEY, (lx, -.2, 4.7), (lx * .2, 0, .4))
    warm, blue = 1., 0.
    ONE.location = (0, 0, 1.02); ONE.scale = (1, 1, 1); ONE.rotation_euler = (0, 0, .12 * math.sin(t * 1.1)); sad = False
    TEC.location = FAR; HAT.location.z = 1.38; HAT.rotation_euler = (.12, 0, 0); CONF.set(np.zeros((0, 3)))
    for g in COST: g.location = FAR
    for b in OB: b.rotation_euler = (0, 0, 0)
    KEY.data.color = (1, .86, .62); FILL.data.energy = 330; FILL.data.color = (1, .87, .7); KEY.data.energy = 900 * (1 if t > .3 or int(t * 24) % 5 != 3 else .5); RIM.data.color = RIM2.data.color = (.45, .62, 1)
    if t < S[1] - .15:                                     # 尋問
        u = t / 4.7; look((0, 0, .95), (.9 - .9 * u, -10.2 + 2.4 * ease(t, 0, 4.6), 1.35)); lens(9 - 2 * u, 1.6)
        for i, g in enumerate(COST):
            k = cl((t - T1 - i * .16) / .2); g.location = ((-1.2, -.5, .1 + i * .21 + 4 * (1 - k * k)) if k > 0 else FAR)
        ONE.location.x = .72 * ease(t, T1 - .1, .5); sad = t > T1 + .3
    elif t < S[2] - .1:                                    # 刑事が迫る
        e = ease(t, S[1] - .1, .7); r = ease(t, T2, .12); look((-.1, 0, 1.35), (-1.2 + .5 * (t - S[1]) / 3.6, -12.6 + .9 * ease(t, S[1], 3.5), 1.7)); lens()
        TEC.location = (-1.25 - 2.4 * (1 - e), .55, 1.95 + .08 * math.sin(t * 9) * (t > T2)); TEC.rotation_euler = (0, .1 * e + .1 * r, .35); ONE.location.x = 1.35 + .03 * math.sin(t * 60) * r
        ONE.rotation_euler = (0, .1 * r, -.45); sad = True; RIM.data.color = RIM2.data.color = (.45 + .55 * r, .62 - .55 * r, 1 - .9 * r)
        if r: KEY.data.color = (1, .86 - .5 * r, .62 - .45 * r); FILL.data.color = (1, .87 - .6 * r, .7 - .5 * r)
    elif t < B0:                                           # でも。
        e = ease(t, S[2], 2.2); look((0, 0, 1.0 + 4 * ease(t, LEAP, .8)), (0, -8.2 + 2.6 * e, 1.2)); lens(6.5, 1.6)
        KEY.data.color = FILL.data.color = mix((1, .86, .62), (.6, .78, 1), e); k = ease(t, LEAP, .7); q = ease(t, LEAP - .35, .3) * (1 - k)
        ONE.location.z = 1.02 - .12 * q + 7 * k * k; ONE.scale = (1 + .1 * q, 1, 1 - .14 * q); ONE.rotation_euler = (0, 0, 12 * k)
    else:                                                  # 判決
        w = ease(t, WIN, .1); fade = ease(t, END - .5, .5); TEC.location = (-1.2 - 3 * fade, .8, 1.75); TEC.rotation_euler = (0, 0, .3)
        look((-.1 * (1 - fade), 0, 1.25), (0, -12.4 + 2 * fade + 1.4 * ease(t, G0T, 1.6) - 1.4 * w * (1 - .6 * ease(t, WIN + .1, 1.4)) + .1 * fade, 1.5)); lens()
        ONE.location = (1.15 * (1 - fade), 0, 1.02 + hop(t, WIN + .05, .5, .9) + hop(t, WIN + .62, .35, .4)); ONE.rotation_euler = (0, 0, 2 * math.pi * ease(t, WIN + .05, .5))
        KEY.data.energy = 450 + 650 * w - 200 * fade; FILL.data.energy = 90 + 420 * w - 180 * fade; sad = not w; d = t - WIN
        HAT.location.z = 1.38 + hop(t, WIN + .05, .8, 1.5); HAT.rotation_euler = (.12, .5 * math.sin(cl(d / .8) * math.pi), 0)
        if d > 0:
            p = CD * np.array([3.4, 1.6, 0]) + np.array([0, .6, 0]); p[:, 2] = 1 + (4.6 + 1.6 * CD[:, 2]) * d - 3.4 * d * d; p[:, 0] *= min(1, .25 + d * 1.6); p[:, 0] += .15 * np.sin(d * 6 + CD[:, 2] * 9)
            p[p[:, 2] < -1.8] = -900
            CONF.set(p)
    OF.set(t, sad); TF.set(t, sad=t < WIN if t > S[5] else True, ph=2)
    for b in OB: b.hide_render = sad or t > S[5]

def update(t):
    if t < B0 or t >= G0T: return room(t)
    if t < C0:
        use("B"); lens(); e1, e2 = ease(t, B0 + .15, 1.35), ease(t, B1, 1.0)
        p = bez(HOPS[0], HOPS[1], e1, 1.9) if t < B1 else bez(HOPS[1], HOPS[2], e2, 1.9)
        BC.location = p; BC.rotation_euler = (0, 0, 2 * math.pi * (e1 + e2)); BF.set(t); P1F.set(t, ph=1)
        P1B.location.z = hop(t, B0 + 1.4, .35, .3); P1B.rotation_euler = (0, 0, -.35)
        for i, o in enumerate(TRAIL):
            s = i / 22; ok = (e1 if s < 1 else e2) > s % 1; o.location = (bez(HOPS[0], HOPS[1], s, 1.9) if s < 1 else bez(HOPS[1], HOPS[2], s - 1, 1.9)) if ok else FAR
        for g, a in ((SH1, B0 + .15), (SH2, B1 + .95)): z = 1 + .12 * math.sin(math.pi * cl((t - a) / .3)); g.scale = (1, 1, z)
        c = keyed(t, [(B0, (1.0, -13.5, 3.9)), (B1, (1.2, -10.2, 3.9)), (B1 + 1.1, (.7, -4.0, 3.2)), (C0 + .2, (-.4, -1.0, 2.4))]); look((-.25 + p.x * .15, p.y + 1.5, 1.45), c); return
    if t < D0:
        use("C"); lens(); u = t - C0; k = 24 ** (cl(u / 1.05) ** 1.1); z = 2.3 * k; vis = RK < (z * .27 + .4)
        p = G0.copy(); p[~vis] = -900; w = ease(t, C0 + 1.05, .8)
        p[:, 1] += np.where(vis, 0, 0); p[0] = -900
        SW.set(p); C1.location = (0, -.05, 0); C1F.set(t); g = w ** 2
        if w <= 0: look((0, 0, 0), (0, -z, 0))
        else: look((0, 6 * g, -6 + 8 * g - 6 * (1 - w) * 0 + 6 * (1 - w)), (0, -z * (1 - w) - 2.2, 0 - 9 * w + 22 * g))
        return
    if t < E0:
        use("D"); lens(); g = ease(t, GONE, .3); sad = t > GONE; look((0, 0, 1.75), (.5 - .25 * (t - D0), -11.6 + 1.3 * ease(t, D0, 3.6), 2.5))
        for (o, f), q, h in zip(TC, (-1, 1), HOLE):
            k = .52 * (1 - g); o.scale = (max(k, .001),) * 3; o.location = (q * .62, -.75, .66) if g < 1 else FAR; o.rotation_euler = (0, 0, 7 * g); f.set(t, ph=q)
            j = 1 + .06 * math.sin(t * 9); h.scale = (j, j, j) if g > .4 else (.001,) * 3
        KF.set(t, sad); KB.rotation_euler = (0, .12 * math.sin(t * 7) * sad, .1); TRAY.location.x = .04 * math.sin(t * 40) * (S[4] + 1.8 < t < S[4] + 2.3); return
    if t < F0:
        use("E"); lens(); e = back(t, E0 + .1, .8); gap = 1.12 * max(0, e); ROT.rotation_euler = (0, 0, -.3 + .16 * (t - E0)); ORB.rotation_euler = (0, 0, t * 1.4)
        for i, l in enumerate(LAY): l.location = (0, 0, (1.5 - i) * (gap + .125))
        for i, q in enumerate(POST): a = i * math.pi / 2 + .6; h = 3 * (gap + .125); q.location = (1.4 * math.cos(a), 1.4 * math.sin(a), 0); q.scale = (1, 1, h)
        look((.8, 0, -.1), (.8, -12.6 + 1.1 * ease(t, E0, 3), 7.2 - .6 * ease(t, E0, 3))); return
    use("F"); lens(); u = (t - F0 - FD) / .95; e = np.clip(u, 0, 1); e = (1 - (1 - e) ** 4)[:, None]; p = FQ * (1 - e) + FP * e
    k = ease(t, F0 + 1.95, .55); p = p + (FP * np.array([1.5, 0, 1.5]) + d_ * np.array([2, 5, 2])) * (k ** 2 * 3)
    FS.set(p + np.array([0, 0, .2])); look((0, 0, 0), (.9 * math.cos(ease(t, F0, 2.4) * 3.14), -10.4 + 1.2 * ease(t, F0, 2), .3))

render(update, dict(cost=(-1.2, -.5, .9), one=(1.35, 0, 2.3), l0=lambda t: LAY[0].matrix_world.translation + Vector((1.5, 0, 0)), l1=lambda t: LAY[1].matrix_world.translation + Vector((1.5, 0, 0)),
    l2=lambda t: LAY[2].matrix_world.translation + Vector((1.5, 0, 0)), l3=lambda t: LAY[3].matrix_world.translation + Vector((1.5, 0, 0)), lamp=lambda t: LAMP.matrix_world @ Vector((0, 0, -3.6)), table=(0, 0, 0)))
