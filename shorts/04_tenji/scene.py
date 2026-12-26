"""点字ブロック。駅のホーム→発明家の作業場→危ない道→道を作る→雪の日→東京→光る日本地図→また足元へ"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../common"))
from film import *
GRAY, LINE, ROAD, WALK = mat("B9BECB", .7), mat("FFFFFF", .6), mat("4B5268", .85), mat("CDC7C4", .8)

# 0 駅のホーム：主役のブロック
s0 = stage(0)
box((60, 120, .4), (0, 50, -.2), GRAY, s0, 0); [box((60, .03, .02), (0, y, .005), mat("A5ABBB", .7), s0, 0) for y in range(-4, 40, 2)]
HERO = empty((0, 0, 0), s0); box((2.3, 2.0, 1.15), (0, 0, .6), YEL, HERO, .16)
for i in range(4):
    for j in range(4): ball(.19, (-.78 + .52 * i, -.7 + .47 * j, 1.17), YEL2, HERO, (1, 1, .8), 20)
HF = Face(HERO, 0, -1.0, .72, 1.75)
for j in range(34): [tile(s0, (x, 2.2 + j * 1.0, 0), bars=True) for x in (-.5, .5)]
box((.7, 60, 3.0), (4.6, 26, 1.7), mat("E9EEF5", .3, coat=.6), s0, .2); box((.72, 60, .3), (4.59, 26, 1.0), mat("3FAE7C", .4), s0, .02)
for i in range(16): box((.06, 2.2, 1.0), (4.24, 1.5 + i * 3.1, 2.2), mat("FFE7A8", .3, emit=.8), s0, .1)
for y in (6, 14, 22, 30): cyl(.16, 5.4, (-3.1, y, 2.7), mat("8A93A8", .5), s0); box((3.0, .2, .2), (-3.6, y, 5.3), mat("8A93A8", .5), s0)
FAR = Person(s0, "4C8BF5", "3B2C26", 1.1, cane=True)
F0 = Flakes(s0, 26, (-4, -3, 0), (4, 9, 5), mat("FFE9A8", .5, emit=2), .03, (.15, 0, .22))

# 1 夜の作業場
s1 = stage(1)
box((14, .3, 9), (0, 2.6, 4), mat("8A6448", .8), s1, 0); box((14, 12, .3), (0, 0, -.15), mat("6B4C3A", .8), s1, 0)
for i in range(-6, 7): box((.05, .05, 9), (i * 1.05, 2.43, 4), mat("6E4E38", .8), s1, 0)
box((2.2, .1, 2.0), (-1.75, 2.42, 3.55), mat("172452", .5, emit=.35), s1, .03); ball(.34, (-1.35, 2.35, 3.95), mat("FFF2B8", .4, emit=2.2), s1, (1, .2, 1))
for a, b in ((-2.2, 3.3), (-2.4, 4.1), (-1.8, 3.0), (-1.2, 3.2)): ball(.035, (a, 2.34, b), mat("FFFFFF", .4, emit=3), s1, seg=8)
for x, z, w, h in ((-1.75, 4.6, 2.5, .14), (-1.75, 2.5, 2.5, .14), (-2.93, 3.55, .14, 2.2), (-.57, 3.55, .14, 2.2), (-1.75, 3.55, .07, 2)): box((w, .16, h), (x, 2.34, z), mat("8C6A4D", .6), s1, .02)
box((2.4, .5, .1), (1.75, 2.2, 2.9), mat("8C6A4D", .6), s1, .02)
for i in range(4): e = tile(s1, (1.0 + i * .5, 2.1, 2.96), .42); e.rotation_euler = (1.25, 0, 0)
box((5.0, 1.7, .2), (0, -.55, 1.0), mat("B98555", .5, coat=.3), s1, .06); [box((.2, 1.3, .95), (x, -.5, .47), mat("8C6A4D", .6), s1) for x in (-2.2, 2.2)]
WORK = tile(s1, (0, -.8, 1.1), 1.25); [tile(s1, (1.65, -.6, 1.1 + .13 * i), .9) for i in range(4)]
INV = Person(s1, "E9E2D4", "3A2C28", 1.2); box((.5, .3, .5), (0, -.32, .62), mat("4C7A5C", .6), INV.bod, .1)
HAM = empty((0, 0, 0), s1); cyl(.035, .6, (0, 0, .3), mat("B98555", .6), HAM, v=16); box((.34, .16, .16), (0, 0, .6), mat("9AA3B5", .3, .8), HAM, .03)
cyl(.02, 3, (.9, -.2, 5.6), EYE, s1); cyl(.5, .4, (.9, -.2, 4.1), mat("D8503F", .4, coat=.4), s1, v=32, r2=.12)
ball(.17, (.9, -.2, 3.92), mat("FFE2A0", .4, emit=5), s1)
SPK = [ball(.035, HIDE, mat("FFE27A", .4, emit=4), s1, seg=8) for _ in range(12)]

# 2 危ない道
s2 = stage(2)
box((60, 40, .3), (0, 19.2, 0), WALK, s2, .05); box((60, 9, .3), (0, -5.2, -.17), ROAD, s2, 0); box((60, 30, .3), (0, -24.6, 0), WALK, s2, 0)
for i in range(6): box((.55, 5.6, .02), (-.9 + i * .95, -4.6, -.01), LINE, s2, 0)
for i in range(5): building(s2, -7.5 + i * 3.8, 6.5 + (i % 2), 3.2, 3, 3.4 + (i * 1.7) % 2.6, ("E8B8A0", "B7CBE0", "F0D9A8", "C7D8BC", "D9BFD6")[i], .3, i)
tree(s2, -2.4, 2.6, 1.1); tree(s2, 3.9, 3.0, 1.2)
CAR, CB, CF = car(s2, "E5533D", False, 1.05); HER = Person(s2, "4C8BF5", "3B2C26", 1.2, cane=True)
WIT = Person(s2, "E9E2D4", "3A2C28", 1.1); box((.5, .3, .5), (0, -.32, .62), mat("4C7A5C", .6), WIT.bod, .1)

# 3 道を作る（足元の寄り → 引き → 雪の日 → 夕日の中を歩く）
s3 = stage(3)
box((80, 160, .3), (0, 0, -.15), mat("C9C2BE", .8), s3, 0)
for y in range(-8, 30): box((8, .03, .02), (0, y * 1.2, .005), mat("B4ACA8", .8), s3, 0)
for x in (-5.8, 5.8): box((4.6, 80, .34), (x, 20, 0), mat("7DBB6B", .9), s3, .1)
for i in range(7): tree(s3, -3.7 - (i % 2) * .5, 1 + i * 3.4, 1.15, "6FB65C"); tree(s3, 3.7 + (i % 2) * .5, 2.4 + i * 3.4, 1.15, "86C46C")
TL = [(tile(s3, (x, -5 + j, 0)), j) for j in range(26) for x in (-.5, .5)]
WLK = Person(s3, "4C8BF5", "3B2C26", 1.15, cane=True); INV3 = Person(s3, "E9E2D4", "3A2C28", 1.15); box((.5, .3, .5), (0, -.32, .62), mat("4C7A5C", .6), INV3.bod, .1)
SHOE = empty((0, 0, 0), s3); box((.62, 1.25, .3), (0, -.1, .2), mat("35508F", .5, coat=.3), SHOE, .14); box((.66, 1.3, .1), (0, -.1, .05), WHITE, SHOE, .04)
cyl(.25, 6, (0, .24, 3.2), mat("4A68B8", .7), SHOE, .05, r2=.42); [box((.4, .05, .05), (0, -.32 + i * .16, .37 + i * .03), WHITE, SHOE, .02) for i in range(3)]
BIG = tile(s3, (0, -40, .0), 2.6)
RING = [ball(.12, HIDE, mat("FFF0A0", .4, emit=3), s3, seg=10) for _ in range(16)]
SNOW = Flakes(s3, 90, (-4, -8, 0), (4, 14, 7), mat("FFFFFF", .5, emit=.8), .06, (.25, 0, -.9)); PETAL = Flakes(s3, 34, (-4, -7, 0), (4, 12, 6), mat("FFE3A0", .5, emit=1.6), .04, (.2, 0, .25), 5)
SN = [box((5.2, 70, .1), (x, 20, .16), WHITE, s3, .05) for x in (-5.9, 5.9)]

# 4 東京の街
s4 = stage(4)
box((80, 90, .3), (0, 30, -.15), mat("C3C7D2", .8), s4, 0); box((3.4, 90, .02), (-4.0, 30, .01), ROAD, s4, 0)
TT = [(tile(s4, (x, -5 + j, 0)), j) for j in range(34) for x in (-.5, .5)]
BL = [building(s4, x, y, w, 3, h, c, .45, i) for i, (x, y, w, h, c) in enumerate(((4.4, 4, 3, 6, "F0D9C0"), (4.6, 8.2, 3.2, 9, "BFD0E6"), (4.4, 12.6, 3, 7, "E6C2B4"), (4.8, 17, 3.4, 12, "D5DCEA"), (-7.6, 5, 3, 7.5, "C9DCC9"), (-7.8, 9.6, 3.2, 10, "EBD3AE"), (-7.4, 14, 3, 8, "C4C9E6"), (-7.8, 19, 3.4, 13, "E8C9C4"), (0, 34, 4, 9, "D9D3E8"), (-3.6, 32, 3, 12, "C6D6EA"), (3.8, 33, 3, 14, "E9DAC2")))]
PP = [Person(s4, c, h, 1.05, long=l, cane=q) for c, h, l, q in (("4C8BF5", "3B2C26", False, True), ("FF7D8E", "6B4530", True, False), ("46B58A", "2E2624", False, False), ("F2A93B", "4A3024", True, False))]
C4 = car(s4, "46B58A", False, .95)[0]

# 5 光でつながる日本
s5 = stage(5)
LL = dict(h=[(141.0,41.5),(141.4,41.3),(141.5,40.5),(142.0,39.6),(141.5,38.3),(141.0,38.2),(141.0,37.0),(140.6,36.3),(140.85,35.75),(140.4,35.2),(139.85,34.95),(139.95,35.6),(139.65,35.25),(139.1,35.2),(138.85,34.65),(138.6,35.1),(138.2,34.65),(137.0,34.65),(136.8,35.0),(136.55,34.7),(136.9,34.3),(136.0,33.75),(135.75,33.45),(135.1,33.9),(135.2,34.6),(134.0,34.6),(133.0,34.3),(132.3,34.2),(131.8,33.95),(130.9,34.0),(130.95,34.4),(131.6,34.65),(132.6,35.4),(133.2,35.6),(134.2,35.55),(135.3,35.75),(136.0,35.7),(136.1,36.2),(136.75,36.9),(136.75,37.35),(137.3,37.5),(137.0,37.0),(137.3,36.75),(138.2,37.15),(138.85,37.8),(139.4,38.2),(139.8,39.0),(140.0,39.7),(139.75,39.9),(140.0,40.5),(140.3,41.2),(140.7,40.9)],
    k=[(140.0,41.5),(141.15,41.85),(140.7,42.4),(141.0,42.35),(141.8,42.55),(143.25,42.0),(143.4,42.7),(144.4,42.95),(145.7,43.35),(145.2,43.7),(145.25,44.3),(143.7,44.2),(142.0,45.4),(141.65,45.3),(141.7,44.3),(141.35,43.3),(140.4,43.3),(140.4,42.9),(139.85,42.6),(140.0,42.1)],
    s=[(134.6,34.2),(134.7,33.8),(134.2,33.3),(133.6,33.5),(133.0,32.75),(132.4,33.4),(132.9,34.05),(133.6,34.0),(133.9,34.35)], q=[(130.9,33.9),(131.7,33.6),(131.9,33.1),(131.9,32.8),(131.4,31.4),(131.05,31.3),(130.6,31.2),(130.2,31.3),(130.2,32.1),(130.6,32.6),(129.8,32.6),(129.6,33.2),(130.4,33.6)],
    o=[(127.65,26.1),(127.85,26.1),(128.0,26.5),(128.3,26.75),(128.2,26.85),(127.9,26.65),(127.7,26.4)])
P = lambda lo, la: ((lo - 137) * .82 * .62, (la - 36.2) * .62)
box((60, .2, 60), (0, 1.2, 0), mat("16306B", 1), s5, 0); LAND = mat("3E7F78", .95)
POLY = [[P(*p) for p in v] for v in LL.values()]
for g in POLY: prism(g, .5, (0, .6, 0), LAND, s5, .04)
def inside(x, z, g):
    c = False
    for (a, b), (d, e) in zip(g, g[1:] + g[:1]):
        if (b > z) != (e > z) and x < (d - a) * (z - b) / (e - b) + a: c = not c
    return c
OK_ = P(133.93, 34.66); rr = random.Random(3); PT = [OK_, P(127.95, 26.5)]
for i in range(44):
    for j in range(46):
        x, z = P(128 + i * .42 + rr.uniform(-.1, .1), 30.5 + j * .34 + rr.uniform(-.08, .08))
        if any(inside(x, z, g) for g in POLY): PT.append((x, z))
PT.sort(key=lambda p: math.dist(p, OK_)); GL, GW = mat("FFC928", .4, emit=1.6), mat("FFE27A", .4, emit=1.2)
DOT = []
for i, p in enumerate(PT):
    e = empty((p[0], .3, p[1]), s5); ball(.075 if i else .16, (0, 0, 0), GL, e, (1, .6, 1), 10); DOT.append((e, math.dist(p, OK_)))
    if i and p[1] > P(130, 30)[1]: q = min(PT[:i], key=lambda q: math.dist(p, q)); line([(0, .03, 0), (q[0] - p[0], .03, q[1] - p[1])], .018, GW, e)
MAPM = Mood(("0D1B45", "10235A", "0B1638"), "A9BEFF", .4, ((-4, -9, 6), (0, 0, 0), 900, "FFE6C0", 5), ((6, -9, -2), (0, 0, 0), 420, "8FA8FF", 5), ((0, -7, 8), (0, 0, 3), 300, "FFFFFF", 4))

WARM = Mood(("2A3568", "1B2450", "0D1333"), "FFC9A0", .5, ((-3, -7, 5), (0, 0, 1.6), 520, "FFD9A8", 3), ((5, -7, 4), (0, 0, 1.5), 240, "FFB987", 4), ((.9, -.4, 3.7), (0, -.6, 1), 60, "FFD08A", .5))
a2, d2, a3, d3, a4, d4, a6, d6 = S[2], D[2], S[3], D[3], S[4], D[4], S[6], D[6]
WIDE3, SNOWT, TOK, BACK = a3 + d3 * .43, a4 - .15, a4 + d4 * .44, a6 + d6 * .53
H0 = ((0, 0, 1.05), (0, -7.6, 3.0)); H1 = ((0, 0, 1.05), (0, -6.9, 2.7))
SHOTS = [(0, 0, *H1, (0, 2, 1.3), (0, -8.6, 3.9), SUNSET), (S[1] - .15, 1, (0, 0, 2.3), (0, -10.6, 3.6), (0, 0, 2.0), (0, -8.4, 3.0), WARM),
    (a2 - .15, 2, (.2, -1.2, 1.3), (0, -15.2, 6.2), (.7, -1.2, 1.3), (.6, -12.2, 4.6), DAY), (a3 - .15, 3, (0, -40, .7), (-3.0, -45.6, 3.0), (0, -40, .5), (-2.2, -44.8, 2.2), DAWN),
    (WIDE3, 3, (0, 1.5, .4), (3.0, -11.0, 6.8), (0, 3, .5), (1.2, -10.5, 5.4), DAWN), (SNOWT, 3, (0, 0, 1.0), (-1.2, -11.6, 4.4), (0, 0, 1.2), (0, -9.6, 3.4), WINTER),
    (TOK, 4, (0, 6, 2.2), (0, -12, 4.2), (0, 8, 3.6), (0, -13.5, 6.4), DAWN), (S[5] - .15, 5, (OK_[0], 0, OK_[1]), (OK_[0], -5.5, OK_[1] - .6), (-.1, 0, -.3), (0, -20.4, -1.2), MAPM),
    (a6 - .15, 3, (0, -1, 1.5), (-1.8, -12, 3.2), (0, -2, 1.4), (-.6, -11, 2.5), SUNSET), (BACK, 0, (0, 3, 1.5), (0, -9.4, 4.6), *H1, SUNSET)]
STOP = a2 + d2 * .42; STEP_ = a3 + .75
json.dump(dict(cuts=[s[0] for s in SHOTS[1:]], stop=STOP, step=STEP_, wide=WIDE3, tokyo=TOK, back=BACK, snow=SNOWT), open(f"{W}/events.json", "w"))

def update(t):
    n = shoot(t, SHOTS); u = t if t < BACK - 1 else t - END
    # 主役
    HERO.location.z = .05 * abs(math.sin(u * math.pi)); HERO.scale = (1, 1, 1 - .025 * math.cos(u * math.pi * 2)); HF.set(u + 10, ph=0)
    if 0 <= t < .28: [setattr(e, "scale", (1, .5, .12 + 1.08 * ease(t, .1, .18))) for e in HF.eyes]
    FAR.pose(u + 20, (0, 11 + u * .8), math.pi, 1); F0.set(t, n in (0, 9))
    # 作業場
    h = (t * 2.4) % 1; up = math.sin(math.pi * h) ** .7
    INV.pose(t, (0, .75), 0, 0); INV.bod.rotation_euler = (.1 + .04 * up, 0, 0)
    HAM.location = (.95, -.75, 1.42 + .35 * up); HAM.rotation_euler = (0, -1.45 + .8 * up, 0); INV.hands[1].location = (.76, -1.27, 1.2 + .29 * up); INV.hands[0].location = (-.62, -1.2, 1.02)
    for i, o in enumerate(SPK): a = i * math.pi / 6; o.location = (-.05 + math.cos(a) * h * 1.0, -.8 + math.sin(a) * h * .5, 1.35 + 1.1 * h * (1 - h) * (1 + i % 3 * .4)) if h < .55 and n == 1 else HIDE
    # 危ない道
    c = ease(t, a2 - .6, STOP - a2 + .6); c = 1 - (1 - cl((t - a2 + .5) / (STOP - a2 + .5))) ** 2
    CAR.location = (-12 + 10.1 * c, -2.9, 0); CAR.rotation_euler = (0, 0, math.pi / 2); k = cl(1 - (t - STOP) / .6) if t > STOP else 0; CB.rotation_euler = (.1 * math.sin(k * 6) * k, 0, 0)
    w = 1 - ease(t, STOP - .35, .2)
    HER.pose(t, (1.15, -.7 - .5 * cl((t - a2) / 1.3) + .55 * ease(t, STOP - .1, .3)), 0, w, t > STOP - .1, dz=hop(t, STOP - .1, .4, .32)); WIT.pose(t, (3.0 - .55 * ease(t, STOP + .1, .5), 1.9), -.45, 0, t > STOP - .1, 2, hop(t, STOP, .4, .4) + hop(t, STOP + .45, .35, .15))
    # 足元の寄り
    q = ease(t, STEP_ - .4, .4); SHOE.location = (0, -40.1 - .9 * (1 - q), .37 + 1.0 * (1 - q)); SHOE.rotation_euler = (.35 * (1 - q), 0, 0)
    for i, o in enumerate(RING):
        r = cl((t - STEP_) / .8); a = i * math.pi / 8; o.location = (math.cos(a) * (.6 + 1.5 * r), -40 + math.sin(a) * (.8 + 1.5 * r), .45 + .5 * r) if 0 < r < 1 else HIDE; o.scale = (1 - r,) * 3
    # 道がつながる
    for i, (o, j) in enumerate(TL):
        g = ease(t, WIDE3 - .1 + j * .085 + (i % 2) * .04, .32) if n == 4 else 1; o.location.z = 0 if g >= 1 else 3.2 * (1 - g) + (0 if g > 0 else 40)
    snow = n == 5; SNOW.set(t, snow); PETAL.set(t, n in (4, 8))
    for o in SN: o.location.z = .16 if snow else -5
    if n == 4: INV3.pose(t, (-1.5, -2.6 + 2.6 * ease(t, WIDE3, 2)), .5, 1); WLK.pose(t, (0, -40))
    elif snow: INV3.pose(t, (-1.55, -1.4), .35, 0, True); WLK.pose(t, (0, -40))
    else: k = t - a6; WLK.pose(t, (0, 2.2 - .95 * k), 0, 1, dz=0); INV3.pose(t, (-1.75, 1.6), .3, 0, dz=hop(t, a6 + 1.0, .4, .22) + hop(t, a6 + 1.5, .4, .22)); 
    INV3.hands[1].location = (.62, -.2, 1.25 + .1 * math.sin(t * 11)) if n == 8 else (.5, -.12, .66)
    # 東京
    for i, o in enumerate(BL): g = back(t, TOK - .15 + i * .07, .6); o.location.z = -15 * (1 - g); 
    for i, (o, j) in enumerate(TT): g = ease(t, TOK + .1 + j * .04, .25); o.location.z = -.3 * (1 - g)
    k = t - TOK; PP[0].pose(t, (0, -1.5 + k * .9), math.pi, 1); PP[1].pose(t, (1.75, 6 - k * 1.0), 0, 1, ph=1); PP[2].pose(t, (-1.6, 3 + k * .8), math.pi, 1, ph=2); PP[3].pose(t, (1.9, 1 - k * .5), 0, 1, ph=3)
    C4.location = (-4.0, 22 - k * 5, 0)
    # 地図
    for i, (o, d) in enumerate(DOT):
        g = back(t, S[5] - .1 + d * .36, .35) if t > S[5] - .1 + d * .36 else 0; g *= 1 + .18 * math.sin(t * 5 - d * 1.6) * (i > 0); o.scale = (max(.001, g),) * 3

run(update, dict(stop=(2 * GAPX + 3.0, 1.9, 3.1), step=(3 * GAPX, -40, 2), path=(3 * GAPX, 2, 1), oka=(5 * GAPX + OK_[0], 0, OK_[1])))
