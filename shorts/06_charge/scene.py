"""チャージ残高の正体。カードに入れた千円 → 床が抜けて地下のコインの海（預かり金）→ 利息なし → 半分以上は国などへ → 約束 → 最初の画へ"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../common"))
from kit import *

GOLD, GOLD2, STEEL = mat("FFBE1A", .22, .85), mat("FFD65A", .3, .6), mat("C9CED6", .25, 1)
RED, NAVY, CREAM, BLU = mat("E5383B", .4, coat=.4), mat("22304F", .5), mat("FFF6E4", .5, coat=.2), mat("2F7BF6", .35, coat=.5)
BRN, PUR, GRN = mat("7A4A2B", .5, coat=.3), mat("7A5CFF", .3, coat=.6), mat("1FA35B", .4, coat=.4)
FY = math.pi / 2; XI, XV = 25, 45                     # 利息の場面・守る場面
SEA = -7.6                                             # コインの海の水面

def coin(r=.3, p=None):
    e = empty(parent=p); cyl(r, .11, (0, 0, 0), GOLD, e, .02, v=24); cyl(r * .68, .12, (0, 0, 0), GOLD2, e, .01, v=20)
    return e
def person(c, apron=False):
    r = empty(); ball(.42, (0, 0, .5), mat(c, .5, coat=.2), r, (1, .9, 1.2)); f = Face(r, 0, -.36, .62, .8)
    if apron: ball(.44, (0, -.01, .38), GRN, r, (.92, .92, .75), 20); cyl(.33, .14, (0, 0, .98), GRN, r, .04); box((.5, .3, .05), (0, -.3, .94), GRN, r, .02)
    return r, f
def cup(k=1):
    r = empty(); bpy.ops.mesh.primitive_cone_add(radius1=.42 * k, radius2=.56 * k, depth=1.25 * k, location=(0, 0, .63 * k), vertices=40); fin(bpy.context.object, WHITE, r, .04 * k)
    bpy.ops.mesh.primitive_cone_add(radius1=.46 * k, radius2=.545 * k, depth=.6 * k, location=(0, 0, .6 * k), vertices=40); fin(bpy.context.object, mat("C98A4B", .7), r, .01)
    cyl(.6 * k, .14 * k, (0, 0, 1.3 * k), BRN, r, .04 * k); cyl(.5 * k, .12 * k, (0, 0, 1.42 * k), BRN, r, .04 * k)
    return r, Face(r, 0, -.5 * k, .68 * k, 1.05 * k)

# ---- 地上：カフェとカード ----
box((30, .2, 34), (0, 7, 15.9), mat("FFC08A", .9), bevel=0)
for q in (-1, 1): box((9.7, 10, .7), (q * 6.1, 2, -.35), mat("F28F5B", .7), None, .06); box((9.7, 10, .5), (q * 6.1, 2, -.95), mat("8A5233", .8), None, .06)
box((4.1, 10, 1.2), (13, 2, -.6), mat("F28F5B", .7), None, 0); box((2.6, 7.2, 1.2), (0, 3.4, -.6), mat("F28F5B", .7), None, .02)
FL = [empty((q * 1.25, -1.6, -.08)) for q in (-1, 1)]
for q, e in zip((-1, 1), FL): box((1.24, 2.7, .16), (-q * .62, 0, 0), mat("FFE03A", .4, coat=.3), e, .03)
CF = empty((0, 4.2, 0)); box((6.2, 2, 5.2), (0, 0, 2.6), CREAM, CF, .1); box((6.5, 2.2, .35), (0, 0, 5.3), BRN, CF, .1)
for i in range(9): box((.72, 1.0, .12), (-2.88 + i * .72, -1.3, 3.75), (BRN, WHITE)[i % 2], CF, .05).rotation_euler = (.55, 0, 0)
box((3.4, .2, .85), (0, -1.05, 4.6), BRN, CF, .1); text("CAFE", .72, (0, -1.18, 4.6), mat("FFE9B0", .4, emit=.5), CF)
for x in (-2.1, 2.1): box((1.4, .1, 1.7), (x, -1.0, 1.9), mat("FFE9A8", .4, emit=.3), CF, .06)
CD = empty((0, .1, 0)); PLATE = empty((0, 0, 2.45), CD)
for x in (-1.3, 1.3): box((.22, .5, 1.6), (x, 0, .8), BRN, CD, .06)
box((3.5, .16, 2.2), (0, 0, 0), PUR, PLATE, .14); box((3.5, .1, 2.2), (0, .42, 0), mat("5B3FE0", .35, coat=.4), PLATE, .14)   # 2枚の間にお札が入る
box((3.42, .04, .3), (0, -.08, -.72), mat("FFD33D", .4), PLATE, .01); text("CARD", .34, (-1.05, -.1, .75), WHITE, PLATE); CDF = Face(PLATE, 0, -.1, .1, 2.3)
NT = empty(); box((1.9, .1, 1.0), (0, 0, 0), mat("4E86B8", .55), NT, .06); box((1.72, .07, .84), (0, -.035, 0), mat("CFE4F2", .55), NT, .05); text("千円", .24, (-.55, -.08, .27), mat("2C5F8E", .5), NT)
for x in (-.68, .68): cyl(.1, .03, (x, -.07, -.27), mat("4E86B8", .5), NT, .01, rot=(FY, 0, 0), v=20)
NTF = Face(NT, 0, -.1, .03, 1.15)
BA, BAF = person("FFD9B8", True); CU, CUF = person("2F9BF6")
CUP, CUPF = cup(.62)
SCR = empty(HIDE); box((2.7, .12, 1.7), (0, 0, 0), CREAM, SCR, .05)
for z in (-.9, .9): cyl(.17, 3.0, (0, 0, z), BRN, SCR, rot=(0, FY, 0)); [ball(.22, (x, 0, z), GOLD, SCR, seg=16) for x in (-1.55, 1.55)]
text("約束", .85, (0, -.1, .22), RED, SCR); SCF = Face(SCR, 0, -.1, -.42, 1.2)

# ---- 地下：コインの海 ----
UG = mat("5A49C8", .85)
box((90, .2, 12), (20, 7, -7.2), UG, bevel=0); box((90, 24, .4), (20, -5, -11.2), mat("473A9E", .8), bevel=0)
box((22, .5, 3.4), (0, -3.1, -9.6), mat("8F7BFF", .5, coat=.3), None, .1); box((22, 9.6, 3.0), (0, 1.8, -9.35), mat("E09A10", .5, .3), None, 0)
box((4.4, .16, 1.15), (0, -3.42, -8.85), WHITE, None, .12); text("預かり金", .85, (0, -3.53, -8.85), PUR)
box((40, .2, 10.6), (35, -2.9, -5.8), mat("5A49C8", .85, emit=.5), bevel=0)      # 場面の境目で見える床下をふさぐ
random.seed(5); WV = []
for i in range(23):
    for j in range(8):
        x = -8.6 + i * .78 + (j % 2) * .39 + random.uniform(-.1, .1); y = -2.5 + j * .85 + random.uniform(-.1, .1)
        WV.append((coin(.47), x, y, random.uniform(-.45, .45), random.uniform(-.45, .45), random.uniform(0, .12)))
KG = empty(HIDE); cyl(2.15, .6, (0, 0, 0), GOLD, KG, .1, rot=(FY, 0, 0), v=64); cyl(1.75, .66, (0, 0, 0), GOLD2, KG, .05, rot=(FY, 0, 0), v=64); KGF = Face(KG, 0, -.38, -.05, 4.2)
prism([(-.8, 0), (.8, 0), (1.0, .95), (.45, .5), (0, 1.1), (-.45, .5), (-1.0, .95)], .4, (0, 0, 2.0), mat("FF8A1F", .3, .5), KG, .04)
RAIN = [(coin(.36), random.uniform(-4.4, 4.4), random.uniform(-2.2, 2.0), random.random()) for _ in range(34)]
RAIN = [(e, x, y if abs(x) > 2.6 else 2.2 + .3 * y / 2.2, ph) for e, x, y, ph in RAIN]      # 王さまの顔の前には降らせない
BX = empty((1.5, -4.9, -11)); box((1.7, 1.2, .14), (0, 0, .08), GRN, BX, .04); [box((.14, 1.2, 1.5), (q * .8, 0, .75), GRN, BX, .04) for q in (-1, 1)]
box((1.7, .14, 1.35), (0, -.55, .68), GRN, BX, .06); box((1.7, .14, 1.5), (0, .55, .75), GRN, BX, .04); text("売上", .62, (0, -.64, .7), WHITE, BX)
CP2, CP2F = cup(1.25); SELL = [coin(.3) for _ in range(5)]
area((-5, -11, -2), (0, 0, -8), 5, 1300, (1, .95, .86)); area((6, -11, -4), (0, 0, -8), 5, 750, (.8, .88, 1))

# ---- 銀行には利息、お客さんには利息なし ----
box((20, .2, 40), (XI, 7, 19.6), mat("7ED0F2", .9), bevel=0); box((20, 30, .4), (XI, 0, -.2), mat("4FB3E0", .8), bevel=0)
BK = empty((XI - 1.75, 0, 0)); STN = mat("F4EFE3", .5, coat=.2); SHD = mat("B9AE97", .6)
box((2.5, 1.5, .28), (0, 0, .14), SHD, BK, .05); box((2.2, 1.2, 1.8), (0, .1, 1.15), STN, BK, .05); [cyl(.15, 1.75, (x, -.58, 1.15), WHITE, BK) for x in (-.92, .92)]
box((2.5, 1.5, .24), (0, 0, 2.15), SHD, BK, .05); prism([(-1.25, 2.27), (1.25, 2.27), (0, 3.05)], 1.4, (0, 0, 0), NAVY, BK); text("銀行", .46, (0, -.76, 2.52), WHITE, BK); BKF = Face(BK, 0, -.52, 1.25, 1.7)
MC = empty((XI, 2.2, 3.9)); box((9, 2.6, .3), (0, .2, -.15), WHITE, MC, .1); box((2.6, 1.6, 2.2), (0, 0, 1.1), CREAM, MC, .1); box((2.8, 1.8, .25), (0, 0, 2.3), BRN, MC, .06); text("CAFE", .5, (0, -.95, 2.75), BRN, MC)
for i in range(5): box((.54, .6, .1), (-1.08 + i * .54, -.95, 1.75), (BRN, WHITE)[i % 2], MC, .04).rotation_euler = (.55, 0, 0)
MCF = Face(MC, 0, -.84, .85, 1.9)
PP = [person(c) for c in ("FF8A1F", "8A5BE0", "FFD33D")]
ZERO = empty(HIDE); box((2.4, .14, 1.0), (0, 0, 0), GRN, ZERO, .12); text("利息 0円", .5, (0, -.1, 0), WHITE, ZERO)
PAY = [coin(.27) for _ in range(9)]; BACKC = [coin(.27) for _ in range(9)]

# ---- 半分以上を守る金庫 ----
box((20, .2, 40), (XV, 7, 19.6), mat("FFD25E", .9), bevel=0); box((20, 30, .4), (XV, 0, -.2), mat("F2A93B", .8), bevel=0)
VT = empty((XV, 2.0, 0)); box((5.0, 2.2, 4.9), (0, 0, 2.45), BLU, VT, .2); box((4.4, .1, 3.0), (0, -1.1, 2.0), NAVY, VT, .1); box((3.9, .3, .95), (0, -1.05, 4.3), WHITE, VT, .1); text("国などが守る", .56, (0, -1.23, 4.3), BLU, VT)
DR = empty((-2.2, -1.25, 2.0), VT); box((4.4, .3, 3.0), (2.2, 0, 0), STEEL, DR, .1); cyl(1.2, .2, (2.2, -.2, 0), BLU, DR, .05, rot=(FY, 0, 0), v=48); DRF = Face(DR, 2.2, -.36, .1, 2.6)
LK = empty(HIDE); box((1.3, .4, 1.05), (0, 0, 0), GOLD, LK, .12); bpy.ops.mesh.primitive_torus_add(major_radius=.4, minor_radius=.1, location=(0, 0, .6), rotation=(FY, 0, 0)); fin(bpy.context.object, STEEL, LK); LKF = Face(LK, 0, -.24, 0, 1.0)
STK = []
for i in range(10):
    for j in range(4): STK.append((coin(.34), i, j))

area((-4, -8, 12), (0, 0, 3), 4, 1050, (1, .95, .86)); area((6, -9, 6), (0, 0, 3), 5, 450, (.85, .92, 1))
for x in (XI, XV): area((x - 4, -8, 12), (x, 0, 3), 4, 1050, (1, .95, .86)); area((x + 5, -9, 5), (x, 0, 3), 5, 450, (.85, .92, 1))

C0 = ((0, 0, 1.8), (0, -12.8, 3.1)); C1 = ((0, 0, -10.1), (0, -16.0, -7.4)); C2 = ((0, 0, -8.2), (0, -21.5, -6.0)); CB = ((XI, 0, 2.7), (XI, -14.6, 4.2)); CV = ((XV, 0, 2.0), (XV, -14.4, 3.8))
FALL = S[0] + 2.0; IN = S[0] + 1.0; SPL = FALL + 1.15
MOVES = [(FALL + .05, 1.05, C1), (S[2] - .2, .9, C2), (S[3] - .4, .7, CB), (S[4] - .4, .7, CV), (S[5] - .4, .8, C0)]
GIVE = S[1] + 1.05; KING = S[2] + D[2] * .5; ZR = S[3] + D[3] * .52
MOVE = S[4] + D[4] * .4; SHUTT = S[4] + D[4] * .8; PROM = S[5] + D[5] * .66; HAND = S[6] + .35
json.dump(dict(inn=IN, fall=FALL, splash=SPL, give=GIVE, king=KING, pay=S[3] + .1, zero=ZR, move=MOVE, shut=SHUTT, prom=PROM, hand=HAND), open(f"{W}/events.json", "w"))
CY = 2 * math.pi * round(END / 1.2) / END               # 最初と最後がつながる周期

def update(t):
    look(*cams(t, C0, MOVES)); top = t < FALL + 1.2 or t > S[5] - .5
    bob = .05 * math.sin(t * CY); PLATE.location = (0, 0, 2.45 + bob); PLATE.rotation_euler = (0, .025 * math.sin(t * CY), 0); CDF.set(t, FALL - .1 < t < FALL + 1.3)
    # 千円札：カードに入る → 下から出て、床が抜けて海へ
    fl = ease(t, FALL - .1, .22) * (1 - ease(t, S[5] - .6, .2))
    for q, e in zip((-1, 1), FL): e.rotation_euler = (0, -q * 1.5 * fl, 0)
    idle = 3.75 + .08 * math.sin(t * CY); rot = .06 * math.sin(t * CY)
    if t < IN: p = (0, .21, idle)
    elif t < FALL: v = ease(t, IN, .8); p = (0, .21 - .3 * ease(t, IN + .75, .2), idle + (.75 - idle) * v)
    elif t < SPL + .3: v = (t - FALL) / (SPL - FALL); p = (0, -.5 - .9 * cl(v * 2), .75 + (SEA - .2 - .75) * v * v - 2 * max(0, v - 1)); rot = v * 6.28
    elif t > S[6] + .5: v = back(t, S[6] + 1.2, .5) if t > S[6] + 1.2 else 0; p = (0, .21, idle + 6 * (1 - v)) if v else HIDE
    else: p = HIDE
    NT.location = p; NT.rotation_euler = (0, rot, 0); NTF.set(t, FALL - .1 < t < S[1])
    # 店員さんとお客さん・コーヒー・約束
    BA.location = (-1.85, -1.9, .16 * abs(math.sin(t * CY / 2)) + hop(t, HAND, .4, .3)); CU.location = (1.85, -1.9, .16 * abs(math.sin(t * CY / 2 + 1)) + hop(t, HAND + .9, .4, .5) + hop(t, HAND + 1.4, .4, .4)); BA.scale = CU.scale = (1.15,) * 3
    BAF.set(t, FALL < t < FALL + 1.3); CUF.set(t, FALL < t < FALL + 1.3, 2)
    v = ease(t, HAND + .1, .75); CUP.location = (-1.15 + 2.2 * v, -2.6, .55 + 1.1 * math.sin(math.pi * v)) if t > S[5] - .5 and t < END - .9 else HIDE; k = 1 - ease(t, END - 1.25, .3) if t > S[5] else 1; CUP.scale = (max(k, .001),) * 3; CUPF.set(t)
    b = max(0, back(t, PROM, .4)) if t > PROM else 0; b *= 1 - ease(t, S[6] + .7, .35); SCR.location = (0, -1.3, 2.3 + .06 * math.sin(t * 5)) if b > .01 else HIDE; SCR.scale = (max(b, .01),) * 3; SCF.set(t, ph=1)
    # 海の波
    for i, (e, x, y, rx, ry, dz) in enumerate(WV):
        d = math.hypot(x, y + 1.4); r = (t - SPL) * 5; sp = .9 * math.exp(-(d - r) ** 2 / .7) * max(0, 1 - (t - SPL) / 1.3) if t > SPL else 0
        kg = .5 * math.exp(-(d - (t - KING) * 4) ** 2) if KING < t < KING + 2 else 0
        e.location = (x, y, SEA + dz + .16 * math.sin(x * .8 + t * 2.6) + .1 * math.sin(y * 1.3 - t * 2) + sp + kg); e.rotation_euler = (rx + .15 * math.sin(t * 2.6 + x), ry + .15 * math.cos(t * 2.2 + y), 0)
    # コーヒーを渡したら、1枚ずつ売上の箱へ
    a = S[1] - .25; v = back(t, a, .4) if t > a else 0; CP2.location = (-1.6, -4.9, -11 + hop(t, GIVE, .4, .5) + hop(t, GIVE + 1.0, .4, .5)); CP2.scale = (max(v, .001),) * 3; CP2F.set(t)
    BX.scale = (max(back(t, a + .1, .4) if t > a + .1 else 0, .001),) * 3
    for i, e in enumerate(SELL):
        u = (t - GIVE - .25 - i * .42) / .7; e.location = HIDE
        if u > 0: v = cl(u); p = mix((-.2 + i * .3, -2.6, SEA + .2), (1.2 + (i % 2) * .6, -4.9, -10.6 + (i // 2) * .4), v); e.location = (p[0], p[1], p[2] + 2.0 * math.sin(math.pi * v)); e.rotation_euler = (v * 6.28, .1, 0)
    # 2600億円：コインの王さま
    v = back(t, KING, .7) if t > KING else 0; KG.location = (0, 1.2, -11.6 + 6.6 * v + .15 * math.sin(t * 3)) if S[2] - .5 < t < S[4] and v > 0 else HIDE; KG.rotation_euler = (0, .06 * math.sin(t * 3.4), 0); KGF.set(t)
    for e, x, y, ph in RAIN:
        u = (t * 1.1 + ph) % 1; e.location = (x, y, -1.6 + (SEA + 1.6) * u * u) if S[2] - .3 < t < S[3] + .3 else HIDE; e.rotation_euler = (t * 6 + ph * 6, ph * 9, 0)
    # 銀行へは利息つきで返す。お客さんには利息なし
    BKF.set(t, t > ZR); MCF.set(t, t < ZR and t > S[3], 1); MC.scale = (1, 1, 1 + .02 * math.sin(t * 6)); BK.scale = (1.12, 1, 1.12 * (1 + .015 * math.sin(t * 5)))
    for i, e in enumerate(PAY):
        u = (t - S[3] + .1 - i * .2) / .7; e.location = HIDE
        if 0 < u < 1 and t < ZR + .3: p = mix((XI - .5, .9, 4.8), (XI - 1.75, -.8, 2.9), u); e.location = (p[0] - .4 * math.sin(math.pi * u), p[1] - .6 * math.sin(math.pi * u), p[2] + .8 * math.sin(math.pi * u)); e.rotation_euler = (u * 7, u * 3, 0)
    for e in BACKC: e.location = HIDE
    for i, (r, f) in enumerate(PP): r.location = (XI + (.75, 1.7, 2.6)[i], (-.9, -1.3, -.8)[i], (.45 if t > ZR else .1) * abs(math.sin(t * 6 + i))); r.scale = (1.2,) * 3; f.set(t, ph=i)
    b = max(0, back(t, ZR, .35)) if t > ZR else 0; ZERO.location = (XI + 1.65, -.6, 2.35 + .05 * math.sin(t * 7)); ZERO.scale = (max(b, .001),) * 3; ZERO.rotation_euler = (0, .05 * math.sin(t * 6), 0)
    # 10山のうち6山が金庫へ
    op = ease(t, S[4] + .2, .6) * (1 - ease(t, SHUTT, .4)); DR.rotation_euler = (0, 0, -1.9 * op); DRF.set(t)
    for e, i, j in STK:
        x = XV + (-2.2 + i * .98 if i < 5 else -2.2 + (i - 5) * .98); y = -1.5 if i < 5 else -2.6; z = .08 + j * .14; o = [0, 1, 2, 3, 4, 7].index(i) if i in (0, 1, 2, 3, 4, 7) else None; e.rotation_euler = (.03 * (j % 2), .04 * (i % 3), 0)
        if o is not None:
            v = ease(t, MOVE + o * .2 + j * .04, .55); g = (XV - 1.25 + (o % 3) * 1.25, .4, .75 + (o // 3) * 1.15 + j * .14); p = mix((x, y, z), g, v); x, y, z = p[0], p[1] - .3 * math.sin(math.pi * v), p[2] + 1.3 * math.sin(math.pi * v)
            if t > SHUTT + .35: x, y, z = HIDE
        e.location = (x, y, z)
    b = max(0, back(t, SHUTT + .4, .35)) if t > SHUTT + .4 else 0; LK.location = (XV, -.1, .95 + .04 * math.sin(t * 6)) if b > .01 else HIDE; LK.scale = (max(b, .01),) * 3; LKF.set(t)

run(update, dict(note=(0, -.5, 3.75), sell=(1.75, -4.9, -9.2), cup=(-1.75, -4.9, -8.8), bank=(XI - 1.75, -.7, 3.3), stay=(XV, -2.6, .7)))
