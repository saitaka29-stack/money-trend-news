"""車を溶かしたビル：溶ける車 → 影の犯人 → 光が集まる → 温度計 → 外されたひさし → 建築家 → 帽子で解決"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../common"))
from comic import *
from comic_cast import *
P = json.load(open(f"{W}/phrases.json")); JA = len(P[0]) > 2
def tm(i, q):
    j = int(q); p = P[i]
    return S[i] + (p[-1][1] if j >= len(p) else p[j][0] + (p[j][1] - p[j][0]) * (q - j))
def torus(R_, r, loc, m, parent=None, rot=(math.pi / 2, 0, 0)):
    bpy.ops.mesh.primitive_torus_add(major_radius=R_, minor_radius=r, location=loc, rotation=rot); return fin(bpy.context.object, m, parent)

class Car:
    C = "E8303F"
    def __init__(s):
        c, dk, gl = M(s.C), M("2A2438"), M("BFEAFF"); s.o = empty(); s.b = empty((0, 0, 0), s.o)
        box((3.0, 3.3, .95), (0, 0, .95), c, s.b, .28); box((2.7, .5, .3), (0, -1.6, .62), M("DDE3EE"), s.b, .1)
        s.cab = empty((0, .5, 1.35), s.b); box((2.35, 1.9, .95), (0, 0, .4), c, s.cab, .3); box((1.95, .1, .6), (0, -.95, .42), gl, s.cab, .08)
        s.wh = [cyl(.48, .42, (q * 1.35, y, .48), dk, s.o, .1, (0, math.pi / 2, 0)) for q in (-1, 1) for y in (-.95, 1.05)]
        s.mir = [ball(.27, (q * 1.62, -.5, 1.75), c, s.b, (1.1, .7, .8)) for q in (-1, 1)]
        s.fc = empty((0, 0, 0), s.b); s.f = Face(s.fc, 0, -1.72, 1.12, 1.9); s.mo = ball(.2, HIDE, M("7A1020"), s.fc, (1, .4, 1.2))
        s.dr = [(ball(1, HIDE, c, s.b, seg=20), x, L, y) for x, L, y in ((-1.4, 1.0, -1.78), (-1.05, .62, -1.86), (-.86, .3, -1.72), (.88, .36, -1.72), (1.08, .85, -1.86), (1.42, .55, -1.78), (-1.5, .7, -.3), (1.52, .85, .1))]
        s.pd = ball(1, HIDE, c, s.o, seg=40); s.sw = [ball(.1, HIDE, M("7FE0FF"), s.b, (1, .6, 1.4)) for _ in range(4)]
    def put(s, loc, t, m=0, k=1, sad=True, scream=False, j=0, turn=0, sweat=False):
        """m: 0=ふつう 1=とけきった"""
        s.o.location = loc; s.o.scale = (k,) * 3; s.o.rotation_euler = (0, 0, turn); s.b.location.z = j; w = .03 * math.sin(t * 9) * m
        s.b.scale = (1 + .10 * m, 1 + .05 * m, 1 - .24 * m + w); s.cab.rotation_euler = (.1 * m, .16 * m, 0); s.cab.scale = (1 + .08 * m, 1, 1 - .42 * m)
        for q, o in zip((-1, 1), s.mir): o.location = (q * (1.62 + .12 * m), -.5, 1.75 - .75 * m); o.scale = (1.1 - .3 * m, .7, .8 + 1.3 * m)
        for i, (o, x, L, y) in enumerate(s.dr):
            g = m * L * (1 + .12 * math.sin(t * 5 + i)); o.location = (x, y, 1.28 - g * .55) if m > .02 else HIDE; o.scale = (.19 + .05 * m, .13, .1 + g * .72)
        s.pd.location = (0, -.5, .05) if m > .05 else HIDE; s.pd.scale = (1.3 + 1.0 * m, 1.3 + 1.15 * m, .07)
        s.f.set(t, sad); s.fc.rotation_euler = (0, .07 * m * math.sin(t * 8), 0); s.fc.location.z = -.1 * m
        if scream: s.f.m[0].hide_render = s.f.m[1].hide_render = True; s.mo.location = (0, -1.74, .86); s.mo.scale = (1, .4, 1.1 + .25 * math.sin(t * 26))
        else: s.mo.location = HIDE
        for i, b in enumerate(s.sw): u = (t * 1.4 + i * .25) % 1; b.location = ((-1) ** i * (1.0 + .5 * u), -1.6, 1.9 + .5 * math.sin(math.pi * u) - .4 * u) if sweat else HIDE
    def off(s): s.o.location = HIDE

class Tower:
    H = 9.0
    def __init__(s):
        s.o = empty(); s.b = empty((0, 0, 0), s.o); s.ms = [bpy.data.materials.new("tw") for _ in range(4)]; s.cols = [srgb(c) for c in ("A9E2FF", "74C3F2", "F4F7FC", "2C5F9E")]
        for m, c in zip(s.ms, s.cols):
            m.use_nodes = True; nt = m.node_tree; nt.nodes.clear(); d = nt.nodes.new("ShaderNodeBsdfDiffuse"); d.inputs[0].default_value = c; o = nt.nodes.new("ShaderNodeOutputMaterial"); nt.links.new(d.outputs[0], o.inputs[0])
        nx, nz = 12, 15; hw = lambda z: 1.95 + 1.15 * (z / s.H) ** 1.7; dy = lambda u: -1.25 * u * u
        s.pt = lambda u, z: (u * hw(z), dy(u) - .02, z)
        vs = [(u * hw(z), dy(u), z) for j in range(nz + 1) for i in range(nx + 1) for u, z in [(i / nx * 2 - 1, .3 + (s.H - .3) * j / nz)]]; n1 = nx + 1
        fs = [(j * n1 + i, j * n1 + i + 1, (j + 1) * n1 + i + 1, (j + 1) * n1 + i) for j in range(nz) for i in range(nx)]
        me = bpy.data.meshes.new("t"); me.from_pydata(vs, [], fs); me.update(); o = bpy.data.objects.new("t", me); sc.collection.objects.link(o); o.parent = s.b
        for m in s.ms: me.materials.append(m)
        for k, p in enumerate(me.polygons): i, j = k % nx, k // nx; p.material_index = 3 if j % 5 == 2 else (i + j) % 2
        # 側面・背面・屋上（白い枠）
        prism([(-1.95, .3), (1.95, .3)] + [(hw(z), z) for z in np.linspace(.3, s.H, 9)[1:]] + [(-hw(z), z) for z in np.linspace(s.H, .3, 9)[:-1]], 1.3, (0, .72, 0), s.ms[2], s.b, 0)
        for q in (-1, 1): line([(q * (hw(z) + .05), -1.25, z) for z in np.linspace(.2, s.H, 14)], .16, s.ms[2], s.b)
        line([s.pt(u, s.H + .05) for u in np.linspace(-1, 1, 15)], .17, s.ms[2], s.b); box((4.6, 2.2, .35), (0, .2, .17), s.ms[2], s.b, .06)
        s.f = Face(s.b, 0, -.42, 6.3, 3.3); s.mo = ball(.3, HIDE, M("7A1020"), s.b, (1, .4, 1.1)); s.h = [ball(.45, (0, 0, 0), s.ms[2], s.o) for _ in (0, 1)]
        s.v = empty((0, 0, 0), s.b); r = M("FF6B35"); cyl(3.0, .5, (0, .3, .2), r, s.v, .1); v = prism([(3.7 * math.cos(math.pi * i / 16), -3.0 * math.sin(math.pi * i / 16)) for i in range(17)], .24, (0, -.2, 0), r, s.v, .05); v.rotation_euler = (math.pi / 2 - .12, 0, 0); v.scale = (1, 1, 1)
        for i in range(3): line([(-3.0 + .1 * i, -1.75 - .02 * i, -.55 - .42 * i), (3.0 - .1 * i, -1.75 - .02 * i, -.55 - .42 * i)], .09, M("FFFFFF"), s.v)
    def put(s, loc, t, k=1, sad=False, dark=False, visor=None, arm=0, open_=False, turn=0, sq=0):
        s.o.location = loc; s.o.scale = (k,) * 3; s.o.rotation_euler = (0, 0, turn); s.b.scale = (1 + sq * .5, 1, 1 - sq); s.b.rotation_euler = (0, .02 * math.sin(t * 5), 0)
        for m, c in zip(s.ms, s.cols): m.node_tree.nodes["Diffuse BSDF"].inputs[0].default_value = srgb("231C33") if dark else c
        s.f.set(t, sad)
        if open_: s.f.m[0].hide_render = s.f.m[1].hide_render = True; s.mo.location = (0, -.42, 5.85)
        else: s.mo.location = HIDE
        for q, h in zip((-1, 1), s.h): h.location = (q * (3.35 + .25 * arm), -1.2, 3.6 + 3.2 * arm + .2 * math.sin(t * (18 if arm else 6) + q))
        s.v.location = HIDE if visor is None else (0, 0, s.H + .1 + visor)
    def off(s): s.o.location = HIDE
class Sun:
    def __init__(s):
        s.o = empty(); s.r = empty((0, .1, 0), s.o); ball(1, (0, 0, 0), M("FFD23F"), s.o, (1, .5, 1), 36); s.f = Face(s.o, 0, -.52, .08, 1.7)
        for i in range(12):
            a = i * math.pi / 6; p = prism([(-.2, 1.08), (.2, 1.08), (0, 1.62)], .2, (0, 0, 0), M("FF9F1C"), s.r, .02); p.rotation_euler = (0, a, 0)
    def put(s, loc, t, k=1): s.o.location = loc; s.o.scale = (k,) * 3; s.r.rotation_euler = (0, t * 1.2, 0); s.f.set(t)
    def off(s): s.o.location = HIDE
CAR, TW, SUN = Car(), Tower(), Sun()

# ---------- 道 ----------
box((26, 24, .3), (0, 2, -.15), M("B9BDCB"), bevel=0); box((26, 3.2, .34), (0, 5.2, -.02), M("F1E6D2"), bevel=.05)
[box((1.5, .28, .02), (-9 + i * 3, -4.2, .01), M("FFFFFF"), bevel=0) for i in range(7)]
PP = [Person(i) for i in range(4)]
# ---------- 温度計 ----------
TX = 200; box((14, 12, .3), (TX, 0, -.15), M("B9BDCB"), bevel=0); TH = empty((TX - .9, 0, 0)); box((1.5, .5, 5.6), (0, .1, 3.4), M("FFFFFF"), TH, .35); ball(.95, (0, 0, .95), M("FF4D4D"), TH, (1, .7, 1), 36)
TF = Face(TH, 0, -.68, 1.0, 1.7); cyl(.3, 4.0, (0, -.12, 3.7), M("E3E8F2"), TH, 0); MER = cyl(.31, 1, (0, -.16, 1.6), M("FF4D4D"), TH, 0); [box((.4, .06, .07), (.48, -.18, 2.0 + i * .5), M("2A2438"), TH, 0) for i in range(8)]
PAN = empty((TX + 1.75, -.9, .1)); cyl(1.15, .22, (0, 0, .15), M("3A3550"), PAN, .06); cyl(.98, .06, (0, 0, .25), M("5A5570"), PAN, .02); box((.28, 1.3, .14), (.75, -1.35, .2), M("3A3550"), PAN, .05).rotation_euler = (0, 0, .5)
EGG = [ball(1, HIDE, M("FFFFFF"), PAN, (1, 1, .1), 28), ball(.32, HIDE, M("FFC21A"), PAN, (1, 1, .7), 24)]
# ---------- 設計図 / 建築家 ----------
DX = 400; box((30, 24, .3), (DX, 2, -.15), M("2F6BD6"), bevel=0); HOOK = empty(); line([(0, 0, 0), (0, 0, 14)], .09, M("2A2438"), HOOK); torus(.42, .12, (0, 0, -.4), M("2A2438"), HOOK)
AX = 600; box((16, 12, .3), (AX, 0, -.15), M("FFE7C2"), bevel=0); AR = Person(3); G = empty((0, -.6, 1.42), AR.b); [torus(.19, .035, (q * .235, 0, 0), M("2A2438"), G) for q in (-1, 1)]
box((3.8, 1.1, 1.0), (AX, -1.1, .5), M("9C6A3E"), None, .1); box((2.6, .8, .06), (AX, -1.2, 1.04), M("4C8DF0"), None, 0)
MINI = [box((.5, .3, 1.1), (AX + 1.25, -1.0, 1.6), M("A9E2FF"), None, .06)]

# ---------- 時間割 ----------
CUT = [s - .12 for s in S]; REV = tm(1, 2 if JA else 1) - .05; HIT = tm(2, 1); FOC = tm(2, 1.5); HOT = tm(3, 2 if JA else 1.35); REM = tm(4, 2 if JA else 1); BUT = tm(5, 2 if JA else 1); FIX = tm(6, .55 if JA else 1); CHEAP = tm(6, 2); DROP = END - .3
json.dump(dict(cut=CUT, rev=REV, hit=HIT, foc=FOC, hot=HOT, rem=REM, but=BUT, fix=FIX, cheap=CHEAP, drop=DROP), open(f"{W}/events.json", "w"))
SP = (-2.9, 1.0, 10.6)
def melt_shot(t, m, z=0):
    sh = .05 * math.sin(t * 50) if m < .9 else 0; CAR.put((sh, 0, 0), t, m, scream=True)
    for i, (x, d) in enumerate(((-3.0, 2.9), (3.1, 3.3))): PP[i].put((x, d, .35 * abs(math.sin(t * 9 + i))), t, i, sad=True, arm=1)
    return [dict(cam=((0, 0, 1.75), (.5 - .5 * z, -13.2 + 1.8 * z, 3.9 - .6 * z)), poly=FULL, bg=("burst",), anc=dict(car=(0, -1.6, 1.0), top=(0, 0, 2.6)))]
def update(t):
    for p in PP + [CAR, TW, SUN]: p.off()
    HOOK.location = HIDE
    if t < CUT[1]: return melt_shot(t, .45 + .55 * ease(t, .1, 1.6), ease(t, 0, CUT[1]))
    if t < CUT[2]:       # 犯人は影 → 正体
        r = t > REV; j = .16 * math.exp(-(t - REV) * 5) * abs(math.cos((t - REV) * 14)) if r else 0
        TW.put((0, 6, 0), t, 1, sad=False, dark=not r, arm=1 if r else 0, open_=r, sq=j); CAR.put((0, -2.6, 0), t, .75, .66, scream=not r)
        z = ease(t, CUT[1], REV - CUT[1]); a = dict(cam=((0, 4, 4.1), (0, -17.5 + (2.2 * z if not r else 0), 2.6)), poly=FULL, bg=("burst",) if r else ("gloom", "8E7BC9", "4B3A88"), anc=dict(f=(0, 5.5, 6.3), top=(0, 5.5, 9.6)))
        return [a]
    if t < CUT[3]:       # 光が集まる
        m = .9 * ease(t, HIT + .15, .7); TW.put((1.7, 7, 0), t, 1, sad=t > FOC, open_=t > FOC); CAR.put((-1.7, -1.6, 0), t, m, .72, scream=t > HIT + .1, sad=t > HIT); SUN.put(SP, t, 1.35)
        q = {f"b{i}": (1.7 + p[0], 7 + p[1], p[2]) for i, (u, z) in enumerate(((-.7, 8.2), (.05, 8.5), (.75, 8.0), (-.45, 4.6), (.5, 4.4))) for p in [TW.pt(u, z)]}
        return [dict(cam=((.1, 3, 4.1), (-.6, -18.6 + .8 * ease(t, CUT[2], 3), 5.2)), poly=FULL, bg=("dots", "BFE9FF", "6CC3F5"), anc=dict(sun=SP, car=(-1.7, -2.6, 1.0), **q))]
    if t < CUT[4]:       # 温度計と目玉焼き
        g = ease(t, CUT[3] + .3, max(.5, HOT - CUT[3] + .35)); v = .2 + .8 * g; MER.scale = (1, 1, 3.9 * v); MER.location.z = 1.7 + 1.95 * v; TF.set(t, True)
        h = t > HOT; TH.rotation_euler = (0, .05 * math.sin(t * 40) if h else 0, 0); TH.scale = (1.0, 1, 1 + (.06 * math.sin(t * 24) if h else 0))
        e = ease(t, CUT[3] + .35, .3); EGG[0].location = (0, 0, .3); EGG[0].scale = (.75 * e + .02 * math.sin(t * 30), .7 * e, .06 + .02 * math.sin(t * 25)); EGG[1].location = (.05, -.02, .38 + 2.5 * (1 - e)); PAN.location.z = .1 + .05 * abs(math.sin(t * 28))
        z = ease(t, HOT - .1, .3); return [dict(cam=((TX + .2, 0, 2.9 - .2 * z), (TX + .2, -13.6 + 1.2 * z, 5.4)), poly=FULL, bg=("burst", "FFB08A", "FF7B4A") if h else ("dots", "FFE9A8", "FFC94D"), anc=dict(top=(TX - .9, 0, 6.3), egg=(TX + 1.75, -.9, .8)))]
    if t < CUT[5]:       # 外されたひさし
        g = ease(t, REM + .1, .55) ** 1.5; up = 7.5 * g; o = t > REM + .15; TW.put((DX, 5, 0), t, .98, sad=o, visor=up, arm=.0 if not o else 1, open_=o and t < REM + .9)
        HOOK.location = (DX, 4, 9.9 + up + 8 * (1 - ease(t, REM - .55, .45))) if t > REM - .6 else HIDE
        return [dict(cam=((DX, 3, 5.6), (DX + .4, -17.8 + .6 * ease(t, CUT[4], 3), 5.2)), poly=FULL, bg=("dots", "5B95F2", "2F6BD6"), anc=dict(v=(DX, 3, 9.6), f=(DX, 4, 6.3)))]
    if t < CUT[6]:       # 建築家
        e = ease(t, BUT - .05, .22); u, d = split(e, 860); AR.put((AX, .4, .5), t, 0, sad=t > BUT, arm=0, k=1.25, hands=None); G.location.z = 1.42
        r = [dict(cam=((AX, 0, 1.75 + .35 * e), (AX, -9.6 + 1.0 * (1 - ease(t, CUT[5], .8)), 2.6)), poly=u, bg=("dots", "FFE9A8", "FFC94D") if t < BUT else ("gloom",), anc=dict(ar=(AX, 0, 3.4)))]
        if e > .02: CAR.put((.05 * math.sin(t * 50), 0, 0), t, .75 + .25 * ease(t, BUT, .8), scream=True); r.append(dict(cam=((0, 0, .45), (0, -10.6, 3.0)), poly=d, bg=("burst", "FFB08A", "FF7B4A"), anc=dict(car=(0, -1.7, 2.2))))
        return r
    if t > DROP: return melt_shot(t, .45 * ease(t, DROP, .2), 0)
    # 帽子で解決
    v = 6 * (1 - ease(t, FIX - .25, .3)); o = t > FIX; TW.put((1.2, 7, 0), t, 1, visor=v, arm=1 if o else 0, sq=.12 * math.exp(-(t - FIX) * 6) * abs(math.cos((t - FIX) * 14)) if o else 0)
    CAR.put((-1.7, -1.5, 0), t, .5 * (1 - ease(t, FIX, .3)), .72, sad=not o, j=.45 * abs(math.sin((t - FIX) * 7)) if o else 0); SUN.put(SP, t, 1.2)
    return [dict(cam=((0, 3, 4.2), (-.3, -18.4 + .8 * ease(t, CUT[6], 4), 5.0)), poly=FULL, bg=("burst", "A5F0E0", "5AD6C0") if o else ("dots", "BFE9FF", "6CC3F5"), anc=dict(v=(1.2, 5, 9.6), car=(-1.7, -2, 2.2)))]
run(update)
