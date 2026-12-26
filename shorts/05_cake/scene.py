"""売れすぎてつぶれたケーキ屋。大注文 → 先に出ていくお金 → 2か月後の代金 → 金庫が空 → シャッター → 現金が戻ってまた開店"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../common"))
from kit import *

GOLD, STEEL = mat("FFBE1A", .22, .85), mat("C9CED6", .25, 1)
RED, NAVY, CREAM, BERRY = mat("E5383B", .4, coat=.4), mat("22304F", .5), mat("FFF6E4", .5, coat=.2), mat("F0384A", .3, coat=1)
SPONGE, PK, BLU = mat("F2C078", .7), mat("FF9DB5", .45, coat=.3), mat("2F7BF6", .35, coat=.5)
FY = math.pi / 2; XH, XR, XC = -13, 16, 34            # ホテル・2か月後の道・3社の場所

def stage(x, wall, floor, w): box((w, .2, 40), (x, 7, 12), mat(wall, .9), bevel=0); box((w, 30, .4), (x, 0, -.2), mat(floor, .8), bevel=0)
stage(0, "9BE3D0", "5FC9B0", 15); stage(XH, "8FB8FF", "5E92EE", 11); stage(XR, "FFD25E", "F2A93B", 17); stage(XC, "B9A4F5", "8F76DE", 19)

def coin(r=.24, p=None):
    e = empty(parent=p); cyl(r, .09, (0, 0, 0), GOLD, e, .02, v=24); cyl(r * .68, .1, (0, 0, 0), mat("FFD65A", .3, .6), e, .01, v=20)
    return e
def cake(k=1, face=False):
    """いちごのケーキ（ホール）"""
    r = empty(); cyl(.75 * k, .3 * k, (0, 0, .15 * k), SPONGE, r, .04 * k); cyl(.77 * k, .1 * k, (0, 0, .33 * k), BERRY, r, .03 * k); cyl(.75 * k, .3 * k, (0, 0, .5 * k), SPONGE, r, .04 * k)
    cyl(.82 * k, .24 * k, (0, 0, .74 * k), WHITE, r, .1 * k)
    for i in range(6): a = i * math.pi / 3 + .3; ball(.15 * k, (math.cos(a) * .55 * k, math.sin(a) * .55 * k, .96 * k), BERRY, r, (1, 1, 1.25), 16)
    return r, Face(r, 0, -.8 * k, .42 * k, 1.1 * k) if face else None

# ---- ケーキ屋 ----
SX = -.95; SH = empty((SX, 1.2, 0))
box((4.0, 2.0, 4.1), (0, 0, 2.05), CREAM, SH, .1); box((4.2, 2.2, .3), (0, 0, 4.15), PK, SH, .1)
box((2.6, .1, 2.0), (0, -1.0, 1.15), mat("5A3A2E", .7), SH, .03)
for i in range(3): c = cake(.42)[0]; c.parent = SH; c.location = (-.8 + i * .8, -1.05, .98)
box((2.7, .5, .8), (0, -1.1, .5), PK, SH, .08)
for i in range(7): box((.6, 1.0, .12), (-1.8 + i * .6, -1.35, 2.75), (PK, WHITE)[i % 2], SH, .05).rotation_euler = (.55, 0, 0)
box((2.6, .14, .62), (0, -1.08, 3.5), mat("B8455F", .4, coat=.4), SH, .1); text("ケーキ屋", .46, (0, -1.17, 3.5), WHITE, SH)
SHUT = empty((0, 0, 0), SH); box((2.75, .1, 2.2), (0, -1.42, 1.1), STEEL, SHUT, .03)
for i in range(7): box((2.75, .06, .07), (0, -1.48, .2 + i * .3), mat("9AA3B2", .4, .6), SHUT, .02)
box((1.7, .06, .75), (0, -1.54, 1.25), WHITE, SHUT, .06); text("閉店", .55, (0, -1.6, 1.25), RED, SHUT)
TOP, TF = cake(1.75, True); TOP.parent = SH; TOP.location = (0, 0, 4.3)   # 屋根のケーキ＝主人公

# ---- 金庫（コインの柱が見える） ----
TX = 2.05; TK = empty((TX, .3, 0)); box((1.5, 1.3, 1.25), (0, 0, .62), BLU, TK, .15); TKF = Face(TK, 0, -.67, .72, 1.5)
box((1.4, .1, 3.7), (0, .55, 3.0), mat("22304F", .6), TK, .03); [box((.1, 1.2, 3.7), (x, 0, 3.0), STEEL, TK, .03) for x in (-.7, .7)]
box((1.6, 1.3, .16), (0, 0, 4.9), BLU, TK, .06); box((1.25, .12, .42), (0, -.62, 5.2), BLU, TK, .08); text("金庫", .34, (0, -.7, 5.2), WHITE, TK)
random.seed(3); ROWS = 13; TC = []
for lv in range(ROWS):
    for i in range(4): e = coin(.27); TC.append((e, (TX + (-.31, .31, -.31, .31)[i] + random.uniform(-.03, .03), .3 + (-.28, -.28, .25, .25)[i], 1.36 + lv * .25), (random.uniform(-.35, .35), random.uniform(-.35, .35), 0)))

# ---- お客さん・材料・シェフ ----
def person(c, hat=None):
    r = empty(); ball(.42, (0, 0, .5), mat(c, .5, coat=.2), r, (1, .9, 1.2)); f = Face(r, 0, -.36, .62, .8)
    if hat: cyl(.24, .16, (0, 0, 1.02), WHITE, r, .03); ball(.3, (0, 0, 1.2), WHITE, r, (1, 1, .65), 18)
    return r, f
CU = [person(c) for c in ("FF8A1F", "2F7BF6", "8A5BE0", "1FBF5B", "FFD33D")]
CHEF, CHF = person("FFD9B8", True)
FL = empty(); box((.85, .6, 1.05), (0, 0, .55), mat("E8D3A8", .8), FL, .16); text("小麦粉", .23, (0, -.32, .28), mat("6B4A22", .6), FL); FLF = Face(FL, 0, -.31, .7, .8)
MK = empty(); box((.6, .6, .85), (0, 0, .43), WHITE, MK, .05); prism([(-.3, .85), (.3, .85), (0, 1.12)], .6, (0, 0, 0), BLU, MK); box((.62, .62, .2), (0, 0, .15), BLU, MK, .03); MKF = Face(MK, 0, -.32, .6, .75)
SUP = [(FL, FLF), (MK, MKF), (CHEF, CHF)]
OUT = [coin(.26) for _ in range(26)]
PILE = [cake(.62)[0] for _ in range(6)]                 # 作っても作っても増えるケーキ

# ---- ホテル ----
HO = empty((XH, 1.5, 0)); box((4.0, 2.0, 6.2), (0, 0, 3.1), mat("F7EBD3", .5, coat=.2), HO, .12); box((4.3, 2.2, .35), (0, 0, 6.3), mat("B8860B", .3, .7), HO, .1)
box((2.6, .3, .8), (0, -.2, 7.0), NAVY, HO, .1); text("HOTEL", .62, (0, -.38, 7.0), mat("FFE03A", .4, emit=.6), HO)
for i in range(4):
    for z in (3.9, 5.1): box((.55, .1, .75), (-1.35 + i * .9, -1.0, z), mat("FFD86B", .4, emit=.35), HO, .06)
box((1.2, .12, 1.15), (0, -1.02, .58), mat("7C431E", .5), HO, .08); HOF = Face(HO, 0, -1.02, 2.35, 2.6)
def slip():
    r = empty(); box((1.15, .06, 1.35), (0, 0, 0), WHITE, r, .05); text("注文書", .27, (0, -.05, .42), RED, r); text("300個", .36, (0, -.05, -.05), NAVY, r); box((.8, .03, .06), (0, -.04, -.42), mat("C9CED6", .5), r, .01)
    return r
SL = [slip() for _ in range(7)]

# ---- 2か月後の代金 ----
box((14, 2.4, .1), (XR, -.2, .05), mat("8A6A3A", .8)); [box((.7, .16, .06), (XR - 6 + i * 1.5, -.2, .12), WHITE, None, .02) for i in range(9)]
BAG = empty(); ball(.95, (0, 0, .95), mat("C98A4B", .7), BAG, (1.05, .85, 1)); cyl(.3, .35, (0, 0, 1.95), mat("C98A4B", .7), BAG, .05); cyl(.36, .12, (0, 0, 1.85), RED, BAG, .04); BGF = Face(BAG, 0, -.8, 1.15, 1.7)
box((1.05, .08, .5), (0, -.86, .5), WHITE, BAG, .05); text("代金", .42, (0, -.92, .5), NAVY, BAG)
FT = [ball(.24, (0, 0, 0), mat("7C431E", .6), None, (1.3, 1, .7), 16) for _ in (0, 1)]
SG = empty((XR, 1.6, 0)); cyl(.12, 3.6, (0, 0, 1.8), mat("7C431E", .6), SG); box((3.9, .2, 1.25), (0, -.15, 4.1), WHITE, SG, .12); box((3.6, .1, 1.0), (0, -.24, 4.1), mat("1FA35B", .4, coat=.3), SG, .1); text("2か月後", .78, (0, -.32, 4.1), WHITE, SG)

# ---- 帳簿 ----
BOOK = empty(HIDE); box((2.5, .3, 1.8), (0, 0, 0), mat("1FA35B", .4, coat=.4), BOOK, .08); box((2.2, .1, 1.55), (0, -.14, 0), CREAM, BOOK, .04)
text("帳簿：黒字", .4, (0, -.22, .48), NAVY, BOOK); BKF = Face(BOOK, 0, -.2, -.1, 1.4)

# ---- 3社 ----
CO = []
for i, c in enumerate(("7C8AA5", "FF8A1F", "7C8AA5")):
    e = empty((XC - 2.05 + i * 2.05, .5, 0)); h = (3.6, 4.4, 3.2)[i]; box((1.75, 1.5, h), (0, 0, h / 2), mat(c, .45, coat=.3), e, .1); box((1.85, 1.6, .2), (0, 0, h), NAVY, e, .05)
    for z in range(2):
        for x in (-.45, .45): box((.45, .1, .4), (x, -.74, h - .55 - z * .65), mat("FFE9A8", .4, emit=.3 if i == 1 else 0), e, .04)
    CO.append((e, Face(e, 0, -.78, 1.25, 1.6), h))
FLAG = empty((0, 0, 4.4), CO[1][0]); cyl(.06, 1.7, (-.6, 0, .85), STEEL, FLAG); box((1.5, .1, .85), (.18, 0, 1.35), mat("1FA35B", .4, coat=.4), FLAG, .06); text("黒字", .5, (.18, -.07, 1.35), WHITE, FLAG)

for x in (0, XH, XR, XC):
    area((x - 4, -8, 12), (x, 0, 3), 4, 1000, (1, .95, .86)); area((x + 5, -9, 5), (x, 0, 3), 5, 430, (.85, .92, 1))

C0 = ((-.05, 0, 2.5), (-.05, -14.9, 3.9)); CH = ((XH, 0, 3.0), (XH, -14.5, 4.6)); CP = ((-.03, 0, 2.3), (-.03, -14.6, 3.8)); CR = ((XR, 0, 2.3), (XR, -11.8, 3.2)); CC = ((XC, 0, 2.8), (XC, -14.0, 3.6)); CT = ((.3, 0, 2.4), (.3, -13.7, 3.6))
YEN = S[2] + D[2] * .58
MOVES = [(S[1] - .3, .7, CH), (S[1] + 1.55, .8, C0), (S[2] - .1, .6, CP), (YEN - .3, .6, CR), (S[3] - .4, .6, CP), (S[4] - .2, .6, C0), (S[4] + 1.15, .5, CT), (S[4] + D[4] * .6, .4, C0), (S[5] - .4, .7, CC), (S[6] - .4, .7, C0)]
SLAM = S[0] + 2.6; OPEN1 = S[1] + .5; SLAM2 = S[4] + D[4] * .66; REFILL = S[6] + 1.1; OPEN2 = S[6] + 1.9
PAY = S[2] + .35; GROW = S[3] + .05; BOOKT = S[4] + .1
json.dump(dict(slam=[SLAM, SLAM2], open=[OPEN1, OPEN2], pay=PAY, yen=YEN, grow=GROW, book=BOOKT, empty=S[4] + 1.4, refill=REFILL, slips=[S[1] + .75 + i * .18 for i in range(7)], tilt=S[5] + .75, flag=S[5] + D[5] * .7), open(f"{W}/events.json", "w"))
def level(t):
    if t > REFILL: return ROWS * ease(t, REFILL, 1.1)
    return ROWS - 4.5 * ease(t, PAY + .2, 2.0) - 6 * ease(t, GROW + .2, D[3]) - 2.5 * ease(t, S[4] + .3, 1.1)
OT = [PAY + i * .22 for i in range(9)] + [GROW + i * .21 for i in range(17)]
SPOT = [(-2.4, -1.75), (-1.2, -2.1), (0, -2.0)]        # 材料とシェフの立ち位置

def update(t):
    look(*cams(t, C0, MOVES)); LP = t if t < S[1] + 1 else t - END      # 冒頭と最後で動きをつなぐ
    if SLAM - .05 < t < OPEN1 + .3: closed = max(0, back(t, SLAM, .28)) * (1 - ease(t, OPEN1, .3))
    elif t > SLAM2: closed = max(0, back(t, SLAM2, .28)) * (1 - ease(t, OPEN2, .5))
    else: closed = 0
    shut = closed > .5; k = min(1.0, max(.1, closed)); SHUT.scale = (1, 1, k); SHUT.location = (0, 0, 2.25 * (1 - k))   # 上からおりる
    shake = sum(.08 * math.sin(t * 60) * (1 - (t - a - .2) / .4) for a in (SLAM, SLAM2) if a + .2 < t < a + .6)
    SH.location = (SX + shake, 1.2, 0)
    TOP.scale = (1, 1, 1 + .03 * math.sin(LP * 7) - .12 * cl(closed)); TOP.rotation_euler = (0, .035 * math.sin(LP * 3.5), 0); TF.set(t, shut or S[3] + D[3] * .5 < t < S[4] - .2)
    lv = level(t); TKF.set(t, lv < 7, 1); TK.scale = (1, 1, 1 + .008 * math.sin(LP * 5))
    for i, (e, p, ro) in enumerate(TC):
        u = lv - i / 4; q = cl(u * 3); e.location = (p[0], p[1], p[2] + (1.6 * (1 - cl(u * 4)) if t > REFILL else 0)) if u > .02 else HIDE; e.rotation_euler = ro; e.scale = (max(q, .001),) * 3
    for i, (r, f) in enumerate(CU):                      # お客さんの列：ぴょんぴょん → 閉店でがっかり
        on = t < S[1] + .7 or t > S[6] - .1; x = (-2.6, -1.65, -.7, .25, 1.2)[i]; r.location = (x, -2.1 - .35 * (i % 2), .3 * abs(math.sin(LP * 5 + i * .9)) * (not shut)) if on else HIDE
        r.rotation_euler = (0, 0, .12 * math.sin(LP * 3 + i)); f.set(t, shut, i)
    HO.scale = (1, 1, 1 + .02 * math.sin(t * 6)); HOF.set(t)
    for i, r in enumerate(SL):                           # ホテルから注文書が飛ぶ → 店の前に降ってくる
        u = t - S[1] - .75 - i * .18; r.location = HIDE; q = (i * .37 % 1) - .5
        if 0 < u < .75 and t < S[1] + 1.8: r.location = (XH + q * 2 + u * 7, -.9 - i * .1, 1.0 + 6 * u - 1.5 * u * u); r.rotation_euler = (0, u * 3, 0)
        elif S[1] + 1.8 < t < S[2] + .1: v = ease(t, S[1] + 1.8 + i * .1, .4); r.location = (SX - 1.5 + (i % 4) * 1.0 + (i // 4) * .5, -1.6 - i * .16, .75 + (i // 4) * .95 + 8 * (1 - v)); r.rotation_euler = (0, (1 - v) * 4 + .2 * math.sin(i * 2), 0)
    for i, (r, f) in enumerate(SUP):                     # 材料とシェフへ、金庫からお金が出ていく
        a = S[2] + .05 + i * .15; r.location = HIDE; r.scale = (1.35,) * 3
        if a < t < S[4] - .1: x, y = SPOT[i]; r.location = (x, y, 6 * (1 - ease(t, a, .3)) + .18 * abs(math.sin(t * 6 + i)))
        f.set(t, False, i)
    for i, e in enumerate(OUT):
        u = (t - OT[i]) / .65; e.location = HIDE
        if 0 < u < 1: x, y = SPOT[i % 3]; p = mix((TX, -.4, 1.3 + .25 * lv), (x, y, 1.2), u); e.location = (p[0], p[1] - .8 * math.sin(math.pi * u), p[2] + 1.7 * math.sin(math.pi * u)); e.rotation_euler = (u * 7, u * 3, 0)
    for i, r in enumerate(PILE):                         # 注文分のケーキが積み上がる
        a = GROW + .1 + i * .42; v = ease(t, a, .3); r.location = (1.35 + (i % 2) * 1.05, -2.3, .02 + (i // 2) * .62 + 6 * (1 - v)) if a < t < S[4] - .1 else HIDE
    # 2か月後の道をのんびり歩く代金
    x = XR + 1.6 - .95 * (t - YEN); st = t * 5; BAG.location = (x, -.6, .22 + .1 * abs(math.sin(st))) if t < S[4] else HIDE; BAG.rotation_euler = (0, .1 * math.sin(st), -.25); BGF.set(t)
    for q, o in enumerate(FT): o.location = (x - .1 + (.5 if q else -.35) + .22 * math.sin(st + q * math.pi), -.75, .24 + .16 * max(0, math.cos(st + q * math.pi)))
    if t > S[4]: FT[0].location = FT[1].location = HIDE
    b = back(t, BOOKT, .35) if BOOKT < t < SLAM2 - .1 else 0
    BOOK.location = (SX, -2.0, 1.55 + .1 * math.sin(t * 6)) if b > .01 else HIDE; BOOK.scale = (max(b, .01) * 1.15,) * 3; BKF.set(t)
    for i, (e, f, h) in enumerate(CO):                   # 3社が倒れかけ、まんなかだけ黒字の旗
        a = S[5] + .75 + i * .25; v = back(t, a, .45) if t > a else 0
        e.rotation_euler = (.02, (-.13, .07, .13)[i] * v, 0); e.location.z = -.25 * v; f.set(t, v > .3, i)
    a = S[5] + D[5] * .7; FLAG.scale = (max(back(t, a, .35) if t > a else 0, .001),) * 3; FLAG.rotation_euler = (0, .06 * math.sin(t * 7), 0)

run(update, dict(tank=(TX, -.4, 3.2), sup=(-1.8, -2, 2.1), chef=(SPOT[2][0], -2, 2.2), bag=(XR, -.6, 2.8), mid=(XC, 0, 3)))
