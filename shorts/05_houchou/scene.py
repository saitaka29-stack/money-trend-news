"""クビになった包丁。店の厨房と、その真下の工場を縦につないで見せる"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../common"))
from kit import *

STEEL, WOOD, NAVY = mat("DCE6EE", .22, .35, coat=.6), mat("9A5B32", .5, coat=.3), mat("22304F", .5)
CREAM, RED, GRN, BLUE = mat("FFF3DC", .6), mat("E8453C", .4, coat=.3), mat("3FAE5A", .45), mat("4D8DF6", .4, coat=.3)
GREY, ORG, YEL = mat("9AA7B8", .4), mat("FF8A1F", .4, coat=.3), mat("FFC933", .45, coat=.3)
SK, SKY = mat("FFCF9E", .5), mat("8FE3FF", .5, emit=.35)
box((90, .2, 60), (-8, 9, 0), mat("4CC3B5", .9), bevel=0)

# ---------- 店の外（冒頭と最後） ----------
EX = -22
X = empty((EX, 0, 0)); box((14, 14, .4), (0, 1, -.2), mat("F4D9A8", .8), X, 0)
box((7, .5, 7.2), (0, 3, 3.6), CREAM, X, .1); box((1.9, .2, 3.1), (0, 2.72, 1.55), WOOD, X, .08); ball(.1, (.68, 2.56, 1.5), YEL, X)
box((1.2, .06, .95), (0, 2.6, 2.3), SKY, X, .05)
for q in (-1, 1): box((1.5, .15, 1.7), (q * 2.15, 2.7, 1.95), SKY, X, .08); box((1.7, .5, .3), (q * 2.15, 2.6, .85), WOOD, X, .05); [ball(.2, (q * 2.15 + i * .36 - .54, 2.5, 1.1), GRN, X, seg=12) for i in range(4)]
for i in range(9): box((.72, 1.2, .14), (-2.88 + i * .72, 2.35, 3.75), RED if i % 2 == 0 else WHITE, X, .03).rotation_euler = (.42, 0, 0)
box((4.4, .25, .95), (0, 2.65, 5.1), RED, X, .1); text("レストラン", .6, (0, 2.5, 5.1), WHITE, X)

def knife():
    r = empty(); b = empty((0, 0, 0), r)
    prism([(-.62, .95), (.56, .95), (.62, 2.7), (.42, 3.35), (.02, 3.75), (-.62, 3.95)], .16, (0, 0, 0), STEEL, b, .05)
    box((.62, .3, .95), (-.12, 0, .55), WOOD, b, .1); [ball(.06, (-.12, -.15, z), YEL, b, seg=10) for z in (.35, .72)]
    f = Face(b, 0, -.1, 2.3, 1.55); feet = [ball(.17, (-.12 + q * .2, -.05, .1), NAVY, r, (1.2, 1.4, .7)) for q in (-1, 1)]
    return r, b, f, feet
KN, KB, KF, KFT = knife()
BND = empty((0, 0, 0), KB); line([(.55, -.22, 1.35), (1.5, .1, 2.75)], .05, WOOD, BND); ball(.42, (1.5, .1, 2.6), mat("6C4BD1", .6), BND, (1, .9, .9))
for q in (-1, 1): ball(.15, (1.5 + q * .16, .1, 3.03), mat("6C4BD1", .6), BND, (1.2, .6, .8), 12)
[ball(.06, (1.5 + x, -.27, 2.6 + z), WHITE, BND, seg=8) for x, z in ((-.2, .1), (.1, .18), (.18, -.1), (-.06, -.14))]
TEAR = [ball(.09, HIDE, SKY, None, (1, 1, 1.4), 12) for _ in range(4)]

# ---------- 店の中（断面） ----------
box((7.6, 4.4, .3), (0, 0, -.15), mat("FFE1B3", .7), bevel=.06); box((7.6, .25, 5.0), (0, 2.2, 2.5), mat("FFD9A0", .7), bevel=.05)
box((7.7, .3, .25), (0, 2.2, 5.05), RED, bevel=.05)
KIT = empty((-3.7, 0, 0))                                   # 左端を基準に横へ縮む厨房
box((4.6, 4.2, .05), (2.3, 0, .03), mat("BFE4EE", .5), KIT, 0); box((4.6, .06, 4.6), (2.3, 2.04, 2.5), mat("A9D8E6", .6), KIT, 0)
box((3.9, .95, 1.15), (2.2, -.55, .6), mat("3E7FA6", .4, coat=.3), KIT, .06); box((4.0, 1.05, .12), (2.2, -.55, 1.22), WHITE, KIT, .04)
box((2.9, .08, 1.5), (2.2, 1.95, 3.5), WOOD, KIT, .06)
for i in range(4):                                          # 空っぽの包丁置き場（白い線だけ）
    x = 1.15 + i * .7; line([(x - .14, 1.89, 2.9), (x - .14, 1.89, 3.15), (x - .2, 1.89, 3.15), (x - .2, 1.89, 4.08), (x + .02, 1.89, 3.98), (x + .18, 1.89, 3.72), (x + .16, 1.89, 3.15), (x + .06, 1.89, 3.15), (x + .06, 1.89, 2.9), (x - .14, 1.89, 2.9)], .022, WHITE, KIT)
WALL = empty(); box((.2, 4.2, 3.4), (0, 0, 1.7), mat("F4EBDD", .6), WALL, .05); box((.24, 4.24, .2), (0, 0, 3.4), BLUE, WALL, .04)

def person(col, hair=None, chef=False):
    r = empty(); b = empty((0, 0, 0), r); ball(.46, (0, 0, .75), WHITE if chef else mat(col, .5), b, (1, .85, 1.25), 24); ball(.46, (0, 0, 1.75), SK, b, seg=28)
    if chef:
        cyl(.36, .42, (0, .03, 2.25), WHITE, b, .05); [ball(.25, (.2 * math.cos(a), .03 + .2 * math.sin(a), 2.52), WHITE, b, seg=14) for a in (0, 1.57, 3.14, 4.71)]
        ball(.12, (0, -.38, 1.24), RED, b, (1.7, .7, .8), 12)
    else: ball(.49, (0, .08, 1.86), mat(hair, .6), b, (1, .96, .9), 24)
    return r, b, Face(b, 0, -.42, 1.72, 1.05)
CHEF = person("FFFFFF", chef=True)
def plate():
    r = empty(); cyl(.42, .06, (0, 0, .03), WHITE, r, .02); [ball(.17, (.17 * math.cos(a), .13 * math.sin(a), .13), GRN, r, (1, 1, .7), 12) for a in (0, 1.3, 2.6, 3.9, 5.2)]
    [ball(.1, (x, y, .25), RED, r, seg=12) for x, y in ((-.12, -.1), (.13, .02), (0, .13))]; return r
SAL = [plate() for _ in range(3)]
SEAT = [(1.75, -1.1), (2.95, .5), (.55, .5), (-.55, -1.1), (.6, -1.25), (1.75, .75)]
CUS = []
for i, (c, h) in enumerate((("3A86FF", "5B3A29"), ("FF5A5F", "2B2B35"), ("2EC4B6", "8A5A2B"), ("8338EC", "3A2A20"), ("FFB400", "5B3A29"), ("FF8FAB", "2B2B35"))):
    g = empty(); r, b, f = person(c, h); r.parent = g; r.location = (0, .35, .12); r.scale = (.82,) * 3
    cyl(.5, .08, (0, -.35, .82), WOOD, g, .03); cyl(.08, .8, (0, -.35, .4), NAVY, g); p = plate(); p.parent = g; p.location = (0, -.4, .86); p.scale = (.75,) * 3; CUS.append((g, b, f))
TAGP = empty(); prism([(-.95, -.55), (.7, -.55), (1.15, 0), (.7, .55), (-.95, .55)], .16, (0, 0, 0), YEL, TAGP, .08); ball(.1, (.78, -.06, 0), NAVY, TAGP, seg=12); PF = Face(TAGP, -.12, -.13, .06, 1.5)

# ---------- 地下の工場 ----------
FZ = -8.6
box((7.6, 4.4, .3), (0, 0, FZ - .15), mat("AFC0D6", .7), bevel=.06); box((7.6, .25, 5.4), (0, 2.2, FZ + 2.7), mat("5E7BA8", .6), bevel=.05); box((7.7, .3, .25), (0, 2.2, FZ + 5.45), YEL, bevel=.05)
for i in range(3): box((1.4, .06, .9), (-2.4 + i * 2.4, 2.04, FZ + 4.3), SKY, bevel=.05)
box((7.4, 1.3, .3), (0, -.7, FZ + 1.0), NAVY, bevel=.12); [box((.2, .9, .9), (x, -.7, FZ + .45), GREY) for x in (-3.2, -1.2, 1.2, 3.2)]
RIB = [box((.09, 1.24, .04), (0, 0, 0), GREY, bevel=0) for _ in range(12)]
MC = empty((0, -.55, FZ + 1.1)); box((2.7, 1.9, 2.3), (0, 0, 1.25), BLUE, MC, .18); box((2.72, 1.92, .25), (0, 0, .35), YEL, MC, .05); MF = Face(MC, 0, -1.0, 1.5, 2.0)
box((1.5, 1.1, .25), (0, 0, 2.5), GREY, MC, .06); LMP = ball(.2, (.75, -.2, 2.75), RED, MC); [cyl(.16, .7, (-.7 + i * .35, .3, 2.75), GREY, MC) for i in range(2)]
# 店へ上がる管
PX, PY = 3.05, -.7
box((1.0, 1.1, .2), (PX, PY, FZ + 1.3), YEL, bevel=.05)
for z in range(6): cyl(.6, .1, (PX, PY + .75, FZ + 1.6 + z * 1.25), YEL, bevel=.03)
for q in (-1, 1): cyl(.06, 6.9, (PX + q * .55, PY + .45, FZ + 4.75), WHITE)
text("工場", .72, (-2.45, 2.0, FZ + 3.2), WHITE)

def carrot():
    r = empty(); b = ball(.36, (0, 0, .62), ORG, r, (1, .9, 1.7), 24); [ball(.13, (x, 0, 1.3), GRN, r, (.7, .7, 2), 12) for x in (-.13, 0, .13)]; return r, Face(r, 0, -.32, .72, .95)
def tomato():
    r = empty(); ball(.5, (0, 0, .48), RED, r, (1, .95, .9), 28); [ball(.13, (.16 * math.cos(a), .16 * math.sin(a), .93), GRN, r, (1.2, 1.2, .5), 10) for a in range(0, 6, 2)]; return r, Face(r, 0, -.46, .48, 1.0)
def cabbage():
    r = empty(); ball(.55, (0, 0, .52), mat("8FD14F", .5), r, (1, .95, .95), 28); [ball(.42, (q * .27, .1, .42), mat("5DB23A", .5), r, (.9, 1, 1), 20) for q in (-1, 1)]; return r, Face(r, 0, -.51, .55, 1.05)
VEG = [k() for k in (carrot, tomato, cabbage)]; RAW = [k() for k in (carrot, tomato, cabbage) * 3]
def pack():
    r = empty(); box((.95, .7, .3), (0, 0, .15), WHITE, r, .06)
    for i in range(8): ball(.13, (-.32 + (i % 4) * .21, -.15 + (i // 4) * .28, .33), (ORG, GRN, RED, GRN)[(i * 3) % 4], r, (1, 1, .8), 10)
    return r
BRD = empty(); box((1.5, .8, .5), (0, 0, .25), WOOD, BRD, .06); [box((.16, .3, .3), (-.45 + i * .22, 0, .65), ORG, BRD, .06) for i in range(5)]
PK = [pack() for _ in range(9)]

area((-5, -10, 11), (0, 0, 2), 5, 950, (1, .96, .9)); area((6, -11, 1), (0, 0, -3), 6, 520, (.9, .95, 1)); area((-4, -10, -3), (0, 0, FZ + 2), 5, 900, (1, .96, .9))
area((EX - 4, -8, 11), (EX, 0, 2), 4, 1100, (1, .95, .86)); area((EX + 6, -9, 6), (EX, 0, 2), 5, 480, (.86, .93, 1))

C0 = ((EX + .3, 0, 2.55), (EX + .3, -9.4, 3.3)); K = ((-1.35, 0, 2.05), (-1.35, -10.6, 4.4)); F = ((.1, 0, FZ + 2.4), (.1, -15.2, FZ + 5.2)); TALL = ((.1, 0, -1.7), (.1, -21.5, .9)); ST = ((0, 0, 1.6), (0, -15.6, 6.4))
KIN = S[1] + .05; DIVE = S[2] + 1.95; HOME = S[6] + 1.95
MOVES = [(KIN, .55, K), (DIVE, .8, F), (S[3] + 1.35, .7, TALL), (S[4] - .1, .8, ST), (HOME, .55, C0)]
SHR = S[4] + .75; POPS = [S[4] + 2.0 + i * .28 for i in range(4)]; TG = S[5] + 2.35; CH = S[6] + .05; GONE = S[6] + 1.0; DISH = [S[3] + 2.0, S[3] + 2.45, S[3] + 2.9]
json.dump(dict(kin=KIN, dive=DIVE, home=HOME, shr=SHR, pops=POPS, tag=TG, chop=CH, gone=GONE, dish=DISH), open(f"{W}/events.json", "w"))
FLOW, SPC = 1.9, 2.1                                         # ベルトの速さ・間隔

def update(t):
    look(*cams(t, C0, MOVES))
    # 包丁：外でしょんぼり / 厨房をのぞく / 最後に早切り→出番なし
    tt = t if t < 15 else t - END; out = t < KIN + .4 or t > HOME + .15
    for b in BND.children: b.hide_render = not out
    step = 0; jit = 0
    if out:
        KN.location = (EX - .1, 0, 0); KN.scale = (1.0,) * 3; jolt = hop(t, S[0] + .95, .35, .45); KB.location = (0, 0, .05 * abs(math.sin(math.pi * tt / .6)) + jolt)
        KB.rotation_euler = (.1 + .05 * math.sin(math.pi * tt / .6), 0, .16 * math.sin(math.pi * tt / 1.2)); KF.set(t, True)
    elif S[1] < t < DIVE + .7:                                # 棚の前で仲間を探す
        g = ease(t, KIN + .55, .5); KN.location = (-3.0 + 3.15 * ease(t, S[1] + 2.2, 1.4), -1.75, 5.5 * (1 - g)); KN.scale = (.62,) * 3; w = 1 if S[1] + 2.2 < t < S[1] + 3.5 else 0
        KB.location = (0, 0, abs(math.sin(t * 11)) * .15 * w + hop(t, S[1] + 3.75, .35, .4)); KB.rotation_euler = (0, 0, .45 * math.sin(t * 3.2)); step = w; KF.set(t, t > S[1] + 2.9)
    elif t > S[6] - .1:
        g = back(t, S[6] - .1, .3); KN.location = (-.75, -1.95, 0); KN.scale = (.72 * max(.01, g),) * 3; c = CH < t < GONE; jit = abs(math.sin(t * 34)) if c else 0
        KB.location = (0, 0, .45 * jit); KB.rotation_euler = (0, .35 * jit, 0); KF.set(t, t > GONE)
    else: KN.location = HIDE
    g = back(t, S[6] - .1, .3) * (1 - ease(t, GONE, .25)); BRD.location = (.45, -1.95, .9 * ease(t, GONE, .25)) if S[6] - .1 < t < GONE + .25 else HIDE; BRD.scale = (max(.01, g),) * 3
    for i, o in enumerate(KFT): o.location.z = .1 + .16 * max(0, math.sin(t * 11 + i * math.pi)) * step
    for i, o in enumerate(TEAR):
        u = (tt / 1.2 + i * .5) % 1; q = -1 if i % 2 else 1
        o.location = (EX - .1 + q * (.42 + .12 * u), -.2, 2.15 - 1.5 * u * u) if out and i < 2 else HIDE
    # 店内
    s = ease(t, SHR, .7); KIT.scale = (1 - .56 * s, 1, 1); dv = -3.7 + 4.6 * (1 - .56 * s) + .1; WALL.location = (dv, 0, 0)
    CHEF[0].location = (-3.7 + (2.6 - 1.3 * s), .65, .05); CHEF[1].location.z = max(hop(t, a, .35, .3) for a in DISH + [S[1] + 1.2, S[5] + .2, S[5] + .6]); CHEF[1].rotation_euler = (0, .05 * math.sin(t * 5), 0); CHEF[2].set(t, S[2] < t < DIVE, 1)
    for i, p in enumerate(SAL):
        k = back(t, DISH[i], .3); p.location = (-3.15 + (i * .95) * (1 - .56 * s), -.75, 1.29) if t > DISH[i] else HIDE; p.scale = (max(.01, k) * (1 - .3 * s),) * 3
    for i, (g, b, f) in enumerate(CUS):
        k = 1 if i < 2 else back(t, POPS[i - 2], .35) if t > POPS[i - 2] else 0
        if i == 3: loc = (-.75, .75, 0)
        else: loc = (*SEAT[i], 0)
        g.location = loc if k > 0 else HIDE; g.scale = (max(.01, k),) * 3
        b.location.z = max(hop(t, S[5] + .95 + i * .09, .35, .35), hop(t, S[5] + 1.4 + i * .09, .35, .3), hop(t, TG + .9 + i * .08, .35, .35)); f.set(t, False, i)
    dn = keyed(t, [(TG, (8.2,)), (TG + .45, (5.9,)), (TG + .85, (5.9,)), (TG + 1.3, (4.15,))])[0]
    TAGP.location = (.2, -1.6, dn + .06 * math.sin(t * 5)) if TG - .05 < t < HOME + .6 else HIDE; TAGP.scale = (1.15,) * 3; TAGP.rotation_euler = (0, .06 * math.sin(t * 4), 0); PF.set(t, False, 3)
    # 切られ待ちの野菜
    for i, (r, f) in enumerate(VEG):
        a = S[2] - .35 + i * .15; k = back(t, a, .35); r.location = (-3.1 + i * 1.1, -.75, 1.28 + hop(t, S[2] + .6 + i * .2, .35, .3) + hop(t, S[2] + 1.3 + i * .15, .35, .3)) if a < t < DIVE + .8 else HIDE; r.scale = (.85 * max(.01, k),) * 3; f.set(t, True, i)
    # 工場
    a0 = DIVE - 6.5; on = DIVE - .2 < t < S[4] + .8
    for i, o in enumerate(RIB): o.location = (-3.6 + (t * FLOW + i * .62) % 7.3, -.7, FZ + 1.17)
    MC.scale = (1 + .025 * math.sin(t * 22) * on, 1, 1 - .035 * math.sin(t * 22) * on); MF.set(t, False, 2); LMP.scale = (1 + .3 * (math.sin(t * 12) > 0),) * 3
    for i, (r, f) in enumerate(RAW):
        x = -3.9 + (t - a0) * FLOW - i * SPC; r.location = (x, -.75, FZ + 1.18 + .04 * abs(math.sin(t * 9 + i))) if on and -3.9 < x < -.6 else HIDE; r.scale = (.95,) * 3; f.set(t, False, i)
    for i, r in enumerate(PK):
        d = (t - a0) * FLOW - (i + .5) * SPC - 4.4
        x = min(.5 + d, PX); z = FZ + 1.18 + max(0, d - (PX - .5)) * 2.6; r.location = (x, -.75, z) if on and d > 0 and z < -.6 else HIDE

run(update, dict(rack=(-1.4, 1.9, 4.5), fac=(0, -1.5, FZ + 4.4), kit=(-2.6, 0, 3.6), hall=(1.6, 0, 3.6), knife=(-.5, -1.9, 3), store=(0, 0, 5.4), tag=(.2, -1.6, 5.4)))
