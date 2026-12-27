"""同じカレーなのに、座ると90円高い。双子のカレーと、椅子・持ち帰り袋・コインの塔"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../common"))
from manga import *

PLATE, RICE, ROUX, MEAT, CARROT = mat("FFFFFF", .3, coat=.4), mat("FFFBEA", .6), mat("C26A1E", .3, coat=.4), mat("6E3B1E", .5), mat("FF8A1F", .5)
WOOD, SEAT, KRAFT, GREEN, REDM = mat("C98545", .6), mat("E8475B", .5), mat("E3B878", .7), mat("35C46A", .4, coat=.4), mat("FF4B4B", .4, coat=.4)
GOLD, STEEL, NAVY = mat("FFC21A", .4, coat=.4), mat("56607A", .5, coat=.3), mat("27408B", .5)

class Curry:
    """丸皿を立て気味に見せる。原点は皿の底"""
    def __init__(s):
        s.o = empty(); s.b = empty((0, 0, 0), s.o)
        cyl(1.25, .16, (0, 0, .12), PLATE, s.b, .06); cyl(.7, .12, (0, 0, .04), PLATE, s.b, .03)
        ball(.78, (-.36, .1, .28), RICE, s.b, (.95, .95, .85), 28); ball(.85, (.4, .05, .22), ROUX, s.b, (.95, 1.05, .42), 28)
        for x, y, z, m in ((.15, -.45, .5, CARROT), (.75, -.2, .5, MEAT), (.5, .4, .55, MEAT), (.95, .25, .4, CARROT), (.45, -.05, .6, MEAT)): box((.26, .24, .2), (x, y, z), m, s.b, .05).rotation_euler = (0, 0, x * 5)
        s.f = Face(s.b, -.36, -.66, .5, 1.0); s.sw = [drop(s.b, (q, -.7, 1), 1.2) for q in (-1.05, .35)]
    def pose(s, t, loc, sad=False, sweat=False, sq=0, ph=0, k=1, rz=0):
        s.o.location = loc; s.o.scale = (k,) * 3; s.b.scale = (1 + sq * .12, 1, 1 - sq * .2); s.b.rotation_euler = (.12, 0, rz); s.f.set(t, sad, ph)
        for i, d in enumerate(s.sw): d.location.z = 1.0 - ((t * 1.6 + i * .5) % 1) * .6 if sweat else -60
class Chair:
    def __init__(s):
        s.o = empty(); s.b = empty((0, 0, 0), s.o)
        box((2.5, 1.9, .28), (0, 0, 1.5), SEAT, s.b, .1); box((2.5, .25, 2.2), (0, .95, 2.75), SEAT, s.b, .12)
        for x in (-1.0, 1.0):
            for y in (-.75, .85): cyl(.12, 1.4, (x, y, .7), WOOD, s.b, .02)
        s.f = Face(s.b, 0, -1.0, 1.15, 1.2); s.fb = Face(s.b, 0, .78, 2.95, 1.7); s.sw = [drop(s.b, (q, .7, 3.6), 1.7) for q in (-.95, .95)]
        for o in s.f.eyes + s.f.m: o.hide_render = True
        s.low = [o for o in s.b.children if o.name.startswith("Sphere") and abs(o.location.z - 1.04) < .15]
        for o in s.low: o.hide_render = True
        s.sh = blob(1.7, (0, 0, .01), s.o)
    def pose(s, t, loc, sad=False, sweat=False, rz=0, sq=0):
        s.o.location = loc; s.b.rotation_euler = (0, rz, 0); s.b.scale = (1, 1, 1 - .1 * sq); s.fb.set(t, sad, 2)
        for i, d in enumerate(s.sw): d.location.z = 3.7 - ((t * 1.6 + i * .5) % 1) * .8 if sweat else -60
class Bag:
    """持ち帰り袋（前が開いた箱）"""
    def __init__(s):
        s.o = empty(); box((3.0, 2.1, .18), (0, 0, .09), KRAFT, s.o, .04); box((3.0, .14, 2.3), (0, .98, 1.2), KRAFT, s.o, .04)
        for x in (-1.43, 1.43): box((.14, 2.1, 1.1), (x, 0, .6), KRAFT, s.o, .04)
        box((3.0, .14, .42), (0, -1.0, .26), KRAFT, s.o, .04)
        line([(math.cos(math.pi * i / 14) * .6, 1.0, 2.3 + math.sin(math.pi * i / 14) * .7) for i in range(15)], .08, WOOD, s.o); s.sh = blob(1.9, (0, 0, .005), s.o)
    def pose(s, loc): s.o.location = loc
class Weight:
    """税金のおもり"""
    def __init__(s, label, k, m):
        s.o = empty(); s.k = k; prism([(-1, 0), (1, 0), (.72, 1.15), (-.72, 1.15)], 1.0, (0, 0, 0), m, s.o, .07); cyl(.24, .22, (0, 0, 1.25), m, s.o); noline(text(label, .72, (0, -.56, .55), WHITE, s.o))
    def pose(s, loc, k=None): s.o.location = loc; s.o.scale = (k or s.k,) * 3
class Tag:
    def __init__(s, label, m, w=2.3):
        s.o = empty(); prism([(-w / 2, 0), (w / 2, 0), (w / 2, .95), (-w / 2, .95)], .16, (0, 0, 0), PLATE, s.o, .1); noline(text(label, .68, (0, -.1, .47), m, s.o))
    def pose(s, loc, k=1, ry=0): s.o.location = loc; s.o.scale = (k,) * 3; s.o.rotation_euler = (0, ry, 0)

CA, CB = Curry(), Curry(); CH = Chair(); BG = Bag()
W1, W8, W10 = Weight("1%", .6, GREEN), Weight("8%", 1.0, STEEL), Weight("10%", 1.3, REDM)
DK = mat("1A1420", .5); T_A, T_B, T_1010, T_1100 = Tag("同じ味", DK), Tag("+90円", mat("E8213B", .5)), Tag("1010円", DK), Tag("1100円", mat("E8213B", .5))
TX = Tag("税抜1000円", DK, 3.6)
CAL = empty(); box((3.4, .4, 3.4), (0, 0, 1.7), PLATE, CAL, .1); box((3.4, .44, .9), (0, 0, 3.0), REDM, CAL, .1)
noline(text("2027年", .62, (0, -.24, 3.0), WHITE, CAL)); noline(text("4月", 1.45, (0, -.22, 1.5), DK, CAL))
for q in (-.9, .9): cyl(.12, .5, (q, -.1, 3.5), STEEL, CAL)
COIN = []
for i in range(22):
    o = empty(); cyl(.62, .24, (0, 0, .12), GOLD, o, .04, v=36); noline(cyl(.44, .02, (0, 0, .25), flat("E09A00"), o, 0)); COIN.append(o)
PP = [Person(c, h, b) for c, h, b in (("FF6B8A", "5B3426", True), ("4C9BFF", "2A2630", False), ("7BC950", "7A4A2A", False), ("FFB52E", "33262B", True), ("9B6BFF", "4A2F2A", False))]

e = lambda i, k: S[i] + D[i] * k
SIT = e(0, .42); LOOP = e(6, 1) + .12; FALL = e(2, .1); STAY = e(2, .68); BUY = e(5, .1); GAP = e(4, .5)
json.dump(dict(sit=SIT, loop=LOOP, fall=FALL, stay=STAY, gap=GAP), open(f"{W}/events.json", "w"))
FULL, TOP, BOT = quad(26, 1894), quad(26, 900, 0, 40), quad(926, 1894, 40, 0)
Y0 = ("focus", "FFF0A8", "FFD23A", "2B2030", .5, .5); R0 = ("focus", "FFD5D5", "FF9C9C", "3A1520", .5, .5); G0 = ("dots", "E4FFE9", "8CEBAA"); B0 = ("dots", "EAF4FF", "8FC4FF"); P0 = ("dots", "FFEAF0", "FFA9BE")
def clear():
    for c in (CA, CB, CH): c.pose(0, HIDE)
    BG.pose(HIDE); CAL.location = HIDE
    for w in (W1, W8, W10): w.pose(HIDE)
    for g in (T_A, T_B, T_1010, T_1100, TX): g.pose(HIDE)
    for c in COIN: c.location = HIDE
    for p in PP: p.o.location = HIDE
def hook(t):
    """左=そのまま、右=椅子に飛び乗って値札が跳ね上がる"""
    k = ease(t, SIT - .4, .4); on = t > SIT; CH.pose(t, (1.65, .5, 0), sq=hop(t, SIT, .3, 1), rz=0)
    for o in CH.fb.eyes + CH.fb.m: pass
    CA.pose(t, (-1.6, -.3, .1 + hop(t, .1, .35, .3)), sad=False, ph=1); a, b = (1.3, -2.2, .1), (1.65, .1, 1.68); p = mix(a, b, k)
    CB.pose(t, (p[0], p[1], p[2] + 1.6 * math.sin(math.pi * k) + hop(t, .25, .35, .3)), sad=on, sweat=on, sq=hop(t, SIT, .3, 1))
    T_A.pose((-1.6, -.3, 1.75), .9)
    if on: T_B.pose((1.65, -.3, 3.05 + hop(t, SIT + .05, .35, .6)), 1.15 * max(.01, back(t, SIT, .3)), .06 * math.sin(t * 9))
    return [panel("a", FULL, (0, 0, 1.75), (0, -13.6, 4.2), Y0)]
def update(t):
    clear()
    if t < S[1] - .1: return hook(t)
    if t >= LOOP: return hook((t - LOOP) * .5)
    if t < S[2] - .1:
        q = ease(t, S[1] - .05, .3); u = S[1]
        CAL.location = (0, 0, 1.0 + 6 * (1 - q) + hop(t, u + .28, .25, .35)); CAL.rotation_euler = (0, .03 * math.sin(t * 6), 0)
        CA.pose(t, (-1.3, -2.2, .1 + hop(t, u + .6, .35, .5)), ph=1, k=.9); CB.pose(t, (1.25, -2.2, .1 + hop(t, u + .75, .35, .5)), sad=t > e(1, .5), sweat=t > e(1, .5), k=.9)
        return [panel("a", FULL, (0, 0, 1.9), (0, -12.6, 3.4), B0)]
    if t < S[3] - .1:                                                      # 持ち帰り=軽く、店内=重いまま
        k = ease(t, FALL + .7, .25); b = STAY; BG.pose((0, 0, 0)); CA.pose(t, (0, .0, .35 + hop(t, FALL + 1.1, .35, .4)), k=.74, sad=t < FALL + .7, sq=.8 * (1 - k)); up = hop(t, FALL + 1.1, .35, .4)
        W8.pose((9 * k, .0, 1.1 + 3 * k)) if k < 1 else None; W1.pose((0.35, .0, 1.0 + 3.5 * (1 - ease(t, FALL + .8, .25)) + up)) if t > FALL + .8 else None
        CH.pose(t, (60, .5, 0), sq=.5 if t > b else 0); g = ease(t, b, .18)
        CB.pose(t, (60, .1, 1.68), sad=True, sweat=t > b, sq=g); W10.pose((60, .1, 2.25 + 5 * (1 - g) + hop(t, b + .18, .2, .15)))
        return [panel("a", TOP, (.0, 0, 1.45), (.0, -9.6, 3.0), G0), panel("b", BOT, (60, 0, 1.75), (60, -12.2, 3.6), R0 if t > b else P0, (1080 * (1 - ease(t, S[2] - .1, .25)), 0))]
    if t < S[4] - .1:                                                      # 値札くらべ
        a, b = e(3, .28), e(3, .66); BG.pose((0, 0, 0)); CA.pose(t, (0, .0, .35 + hop(t, a, .35, .4)), k=.74); CH.pose(t, (60, .5, 0)); CB.pose(t, (60, .1, 1.68), sad=t > b, sweat=t > b)
        if t < a: TX.pose((0, -1.4, 1.9), .8)
        else: T_1010.pose((0, -1.4, 1.75 + hop(t, a, .3, .4)), 1.25 * max(.01, back(t, a, .25)), .04 * math.sin(t * 7))
        if t > b: T_1100.pose((60, -1.4, 2.55 + hop(t, b, .3, .5)), 1.2 * max(.01, back(t, b, .25)), .05 * math.sin(t * 9))
        return [panel("a", TOP, (0, 0, 1.45), (0, -9.6, 3.0), G0), panel("b", BOT, (60, 0, 1.75), (60, -12.2, 3.6), R0 if t > b else P0)]
    if t < S[5] - .1:                                                      # 10円玉の塔：2枚と9枚
        for i in range(2): COIN[i].location = (-1.35, 0, .24 * i + 4 * (1 - ease(t, S[4] + i * .1, .2)))
        for i in range(9):
            w = GAP - .15 + i * .1
            if t > w: COIN[2 + i].location = (1.35 + .04 * math.sin(i * 5), 0, .24 * i + 4 * (1 - ease(t, w, .2)))
        CB.pose(t, (1.35, 0, 2.2 + .1) if t > GAP + 1.0 else (1.35, 0, 9), sad=True, sweat=True, k=.75); CA.pose(t, (-1.35, 0, .52 if t > S[4] + .3 else 9), k=.75)
        return [panel("a", FULL, (0, 0, 1.55), (0, -12.4, 4.2), Y0 if t > GAP else B0)]
    if t < S[6] - .1:                                                      # 人が持ち帰りへ流れる
        BG.pose((-1.9, 1.0, 0)); CA.pose(t, (-1.9, 1.0, .35 + .1 * abs(math.sin(t * 7))), k=.74); T_1010.pose((-1.9, 1.0, 3.1), .95)
        CH.pose(t, (1.8, 1.0, 0), sad=t > e(5, .35), sweat=t > e(5, .35), rz=.05 * math.sin(t * 20) * (t > e(5, .35)))
        for i, p in enumerate(PP):
            a = BUY + i * .22; k = ease(t, a, .9); g = mix((2.3 - (i % 3) * .5, -2.0 - i * .5, 0), (-2.35 + (i % 3) * 1.05, -2.6 - (i // 3) * 1.1, 0), k); p.pose(t, g, 1 if 0 < k < 1 else 0, .25 * abs(math.sin(t * 7 + i)) if k >= 1 else 0, ph=i, up=1 if k >= 1 else 0)
        return [panel("a", FULL, (0, 0, .95), (0, -14.0, 6.2), ("sky", "FFF6DC", "FFD98A", "FFE9BF", .5))]
    m = e(6, .61)                                                          # まとめ：値札が磁石のように人を引く
    if t < m:
        x = -1.0 * math.cos((t - S[6]) * 2.6); T_1010.pose((x, .4, 3.0), 1.15, .08 * math.sin(t * 6))
        for i, p in enumerate(PP[:4]): p.pose(t, (keyed(t - .12 - i * .05, [(0, (x,)), (99, (x,))])[0] * .8 + (i - 1.5) * .95, -.6 - (i % 2) * .8, 0), 1, 0, ph=i, up=1)
        return [panel("a", FULL, (0, 0, 1.5), (0, -12.6, 3.6), B0)]
    CA.pose(t, (-1.35, -.4, .1 + abs(math.sin(t * 6)) * .3), ph=1); CB.pose(t, (1.4, -.4, .1 + abs(math.cos(t * 6)) * .3))
    return [panel("a", FULL, (0, 0, 1.3), (0, -12.6, 4.0), Y0)]
run(update)
