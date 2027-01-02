"""昔のお店。店員がこっそり抜く→レジが来る→引き出しを開けるとチーン→奥の店長が振り向く"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../common"))
from kit import *

WOOD, DARK, TOP = mat("A8643A", .5, coat=.2), mat("7A4326", .55), mat("D08A52", .35, coat=.4)
GOLD, BRASS, RED = mat("FFC02E", .22, .8), mat("F2B33D", .28, .55, coat=.4), mat("D9363E", .35, coat=.4)
CREAM, NAVY = mat("FFF3DC", .4), mat("22304F", .5)
X0, Z0 = -.9, 1.5                                     # レジの位置（カウンターの上）
box((60, 60, .3), (0, 5, -.15), mat("C98B5B", .8), bevel=0)
box((30, .3, 24), (0, 5, 8), mat("3FA39A", .85), bevel=0)
for i in range(-8, 9): box((.07, .05, 24), (i * .9, 4.83, 8), mat("37948C", .85), bevel=0)
box((8.4, 1.5, 1.35), (0, .1, .68), WOOD, bevel=.05); box((8.7, 1.8, .2), (0, .05, 1.4), TOP, bevel=.06)
for i in range(-3, 4): box((.95, .08, .85), (i * 1.15, -.67, .68), DARK, bevel=.05)
# 棚のびん
COL = [mat(c, .25, coat=.8) for c in ("FF5A5F", "FFB400", "7BC950", "3A86FF", "FF8FAB", "FF7F11")]
box((7.4, .7, .14), (0, 4.5, 3.3), DARK)
for i in range(13):
    x = -3.3 + i * .55; cyl(.17, .55, (x, 4.4, 3.65), COL[i % 6], v=18, bevel=.06); cyl(.07, .25, (x, 4.4, 4.02), COL[i % 6], v=12)
# 奥の店長の部屋（窓）
WX, WZ = .2, 6.0
box((3.9, .1, 3.0), (WX, 4.7, WZ + .95), mat("FFE2A6", .6, emit=.35), bevel=0)
for x in (-2, 2): box((.26, .9, 3.3), (WX + x, 4.4, WZ + .95), DARK)
box((4.5, 1.0, .28), (WX, 4.4, WZ + 2.6), DARK); box((4.5, 1.3, .3), (WX, 4.0, WZ - .5), DARK)
box((1.5, .1, .5), (WX, 3.32, WZ - .5), GOLD); text("店長", .36, (WX, 3.25, WZ - .5), NAVY)

# レジ
REG = empty((X0, 0, Z0)); RB = empty((0, 0, 0), REG)
box((2.5, 1.5, .2), (0, 0, .1), DARK, RB, .05); box((2.35, 1.35, .62), (0, .04, .48), RED, RB, .07)
prism([(-.72, 0), (.62, 0), (.62, .95), (-.1, .95)], 2.25, (0, 0, .76), BRASS, RB, .06).rotation_euler = (0, 0, math.pi / 2)
box((2.25, .8, 1.15), (0, .28, 2.05), RED, RB, .12); box((1.95, .08, .9), (0, -.13, 2.05), CREAM, RB, .1)
FACE = Face(RB, 0, -.18, 2.12, 1.75)
box((2.45, .95, .16), (0, .28, 2.68), BRASS, RB, .05)
for x in (-1.15, 1.15): cyl(.1, 1.1, (x, -.12, 2.08), BRASS, RB)
KEYS = []
for r in range(2):
    for i in range(5):
        k = empty((-.8 + i * .4, -.55 + r * .29, 1.05 + r * .42), RB); KEYS.append(k)
        cyl(.145, .16, (0, 0, .02), (CREAM, COL[(i + r * 2) % 6])[(i + r) % 2], k, v=24, bevel=.04, rot=(.95, 0, 0))
# 引き出し
DRW = empty((0, 0, .48), RB); box((2.15, .1, .5), (0, -.68, 0), BRASS, DRW, .04); cyl(.1, .5, (0, -.78, 0), GOLD, DRW, rot=(0, math.pi / 2, 0))
box((2.05, 1.1, .06), (0, -.1, -.2), DARK, DRW, .01)
for x in (-1.02, 1.02): box((.06, 1.1, .4), (x, -.1, 0), DARK, DRW, .01)
for i in range(6):
    for j in range(3): cyl(.15, .07, (-.8 + i * .32, -.38 + (i % 2) * .2, -.1 + j * .08), GOLD, DRW, v=24)
# ベルとハンマー
BELL = empty((.0, .25, 2.78), RB); cyl(.12, .2, (0, 0, .06), DARK, BELL); ball(.46, (0, 0, .2), GOLD, BELL, (1, 1, .85), 32)
cyl(.52, .07, (0, 0, .2), GOLD, BELL, .03); ball(.1, (0, 0, .64), RED, BELL)
HAM = empty((.95, .25, 2.8), RB); cyl(.045, .62, (0, 0, .3), DARK, HAM); ball(.15, (0, 0, .62), RED, HAM)
RINGS = [torus(1, .045, HIDE, mat("FFF2A0", .4, emit=2.2), rot=(math.pi / 2, 0, 0)) for _ in range(5)]

# 昔の木のお金箱
BOXX = empty((X0, 0, Z0)); box((1.9, 1.1, .1), (0, 0, .05), DARK, BOXX)
for x in (-.92, .92): box((.1, 1.1, .6), (x, 0, .3), WOOD, BOXX)
for y in (-.52, .52): box((1.9, .1, .6), (0, y, .3), WOOD, BOXX)
for i in range(5):
    for j in range(5 - abs(i - 2)): cyl(.19, .09, (-.66 + i * .33, -.1 + (j % 2) * .07, .15 + j * .1), GOLD, BOXX, v=24)
BF = Face(BOXX, 0, -.6, .36, 1.1)
def coin():
    r = empty(); cyl(.24, .09, (0, 0, 0), GOLD, r, rot=(math.pi / 2, 0, 0)); cyl(.17, .1, (0, 0, 0), BRASS, r, rot=(math.pi / 2, 0, 0)); return r
COIN = [coin() for _ in range(4)]

CLK = Person("FFFFFF", "D9772B", apron="2F7BF6"); CLK.root.scale = (1.35,) * 3
BOS = Person("7A3FB0", "4A3A33", mustache=True, hat="2B2233")
BULB = empty(); ball(.34, (0, 0, 0), mat("FFE95A", .3, emit=1.6), BULB); cyl(.15, .2, (0, 0, -.36), mat("9AA3B2", .3, .8), BULB)
ZZZ = [text("Z", .55 + .15 * i, HIDE, WHITE) for i in range(3)]

area((-4, -8, 12), (0, 0, 3), 4, 1000, (1, .95, .86)); area((6, -8, 6), (0, 0, 3), 5, 480, (.85, .92, 1)); area((0, .5, 10), (WX, 4.5, 6), 3, 260, (1, .9, .7))

C0 = ((X0, 0, 3.05), (X0 + .5, -8.6, 4.5)); WIDE = ((0, 1, 4.15), (0, -13.6, 5.7)); LOW = ((.15, 0, 2.7), (.15, -11, 4.0)); KEYC = ((X0, 0, 2.95), (X0 - .9, -8.0, 5.0))
ZOOM = S[6] + D[6] * .52
MID = ((.1, .5, 3.95), (.1, -13, 5.3))
MOVES = [(S[1] - .35, .5, MID), (S[2] - .25, .4, LOW), (S[3] - .25, .5, KEYC), (S[4] + .05, .6, WIDE), (ZOOM, 1.0, C0)]
STEAL = [S[1] + D[1] * f for f in (.5, .68, .86)]
IDEA, DROP = S[2] + D[2] * .18, S[2] + D[2] * .62
OPEN = S[3] + D[3] * .42
HITS = [.08, S[4] - .12, S[5] + .5, S[6] + .15]         # チーン!
CATCH = HITS[2]; TURN = HITS[1] + .5
json.dump(dict(steal=STEAL, idea=IDEA, drop=DROP, open=OPEN, hits=HITS, turn=TURN, zoom=ZOOM), open(f"{W}/events.json", "w"))

def update(t):
    look(*cams(t, C0, MOVES))
    old = S[1] - .2 < t < DROP + .18                    # レジがまだ無い時代
    fall = 7 * (1 - cl((t - DROP) / .18)) if S[1] - .2 < t < DROP + .2 else 0
    REG.location = HIDE if S[1] - .2 < t < DROP else (X0, 0, Z0 + fall)
    sq = .25 * math.exp(-max(0, t - DROP - .18) * 7) * math.cos((t - DROP - .18) * 18) if DROP + .18 < t < S[3] else 0
    for h in HITS: sq += .07 * math.exp(-(t - h) * 6) * math.cos((t - h) * 20) if 0 <= t - h < 1 else 0
    REG.scale = (1 + sq * .6, 1 + sq * .6, 1 - sq); FACE.set(t, ph=1)
    BOXX.location = (X0, 0, Z0 + .0) if S[1] - .2 < t < DROP + .15 else HIDE; BF.set(t, t > STEAL[0], 2)
    # 引き出し：ハンマー：ベル
    d = back(t, HITS[0], .3) * (1 - ease(t, S[1] - .6, .25)) if t < S[1] else 0
    if t > S[3]: d = back(t, OPEN, .5) * (1 - ease(t, TURN + 1.1, .25))
    if t > CATCH - .2: d = back(t, CATCH - .05, .25) * (1 - ease(t, S[6] - .3, .2))
    if t > S[6]: d = back(t, HITS[3], .3) * (1 - ease(t, ZOOM + .4, .3))
    DRW.location.y = -.85 * d
    u = [h for h in HITS if h <= t]; q = t - u[-1] if u else 9; nx = [h for h in HITS if h > t]; r = nx[0] - t if nx else (END - t + HITS[0])
    wind = ease(t, OPEN, 1.0) * .55 if OPEN < t < HITS[1] else .35 * cl(1 - r / .3)
    HAM.rotation_euler = (0, .35 + wind if r > .07 else -.45, 0) if q > .1 else (0, -.5, 0)
    BELL.rotation_euler = (0, .2 * math.exp(-q * 4) * math.sin(q * 30), 0)
    for i, k in enumerate(KEYS): k.location.z = 1.05 + (i // 5) * .42 - .1 * math.sin(math.pi * cl((t - OPEN + .35 - (i % 5) * .05) / .2))
    # 音の輪
    for i, o in enumerate(RINGS):
        a = q - i * .16; a2 = a / 1.1
        if 0 < a2 < 1 and u:
            far = u[-1] in (HITS[1], HITS[2]); s = .5 + a2 * (2.6 if far else 1.7)
            p = mix((X0, .2, 4.5), (WX, 3.6, 6.8), a2 if far else 0); o.location = p; o.scale = (s, s, 1.2 * (1 - a2) + .1)
        else: o.location = HIDE
    # 店員
    wd_ = t > S[4] - .05 or S[1] - .2 < t < S[2] - .15
    CLK.root.location = (1.55 + 4 * ease(t, ZOOM, .7), .95, 1.0) if wd_ else HIDE
    jump = hop(t, CATCH + .05, .35, .55) + hop(t, HITS[3] + .4, .35, .3)
    lean = -.25 * max([math.sin(math.pi * cl((t - a + .3) / .7)) for a in STEAL]) if t < S[2] else 0
    CLK.bod.location.z = jump + .03 * math.sin(t * 5); CLK.bod.rotation_euler = (0, lean, lean * 1.6 + (.25 * math.sin(t * 9) if S[1] < t < STEAL[0] - .3 else 0))
    CLK.face.set(t, CATCH < t < S[5] + D[5] * .75, 3)
    up = ease(t, CATCH, .15) * (1 - ease(t, CATCH + 1.3, .4))
    for h, x in zip(CLK.hands, (-1, 1)): h.location = (x * (.53 + .1 * up), -.22, .72 + .75 * up)
    # お金
    for i, c in enumerate(COIN):
        c.location = HIDE; c.rotation_euler = (0, 0, t * 9 + i)
        if i < 3 and STEAL[i] - .35 < t < STEAL[i] + .25:
            k = cl((t - STEAL[i] + .35) / .6); c.location = Vector((X0, -.1, 2.2)).lerp(Vector((1.55, .15, 1.95)), k) + Vector((0, -.5 * math.sin(math.pi * k), 1.3 * math.sin(math.pi * k)))
        if i == 3 and CATCH - .45 < t < CATCH + 1.1:    # 抜こうとして、あわてて戻す
            k = ease(t, CATCH - .4, .4) * .6 * (1 - ease(t, CATCH + .5, .5)); c.location = Vector((X0, -1.0, 2.15)).lerp(Vector((1.4, .0, 2.3)), k) + Vector((0, -.2, 1.1 * k))
    # 店長
    if S[2] - .15 < t < S[3] - .05:                      # カウンターの前で考える
        BOS.root.location = (1.1, -1.9, .1); BOS.root.scale = (1.45,) * 3
        BOS.bod.location.z = hop(t, IDEA, .4, .4) + hop(t, DROP + .2, .4, .5); BOS.bod.rotation_euler = (0, .09 * math.sin(t * 4) * (t < IDEA), .25)
        BULB.location = (1.1, -1.9, 4.05 + .05 * math.sin(t * 8)); BULB.scale = (max(.01, back(t, IDEA, .25)),) * 3
        BOS.face.set(t, t < IDEA, 1)
        for h, x in zip(BOS.hands, (-1, 1)): h.location = (x * .45, -.45, .95 if x < 0 or t > IDEA else 1.15)
    else:
        BULB.location = HIDE; gone = 1 - ease(t, S[1] - .3, .4) * (1 - ease(t, ZOOM - .05, .35))   # 冒頭と最後は窓の下にかくれる
        BOS.root.location = (WX, 4.05, WZ - .25) if gone < 1 else HIDE; BOS.root.scale = (max(.01, 1.2 * (1 - gone)),) * 3
        e = back(t, TURN, .35) if t > S[4] - .5 else 0
        BOS.bod.rotation_euler = (0, 0, math.pi * (1 - e)); BOS.face.set(t, False, 1)
        BOS.bod.location.z = hop(t, TURN, .4, .3) + hop(t, CATCH + .35, .35, .25) + hop(t, HITS[3] + .4, .35, .25) + .03 * math.sin(t * 3)
        wv = ease(t, TURN + .2, .2) * (1 - ease(t, S[5], .3)) + ease(t, S[6] + .3, .2)
        for h, x in zip(BOS.hands, (-1, 1)): h.location = (x * .6, -.3, .72 + (.75 + .1 * math.sin(t * 14)) * wv * (x > 0))
    for i, z in enumerate(ZZZ):
        k = (t * .6 + i / 3) % 1; on = (S[1] - .2 < t < S[2] - .15) or (S[4] - .1 < t < TURN)
        z.location = (WX + .8 + k * .7, 3.3, WZ + 1.3 + k * 1.3) if on else HIDE; z.scale = (.4 + .6 * k,) * 3

run(update, dict(bell=(X0, .2, 4.9), drawer=(X0, -1.5, 2.0), boss=(WX, 4, 8.3), pocket=(1.6, .2, 2.4), clerk=(1.55, .9, 4.0), win=(WX, 4, 9)))
