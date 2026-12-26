"""夜の路地。3軒のお店が消え、奥の扉の先に、おばけの料理人の台所がある。最後に路地へ戻る"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../common"))
from spooky import *

NAMES = [("からあげ", "FF5A36"), ("カレー", "FFB400"), ("サラダ", "3DBE5B")]
WD, MET, CR = mat("6B4326", .6), mat("AEB8C2", .3, metal=.5), mat("FFF4DC", .5)
frac = lambda i, k: S[i] + D[i] * k
VAN = frac(0, .74); PEEK = frac(1, .71); OPEN = S[2] - .25; ON = frac(2, .80); BACK = frac(6, .46); RISE = BACK + 2.0
SHOW = [frac(2, k) for k in (.21, .41, .60)]

# ---- 路地 ----
G0 = mat("20283C", .25, coat=.4); BR = mat("34405E", .8)
box((6.6, 21, .3), (0, -2.4, -.15), G0, bevel=0)
for j in range(13): box((6.4, .05, .02), (0, -11 + j * 1.5, .005), mat("141A2A", .6), bevel=0)
ALLEY = empty()
for q in (-1, 1):
    box((.4, 21, 11), (q * 3.4, -2.4, 5.5), BR, ALLEY, 0)
    for j in range(5):
        for z in (3.2, 6.2): box((.12, 1.3, 1.5), (q * 3.18, -7 + j * 3.2, z), mat("11182B", .3, coat=.6), ALLEY)
    cyl(.09, 11, (q * 3.1, 3.4, 5.5), mat("56617F", .5), ALLEY)
for x, y, s, r in ((-2.5, 2.2, 1, .2), (-2.45, 2.25, .7, -.3), (2.5, 5, .9, .1)):
    o = box((s, s, s * .8), (x, y, s * .4 if s != .7 else 1.15), mat("7A5B3C", .8), ALLEY); o.rotation_euler = (0, 0, r)
cyl(.42, 1.1, (2.4, 1.6, .55), mat("4A6572", .5), ALLEY)
# 奥の壁と扉
DW = empty()
for a, b in ((-3.4, -.85), (.85, 3.4)): box((b - a, .3, 11), ((a + b) / 2, 8, 5.5), BR, DW, 0)
box((1.7, .3, 8.1), (0, 8, 6.95), BR, DW, 0)
for x in (-.9, .9): box((.14, .45, 2.95), (x, 7.95, 1.47), WD, DW)
box((1.94, .45, .14), (0, 7.95, 2.95), WD, DW)
DOOR = empty((-.82, 7.9, 0)); RD = mat("9B1C2B", .5, coat=.3)
box((1.64, .12, 2.88), (.82, 0, 1.45), RD, DOOR); ball(.09, (1.45, -.12, 1.35), GOLD, DOOR)
for z in (.75, 2.05): box((1.2, .06, .95), (.82, -.06, z), mat("7E1422", .5), DOOR)
LM, LS = glow("FF4A3D"); LANT = empty((0, 7.45, 3.75)); ball(.36, (0, 0, 0), LM, LANT, (1, 1, 1.2))
for z in (-.42, .42): cyl(.2, .1, (0, 0, z), EYE, LANT)
l_lan = lamp((0, 6.8, 3.6), None, .3, (1, .28, .2), "POINT")

# ---- 3階建ての「お店」（書き割り） ----
SHOP = empty(); box((5.1, .35, 9.1), (0, 0, 4.55), mat("2C3350", .7), SHOP)
sg = []
for i, (n, c) in enumerate(NAMES):
    z = 6.15 - i * 2.95; m, s = glow(c); w, u = glow("FFC860"); sg += [(s, 1.1), (u, .95)]
    box((4.7, .3, .95), (0, -.25, z + 2.1), m, SHOP, .12); tm, ts = glow("FFFFFF"); sg.append((ts, 1.2)); text(n, .85, (0, -.42, z + 2.1), tm, SHOP)
    for x in (-1.35, 1.35):
        box((1.7, .1, 1.3), (x, -.18, z + .72), w, SHOP, .05)
        for d in (0,): box((.07, .14, 1.3), (x + d, -.22, z + .72), WD, SHOP, 0)
        box((1.7, .14, .07), (x, -.22, z + .72), WD, SHOP, 0)
    for k in range(3): box((.27, .05, .6), (-.3 + k * .3, -.24, z + 1.05), m, SHOP, .02)
for x, z in ((-1.7, 6.75), (1.6, 3.75), (-1.1, .85)):
    ball(.2, (x, -.25, z + .28), EYE, SHOP, (1, .2, 1)); ball(.34, (x, -.25, z - .12), EYE, SHOP, (1, .15, .8))
ball(1.25, (1.7, 10.5, 13.6), glow("FFF3C4", 1.1)[0], seg=32)
l_shop = lamp((0, -4.6, 3), (0, 0, 3.5), 4, (1, .72, .4)); l_moon = lamp((-1, -9, 13), (0, 2, 1), 5, (.42, .58, 1)); l_alley = lamp((0, 3.5, 10), (0, 5, 0), 4, (.4, .55, 1))
GM, GA = ghostly(alpha=.93, emit=.3)

# ---- 台所 ----
KIT = empty((0, 0, 0)); box((8.4, 12.6, .3), (0, 14.3, -.15), mat("CFE6E4", .35, coat=.3), KIT, 0)
for i in range(-4, 5):
    for j in range(8):
        if (i + j) % 2: box((.98, .98, .02), (i, 9 + j * 1.0, .005), mat("9CC9C6", .4), KIT, 0)
TW = mat("FFE3C2", .8); box((8.4, .3, 8), (0, 20, 4), TW, KIT, 0)
for q in (-1, 1): box((.3, 12, 8), (q * 4.1, 14.2, 4), TW, KIT, 0)
box((8.4, 12, .3), (0, 14.2, 8), TW, KIT, 0)
box((8.1, .1, 2.2), (0, 19.8, 1.6), mat("7CCFC4", .4, coat=.3), KIT, 0)
box((4.3, 1.1, 1.0), (0, 17, .5), mat("FF8F6B", .5, coat=.2), KIT, .06); box((4.5, 1.25, .12), (0, 17, 1.04), mat("F4F1EA", .3, coat=.4), KIT, .04)
for z in (3.1,): box((3.6, .5, .1), (0, 19.6, z), WD, KIT)
for i in range(6): cyl(.17, .42, (-1.45 + i * .58, 19.55, 3.38), mat(("FF5A5F", "2EC4B6", "FFB400", "8338EC", "7BC950", "3A86FF")[i], .4, coat=.4), KIT, .05)
for q in (-1, 1):
    cyl(.32, .4, (q * 1.75, 17.1, 1.32), MET, KIT, .05); cyl(.34, .06, (q * 1.75, 17.1, 1.55), mat("77828E", .3, metal=.5), KIT); ball(.07, (q * 1.75, 17.1, 1.63), EYE, KIT)
STEAM = [ball(.13, (0, 0, 0), ghostly("FFFFFF", .5)[0], seg=16) for _ in range(6)]
l_under = lamp((0, 17.05, 1.15), (0, 18.1, 2.6), .5, (.35, 1, .55)); l_back = lamp((0, 19, 5.5), (0, 17, 1), 2, (.55, .3, 1))
l_k1 = lamp((-2, 10.5, 7.2), (0, 17, 1.2), 3.5, (1, .95, .87)); l_k2 = lamp((2.6, 13, 7), (0, 18, 1), 3, (.92, .96, 1))

GH, GF, ARMS = ghost(GM)
HAT = empty(parent=GH); cyl(.36, .3, (0, 0, 1.75), WHITE, HAT, .03)
for x, y, r in ((-.22, 0, .27), (.22, 0, .27), (0, .1, .3), (0, -.12, .27)): ball(r, (x, y, 2.02), WHITE, HAT)
SC = Scare(GF, GH, -.47, 1.2, 1.15)
PEYE = [ball(.075, (.5 + .24 * k, 8.35, 1.85), glow("FF3030", 4)[0], seg=14) for k in (0, 1)]
BOARD = []
for n, c in NAMES:
    e = empty(); box((1.75, .14, .62), (0, 0, 0), mat(c, .4, emit=.25, coat=.3), e, .08); box((1.6, .16, .48), (0, 0, 0), mat(c, .4, emit=.45), e, .06)
    text(n, .42, (0, -.1, 0), mat("FFFFFF", .4, emit=.8), e); BOARD.append(e)
def dish(i):
    e = empty(); cyl(.4, .07, (0, 0, .04), mat("8FD3FF", .3, coat=.4), e, .03)
    if i == 0:
        for a in range(5): ball(.13, (.16 * math.cos(a * 1.26), .16 * math.sin(a * 1.26), .16), mat("C46A1E", .6), e, (1, .9, .9), 14)
        ball(.13, (0, 0, .3), mat("D67E2B", .6), e, seg=14)
    elif i == 1:
        ball(.17, (-.17, .04, .1), WHITE, e, (1, 1.1, .8), 18); ball(.2, (.12, -.02, .08), mat("A34F12", .25, coat=.8), e, (1.2, 1.2, .8), 18)
        for x, y in ((.08, -.12), (.2, .02)): box((.09, .09, .09), (x, y, .2), mat("FF7F11", .5), e, .02)
    else:
        for a in range(6): ball(.13, (.17 * math.cos(a * 1.05), .17 * math.sin(a * 1.05), .13), mat("4FBF4A" if a % 2 else "7BD95B", .6), e, (1, 1, .7), 14)
        for x, y in ((0, -.1), (.12, .1), (-.1, .05)): ball(.08, (x, y, .25), mat("FF3B3B", .3, coat=.5), e, seg=12)
    return e
DISH = [dish(i) for i in range(3)]; DX = (-1.05, 0, 1.05)
BAG = empty(); box((.85, .6, .85), (0, 0, .43), mat("2EC4B6", .5), BAG, .06); box((.9, .65, .12), (0, 0, .86), mat("1E9C90", .5), BAG, .04); BF = Face(BAG, 0, -.32, .5, .9)
SEAT = empty(); gm2, ga2 = ghostly("FFB38A", .75, .15)
cyl(.55, .1, (0, 0, .85), gm2, SEAT); cyl(.08, .85, (0, 0, .42), gm2, SEAT)
for q in (-1, 1): cyl(.26, .1, (q * .85, 0, .5), gm2, SEAT); cyl(.06, .5, (q * .85, 0, .25), gm2, SEAT); box((.08, .45, .6), (q * 1.08, 0, .85), gm2, SEAT, .03)
STOVE = []
for k in range(2):
    e = empty(); box((.95, .7, .8), (0, 0, .4), mat("C5CCD6", .4, coat=.3), e, .06); box((.6, .05, .4), (0, -.36, .4), mat("263043", .2, coat=.5), e, .03)
    cyl(.24, .28, (0, 0, .94), mat("FF5A5F", .4, coat=.4), e, .04); STOVE.append(e)
COINS = [coin(.36) for _ in range(9)]
for c in COINS: c.rotation_euler = (math.pi / 2, 0, 0)
CUS = [person("3A86FF"), person("FF8FAB", "3A2A22", "FFDDB8"), person("FFB400", "8A5A2B", "E9B183")]

C0 = ((0, 0, 4.55), (0, -20.4, 3.6)); C1 = ((0, 8, 1.95), (0, .3, 1.7)); K0 = ((0, 17, 2.2), (0, 8.4, 2.5)); K1 = ((0, 17, 1.8), (0, 6.9, 3.4)); K2 = ((0, 17, 1.85), (0, 6.9, 3.6)); K3 = ((0, 17, 2.6), (0, 8.2, 2.6))
MOVES = [(0, VAN, ((0, 0, 4.4), (0, -18.6, 3.2))), (S[1] - .2, D[1] * .95, C1), (OPEN + .15, 1.0, K0), (S[3] - .1, .7, K1), (S[4] - .1, .6, K2), (S[5] - .1, .6, K2), (S[6] - .1, .7, K3), (BACK, .75, C1), (BACK + .6, END - BACK - .75, C0)]
json.dump(dict(van=VAN, peek=PEEK, open=OPEN, on=ON, back=BACK, rise=RISE, show=SHOW), open(f"{W}/events.json", "w"))

def update(t):
    look(*cams(t, C0, MOVES)); cy = cam.location.y; inside = cy > 6.3
    # お店：明かりが切れて沈む → 最後にせり上がって灯る
    sink = ease(t, VAN + .3, .75) if t < RISE else 1 - ease(t, RISE, .7)
    SHOP.location = (.05 * math.sin(t * 50) * (0 < sink < 1), 0, -9.4 * sink) if sink < 1 else HIDE
    lit = 1 - flick(t, VAN - .1, .4) if t < RISE else flick(t, RISE + .8, .4)
    for s, k in sg: s.default_value = k * (.03 + .97 * lit)
    l_shop.energy = 420 * lit * (1 - sink); l_moon.energy = 1500; l_alley.energy = 900 if not inside else 0
    # 赤いちょうちんと扉
    a = flick(t, S[1] + .5, .5) if t < BACK + .9 else 1 - ease(t, BACK + 1.2, .5) * .5
    if t > BACK: a = max(a, .5)
    LS.default_value = .1 + 1.4 * a; l_lan.energy = 130 * a * (.9 + .1 * math.sin(t * 9)); LANT.rotation_euler = (0, .12 * math.sin(t * 2.4), 0)
    op = .28 * ease(t, PEEK, .35) + 1.55 * back(t, OPEN, .6) if t < BACK + .7 else 1.83 * (1 - ease(t, BACK + .8, .45))
    DOOR.rotation_euler = (0, 0, op); w = OPEN + .55 < t < BACK + .5 and inside
    for o in (DW, DOOR, LANT): o.location.z = -60 if w else (3.75 if o is LANT else 0)
    KIT.location.z = 0 if t > PEEK - .1 and t < BACK + 1.4 else -60
    # 台所の明かり
    on = flick(t, ON, .3) if t < BACK + .5 else 1 - ease(t, BACK + .6, .6); dark = PEEK - .1 < t < ON + .2
    l_under.energy = (26 if dark else 0) * (.85 + .15 * math.sin(t * 13)); l_back.energy = 120 if dark else 40 * on
    l_k1.energy = 560 * on; l_k2.energy = 300 * on; ink = inside or t > PEEK - .1
    world((.2, .3, .8), .13) if on < .5 else world((.8, .88, 1), .12 + .25 * on)
    # おばけ
    fl = .1 * math.sin(t * 3.1); u = 1.25
    if VAN + .45 < t < VAN + 1.15: put(GH, (0, .5 + 1.2 * ease(t, VAN + .8, .3), 1.6 + fl), 1.9 * back(t, VAN + .45, .18) * (1 - ease(t, VAN + .95, .2)))
    elif ink and t < BACK + 1.4:
        h = sum(hop(t, x, .4, .25) for x in SHOW) + hop(t, ON + .1, .5, .5) + hop(t, frac(3, .8), .5, .5) + hop(t, frac(5, .66), .4, .3) + hop(t, frac(6, .2), .4, .3)
        put(GH, (.12 * math.sin(t * 1.7), 18.1, .55 + fl + h), u); GH.rotation_euler = (0, .07 * math.sin(t * 2.3), 2 * math.pi * ease(t, frac(3, .8), .55))
    else: put(GH, None)
    if t < S[1]: GH.rotation_euler = (0, 0, 0)
    GF.set(t, ph=1); SC.set(t < ON + .1, t)
    for o in PEYE: o.hide_render = not PEEK + .1 < t < OPEN + .1
    up = max([1 - cl(abs(t - x - .3) / .35) for x in SHOW] + [cl((t - S[6]) * 3) if t < BACK else 0])
    for q, o in zip((-1, 1), ARMS): o.location = (q * (.62 + .1 * up), -.12 - .12 * up, .85 + .85 * up)
    # 看板：頭の上に出して、上の壁へ
    for i, o in enumerate(BOARD):
        a = SHOW[i]; x, z = (0, 3.95 + .68 * (2 - i))
        if t < a or t > BACK + 1.2: put(o, None); continue
        e = ease(t, a + .55, .35); p = mix((0, 17.7, 3.15), (x, 18.6, z), e); hh = hop(t, frac(5, .36) + i * .12, .35, .2) + hop(t, frac(6, .2) + i * .15, .35, .2)
        put(o, (p[0], p[1], p[2] + hh), 1.08 * back(t, a, .25) * (1 - .1 * e + .12 * hop(t, frac(6, .2) + i * .15, .35, 1)))
        o.rotation_euler = (0, .04 * math.sin(t * 3 + i), 0)
    for i, o in enumerate(DISH):
        a = SHOW[i] + .1; g = ease(t, frac(5, .6) + i * .14, .5); p = mix((DX[i], 16.72, 1.1), (DX[i] * 1.12, 14.95, .5), g)
        if t > S[6]: g = 0; p = (DX[i], 16.72, 1.1)
        s = (1.05 - .3 * g) * (back(t, a, .25) if t < S[6] else back(t, S[6], .25)) if a < t < BACK + 1.2 else 0
        put(o, (p[0], p[1], p[2] + .7 * math.sin(math.pi * g) + (hop(t, frac(5, .85), .35, .15) if g == 1 else 0)), s)
    for k, o in enumerate(STEAM):
        c = (t * .7 + k / 3) % 1; put(o, (-1.75 if k < 3 else 1.75, 17.1 + 0, 1.6 + 1.1 * c), (1 - c) * 1.2 if ink and t < BACK + 1 else 0)
        o.location.x += .1 * math.sin(c * 7 + k)
    # 配達バッグ → 客席と厨房が消える → 費用のコインが減る
    a = frac(3, .28); s = back(t, a, .3) if a < t < S[4] + .1 else 1 - ease(t, S[4] + .1, .2) if t >= S[4] else 0
    put(BAG, (0, 14.9, hop(t, a + .3, .4, .4) + hop(t, frac(3, .8), .4, .3)), s * 1.25); BF.set(t, ph=2)
    a, b = S[4] + .05, frac(4, .2); s = back(t, a, .25) * (1 - ease(t, b, .22)) if t > a else 0; put(SEAT, (-.85, 15.3, 1.2 * ease(t, b, .22)), s * .68); SEAT.rotation_euler = (0, 0, .25)
    for k, o in enumerate(STOVE):
        a, b = S[4] + .3 + k * .12, frac(4, .43) + k * .15; put(o, (.6 + k * .78, 15.3 + k * .1, 1.2 * ease(t, b, .22)), back(t, a, .25) * (1 - ease(t, b, .22)) * .72 if t > a else 0)
    for k, o in enumerate(COINS):
        a, b = frac(4, .56) + k * .03, frac(4, .74) + (8 - k) * .05; go = ease(t, b, .4) if k > 2 else 0
        s = back(t, a, .2) if a < t < S[5] else 1 - ease(t, S[5], .15) if t >= S[5] else 0
        put(o, (.0 + 2.6 * go * (1 if k % 2 else -1), 15.2, .07 + k * .125 + 1.2 * math.sin(math.pi * go)), s * (1 - .9 * go))
    for i, c in enumerate(CUS):
        a = S[5] + .1 + i * .13; s = back(t, a, .3) if a < t < S[6] else 1 - ease(t, S[6], .25) if t >= S[6] else 0
        put(c[0], (DX[i] * 1.12, 15.4, hop(t, frac(5, .85) + i * .05, .4, .2)), .62 * s); c[2].set(t, ph=i)

run(update, dict(door=(0, 8, 2.95), bag=(0, 14.9, 1.3), seat=(-1, 15.2, 1.2), stove=(1.1, 15.2, 1.4), coin=(0, 15.2, 1.4), ghost=(0, 18, 2.9)))
