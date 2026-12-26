"""浮いている麺の正体はカップめん。工場で失敗→ふとんで天井が回る→カップをかぶせる"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../common"))
from kit import *
import bmesh

NOO, NOD = mat("FFD15C", .55, coat=.2), mat("F0A92E", .6)
CUPW, TEAL, RED, NAVY = mat("FFFDF7", .4, coat=.3), mat("14B8A6", .4, coat=.4), mat("FF5A4F", .4, coat=.4), mat("22304F", .5)
GREY, ORG, GRN, PNK = mat("AEB9CC", .35, .3), mat("FF8A1F", .4, coat=.3), mat("4CB944", .45), mat("FF9A8B", .45)
YEL, SK, DARK = mat("FFE03A", .4, emit=1.2), mat("FFCF9E", .5), mat("1B1640", .9)
FX, BX = 22, 46                                            # 工場・寝室の場所
box((120, .2, 80), (20, 8, 0), mat("7CC4FF", .9), bevel=0)
FLM = box((16, 30, .4), (0, 0, -.2), mat("FFE3B8", .8), bevel=0); box((28, 30, .4), (22, 0, -1.4), mat("FFE3B8", .8), bevel=0)
CUR = empty(); box((16, .2, 60), (0, 6, 0), DARK, CUR, 0)
for i in range(46): ball(random.choice((.03, .045, .07)), (random.uniform(-4, 4), 5.7, random.uniform(-5, 9)), mat("FFF6C9", .5, emit=2.5), CUR, seg=8)

def lathe(prof, a0, a1, m, parent, n=36):
    """輪郭（r,z）を回した立体。半分だけ作ると断面が見える"""
    full = a1 - a0 > 6.28; k = n if full else n + 1; q = len(prof)
    vs = [(r * math.cos(a0 + (a1 - a0) * i / n), r * math.sin(a0 + (a1 - a0) * i / n), z) for i in range(k) for r, z in prof]
    fs = [(i * q + j, ((i + 1) % k) * q + j, ((i + 1) % k) * q + (j + 1) % q, i * q + (j + 1) % q) for i in range(n) for j in range(q)]
    if not full: fs += [tuple(range(q)), tuple(range((k - 1) * q, k * q))]
    me = bpy.data.meshes.new("l"); b = bmesh.new(); vv = [b.verts.new(v) for v in vs]
    for f in fs: b.faces.new([vv[i] for i in f])
    bmesh.ops.recalc_face_normals(b, faces=b.faces); b.to_mesh(me); b.free()
    o = bpy.data.objects.new("l", me); sc.collection.objects.link(o); fin(o, m, parent)
    e = o.modifiers.new("e", "EDGE_SPLIT"); e.split_angle = .6
    return o
rad = lambda z: 1.0 + .45 * z / 3
def shell(a0, a1, parent):
    lathe([(.02, 0), (1.0, 0), (1.45, 3), (1.54, 3), (1.54, 3.1), (1.37, 3.1), (.9, .1), (.02, .1)], a0, a1, CUPW, parent)
    for z0, z1, m in ((.35, .75, TEAL), (2.35, 2.75, TEAL), (2.2, 2.28, RED), (.82, .9, RED)): lathe([(rad(z0) + .0, z0), (rad(z0) + .03, z0), (rad(z1) + .03, z1), (rad(z1), z1)], a0, a1, m, parent)
def cup():
    r = empty(); shell(0, math.pi, r); return r

def noodle():
    """中心が原点。上が広い円すい台に、ちぢれ麺を巻く"""
    r = empty(); lathe([(.02, -.75), (.98, -.75), (1.2, .75), (.02, .75)], 0, 2 * math.pi, NOD, r)
    for j in range(9):
        z = -.66 + j * .165; b = 1.0 + .22 * (z + .75) / 1.5; ph = j * 1.3
        line([((b + .035 * math.cos(14 * a + ph)) * math.cos(a), (b + .035 * math.cos(14 * a + ph)) * math.sin(a), z + .05 * math.sin(14 * a + ph)) for a in [2 * math.pi * i / 168 for i in range(169)]], .062, NOO, r)
    for s in (1, -1):
        for j in range(5):
            b = .2 + j * (.24 if s > 0 else .19)
            line([((b + .05 * math.cos(9 * a + j)) * math.cos(a), (b + .05 * math.cos(9 * a + j)) * math.sin(a), s * .78 + .03 * math.sin(9 * a)) for a in [2 * math.pi * i / 80 for i in range(81)]], .062, NOO, r)
    return r, Face(r, 0, -1.17, .12, 2.1)

# 主役（冒頭・種明かし・最後）
MN, MNF = noodle(); MC = empty(); shell(0, math.pi, MC); MF = empty(); shell(math.pi, 2 * math.pi, MF)
cyl(.78, .1, (0, -1.3, 1.5), RED, MF, rot=(math.pi / 2 - .15, 0, 0)); cyl(.68, .12, (0, -1.31, 1.5), CUPW, MF, rot=(math.pi / 2 - .15, 0, 0)); text("めん", .62, (0, -1.4, 1.5), RED, MF, (math.pi / 2 - .15, 0, 0))
LID = empty(); cyl(1.56, .05, (0, 0, 0), CUPW, LID); cyl(1.2, .06, (0, 0, .01), TEAL, LID); cyl(1.0, .07, (0, 0, .012), CUPW, LID); box((.5, .5, .05), (0, -1.6, 0), CUPW, LID, .02)
GAP = empty(); line([(0, 0, .16), (0, 0, .68)], .055, YEL, GAP)
for z, s in ((.16, 1), (.68, -1)): line([(-.16, 0, z + .16 * s), (0, 0, z), (.16, 0, z + .16 * s)], .055, YEL, GAP)
# 具材
def egg(): r = empty(); [ball(.17, p, mat("FFE27A", .5), r, seg=12) for p in ((0, 0, 0), (.16, .05, .03), (-.12, .08, .06), (.03, -.05, .12))]; return r
def ring():
    r = empty(); bpy.ops.mesh.primitive_torus_add(major_radius=.17, minor_radius=.055, major_segments=20, minor_segments=8); fin(bpy.context.object, GRN, r); return r
def ebi():
    r = empty(); [ball(.13 - i * .012, (.2 * math.cos(i * .62), 0, .2 * math.sin(i * .62)), PNK if i % 2 else mat("FFD9CF", .5), r, seg=12) for i in range(7)]; return r
GU = [k() for k in (egg, ring, ebi, ring, egg, ebi, ring)]

# 工場
box((26, 3.6, .5), (FX, 0, -.27), NAVY, bevel=.12); box((26.2, .2, .3), (FX, -1.85, -.25), ORG, bevel=.05); [box((.4, .4, 1.2), (FX + x, -1.2, -.9), GREY) for x in (-6, -2, 2, 6)]
RIB = [box((.1, 3.5, .04), (0, 0, 0), GREY, bevel=0) for _ in range(20)]
box((26, .4, .5), (FX, .6, 8.2), ORG, bevel=.08)
ARM = empty(); cyl(.13, 6, (0, .3, 3.9), GREY, ARM); box((1.5, .6, .4), (0, .3, .95), RED, ARM, .1); CLAW = []
for q in (-1, 1):
    c = empty((q * .7, .3, .85), ARM); CLAW.append(c); box((.16, .4, 1.2), (q * .62, 0, -.5), GREY, c, .05); box((.75, .4, .16), (q * .3, 0, .05), GREY, c, .05)
TRY = [(cup(), *noodle()) for _ in range(3)]
PED = cyl(.95, .75, HIDE, ORG, bevel=.06)
SET = []
for i in range(3):
    g = empty(); c = cup(); c.parent = g; c.location = (0, 0, -1.5); n, f = noodle(); n.parent = g; SET.append((g, c, n, f))

# 寝室：天井から見おろした絵（壁に立てて作る）
box((22, .2, 34), (BX, 2, 3), mat("8DB580", .8), bevel=0)
for x in (-9, -6, -3, 0, 3, 6, 9): box((.12, .1, 34), (BX + x, 1.88, 3), mat("4E6E4A", .7), bevel=0)
box((3.7, .5, 6.4), (BX, 1.6, 2.1), WHITE, bevel=.2); box((2.3, .5, 1.3), (BX, 1.2, 4.35), CUPW, bevel=.22)
MAN = empty((BX, .55, 4.3)); ball(.8, (0, 0, 0), SK, MAN, seg=36); ball(.84, (0, .14, .16), mat("6E6A72", .6), MAN, (1, .95, .95), 32); IF = Face(MAN, 0, -.72, -.08, 1.8)
box((3.4, .9, 4.4), (BX, 1.0, 1.0), mat("4D6BE0", .7), bevel=.35); box((3.45, .95, .7), (BX, .98, 2.95), WHITE, bevel=.3)
for i in range(3):
    for j in range(4): ball(.14, (BX - 1 + i + (j % 2) * .3, .56, -.6 + j * .9), mat("9DB0FF", .7), None, (1, .3, 1), 12)
[ball(.24, (BX + q * .75, .4, 3.2), SK, seg=16) for q in (-1, 1)]
BULB = empty(); ball(.42, (0, 0, 0), YEL, BULB); cyl(.2, .3, (0, 0, -.48), GREY, BULB)
for i in range(8): a = i * math.pi / 4; line([(.6 * math.cos(a), 0, .6 * math.sin(a)), (.85 * math.cos(a), 0, .85 * math.sin(a))], .05, YEL, BULB)

area((-5, -9, 11), (0, 0, 1.5), 4, 950, (1, .95, .88)); area((5, -9, 4), (0, 0, 1.5), 4, 380, (.88, .93, 1))
area((FX - 5, -10, 11), (FX, 0, 2), 5, 1150, (1, .96, .9)); area((FX + 6, -10, 5), (FX, 0, 2), 5, 480, (.88, .93, 1)); area((BX - 3, -10, 9), (BX, 0, 3), 5, 1150, (1, .93, .82))

# ---------- 時間割 ----------
OUT = S[1] + .1; OPEN = S[1] + D[1] * .5; GO = S[2] - .15
DR = [S[2] + D[2] * .5, S[3] + .35, S[3] + 1.2]; SH = [S[3] - .2, S[3] + .75]
BED = S[3] + D[3] * .42; ROLL = S[3] + D[3] - .55; BACK = S[4] - .1
COV = S[4] + D[4] * .62; FLIP = S[5] + .3; LAND = FLIP + .6; MORE = [LAND + .5, LAND + .85]; AG = S[6] + D[6] * .24; HOME = S[6] + D[6] * .49
json.dump(dict(out=OUT, open=OPEN, dr=DR, bed=BED, roll=ROLL, cov=COV, flip=FLIP, land=LAND, more=MORE, ag=AG, home=HOME), open(f"{W}/events.json", "w"))
C0 = ((0, 0, 1.5), (0, -8.8, 2.7)); C1 = ((0, 0, 1.9), (0, -11.4, 4.3)); C2 = ((0, 0, 1.35), (0, -8.8, 2.9)); F = ((FX, 0, 2.7), (FX, -13.6, 5.2)); B = ((BX, 0, 3.1), (BX, -13.2, 3.1)); F3 = ((FX, 0, 2.0), (FX, -18.6, 6.2))
MOVES = [(OUT, .6, C1), (OPEN, .7, C2), (GO, .5, F), (BED, .4, B), (BACK, .4, F), (LAND + .2, .8, F3), (HOME, .5, C0)]

def update(t):
    look(*cams(t, C0, MOVES)); roll = 2 * math.pi * ease(t, ROLL, BACK + .45 - ROLL)      # 天井がぐるっと回る
    cam.rotation_euler = (cam.rotation_euler.to_matrix() @ __import__("mathutils").Matrix.Rotation(roll, 3, "Z")).to_euler()
    tt = t if t < 15 else t - END; dark = t < OUT + .5 or t > HOME + .1; hm = t > 15
    CUR.location.z = 62 * ease(t, OUT + .1, .45) if not hm else 62 * (1 - ease(t, HOME + .05, .3)); FLM.location.z = -.2 if OUT + .15 < t < HOME + .2 else -60
    # 主役の麺：浮いてゆれる
    fl = 1 - ease(t, OUT, .5) if not hm else 1; MN.location = (0, 0, 1.5 + fl * .14 * math.sin(2 * math.pi * tt / 2.4) + hop(t, OPEN + .5, .4, .15) * 0); MN.rotation_euler = (0, fl * .1 * math.sin(2 * math.pi * tt / 3.1), fl * .2 * math.sin(2 * math.pi * tt / 2.4 + 1)); MNF.set(t, False, 0)
    s = back(t, OUT + .2, .4); on = OUT + .2 < t < GO + .6
    MC.location = (0, 0, 0) if on else HIDE; MC.scale = (max(.01, s),) * 3
    a = ease(t, OUT + .45, .35); b = ease(t, OPEN, .4); MF.location = (7 * b, -7 * (1 - a) - 1.5 * b, 0) if OUT + .45 < t < OPEN + .45 else HIDE
    LID.location = (0, .1 + 1.2 * b, 3.16 + 6 * (1 - a) + 1.3 * b + 5 * ease(t, OPEN + .25, .4)) if OUT + .45 < t < OPEN + .7 else HIDE; LID.rotation_euler = (.9 * b, 0, 0)
    g = back(t, OPEN + 1.15, .3); GAP.location = (0, -1.2, .06 + .03 * math.sin(t * 9)) if OPEN + 1.15 < t < GO + .5 else HIDE; GAP.scale = (max(.01, g),) * 3
    for i, o in enumerate(GU):
        an = 2 * math.pi * (i / 7) + tt * .55; p = (1.72 * math.cos(an), .5 * math.sin(an) + .95, 1.5 + 1.75 * math.sin(an * 1 + i * 2.4))
        q = (.72 * math.cos(i * .9), .72 * math.sin(i * .9) - .1, 2.42); k = ease(t, OUT, .45) if not hm else 0
        o.location = mix(p, q, k); o.rotation_euler = ((1 - k) * tt * .8 + i, (1 - k) * tt + i, 0)
    # 工場：上から落として失敗する
    sh = 4.6 * (ease(t, SH[0], .35) + ease(t, SH[1], .3)); early = GO - .1 < t < BED + .6
    for i, o in enumerate(RIB): o.location = (FX - 10 + (i * 1.0 - sh) % 20, 0, 0)
    act = max([k for k in range(3) if t >= (DR[k] - .75 if k else 0)] or [0])
    for k, (c, n, f) in enumerate(TRY):
        x = FX + 4.6 * k - sh; c.location = (x, 0, 0) if early else HIDE; u = cl((t - DR[k]) / .32) ** 2; w = ease(t, DR[k] + .32, .3); wob = .12 * math.sin((t - DR[k]) * 22) * math.exp(-4 * max(0, t - DR[k] - .32)) * (t > DR[k] + .32)
        z0, z1 = 5.6, (2.55, 3.75, 3.6)[k]; z = z0 + (z1 - z0) * u; nx, ry = x, 0
        if k == 0: z -= .1 * w; ry = .5 * w + wob; nx += .12 * w
        if k == 1: ry = math.pi * ease(t, DR[k] + .05, .3) + .13 * w + wob; z += .05
        if k == 2: v = cl((t - DR[k] - .3) / .6); nx += 2.6 * v; z += 2.2 * v - 5.0 * v * v; ry = 5 * v
        vis = early and (k == act or t > DR[k]) and t > (DR[k] - .75 if k else 0)
        if k and t < DR[k] - .3: z += 5 * (1 - ease(t, DR[k] - .75, .4))
        n.location = (nx, 0, z) if vis else HIDE; n.rotation_euler = (0, ry, 0); f.set(t, t > DR[k] + .1, k)
    # アーム
    if t < BED + .7:
        d = min(DR, key=lambda q: abs(q - t)); op = ease(t, d - .08, .1) if t > d - .1 else 0; h = 5.6 + (5 * (1 - ease(t, d - .75, .4)) if d > DR[0] else 0) + 1.0 * ease(t, d + .1, .3)
    else: op = ease(t, COV + .05, .12); h = 7.4 - 2.9 * ease(t, COV - .35, .35) + 5 * ease(t, COV + .15, .35)
    ARM.location = (FX, 0, h) if GO - .1 < t < HOME + .6 else HIDE
    for q, c in zip((-1, 1), CLAW): c.rotation_euler = (0, -q * .55 * op, 0)
    # ふとん
    MAN.rotation_euler = (0, .12 * math.sin(t * 5), .15 * math.sin(t * 3)); IF.set(t, t < ROLL, 1); g = back(t, ROLL - .1, .3); BULB.location = (BX, .3, 6.1) if ROLL - .1 < t < BACK + .6 else HIDE; BULB.scale = (max(.01, g),) * 3
    # 逆転：麺を伏せて、カップをかぶせて、ひっくり返す
    late = BACK - .1 < t < HOME + .6; PED.location = (FX, 0, .375 - 1.2 * ease(t, FLIP, .2)) if late and t < FLIP + .3 else HIDE
    for i, (g, c, n, f) in enumerate(SET):
        if i == 0: fl_ = [FLIP, AG]; x = FX; ok = late
        else: fl_ = [MORE[i - 1], AG + .18 * i]; x = FX + (-3.15 if i == 1 else 3.15); ok = late and t > MORE[i - 1] - .05
        a0 = fl_[0]; p = ease(t, a0, .55); q = ease(t, fl_[1], .6); lift = 1.9 * (math.sin(math.pi * cl((t - a0) / .55)) + .75 * math.sin(math.pi * cl((t - fl_[1]) / .6)))
        if i: lift += 5 * (1 - ease(t, a0, .5))
        g.location = (x, 0, 1.5 + lift) if ok else HIDE; g.rotation_euler = (0, math.pi * (1 + p) + 2 * math.pi * q, 0)
        c.location = (0, 0, -1.5 - (0 if i else 7.4 - 4.5 + 0) * (1 - ease(t, COV - .35, .35)) * (i == 0)); f.set(t, False, i)

run(update, dict(gap=(0, -.7, .45), cup=(FX, 0, 4.2), bulb=(BX, 0, 6.6), main=(0, 0, 3.4)))
