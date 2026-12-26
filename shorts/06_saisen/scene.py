"""1円玉が賽銭箱へ → 1000枚の山 → 銀行で手数料1100円 → 100円のマイナス → スマホのお賽銭 → 計算しよう"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../common"))
from umi import *
fuji((-13, 150, -1), 21, 42); torii(name="賽銭"); shore(6.5, 44)
WOOD, WOOD2, PAPER, INK, VERM = mat("9A6B45", .65), mat("6E4A32", .75), mat("FFF7E6", .6, emit=.12), mat("2A1B18", .6), mat("C8321E", .5)
ALU, ALU2, STONE = mat("DDE2E8", .3, .55), mat("B9C0C9", .35, .55), mat("8C8F98", .8)
# 鳥居の前の舞台
STG = empty(); box((6.2, 7.6, .5), (0, -4.3, .15), STONE, STG, .08); box((5.8, 7.2, .1), (0, -4.3, .43), mat("B49A7A", .8), STG, .03); FLO = .48
# 賽銭箱
BOX = empty((0, -3.2, FLO)); box((2.7, 1.5, 1.35), (0, 0, .75), WOOD, BOX, .05); box((2.9, 1.7, .16), (0, 0, .1), WOOD2, BOX, .03); box((2.9, .14, .16), (0, -.78, 1.46), WOOD2, BOX, .03); box((2.9, .14, .16), (0, .78, 1.46), WOOD2, BOX, .03)
for s in (-1, 1): box((.14, 1.6, .16), (s * 1.38, 0, 1.46), WOOD2, BOX, .03)
for i in range(9): box((.08, 1.5, .1), (-1.2 + i * .3, 0, 1.43), WOOD2, BOX, .01)
mincho("賽銭", .62, (0, -.77, .42), GOLD, BOX); BF = Face(BOX, 0, -.76, 1.02, 1.15)
# 1円玉（本物の図柄は使わない）
def coin(r, face=False, parent=None):
    o = empty(parent=parent); cyl(r, r * .26, (0, 0, 0), ALU, o, r * .05, (math.pi / 2, 0, 0), 48); 
    if face:
        bpy.ops.mesh.primitive_torus_add(major_radius=r * .88, minor_radius=r * .05, rotation=(math.pi / 2, 0, 0), location=(0, -r * .13, 0)); fin(bpy.context.object, ALU2, o)
        mincho("1円", r * .62, (0, -r * .16, r * .42), mat("5B6470", .5), o); return o, Face(o, 0, -r * .15, -r * .12, r * 1.25)
    mincho("1", r * 1.3, (0, -r * .14, 0), mat("7B8490", .5), o); return o
HERO, HF = coin(.62, True); HL = [ball(.12, (q * .24, -.02, -.66), mat("5B6470", .5), HERO, (1, 1.4, .6), 14) for q in (-1, 1)]
RAIN = [(coin(.24), random.uniform(-1.1, 1.1), random.uniform(-3.7, -2.7), i / 34, random.uniform(3, 8)) for i in range(34)]
PILE = []                                                               # あふれたコイン
for i in range(60): a = random.uniform(0, 6.28); d = random.uniform(1.0, 1.7); o = coin(.24); PILE.append((o, 1.25 * d * math.cos(a), -3.2 + 1.05 * d * math.sin(a), random.uniform(0, 6)))
# 1000枚の山（10本）
ST = []
for i in range(10):
    o = empty(); x = -2.0 + (i % 5) * 1.0; y = -5.2 + (i // 5) * 1.0
    cyl(.36, 2.0, (0, 0, 1.0), ALU, o, .02); [cyl(.375, .045, (0, 0, .1 + j * .1), ALU2, o, 0, v=32) for j in range(20)]; ST.append((o, x, y))
# 銀行（-x 側の別の浮島）
BX, BY = -60, -4; BK = empty((BX, BY, 0)); box((9, 9, .5), (0, -1, .15), STONE, BK, .08); box((8.6, 8.6, .1), (0, -1, .43), mat("C9B79A", .8), BK, .03)
BN = empty((0, 1.2, FLO), BK); CRM = mat("F3EBDD", .5); box((5.2, 2.2, .35), (0, 0, .18), STONE, BN); box((4.6, 1.8, 3.2), (0, .1, 1.9), CRM, BN)
for x in (-2.05, -1.35, 1.35, 2.05): cyl(.17, 3.1, (x, -.95, 1.9), mat("FFFFFF", .5), BN)
prism([(-2.9, 0), (2.9, 0), (0, 1.35)], 2.3, (0, 0, 3.5), mat("4B6FA8", .5), BN); mincho("銀行", .72, (0, -1.2, 3.95), PAPER, BN); BNF = Face(BN, 0, -.85, 2.55, 2.1)
box((2.3, .5, .95), (0, -1.2, .65), WOOD, BN); box((2.5, .7, .1), (0, -1.2, 1.16), WOOD2, BN, .02); mincho("窓口", .42, (0, -1.47, .68), PAPER, BN)
HANDS = [ball(.26, (q * 1.75, -1.35, 1.5), CRM, BN) for q in (-1, 1)]
PAR = [coin(.42, True) for _ in range(6)]
FEE = empty(); box((3.3, .14, 1.55), (0, 0, 0), VERM, FEE, .06); box((3.1, .05, 1.35), (0, -.07, 0), PAPER, FEE, .03); mincho("手数料", .42, (0, -.12, .36), INK, FEE); mincho("1100円", .72, (0, -.12, -.25), VERM, FEE)
# 比べる柱（+x 側の別の浮島）
QX, QY = 60, -4; QS = empty((QX, QY, 0)); box((6.4, 5, .5), (0, 0, .15), STONE, QS, .08); box((6.0, 4.6, .1), (0, 0, .43), mat("B49A7A", .8), QS, .03)
H1, H2 = 3.6, 3.96; COLA = [cyl(.85, H1 / 20 * .92, (-1.3, 0, FLO + H1 / 20 * (j + .5)), ALU if j % 2 else ALU2, QS, .02, v=48) for j in range(20)]
COLB = empty((1.3, 0, FLO), QS); cyl(.85, H2, (0, 0, H2 / 2), VERM, COLB, .05, v=48); mincho("手数料", .4, (0, -.88, 2.5), PAPER, COLB); GAP = cyl(.87, H2 - H1, (1.3, 0, FLO + (H1 + H2) / 2), glow("FFD25E", 1.6), QS, .02, v=48)
LN = box((3.6, .04, .05), (0, -.9, FLO + H1), glow("FFFFFF", 1.5), QS, 0)
# スマホ
PH = empty(); box((1.5, .22, 2.7), (0, 0, 1.5), mat("24303F", .3, coat=.6), PH, .16); SCRN = box((1.3, .05, 2.35), (0, -.1, 1.5), mat("DFF4FF", .4, emit=.5), PH, .08); mincho("お賽銭", .32, (0, -.15, 2.3), VERM, PH); PF = Face(PH, 0, -.14, 1.6, 1.25)
for i in range(3):                                                      # 読み取り用の四角（本物のコードではない）
    for j in range(3):
        if (i, j) != (1, 1): box((.13, .03, .13), (-.17 + i * .17, -.14, .62 + j * .17), INK, PH, 0)
WAVES = []
for i in range(3):
    bpy.ops.mesh.primitive_torus_add(major_radius=1, minor_radius=.035, rotation=(math.pi / 2, 0, 0)); WAVES.append(fin(bpy.context.object, glow("8CF0D0", 2)))
# 気持ちの光（ハート）
P_ = [(16 * math.sin(a) ** 3 / 17, (13 * math.cos(a) - 5 * math.cos(2 * a) - 2 * math.cos(3 * a) - math.cos(4 * a)) / 17) for a in [i * math.pi / 30 for i in range(60)]]
HT = prism(P_[::-1], .4, (0, 0, 0), mat("FF6F8E", .35, emit=.5, coat=.6), None, .1)
MINI = [prism(P_[::-1], .4, (0, 0, 0), mat("FFB3C4", .4, emit=.6), None, .05) for _ in range(6)]
# 計算の看板
BD = empty(); box((3.9, .16, 2.9), (0, 0, 0), WOOD, BD, .05); box((3.65, .06, 2.65), (0, -.08, 0), PAPER, BD, .03)
RW = [mincho(s, z, (0, -.13, y), c, BD) for s, z, y, c in (("売上", .5, .88, INK), ("− 受け取るコスト", .43, .15, VERM), ("＝ 残るお金", .5, -.72, mat("1F7A5C", .5)))]; box((3.1, .03, .05), (0, -.12, -.26), INK, BD, 0)

C0 = ((1.75, 0, 4.0), (1.75, -19.5, 3.0)); CX_ = ((.55, -3.2, 1.9), (.55, -13.4, 3.5)); C1 = ((0, -4.6, 1.9), (0, -16.8, 5.4)); CB = ((BX, BY, 2.4), (BX - 1.6, BY - 14.5, 4.4)); CB2 = ((BX, BY, 2.5), (BX, BY - 12.0, 3.5))
CQ = ((QX, QY, 2.6), (QX, QY - 12.5, 3.6)); C4 = ((0, -4.4, 1.9), (0, -14.6, 3.0)); C5 = ((0, -4.4, 2.6), (0, -16.5, 2.4)); C6 = ((0, -4.4, 2.5), (0, -15, 2.9))
HOME = S[6] + D[6] * .74; FEET_ = S[2] + D[2] * .55; CNT = S[3] + .15; PAY = S[4] + D[4] * .42; HRT = S[5] + .35; RT = [S[6] + D[6] * k for k in (.0, .22, .5)]
MOVES = [(S[0] + D[0] * .4, 1.2, CX_), (S[1] - .1, .7, C1), (S[2] - .16, .001, CB), (S[2] + .3, 2.2, CB2), (S[3] - .16, .001, CQ), (S[4] - .16, .001, C4), (S[5] - .1, .9, C5), (S[6] - .1, .8, C6), (HOME, 1.3, C0)]
json.dump(dict(fee=FEET_, cnt=CNT, pay=PAY, heart=HRT, rows=RT, home=HOME, st=S[1]), open(f"{W}/events.json", "w"))
bob = lambda t, p=0: abs(math.sin(t * 7 + p))

def update(t):
    drift(t); look(*cams(t, C0, MOVES)); BF.set(t, ph=1); BNF.set(t, ph=2); PF.set(t, ph=3)
    a, z = t < S[1] + .2 or t > HOME, S[1] + .2 <= t < S[2] - .16
    BOX.location.y = -3.2 + (3.4 * ease(t, S[1] - .1, .4) if t < S[2] else 0); BOX.location.z = FLO + .03 * bob(t)
    fall = t if t < S[1] else t - END                                   # 最後に最初の画へつながる
    for i, (o, x, y, ph, w) in enumerate(RAIN):
        q = ((fall / 1.5 + ph) % 1) if a else 0
        o.location = (x, y, 8.6 - 7.2 * q * (.6 + .4 * q)) if a and (t < S[1] - .2 or t > HOME + .1) else HIDE; o.rotation_euler = (w * q * 1.5, 0, w * q)
    for i, (o, x, y, r) in enumerate(PILE):
        n = 26 + 34 * ease(t, .3, 3.5) if t < S[1] else 26 * ease(t, HOME + .2, .8)
        o.location = (x, y, FLO + .06 + .05 * (i % 3) + hop(t, .3 + i * .055, .3, .4)) if a and i < n else HIDE; o.rotation_euler = (math.pi / 2, 0, r)
    for i, (o, x, y) in enumerate(ST):
        g = back(t, S[1] + .15 + i * .13, .35) if t > S[1] + .15 + i * .13 else 0; o.location = (x, y, FLO) if g > 0 and t < S[2] - .16 else HIDE; o.scale = (1, 1, max(.01, g))
    # 主役の1円玉
    h = hop; s_ = 1; ry = .1 * math.sin(t * 7); z_ = FLO + .72 + .12 * bob(t); sad = False
    if t < S[1]: p = (1.75, -5.6, z_)
    elif t < S[2] - .16: p = (0, -6.4, z_ + h(t, S[1] + 1.5) + h(t, S[1] + 2.0))
    elif t < S[3] - .16: u = ease(t, S[2] - .1, 1.5); p = (BX - 1.75 + .2 * u, BY - 5.0 + 2.6 * u, z_ + h(t, FEET_ + .2, .4, .6)); sad = t > FEET_ + .1
    elif t < S[4] - .16: p = (QX, QY - 1.9, FLO + .72 + .02 * math.sin(t * 9)); sad = True; ry = .14 * math.sin(t * 16) * ease(t, CNT + .8, .2)
    elif t < S[5]: p = (-1.35, -6.0, z_ + h(t, PAY + .2, .4, .6) + h(t, PAY + .7, .4, .6))
    else: u = ease(t, S[5] - .05, .7); v = ease(t, S[6] - .1, .6); w = ease(t, HOME, 1.0); p = mix(mix(mix((-1.35, -6.0, z_), (0, -5.6, z_), u), (-1.6, -6.6, z_), v), (1.75, -5.6, z_), w)
    HERO.location = p; HERO.rotation_euler = (0, ry, 0); HERO.scale = (s_,) * 3; HF.set(t, sad)
    # 銀行と行進
    for i, (o, f) in enumerate(PAR):

        q = i // 2; y = BY - 2.6 - q * .85 - 3.2 * (1 - ease(t, S[2] - .1, 1.6)); x = BX + (.7 if i % 2 else 1.65)
        o.location = (x, y, FLO + .5 + .14 * bob(t, i)) if S[2] - .2 < t < S[3] - .1 else HIDE; o.rotation_euler = (0, .1 * math.sin(t * 7 + i), 0); f.set(t, t > FEET_ + .1, ph=i)
    g = back(t, FEET_, .4) if t > FEET_ else 0; FEE.location = (BX, BY - 1.6, FLO + 3.35 + .05 * math.sin(t * 4)) if g > 0 and t < S[3] - .1 else HIDE; FEE.scale = (max(.01, 1.12 * g),) * 3; FEE.rotation_euler = (0, .05 * math.sin(t * 5), 0)
    for q, o in zip((-1, 1), HANDS): o.location.z = 1.5 + .12 * math.sin(t * 6 + q) + .5 * ease(t, FEET_ - .1, .3)
    # 柱
    for j, o in enumerate(COLA): o.scale = (1, 1, 1) if t > S[3] - .1 + j * .018 else (.001,) * 3
    COLB.scale = (1, 1, max(.01, back(t, CNT + .25, .4))); fl = .5 + .5 * math.sin(t * 12); GAP.scale = (1.03 + .03 * fl,) * 2 + (1,) if t > CNT + .75 else (.001,) * 3; LN.scale = (1, 1, 1) if t > CNT + .55 else (.001,) * 3
    # スマホ
    g = back(t, S[4] + .15, .5) * (1 - ease(t, S[5] - .1, .4)) if t > S[4] + .15 else 0; PH.location = (1.0, -6.0, FLO + .05 + .05 * bob(t, 1)) if g > .01 else HIDE; PH.scale = (max(.01, g * 1.05),) * 3; PH.rotation_euler = (0, .03 * math.sin(t * 5), -.12)
    for i, o in enumerate(WAVES): q = (t - PAY - i * .22) / .8; o.location = (.9, -6.35, FLO + 1.6) if 0 < q < 1 else HIDE; o.scale = (.5 + 1.6 * max(0, min(1, q)),) * 3
    # ハート
    g = back(t, HRT, .5) * (1 - ease(t, S[6] - .15, .4)) if t > HRT else 0; k = .62 * (1 + .07 * math.sin(t * 9)); HT.location = (0, -5.4, FLO + 2.75 + .06 * math.sin(t * 3)) if g > .01 else HIDE; HT.scale = (max(.01, g * k),) * 3; HT.rotation_euler = (0, 0, .35 * math.sin(t * 2.2))
    for i, o in enumerate(MINI): q = ((t - HRT) / 1.6 + i / 6) % 1; o.location = (1.5 * math.sin(i * 2.4 + q), -5.2, FLO + 1.6 + 3 * q) if HRT + .3 < t < S[6] - .2 else HIDE; o.scale = (.16 * math.sin(math.pi * q) + .001,) * 3
    # 計算の看板
    g = back(t, S[6] - .05, .4) * (1 - ease(t, HOME, .4)) if t > S[6] - .05 else 0; BD.location = (0, -5.0, FLO + 2.95) if g > .01 else HIDE; BD.scale = (max(.01, g * 1.08),) * 3
    for o, q in zip(RW, RT): o.scale = (max(.01, back(t, q + .1, .3)),) * 3
run(update, dict(a=(QX - 1.3, QY, FLO + H1), b=(QX + 1.3, QY, FLO + H2), pile=(0, -5, 3)))
