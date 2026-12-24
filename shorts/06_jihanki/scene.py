"""深夜の自動販売機（SF映画風）。雨の夜道 → 大群 → 分解図（役割分担） → お金の流れ → 街に広がる → 合体 → 夜道"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../common"))
from cine import *

BLUE, GOLD, CY, PK = neon("3E9BFF", 4), neon("FFB43A", 3.5), neon("8FE0FF", 4), neon("FF5FA8", 4)
WT = neon("FFFFFF", 1); rng = np.random.default_rng(8)
COLS = [mat(c, .4, emit=.35) for c in ("FF5A5F", "FFB400", "2EC4B6", "3A86FF", "8338EC", "FF8FAB", "7BC950")]

def _jihan():
    """1台分を組み立てて1つの形にまとめる（以後は複製して使うので軽い）"""
    g = []; add = lambda o: g.append(o)
    add(box((2, 1, 3.6), (0, 0, 1.85), mat("E9EEF6", .4, coat=.2), bevel=.1)); add(box((1.7, .06, 1.65), (0, -.5, 2.62), mat("0A1226", .8), bevel=.04))
    for r in range(2):
        z = 1.93 + r * .8; add(box((1.6, .16, .03), (0, -.55, z), neon("DDF3FF", 2), bevel=0))
        for i in range(6):
            x = -.65 + i * .26; m = COLS[(i * 3 + r * 2) % 7]; add(cyl(.09, .36, (x, -.58, z + .22), m, bevel=.03, v=16)); add(cyl(.045, .1, (x, -.58, z + .46), WT, bevel=.01, v=10)); add(box((.17, .03, .06), (x, -.6, z - .07), neon("7CFFB0", 1.5), bevel=.01))
    add(box((1.1, .06, .34), (0, -.5, .5), mat("11151F", .6), bevel=.05)); add(box((.3, .05, .1), (.72, -.52, 1.45), mat("11151F", .5), bevel=.02))
    for o in g:                                          # 角の丸めを形に焼き込んでからまとめる
        bpy.context.view_layer.objects.active = o
        for d in list(o.modifiers): bpy.ops.object.modifier_apply(modifier=d.name)
    bpy.ops.object.select_all(action="DESELECT"); o = join(g); bpy.context.view_layer.update(); o.data.transform(o.matrix_world); o.matrix_world.identity(); o.location = (0, 0, 0); return o
with stage("T"):
    TM = _jihan(); TL = loop([(-.85, -.54, 1.8), (.85, -.54, 1.8), (.85, -.54, 3.44), (-.85, -.54, 3.44)], .025, CY)
def jihan(col="E9EEF6", face=True, parent=None):
    """自販機のキャラ。幅2 高さ3.7。底がz=0"""
    g = empty(parent=parent)
    for q in (TM, TL): o = q.copy(); sc.collection.objects.link(o); o.parent = g; o.location = (0, 0, 0); (q is TM) and paint(o, col)
    return g, (Face(g, 0, -.53, 1.32, 1.3) if face else None)
def paint(o, col): o.material_slots[0].link = "OBJECT"; o.material_slots[0].material = mat(col, .4, coat=.2)

# ---------- A 雨の夜道 ----------
with stage("A"):
    floor(rough=.14); VA, VF = jihan(); box((60, .05, .02), (0, -2.6, .01), mat("8A93A8", .8, emit=.05), bevel=0)
    line([(2.6, 2, 0), (2.6, 2, 6.4), (1.9, 1.7, 6.8)], .06, STEEL); ball(.16, (1.85, 1.65, 6.72), neon("FFD9A0", 3))
    for i in range(16): x = rng.choice((-1, 1)) * rng.uniform(3.2, 11); h = rng.uniform(3, 10); y = rng.uniform(6, 22); edges((2.4, 2, h), (x, y, h / 2), neon(["1E3A7A", "3B2A6B", "14505E"][i % 3], 1.6), .025)
    RAIN = Swarm(lambda: box((.012, .012, .42), (0, 0, 0), neon("8FB6E8", .9), bevel=0), 420); RP = rng.uniform(0, 1, (420, 3))
    FR = []
    for k in range(8):                                  # 最後に道沿いへ並ぶ仲間
        g = empty(); q = -1 if k % 2 else 1; g.location = (q * (2.45 + 1.35 * (k // 2)), .8 + 2.6 * (k // 2), 0); b, _ = jihan(["FF8A8A", "8AB8FF", "FFD27A", "9BE7B0"][k % 4], False, g); FR.append((g, g.location.copy()))
    for o in (light((-3, -8, 5), (0, 0, 1.6), 2.5, 260, (.75, .87, 1)), light((3.5, 4, 5), (0, 0, 2), .6, 420, (.4, .6, 1), 4), light((-3.5, 4, 5), (0, 0, 2), .6, 420, (1, .45, .7), 4)): o.visible_glossy = False
    LG = light((0, -1.3, 2.4), (0, -5, 0), 1.6, 90, (.75, .92, 1)); LG.visible_glossy = False

# ---------- B 大群 ----------
def mj():
    a = box((.5, .3, .95), (0, 0, .48), mat("8C9DB8", .5, emit=.05), bevel=.04); b = box((.42, .03, .42), (0, -.16, .68), neon("6FCBFF", 1.1), bevel=0); c = box((.3, .03, .1), (0, -.16, .16), mat("11151F", .6), bevel=0); return join([a, b, c])
with stage("B"):
    floor(rough=.25); BS = Swarm(mj, 2400); xs, ys = np.meshgrid(np.arange(-20, 21), np.arange(0, 56)); P0 = np.stack([xs.ravel() * 1.05, ys.ravel() * 1.5, 0 * xs.ravel()], 1).astype(float)
    RK = np.maximum(np.abs(P0[:, 0]) / 1.05, P0[:, 1] / 1.5 * .8); keep = np.argsort(RK, kind="stable"); P0 = P0[keep]; RK = RK[keep]
    for o in (light((-6, -10, 12), (0, 5, 0), 5, 900, (.6, .78, 1)),): o.visible_glossy = False

# ---------- C 分解図 ----------
def plate(m, sz=(2.3, 1.7)):
    g = empty(parent=ROT); a, b = sz[0] / 2, sz[1] / 2; box((*sz, .07), (0, 0, 0), mat("121829", .3, coat=.4), g, .02); loop([(-a, -b, .02), (a, -b, .02), (a, b, .02), (-a, b, .02)], .028, m, g); return g
with stage("C"):
    ROT = empty((-.95, 0, 0)); L = [plate(GOLD), plate(GOLD), plate(BLUE), plate(BLUE)]
    box((.95, .75, .6), (.45, .3, .34), mat("6B4A30", .6), L[0], .03); prism([(-.62, 0), (.62, 0), (0, .45)], .85, (.45, .3, .64), mat("C7402F", .5), L[0], .03); box((.24, .03, .34), (.45, -.09, .22), neon("FFE2AE", 1.5), L[0])
    for x in (-.8, -.45): ball(.2, (x, -.3, .28), mat("3FA35B", .8), L[0], seg=16); cyl(.05, .2, (x, -.3, .1), mat("6B4A30", .8), L[0])
    bolt = prism([(.12, .95), (-.32, .38), (-.03, .38), (-.14, 0), (.32, .56), (.04, .56)], .14, (0, 0, .06), neon("FFD23A", 1.4), L[1], .02)
    VC, VCF = jihan(parent=L[2]); VC.scale = (.52,) * 3; VC.location = (0, 0, .04)
    for i, (x, y, z) in enumerate(((-.62, .1, .25), (0, .1, .25), (.62, .1, .25), (-.31, .1, .68), (.31, .1, .68))):
        box((.52, .5, .4), (x, y, z), mat("B9814E", .8), L[3], .03); cyl(.1, .02, (x, -.16, z), COLS[i], L[3], .004, (math.pi / 2, 0, 0), 20)
    OW, OWB, OWF = person("F2A93B", "4A3428"); OP, OPB, OPF = person("2F7BEF", "2F7BEF")
    cyl(.42, .05, (0, -.42, 1.72), mat("1D4FB0", .5), OPB, .02)
    light((-3, -8, 6), (0, 0, 0), 3, 560, (.95, .96, 1)); light((5, 4, 3), (0, 0, 0), .6, 420, (.4, .6, 1), 5); light((-5, 4, 3), (0, 0, 0), .6, 420, (1, .7, .35), 5)

# ---------- D お金の流れ ----------
with stage("D"):
    floor(rough=.2); VD, VDF = jihan(); CU, CUB, CUF = person("FF6B8A", "3A2A20"); OD, ODB, ODF = person("F2A93B", "4A3428")
    CN = [empty() for _ in range(2)]
    for g, r in zip(CN, (.3, .2)): cyl(r, .08, (0, 0, 0), mat("FFC94A", .3, metal=.5, emit=.25), g, .02, (math.pi / 2, 0, 0)); ring(r, .025, (0, -.04, 0), GOLD, g, (math.pi / 2, 0, 0))
    CAN = empty(); cyl(.16, .42, (0, 0, .21), mat("FF5A5F", .3, coat=.4, emit=.15), CAN, .04); cyl(.165, .12, (0, 0, .22), WT, CAN, .01)
    TR = [ball(.035, FAR, GOLD, seg=8) for _ in range(20)]
    for o in (light((-3, -8, 5), (0, 0, 1.4), 2.5, 420, (1, .95, .88)), light((4, 4, 4), (0, 0, 1.6), .6, 420, (.4, .6, 1), 4), light((-4, 4, 4), (0, 0, 1.6), .6, 420, (.4, .6, 1), 4)): o.visible_glossy = False

# ---------- E 街に広がる ----------
SPOT = (("駅", -1, 3, "3E9BFF"), ("会社", 1, 6.5, "5CE08A"), ("公園", -1, 10, "FFB43A"), ("病院", 1, 13.5, "FF5FA8"))
with stage("E"):
    floor(rough=.18); PL = []
    for nm, q, y, col in SPOT:
        x = q * 2.7; box((2.2, 2.2, 3.2), (x + q * .3, y, 1.6), DARK); edges((2.24, 2.24, 3.2), (x + q * .3, y, 1.6), neon(col, 3), .022)
        box((1.5, .1, .8), (x - q * .1, y - 1.2, 2.6), mat("05060A", 1), bevel=.04); loop([(x - q * .1 + a, y - 1.27, 2.6 + b) for a, b in ((-.75, -.4), (.75, -.4), (.75, .4), (-.75, .4))], .018, neon(col, 3)); text(nm, .56, (x - q * .1, y - 1.27, 2.6), neon("FFFFFF", .7))
        g, f = jihan(); g.scale = (.55,) * 3; PL.append((g, f, Vector((x - q * .75, y - 1.75, 0))))
    for o in (light((-3, -8, 9), (0, 6, 0), 4, 900, (.85, .92, 1)),): o.visible_glossy = False

# ---------- 時間 ----------
B0, C0 = S[1] + .95, S[2] - .15
SPLIT = S[2] + 1.8
OWN, OPE = S[3] + .1, S[4] + .05
D0, E0, C1, A2 = S[5] - .15, S[5] + 2.7, S[6] - .15, S[6] + 1.75
COIN, FEE, JOIN = S[5] + .15, S[5] + 1.3, S[6] + .75
LIT = A2 + .75
json.dump(dict(b0=B0, c0=C0, split=SPLIT, own=OWN, ope=OPE, d0=D0, coin=COIN, fee=FEE, e0=E0, c1=C1, join=JOIN, a2=A2, lit=LIT), open(f"{W}/events.json", "w"))
def lens(foc=None, f=2.0): cd.dof.use_dof = foc is not None; cd.dof.focus_distance = foc or 10; cd.dof.aperture_fstop = f
def arc(a, b, e, h): return Vector(a).lerp(Vector(b), e) + Vector((0, 0, 4 * h * e * (1 - e)))

def road(t):
    use("A"); lens(); p = RP * np.array([12, 14, 11]); p[:, 0] -= 6; p[:, 1] -= 5; p[:, 2] = (p[:, 2] - t * 11) % 11; p[np.hypot(p[:, 0], p[:, 1]) < 1.25] = -900; RAIN.set(p); VF.set(t); VA.location = (0, 0, 0)
    fl = .35 if t < 2 and int(t * 24) in (9, 10, 13) else 1; LG.data.energy = 90 * fl
    if t < B0:
        for g, h in FR: g.location = FAR
        VA.location.z = hop(t, S[0] + 3.55, .35, .22); look((0, 0, 2.3), (.7 - .5 * ease(t, 0, 5), -14 + 4.2 * ease(t, 0, 4.6) + 5.5 * ease(t, B0 - .5, .5), 1.7 + .7 * ease(t, B0 - .5, .5))); return
    for i, (g, h) in enumerate(FR):
        k = back(t, LIT + (i // 2) * .16 + (i % 2) * .06, .3); on = t > LIT + (i // 2) * .16 + (i % 2) * .06; f = 1 - ease(t, END - .45, .3); g.location = h if on and f > .02 else FAR; g.scale = (1, 1, max(.02, k * f))
    VA.location.z = hop(t, LIT, .4, .35); w = ease(t, LIT - .1, 1.2); b = ease(t, END - .5, .5); look((0, 0, 2.3), (.7, -10.6 - 6.6 * w + 3.2 * b, 1.7 + 1.0 * w * (1 - b)))

def split(t):
    use("C"); lens(); rev = t > C1 - .01; e = max(0, back(t, SPLIT, .7)) if not rev else 1 - ease(t, JOIN - .3, .3); u = t - C0 if not rev else t - C1
    ROT.rotation_euler = (0, 0, .38 - .05 * u if not rev else .15 + 6.13 * ease(t, JOIN - .35, 1.0)); ROT.location.x = -.95 * ease(t, SPLIT, .6) if not rev else -.95 * (1 - ease(t, JOIN - .3, .4))
    zc = (-2.0, -1.72, -1.4, -9); zo = (-3.05, -1.75, -.35, 2.35)
    for i, g in enumerate(L): g.location = (0, 0, zc[i] + (zo[i] - zc[i]) * e)
    if e < .15: L[3].location = FAR
    L[0].scale = L[1].scale = (1, 1, max(.05, min(1, e))); bolt.rotation_euler = (0, 0, t * 2.2); VCF.set(t); VC.location.z = .04 + hop(t, JOIN, .4, .4)
    for g, b, f, a, z in ((OW, OWB, OWF, OWN, -3.05), (OP, OPB, OPF, OPE, -.15)):
        k = max(0, back(t, a, .35)) if not rev else 1 - ease(t, JOIN - .35, .25); g.location = (2.55, -.2, z) if k > .02 else FAR; g.scale = (.72 * max(k, .02),) * 3; b.location.z = hop(t, a + .4, .35, .3); b.rotation_euler = (0, 0, -.35); f.set(t, ph=z)
    if rev: look((0, 0, -.3), (0, -15 + 5.4 * ease(t, JOIN - .1, 1.0), 2.4)); return
    w = ease(t, SPLIT - .05, .6); look((0, 0, -.35 - .25 * w), (0, -9.6 - 5.4 * w + .7 * ease(t, S[3], 6), 1.6 + .9 * w))

def update(t):
    if t < B0 or t >= A2: return road(t)
    if t < C0:
        use("B"); lens(); u = t - B0; T_ = C0 - B0; k = cl(u / (T_ - .55)); R = 40 ** k * 1.02 - .5; vis = RK <= R; p = P0.copy(); p[~vis] = -900; BS.set(p); z = 4.5 + 25 * k * k * (3 - 2 * k); d = ease(t, C0 - .55, .55) ** 2
        look(mix((0, 2 + 9 * k, .6), (0, 1.5, .5), d), mix((0, -z * .72, 1.4 + .62 * z), (0, -1.6, .8), d)); return
    if t < D0 or C1 <= t < A2: return split(t)
    if t < E0:
        use("D"); lens(); CU.location = (-1.95, -1.2, 0); OD.location = (1.95, -1.2, 0); CU.scale = OD.scale = (.92,) * 3; CUB.rotation_euler = (0, 0, .6); ODB.rotation_euler = (0, 0, -.6)
        a = cl((t - COIN) / .55); CN[0].location = arc((-1.5, -1.5, 1.4), (.72, -.75, 1.45), a, .9) if t < COIN + .6 else FAR; CN[0].rotation_euler = (0, 0, 9 * a)
        q = cl((t - FEE) / .6); CN[1].location = arc((.72, -.8, 1.45), (1.55, -1.75, 1.05), q, 1.0) if t > FEE - .1 else FAR; CN[1].rotation_euler = (0, 0, 9 * q)
        for i, o in enumerate(TR): s = i / 20; o.location = arc((.72, -.8, 1.45), (1.55, -1.75, 1.05), s, 1.0) if FEE < t and s < q else FAR
        c = cl((t - COIN - .65) / .3); CAN.location = (0, -.62 - .4 * c, .42 - .3 * c + hop(t, COIN + .95, .3, .2)) if c > 0 else FAR
        VD.location.z = hop(t, COIN + .55, .3, .18); ODB.location.z = hop(t, FEE + .6, .4, .45) + hop(t, FEE + 1.05, .3, .2); CUB.location.z = hop(t, COIN + 1.0, .35, .3)
        VDF.set(t); CUF.set(t, ph=1); ODF.set(t, sad=False, ph=2); look((0, 0, 1.75), (-.5 + .4 * (t - D0), -13.2 + 1.2 * ease(t, D0, 2.8), 2.5)); return
    use("E"); lens(); u = t - E0; T_ = C1 - E0; y = -11.5 + 9.5 * cl(u / T_)
    for i, (g, f, h) in enumerate(PL):
        a = E0 + .1 + i * .33; k = max(.02, back(t, a, .3)); g.location = h + Vector((0, 0, hop(t, a + .28, .25, .2))) if t > a else FAR; g.scale = (.55, .55, .55 * k); f.set(t, ph=i)
    look((0, y + 12, 1.55), (0, y, 3.3))

wl = lambda i: (lambda t: L[i].matrix_world @ Vector((1.15, -.3, (.3, .45, 1.0, .4)[i])))
render(update, dict(l0=wl(0), l1=wl(1), l2=wl(2), l3=wl(3), ow=lambda t: (2.55, -.2, -1.45), op=lambda t: (2.55, -.2, 1.45), od=(1.95, -1.2, 2.3), cu=(-1.95, -1.2, 2.3), lamp=(1.85, 1.65, 6.7), foot=(2.0, 0, 0)))
