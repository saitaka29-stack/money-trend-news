"""深夜のジム。ひとりでに動くランニングマシンに幽霊が現れる。正体は、会費だけ払って来ない会員"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../common"))
from spooky import *
frac = lambda i, k: S[i] + D[i] * k
RED = mat("FF3B4E", .5, emit=.2); GRY, DGR = mat("C9D1DC", .35, metal=.3), mat("2A3142", .4, coat=.3)

# ---- 部屋 ----
box((16, 26, .3), (0, -4, -.15), mat("4B5A78", .4, coat=.3), bevel=0)
for i in range(-5, 6): box((.04, 26, .02), (i * 1.4, -4, .005), mat("3A4763", .6), bevel=0)
for j in range(16): box((16, .04, .02), (0, -14 + j * 1.3, .005), mat("3A4763", .6), bevel=0)
box((16, .3, 18), (0, 5.4, 9), mat("7C8DB5", .8), bevel=0); box((16, .1, 1.0), (0, 5.22, .5), mat("FFB400", .5), bevel=0)
SGN, SGS = glow("FF4FA0"); text("GYM 24H", 1.15, (0, 5.15, 7.7), SGN)
for q in (-1, 1):       # 夜の窓
    e = empty((q * 2.35, 5.2, 4.7)); box((2.5, .06, 3.2), (0, 0, 0), mat("1B2A5C", .2, coat=.6, emit=.25), e, .02)
    for sx in (-1.25, 0, 1.25): box((.1, .16, 3.3), (sx, -.04, 0), GRY, e)
    for sz in (-1.6, 1.6): box((2.6, .16, .1), (0, -.04, sz), GRY, e)
    random.seed(3 + q)
    for k in range(6): h = random.uniform(.5, 1.7); box((.34, .02, h), (-1.0 + k * .4, -.035, -1.55 + h / 2), mat("0D1636", .8), e, 0); box((.07, .02, .07), (-1.0 + k * .4, -.05, -1.7 + h), mat("FFD070", .5, emit=1), e, 0)
ball(.36, (2.95, 5.1, 5.6), glow("FFF3C4", 1.3)[0], None, (1, .1, 1))
for x in (-3.4, 3.4):   # ダンベル棚
    box((.9, 1.0, .9), (x, 3.9, .45), DGR)
    for k in range(3): cyl(.2, .22, (x - .28 + k * .28, 3.7, 1.08), mat(("FF5A5F", "2EC4B6", "FFB400")[k], .4), None, .04, (0, math.pi / 2, 0), 20)

# ---- ランニングマシン（人は手前を向いて走る） ----
def mill(x):
    e = empty((x, 1.0, 0)); box((1.5, 3.0, .3), (0, 0, .16), DGR, e, .06); box((1.06, 2.9, .04), (0, 0, .325), mat("141823", .5), e, .01)
    st = [box((1.0, .11, .02), (0, 0, .35), mat("8FA3C8", .5, emit=.12), e, .005) for _ in range(6)]
    for q in (-1, 1): cyl(.06, 1.25, (q * .68, -1.25, .85), GRY, e); box((.09, 1.1, .09), (q * .68, -.75, 1.42), GRY, e, .03)
    g, gs = glow("4DF0C8"); box((.5, .16, .34), (.68, -1.33, 1.5), DGR, e, .04); box((.4, .03, .24), (.68, -1.42, 1.5), g, e, .01)
    return e, st, gs
MX = (-2.25, 0, 2.25); MILL = [mill(x) for x in MX]
l_moon = lamp((-4, -7, 11), (0, 1, 1), 4, (.4, .55, 1)); l_spot = lamp((0, -2.2, 9.5), (0, .9, 0), .5, (.65, .85, 1), "SPOT"); l_spot.spot_size = .62; l_spot.spot_blend = .5
l_on = lamp((-2.5, -8, 11), (0, 0, 1), 5, (1, .95, .87)); l_on2 = lamp((4, -2, 10), (0, 2, 1), 4, (.92, .96, 1)); l_front = lamp((0, -9, 5), (0, -2.5, 1), 3, (.75, .85, 1))
l_up = lamp((0, -.9, .5), None, .3, (.35, 1, .8), "POINT")

# ---- 登場人物 ----
def band(parent, r, z, y=.0): cyl(r, .12, (0, y, z), RED, parent, .03)
GM, GA = ghostly(alpha=.85, emit=.3); GH, GF, ARMS = ghost(GM); band(GH, .53, 1.44); SC = Scare(GF, GH, -.47, 1.17, 1.15)
RUN = [person("2EC4B6"), person("FF7F11", "3A2A22", "E9B183"), person("8338EC", "8A5A2B", "FFDDB8")]
for p, z in zip(RUN, (1, 1, 1)): band(p[1], .49, 1.72, .05)
SOFA = empty(); SF = mat("E8604C", .7)
box((1.9, .9, .42), (0, 0, .32), SF, SOFA, .12); box((1.9, .34, 1.15), (0, .42, .72), SF, SOFA, .14)
for q in (-1, 1): box((.32, .95, .72), (q * .98, 0, .42), SF, SOFA, .13)
LAZY = person("FFD23F"); LAZY[0].parent = SOFA; LAZY[0].location = (0, -.12, .42); LAZY[0].scale = (.72,) * 3; band(LAZY[1], .49, 1.72, .05)
CHIPS = empty(parent=SOFA); box((.42, .16, .5), (0, 0, 0), mat("3A86FF", .4, coat=.4), CHIPS, .05); box((.3, .17, .16), (0, 0, .02), mat("FFE03A", .5), CHIPS, .03); CHIPS.location = (.05, -.62, .98)
REG = empty(); box((1.1, .8, .55), (0, 0, .28), mat("FF8FAB", .4, coat=.4), REG, .08); box((.95, .5, .45), (0, .12, .72), mat("FFFFFF", .4), REG, .08); box((.7, .04, .24), (0, -.14, .76), glow("8CFFB0", .7)[0], REG, .02); RF = Face(REG, 0, -.42, .36, .75)
FLY = [coin(.24) for _ in range(7)]
TEN = [person(("3A86FF", "FF5A5F", "FFB400", "7BC950", "8338EC")[(i * 2 + i // 5) % 5], ("5B3A29", "2B2320", "9A6A3A")[i % 3]) for i in range(10)]
GT = {i: ghost(ghostly(alpha=.85, emit=.35)[0]) for i in (3, 6)}
STK = [[coin(.36) for _ in range(6)] for _ in range(2)]
for a in STK:
    for c in a: c.rotation_euler = (math.pi / 2, 0, 0)
TRN = person("FF3B4E", "2B2320"); cyl(.5, .2, (0, .03, 1.82), RED, TRN[1], .06); box((.6, .5, .06), (0, -.5, 1.76), RED, TRN[1], .03)
CARD = empty(); box((2.3, .1, 1.35), (0, 0, 0), mat("FFFDF6", .5), CARD, .08); box((2.3, .12, .32), (0, 0, .52), mat("FF3B4E", .4), CARD, .08)
STMP = [cyl(.17, .06, (-.78 + .39 * (k % 5), -.06, .1 - .42 * (k // 5)), mat("D8DCE6", .6), CARD, .01, (math.pi / 2, 0, 0), 24) for k in range(10)]
STAR = [prism([((.17 if j % 2 == 0 else .075) * math.sin(j * math.pi / 5), (.17 if j % 2 == 0 else .075) * math.cos(j * math.pi / 5)) for j in range(10)], .06, (-.78 + .39 * (k % 5), -.12, .1 - .42 * (k // 5)), mat("FFB400", .4, emit=.4), CARD, .01) for k in range(10)]

APP = frac(0, .72); CUTE = S[1] + .2; COME = frac(1, .73); TURN = frac(2, .79); NOTICE = frac(4, .24); LEAVE = frac(4, .54); ON = S[5] - .05; STP = frac(5, .5); OFF = frac(6, .52); BACKG = frac(6, .76)
C0 = ((0, .5, 2.35), (0, -10.2, 3.1)); C1 = ((0, .5, 2.35), (0, -8.6, 2.4)); C2 = ((0, -2.8, 1.75), (0, -12.6, 4.6)); C3 = ((0, -1.5, 1.9), (0, -12.2, 3.3)); C5 = ((0, 0, 2.7), (0, -13.2, 3.9))
MOVES = [(.4, APP - .4, ((0, .5, 2.2), (0, -8.8, 2.7))), (APP, .18, C1), (S[1] + .2, .6, C3), (S[2] - .1, .6, C2), (S[3] - .1, .6, C3), (S[4] - .1, .5, C1), (ON - .1, .6, C5), (OFF, 1.0, C0)]
json.dump(dict(app=APP, cute=CUTE, come=COME, turn=TURN, notice=NOTICE, leave=LEAVE, on=ON, stp=STP, off=OFF, backg=BACKG), open(f"{W}/events.json", "w"))
FT = [frac(1, .28) + k * .22 for k in range(7)]; DROP = [frac(3, .30) + k * .42 for k in range(6)]

def pose(p, loc, s, t, k=0, sp=11, sad=False, ph=0):
    put(p[0], loc, s); running(p, t + ph * .13, k, sp); p[2].set(t, sad, ph)

def update(t):
    look(*cams(t, C0, MOVES))
    day = flick(t, ON, .4) if t < OFF else 1 - flick(t, OFF, .5)
    dim = 1 if t < S[1] else 1.35
    if S[4] < t < ON: dim = .8
    fl = .25 if APP - .55 < t < APP and int(t * 12) % 3 == 0 else 1
    l_moon.energy = 480 * dim * (1 - .5 * day); l_spot.energy = 9000 * fl * (1 - day) * (1 if not S[1] + .4 < t < S[4] - .1 else .35)
    l_on.energy = 1900 * day; l_on2.energy = 650 * day; mid = S[1] + .3 < t < S[4] - .1; l_front.energy = 420 * ease(t, S[1] + .3, .4) * mid
    SGS.default_value = (1.3 if day > .5 else .9 * fl * (0 if S[4] + .3 < t < ON and int(t * 12) % 7 < 4 else 1)) + .05
    world((.3, .4, .9), .12) if day < .5 else world((.85, .92, 1), .45)
    # マシンのベルト
    full = ON + .4 < t < OFF + .1
    for i, (e, st, gs) in enumerate(MILL):
        go = i == 1 and not S[2] - .1 < t < S[4] - .1 and not LEAVE + .3 < t < ON or full; gs.default_value = 1.6 if go else .1
        for k, o in enumerate(st): o.location.y = -1.4 + ((k / 6 + (t * 1.1 if go else 0)) % 1) * 2.8
        e.location.z = -60 if S[2] - .05 < t < S[4] - .15 else 0
    # 幽霊
    al = 0; sc_ = False; g = None; sad = False
    if APP < t < S[2] - .05: al = .9 * ease(t, APP, .12); g = (0, .55, .5); sc_ = t < CUTE
    elif S[4] - .1 < t < ON + .1: g = keyed(t, [(LEAVE, (0, .55, .5)), (LEAVE + 1.1, (3.1, -.6, .9))]); al = .85 * (1 - ease(t, LEAVE + .45, .75)); sad = t > NOTICE
    elif t > OFF + .35: al = .85 * ease(t, OFF + .35, .3) * (1 - ease(t, END - .3, .28)); g = (0, .55, .5); sc_ = t > BACKG and t < END
    GA.default_value = al; vis = al > .04
    run_ = 0 if S[4] - .1 < t < ON and t > NOTICE else 1
    put(GH, (g[0], g[1], g[2] + run_ * .13 * abs(math.sin(t * 9)) + hop(t, NOTICE, .35, .4)) if vis else None, 1.3 * (1 + .5 * (1 - ease(t, APP + .05, .3)) * (APP < t < APP + .4)))
    GH.rotation_euler = (0, .06 * math.sin(t * 9) * run_ + (.2 if LEAVE < t < ON else 0), .7 * ease(t, LEAVE, .3) if t < ON else 0); GF.set(t, sad, 1); SC.set(sc_, t)
    for q, o in zip((-1, 1), ARMS): u = math.sin(t * 9 + q) * .18 * run_; o.location = (q * .64, -.16 + u, .9 + (.6 if sc_ else 0) + (.55 if NOTICE < t < LEAVE else 0))
    l_up.energy = 45 * (sc_ and vis)
    # レジにコインが入り続ける
    a = frac(1, .18); on = a < t < S[2]; put(REG, (1.75, -2.6, sum(hop(t, f + .42, .2, .1) for f in FT)), 1.0 * back(t, a, .25) * (1 - ease(t, S[2] - .15, .15)) if on else 0); RF.set(t, ph=2)
    for f, o in zip(FT, FLY):
        k = (t - f) / .42; p = mix((-1.6, -2.9, 1.7), (1.75, -2.9, 1.0), cl(k)); put(o, (p[0], p[1], p[2] + 1.3 * math.sin(math.pi * cl(k))) if 0 < k < 1 and t < S[2] else None); o.rotation_euler = (k * 7, 0, .4)
    # ソファでごろごろ
    if COME - .1 < t < S[2]: put(SOFA, (-1.35, -2.4, 0), 1.15 * back(t, COME - .1, .3) * (1 - ease(t, S[2] - .15, .15)))
    elif frac(3, .2) < t < S[4]: put(SOFA, (1.3, -1.6, 0), 1.1 * back(t, frac(3, .2), .3) * (1 - ease(t, S[4] - .15, .15)))
    else: put(SOFA, None)
    LAZY[1].rotation_euler = (0, .05 * math.sin(t * 2), 0); LAZY[2].set(t, ph=3); LAZY[4][0].location = (-.3, -.62, .8); LAZY[4][1].location = (.45, -.62, .75 + .25 * abs(math.sin(t * 4)))
    # 10人のうち2人が幽霊に
    for i, p in enumerate(TEN):
        r, c = divmod(i, 5); x = (c - 2) * .87; y = -1.9 - r * 1.75; a = S[2] + .1 + i * .07; s = .72 * back(t, a, .25) * (1 - ease(t, S[3] - .2, .15)) if a < t < S[3] else 0
        gh = i in GT and t > TURN + (.0 if i == 3 else .15)
        pose(p, (x, y, hop(t, a + .1, .3, .2)), 0 if gh else s, t, 0, ph=i)
        if i in GT: put(GT[i][0], (x, y, .15 + .3 * back(t, TURN, .3) + .06 * math.sin(t * 5 + i)) if gh else None, s * 1.12); GT[i][1].set(t, ph=i); GT[i][0].rotation_euler = (0, .1 * math.sin(t * 4 + i), 0)
    # 来る人・来ない人：コインは同じだけ積み上がる
    for j, a in enumerate(STK):
        for k, o in enumerate(a):
            d = DROP[k]; z = .07 + k * .135; e = cl((t - d) / .3); s = 1 - ease(t, S[4] - .15, .15) if d < t < S[4] else 0; put(o, ((-1.3, 1.3)[j], -3.6, z + 2.2 * (1 - e * e)), s)
    # 走る人たち
    for i, p in enumerate(RUN):
        if i == 0 and S[3] - .05 < t < S[4]: pose(p, (-1.3, -1.6, 0), 1.15 * back(t, S[3] - .05, .3) * (1 - ease(t, S[4] - .15, .15)), t, 1); continue
        a = ON + .35 + i * .22; s = 1.2 * back(t, a, .3) if a < t < OFF + .15 else 0; pose(p, (MX[i], .6, .35 + (hop(t, STP + .3 + i * .1, .4, .3))), s, t, 1, ph=i)
    a = ON + 1.0; s = back(t, a, .3) * (1 - ease(t, OFF - .1, .2)) if a < t < OFF + .2 else 0
    pose(TRN, (-1.45, -3.0, hop(t, STP, .4, .35) + hop(t, STP + .8, .4, .3) + hop(t, S[6] + .4, .4, .35) + hop(t, S[6] + 1.1, .4, .35)), 1.05 * s, t, 0, ph=4)
    if s: 
        for o in TRN[4]: o.location.z = 1.0 + .35 * math.sin(t * 8)
    a = STP - .15; s = back(t, a, .3) * (1 - ease(t, OFF - .1, .2)) if a < t < OFF + .2 else 0; put(CARD, (.95, -3.0, 1.15), .92 * s); CARD.rotation_euler = (-.1, .06 * math.sin(t * 3), 0)
    for k, o in enumerate(STAR): q = STP + .15 + k * (S[6] + 1.6 - STP) / 10; s = back(t, q, .2) if t > q else 0; o.scale = (max(s, .001),) * 3

run(update, dict(ghost=(0, .5, 3.0), reg=(1.75, -2.6, 1.4), sofa=(-1.35, -2.2, 2.4), t3=(.87, -1.9, 1.7), t6=(-.87, -3.65, 1.7), left=(-1.3, -1.6, 2.6), right=(1.3, -1.6, 2.6), card=(.95, -3, 2.0), sl=(-1.3, -3.6, .9), sr=(1.3, -3.6, .9)))
