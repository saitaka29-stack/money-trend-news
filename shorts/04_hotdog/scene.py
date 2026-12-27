"""値上げしないホットドッグ。まわりの値段の柱だけが伸びる → 会員ゲート → コインの山くらべ → 会員がまた来る"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../common"))
from kit import *

WH, RED, YEL = mat("FFFFFF", .4), mat("E8372E", .4, coat=.3), mat("FFC933", .4, coat=.3)
COL = [mat(c, .45, coat=.2) for c in ("FF5A5F", "FFB400", "2EC4B6", "3A86FF", "8338EC", "FF8FAB", "7BC950", "FF7F11")]
SK = [mat(c, .5) for c in ("FFCF9E", "C98A5B", "8A5A3C", "F5C08F")]; HAIR = [mat(c, .6) for c in ("5B3A29", "1F1A1A", "E0A84A", "3A2A22")]
GOLD, GOLD2 = mat("FFB800", .25, .35, coat=.5), mat("FFD95A", .3, .2); BLUE, BLUE2 = mat("5B8DEF", .3, .2, coat=.5), mat("9BBCFF", .35, .1)

# 倉庫のお店（床・壁・棚）
box((90, 50, .3), (16, 10, -.15), mat("F3DDBB", .6, coat=.15), bevel=0)
box((90, .3, 22), (16, 10.4, 10), mat("8ED6D0", .9), bevel=0)
ST, OR = mat("2F6FDE", .4), mat("FF8A1F", .4)
for i in range(17):
    x = -16 + i * 4
    box((.22, 1.6, 8.6), (x - 2, 9.2, 4.3), ST)
    for r, z in enumerate((.15, 2.9, 5.7)):
        box((4, .14, .26), (x, 8.45, z), OR); box((4, 1.5, .1), (x, 9.2, z + .1), ST, bevel=0)
        for k in range(2):
            h = 1.2 + .7 * ((i * 7 + r * 3 + k * 5) % 3) / 2
            box((1.55, 1.2, h), (x - .92 + k * 1.84, 9.2, z + .15 + h / 2), COL[(i * 3 + r * 5 + k * 2) % 8] if (i + r + k) % 3 else mat("D9A066", .7), bevel=.09)

def capsule(r, h, loc, m, parent, sc_=(1, 1, 1)):
    e = empty(loc, parent); e.scale = sc_
    cyl(r, h, (0, 0, 0), m, e, 0, v=48)
    for q in (-1, 1): ball(r, (0, 0, q * h / 2), m, e, seg=48)
    return e
# 主役のホットドッグ
HD = empty(); HB = empty((0, 0, 0), HD); BUN, SAU = mat("E9A24B", .55, coat=.15), mat("D2452C", .28, coat=.7)
for q in (-1, 1): capsule(.44, 1.15, (q * .4, .1, 1.12), BUN, HB, (1, 1.05, 1)); 
capsule(.38, 1.75, (0, -.24, 1.2), SAU, HB)
line([(math.sin(i * .5) * .17, -.61 + abs(math.sin(i * .5)) * .03, .42 + i * .0165) for i in range(40)], .055, mat("FFD21F", .3, coat=.6), HB)
HF = Face(HB, 0, -.58, 1.62, 1.12)
HAND = [ball(.15, (q * .95, -.2, 1.05), BUN, HB) for q in (-1, 1)]
FOOT = [ball(.17, (q * .3, -.12, .06), mat("7A2B1B", .5), HD, (1, 1.4, .7)) for q in (-1, 1)]
DROP = [ball(.085, (0, 0, 0), mat("5CC8FF", .1, coat=1, emit=.25), HB, (1, .7, 1.5)) for _ in range(3)]
box((2.5, 1.9, 1.0), (0, 0, .5), RED, bevel=.12); box((2.6, 2.0, .16), (0, 0, 1.0), WH, bevel=.06)
box((2.1, .1, .72), (0, -.97, .47), YEL, bevel=.1); PRICE = text("$1.50", .66, (0, -1.04, .47), mat("1A1420", .4))
HZ = 1.08

# 飲み物
DR = empty(); cyl(.42, 1.05, (0, 0, .55), RED, DR, .06); cyl(.46, .1, (0, 0, 1.1), WH, DR, .04)
line([(.05, 0, 1.1), (.1, 0, 1.6), (.34, 0, 1.78)], .05, WH, DR); cyl(.425, .3, (0, 0, .28), WH, DR, .02); DF = Face(DR, 0, -.4, .74, .85)
box((1.3, 1.3, .3), (2.35, -.5, .15), WH, bevel=.08)

# 値段が上がるほかの商品（柱の上）
def burger():
    r = empty(); m = mat("E29A45", .5, coat=.3); cyl(.62, .24, (0, 0, .14), m, r, .1); cyl(.66, .2, (0, 0, .36), mat("6B3A22", .6), r, .08)
    box((1.1, 1.1, .05), (0, 0, .48), YEL, r, .02).rotation_euler = (0, 0, .78); cyl(.7, .1, (0, 0, .55), mat("6CC24A", .5), r, .04)
    ball(.64, (0, 0, .58), m, r, (1, 1, .82), 32); return r, Face(r, 0, -.57, .84, .9)
def coffee():
    r = empty(); cyl(.46, 1.0, (0, 0, .5), WH, r, .06); cyl(.475, .42, (0, 0, .45), mat("A9704A", .7), r, .02); cyl(.5, .14, (0, 0, 1.03), mat("5B3A29", .4), r, .05)
    return r, Face(r, 0, -.47, .5, .9, WHITE if 0 else EYE)
def ice():
    r = empty(); bpy.ops.mesh.primitive_cone_add(radius1=.06, radius2=.44, depth=.95, location=(0, 0, .5)); fin(bpy.context.object, mat("D99A55", .6), r)
    ball(.56, (0, 0, 1.2), mat("FFB3C7", .5), r, seg=32); ball(.42, (0, 0, 1.75), WH, r, seg=32); ball(.12, (0, 0, 2.2), RED, r); return r, Face(r, 0, -.53, 1.2, .95)
PIL = []
for (x, y), f, c in zip(((-2.25, 2.4), (2.25, 2.4), (0, 4.6)), (burger, coffee, ice), (COL[3], COL[4], COL[2])):
    p = empty((x, y, 0)); box((1.6, 1.6, 9), (0, 0, -4.5), c, p, .1); box((1.7, 1.7, .14), (0, 0, -.04), WH, p)
    ar = []
    for k in range(4): ar.append(prism([(-.42, 0), (0, .5), (.42, 0), (.2, 0), (.2, -.5), (-.2, -.5), (-.2, 0)], .1, (0, -.84, -1.0 - k * 1.5), WH, p, .03))
    r, fc = f(); r.parent = p; r.scale = (1.15,) * 3; PIL.append((p, r, fc))

def person(i, card=False):
    r = empty(); b = empty((0, 0, 0), r); c = COL[(3, 6, 1, 4, 2, 5)[i % 6]]
    ball(.5, (0, 0, .62), c, b, (1, .85, 1.15), 32); ball(.47, (0, 0, 1.45), SK[i % 4], b, seg=32)
    ball(.5, (0, .08, 1.57), HAIR[i % 4], b, (1, .97, .92), 32); f = Face(b, 0, -.43, 1.42, 1.05)
    ft = [ball(.17, (q * .22, -.05, .1), mat("22304F", .5), r, (1, 1.4, .7)) for q in (-1, 1)]
    k = mcard(b) if card else None
    if k: k.location = (.5, -.55, .95); k.scale = (.62,) * 3
    return r, b, f, ft, k
def mcard(parent=None):
    r = empty((0, 0, 0), parent); box((1.25, .07, .8), (0, 0, 0), RED, r, .06); box((1.26, .08, .16), (0, 0, .2), YEL, r, .01)
    prism([(math.sin(k * math.pi / 5) * (.19 if k % 2 == 0 else .085), math.cos(k * math.pi / 5) * (.19 if k % 2 == 0 else .085)) for k in range(10)][::-1], .06, (-.36, -.04, -.14), WH, r, .0)
    box((.55, .06, .07), (.25, -.02, -.08), WH, r, .01); box((.4, .06, .07), (.18, -.02, -.23), WH, r, .01); return r
def step(P, t, x, y, ang, go=True, ph=0, z=0):
    r, b, f, ft, _ = P; r.location = (x, y, z); r.rotation_euler = (0, 0, ang); b.location.z = abs(math.sin(t * 9 + ph)) * .16 * go
    b.rotation_euler = (0, .07 * math.sin(t * 9 + ph) * go, 0); f.set(t, ph=ph)
    for i, q in enumerate(ft): q.location.z = .1 + .16 * max(0, math.sin(t * 9 + ph + i * math.pi)) * go

# 会員ゲート（x=16）
GX = 16
for q in (-1, 1): box((.7, 1.3, 3.9), (GX + q * 2.15, 1.2, 1.95), RED, bevel=.12)
box((5.6, 1.4, 1.5), (GX, 1.2, 4.5), RED, bevel=.18); box((5.1, .1, 1.1), (GX, .48, 4.5), WH, bevel=.12)
GF = Face(empty((GX, .4, 0)), 0, 0, 4.62, 2.0); BIG = mcard(); BIG.scale = (1.9,) * 3
FLAP = [empty((GX + q * 1.78, .9, 1.0)) for q in (-1, 1)]
for q, o in zip((-1, 1), FLAP): box((1.7, .14, .9), (-q * .86, 0, 0), YEL, o, .07)
QUE = [person(i, True) for i in range(5)]
def coin(m, m2, r=.42, h=.14, up=True):
    o = empty(); cyl(r, h, (0, 0, 0), m, o, h * .25, v=48); cyl(r * .78, h * 1.12, (0, 0, 0), m2, o, .01, v=48); return o
FLY = [coin(GOLD, GOLD2) for _ in range(5)]

# コインの山くらべ（x=32）: 左=営業利益10枚、右=会費5枚
PX = 32; H = .44
box((6.4, 3.2, .4), (PX, 0, .2), WH, bevel=.12)
STK = [[coin(BLUE, BLUE2, 1.12, H * .95) for _ in range(10)], [coin(GOLD, GOLD2, 1.12, H * .95) for _ in range(5)]]
SF = [Face(empty((PX - 1.5, -1.12, 0)), 0, 0, 0, 1.15), Face(empty((PX + 1.5, -1.12, 0)), 0, 0, 0, 1.15)]
DASH = [box((.2, .05, .07), (PX - 2.9 + k * .4, -1.3, .4 + 5 * H), RED, bevel=.01) for k in range(15)]
HALF = 0

FAN = [person(i) for i in range(6)]
def heart():
    pts = [(.016 * 16 * math.sin(a) ** 3, .016 * (13 * math.cos(a) - 5 * math.cos(2 * a) - 2 * math.cos(3 * a) - math.cos(4 * a))) for a in [2 * math.pi * k / 28 for k in range(28)]]
    return prism(pts[::-1], .12, (0, 0, 0), mat("FF3D7F", .3, coat=.6, emit=.3), None, .02)
HRT = [heart() for _ in range(9)]

for x in (0, GX, PX):
    area((x - 5, -7, 11), (x, 1, 1.5), 5, 1150, (1, .95, .88)); area((x + 6, -4, 8), (x, 1, 2), 5, 500, (.88, .94, 1))
area((16, 2, 13), (16, 9, 4), 12, 1500, (1, .97, .92))

C0 = ((0, 0, 2.15), (0, -8.6, 3.0)); CD = ((.95, 0, 1.75), (1.5, -10.8, 3.0)); CU = ((0, 1.5, 3.9), (0, -15.5, 5.0))
CG = ((GX, .8, 2.5), (GX - .6, -13.0, 4.2)); CP = ((PX, 0, 2.7), (PX, -14.5, 4.4)); CF = ((0, .2, 1.7), (0, -14.5, 7.6))
RISE = S[2] + D[2] * .02; HOME = S[6] + .9
MOVES = [(S[1] - .15, .7, CD), (S[2] - .15, .8, CU), (S[3] - .25, .75, CG), (S[4] - .25, .75, CP), (S[5] - .25, .8, CF), (HOME, 1.1, C0)]
TAP = [S[3] + .95 + k * .62 for k in range(5)]
FALL = lambda c, k: S[4] + .1 + k * .09 if c == 0 else S[4] + 1.35 + k * .12
DRIN = S[1] + .25
json.dump(dict(drink=DRIN, rise=RISE, tap=TAP, home=HOME, fall=[[FALL(0, k) for k in range(10)], [FALL(1, k) for k in range(5)]], heart=S[5] + .5), open(f"{W}/events.json", "w"))

def update(t):
    tg, ps = cams(t, C0, MOVES); look(tg, ps)
    away = S[3] + .6 < t < HOME          # 柱が床の下にいる間
    # ホットドッグ
    sw = S[2] - .1 < t < S[3] + .4; u = t if t < S[6] else t - END
    b = .1 * abs(math.sin(u * math.pi / .5)) * (0 if sw else 1)
    HD.location = (.035 * math.sin(t * 40) * sw, 0, HZ); HD.scale = (1.12,) * 3
    HB.location.z = b + hop(t, S[5] + .3, .4, .4) + hop(t, S[5] + 1.5, .4, .4) + hop(t, S[6] + .2, .45, .5); HB.rotation_euler = (0, .05 * math.sin(u * math.pi / .5), 0)
    HB.scale = (1 + .05 * (.1 - b), 1, .97 + b * .4); HF.set(t, sw)
    wave_ = S[5] < t < HOME + .6
    for q, h in zip((-1, 1), HAND): h.location = (q * 1.0, -.2, 1.05 + (.55 + .25 * math.sin(t * 12 + q)) * wave_ + .5 * sw)
    for i, d in enumerate(DROP):
        k = (t * 1.1 + i / 3) % 1; d.location = ((.42, -.44, .5)[i], -.5, 2.05 - k * 1.0 - i * .1) if sw else HIDE
    # 飲み物
    e = ease(t, DRIN, .5); DR.location = (2.35 + 3 * (1 - e), -.5, .3 + 1.6 * math.sin(math.pi * e) * (e < 1) + hop(t, S[1] + 1.2, .4, .35)) if t > DRIN else HIDE
    DR.rotation_euler = (0, 0, -.25); DR.scale = (1.1,) * 3; DF.set(t, sw, 1)
    if t > S[3] + .6: DR.location = HIDE if t > S[6] else (2.35, -.5, .3)
    if S[5] - .3 < t: DR.location = HIDE
    # 値段の柱
    for i, (p, r, f) in enumerate(PIL):
        g = keyed(t, [(0, (0,)), (S[0] + .9, (0,)), (S[0] + D[0] * .95, (1,))])[0]; top = (4.7, 5.6, 6.6)[i]
        h = (.75, .75, .9)[i] + (.55, .7, 1.0)[i] * g + (top - 1.4) * back(t, RISE + .25 + i * .22, .8) * (t > RISE + .25 + i * .22)
        if away: h = -4
        if t >= HOME: h = -3 + ((.75, .75, .9)[i] + 3) * ease(t, HOME + .1, .7)
        p.location.z = h; r.rotation_euler = (0, .08 * math.sin(t * 7 + i), 0); r.location.z = .05 + .08 * abs(math.sin(u * math.pi / .5 + i)); f.set(t, ph=i)
    # 会員ゲート
    GF.set(t, ph=1); on = S[3] - .4 < t < S[4] + .6
    BIG.location = (GX, -.4 , 6.35 + .1 * math.sin(t * 4)) if on else HIDE; BIG.rotation_euler = (0, 0, .5 * math.sin(t * 2.2)); 
    op = 0
    for i, P in enumerate(QUE):
        # それぞれの会員が、TAP の時刻にゲートを通る
        s = (t - TAP[i]) * 2.6; y = -1.2 + s
        if on and y > -6.2: step(P, t, GX + (0 if y > -1.5 else (-1.3 if i % 2 else 1.3) * cl((-1.5 - y) / 2.5)), y, math.pi * 0 + (.9 if y < -1.2 else 2.6 if i % 2 else -2.6), ph=i * .8)
        else: P[0].location = HIDE
        if y > 7: P[0].location = HIDE
        op = max(op, ease(t, TAP[i] + .1, .22) * (1 - ease(t, TAP[i] + .95, .25)))
        k = cl((t - TAP[i]) / .85); FLY[i].location = (GX + (1.0 if i % 2 else -1.0) * k, -1.6, 1.6 + 5.4 * k - 1.2 * k * k) if 0 < k < 1 and on else HIDE
        FLY[i].rotation_euler = (math.pi / 2, 0, t * 9)
    for q, o in zip((-1, 1), FLAP): o.rotation_euler = (0, 0, -q * 1.45 * op)
    # コインの山
    for c in (0, 1):
        n = 0
        for k, o in enumerate(STK[c]):
            a = FALL(c, k); z = .4 + H * (k + .5); x = PX + (-1.5, 1.5)[c]
            if t < a or t > S[5] + .7: o.location = HIDE; continue
            e = cl((t - a) / .28); o.location = (x + .05 * math.sin(k * 2.3), 0, z + 5 * (1 - e * e)); o.rotation_euler = (0, 0, k); n += e >= 1
        SF[c].eyes[0].parent.location = (PX + (-1.5, 1.5)[c], -1.17, .4 + H * (n - .9) + .0) if n > 1 and t < S[5] + .7 else HIDE; SF[c].set(t, ph=c)
    d_ = t > FALL(1, 4) + .3
    for k, o in enumerate(DASH): o.location = (PX - 2.9 + k * .41, -1.32, .4 + 5 * H) if d_ and t > FALL(1, 4) + .3 + k * .03 and t < S[5] + .7 else HIDE
    # 会員がまた来る：ホットドッグのまわりを回る
    for i, P in enumerate(FAN):
        if S[5] - .3 < t < HOME + 1.2:
            a = i * math.pi / 3 + (t - S[5]) * .95; R_ = 3.0 + 7 * ease(t, HOME - .1, 1.2)
            step(P, t, R_ * math.cos(a) * .92, R_ * math.sin(a) * 1.0, .55 * math.cos(a) * -1 + (0 if math.sin(a) > -.2 else .5), ph=i)
        else: P[0].location = HIDE
    for i, o in enumerate(HRT):
        k = ((t - S[5]) * .75 + i / 9) % 1; a = i * 2.4; go = S[5] + .4 < t < HOME + .3
        o.location = (2.2 * math.cos(a), 1.6 * math.sin(a), 2.4 + 3.2 * k) if go else HIDE; s = 1.35 * math.sin(math.pi * k); o.scale = (s,) * 3; o.rotation_euler = (0, .3 * math.sin(t * 4 + i), 0)

run(update, dict(hd=(0, -1, 3.6), drink=(2.35, 0, 2.6), card=(GX, 0, 7.6), prof=(PX - 1.5, -1, 5.1), fee=(PX + 1.5, -1, 2.95)))
