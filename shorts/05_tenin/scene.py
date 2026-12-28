"""もし店員が全員消えたら：店員がドロン → レジに行列 → 棚が空に → 汚れて停止 → 千円のうち百円 → 店員が戻って復活"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../common"))
from cast import *

WH_, WOOD, GRN = mat("FFFFFF", .4), mat("C98B52", .6), "2EA86B"
COL = [mat(c, .4, coat=.3) for c in ("FF5A5F", "FFB400", "2EC4B6", "3A86FF", "8338EC", "FF8FAB", "7BC950", "FF7F11")]
# ---- 店 ----
box((60, 40, .3), (0, 0, -.15), mat("E3EFE9", .4, coat=.2), bevel=0)
for i in range(-6, 7): box((.03, 16, .02), (i * 1.2, 0, .005), mat("CFE0D8", .5), bevel=0)
for j in range(-6, 7): box((16, .03, .02), (0, j * 1.2, .005), mat("CFE0D8", .5), bevel=0)
box((60, .3, 30), (0, 5.2, 10), mat("FFD9C7", .8), bevel=0)
box((8.6, .3, .7), (0, 4.9, 6.55), mat(GRN, .4)); box((8.6, .32, .18), (0, 4.88, 6.08), mat("FF8A1F", .4)); text("なんでもストア", .56, (0, 4.72, 6.56), WHITE)
# 棚（4段）
GOODS = []; box((6.6, .2, 4.9), (0, 4.6, 2.5), mat("BFE3FF", .5, emit=.25))
for x in (-3.35, 3.35): box((.16, 1.1, 5.0), (x, 4.15, 2.5), WH_)
for r in range(4):
    z = .35 + r * 1.2; box((6.6, 1.0, .1), (0, 4.15, z), WH_)
    for i in range(9):
        x = -2.92 + i * .73; m = COL[(i * 3 + r * 5) % 8]; g = empty((x, 3.9, z + .05)); GOODS.append((g, r, i))
        if (i // 3 + r) % 3 == 0: cyl(.22, .7, (0, 0, .35), m, g, .06, v=20); cyl(.1, .2, (0, 0, .8), WH_, g, v=14)
        elif (i // 3 + r) % 3 == 1: box((.52, .4, .74), (0, 0, .37), m, g, .1); box((.3, .02, .26), (0, -.21, .42), WH_, g, .01)
        else: box((.56, .46, .5), (0, 0, .25), m, g, .05); box((.57, .47, .12), (0, 0, .3), WH_, g, .02)
# レジ
RG = empty((1.35, .2, 0)); box((3.1, 1.1, 1.05), (0, 0, .52), mat(GRN, .45), RG, .08); box((3.3, 1.25, .12), (0, 0, 1.1), WH_, RG, .04); box((3.12, 1.12, .16), (0, 0, .75), mat("FF8A1F", .4), RG)
RB = empty((.8, 0, 1.16), RG); box((1.25, .75, .5), (0, 0, .25), mat("4A5A78", .4, coat=.4), RB, .08); SCR = box((1.35, .18, .95), (0, -.12, .98), mat("33415C", .4, coat=.4), RB, .1)
box((1.15, .04, .75), (0, -.22, .98), mat("9BE8FF", .4, emit=.5), RB, .05); RF = Face(RB, 0, -.27, 1.05, 1.1)
# 段ボール（未開封の商品）
def carton(k):
    r = empty(); box((1.2, 1.0, .95), (0, 0, .48), mat("D9A566", .8), r, .04); box((.22, 1.02, .97), (0, 0, .48), mat("F1D9A8", .6), r, .01); r.scale = (k,) * 3; return r, Face(r, 0, -.53, .56, 1.0)
CT = [carton(k) for k in (1.1, 1.0, .85)]
# 汚れ・ごみ
DIRT = []
for i in range(16):
    x, y = random.uniform(-2.9, 2.9), random.uniform(-4.4, -.9); g = empty((x, y, 0)); DIRT.append(g)
    if i % 3: cyl(random.uniform(.25, .55), .03, (0, 0, .012 + i * .004), mat(("B7A98A", "C9BC9A")[i % 2], .9), g, 0)
    else: ball(.2, (0, 0, .16), mat("F4F1E6", .9), g, (1, .8, .75), 8); ball(.12, (.28, .1, .1), mat("C9D6E8", .9), g, seg=8)
ST = [Person(a, h, GRN, 1.0) for a, h in (("FFFFFF", "5B3A29"), ("FFFFFF", "2A1B14"), ("FFFFFF", "8A5A2B"))]; PF = [puff() for _ in range(6)]
APR = [empty() for _ in ST]
for a in APR: box((.8, .12, .9), (0, 0, .5), mat(GRN, .5), a, .1); box((.4, .14, .22), (0, -.02, .4), WH_, a, .04); box((.66, .34, .16), (.1, -.1, 1.0), mat(GRN, .5), a, .06)
CU = [Person(a, h, k=.92) for a, h in (("3A86FF", "2A1B14"), ("FF6B81", "5B3A29"), ("FFB400", "1F1A17"), ("8338EC", "8A5A2B"), ("FF7F11", "3B2A20"), ("2EC4B6", "2A1B14"))]
# ---- 千円の内訳（x=120） ----
X4 = 120; box((40, .2, 40), (X4, 5, 4), mat("FFC94D", .9), bevel=0); box((40, 44, .4), (X4, 0, -.2), mat("F2A93B", .8), bevel=0)
CO = [coin("100", True) for _ in range(10)]; box((4.9, 1.2, .3), (X4, .4, .15), mat("FFF4DC", .5)); box((4.9, 1.2, .3), (X4, .6, 1.75), mat("FFF4DC", .5))
CAPR = empty(parent=CO[2][0]); box((.6, .3, .13), (0, 0, .44), mat(GRN, .5), CAPR, .05)

for X in (0, X4): area((X - 5, -9, 13), (X, 0, 2), 5, 1500, (1, .95, .86)); area((X + 7, -8, 8), (X, 0, 2), 5, 750, (.86, .92, 1))
ROOM = [bpy.data.lights[i] for i in range(2)]; POW = [l.energy for l in ROOM]
C0 = ((0, 1, 2.75), (0, -13.6, 5.6)); C1 = ((.5, -.6, 1.9), (-.7, -11.8, 4.6)); C2 = ((-.1, 4, 2.45), (-.3, -5.4, 4.9)); C3 = ((0, 0, 2.2), (0, -13.8, 8.4)); C6 = ((0, .8, 2.3), (0, -11.6, 4.8))
VAN = [S[0] + D[0] * q for q in (.6, .69, .78)]; Q = [S[1] + .15 + i * .42 for i in range(6)]
EMP = {(r, i): S[2] + D[2] * .3 + ((i * 7 + r * 11) % 36) / 36 * D[2] * .72 for g, r, i in GOODS}
DT = [S[3] + .15 + i * .13 for i in range(16)]; ONE = S[4] + D[4] * .73; BACK = [S[5] + D[5] * .5 + i * .22 for i in range(3)]; REF = BACK[2] + .1; BOX = S[2] + .1
json.dump(dict(vanish=VAN, queue=Q, empty=sorted(EMP.values()), dirt=DT, one=ONE, back=BACK, refill=REF, boxes=BOX, coins=[S[4] + .1 + i * .09 for i in range(10)]), open(f"{W}/events.json", "w"))
POS = [(.55, 1.25, 0), (-1.3, 2.7, 0), (-1.65, -1.5, 0)]           # 店員の持ち場
LINE = [(.75, -1.1), (1.95, -1.6), (-.25, -2.0), (.95, -2.7), (2.2, -3.2), (-.3, -3.6)]

def update(t):
    if S[4] - .17 <= t < S[5] - .17: look((X4, 0, 1.8), (X4, -10.9, 3.0))
    elif t < S[5]: look(*cams(t, C0, [(S[1] - .3, .8, C1), (S[2] - .3, .7, C2), (S[3] - .25, .8, C3)]))
    else: look(*cams(t, C3, [(S[5] + .2, D[5] * .4, C6), (S[6] + D[6] * .55, 1.1, C0)]))
    tt = t if t < END / 2 else t - END
    # 照明：止まると薄暗くなる
    dark = ease(t, S[3] + .3, 1.2) * (1 - ease(t, BACK[0], .3)); fl = .25 * (math.sin(t * 47) > .3) * (S[3] + .3 < t < S[3] + 2)
    for l, p in zip(ROOM, POW): l.energy = p * (1 - .55 * dark - fl)
    # 店員
    for i, p in enumerate(ST):
        gone = VAN[i] <= t < BACK[i]; k = max(.02, back(t, BACK[i], .3)) if t >= BACK[i] else 1
        w = .6 if i == 1 else 0; x = POS[i][0] + (.25 * math.sin(tt * 2.2) if i else 0)
        joy = 1 if BACK[i] + .2 < t < S[6] + D[6] * .3 else 0
        p.put(tt, None if gone else (x, POS[i][1], .0 if i else .55), 0, w if not joy else 0, joy, False, i, k=k)
        if not joy: p.h[0].location.z = .95 + .25 * abs(math.sin(tt * 6 + i)); p.h[0].location.y = -.45; p.h[1].location.z = .95 + .25 * abs(math.cos(tt * 6 + i)); p.h[1].location.y = -.45
        q = (POS[i][0], POS[i][1] - .1, .55 if i == 0 else 0); puff_at(PF[i], q, t, VAN[i]); puff_at(PF[i + 3], q, t, BACK[i] - .05)
        d = t - VAN[i]; a = APR[i]                              # エプロンだけがひらひら落ちる
        a.location = (q[0] + .15 * math.sin(d * 9), q[1] - .3, q[2] + max(.05, .95 - d * 1.1)) if .1 < d and t < S[1] + .4 else HIDE; a.rotation_euler = (-1.3 * cl(d / .9), .25 * math.sin(d * 9), 0)
    # お客さん：行列 → 戻ると順番に帰る
    for i, c in enumerate(CU):
        a = Q[i]; e = ease(t, a, .8); g = ease(t, S[6] - .1 + i * .16, 1.0); x, y = LINE[i]
        if t < a or g >= 1: c.put(t, None); continue
        x += -5.5 * (1 - e) + 5.5 * g; ang = (t > S[3]) * (t < BACK[0])
        c.put(t, (x + .06 * math.sin(t * 5 + i) * ang, y, 0), (.9 if e < 1 else 0) + (.9 if g > 0 else 0), 1 if e < 1 or g > 0 else 0, 1 if BACK[1] < t and g == 0 else 0, S[1] + D[1] * .75 < t < BACK[0], i)
    # レジ
    act = t < VAN[0] or t > BACK[0]; RF.set(tt, not act); RB.rotation_euler = (0, (.05 * math.sin(tt * 12) if act else .1 * math.sin(t * 30) * (S[1] < t < S[1] + .5)), 0)
    RB.location.z = 1.16 + (.05 * abs(math.sin(tt * 6)) if act else 0)
    # 棚
    for g, r, i in GOODS:
        a = EMP[(r, i)]; b = REF + (i + r) * .05
        if t < a: k = 1
        elif t < b: k = 1 - ease(t, a, .22)
        else: k = max(0, back(t, b, .3))
        g.scale = (max(k, .001),) * 3; g.location.z = .4 + r * 1.2 + (.5 * (1 - k) if t < b else 0)
    for i, (r, f) in enumerate(CT):
        p = [(-1.3, 2.5, 0), (-.02, 2.6, 0), (-1.25, 2.5, 1.06)][i]; on = BOX + i * .2 < t < REF
        r.location = (p[0], p[1], p[2] + 4 * (1 - ease(t, BOX + i * .2, .28)) + .07 * abs(math.sin(t * 9 + i)) * (t > BOX + 1)) if on else HIDE; r.rotation_euler = (0, .05 * math.sin(t * 13 + i), .12 * (i - 1)); f.set(t, True, i)
    for i, g in enumerate(DIRT): k = back(t, DT[i], .25) if t >= DT[i] else 0; k *= 1 - ease(t, BACK[2] + i * .03, .25); g.scale = (max(k, .001),) * 3
    # 千円＝百円玉10枚
    for i, (r, f) in enumerate(CO):
        a = S[4] + .1 + i * .09; h_ = i == 2; e = ease(t, ONE, .35) if h_ else 0; x, z = (i % 5 - 2) * .95, (2.37 if i < 5 else .77)
        r.location = (X4 + x * (1 - e), .3 - 1.6 * e, z + 5 * (1 - ease(t, a, .25)) + hop(t, ONE + .3 + i * .03, .35, .15)) if t > a else HIDE
        r.scale = ((1 + 1.0 * e),) * 3; r.rotation_euler = (0, 0, 6.28 * e); f.set(t, False, i)
        if not h_ and t > ONE: r.scale = (.85,) * 3
    CAPR.scale = (max(.001, back(t, ONE + .15, .25)) if t > ONE + .15 else .001,) * 3

run(update, dict(reg=(2.1, 0, 3.2), box=(-.6, 2, 2.8), shelf=(0, 4, 5.4), coin=(X4, -1.3, 3.9), rowtop=(X4, 0, 4.0), help=(-1.7, -2, 2.6)))
