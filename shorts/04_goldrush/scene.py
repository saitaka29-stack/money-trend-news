"""金を掘りに走る人たちと、道具屋のブラナン。漫画風"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../common"))
from manga import *

sky("8FDCF5")
SAND, GOLD = mat("FFD98A", flat=True), mat("FFC51F", shade="E07B00")
ink(0); box((400, 400, .2), (0, 0, -.1), SAND, bevel=0); ink(.04)

def backdrop(x0, y0):
    ink(.12)
    for x, y, r, h, c in ((-7, 24, 7, 9, "E8935A"), (6.5, 27, 8.5, 12.5, "D9774A"), (0, 34, 9, 10.5, "F0A66A"), (15, 32, 8, 9, "E8935A"), (-16, 32, 8, 10, "D9774A")):
        cone(r, r * .32, h, (x0 + x, y0 + y, h / 2), mat(c), v=9)
        for k in range(4):
            a = -1.9 + k * .35; rr = r * (1 - .68 * (.25 + .15 * k)); ball(.33, (x0 + x + rr * math.cos(a), y0 + y + rr * math.sin(a), h * (.25 + .15 * k)), GOLD, seg=8)
    ink(.05)
    for x, y, s in ((-3.6, 9, 1.2), (5.2, 12, 1.5), (-7, 14, 1.4)):
        g = mat("3FAE5A"); X, Y = x0 + x, y0 + y
        cyl(.28 * s, 2.2 * s, (X, Y, 1.1 * s), g, bevel=.2, v=16)
        for q, z in ((-1, 1.0), (1, 1.3)): cyl(.17 * s, .55 * s, (X + q * .42 * s, Y, z * s), g, bevel=.05, v=12, rot=(0, math.pi / 2, 0)); cyl(.17 * s, .7 * s, (X + q * .65 * s, Y, (z + .3) * s), g, bevel=.12, v=12)
    ink(0)
    for x, y, z, s in ((-6, 45, 20, 1.6), (7, 45, 23, 1.9), (2, 48, 28, 1.5)):
        for dx, r in ((-1.4, 1), (0, 1.5), (1.5, 1.1)): ball(r * s, (x0 + x + dx * s, y0 + y, z + r * .4 * s), WHITE, scale=(1.2, .4, .8))
    ink(.04)
backdrop(0, 0); backdrop(80, 0)

CO = [("E63946", "8A5A34", "7A4A2A"), ("3A86FF", "C98B4A", None), ("FF9F1C", "6B4A33", "C96A2B"), ("8338EC", "A9713F", None), ("2EC4B6", "7A4E2E", "4A3426"), ("FF6FA3", "B9824A", None), ("F4F1DE", "5E3F2A", "9A5B2C"), ("7BC950", "8A5A34", None)]
CROWD = [Man(*c) for c in CO]
BOSS = Man("FFFFFF", "2B2D42", "6B3F22", pick=False, vest="1E7F5C", top=True)

# 店
SHOP = empty((0, 0, 0)); ST = [mat("E63946"), mat("FFF4E0")]
box((3.1, .8, .95), (0, -.9, .48), WOOD, SHOP); box((3.4, 1.0, .12), (0, -.9, 1.0), mat("D99355"), SHOP)
for i in range(5): box((.03, .02, .8), (-1.2 + i * .6, -1.31, .48), mat("6E3F1E", flat=True), SHOP, 0)
for x in (-1.62, 1.62): box((.16, .16, 4.0), (x, .5, 2.0), WOOD, SHOP)
for i in range(8):
    o = box((.44, 2.1, .1), (-1.54 + i * .44, -.35, 3.75), ST[i % 2], SHOP, .02); o.rotation_euler = (.32, 0, 0)
    ball(.22, (-1.54 + i * .44, -1.33, 3.4), ST[i % 2], SHOP, (1, .3, .9), 16)
box((2.5, .14, .74), (0, -.5, 4.5), mat("FFF4E0"), SHOP); text("道具屋", .56, (0, -.62, 4.48), EYE, SHOP)
ink(.03)
def dish(k=1, face=True):
    """金を探すお皿。face=Trueなら立てて顔つき"""
    r = empty(HIDE); b = empty((0, 0, 0), r); R = (math.pi / 2, 0, 0) if face else (0, 0, 0); z = .72 if face else 0
    cyl(.72, .16, (0, 0, z), STEEL, b, bevel=.05, rot=R); ink(0); cyl(.6, .02, (0, -.085, z) if face else (0, 0, .085), mat("E6EEF6", flat=True), b, bevel=0, rot=R)
    cyl(.5, .02, (0, -.095, z) if face else (0, 0, .095), mat("D3DEEA", flat=True), b, bevel=0, rot=R); ink(.03)
    return (r, b, Face(b, 0, -.13, .8, 1.25)) if face else (r, b, None)
PAN = dish()
for q in (-1, 1): ball(.12, (q * .28, -.02, .02), mat("4A6FA5"), PAN[0], (1, 1.3, .7), 14)
STACK = [dish(1, False)[0] for _ in range(5)]
HANDS = [dish(1, False)[0] for _ in range(3)]
SALE = [dish(1, False)[0] for _ in range(4)]

# 川（x=80）
ink(0); box((60, 5.2, .02), (80, -1.2, .02), mat("4CC3F0", flat=True), bevel=0)
RIP = [box((1.3, .07, .02), (0, 0, .05), WHITE, bevel=0) for _ in range(12)]; ink(.04)
PEB = [[ball(.09, (.2 * math.cos(j * 1.3), .2 * math.sin(j * 1.3), .14), mat("8D7B6C"), h, seg=8) for j in range(5)] for h in HANDS]
NUG = empty(HIDE); [ball(r, p, GOLD, NUG, seg=7) for r, p in ((.62, (0, 0, .5)), (.4, (-.45, -.1, .35)), (.42, (.42, -.15, .4)), (.3, (.1, -.2, .95)))]
NF = Face(NUG, 0, -.66, .55, .95)
BIT = [ball(.17, (0, 0, .2), GOLD, HANDS[1], seg=8)]
for x, y, s in ((-2.3, 2.1, .6), (2.4, 2.3, .8), (-2.7, -4.3, .5), (2.3, -4.6, .55)): ball(s, (80 + x, y, s * .4), mat("A89B94"), scale=(1.2, 1, .8), seg=10)

O = 80
FRONT = ((0, 0, 2.15), (0, -14.2, 3.4)); CLOSE = ((0, -.3, 2.0), (0, -8.8, 2.6)); WIDE = ((0, 0, 1.3), (-6, -17, 5.6)); WIDE2 = ((0, 0, 1.5), (-3.5, -17, 6.2))
NUGC = ((O, 0, 1.0), (O, -6.4, 2.0)); RUSH = ((0, 0, 2.0), (0, -11, 1.0))
COUNT = ((0, -.8, 1.95), (0, -9.4, 2.7)); TAGC = ((0, -1.1, 1.75), (0, -7, 2.0)); RIV = ((O, -1.1, 1.35), (O, -12.2, 3.6)); LINEUP = ((1.0, -1.0, 2.0), (-2.2, -14.5, 4.4))
ZOOM = S[0] + D[0] * .47; NUGT = S[2] - .15; CROW = S[2] + D[2] * .42; BANG = S[4] + D[4] * .42; TOOL = S[5] + D[5] * .5; HOME = S[6] + D[6] * .66
CUT = [S[1] - .15, NUGT, CROW, S[3] - .15, S[4] - .15, S[5] - .15, S[6] - .15, HOME]
DON = S[3] + D[3] * .68
json.dump(dict(cut=CUT, zoom=ZOOM, crow=CROW, bang=BANG, tool=TOOL, home=HOME, don=DON), open(f"{W}/events.json", "w"))
def q12(t): return round(t * FPS) / FPS

def update(t):
    n = sum(t >= round(c * FPS) / FPS - 1e-6 for c in CUT)
    for m in CROWD: m.hide()
    for o in [PAN[0], NUG, *HANDS, *SALE, *STACK]: o.location = HIDE
    BOSS.pose(t, (0, .35, .5)); BOSS.h[0].location = (-.6, -.12, .8); BOSS.h[1].location = (.6, -.12, .8)
    if n != 5 and n not in (2, 6):
        for i, o in enumerate(STACK): o.location = (1.05, -.9, 1.17 + i * .15); o.scale = (.62,) * 3
    if n in (0, 8):                       # 冒頭と最後：みんなが山へ走る中、1人だけ店番
        tt = t if n == 0 else t - END
        if n == 0: look(*cams(t, FRONT, [(ZOOM, .35, CLOSE)]))
        else: look(*FRONT)
        for i, m in enumerate(CROWD):
            x = ((-tt * 4.6 + i * 1.75 + 3) % 14) - 7; y = -3.6 if i % 4 == 0 else 2.6
            if n == 0 and t > ZOOM + .1 and y < 0: continue
            m.pose(t, (x, y - .3 * (i % 3), 0), -math.pi / 2 + .25, 1, i * 1.3)
        BOSS.h[1].location = (.75, -.2, 1.35 + .12 * math.sin(t * 9))
        if n == 0: BOSS.b.location.z += hop(t, ZOOM + .5, .4, .3) + hop(t, ZOOM + 1.1, .4, .3)
        PAN[0].location = (-.85, -.95, 1.1); PAN[0].scale = (.72,) * 3; PAN[1].rotation_euler = (0, .1 * math.sin(t * 6), 0); PAN[2].set(t, ph=1)
    elif n == 1:                          # 舞台はアメリカ
        e = (t - CUT[0]) / (CUT[1] - CUT[0]); look(*(mix(WIDE[k], WIDE2[k], e) for k in (0, 1)))
        for i, m in enumerate(CROWD[:4]): m.pose(t, (4.5 - i * 1.8 - (t - CUT[0]) * 1.1, 1 + i * .9 - 4, 0), -math.pi / 2 - .5, .6, i)
    elif n == 2:                          # 金が見つかる
        look(*NUGC); a = CUT[1]; k = 1.15 * back(t, a, .3); NUG.location = (O, -1.2, .1 + hop(t, a + .35, .4, .3)); NUG.scale = (max(.01, k),) * 3; NUG.rotation_euler = (0, .08 * math.sin(t * 7), 0); NF.set(t)
    elif n == 3:                          # 押し寄せる
        look(*RUSH); u = t - CROW
        for i, m in enumerate(CROWD): m.pose(t, (-2.1 + 1.4 * (i % 4) + .5 * (i // 4), -1.4 + 2.4 * (i // 4) + .7 * (i % 2) - u * 1.7, 0), .08 * (1.5 - i % 4), 1, i * 1.7)
        SHOP.location = HIDE; BOSS.hide()
        for o in STACK: o.location = HIDE
    elif n in (4, 5):
        if n == 4: look(*COUNT)
        else: look(TAGC[0], tuple(Vector(TAGC[1]) + Vector((.1 * math.sin(t * 70), 0, .1 * math.cos(t * 60))) * cl(1 - (t - BANG) / .3) * (t > BANG)))
        e = cl((t - DON + .3) / .3); z = 1.1 + 5.5 * (1 - e * e) if n == 4 else 1.1
        s = 1.25 * (1 + .25 * hop(t, DON, .3, 1)); PAN[0].location = (0, -1.0, z) if t > DON - .3 else HIDE
        g = 1 + .28 * back(t, BANG, .2) if n == 5 and t > BANG else 1
        PAN[0].scale = (s * g, s * g, 1.25 * g * (1 - .3 * hop(t, DON, .3, 1))); PAN[1].rotation_euler = (0, .07 * math.sin(t * 6), 0); PAN[2].set(t, ph=1)
        if n == 5: BOSS.r.location = (0, .9, .5)
        if n == 4: BOSS.h[0].location = (-.8, -.3, 1.0 + .5 * ease(t, DON, .2)); BOSS.h[1].location = (.8, -.3, 1.0 + .5 * ease(t, DON, .2)); BOSS.b.location.z += hop(t, DON, .35, .25)
    elif n == 6:                          # 川で金を探す：出るのは1人だけ
        look(*RIV); a = CUT[5] + .1; found = t > S[5] + D[5] * .3
        for i in range(3):
            x, y = O + (i - 1) * 1.72, -.9 - (.5 if i == 1 else 0); u = hop(t, TOOL + .5 + i * .22, .4, .5)
            j = abs(math.sin((t - a) * 8)) * .3 if i == 1 and found and t < TOOL else 0
            CROWD[i].pose(t, (x, y, -.12), 0, 0, i, found and i != 1 and t < TOOL + .3, 1.0, j)
            sh = .1 * math.sin(t * 14 + i) * (not found); up = .08 * ease(t, TOOL + .1, .3)
            HANDS[i].location = (x + sh, y - .8, .72 + j + up + u * .5); HANDS[i].scale = (.8,) * 3; HANDS[i].rotation_euler = (.38 + 1.1 * ease(t, TOOL + .1, .3), 0, 0)
            for q in (0, 1): CROWD[i].h[q].location = ((2 * q - 1) * .55 + sh, -.75, .82 + up + u * .5)
            for p in PEB[i]: p.hide_render = t > TOOL + .2
        BIT[0].hide_render = not found or t > TOOL + .2
        for i, o in enumerate(RIP): o.location = (O - 6 + (i * 2.7 + t * 1.2) % 12, -3.4 + (i * 1.1) % 4.4, .05)
    elif n == 7:                          # 店に行列
        look(*LINEUP); BOSS.h[0].location = (-.7, -.6, 1.2 + .15 * math.sin(t * 10))
        for i, m in enumerate(CROWD[:6]): m.pose(t, (1.5 + i * .8, -2.0 - .75 * i, 0), math.pi + .5, 0, i, jump=abs(math.sin(t * 6 + i)) * .16)
        PAN[0].location = (0, -1.0, 1.1); PAN[0].scale = (1,) * 3; PAN[1].rotation_euler = (0, .1 * math.sin(t * 6), 0); PAN[2].set(t)
    if n != 3: SHOP.location = (0, 0, 0)
    for i, m in enumerate(CROWD):
        if n != 6: m.h[0].location = (-.6, -.12, .8); m.h[1].location = (.6, -.12, .8)

run(update, dict(boss=(0, .35, 2.7), pan=(0, -1, 2.3), m0=(O - 1.72, -.9, 2.5), m1=(O, -1.4, 2.6), m2=(O + 1.72, -.9, 2.5), nug=(O, -1.2, 1.9)))
