"""うなぎと丑の日：鳥居をくぐる巨大うなぎ → 旬は秋冬 → 源内さんの話と「証拠なし」 → 丑の日カレンダー → 行列"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../common"))
from wafu import *
sky(SUMMER, .85, "FFFFFF", .75); sea = Sea("1F7C93", rough=.1); sun((.85, 0, -.65), 3.4, (1, .95, .86)); torii((0, 8, 0), 1, "鰻神社")
fuji((0, 95, -1), 42, 17, "6E8FC4", "6A8BC0", "86A9D4", .4, snowline=.97); kumo((-15, 70, 11), 5, "FFFFFF", .35, 1, flat=.8); kumo((17, 75, 15), 6, "FFFFFF", .35, 4, flat=.9); rocks((5.4, 14, 0))
UN, HARA, AKA, INK, KAMI, KI = mat("4A5240", .18, coat=.8), mat("F3E9D6", .35, coat=.4), mat("E0352B", .5, emit=.08), mat("2A2430", .6), mat("FFFBF0", .7), mat("B9824F", .6)
SUNB = empty((-9.2, 42, 20.5)); ball(2.5, (0, 0, 0), mat("FFC93C", .6, emit=.6), SUNB); RAY = empty((0, .5, 0), SUNB)
for i in range(12): a = i * math.pi / 6; box((.35, .3, 1.2), (math.sin(a) * 3.5, 0, math.cos(a) * 3.5), mat("FFB020", .6, emit=.6), RAY, .12).rotation_euler = (0, a, 0)
SF = Face(SUNB, 0, -2.4, 0, 4.2)

NP = 44
def tube(m, r):
    cu = bpy.data.curves.new("e", "CURVE"); cu.dimensions = "3D"; cu.bevel_depth = r; cu.bevel_resolution = 5; cu.use_fill_caps = True; cu.twist_mode = "Z_UP"
    sp = cu.splines.new("POLY"); sp.points.add(NP - 1); sp.use_smooth = True
    for i, p in enumerate(sp.points): p.radius = 1 if i < NP * .55 else max(.12, 1 - ((i - NP * .55) / (NP * .45)) ** 1.5 * .88)
    o = bpy.data.objects.new("e", cu); sc.collection.objects.link(o); cu.materials.append(m); return o
class Eel:
    def __init__(s):
        s.a, s.b = tube(UN, .36), tube(HARA, .33); s.h = empty(); ball(.52, (0, .05, .05), UN, s.h, (1, 1.15, .86), 32); ball(.46, (0, -.12, -.1), HARA, s.h, (1, 1.12, .74), 28)
        s.f = Face(s.h, 0, -.56, .13, 1.05); [ball(.115, (q * .22, -.49, .14), WHITE, s.h, (1, .6, 1.25)) for q in (-1, 1)]; s.fin = [ball(.22, (0, 0, 0), UN, None, (1, .25, .6)) for _ in (0, 1)]
        s.hachi = [cyl(.47, .12, (0, .05, .36), WHITE, s.h, .03), ball(.08, (0, -.43, .37), AKA, s.h)]
    def pose(s, pts, k=1, rot=(0, 0, 0), sad=False, t=0, hachi=False, belly=(0, -.06, -.1)):
        for o, off in ((s.a, (0, 0, 0)), (s.b, belly)):
            o.location = (0, 0, 0); o.data.bevel_depth = (.36 if o is s.a else .335) * k
            for p, q in zip(o.data.splines[0].points, pts): p.co = (q[0] + off[0] * k, q[1] + off[1] * k, q[2] + off[2] * k, 1)
            o.data.update_tag()
        s.h.location = pts[0]; s.h.scale = (k,) * 3; s.h.rotation_euler = rot; s.f.set(t, sad=sad)
        for i, o in enumerate(s.fin): q = -1 if i else 1; v = pts[6]; o.location = (v[0] + q * .42 * k, v[1], v[2]); o.scale = (k, .25 * k, .6 * k); o.rotation_euler = (0, q * (.4 + .4 * math.sin(t * 12)), 0)
        for o in s.hachi: o.hide_render = not hachi
    def hide(s): s.a.location = s.b.location = s.h.location = HIDE; [setattr(o, "location", HIDE) for o in s.fin]
E1 = Eel()
def leap(u): return Vector((.35 * math.sin(u * 9), 19 - 21 * u, -2.2 + 25.6 * u * (1 - u))) if u > 0 else Vector((0, 19, -2.2 + 20 * u))
def leapx(u, y): return Vector((-6 + 12 * u, y, -2.2 + 26 * u * (1 - u)))
def stand(x, y, h, t, k=1):   # 海からにょきっと立つ
    return [Vector((x + .16 * k * math.sin(i * .28 - t * 3.2) * min(1, i / 8), y + .05 * i * k, h - i * .13 * k)) for i in range(NP)]

SP = [Splash(50, 1.0, 8, i, .14) for i in (3, 4)]
def board(w, h, y=.12): r = empty(); box((w, y, h), (0, 0, h / 2), KAMI, r, .05); return r
SIGN = board(2.1, 1.7); [box((.12, .12, 2.2), (q * .8, .1, -.9), KI, SIGN, .02) for q in (-1, 1)]; text("旬は", .42, (0, -.08, 1.28), INK, SIGN); text("秋〜冬", .58, (0, -.08, .62), AKA, SIGN)
Q = text("？", 1.5, HIDE, mat("FFE03A", .4, emit=.5)); Q.data.extrude = .12
# 舞台
DECK = empty(); box((6.6, 2.2, .3), (0, .2, .1), KI, DECK, .04); [box((.02, 2.2, .02), (-3 + i * .5, .2, .255), mat("7A5232", .7), DECK, 0) for i in range(13)]
GR, GB, GF = hito("5B4B8A", style="mage"); box((1.02, .1, .16), (0, -.36, .62), mat("F2C14E", .5), GB, .03)
POS = board(1.75, 2.7); [box((1.9, .16, .12), (0, 0, z), KI, POS, .02) for z in (0, 2.7)]
for i, c in enumerate("本日"): text(c, .52, (-.3 + i * .6, -.08, 2.25), INK, POS)
for i, c in enumerate("丑の日"): text(c, .58, (0, -.08, 1.68 - i * .56), AKA, POS)
STAMP = empty(); 
bpy.ops.mesh.primitive_torus_add(major_radius=1.0, minor_radius=.07, major_segments=48, rotation=(math.pi / 2, 0, 0)); fin(bpy.context.object, AKA, STAMP); cyl(1.0, .05, (0, .06, 0), KAMI, STAMP, .01, (math.pi / 2, 0, 0)); text("証拠", .66, (0, 0, .32), AKA, STAMP); text("なし", .66, (0, 0, -.36), AKA, STAMP); STAMP.rotation_euler = (0, .22, 0)
SWEAT = [ball(.08, HIDE, mat("4DB4F2", .15, coat=.8), seg=8) for _ in range(4)]
# カレンダー
CAL = board(4.5, 5.0, .2); box((4.5, .24, 1.0), (0, 0, 4.5), AKA, CAL, .05); text("夏", .8, (0, -.13, 4.48), WHITE, CAL); [cyl(.09, .5, (q * 1.5, 0, 5.05), INK, CAL) for q in (-1, 1)]
CELL = {}
for r_ in range(4):
    for c in range(6):
        p = (-1.75 + c * .7, -.1, 3.45 - r_ * .85); hit = (r_, c) == (2, 3)
        if not hit: box((.52, .06, .56), p, mat("DDEAF0" if c else "F9C9C4", .7), CAL, .04)
        CELL[r_, c] = p
HC = CELL[2, 3]; USHI = text("丑", .78, (HC[0], -.13, HC[2]), INK, CAL)
RING = line([(HC[0] + .62 * math.sin(a / 40 * 6.6), -.2, HC[2] + .56 * math.cos(a / 40 * 6.6)) for a in range(41)], .06, AKA, CAL)
COW = empty(); cb = mat("FFFFFF", .5); bl = mat("2B2730", .5); ball(.5, (0, 0, .5), cb, COW, (1.15, .95, .95), 28); ball(.27, (0, -.36, .33), mat("FFB7B0", .6), COW, (1.25, .75, .75)); ball(.2, (.33, -.24, .74), bl, COW, (1, .6, 1))
for q in (-1, 1):
    ball(.13, (q * .55, 0, .72), bl, COW, (1.4, .6, .7)); ball(.09, (q * .27, 0, 1.0), KIN, COW, (.8, .8, 1.9)); ball(.03, (q * .1, -.56, .35), bl, COW, seg=8)
CWF = Face(COW, 0, -.44, .64, .8); [setattr(m, "hide_viewport", False) for m in CWF.m]
for m in CWF.m: bpy.data.objects[m.name].scale = (0, 0, 0)
# 屋台と行列
ST = empty(); box((2.2, .8, 1.0), (0, 0, .5), KI, ST, .04); [box((.1, .1, 2.9), (q * 1.05, .3, 1.45), KI, ST, .02) for q in (-1, 1)]; [box((.37, 1.3, .12), (-.925 + i * .37, 0, 2.95), AKA if i % 2 == 0 else WHITE, ST, .03) for i in range(6)]
for i, c in enumerate("うなぎ"): box((.66, .05, .62), (-.7 + i * .7, -.55, 2.6), mat("22407A", .7), ST, .03); text(c, .46, (-.7 + i * .7, -.59, 2.58), WHITE, ST)
box((.62, .5, .2), (.5, -.1, 1.1), INK, ST, .04); box((.5, .38, .05), (.5, -.1, 1.2), mat("8A4A22", .3, coat=.6), ST, .02)
FAN = [hito(c, h, s, .74) for c, h, s in (("FF7A6B", "3A2620", "bun"), ("4AA3DF", "2B2022", "short"), ("6CC070", "5B3A29", "short"), ("F2A93B", "3A2620", "bun"))]
FLOAT = []
for i in range(2):
    bpy.ops.mesh.primitive_torus_add(major_radius=.55, minor_radius=.2, major_segments=36); FLOAT.append(fin(bpy.context.object, mat(("FF8FB0", "FFD23F")[i], .3, coat=.6)))

C0 = ((0, 8, 4.3), (0, -10.5, 2.4)); C1 = ((0, 1, 2.3), (0, -8.8, 2.4)); C2 = ((0, 0, 2.05), (0, -8.8, 2.5)); C3 = ((-.05, 0, 2.05), (-.05, -8.1, 2.45)); CK = ((0, 3, 2.75), (0, -8.6, 2.7)); CKZ = ((HC[0] + .3, 3, 2.2), (HC[0] + .3, -5.4, 2.5)); CQ = ((-.05, 1, 2.35), (-.05, -11.3, 3.2))
UP = S[0] + D[0] * .41; STMP = S[3] + D[3] * .42; CIR = S[4] + D[4] * .42; d6 = S[6] + D[6] * .5; RE_ = END - 1.15
json.dump(dict(up=UP, stamp=STMP, circle=CIR, d6=d6, re=RE_), open(f"{W}/events.json", "w"))
def update(t):
    sea.set(t); s1, s2, s3, s4, s5, s6 = (S[i] - .14 for i in range(1, 7)); SF.set(t); RAY.rotation_euler = (0, t * .5, 0)
    if t < s2: look(*cams(t, C0, [(UP - .35, .7, C1)]))
    elif t < s4: look(*cams(t, C2, [(s3 + .05, .5, C3)]))
    elif t < s5: look(*cams(t, CK, [(CIR - .5, .6, CKZ)]))
    elif t < d6: look(*cams(t, CQ, []))
    else: look(*C0)
    lt = t + 1.15 if t < 2 else t - RE_; [s.set(0, 9, 0, 0) for s in SP]
    # うなぎ
    if t < UP - .15 or t >= RE_:
        u = lt * .5; pts = [leap(u - i * .015) for i in range(NP)]; pit = max(-.55, min(.6, (u - .45) * 1.6)); E1.pose(pts, 1, (pit, 0, 0), False, t)
        if t < 2: SP[0].set(t, .78, 0, -1)
        else: SP[0].set(t, RE_ + .1, 0, 17)
    elif t < s2:
        h = -1.2 + 4.0 * back(t, UP, .5); ask = t > s1; E1.pose(stand(-.95 * (1 - ease(t, s1, .3)), .6, h, t), 1, (0, .22 * math.sin(t * 2.2) if ask else 0, 0), True, t); SP[0].set(t, UP, -.95, .6)
    elif s2 <= t < s4: E1.pose(stand(-.42, 2.6, -1 + 4.5 * back(t, s2 + 1.6, .5), t, .8), .8, (0, 0, 0), t > STMP, t)
    elif s5 <= t < d6:
        E1.pose(stand(-1.5, 1.15, 1.95 + .16 * abs(math.sin(t * 8)), t * 1.6, .62), .62, (0, .1 * math.sin(t * 8), .15), False, t, True)
    elif d6 <= t < RE_:
        u = (t - d6) * .78; E1.pose([leapx(u - i * .016, 3.5) for i in range(NP)], 1, (0, max(-.5, min(.5, (u - .5) * 1.4)), .35), False, t, True); SP[0].set(t, d6 + .06, -5, 3.5); SP[1].set(t, d6 + 1.15, 3.6, 3.5)
    else: E1.hide()
    # 看板・はてな
    on = UP + .5 < t < s1; SIGN.scale = (.88,) * 3; SIGN.location = (1.05, .4, -2.2 + 3.4 * back(t, UP + .5, .4)) if on else HIDE
    Q.location = (-1.45, .3, 3.9 + .12 * math.sin(t * 5)) if s1 + .15 < t < s2 else HIDE; Q.scale = (max(.01, back(t, s1 + .15, .3)),) * 3
    # 浮き輪の人
    for i in range(2):
        r, b, f = FAN[i]; x = (-1.9, 1.9)[i]; on = t < UP - .1 or t >= d6
        z = -.62 + .08 * math.sin(t * 3 + i * 2) + hop((t - (RE_ if t > 5 else -1.15)) % .5, 0, .4, .18); r.location = (x, .3, z) if on else HIDE; r.scale = (.8,) * 3; r.rotation_euler = (0, 0, 0); b.location.z = 0; b.rotation_euler = (0, 0, 0); f.set(t, ph=i); FLOAT[i].location = (x, .3, .06 + .05 * math.sin(t * 3 + i * 2)) if on else HIDE
    # 源内さん
    g = s2 <= t < s4; DECK.location = (0, 0, 0) if g or s5 <= t < d6 else HIDE; bad = t > STMP
    GR.location = (-1.1, 0, .26) if g else HIDE; GB.location.z = hop(t, s2 + .5, .4, .4) + (abs(math.sin(t * 8)) * .1 if s2 + 1.6 < t < s3 else 0); GB.rotation_euler = (0, 0, .3 if not bad else .3 + .1 * math.sin(t * 22)); GF.set(t, sad=bad)
    sh = .05 * math.sin((t - STMP) * 45) * math.exp(-(t - STMP) * 7) if bad else 0
    POS.location = (.75 + sh, .1, .3 - 3 * (1 - back(t, s2 + .55, .45))) if g and t > s2 + .5 else HIDE
    STAMP.location = (.75 + sh, -.12 - 5 * (1 - ease(t, STMP - .15, .15)), 1.75) if g and t > STMP - .12 else HIDE
    for i, o in enumerate(SWEAT): u = (t * 1.6 + i / 4) % 1; o.location = (-1.1 + (-1 if i % 2 else 1) * (.45 + .4 * u), -.2, 2.0 + .6 * u - 1.4 * u * u) if g and bad else HIDE
    # カレンダー
    c = s4 <= t < d6; CAL.location = (0, 3, .1 - 5.6 * (1 - back(t, s4 - .1, .55))) if c else HIDE; RING.data.bevel_factor_end = max(.001, ease(t, CIR, .45)); RING.hide_render = t < CIR; k = 1 + .25 * hop(t, CIR + .4, .3, 1) + .1 * max(0, math.sin(t * 8)) * (t > s6); RING.scale = (1, 1, 1); USHI.scale = (k,) * 3
    if s4 <= t < s5: SP[0].set(t, s4, 0, 2.6)
    COW.location = (HC[0] + 1.12, 2.45, HC[2] - .55 + hop(t, CIR + .5, .4, .5) + .12 * abs(math.sin(t * 6))) if s4 <= t < s5 and t > CIR + .45 else HIDE; COW.scale = (.95 * max(.01, back(t, CIR + .45, .3)),) * 3; CWF.set(t)
    # 行列
    q = s5 <= t < d6; ST.location = (-1.45, .2, .25) if q else HIDE
    if not (t < UP - .1 or t >= d6):
        for i, (r, b, f) in enumerate(FAN):
            a = S[5] + D[5] * .34 + i * .32; e = ease(t, a, .75); r.scale = (.74,) * 3; r.location = (4.2 + (.05 + i * .76 - 4.2) * e, -.45, .26) if q else HIDE; mv = 0 < e < 1
            r.rotation_euler = (0, 0, -.55); walk(b, t + i * .2, 1 if mv else 0); b.location.z += abs(math.sin(t * 7 + i)) * .14 * (e >= 1); f.set(t, ph=i)
    else:
        for i in (2, 3): FAN[i][0].location = HIDE
run(update, dict(q0=(.6, -.45, 2.0), cow=(HC[0] + 1.2, 2.45, HC[2] + .8)))
