"""シートベルト。金庫の中の発明→1959年の北欧→ベルトを締める→独り占め→設計図が各社の車へ→灯る命→家族の車→金庫へ"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../common"))
from film import *
STEEL, STEEL2, DARK = mat("AEB9CC", .3, .55), mat("7F8DA8", .35, .5), mat("2B3350", .7)
STRAP, CREAM, RED, METAL = mat("2F4FA3", .7), mat("FFF4E2", .35, coat=.5), mat("F0433A", .3, coat=.7), mat("DDE3EC", .2, .8)

def buckle(parent, k=1, up=3.2):
    """主役：シートベルトの留め具。t は上から差し込む金具（z=0 で差し込み済み）"""
    r = empty((0, 0, 0), parent); r.scale = (k,) * 3; box((1.6, .75, 1.35), (0, 0, .7), CREAM, r, .2); f = Face(r, 0, -.38, .72, 1.5)
    btn = box((1.05, .12, .24), (0, -.36, 1.17), RED, r, .06); box((1.0, .3, .08), (0, 0, 1.37), DARK, r, .03)
    t = empty((0, 0, 0), r); box((.82, .1, .72), (0, 0, 1.55), METAL, t, .05); box((1.15, .16, .36), (0, 0, 1.95), METAL, t, .08); box((.8, .18, .1), (0, 0, 2.0), DARK, t, .03)
    if up: box((.78, .05, up), (0, .0, 2.02 + up / 2), STRAP, t, .02); [box((.03, .06, up), (x, 0, 2.02 + up / 2), mat("8FB0FF", .6), t, .005) for x in (-.27, .27)]
    return r, f, t, btn
def paper(parent, k=1):
    """設計図"""
    r = empty((0, 0, 0), parent); r.scale = (k,) * 3; box((1.25, .04, 1.6), (0, 0, 0), mat("2E6FE0", .6, emit=.25), r, .015); w = mat("E8F2FF", .5, emit=.6)
    for z in (.7, -.7): box((1.1, .05, .025), (0, 0, z), w, r, 0)
    for x in (-.55, .55): box((.025, .05, 1.42), (x, 0, 0), w, r, 0)
    ball(.17, (0, -.01, .36), w, r, (1, .15, 1), 20); line([(-.22, -.04, .16), (.22, -.04, -.32)], .03, mat("FFD84A", .4, emit=.8), r); line([(-.26, -.04, -.32), (.24, -.04, -.32)], .03, mat("FFD84A", .4, emit=.8), r)
    line([(-.26, -.03, -.34), (-.28, -.03, .06), (-.14, -.03, .17), (.14, -.03, .17), (.28, -.03, .06), (.26, -.03, -.34), (-.26, -.03, -.34)], .016, w, r)
    return r

# 0 金庫
s0 = stage(0)
box((60, 60, .3), (0, 10, -.15), mat("6A5A9E", .8), s0, 0); box((60, .3, 40), (0, 9, 10), mat("564788", .9), s0, 0)
box((4.6, .3, 5.0), (0, 1.9, 2.5), DARK, s0, .05)
for x in (-2.1, 2.1): box((.5, 2.8, 5.2), (x, .6, 2.6), STEEL, s0, .12)
for z in (.2, 5.05): box((4.76, 2.9, .5), (0, .58, z), STEEL, s0, .12)
box((4.0, .1, 4.6), (0, 1.7, 2.6), mat("FFDFA0", .8, emit=.35), s0, .02)
for i in range(14):
    a = i * math.pi / 7; o = prism([(-.07, .9), (.07, .9), (.26, 3.2), (-.26, 3.2)], .03, (0, 1.62, 2.5), mat("FFF0C4", .8, emit=.9), s0, 0); o.rotation_euler = (0, a, 0)
RAYS = [o for o in list(bpy.data.objects)[-14:]]
box((2.3, 1.5, .5), (0, .7, .68), mat("9C2F45", .8), s0, .14)
B0, BF, BT, BB = buckle(s0, 1.08, 1.9)
DOOR = empty((-2.15, -.85, 0), s0); box((4.4, .4, 5.1), (2.15, 0, 2.6), STEEL2, DOOR, .14); box((3.7, .1, 4.4), (2.15, .22, 2.6), STEEL, DOOR, .05)
WHL = empty((2.15, -.32, 2.7), DOOR); cyl(.62, .12, (0, 0, 0), METAL, WHL, rot=(math.pi / 2, 0, 0)); [setattr(box((1.7, .1, .12), (0, -.08, 0), GOLD, WHL, .03), "rotation_euler", (0, k * math.pi / 3, 0)) for k in range(3)]
rr = random.Random(5)
for i in range(30): coin(s0, (rr.choice((-1, 1)) * rr.uniform(.95, 1.65), rr.uniform(-.3, 1.3), .5 + .09 * rr.randint(0, 3)), .24)
RAIN = [(coin(s0, HIDE, .3), rr.uniform(-2.1, 2.1), rr.uniform(-3.4, -1.2), rr.uniform(0, 1.5), i) for i in range(80)]
OUT0 = [paper(s0, .8) for _ in range(7)]
SP0 = Flakes(s0, 20, (-2.4, -3, .4), (2.4, 1, 5), mat("FFE9A8", .5, emit=2), .03, (.1, 0, .25))

# 1 1959年の北欧
s1 = stage(1)
box((90, 120, .3), (0, 40, -.15), mat("8CC974", .9), s1, 0); box((4.2, 120, .02), (0, 40, .02), mat("6B7288", .85), s1, 0)
for i in range(14): box((.16, 1.6, .02), (0, -8 + i * 3.4, .04), WHITE, s1, 0)
for x, y, k in ((-5.0, 7, 1.0), (5.3, 12, 1.1), (-6.5, 20, 1.2)):
    h = empty((x, y, 0), s1); h.scale = (k,) * 3; box((3.0, 3.0, 2.2), (0, 0, 1.1), mat("B8372E", .7), h, .04); prism([(-1.8, 0), (1.8, 0), (0, 1.5)], 3.4, (0, 0, 2.15), mat("4A4F62", .7), h, .05)
    for q in (-.8, .8): box((.62, .08, .7), (q, -1.5, 1.3), WHITE, h, .02); box((.48, .1, .56), (q, -1.51, 1.3), mat("FFE7A0", .4, emit=.5), h, .01)
    box((.55, .08, 1.1), (0, -1.5, .55), WHITE, h, .02); [box((.12, .1, 2.2), (q, -1.48, 1.1), WHITE, h, .01) for q in (-1.48, 1.48)]
for i, (x, y) in enumerate(((-3.4, 3.4), (4.2, 4.0), (-3.6, 12), (3.6, 17), (7.6, 8), (-8, 13), (-4, 26), (5, 26), (8, 22), (-9, 5), (3.2, 30), (-3.4, 33))): tree(s1, x, y, 1.25 + .2 * (i % 3), ("3F8F5F", "4FA06A", "35805A")[i % 3], True)
cyl(.05, 5, (2.35, 6.0, 2.5), WHITE, s1); FLAG = empty((2.4, 6.0, 4.35), s1); box((1.5, .05, .95), (.78, 0, 0), mat("2267B5", .6), FLAG, .01); box((1.5, .07, .19), (.78, 0, 0), mat("FFD02E", .5), FLAG, .01); box((.19, .07, .95), (.55, 0, 0), mat("FFD02E", .5), FLAG, .01)
for i, (x, y, k) in enumerate(((-9, 60, 5), (3, 66, 6.5), (13, 60, 4.5))): ball(k, (x, y, -1), mat(("7FB5A0", "8FBFD0", "7DB08E")[i], .95), s1, (1.6, 1, 1.1), 32)
CAR1, CB1, CF1 = car(s1, "7FC4E8", True, 1.15)

# 2 車の席でベルトを締める
s2 = stage(2)
box((16, .3, 12), (0, 2.6, 4), mat("BFE4FA", .9, emit=.35), s2, 0)
for x, r in ((-2.4, 1.5), (0, 1.9), (2.5, 1.6)): ball(r, (x, 2.2, .9), mat("8CC974", .9), s2, (1, .15, 1), 28)
for x in (-2.75, 2.75): box((.5, 1, 8), (x, 1.3, 3), mat("5A6684", .6), s2, .15)
box((6, 1, .9), (0, 1.3, 5.6), mat("5A6684", .6), s2, .2); box((6, 1, 2.2), (0, 1.6, .2), mat("5A6684", .6), s2, .2)
SEAT = mat("E8B98A", .7)
def seat(p, x, y, k=1):
    o = empty((x, y, 0), p); o.scale = (k,) * 3; box((1.55, .5, 2.0), (0, .55, 1.0), SEAT, o, .2); box((.85, .36, .55), (0, .6, 2.2), SEAT, o, .16); box((1.55, 1.3, .5), (0, -.1, .02), SEAT, o, .18); return o
seat(s2, 0, 0, 1.25)
MAN = Person(s2, "FF9F43", "4A3024", 1.25, legs=False); [ball(.2, (q * .22, -.5, .28), mat("2A3558", .5), MAN.bod, (1, 1.7, .9), 18) for q in (-1, 1)]
def hug(a, b, n=9):
    """体の表面に沿わせた、a→b の線（xz）"""
    out = []
    for i in range(n):
        x, z = mix(a, b, i / (n - 1)); u = 1 - (x / .5) ** 2 - ((z - .66) / .57) ** 2; out.append((x, -.42 * math.sqrt(max(.02, u)) - .05, z))
    return out
def belt(rib, up, T, low): rib.set([up, (.36, -.12, 1.2)] + hug((.3, 1.08), (T[0], T[2]))[:-1] + [T] + hug((T[0], T[2]), (low[0], low[2]))[1:-1] + [low])
RB = Ribbon(MAN.bod, STRAP, .15, 60); UP, LOW, HIP = (.72, .35, 1.62), (.52, .12, .34), (-.42, -.22, .38)
box((.24, .16, .34), (.74, .4, 1.66), METAL, MAN.bod, .05); MB, MBF, MBT, _ = buckle(MAN.bod, .17, 0); TNG = box((.13, .05, .13), (0, 0, 0), METAL, MAN.bod, .02)

# 3 留め具の寄り
s3 = stage(3)
box((40, .3, 40), (0, 6, 5), mat("FFB45E", .9), s3, 0); box((40, 40, .3), (0, 0, -.15), mat("F79A48", .9), s3, 0)
B3, B3F, B3T, B3B = buckle(s3, 1.35, 5); STAR = []
for i in range(14): o = heart(s3, .16, mat("FFF2B0" if i % 2 else "FF6F7F", .4, emit=1.2)); STAR.append(o)

# 4 いろいろな会社の車
s4 = stage(4)
box((90, 120, .3), (0, 30, -.15), mat("D9DEEA", .8), s4, 0)
for i in range(7): building(s4, -12 + i * 4, 22 + (i % 2) * 2, 3.4, 3, 6 + (i * 2.3) % 5, ("F0D9C0", "BFD0E6", "E6C2B4", "D5DCEA", "C9DCC9")[i % 5], .5, i)
CP = [(-1.55, -1.5), (1.55, -1.2), (-1.7, 3.2), (1.6, 3.6), (-1.8, 8.2), (1.7, 8.6)]
CARS = [car(s4, c, True, 1.0) for c in ("F2564B", "3FB68B", "F7B733", "5B8DEF", "A56BE0", "FF8FAB")]; PAP = [paper(s4, .85) for _ in CP]; HT = [heart(s4, .42, mat("FF5F7A", .4, emit=.8)) for _ in CP]

# 5 灯っていく命
s5 = stage(5)
box((120, 140, .3), (0, 40, -.15), mat("2B3A78", .9), s5, 0); CROWD = []; rr = random.Random(9)
for j in range(11):
    for i in range(-3 - j // 2, 4 + j // 2):
        x, y = i * 1.45 + (j % 2) * .72 + rr.uniform(-.15, .15), j * 1.75 + rr.uniform(-.2, .2)
        if abs(x) > 1.6 + y * .3 + 1.4: continue
        p = Person(s5, rr.choice(("4C8BF5", "FF7D8E", "46B58A", "F2A93B", "A56BE0", "F4F0E8")), rr.choice(("3B2C26", "6B4530", "2E2624", "8A5A34")), rr.choice((.8, 1.0, 1.05, 1.1)), long=rr.random() < .45)
        h = heart(s5, .3, mat(rr.choice(("FF6F7F", "FFC65A", "FF9A6A")), .4, emit=1.8)); CROWD.append((p, h, x, y, rr.uniform(0, 6)))
ST = [ball(rr.uniform(.05, .11), (rr.uniform(-22, 22), 60, rr.uniform(9, 42)), mat("FFFFFF", .4, emit=3), s5, seg=8) for _ in range(70)]
NIGHT5 = Mood(("5A4C9C", "2B2F78", "10163F"), "C6C2FF", 1.0, ((-5, -7, 9), (0, 3, 1), 2600, "FFD9B0", 5), ((7, -5, 7), (0, 4, 1), 500, "A9A8FF", 5), ((0, 16, 9), (0, 5, 1), 1500, "FF9DB0", 6))

# 6 家族の車（屋根なしで、ベルトをした家族が見える）
s6 = stage(6)
box((90, 140, .3), (0, 40, -.15), mat("9CC46F", .9), s6, 0); box((5, 140, .02), (0, 40, .02), mat("6B6880", .85), s6, 0); LN = [box((.16, 1.6, .02), (0, 0, .04), WHITE, s6, 0) for _ in range(12)]
TR = [tree(s6, 0, 0, 1.5, c) for c in ("6FB65C", "86C46C", "5FA655", "7DBB6B", "6FB65C", "86C46C", "5FA655", "7DBB6B")]
FC = empty((0, 0, 0), s6); m = mat("FFF1DC", .3, coat=.7); box((3.7, 2.0, 1.0), (0, -1.5, 1.0), m, FC, .4); box((3.7, 3.4, .8), (0, 1, .85), m, FC, .3); box((3.8, .2, .2), (0, -2.5, .62), METAL, FC, .08)
for q in (-1, 1): ball(.27, (q * 1.35, -2.4, 1.12), mat("FFF3C4", .2, emit=1.6), FC, (1, .5, 1)); cyl(.5, .4, (q * 1.7, -1.5, .5), mat("1C1E26", .7), FC, .08, (0, math.pi / 2, 0)); box((.1, .12, 1.1), (q * 1.66, -.72, 1.95), METAL, FC, .03)
box((3.4, .12, .1), (0, -.72, 2.5), METAL, FC, .03); FCF = Face(FC, 0, -2.52, 1.12, 1.35)
FAM = []
for x, y, z, k, c, h, l in ((-.82, .1, .85, 1.0, "4C8BF5", "3B2C26", False), (.82, .1, .85, .97, "FF7D8E", "6B4530", True), (0, 1.35, 1.55, .78, "F7B733", "3B2C26", False)):
    seat(FC, x, y + .1, .82 if z < 1 else .62).location.z = z - .1; p = Person(FC, c, h, k, legs=False, long=l); r = Ribbon(p.bod, STRAP, .15, 60); belt(r, UP, HIP, LOW); FAM.append((p, (x, y, z)))

a2, d2, a3, d3, a4, d4, a6, d6 = S[2], D[2], S[3], D[3], S[4], D[4], S[6], D[6]
CLOSE, CLICK, FLY, BACK = a2 + d2 * .6, a2 + d2 * .87, a4 + d4 * .3, a6 + d6 * .47; CLICK2 = a6 + d6 * .66
VAULT = Mood(("8C79C9", "6A5AAE", "45397F"), "D8D0FF", .55, ((-4, -8, 8), (0, 0, 2), 900, "FFE9C8", 4), ((6, -7, 4), (0, 0, 2), 380, "C8C0FF", 5), ((0, -1.2, 4.6), (0, .6, 1.5), 90, "FFD890", 1))
EVE = Mood(SUNSET.sky, "FFD9C0", .85, ((-4, -9, 7), (0, -1, 1.6), 1300, "FFE2B8", 4), ((6, -7, 4), (0, 0, 1), 380, "D9C9FF", 5), ((1, 12, 7), (0, 0, 1), 900, "FF9A4A", 5))
H0 = ((0, 0, 2.35), (0, -9.4, 3.1)); H1 = ((0, 0, 2.5), (.2, -10.6, 3.5))
SHOTS = [(0, 0, *H0, *H1, VAULT), (S[1] - .15, 1, (0, 4, 1.8), (-1.2, -12.5, 3.4), (0, 0, 1.6), (.6, -10.5, 2.5), DAY), (a2 - .15, 2, (0, 0, 1.75), (.5, -8.4, 2.5), (0, 0, 1.45), (-.2, -6.4, 2.0), DAY),
    (CLOSE, 3, (0, 0, 1.75), (1.0, -8.6, 3.0), (0, 0, 1.6), (0, -7.4, 2.4), DAWN), (a3 - .15, 0, (0, -1, 2.0), (0, -10.2, 4.2), (0, -1, 1.8), (0, -9.0, 3.4), VAULT), (a4 - .15, 0, (0, 0, 2.6), (0, -9.6, 2.6), (0, 0, 2.8), (0, -11.6, 2.8), VAULT),
    (FLY, 4, (0, 2, 1.6), (0, -12.5, 5.6), (0, 2, 1.4), (0, -13.8, 6.6), DAY), (S[5] - .15, 5, (0, 0, 1.7), (0, -7.5, 2.9), (0, 6, 1.9), (0, -11.5, 7.4), NIGHT5),
    (a6 - .15, 6, (0, 0, 2.0), (-1.6, -11.4, 3.8), (0, 0, 2.0), (.6, -10.6, 3.3), EVE), (BACK, 0, (0, 0, 2.2), (0, -7.4, 2.7), *H0, VAULT)]
json.dump(dict(cuts=[s[0] for s in SHOTS[1:]], close=CLOSE, click=CLICK, click2=CLICK2, fly=FLY, back=BACK, cars=[FLY + .1 + i * .22 for i in range(6)]), open(f"{W}/events.json", "w"))

def update(t):
    n = shoot(t, SHOTS); u = t if t < BACK - 1 else t - END
    # 金庫と主役
    lonely = n == 4; op = 2.05 if n in (5, 9) else 1.35 + .7 * ease(t, 0, .7) if n == 0 else 2.05
    if n == 5: op = 1.2 + .85 * back(t, a4 - .1, .5)
    DOOR.rotation_euler = (0, 0, -op); WHL.rotation_euler = (0, 3 * (1 - ease(t, 0, .7)) if n == 0 else 0, 0)
    out = hop(t, .75, .5, .5) if n == 0 else hop(t, CLICK2, .4, .3) if n == 9 else 0
    B0.location = (0, .45, .95 + (0 if lonely else .06 * math.sin(u * 3)) + out); B0.rotation_euler = (0, .05 * math.sin(u * 2.2) * (not lonely), 0); BF.set(u + 10.6, lonely)
    if lonely: [setattr(e, "scale", (1, .5, .8)) for e in BF.eyes]
    BT.location.z = .75 * (1 - ease(t, CLICK2 - .22, .2)) if n == 9 else 0
    for i, o in enumerate(RAYS): o.rotation_euler = (0, i * math.pi / 7 + u * .25 * (math.pi / 7) , 0)
    for c, x, y, d, i in RAIN:
        q = cl((t - (a3 - .1 + d)) / .4); lay = .1 + .2 * (i // 16); c.location = (x, y, lay + 7 * (1 - q * q)) if n == 4 and q > 0 else HIDE; c.rotation_euler = ((1 - q) * 5 + .15 * math.sin(i), (1 - q) * 3, 0)
    for i, o in enumerate(OUT0):
        q = cl((t - (a4 + .15 + i * .11)) / .95); a = -1.1 + i * .37; o.location = (a * 2.6 * q, .3 - 6.5 * q, 2.0 + 3.4 * math.sin(q * 1.9) + (i % 3) * .5 * q) if n == 5 and 0 < q < 1 else HIDE; o.rotation_euler = (.5 * math.sin(q * 5 + i), .6 * math.sin(q * 4 + i), a * q)
    SP0.set(t, n in (0, 9))
    # 北欧の道
    k = ease(t, S[1] - .4, 3.4); CAR1.location = (-.2, 15 - 15.6 * (1 - (1 - cl((t - S[1] + .3) / 3.6)) ** 2), 0); CB1.location.z = .03 * abs(math.sin(t * 13)) * (1 - k) + hop(t, S[1] + 3.35, .4, .22); CF1.set(t); FLAG.rotation_euler = (0, 0, .22 * math.sin(t * 3.4))
    # ベルトを締める
    g = ease(t, a2 + d2 * .1, d2 * .4); T = mix((.66, -.12, .95), HIP, g); T = (T[0], T[1] - .5 * math.sin(math.pi * g), T[2] + .1 * math.sin(math.pi * g))
    belt(RB, UP, T, LOW); TNG.location = T; MB.location = (HIP[0] - .03, HIP[1] - .04, HIP[2] - .2); MB.rotation_euler = (0, -.5, 0); MAN.pose(t, (0, -.1, .1), 0, 0, dz=.02 + hop(t, a2 + d2 * .5, .3, .06))
    MAN.hands[0].location = (T[0] - .02, T[1] - .1, T[2] + .08) if g > .02 else (-.5, -.12, .66)
    MBT.scale = (1 if g > .98 else .001,) * 3; TNG.scale = (.001 if g > .98 else 1,) * 3
    # 寄り
    B3T.location.z = 1.5 * (1 - ease(t, CLICK - .3, .28) ** 1.5) ; q = cl((t - CLICK) / .18); sq = math.sin(math.pi * q) if 0 < q < 1 else 0; B3.scale = (1.35 * (1 + .07 * sq), 1.35, 1.35 * (1 - .09 * sq)); B3F.set(t); B3B.location.y = -.36
    for i, o in enumerate(STAR):
        r = cl((t - CLICK) / .75); a = i * 2 * math.pi / 14; o.location = (math.cos(a) * (1.0 + 1.5 * r), -.8, 1.7 + math.sin(a) * (1.2 + 1.9 * r)) if r > 0 else HIDE; o.scale = (max(.01, 1 - r),) * 3
    # 各社の車へ
    for i, ((r, b, f), p, h, (x, y)) in enumerate(zip(CARS, PAP, HT, CP)):
        a = FLY + .1 + i * .22; q = cl((t - a) / .7); r.location = (x, y, 0); r.rotation_euler = (0, 0, -.12 * x / 1.6); f.set(t, t < a + .6, i); b.location.z = hop(t, a + .66, .45, .55) + .02 * math.sin(t * 5 + i)
        p.location = (x * (.2 + .8 * q), y - 1.6 * (1 - q) - .8, 6.5 - 5.0 * q * q + .2) if 0 < q < 1 else HIDE; p.rotation_euler = (.3, .3 * math.sin(q * 7 + i), .8 * math.sin(q * 4 + i)); p.scale = (.95 - .45 * q,) * 3
        w = back(t, a + .72, .35); h.location = (x, y - .5, 2.45 + .12 * math.sin(t * 4 + i)) if t > a + .72 else HIDE; h.scale = (max(.01, w),) * 3
    # 灯り
    for p, h, x, y, ph in CROWD:
        d = S[5] - .1 + math.hypot(x, y) * .13; w = back(t, d, .4) if t > d else 0; p.pose(t, (x, y), 0, 0, ph=ph, dz=hop(t, d + .1, .4, .18))
        h.location = (x, y, 2.45 + .1 * math.sin(t * 3 + ph)) if w > .01 else HIDE; h.scale = (max(.01, w) * (1 + .1 * math.sin(t * 5 + ph)),) * 3
    # 家族
    FC.location.z = .04 * abs(math.sin(t * 6)); FCF.set(t)
    for i, (p, (x, y, z)) in enumerate(FAM): p.pose(t, (x, y, z), .12 * math.sin(t * 1.6 + i) * (1 if i < 2 else -1), 0, ph=i * 2, dz=.03 * abs(math.sin(t * 6 + i)))
    for i, o in enumerate(LN): o.location.y = (i * 3.4 - t * 7) % 40.8 - 9
    for i, o in enumerate(TR): o.location = ((-1 if i % 2 else 1) * (4.0 + (i % 3) * .8), (i * 5.5 - t * 7) % 44 - 7 + 1.0, 0)

run(update, dict(buckle=(0, -.3, 4.4), car=(GAPX, 0, 3), click=(3 * GAPX, -.5, 4.4)))
