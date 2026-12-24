"""福袋の中身（ホラー映画風）。暗い倉庫 → 分解図 → 値札 → お店へ押し寄せる大群 → 売り場 → 文字に集まる → 招待状"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../common"))
from cine import *

RED, GOLD, BLUE, PINKN = neon("FF2E3E", 5), neon("FFC04A", 4), neon("3E7BFF", 5), neon("FF5FA8", 5)
rng = np.random.default_rng(5)

# ---------- 中身のキャラ ----------
def knit():
    g = empty(); m = mat("FF6B4A", .8); box((1.15, .5, 1.0), (0, 0, 0), m, g, .2)
    for q in (-1, 1): box((.34, .4, .85), (q * .7, 0, -.02), m, g, .15).rotation_euler = (0, -q * .38, 0)
    ring(.24, .08, (0, 0, .5), mat("FFE3C2", .8), g); box((1.17, .52, .14), (0, 0, -.42), mat("FFE3C2", .8), g, .05); return g, Face(g, 0, -.27, .1, 1.1)
def cap_():
    g = empty(); ball(.6, (0, 0, 0), mat("3FB6FF", .8), g, (1, .9, 1.05), 32); cyl(.63, .34, (0, 0, -.28), mat("F2F6FF", .85), g, .12); ball(.2, (0, 0, .7), mat("F2F6FF", .9), g); return g, Face(g, 0, -.6, .08, 1.05)
def tote():
    g = empty(); box((1.15, .45, .95), (0, 0, 0), mat("FFC93C", .6), g, .1)
    for y in (-.2, .2): line([(.3 * math.cos(a), y, .45 + .42 * math.sin(a)) for a in np.linspace(0, math.pi, 14)], .045, mat("A0522D", .6), g)
    return g, Face(g, 0, -.24, .05, 1.15)
def muff():
    g = empty(); m = mat("58D68D", .85); o = ring(.45, .24, (0, 0, .05), m, g, (.35, 0, 0)); box((.36, .16, .7), (.32, -.5, -.42), m, g, .07).rotation_euler = (0, -.12, 0)
    for i in range(3): box((.07, .1, .14), (.27 + i * .12 - .02, -.5, -.82), mat("F2F6FF", .8), g, .02)
    f = Face(g, -.08, -.72, .0, 1.0); return g, f
ITEMS = [knit, cap_, tote, muff]
def bag(parent=None):
    g = empty(parent=parent); m = mat("C81E2C", .45, coat=.25)
    for y in (-.6, .6): box((2.2, .05, 2.5), (0, y, 1.25), m, g, .02)
    for x in (-1.1, 1.1): box((.05, 1.2, 2.5), (x, 0, 1.25), m, g, .02)
    box((2.2, 1.2, .05), (0, 0, .03), m, g, .01); box((2.22, .02, .09), (0, -.635, 2.4), mat("E8B44A", .3, metal=.6), g, .01); box((2.22, .02, .09), (0, -.635, .12), mat("E8B44A", .3, metal=.6), g, .01)
    cyl(.72, .03, (0, -.635, 1.25), mat("E8B44A", .3, metal=.5), g, .01, (math.pi / 2, 0, 0), 64); cyl(.64, .03, (0, -.65, 1.25), mat("B01622", .5), g, .01, (math.pi / 2, 0, 0), 64)
    text("福", .95, (0, -.675, 1.23), mat("FFD98A", .35, emit=.25), g)
    for y in (-.62, .62): line([(.5 * math.cos(a), y, 2.4 + .62 * math.sin(a)) for a in np.linspace(0, math.pi, 18)], .035, mat("E8B44A", .5), g)
    return g

# ---------- A 倉庫 ----------
with stage("A"):
    floor(rough=.3, spec=.12); BAG = bag()
    for x in (-3.3, 3.3):
        for y in range(1, 26, 4):
            for z in (1.1, 2.7, 4.3, 5.9): box((1.5, 3.7, .06), (x, y, z), STEEL, bevel=0)
            for yy_ in (-1.8, 1.8): box((.08, .08, 7), (x - math.copysign(.7, x), y + yy_, 3.5), STEEL, bevel=0)
            for z in (0, 1.13, 2.73, 4.33):
                for j in range(3):
                    if rng.random() < .85: h = rng.uniform(.6, 1.15); box((rng.uniform(.8, 1.2), rng.uniform(.8, 1.05), h), (x + rng.uniform(-.1, .1), y - 1.2 + j * 1.2, z + h / 2), mat(["6B4A30", "7A5638", "54402F"][int(rng.integers(3))], .9), bevel=.03)
    EY = empty(); ball(.62, (0, .1, 0), mat("020203", 1), EY, (1.15, .7, .9)); LID = []
    for q in (-1, 1): e = ball(.17, (q * .3, -.36, .16), neon("FFE66B", 5), EY, (1, .4, 1.15)); LID.append(e); ball(.055, (q * .3, -.44, .15), mat("050505", .6), EY, (1, .5, 1.6))
    KEY = spot((0, -.6, 8), (0, 0, .6), 1300, (1, .84, .62), 40, .7); FRO = light((-2.5, -8, 5), (0, 0, 1.2), 2, 150, (1, .8, .65)); light((0, 26, 6), (0, 0, 2), 3, 900, (.35, .55, 1), 6)
    RL = light((-2.2, 3.2, 4), (0, 0, 1.6), .5, 260, (.4, .6, 1), 3); light((2.2, 3.2, 4), (0, 0, 1.6), .5, 260, (.4, .6, 1), 3)
    for o in [x for x in sc.collection.objects if x.type == "LIGHT"][-3:]: o.visible_glossy = False      # 床に光だまりを作らない
    CR = []
    for i in range(3):
        g = empty(); box((.95, .8, .8), (0, 0, 0), mat("77757A", .95), g, .04); box((.97, .82, .1), (0, 0, .05), mat("5A585E", .95), g, .01); text("売れ残り", .225, (0, -.42, -.2), mat("FFFFFF", .9), g); CR.append(g)
    POPS = [f() for f in ITEMS]; CONF = Swarm(lambda: box((.09, .02, .14), (0, 0, 0), neon("FFD25E", 1.6), bevel=0), 150); CD = rng.uniform(-1, 1, (150, 3))

# ---------- B 分解図 ----------
with stage("B"):
    ROT = empty(); WF = edges((2.3, 1.5, 6.4), (0, 0, 0), RED, .02, ROT); LV = []
    for i, f in enumerate(ITEMS):
        g, fc = f(); g.parent = ROT; pl = empty(parent=ROT); box((2.3, 1.5, .05), (0, 0, 0), mat("141A2C", .2, coat=.6), pl, .02); loop([(-1.15, -.75, 0), (1.15, -.75, 0), (1.15, .75, 0), (-1.15, .75, 0)], .022, GOLD, pl); LV.append((g, fc, pl))
    light((-3, -8, 5), (0, 0, 0), 3, 520, (1, .93, .85)); light((4, 4, 3), (0, 0, 0), .6, 420, (.4, .6, 1), 5); light((-4, 4, 3), (0, 0, 0), .6, 420, (1, .4, .5), 5)

# ---------- C 値札 ----------
with stage("C"):
    TAG = empty((0, 0, 4.2)); o = prism([(-1.2, -4.9), (1.2, -4.9), (1.2, -2.3), (.55, -1.6), (-.55, -1.6), (-1.2, -2.3)], .16, (0, 0, 0), mat("D3202F", .65), TAG, .06)
    ring(.17, .05, (0, -.08, -2.0), mat("E8B44A", .3, metal=.7), TAG, (math.pi / 2, 0, 0)); line([(0, -.05, -1.85), (0, -.05, 1)], .02, mat("E9DCC0", .7), TAG); text("安", 1.75, (0, -.1, -3.55), mat("FFFFFF", .4, emit=.35), TAG)
    CK = spot((0, -2.5, 6.5), (0, 0, .6), 900, (1, .87, .7), 50, .7); light((-3, -7, 3), (0, 0, .6), 2, 170, (1, .85, .75)); light((3, 3, 3), (0, 0, .6), .5, 320, (.4, .6, 1), 4); light((-3, 3, 3), (0, 0, .6), .5, 320, (1, .3, .4), 4)

# ---------- D お店へ ----------
with stage("D"):
    floor(rough=.3); box((9, 5, 6), (0, 17, 3), DARK); edges((9.05, 5.05, 6), (0, 17, 3), GOLD, .05); box((3, .1, 2.6), (0, 14.45, 1.3), neon("FFE1A6", 2.2)); box((5, .2, 1.3), (0, 14.4, 4.5), mat("05060A", 1)); text("お店", 1.25, (0, 14.25, 4.5), neon("FFFFFF", 1.3))
    for x in (-3.1, 3.1): box((1.6, .1, 1.7), (x, 14.45, 1.5), neon("FFB45E", .9))
    SWS = [Swarm(lambda c=c: mini(c, k=.3, e=.35), 420) for c in ("FF7A59", "4FA3FF", "FFD25E")]
    xs, ys = np.meshgrid(np.arange(-14, 15), np.arange(0, 42)); P0 = np.stack([xs.ravel() * .72, -ys.ravel() * .8, 0 * xs.ravel()], 1).astype(float); P0[:, :2] += rng.uniform(-.17, .17, (len(P0), 2))
    RK = np.maximum(np.abs(P0[:, 0]) / .72, -P0[:, 1] / .8 * .75); RK[(np.abs(P0[:, 0]) < .4) & (P0[:, 1] > -.4)] = 0; PH = rng.uniform(0, 6, len(P0)); CID = rng.integers(0, 3, len(P0))
    light((-6, -10, 12), (0, 0, 0), 5, 1500, (.6, .75, 1)); light((0, 13, 4), (0, 4, 0), 3, 900, (1, .75, .4))

# ---------- E 売り場 ----------
DEP = (("服", -1, 4, "FF5FA8"), ("食品", 1, 9, "5CE08A"), ("雑貨", -1, 14, "3E9BFF"), ("くつ", 1, 19, "FFC04A"))
with stage("E"):
    floor(rough=.18); ON = []
    for nm, q, y, col in DEP:
        x = q * 2.25; box((1.4, 3.8, 2.6), (x, y, 1.3), DARK)
        for z in (.35, 1.1, 1.85):
            box((.5, 3.6, .05), (x - q * .85, y, z), STEEL, bevel=0)
            for j in range(6): box((.34, .42, .42), (x - q * .85, y - 1.45 + j * .58, z + .24), mat(["FF6B4A", "3FB6FF", "FFC93C", "58D68D", "B388FF", "FF8FAB"][(j * 5 + int(z * 9)) % 6], .5), bevel=.08)
        g = empty((x, y, 0)); edges((1.44, 3.84, 2.6), (0, 0, 1.3), neon(col, 5), .025, g); s_ = empty((-q * .8, -1.95, 3.15), g); box((1.5, .12, .85), (0, 0, 0), mat("05060A", 1), s_, .05); loop([(-.75, -.08, -.42), (.75, -.08, -.42), (.75, -.08, .42), (-.75, -.08, .42)], .02, neon(col, 5), s_); text(nm, .56, (0, -.09, 0), neon("FFFFFF", .3), s_)
        ON.append((g, light((x - q * 2.2, y - 1, 3.4), (x - q * .6, y, 1), 1.5, 0, (1, .92, .82)), g.location.copy()))
    G1, G1B, G1F = person("3A86FF"); HB = bag(G1B); HB.scale = (.3,) * 3; HB.location = (.62, -.1, .15); GL = light((0, -6, 5), (0, 0, 1), 2, 260, (1, .9, .8))

# ---------- F 集まる ----------
with stage("F"):
    floor(rough=.9, spec=.0); FP = glyph("来店", 1500, 4.0); FP = np.stack([FP[:, 0], FP[:, 2], 0 * FP[:, 0]], 1); FS = [Swarm(lambda c=c: mini(c, k=.085, e=.5), 520) for c in ("FF8A5C", "FFC04A", "FFE9C2")]; FID = np.arange(len(FP)) % 3
    an = rng.uniform(0, 6.283, len(FP)); rr = rng.uniform(4, 10, len(FP)); FQ = np.stack([np.cos(an) * rr, np.sin(an) * rr, 0 * rr], 1); FD = rng.uniform(0, .45, len(FP)); FB = bag(); FB.scale = (.55,) * 3
    light((-3, -4, 9), (0, 0, 0), 4, 160, (1, .9, .8))

# ---------- G 招待状 ----------
with stage("G"):
    CARD = empty((0, 0, 0)); box((3.0, .08, 4.1), (0, 0, 0), mat("0B0C14", .8), CARD, .05)
    for y in (-.05, .05):
        for k in (1, .93): loop([(-1.5 * k, y, -2.05 * k), (1.5 * k, y, -2.05 * k), (1.5 * k, y, 2.05 * k), (-1.5 * k, y, 2.05 * k)], .018, GOLD, CARD)
    text("お得", 1.15, (0, -.07, 0), neon("FFE3A0", 1.1), CARD); text("招待状", .86, (0, .07, .15), neon("FFE3A0", 1.1), CARD, (math.pi / 2, 0, math.pi)); text("お店へようこそ", .32, (0, .07, -1.1), neon("FFFFFF", 1), CARD, (math.pi / 2, 0, math.pi))
    light((-3, -7, 4), (0, 0, 0), 2, 260, (1, .9, .75)); light((3, 4, 2), (0, 0, 0), .5, 300, (1, .7, .3), 4); light((-3, 4, 2), (0, 0, 0), .5, 300, (1, .7, .3), 4)
    SPK = Swarm(lambda: ball(.025, (0, 0, 0), neon("FFD25E", 5), seg=6), 160); SP = rng.uniform(-1, 1, (160, 3)) * np.array([3.2, 3, 5])

# ---------- 時間 ----------
DROP, PUFF = S[1] + .1, S[1] + 1.5
B0, C0, D0 = S[2] + .3, S[3] - .12, S[3] + 1.95
E0, F0, G0, A2 = S[4] - .15, S[5] - .15, S[6] - .15, S[6] + 2.15
POP = A2 + .55
json.dump(dict(drop=DROP, puff=PUFF, b0=B0, c0=C0, d0=D0, e0=E0, f0=F0, g0=G0, a2=A2, pop=POP), open(f"{W}/events.json", "w"))
def lens(foc=None, f=2.0): cd.dof.use_dof = foc is not None; cd.dof.focus_distance = foc or 10; cd.dof.aperture_fstop = f

def ware(t):
    use("A"); CONF.set(np.zeros((0, 3))); hx, hz = .05 * math.sin(t * 2.3) + .03 * math.sin(t * 5.1), .04 * math.sin(t * 2.9)   # 手持ちカメラ
    for g in CR: g.location = FAR
    for (g, f) in POPS: g.location = FAR; g.scale = (.62,) * 3
    KEY.data.energy = 1300 * (.35 if t < S[1] and int(t * 24) in (14, 15, 18, 47, 48, 50) else 1); FRO.data.energy = 150; KEY.data.color = (1, .84, .62)
    if t < A2:
        sh = sum(math.sin(math.pi * cl((t - a) / .5)) for a in (.25, 1.15, 2.6, 3.4)); BAG.rotation_euler = (0, .06 * sh * math.sin(t * 50), .05 * math.sin(t * 1.3)); BAG.location = (0, 0, .05 * sh * abs(math.sin(t * 38)))
        up = 1.0 * (1 - ease(t, 1.1, .12)) + ease(t, 1.9, .5) * (1 - ease(t, DROP - .1, .2)) + ease(t, PUFF + .3, .3); EY.location = (.08 * math.sin(t * 1.7), 0, 1.75 + .95 * min(1, up)); bl = .1 if (t + .3) % 1.7 < .1 else 1
        for e in LID: e.scale = (1, .4, 1.15 * bl)
        look((hx, 0, 1.75 + hz), (.5 * math.sin(t * .4) + hx, -10.6 + 3.0 * ease(t, 0, S[1]) - 2.0 * ease(t, S[1] - .1, .5), 1.5 + hz)); lens(9 - 1.5 * ease(t, 0, 4), 1.8)
        for i, g in enumerate(CR):
            a = DROP + i * .33; k = cl((t - a) / .5); p = ease(t, PUFF + i * .05, .35)
            if k > 0 and p < 1: g.location = ((i - 1) * .62, -.1 + .1 * i, 6 - 4.1 * k * k + (.3 * (i % 2)) + 3.5 * p); g.rotation_euler = (.2 * (1 - k), .25 * (i - 1) + 3 * p, .2 * (i - 1)); g.scale = (max(.001, 1 - p),) * 3
        if DROP < t: BAG.location = (0, 0, -.0); b = sum(math.exp(-(t - DROP - i * .33 - .5) * 9) for i in range(3) if t > DROP + i * .33 + .5); BAG.scale = (1 + .06 * b, 1, 1 - .08 * b)
        return
    BAG.scale = (1, 1, 1); d = t - POP; out = ease(t, END - .75, .4); EY.location = (0, 0, 1.6 + 1.1 * ease(t, END - .35, .3)); BAG.rotation_euler = (0, .07 * math.sin(t * 50) * (t < POP), .05 * math.sin(t * 1.3)); BAG.location = (0, 0, hop(t, POP, .4, .35))
    w = ease(t, POP, .15) * (1 - out); KEY.data.energy = 900 + 300 * w; FRO.data.energy = 120 + 110 * w; look((0, 0, 1.75 + .3 * w), (hx, -10.6 + 1.0 * ease(t, A2, 1) - .4 * w, 1.6)); lens(9.8, 2.5)
    if d > 0:
        for i, (g, f) in enumerate(POPS):
            k = back(t, POP + i * .09, .4) * (1 - out); x = (-.62, .62, -.3, .34)[i]; z = (3.0, 3.05, 3.95, 4.0)[i]
            g.location = (x * k, -.05 - .12 * (i < 2), 1.7 + (z - 1.7) * k + .07 * abs(math.sin(t * 6 + i))); g.rotation_euler = (0, .12 * math.sin(t * 5 + i), 0); f.set(t, ph=i)
        p = np.stack([CD[:, 0] * 3 * min(1, .3 + d), .3 + CD[:, 1], 2.6 + (4.4 + 1.4 * CD[:, 2]) * d - 3 * d * d], 1); p[p[:, 2] < 0] = -900; CONF.set(p)

def update(t):
    if t < B0 or t >= A2: return ware(t)
    lens()
    if t < C0:
        use("B"); e = back(t, B0 + .1, .8); ROT.rotation_euler = (0, 0, .42 - .2 * (t - B0)); WF.scale = (1, 1, max(.35, e))
        for i, (g, f, pl) in enumerate(LV):
            z = (1.5 - i) * 1.6 * max(.2, e); pl.location = (0, 0, z - .72 * e); g.location = (0, 0, z - (.05, .15, .15, 0)[i] + .05 * math.sin(t * 3 + i)); g.scale = (.88,) * 3; f.set(t, ph=i)
        look((.8, 0, -.75), (.8, -14.4 + 1.0 * ease(t, B0, 3.4), 2.3)); return
    if t < D0:
        use("C"); u = t - C0; TAG.rotation_euler = (0, .28 * math.sin(u * 3.2) * math.exp(-u * .35), .35 * math.sin(u * 2.1)); look((0, 0, .75), (0, -10.6 + 2.2 * ease(t, C0, 2), .9)); return
    if t < E0:
        use("D"); u = t - D0; k = cl(u / 2.1); R = 1.02 * (28 ** k) - .5; vis = RK <= R; p = P0.copy(); p[:, 1] += 2 + 1.1 * u; p[:, 2] = np.abs(np.sin(u * 9 + PH)) * .12
        z = 2.6 + 15 * ease(t, D0 + .1, 2.2); dive = ease(t, E0 - .75, .75) ** 2; vis &= p[:, 1] < 14
        for c, sw in enumerate(SWS): sw.set(p[vis & (CID == c)])
        a = (0, -3.4 - .75 * (z - 2.6), 2.5 + .62 * (z - 2.6)); look(mix((0, 5, 1.3 + 2.6 * k), (0, 14, 1.4), dive), mix(a, (0, 12.0, 1.5), dive)); return
    if t < F0:
        use("E"); u = t - E0; y = -1 + 5.6 * u; G1.location = (.0, y, 0); G1B.location.z = abs(math.sin(t * 10)) * .13; tr = 0
        for i, (g, l, home) in enumerate(ON):
            on = t > E0 + .25 + i * .62; g.location = home if on else FAR; l.data.energy = 80 if on else 6; q = DEP[i][1]; tr += q * .75 * math.sin(math.pi * cl((t - E0 - .2 - i * .62) / .62))
        G1B.rotation_euler = (0, .05 * math.sin(t * 10), math.pi - tr * 1.35); G1F.set(t); GL.location = (0, y - 6, 5); look((0, y + 2.6, 1.7), (.25 * math.sin(u), y - 9.6, 3.6)); return
    if t < G0:
        use("F"); u = (t - F0 - .35 - FD) / 1.25; e = np.clip(u, 0, 1); e = (e * e * (3 - 2 * e))[:, None]; p = FQ * (1 - e) + FP * e; p[:, 2] = np.abs(np.sin(t * 11 + an)) * .07 * (1 - e[:, 0]) + .05 * np.abs(np.sin(t * 5 + FP[:, 0] * 1.2)) * e[:, 0]
        for c, sw in enumerate(FS): sw.set(p[FID == c])
        s_ = .55 * (1 - ease(t, F0 + .75, .35)); FB.scale = (max(s_, .001),) * 3; h = ease(t, F0, 1.7); look((0, .0, 0), (0, -8.2 + 6.2 * h, 5.5 + 4.4 * h)); return
    use("G"); a = math.pi * ease(t, S[6] + .5, .55); CARD.rotation_euler = (0, 0, .25 - .35 * ease(t, G0, 2.2) + a); p = SP.copy(); p[:, 2] = (p[:, 2] + (t - G0) * .7 + 5) % 10 - 5; SPK.set(p); look((0, 0, -.45), (0, -10.4 + 1.0 * ease(t, G0, 2.2), .3))

lab = lambda i: (lambda t: LV[i][2].matrix_world.translation + Vector((1.25, 0, .7)))
render(update, dict(l0=lab(0), l1=lab(1), l2=lab(2), l3=lab(3), top=(0, 0, 7.5), base=(0, 0, 0)))
