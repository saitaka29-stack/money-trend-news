"""無料ティッシュ。駅前で配る → 袋の裏の広告 → チラシは捨てられ、ティッシュは持ち歩かれる"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../common"))
from kit import *

SHW, GREY, DARK = mat("FFFFFF", .5), mat("AEB9C6", .6), mat("3B4354", .6)
XD, XT = 40, -40                       # 袋の裏を見せる台・背景が流れる道
# ---------- 駅前 ----------
box((36, 30, .4), (0, -5, -.2), mat("CBD5DE", .8), bevel=0)
for i in range(-8, 9): box((.05, 30, .02), (i * 1.5, -5, .003), mat("B4C0CC", .8), bevel=0)
for j in range(-6, 4): box((36, .05, .02), (0, j * 1.5, .001), mat("B4C0CC", .8), bevel=0)
for i in range(60): cyl(.07, .05, (-9 + i * .31, 1.55, .03), mat("FFD23F", .6), v=10, bevel=0)
box((36, .5, .06), (0, 1.55, .0), mat("F2BE22", .6), bevel=0)
box((36, .3, 20), (0, 9, 8), mat("8ED0F5", .9, emit=.15), bevel=0)
box((9, 1.5, 5.4), (0, 5.2, 2.7), mat("F6EBDD", .8), bevel=.06); box((9.4, 1.9, .3), (0, 5.1, 5.4), mat("2F9E6E", .5))
box((4.2, .3, 1.15), (0, 4.35, 4.55), mat("2F9E6E", .5), bevel=.08); text("駅 STATION", .62, (0, 4.17, 4.55), WHITE)
for x in (-3.2, 0, 3.2): box((2.2, .1, 2.8), (x, 4.42, 1.5), mat("5E88A8", .25, coat=.5), bevel=.02); box((.08, .12, 2.8), (x, 4.4, 1.5), SHW, bevel=0)
for x, h, c in ((-7.5, 7.5, "F7A072"), (7.6, 8.5, "9FA8DA"), (-10.5, 5.5, "B5E2C4"), (10.8, 6, "FFD6A5")):
    box((3, 1.5, h), (x, 6.2, h / 2), mat(c, .8), bevel=.05)
    for a in range(3):
        for b in range(int(h / 1.3) - 1): box((.5, .1, .6), (x - .9 + a * .9, 5.42, 1.2 + b * 1.25), mat("FFF3B8", .4, emit=.3), bevel=.02)

# ---------- ティッシュ ----------
class Pack:
    """前=顔とティッシュの口、裏=広告"""
    def __init__(s):
        s.o = empty(); m = mat("FF6FA3", .3, coat=.7); w = mat("FFFFFF", .7)
        box((1.5, .42, 1.0), (0, 0, .5), m, s.o, .13); box((1.3, .43, .5), (0, -.005, .42), mat("FFF3F7", .4, coat=.5), s.o, .06)
        for q in (-1, 1): box((.1, .3, .92), (q * .78, 0, .5), mat("FFB3CF", .3, coat=.7), s.o, .03)
        s.t = empty((0, 0, .95), s.o)
        for x, r, h in ((-.2, .25, .42), (.12, -.2, .5), (.32, -.5, .34)): prism([(-.26, 0), (.26, 0), (.2, h), (.02, h * .75), (-.16, h * 1.05)], .06, (x, 0, 0), w, s.t, .02).rotation_euler = (.1 * x, r * .5, .3 * r)
        s.f = Face(s.o, 0, -.23, .46, 1.15)
        s.ad = empty((0, .215, .5), s.o); s.ad.rotation_euler = (0, 0, math.pi)
        box((1.34, .05, .82), (0, 0, 0), mat("FFE14A", .5), s.ad, .04); text("AD", .5, (0, -.04, .13), mat("E63B2E", .5), s.ad); text("広告", .25, (0, -.04, -.24), EYE, s.ad)
    def hide(s): s.o.location = HIDE
    def pose(s, t, x, y, z, rz=0, k=1, sad=False, tilt=0, pull=0):
        s.o.location = (x, y, z); s.o.rotation_euler = (0, tilt, rz); s.o.scale = (k, k, k); s.f.set(t, sad, 2); s.t.scale = (1, 1, 1 + pull)
P, Q1, Q2 = Pack(), Pack(), Pack()

# ---------- チラシ・ゴミ箱 ----------
def flyer(c):
    e = empty(); box((.95, .03, 1.25), (0, 0, 0), SHW, e, .01); box((.8, .035, .4), (0, -.003, .33), mat(c, .5), e, .01); text("SALE", .27, (0, -.035, .33), WHITE, e)
    for i in range(3): box((.7 - .15 * (i == 2), .035, .07), (0, -.003, -.02 - i * .17), GREY, e, .005)
    return e, Face(e, 0, -.05, -.32, .8)
FLY = [flyer(c) for c in ("3A86FF", "FF7F11", "2FB36B", "8338EC", "E63B2E")]
def crumple():
    o = ball(.24, (0, 0, 0), SHW, seg=14); r = random.Random(len(bpy.data.objects))
    for v in o.data.vertices: v.co *= r.uniform(.78, 1.12)
    for p in o.data.polygons: p.use_smooth = False
    return o
CR = [crumple() for _ in range(5)]
BIN = empty(); lathe([(0, .02), (.52, .02), (.68, 1.2), (.74, 1.2), (.74, 1.3), (.64, 1.3), (.5, .3), (0, .3)], mat("5C7C99", .45, coat=.3), BIN); BF = Face(BIN, 0, -.66, .72, 1.1)
PILE = empty((0, 0, 0), BIN)
for i in range(9):
    o = crumple(); o.parent = PILE; o.location = (.36 * math.cos(i * 2.4) * (i > 0), .36 * math.sin(i * 2.4) * (i > 0), 1.22 + .1 * (i % 2) + .18 * (i == 0))

# ---------- 人 ----------
G = Person("FF6FA3", "3A2A22"); V = [Person("4D6FB3", "2A2024", 1), Person("2EC4B6", "7A4326", 2), Person("F4B23A", "3A2A22", 3)]
cyl(.52, .2, (0, .05, 1.85), mat("FF6FA3", .5), G.b, .06); box((.6, .45, .05), (0, -.45, 1.79), mat("D94F83", .5), G.b, .02)
box((.8, .1, .55), (0, -.38, .62), SHW, G.b, .05); text("FREE", .26, (0, -.46, .64), mat("FF6FA3", .5), G.b)
ball(.22, (0, .3, 1.95), mat("7A4326", .6), V[1].b)
box((.22, .06, .5), (0, -.44, .75), mat("E63B2E", .5), V[0].b, .02)
BAG = empty((.56, .02, .32), V[1].b); box((.3, .7, .55), (0, 0, .27), mat("A8693D", .5), BAG, .06); line([(0, -.25, .5), (-.12, -.2, 1.0), (-.12, .2, 1.0), (0, .25, .5)], .035, mat("7A4A2B", .5), BAG)
NOSE = ball(.085, (0, -.5, 1.38), mat("FF4D4D", .4, emit=.2), V[1].b)
TIS = empty((0, -.68, 1.16), V[1].b); [ball(.2, (x, 0, z), mat("FFFFFF", .8), TIS, (1, .45, .9), 14) for x, z in ((-.14, 0), (.14, .02), (0, -.12))]

# ---------- 袋を回して見せる台 ----------
box((30, 20, .4), (XD, 0, -.2), mat("8FD8D2", .8), bevel=0); box((30, .3, 20), (XD, 5, 8), mat("8FD8D2", .9), bevel=0)
cyl(1.5, .3, (XD, 0, .15), SHW, bevel=.08, v=64)
for i in range(16): prism([(-.1, 1.2), (.1, 1.2), (.75, 9), (-.75, 9)], .02, (XD, 4.7, 2.2), mat("A9E5E0", .9), bevel=0).rotation_euler = (0, i * math.pi / 8, 0)

# ---------- 背景が流れる道（家 → 電車 → 会社） ----------
box((60, 14, .4), (XT, -3, -.2), mat("E9D6B8", .7), bevel=0)
BG = []
for i, c in enumerate(("FFCFA8", "BFE0F7", "D5CCF2")):
    e = empty((0, 2.2, 0)); BG.append(e); box((7.0, .3, 12), (0, .3, 4), mat(c, .9), e, 0); box((.25, .5, 12), (3.5, 0, 4), SHW, e)
    if i == 0:
        box((1.9, .1, 1.5), (-1.6, .1, 3.3), SHW, e, .04); box((1.65, .12, 1.25), (-1.6, .08, 3.3), mat("8ED0F5", .4, emit=.3), e, .02); box((2.4, .8, .7), (1.5, -.3, .5), mat("FF8A65", .7), e, .15); box((2.4, .3, 1.3), (1.5, 0, .9), mat("FF8A65", .7), e, .15)
    elif i == 1:
        for x in (-2, 0, 2): box((1.6, .1, 1.7), (x, .1, 3.0), DARK, e, .1); box((1.4, .12, 1.5), (x, .08, 3.0), mat("8ED0F5", .4, emit=.4), e, .1)
        box((6.6, .7, .3), (0, -.2, .75), mat("3A86FF", .7), e, .1); box((6.6, .2, .9), (0, .05, 1.3), mat("3A86FF", .7), e, .1); line([(-3.3, -.4, 4.6), (3.3, -.4, 4.6)], .04, GREY, e)
        for k in range(6): line([(-2.75 + k * 1.1 + .16 * math.sin(a / 12 * 6.28), -.4, 4.1 + .16 * math.cos(a / 12 * 6.28)) for a in range(13)], .035, SHW, e); line([(-2.75 + k * 1.1, -.4, 4.26), (-2.75 + k * 1.1, -.4, 4.6)], .025, GREY, e)
    else:
        box((2.8, .8, .12), (1.3, -.3, 1.2), mat("C98B52", .6), e, .02); [box((.12, .7, 1.2), (x, -.3, .6), mat("C98B52", .6), e, .02) for x in (0, 2.6)]
        box((1.2, .08, .8), (1.3, -.2, 1.85), DARK, e, .05); box((1.05, .09, .65), (1.3, -.21, 1.85), mat("9BE7FF", .4, emit=.5), e, .03); box((1.8, .1, 1.3), (-1.7, .1, 3.2), SHW, e, .04)
        for k in range(4): box((.22, .12, .25 + k * .2), (-2.3 + k * .4, .06, 2.75 + k * .1), mat(("FF5A5F", "FFB400", "2EC4B6", "3A86FF")[k], .5), e, .01)

RIG = empty()
for a in (((-4, -6, 9), (0, 0, 1), 4, 900, (1, .95, .87)), ((6, -5, 7), (0, 0, 1), 5, 420, (.88, .94, 1))): area(*a); sc.collection.objects[-1].parent = RIG

# ---------- 時間割 ----------
CUT = [0] + [S[i] - .15 for i in range(1, 7)]
FREE = S[1] + D[1] * .05; FLIP = S[2] + D[2] * .26; SHOWN = S[2] + D[2] * .58
TOSS = [S[3] + .15 + .36 * i for i in range(5)]; TR = [CUT[4], S[4] + D[4] * .36, S[4] + D[4] * .68]
SNZ = S[5] + .12; ADS = [S[5] + D[5] * k for k in (.40, .58, .76)]; LAST = S[6] + D[6] * .50
json.dump(dict(free=FREE, flip=FLIP, shown=SHOWN, toss=TOSS, tr=TR, snz=SNZ, ads=ADS, last=LAST), open(f"{W}/events.json", "w"))
HOOK = ((0, .2, .95), (0, -8.0, 2.7))
def camera(t):
    if t < CUT[1]: return cams(t, HOOK, [(1.4, .8, ((0, .3, .95), (0, -7.2, 2.6)))])
    if t < CUT[2]: return ((0, .5, .75), (0, -9.6, 3.3))
    if t < CUT[3]: return cams(t, ((XD, 0, .75), (XD, -6.6, 2.3)), [(FLIP, 1.0, ((XD, 0, .8), (XD, -5.0, 1.9)))])
    if t < CUT[4]: return ((0, .2, .75), (0, -8.6, 3.2))
    if t < CUT[5]: return ((XT, .2, 1.05), (XT, -8.8, 2.5))
    if t < CUT[6]: return ((XT + .08, 0, .95), (XT + .08, -8.0, 2.4))
    if t < LAST: return ((0, .2, .75), (0, -8.8, 3.1))
    return cams(t, ((0, .2, .75), (0, -8.8, 3.1)), [(LAST + .1, .9, HOOK)])

def update(t):
    look(*camera(t)); sq = .05 * abs(math.sin((t if t < END / 2 else t - END) * math.pi / .5))
    for o in [G, P, Q1, Q2] + V: o.hide()
    for o, _ in FLY: o.location = HIDE
    for o in CR + BG + [BIN]: o.location = HIDE
    PILE.location = NOSE.location = TIS.location = BAG.location = (0, 0, -60)
    RIG.location = (XD if CUT[2] <= t < CUT[3] else XT if CUT[4] <= t < CUT[6] else 0, 0, 0)
    if t < CUT[1] or t >= LAST:
        tt = t if t < CUT[1] else t - END
        G.pose(tt, 0, .55, .08 * math.sin(tt * 3), 0, "hold", z=sq, k=1.35); P.pose(tt, .0, -.5, .34 + sq * 1.4 + hop(t, LAST + .15, .45, .25), .12 * math.sin(tt * 3), .8)
        V[0].pose(tt, -2.0 + .9 * tt, 2.6, 1.1, 1); V[2].pose(tt, 2.1 - .8 * tt, 3.0, -1.1, 1)
    elif t < CUT[2]:
        G.pose(t, 0, .5, 0, 0, "give" if t < FREE + 1.1 else "up", z=hop(t, FREE + .25, .4, .2) + hop(t, FREE + .65, .4, .2))
        for q, p, v in ((-1, Q1, V[0]), (1, Q2, V[1])):
            a = FREE + .3 + (q > 0) * .4; e = ease(t, a, .45); v.pose(t, q * 1.45, .1, -q * (.8 - .45 * e), 0, "hold" if e > .6 else "down", z=hop(t, a + .5, .4, .25))
            p.pose(t, q * (.25 + 1.1 * e), -.25 - .3 * e, .85 - .3 * e + .9 * math.sin(math.pi * e) + hop(t, a + .5, .4, .25), 0, .45, tilt=2 * math.pi * e * q) if t > a - .3 else None
        BAG.location = (.56, .02, .32)
    elif t < CUT[3]:
        r = math.pi * back(t, FLIP, .55) if t > FLIP else .1 * math.sin(t * 4); P.pose(t, XD, 0, .3 + sq + hop(t, FLIP, .5, .45) + hop(t, SHOWN, .4, .25), r + (.09 * math.sin(t * 4) if t > FLIP + .6 else 0), 1.35)
    elif t < CUT[4]:
        BIN.location = (.95, 0, 0); BF.set(t, sad=False, ph=1); jig = sum(hop(t, a + .55, .25, .12) for a in TOSS); BIN.scale = (1.15 + jig * .4, 1.15 + jig * .4, 1.15 - jig * .5); PILE.location = (0, 0, -.45 + .45 * ease(t, TOSS[1], 1.6))
        V[0].pose(t, -1.35, .5, .7, 0, "give", z=.03 * abs(math.sin(t * 8)))
        for i, (o, f) in enumerate(FLY):
            a = TOSS[i]; f.set(t, True, i); e = ease(t, a - .3, .25)
            if a - .3 < t < a + .12: o.location = (-.65, -.45, 1.3 + .8 * (1 - e)); o.scale = (.9 * e + .05,) * 3; o.rotation_euler = (0, .1 * math.sin(t * 20), .15)
            u = (t - a - .1) / .45
            if 0 < u < 1: CR[i].location = (-.65 + 1.6 * u, -.45 + .4 * u, 1.3 + 1.3 * math.sin(math.pi * u) + .1 * u); CR[i].rotation_euler = (t * 9, t * 7, 0)
    elif t < CUT[5]:
        i = sum(t >= a for a in TR) - 1; u = t - TR[i]
        for k, e in enumerate(BG): 
            s = sum(ease(t, a - .2, .4) for a in TR[1:]); e.location = (XT + 7 * (k - s), 2.2, 0)
        V[1].pose(t, XT - .25, -.3, .35, 1, "down"); BAG.location = (.62, -.12, .3)
        z = abs(math.sin(t * 11 + 2)) * .12; P.pose(t, XT + .42, -.68, .95 + z + sum(hop(t, a + .1, .4, .35) for a in TR), .15, .52)
    elif t < CUT[6]:
        BG[0].location = (XT, 2.2, 0); a = SNZ; blow = t > ADS[0] - .25; j = sum(hop(t, x, .3, .1) for x in ADS)
        V[1].pose(t, XT - .75, .1, .3, 0, "nose" if blow else "down", sad=t < ADS[2] + .2, lean=.25 * hop(t, a + .35, .3, 1) - .2 * hop(t, a, .4, 1) + j * 1.2, z=0)
        NOSE.location = (0, -.5, 1.38); TIS.location = (0, -.68, 1.16) if blow else (0, 0, -60); TIS.scale = (1 + j * 3,) * 3
        P.pose(t, XT + .9, -.6, .25 + sq + j * 2.5, math.pi * back(t, ADS[0] - .1, .4) if t > ADS[0] - .1 else -.2, .95, pull=j * 4)
    else:
        BIN.location = (-1.05, .5, 0); BIN.scale = (1.05,) * 3; BF.set(t, ph=1); PILE.location = (0, 0, 0)
        P.pose(t, 1.0, -.1, .15 + sq * 1.5 + hop(t, S[6] + .3, .45, .5), math.pi + .15 * math.sin(t * 5), 1.05)
        f = FLY[4]; f[0].location = (-1.05, .35, 1.95 + .04 * math.sin(t * 9)); f[0].scale = (.8,) * 3; f[0].rotation_euler = (-.1, .25, 0); f[1].set(t, True)

run(update, dict(bin=(.95, 0, 2.2), pack=(XT + .42, -.7, 1.7), face=(XT - .75, 0, 2.3), ad=(XT + .85, -.7, 1.7), l=(-1.05, .5, 2.9), r=(1.0, -.1, 1.9), v0=(-1.45, .1, 2.2), v1=(1.45, .1, 2.3)))
