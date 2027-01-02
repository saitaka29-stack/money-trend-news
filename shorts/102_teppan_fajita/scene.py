"""鉄板のジュー音。熱い鉄板キャラが客席を通ると、みんなが振り向き、注文の札が次々に上がる"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../common"))
from kit import *

WOOD, DWOOD, IRON, IRON2 = mat("D98E4A", .5, coat=.3), mat("8A4B2A", .5, coat=.2), mat("3A3D49", .35, .3, coat=.3), mat("565B6B", .35, .3)
WALL, TEAL, CREAM = mat("FFC46B", .85), mat("1FA99B", .6), mat("FFF4E0", .5)
STEEL, WHT = mat("D5DAE2", .25, 1), mat("FFFFFF", .4, coat=.3)
def smoke(a):
    """ふちがやわらかい半透明の湯気"""
    m = bpy.data.materials.new("smoke"); m.use_nodes = True; nt = m.node_tree; b = next(n for n in nt.nodes if n.type == "BSDF_PRINCIPLED")
    b.inputs["Base Color"].default_value = b.inputs["Emission Color"].default_value = (1, .97, .92, 1); b.inputs["Emission Strength"].default_value = .55; b.inputs["Roughness"].default_value = 1
    w = nt.nodes.new("ShaderNodeLayerWeight"); w.inputs[0].default_value = .5
    c = nt.nodes.new("ShaderNodeMath"); c.operation = "SUBTRACT"; c.inputs[0].default_value = 1; nt.links.new(w.outputs["Facing"], c.inputs[1])
    e = nt.nodes.new("ShaderNodeMath"); e.operation = "POWER"; e.inputs[1].default_value = 1.6; nt.links.new(c.outputs[0], e.inputs[0])
    d = nt.nodes.new("ShaderNodeMath"); d.operation = "MULTIPLY"; d.inputs[1].default_value = a; nt.links.new(e.outputs[0], d.inputs[0]); nt.links.new(d.outputs[0], b.inputs["Alpha"])
    return m
SMOKE = smoke(.5)
SK = [mat(c, .5) for c in ("FFCF9E", "F0B27A", "B9784A")]
CL = [mat(c, .55) for c in ("3A86FF", "FF5A8A", "8338EC", "2EC4B6", "FF7F11", "7BC950", "FFD23F", "E8364F")]

# ---------- 店 ----------
box((60, 70, .3), (0, 10, -.15), mat("C9703F", .55, coat=.2), bevel=0)
for i in range(-7, 8): box((.03, 40, .01), (i * .9, 10, .004), mat("A85A30", .7), bevel=0)
box((2.0, 26, .03), (0, 3.5, .01), mat("E8364F", .8), bevel=0)
for q in (-1, 1): box((.14, 26, .035), (q * .9, 3.5, .012), mat("FFD23F", .7), bevel=0)
box((26, .3, 14), (0, 16.6, 7), WALL, bevel=0); box((26, .36, 1.9), (0, 16.55, .95), TEAL, bevel=0)
for x in (-5.6, 5.6): box((2.4, .2, 2.6), (x, 16.4, 4.6), DWOOD); box((2.0, .25, 2.2), (x, 16.38, 4.6), mat("8FD8FF", .4, emit=.5))
FLAG = [mat(c, .6, emit=.15) for c in ("FF5A5F", "FFD23F", "2EC4B6", "FF8FAB", "3A86FF")]
for r_, (y, z) in enumerate(((3.5, 7.0), (9.5, 7.4))):
    for i in range(17): x = -6 + i * .75; prism([(-.3, 0), (.3, 0), (0, -.62)], .03, (x, y, z + .03 * (x * x) * .5 - .3), FLAG[(i + r_) % 5], None, .01)
# 厨房の入口とコンロ
box((7.6, 1.3, 1.15), (0, 13.9, .57), TEAL, bevel=.06); box((7.9, 1.5, .14), (0, 13.9, 1.2), STEEL, bevel=.04)
BURN = [-2.3, -1.15, 0, 1.15, 2.3]; FIRE = []
for x in BURN:
    cyl(.42, .08, (x, 13.6, 1.3), IRON2); e = empty((x, 13.6, 1.32)); FIRE.append(e)
    for k in range(8): a = k * math.pi / 4; ball(.07, (.34 * math.cos(a), .34 * math.sin(a), .06), mat("4FA8FF" if k % 2 else "FF8A1F", .4, emit=2.5), e, (.8, .8, 1.9), 10)

def food(r, z=0):
    """肉・ピーマン・玉ねぎ"""
    R = random.Random(7); o = []
    for i in range(30):
        a = i * 2.4; q = .84 * math.sqrt((i + .5) / 30); c = ("7A3B1E", "8F4A25", "3FB04A", "F23B3B", "FFD23F", "7A3B1E", "FFF1D0")[i % 7]
        b = box((.54, .17, .14), (1.15 * q * math.cos(a), .62 * q * math.sin(a), z + .1 + .24 * (1 - q) + .02 * (i % 3)), mat(c, .3, coat=.6), r, .05); b.rotation_euler = (R.uniform(-.3, .3), R.uniform(-.3, .3), R.uniform(0, 3)); o.append(b)
    return o
def pan(full=True):
    r = empty(); b = empty((0, 0, 0), r)
    ball(1, (0, 0, .17), WOOD, b, (1.42, .98, .17), 40)                          # 木の台
    ball(1, (0, 0, .5), IRON, b, (1.2, .8, .42), 48); cyl(1, .1, (0, 0, .72), IRON2, b, .03, v=48).scale = (1.22, .82, 1); cyl(1, .1, (0, 0, .75), IRON, b, .02, v=48).scale = (1.08, .7, 1)
    for q in (-1, 1): box((.42, .34, .12), (q * 1.33, 0, .68), IRON2, b, .05)
    fo = food(b, .74); f = Face(b, 0, -.79, .48, 1.15, ink=WHITE)
    for e in f.eyes: ball(.045, (0, -.055, 0), EYE, e, seg=12)
    return r, b, f, fo
PAN, PB, PF, PFO = pan()
SUBS = []
for x in BURN: r, b, f, fo = pan(); r.scale = (.43,) * 3; SUBS.append((r, b, f, x))
PUFF = [ball(.34, (0, 0, 0), SMOKE, seg=24) for _ in range(22)]; PUF2 = [ball(.17, (0, 0, 0), SMOKE, seg=20) for _ in range(25)]
DROP = [ball(.035, (0, 0, 0), mat("FFE9A8", .2, emit=1.2), seg=8) for _ in range(16)]
LEGS = [ball(.17, (q * .45, -.1, 0), IRON2, PAN, (1, 1.3, .7), 14) for q in (-1, 1)]

# ---------- お客さん ----------
def man(i, chef=False):
    r = empty(); c = WHT if chef else CL[i % 8]
    ball(.5, (0, 0, .55), c, r, (1, .85, 1.2), 24); h = empty((0, 0, 1.45), r)
    ball(.46, (0, 0, 0), SK[i % 3], h, seg=28); ball(.49, (0, .07, .11), mat(("5B3A29", "2B2233", "C77A35", "F2C14E")[i % 4], .6), h, (1, .97, .92), 28); f = Face(h, 0, -.42, -.03, 1.05)
    if chef: cyl(.36, .3, (0, .03, .55), WHT, h); [ball(.27, (.24 * math.cos(a * 1.57), .03 + .24 * math.sin(a * 1.57), .8), WHT, h, seg=16) for a in range(4)]
    arm = empty((.48, -.1, .8), r); line([(0, 0, 0), (.12, -.1, .42)], .1, c, arm); ball(.13, (.14, -.12, .52), SK[i % 3], arm, seg=12)
    return r, h, f, arm
def board(s, m, w=1.5):
    r = empty(); box((w, .1, .72), (0, 0, .36), WHT, r, .1); box((w - .12, .1, .6), (0, -.02, .36), m, r, .08); text(s, .4, (0, -.09, .36), WHITE, r); return r
TBL, GUEST = [], []
YS = (1.2, 4.4, 7.6, 10.8)
for j, y in enumerate(YS):
    for q in (-1, 1):
        x = q * 2.75; cyl(.8, .1, (x, y, .78), WOOD, v=36); cyl(.1, .75, (x, y, .38), DWOOD, v=16); cyl(.4, .06, (x, y, .03), DWOOD, v=24)
        cyl(.3, .04, (x - q * .25, y - .25, .86), WHT, v=24); cyl(.12, .3, (x + .1, y + .2, .98), mat("FFB400", .2, coat=1), v=16)
        for k, (dx, dy) in enumerate(((q * .78, .25), (-q * .3, .95))):
            g = man(j * 4 + (q > 0) * 2 + k * 3); g[0].location = (x + dx, y + dy, .12); n = len(GUEST)
            bd = board("注文!", mat(("E8364F", "1FA99B", "FF7F11")[n % 3], .5, emit=.25)) if k == 0 else None
            GUEST.append((g, Vector((x + dx, y + dy, 0)), bd, j, q, k))
CHEF = man(0, True); CHEF[0].location = (0, 15.1, .55)
# チラシ
FL = []
for i in range(7):
    e = empty(); box((1.0, .04, 1.35), (0, 0, 0), WHT, e, .02); box((.86, .05, .36), (0, -.01, .4), CL[i], e, .01); text("チラシ", .22, (0, -.05, .41), WHITE, e); f = Face(e, 0, -.05, -.08, .95); FL.append((e, f))

area((-5, -6, 12), (0, 2, 0), 5, 1250, (1, .93, .82)); area((6, 1, 9), (0, 5, 0), 5, 650, (1, .9, .85)); area((0, 9, 9), (0, 13.6, 1), 4, 520, (1, .9, .78)); area((0, -6, 3), (0, 0, .8), 3, 110, (1, .85, .7))

# ---------- 動き ----------
CC = ((0, 0, 1.35), (0, -6.9, 3.6)); CT = ((0, 0, .72), (0, -5.1, 3.9)); CW = ((0, 5.2, .5), (0, -10.8, 9.6)); CA = ((0, 6.2, .2), (0, -8.2, 11.6)); CK = ((0, 13.9, 1.35), (0, 3.6, 4.6))
GO = S[3] + .1; ARR = S[4] - .1                          # 奥から手前へ客席を通る
ORD = S[4] + D[4] * .1; KIT = S[5] - .15; LIT = S[5] + D[5] * .5; BACK = S[6] - .1
ORDT = [ORD + .22 * i for i in range(8)]; FIRET = [LIT + .28 * i for i in range(5)]; FLY_IN = S[6] + .25; HIT = S[6] + D[6] * .56
CUT = S[2] - .17
def camera(t):
    if t < CUT: return cams(t, CC, [(S[1] - .1, .7, CT)])
    if t < KIT: return cams(t, CW, [(S[4] - .1, .9, CA)])
    if t < BACK: return cams(t, CK, [(LIT - .2, 1.6, ((0, 13.9, 1.45), (0, 2.4, 5.2)))])
    return cams(t, ((0, 0, 1.35), (0, -8.6, 4.0)), [(HIT, 1.2, CC)])
json.dump(dict(cut=CUT, go=GO, arr=ARR, order=ORDT, kit=KIT, fire=FIRET, back=BACK, hit=HIT), open(f"{W}/events.json", "w"))

def update(t):
    look(*camera(t)); u = t - END if t > BACK else t
    # 鉄板
    if t < CUT or t > BACK: p = (0, 0, 0)
    elif t < KIT: p = (0, 12.0 - 10.4 * (.12 * ease(t, CUT + .3, 1.2) + .88 * cl((t - GO) / (ARR - GO))), 0)
    else: p = HIDE
    mv = CUT + .3 < t < ARR and (t < CUT + 1.5 or t > GO); st = abs(math.sin(t * 10)) if mv else abs(math.sin(u * 5.2)) * .35
    k = 1.0 if t < CUT or t > BACK else .92
    PAN.location = p; PAN.scale = (k,) * 3; PB.location.z = .1 + .2 * st + (hop(t, HIT, .5, .6) if t > BACK else 0); PB.rotation_euler = (0, .05 * math.sin(t * 10) if mv else .03 * math.sin(u * 9), 0); PF.set(t)
    for i, f in enumerate(LEGS): f.location.z = .08 + (.15 * max(0, math.sin(t * 10 + i * math.pi)) if mv else 0)
    for i, f in enumerate(PFO): f.location.z += 0; f.rotation_euler.x = .25 * math.sin(u * 23 + i * 1.9)
    vis = p != HIDE
    for i, o in enumerate(PUFF):                          # 湯気
        h = (u * .75 + i / 22) % 1; a = i * 2.4; s = (.35 + 1.5 * h) * min(1, (1 - h) * 2.6) * min(1, h * 7)
        o.location = (p[0] + (.75 * math.cos(a) * (1 + .5 * h)) + .15 * math.sin(u * 2 + i), p[1] + .45 * math.sin(a) + .45 + (.9 * h if mv else .2), 1.1 * k + PB.location.z + 2.1 * h) if vis else HIDE; o.scale = (max(.001, s),) * 3
    for i, o in enumerate(DROP):                          # はねる油
        h = (u * 2.2 + i * .381) % 1; a = i * 2.4 + math.floor(u * 2.2 + i * .381) * 1.7
        o.location = (p[0] + (.4 + .75 * h) * math.cos(a) * 1.3, p[1] + (.3 + .6 * h) * math.sin(a), 1.0 + PB.location.z + 2.6 * h * (1 - h)) if vis else HIDE
    # お客さん：鉄板のほうを向く
    shown = CUT <= t < KIT
    for n, (g, pos, bd, j, q, kk) in enumerate(GUEST):
        r, h, f, arm = g
        r.location = (pos.x, pos.y, .12) if shown else HIDE
        d = Vector(p) - pos; near = cl((t - (GO + (ARR - GO) * cl((9.2 - pos.y) / 9.2))) / .3) if t > GO else 0
        home = .75 * q if kk == 0 else -.15 * q; tgt = math.atan2(d.x, -d.y); tgt = max(-2.0, min(2.0, tgt))
        h.rotation_euler = (0, 0, mix((-home,), (tgt,), near)[0]); f.set(t, ph=n)
        o = ORDT[(3 - j) * 2 + (q > 0)] + (.1 if kk else 0); e = back(t, o, .3) if t > o else 0
        arm.rotation_euler = (0, .25 * math.sin(t * 9 + n) * e, 0); arm.scale = (1, 1, .55 + .65 * max(0, e))
        r.location.z += hop(t, GO + (ARR - GO) * cl((9.2 - pos.y) / 9.2), .35, .22) + (.14 * abs(math.sin(t * 7 + n)) if t > o else 0) if shown else 0
        if bd: bd.location = (pos.x - q * (.95 if j == 0 else .6 if j == 1 else .3), pos.y - .1, 2.1 + .1 * math.sin(t * 6 + n)) if shown and t > o else HIDE; bd.scale = (max(.001, e) * 1.15,) * 3
    for o in FL: pass
    # 厨房
    kit = KIT <= t < BACK
    CHEF[0].location = (0 + 1.6 * math.sin((t - KIT) * 1.6) * ease(t, LIT - .3, .6), 15.0, .9 + .1 * abs(math.sin(t * 8))) if kit else HIDE; CHEF[2].set(t, ph=1); CHEF[3].rotation_euler = (0, .4 * math.sin(t * 9), 0)
    for i, (r, b, f, x) in enumerate(SUBS):
        a = FIRET[i]; on = kit and t > a; r.location = (x, 13.6, 1.45 + hop(t, a, .35, .35) + (.03 * math.sin(t * 30 + i) if on else 0)) if kit else HIDE; f.set(t, sad=False, ph=i)
        for e in f.eyes:
            if not on: e.scale = (1.2, .5, .18)
        FIRE[i].location.z = 1.36 if on else -5; FIRE[i].scale = (1, 1, 1 + .35 * math.sin(t * 25 + i * 2)); FIRE[i].rotation_euler = (0, 0, t * 3)
        for m in range(5):
            h = (t * .9 + m / 5 + i * .13) % 1; PUF2[i * 5 + m].location = (x + .25 * math.sin(m * 2.4 + t), 13.75, 1.95 + .75 * h) if on else HIDE; PUF2[i * 5 + m].scale = (max(.001, (.35 + .8 * h) * min(1, (1 - h) * 3)),) * 3
    # チラシ：鉄板が出てくると吹き飛ぶ
    for i, (e, f) in enumerate(FL):
        if t < BACK + .05: e.location = HIDE; continue
        x = -1.65 + i * .55; z = 2.75 + .5 * (i % 2); a = BACK + .05 + i * .06; d = max(0, t - HIT); v = (x * 2.6 or 1.0)
        e.location = (x + v * d * 1.6, -.35 - .03 * i, z + 5 * (1 - back(t, a, .4)) + 5.5 * d + .04 * math.sin(t * 5 + i)) if d < 1.3 else HIDE; e.rotation_euler = (0, .12 * math.sin(t * 3 + i * 2) + d * 4 * (1 if x > 0 else -1), 0); e.scale = (.68,) * 3; f.set(t, sad=True, ph=i)

run(update, dict(pan=(0, -.8, 1.0), chef=(0, 15, 3.2), meat=(0, 0, 1.0)))
