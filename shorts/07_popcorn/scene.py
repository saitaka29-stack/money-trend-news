"""映画の予告編風。暗い映画館のスポットライト→裂けるチケット→落ちてくる家賃と人件費→ポップコーン登場→映画館に残るお金→満員の客席"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../common"))
from kit import *

X1, X2, X3, X4 = 24.0, 48.0, 72.0, 96.0                 # チケット・重い支払い・登場・お金の流れ
W_, DARK, RED = mat("FFF8EC", .45, coat=.2), mat("1B1730", .6), mat("E5262F", .4, coat=.3)
GOLD, RIM, GREY = mat("FFC629", .25, .4, .08), mat("E89B0C", .3, .4), mat("8B90A6", .5)
CURT, CURT2, SEAT, HEAD = mat("A3121F", .75), mat("7E0C19", .8), mat("5A1022", .7), mat("241B33", .8)
CORN = [mat("FFF3CF", .6), mat("FFE7A3", .6), mat("FFD66B", .6)]
BLUE, SMOKE = mat("2F6BFF", .5, coat=.2), mat("3A3560", .9)

def coin(r_=.42, m=GOLD, m2=RIM):
    o = empty(); cyl(r_, .14, (0, 0, .07), m, o, .03, v=28); cyl(r_ * .7, .02, (0, 0, .145), m2, o, .005, v=28)
    return o
def kernel(k=1, seed=0):
    rr = random.Random(seed); o = empty()
    for i in range(4):
        a = i * 1.7 + rr.random(); ball(.17 * k * rr.uniform(.8, 1.15), (.12 * k * math.cos(a), .12 * k * math.sin(a), .07 * k * (i % 3)), CORN[(seed + i) % 3 if i else 2], o, seg=12)
    return o
def bucket(k=1, cape=False):
    """しましまのカップ。下が細い"""
    r = empty(); b = empty((0, 0, 0), r); n = 32
    bm = bmesh.new(); bmesh.ops.create_cone(bm, cap_ends=True, segments=n, radius1=.78, radius2=1.08, depth=1.9)
    me = bpy.data.meshes.new("b"); bm.to_mesh(me); bm.free(); me.materials.append(RED); me.materials.append(W_)
    for p in me.polygons:
        if len(p.vertices) == 4: p.material_index = int((math.atan2(p.center.y, p.center.x) + math.pi / 2 + math.pi / 8 + 2 * math.pi) / (math.pi / 4)) % 2 ^ 1
    o = bpy.data.objects.new("b", me); sc.collection.objects.link(o); o.location = (0, 0, .97); o.parent = b
    pl = empty((0, -.985, 1.05), b); pl.rotation_euler = (.157, 0, 0); box((1.25, .1, .82), (0, 0, 0), W_, pl, .05)   # 顔の台紙（カップの傾きに合わせる）
    cyl(1.13, .1, (0, 0, 1.92), W_, b, .04)
    for i in range(34):
        a = i * 2.4; q = .98 * math.sqrt((i + .5) / 34); e = kernel(1.25, i); e.parent = b; e.location = (q * math.cos(a), q * math.sin(a), 2.0 + .62 * (1 - q * q) + .06 * (i % 3)); e.rotation_euler = (a, i, 0)
    f = Face(pl, 0, -.07, .07, 1.35); arms = []
    for q in (-1, 1):
        e = empty((q * .98, -.15, 1.15), b); ball(.19, (q * .16, 0, -.18), RED, e, (1, 1, 1.6)); ball(.17, (q * .22, 0, -.48), W_, e); arms.append(e)
    cp = None
    if cape:
        cp = empty((0, .85, 1.85), b); prism([(-.75, 0), (.75, 0), (1.35, -1.75), (-1.35, -1.75)], .08, (0, .25, 0), BLUE, cp, .03)
        for q in (-1, 1): ball(.15, (q * .8, -.95, -.03), GOLD, cp)
    r.scale = (k,) * 3
    return r, b, f, arms, cp
def beam(top, bot, r1, r2, strength, col=(1, .93, .75)):
    """見える光の筋（うすい円すい）"""
    k = (Vector(bot) - Vector(top)).length; bm = bmesh.new(); bmesh.ops.create_cone(bm, cap_ends=False, segments=48, radius1=r2, radius2=r1, depth=k)
    me = bpy.data.meshes.new("k"); bm.to_mesh(me); bm.free(); o = bpy.data.objects.new("k", me); sc.collection.objects.link(o)
    o.location = (Vector(top) + Vector(bot)) / 2; o.rotation_euler = (Vector(top) - Vector(bot)).to_track_quat("Z", "Y").to_euler()
    m = bpy.data.materials.new("k"); m.use_nodes = True; nt = m.node_tree; nt.nodes.clear(); L = nt.links.new
    a, e, t, u = [nt.nodes.new(x) for x in ("ShaderNodeAddShader", "ShaderNodeEmission", "ShaderNodeBsdfTransparent", "ShaderNodeOutputMaterial")]
    e.inputs[0].default_value = (*col, 1); e.inputs[1].default_value = strength; L(e.outputs[0], a.inputs[0]); L(t.outputs[0], a.inputs[1]); L(a.outputs[0], u.inputs[0])
    me.materials.append(m); o.visible_shadow = o.visible_diffuse = o.visible_glossy = False; o.data.shade_smooth()
    return o, e.inputs[1]
def cinema(k=1):
    """映画館のキャラ"""
    r = empty(); b = empty((0, 0, 0), r)
    box((3.6, 1.8, 2.7), (0, 0, 1.35), mat("FF9A3D", .5), b, .12); box((4.0, 2.0, .35), (0, 0, 2.8), RED, b, .1); box((2.9, .4, .85), (0, -.6, 3.35), DARK, b, .08)
    text("CINEMA", .56, (0, -.83, 3.35), mat("FFE58A", .4, emit=1.6), b)
    for i in range(9): ball(.09, (-1.6 + i * .4, -1.02, 2.8), mat("FFF0B0", .4, emit=2), b, seg=10)
    box((1.0, .1, .75), (0, -.9, .42), DARK, b, .04)
    f = Face(b, 0, -.93, 1.75, 2.0); r.scale = (k,) * 3
    return r, b, f

# ---------- 共通の床 ----------
box((220, 60, .4), (48, 8, -.2), mat("2A2140", .55), bevel=0)
# ---------- 0: 映画館の舞台 ----------
box((14, .2, 14), (0, 5, 7), DARK, bevel=0)
box((6.0, .15, 3.6), (0, 4.4, 5.3), mat("DDE4FF", .6, emit=.35), bevel=.06)
for q in (-1, 1):
    for i in range(7): cyl(.42, 11, (q * (2.55 + i * .55), 3.6 - .25 * (i % 2), 5.5), CURT if i % 2 else CURT2, None, 0, v=20)
for i in range(11): ball(1.0, (-4.5 + i * .9, 3.4, 9.6), CURT if i % 2 else CURT2, None, (.62, .4, .9), 20)
cyl(2.3, .5, (0, 0, .25), RED, None, .08, v=56); cyl(2.33, .1, (0, 0, .5), GOLD, None, .03, v=56)
HERO, HB, HF, HA, HC = bucket(1.15, True)
BM, BMS = beam((0, 2.6, 13), (0, 1.9, .3), .25, 2.3, .1)
CROWD = []                                               # 手前の客席（後ろ姿）
for j in range(2):
    for i in range(5 + j):
        x = (i - (4 + j) / 2) * 1.35; y = -4.1 - j * 1.35; e = empty((x, y, -.35 - j * .55)); box((1.12, .3, 1.25), (0, 0, .6), SEAT, e, .15); ball(.36, (0, .1, 1.45), HEAD, e, seg=20); CROWD.append(e)
RAIN = [kernel(1.2, 50 + i) for i in range(26)]
# ---------- 1: チケット ----------
box((14, .2, 14), (X1, 5, 7), mat("33285C", .9), bevel=0)
TCOL, TIN = mat("FFD23F", .45, coat=.2), mat("FFF1B8", .5)
def half(q):
    r = empty(); zz = [(0, 1.05), (.16, .7), (-.12, .35), (.14, 0), (-.14, -.35), (.12, -.7), (0, -1.05)]
    prism([(q * 2.15, -1.05), (q * 2.15, -.3), (q * 1.9, 0), (q * 2.15, .3), (q * 2.15, 1.05)] + zz, .16, (0, 0, 0), TCOL, r, .0)
    prism([(q * 1.75, -.82), (q * 1.75, .82)] + [(x + q * .1, z * .78) for x, z in zz], .05, (0, -.09, 0), TIN, r, 0)
    return r
def fixn(o):
    for c in o.children:
        bm = bmesh.new(); bm.from_mesh(c.data); bmesh.ops.recalc_face_normals(bm, faces=bm.faces); bm.to_mesh(c.data); bm.free(); c.data.shade_flat()
HL, HR = half(-1), half(1); fixn(HL); fixn(HR)
TKF = Face(HL, 0, -.17, .18, 2.0, cheeks=False); TKW = [Face(HL, -.95, -.17, .12, 1.25), Face(HR, .95, -.17, .12, 1.25)]
WHOLE = text("映画チケット", .4, (0, -.13, -.6), DARK, HL)
C1, C1B, C1F = cinema(.7); C1.location = (X1 - 1.5, .6, 0)
STU = empty((X1 + 1.55, .6, 0)); STB = empty((0, 0, 0), STU)                           # 映画会社＝カチンコのキャラ
box((2.7, 1.1, 2.0), (0, 0, 1.05), mat("3C4B7A", .5), STB, .1); CLAP = empty((-1.35, 0, 2.15), STB); box((2.7, 1.1, .4), (1.35, 0, .22), W_, CLAP, .05)
for i in range(4): prism([(-.22, -.19), (.08, -.19), (.26, .19), (-.04, .19)], .06, (.4 + i * .66, -.56, .22), DARK, CLAP, 0)
STF = Face(STB, 0, -.58, 1.2, 1.8)
# ---------- 2: 家賃・人件費 ----------
box((14, .2, 14), (X2, 5, 7), mat("1E2A4F", .9), bevel=0)
C2, C2B, C2F = cinema(1.0); C2.location = (X2, .3, 0)
def weight(s, w):
    r = empty(); prism([(-w / 2 - .2, -.55), (w / 2 + .2, -.55), (w / 2, .55), (-w / 2, .55)], 1.3, (0, 0, 0), mat("4A4F66", .4, .5), r, .08); cyl(.24, .5, (0, 0, .72), mat("33384C", .4, .5), r, .05)
    text(s, .8, (0, -.72, -.02), W_, r); return r
WT = [weight("家賃", 2.0), weight("人件費", 2.7)]
DUST = [ball(.3, HIDE, SMOKE, seg=14) for _ in range(12)]
# ---------- 3: 登場 ----------
box((14, .2, 14), (X3, 6, 7), mat("4A1230", .9), bevel=0)
H3, H3B, H3F, H3A, H3C = bucket(1.35, True)
RAY = [box((.35, .05, 9), (0, 0, 0), mat("FFB531", .6, emit=1.1), bevel=0) for _ in range(14)]
POP = [kernel(1.5, 90 + i) for i in range(34)]
cyl(2.2, .6, (X3, 0, .3), DARK, None, .1, v=48); cyl(2.24, .12, (X3, 0, .6), GOLD, None, .03, v=48)
# ---------- 4: お金の流れ ----------
box((14, .2, 14), (X4, 5, 7), mat("3A2A6B", .9), bevel=0)
C4, C4B, C4F = cinema(.76); C4.location = (X4 + 1.45, .9, 0)
H4, H4B, H4F, H4A, _ = bucket(.9); H4.location = (X4 - 1.6, .2, 0)
CN = [coin(.36, *((GREY, mat("6C718A", .5)) if i in (2, 8) else (GOLD, RIM))) for i in range(16)]
BAG = empty((X4 - 1.6, -2.1, 0)); box((1.5, .8, .6), (0, 0, .3), GREY, BAG, .1); text("原価", .42, (0, -.42, .3), W_, BAG)

# ---------- 光 ----------
bg.inputs[0].default_value = (.35, .4, .75, 1); bg.inputs[1].default_value = .28
def alight(loc, tg, size, power, col): area(loc, tg, size, power, col); return sc.collection.objects[-1]
KEY, FILL, BACK = alight((-4, -9, 9), (0, 0, 2), 3.5, 900, (1, .9, .75)), alight((6, -10, 5), (0, 0, 2.5), 5, 260, (.6, .7, 1)), alight((3, 3.5, 9), (0, 0, 2), 3, 700, (1, .55, .35))
OFF = [o.location.copy() for o in (KEY, FILL, BACK)]
sl = bpy.data.lights.new("s", "SPOT"); sl.spot_size = .42; sl.spot_blend = .35; sl.color = (1, .93, .78); sl.shadow_soft_size = .3
SP = bpy.data.objects.new("s", sl); sc.collection.objects.link(SP); SP.location = (0, -4.5, 13); SP.rotation_euler = (Vector((0, 0, 1.6)) - Vector(SP.location)).to_track_quat("-Z", "Y").to_euler()

s0, d0, s1, d1, s2, d2, s3, d3, s4, d4, s5, d5, s6, d6 = [v for p in zip(S, D) for v in p]
CUT = [s1 - .22, s3 - .22, s4 - .22, s5 - .22, s6 - .2]                                      # 予告編なので場面はスパッと切り替える
RIP = s2 + .05; HIT = [s3 + d3 * .3, s3 + d3 * .52]; RISE = s4 + d4 * .7; FLOW = s5 + .15; SHOW = s6 + d6 * .5
json.dump(dict(cut=CUT, rip=RIP, hit=HIT, rise=RISE, flow=FLOW, show=SHOW), open(f"{W}/events.json", "w"))
def shake(t, a, k=.22): v = t - a; return k * math.exp(-v * 7) * math.sin(v * 55) if 0 <= v < .8 else 0
def pos(o, on, p): o.location = p if on else HIDE

def update(t):
    n = sum(t >= c for c in CUT); u = t - ([0] + CUT)[n]; X = [0, X1, X2, X3, X4, 0][n]
    # カメラ：場面ごとにゆっくり寄る
    end = 1 - ease(t, END - 1.0, 1.0)                                                       # 最後は最初の画に戻る
    if n == 0: tg, ps = (0, 0, 2.7), (0, -14.2 + .45 * u, 3.3)
    elif n == 1: tg, ps = (X1, 0, 2.3), (X1, -13.6 + .12 * u, 3.6)
    elif n == 2: tg, ps = (X2, 0, 2.4), (X2 + .3 * u - .5, -14.2 + .2 * u, 2.6)
    elif n == 3: tg, ps = (X3, 0, 2.6 + .3 * ease(t, RISE, .3)), (X3, mix((-10.4,), (-13.2,), ease(t, RISE, .3))[0], 1.5)
    elif n == 4: tg, ps = (X4, 0, 1.7), (X4, -14.2 + .15 * u, 3.6)
    else: tg, ps = (0, 0, 2.7 + .5 * end), (0, -14.2 - 1.6 * end * (1 - .1 * u), 3.3 + .5 * end)
    dz = shake(t, RIP) + sum(shake(t, h, .35) for h in HIT) + shake(t, RISE, .3)
    look((tg[0], tg[1], tg[2] + dz), (ps[0] + dz * .4, ps[1], ps[2] + dz))
    # 光
    for o, l in zip((KEY, FILL, BACK), OFF): o.location = (l.x + X, l.y, l.z)
    st = n in (0, 5); up = ease(t, SHOW, .4) * end if n == 5 else 0
    dark3 = n == 3 and t < RISE
    KEY.data.energy = 150 + 650 * up if st else 40 if dark3 else 950
    FILL.data.energy = 90 + 200 * up if st else 60 if dark3 else 330
    BACK.data.energy = 500 if st else 1300 if dark3 else 700
    fl = 1 if n == 5 or u > .4 else (.55 if u < .1 else 1 if u < .2 else .7)
    sl.energy = 9000 * fl if st else 0; BMS.default_value = .13 * fl if st else 0
    # 舞台の主役
    pos(HERO, st, (0, 0, .55 + (hop(t, SHOW, .45, .7) if n == 5 else 0)))
    HB.rotation_euler = (0, .035 * math.sin((t - (END if n == 5 else 0)) * 2.4), 0); HF.set(t, ph=1)
    j = up if n == 5 else 0
    for q, a in zip((-1, 1), HA): a.rotation_euler = (0, -q * (2.3 * j + .25 * j * math.sin(t * 9)), 0)
    HC.rotation_euler = (.12 + .07 * math.sin((t - (END if n == 5 else 0)) * 3), 0, 0)
    for i, e in enumerate(CROWD): e.location.z = (-.35 if i < 5 else -.9) + (.16 * abs(math.sin(t * 7 + i * 1.3)) * up if st else 0)
    for i, o in enumerate(RAIN):
        v = t - SHOW - (i * .37 % 1.0) * 1.1; a = i * 2.4
        pos(o, n == 5 and 0 < v < 2.2 and up > .02, (1.2 * math.cos(a) * (.6 + v) * 1.5, -.5 + 1.0 * math.sin(a) * (1 + v), 3.2 + 5.2 * v - 4.4 * v * v)); o.rotation_euler = (v * 5, i, v * 3)
        if end < 1: o.scale = (max(.001, end),) * 3
        else: o.scale = (1, 1, 1)
    # チケット
    on = n == 1; rp = t >= RIP; g = ease(t, RIP + .3, .7)
    k = back(t, CUT[0], .35) if on else 1; C1.scale = STU.scale = (.7,) * 3; zc = 5.0 + .08 * math.sin(t * 3)
    jt = .05 * math.sin(t * 40) * ease(t, s1 + d1 * .5, .8) if not rp else 0
    sp = .35 * ease(t, RIP, .15)
    HL.location = mix((X1 + jt - sp, -.3, zc), (X1 - .8, -.9, 3.75), g) if on else HIDE; HR.location = mix((X1 + jt + sp, -.3, zc), (X1 + .85, -.9, 3.05), g) if on else HIDE
    HL.rotation_euler = (0, -.22 * ease(t, RIP, .15) * (1 - g) + .04 * math.sin(t * 3) * (not rp), 0); HR.rotation_euler = (0, .22 * ease(t, RIP, .15) * (1 - g) + .04 * math.sin(t * 3) * (not rp), 0)
    for h in (HL, HR): h.scale = (k * (.9 - .28 * g),) * 3
    if on:                                                   # 裂けた後は、半分ずつに顔をつける
        TKF.set(t, t > s1 + d1 * .45)
        for o in TKF.eyes + TKF.m: o.hide_render = rp or o.hide_render if o in TKF.m else rp
        for f in TKW:
            f.set(t, True)
            for o in f.eyes: o.hide_render = not rp
            for o in f.m: o.hide_render = o.hide_render or not rp
        for o in CHEEK: o.hide_render = not rp
        WHOLE.hide_render = rp
        for r_ in GLINT: r_.hide_render = r_ in GLINT[:2] and rp or r_ in GLINT[2:] and not rp
    C1F.set(t, t > RIP, 1); STF.set(t, ph=2); C1B.scale = (1, 1, 1 + .03 * math.sin(t * 5)); STB.location.z = hop(t, RIP + 1.0, .4, .4)
    CLAP.rotation_euler = (0, -.45 * abs(math.sin(math.pi * cl((t - RIP - .8) / .5))) - .12, 0)
    # 重い支払い
    sq = sum(.16 * ease(t, h, .1) - .06 * ease(t, h + .12, .25) for h in HIT); C2B.scale = (1 + sq * .7, 1, 1 - sq * 1.25); C2F.set(t, True)
    C2B.rotation_euler = (0, .02 * math.sin(t * 30) * (t > HIT[0]), 0); top = 3.72 * (1 - sq * 1.25)
    for i, (o, h) in enumerate(zip(WT, HIT)):
        q = cl((t - h + .35) / .35); pos(o, n == 2 and q > 0, (X2 + (-.15, .2)[i], -.1, top + .6 + i * 1.32 + 7 * (1 - q * q))); o.rotation_euler = (0, (-.05, .07)[i], 0)
    for i, o in enumerate(DUST):
        h = HIT[i // 6]; v = (t - h) / .6; q = -1 if i % 2 else 1; pos(o, 0 < v < 1 and n == 2, (X2 + q * (1.9 + 1.8 * v + .2 * (i % 3)), -.9, .25 + .5 * (i % 3) * v)); o.scale = (max(.01, math.sin(math.pi * cl(v))) * 1.4,) * 3
    # 登場
    e = back(t, RISE - .12, .4) if t > RISE - .12 else 0
    pos(H3, n == 3, (X3, 0, mix((-3.9,), (.62,), e)[0])); H3F.set(t); H3B.rotation_euler = (0, 0, 0)
    for q, a in zip((-1, 1), H3A): a.rotation_euler = (0, -q * 2.5 * ease(t, RISE + .15, .3), 0)
    H3C.rotation_euler = (.35 + .2 * math.sin(t * 6), 0, .08 * math.sin(t * 5))
    for i, o in enumerate(RAY):
        an = i * 2 * math.pi / 14 + t * .25; k = ease(t, RISE, .25); pos(o, n == 3 and k > 0, (X3 + 5.6 * math.cos(an), 4.5, 3 + 5.6 * math.sin(an))); o.rotation_euler = (0, math.pi / 2 - an, 0); o.scale = (1, 1, max(.01, k))
    for i, o in enumerate(POP):
        v = t - RISE - .02 * (i % 5); a = i * 2.4
        if n == 3 and i < 5 and t < RISE:                     # 登場の前ぶれ：舞台でポップコーンが跳ね出す
            w = t - CUT[2] - .15 - i * .28; pos(o, w > 0, (X3 - 1.1 + i * .55, -.6 - .3 * (i % 2), .85 + 1.3 * abs(math.sin(w * 7)) * math.exp(-.5 * w))); o.rotation_euler = (w * 4, i, 0); continue
        pos(o, n == 3 and v > 0, (X3 + math.cos(a) * (1 + i % 4) * 1.35 * v ** .7, -1 + 1.6 * math.sin(a) * v, 2.8 + (7.5 + i % 5) * v - 7.5 * v * v)); o.rotation_euler = (v * 6, i, v * 4)
    # お金の流れ
    H4F.set(t, ph=1); C4F.set(t, ph=2); H4B.location.z = .1 * abs(math.sin(t * 5)); got = 0
    for q, a in zip((-1, 1), H4A): a.rotation_euler = (0, -q * (1.2 + .4 * math.sin(t * 8)), 0)
    for i, o in enumerate(CN):
        a = FLOW + i * .165; v = cl((t - a) / .55); p0 = (X4 - 1.6, -.9, 2.6)
        p1 = (X4 - 1.6, -2.1, .75) if i in (2, 8) else (X4 + 1.45, .2, 3.1)
        x, y, z = mix(p0, p1, v); pos(o, n == 4 and 0 < v < 1, (x, y - .8 * math.sin(math.pi * v), z + (1.0 if i in (2, 8) else 1.9) * math.sin(math.pi * v))); o.rotation_euler = (math.pi / 2 + .3, 0, t * 6)
        if i not in (2, 8): got += .07 * math.sin(math.pi * cl((t - a - .5) / .25))
    C4B.scale = (1 - got * .4, 1, 1 + got)
# チケットの顔の部品（ほっぺ・目の光）をまとめて出し入れする
CHEEK = [o for h in (HL, HR) for o in h.children if o.data and o.data.materials and o.data.materials[0] == PINK]
GLINT = [c for f in [TKF] + TKW for e in f.eyes for c in e.children]

run(update, dict(cin=(X1 - 1.5, -.5, 0), stu=(X1 + 1.55, -.5, 0), c4=(X4 + 1.45, 0, 0), h4=(X4 - 1.6, 0, 3.6), bag=(X4 - 1.6, -2.5, 0), hero=(0, 0, 4)))
