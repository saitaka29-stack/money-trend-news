"""スタンプカードの大冒険。0歩目の勇者と2歩目の勇者が、同じ「残り8マス」を歩く"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../common"))
from kit import *

bg.inputs[0].default_value = (.62, .84, 1, 1); bg.inputs[1].default_value = .6
GRASS, SOIL, STONE = mat("58B04E", .9), mat("9A6A43", .9), mat("F4EBD3", .6)
RED, BLUE, GOLD, WD = mat("F0433A", .4, coat=.4), mat("3478F6", .4, coat=.4), mat("FFC229", .25, .6), mat("8A5530", .7)
STAMP, PAPER, SKIN, STEEL = mat("E5262B", .5, emit=.2), mat("FFF8E6", .6, emit=.08), mat("FFD0A1", .55), mat("C5CEDC", .3, .7)

# 空と、ブロックでできた浮き島
box((160, .2, 220), (0, 60, -50), mat("7CCBFF", .9, emit=.55), bevel=0)
for x, y, z, k in ((-9, 44, 17, 1.5), (9, 50, 21, 1.8), (0, 54, 27, 1.3), (-8, 40, 5, 1.2), (9, 40, 8, 1)):
    for dx, dz, w in ((0, 0, 5), (1.2, .9, 2.6), (-1.3, .5, 1.6)): box((w * k, 1, .95 * k), (x + dx * k, y, z + dz * k), mat("FFFFFF", .9, emit=.35), bevel=.05)
random.seed(8)
box((8.6, 26, 1), (0, 9.5, -.5), GRASS, bevel=.06); box((8.3, 25.6, 2.2), (0, 9.5, -1.9), SOIL, bevel=.1)
for i in range(40):                                                       # 島のふちの段々と草
    q = random.choice((-1, 1)); y = random.uniform(-2.5, 22); w = random.uniform(.8, 1.6); box((w, w, .3), (q * random.uniform(3.7, 4.3), y, .02 + random.random() * .12), mat(random.choice(("4EA446", "6CC25C", "58B04E")), .85), bevel=.04)
for x, y, k in ((-3.6, 6.5, 1), (3.7, 9, 1.15), (-3.7, 13.5, 1.2), (3.6, 16.5, 1), (-3.5, 1.5, .8), (3.6, 2.8, .85)):
    box((.38 * k, .38 * k, 1.1 * k), (x, y, .55 * k), WD); box((1.5 * k, 1.5 * k, 1.0 * k), (x, y, 1.5 * k), mat("3FA653", .85), bevel=.05); box((1.0 * k, 1.0 * k, .7 * k), (x, y, 2.3 * k), mat("52BD63", .85), bevel=.05)

# 2本の道：左は8マスを0から、右は10マスを2から。ゴールまでの残りは同じ8マス
XA, XB, Y0, PT = -1.5, 1.5, 2.2, 1.55
def tile(x, y, n, col):
    e = empty((x, y, .1)); box((1.35, 1.25, .22), (0, 0, 0), STONE, e, .07); box((1.05, .95, .04), (0, 0, .11), mat(col, .6), e, .03); text(str(n), .72, (0, 0, .145), WHITE, e, (0, 0, 0)); return e
TA = [tile(XA, Y0 + i * PT, i + 1, "F2938C") for i in range(8)]; TB = [tile(XB, Y0 + (i - 2) * PT, i + 1, "8DB4F7") for i in range(10)]
def flower(r_, parent, loc, rot=(0, 0, 0)):
    """スタンプの花まる"""
    e = empty(loc, parent); e.rotation_euler = rot
    cyl(r_, .05, (0, 0, 0), STAMP, e, rot=(math.pi / 2, 0, 0), v=40, bevel=.01); cyl(r_ * .84, .056, (0, 0, 0), PAPER, e, rot=(math.pi / 2, 0, 0), v=40, bevel=.01)
    for k in range(5): a = math.pi / 2 + k * 2 * math.pi / 5; ball(r_ * .3, (r_ * .38 * math.cos(a), -.02, r_ * .38 * math.sin(a)), STAMP, e, (1, .22, 1), 16)
    ball(r_ * .2, (0, -.06, 0), PAPER, e, (1, .4, 1), 14); return e
SA = [flower(.44, None, (XA, Y0 + i * PT, .27), (-math.pi / 2, 0, 0)) for i in range(8)]; SB = [flower(.44, None, (XB, Y0 + (i - 2) * PT, .27), (-math.pi / 2, 0, 0)) for i in range(10)]
# ゴール：ごほうびのコーヒー
YG = Y0 + 8 * PT + .5
box((7, 3.4, .5), (0, YG + 1, .25), STONE, bevel=.08); box((5.6, 2.6, .4), (0, YG + 1.2, .65), mat("FFE08A", .5), bevel=.08)
CUP = empty((0, YG + 1.1, .85)); cyl(1.0, 1.7, (0, 0, .9), WHITE, CUP, bevel=.12); cyl(.86, .06, (0, 0, 1.74), mat("5A2E14", .25), CUP); CF = Face(CUP, 0, -1.0, 1.0, 2.0)
line([(1.0 + .55 * math.sin(math.pi * i / 10), 0, .5 + .85 * i / 10) for i in range(11)], .13, WHITE, CUP); cyl(1.45, .12, (0, 0, .04), mat("F0433A", .4), CUP, bevel=.04)
STM = [ball(.22, (0, 0, 0), mat("FFFFFF", 1, emit=.3), CUP, seg=14) for _ in range(5)]
for x in (-3, 3):
    box((.5, .5, 3.6), (x, YG + 1.4, 2), STONE); f = empty((x, YG + 1.4, 4.1)); box((.1, .1, 1.6), (0, 0, 0), WD, f); box((1.2, .06, .7), (.6, 0, .4), RED if x < 0 else BLUE, f, .03)

def hero(m, hair):
    r = empty(); b = empty(parent=r)
    ball(.42, (0, 0, .55), m, b, (1, .85, 1.1)); cyl(.40, .11, (0, 0, .5), WD, b, bevel=.03).scale = (1, .88, 1); box((.16, .06, .14), (0, -.36, .5), GOLD, b, .02)
    ball(.45, (0, 0, 1.3), SKIN, b); f = Face(b, 0, -.42, 1.24, 1.02); ball(.47, (0, .1, 1.42), mat(hair, .6), b, (1, .92, .85))
    cyl(.475, .1, (0, .0, 1.48), GOLD, b, bevel=.03); ball(.1, (0, -.47, 1.5), m, b)
    prism([(-.3, .95), (.3, .95), (.5, .12), (-.5, .12)], .07, (0, .42, 0), mat("F0433A" if hair != "3A2A20" else "FFB52E", .7), b, .03)     # マント
    for q in (-1, 1): ball(.13, (q * .43, -.08, .66), SKIN, b)
    sw = empty((.5, -.12, .72), b); box((.1, .05, .8), (0, 0, .5), STEEL, sw, .02); box((.34, .1, .08), (0, 0, .1), GOLD, sw, .02)
    ft = [ball(.14, (q * .18, -.06, .08), WD, r, (1, 1.4, .7)) for q in (-1, 1)]; return r, b, f, ft
HA, HB = hero(RED, "3A2A20"), hero(BLUE, "D9912F")

# スタンプカード（道の手前に、別の場所として置く）
KY = -70
box((60, 60, .4), (0, KY + 10, -3.2), GRASS, bevel=0); box((60, .2, 60), (0, KY + 26, 10), mat("7CCBFF", .9, emit=.55), bevel=0)
for x, z, k in ((-7, 5, 1), (7, 8, 1.2), (-6, 12, 1.1)):
    for dx, dz, w in ((0, 0, 5), (1.2, .9, 2.6), (-1.3, .5, 1.6)): box((w * k, 1, .95 * k), (x + dx * k, KY + 22, z + dz * k), mat("FFFFFF", .9, emit=.35), bevel=.05)
for i in range(14): x = -13 + i * 2; h = 1.2 + 1.3 * ((i * 5) % 4) / 3; box((2, 2, h), (x, KY + 12 + (i % 3), -3 + h / 2), mat(("5DBD52", "3FA653", "52BD63")[i % 3], .85), bevel=.05)
CARD = empty((0, KY, 0)); box((6.0, .2, 4.3), (0, 0, 0), PAPER, CARD, .12); box((6.2, .16, 4.5), (0, .06, 0), mat("8A4B2A", .6), CARD, .14)
box((5.6, .06, .8), (0, -.1, 1.55), mat("8A4B2A", .6), CARD, .05); text("スタンプカード", .56, (0, -.16, 1.55), WHITE, CARD)
SLOT = [(-2.2 + 1.1 * (i % 5), .45 - 1.35 * (i // 5)) for i in range(10)]
for i, (x, z) in enumerate(SLOT):
    cyl(.47, .03, (x, -.1, z), mat("C9A06A", .7), CARD, rot=(math.pi / 2, 0, 0), v=40, bevel=0); cyl(.43, .04, (x, -.105, z), mat("FFFFFF", .7), CARD, rot=(math.pi / 2, 0, 0), v=40, bevel=0); text(str(i + 1), .4, (x, -.14, z), mat("D8C3A0", .7), CARD)
CS = [flower(.5, CARD, (*[SLOT[i][0]], -.17, SLOT[i][1])) for i in range(2)]
TOOL = empty(); cyl(.52, .35, (0, 0, 0), RED, TOOL, rot=(math.pi / 2, 0, 0), bevel=.06); cyl(.24, .8, (0, -.5, 0), WD, TOOL, rot=(math.pi / 2, 0, 0)); ball(.42, (0, -1.0, 0), WD, TOOL); TF = Face(TOOL, 0, -1.36, .02, .95)
# 店員 → 魔法使い
CL = empty(); CB = empty(parent=CL); ball(.62, (0, 0, .7), mat("FFFFFF", .7), CB, (1, .85, 1.15)); box((.74, .1, .85), (0, -.52, .62), mat("2F8F6B", .6), CB, .08); ball(.6, (0, 0, 1.75), SKIN, CB); CFC = Face(CB, 0, -.56, 1.7, 1.35); ball(.62, (0, .13, 1.88), mat("4A3020", .6), CB, (1, .92, .88))
for q in (-1, 1): ball(.17, (q * .62, -.2, .85), SKIN, CB)
HAT = empty((0, 0, 2.15), CB); PUR = mat("6B3FD4", .6); cyl(.95, .1, (0, 0, 0), PUR, HAT, bevel=.04); bpy.ops.mesh.primitive_cone_add(radius1=.6, radius2=.04, depth=1.35, location=(0, 0, .7), vertices=40); fin(bpy.context.object, PUR, HAT); cyl(.61, .14, (0, 0, .13), GOLD, HAT)
WAND = empty((.75, -.3, .9), CB); box((.08, .08, 1.0), (0, 0, .4), WD, WAND, .02); ball(.17, (0, 0, 1.0), GOLD, WAND)
SPK = [box((.2, .2, .2), (0, 0, 0), mat(c, .4, emit=.9), bevel=.02) for c in ("FFE14A", "FF7AD1", "7AF0FF", "FFFFFF") * 6]

area((-7, -8, 13), (0, 5, 0), 5, 1250, (1, .95, .86)); area((8, 4, 14), (0, 10, 0), 6, 550, (.95, .97, 1)); area((2, -11, 4.5), (0, 4, 1), 4, 750, (1, .97, .92)); area((-5, KY - 10, 8), (0, KY, 0), 5, 900, (1, .95, .88)); area((6, KY - 9, 4), (0, KY, 0), 5, 500, (.9, .95, 1)); area((0, 15, 14), (0, YG, 0), 5, 900, (1, .95, .85))

d = D; cd_ = lambda z, y, tz=0: ((0, KY, tz), (0, KY - y, z))
HOOK = cd_(.6, 14.4, -.4); CARD2 = cd_(.4, 15.5, -1.0); CW = S[2] - .16; WORLD = ((0, 5.6, 0), (0, -15.5, 16.5)); START = ((0, 2.7, .4), (0, -10.5, 7.8))
P1, P2 = .5, .95; HAS = S[4] + d[4] * .22; GOAL = S[4] + d[4] * .74; GIFT = S[6] + d[6] * .5; LV = S[6] + d[6] * .86
MAGIC = S[1] + d[1] * .62
json.dump(dict(p=[P1, P2], cw=CW, magic=MAGIC, count=S[3] + .1, run=HAS, goal=GOAL, gift=GIFT, lv=LV, sit=S[4] + d[4] * .5), open(f"{W}/events.json", "w"))
RUNCAM = ((.2, 7.6, .4), (0, -9.0, 12.5)); BC = ((XB, 8.5, .9), (1.0, .2, 3.4)); AC = ((XA + .3, 2.0, .9), (-.7, -9.0, 3.8))
MOVES = [(S[2] + d[2] * .55, .9, START), (S[3] - .1, .8, WORLD), (HAS, 1.4, RUNCAM), (S[5] - .1, .7, WORLD), (S[6] - .1, .7, AC)]
ya = Y0 - PT; hb0 = Y0 - PT + 0                                             # 0歩目と2歩目は、ゴールから同じ距離

def update(t):
    for o in SPK: o.location = HIDE
    for c in (CS[0], CS[1], TOOL, CL): c.location = HIDE
    if t < CW:                                                             # カードの場面
        look(*cams(t, HOOK, [(S[1] - .2, .7, CARD2)])); CARD.rotation_euler = (.02 * math.sin(t * 2), 0, .05 * math.sin(t * 1.4)); CARD.location = (0, KY, .5 + .06 * math.sin(t * 2.2))
        for i, p in enumerate((P1, P2)):
            if t >= p: CS[i].location = (SLOT[i][0], -.17, SLOT[i][1]); s = 1 + .35 * (1 - cl((t - p) / .2)); CS[i].scale = (s, 1, s)
        if t < 1.9:
            x, z = keyed(t, [(P1 + .12, SLOT[0]), (P2 - .12, SLOT[1]), (1.35, SLOT[1]), (1.9, (4.5, 3))]); near = max(math.exp(-((t - p) / .07) ** 2) for p in (P1, P2)); TOOL.location = (x, KY - 1.7 + 1.35 * near, z + .5); TF.set(t, ph=1); TOOL.rotation_euler = (0, .1 * math.sin(t * 9), 0)
        if t > S[1] - .3:
            u = back(t, S[1] - .3, .5); CL.location = (0, KY - 2.2, -6 + 3.0 * u); CL.scale = (1.15,) * 3; wz = t > MAGIC
            HAT.scale = (back(t, MAGIC, .35) if wz else .001,) * 3; WAND.scale = (1 if wz else .001,) * 3; CFC.set(t, not wz, 1); CB.rotation_euler = (0, .05 * math.sin(t * (26 if not wz else 5)), 0); WAND.rotation_euler = (0, .5 * math.sin(t * 6), 0); CB.location.z = hop(t, MAGIC, .5, .5)
            for i, o in enumerate(SPK):
                v = (t - MAGIC) / 1.3 - .01 * i
                if 0 < v < 1: an = i * 2.4; ra = .5 + 3.2 * v ** .6; o.location = (ra * math.cos(an), KY - 2.6, -1.0 + ra * .9 * math.sin(an) + .6 * v); s = 1.2 * (1 - v); o.scale = (s, s, s); o.rotation_euler = (t * 4 + i, t * 5, 0)
        HA[0].location = HB[0].location = HIDE; return
    look(*(cams(t, ((0, 3.5, .5), (0, -12, 9.4)), MOVES))); CF.set(t, ph=2); CUP.location.z = .85 + .12 * abs(math.sin(t * 4)) * (t > GOAL); CUP.rotation_euler = (0, .03 * math.sin(t * 3), 0)
    for i, o in enumerate(STM): v = (t * .45 + i / 5) % 1; o.location = (.35 * math.sin(i * 2 + t * 1.5), 0, 1.8 + 1.7 * v); s = 1.3 * math.sin(math.pi * v); o.scale = (s, s, s)
    # 赤の勇者：3マスで座りこむ。最後に2マスのプレゼントで立ち上がる
    r, b, f, ft = HA; reset = t > S[5] + .1
    if reset: n = 0
    else: n = 3 * cl((t - HAS) / 1.6)
    stepA = n if not reset else 2 * ease(t, GIFT + .35, .7)
    movA = 0 < n < 3 or (reset and GIFT + .35 < t < GIFT + 1.05); sit = ease(t, HAS + 1.7, .3) if not reset else (1 - ease(t, GIFT, .25))
    r.location = (XA, ya + stepA * PT, .2 + (abs(math.sin(stepA * math.pi)) * .4 if movA else 0)); r.scale = (1.15,) * 3; f.set(t, sit > .3 or (t < HAS and t > S[3]), 1)
    b.location = (0, 0, -.22 * sit + hop(t, GIFT, .4, .6) + (1.0 * abs(math.sin((t - LV) * math.pi / .62)) if t > LV else 0) + hop(t, S[2] + .3, .4, .4)); b.rotation_euler = (.22 * sit, .05 * math.sin(t * 3), 2 * math.pi * ease(t, LV, .6) if t > LV else .5 if movA and sit < .1 else 0)
    for i, o in enumerate(ft): o.location = ((-1, 1)[i] * .18, -.06 - .3 * sit, .08)
    # 青の勇者：2マスもらって、ゴールまで走る
    r, b, f, ft = HB; nb = 8.6 * cl((t - HAS) / (GOAL - HAS)) if not reset else 0
    if reset: nb = 8.6 * cl((t - S[5] - .2) / (S[6] - S[5] - .4)) if t < S[6] - .1 else 8.6
    mov = 0 < nb < 8.6; r.location = (XB, ya + nb * PT, .2 + (abs(math.sin(nb * math.pi)) * .55 if mov else .3 + .5 * abs(math.sin(t * 6)) if nb > 8 else hop(t, S[2] + d[2] * .5, .4, .5))); r.scale = (1.15,) * 3; f.set(t, False, 3)
    b.rotation_euler = (0, .06 * math.sin(t * 8), 2.6 if mov and t < S[5] else .9 if mov else 0); b.location = (0, 0, 0)
    for i in range(8): on = stepA >= i + .7 and t > CW; SA[i].location = (XA, Y0 + i * PT, .27) if on else HIDE
    for i in range(10): on = i < 2 or nb >= i - 2 + .7; SB[i].location = (XB, Y0 + (i - 2) * PT, .27) if on else HIDE
    if t < S[3] + .1 or t > S[4]: pass
    for i in range(8):                                                     # 残り8マスが順番に光って跳ねる
        h = hop(t, S[3] + .15 + i * .12, .3, .3); TA[i].location.z = TB[i + 2].location.z = .1 + h
    for i, o in enumerate(SPK):                                            # ゴール・プレゼント・レベルアップのきらきら
        for q, (cx, cy, cz) in ((GOAL, (XB, YG, 2)), (GIFT, (XA, ya, 1.6)), (LV, (XA, ya + 2 * PT, 1.8))):
            v = (t - q) / 1.0 - .008 * i
            if 0 < v < 1: an = i * 2.4; ra = .4 + 2.6 * v ** .6; o.location = (cx + ra * math.cos(an), cy - .6, cz + ra * math.sin(an)); s = 1.0 * (1 - v); o.scale = (s, s, s); o.rotation_euler = (t * 4 + i, t * 5, 0)

run(update, dict(red=(XA, ya, 2.6), blue=(XB, ya, 2.6), cup=(0, YG + 1, 3.3), t2=(XB, Y0 - PT * 1.5, .4), mid=(0, Y0 + 3.5 * PT, .4), s0=(SLOT[0][0], KY, SLOT[0][1] + .5), s1=(SLOT[1][0], KY, SLOT[1][1] + .5)))
