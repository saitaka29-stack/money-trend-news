"""流れていないトイレの音の正体は、壁の小さな歌姫だった（最後は最初の画に戻る）"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../common"))
from people import *
BAR = END / T["bars"]; e8 = BAR / 8
POR, TILE, GR, GOLD = mat("FFFFFF", .15, coat=.8), mat("FFC7DA", .35, coat=.4), mat("FFAECB", .6), mat("FFBE1A", .22, .85)
WAT, BLUE, PK = mat("4FC3FF", .1, coat=1, emit=.25), mat("3A86FF", .35, coat=.4), mat("FF6FA8", .35, coat=.5)
# ---- トイレの個室（x=0） ----
def stall(x):
    box((9, .2, 9), (x, 2.1, 4.3), GR, bevel=0); box((9, 9, .2), (x, -2, -.1), mat("BFEBE4", .5, coat=.3), bevel=0)
    for i in range(9):
        for j in range(9): box((.92, .1, .92), (x - 3.92 + i * .98, 2.0, .5 + j * .98), TILE if (i + j) % 2 else mat("FFD9E6", .35, coat=.4), bevel=.04)
stall(0); stall(40)
def toilet(k=1):
    r = empty(); cyl(.48, .7, (0, .1, .35), POR, r, .08); B = ball(.78, (0, -.15, .95), POR, r, (1, 1.15, .62), 32); cyl(.8, .12, (0, -.15, 1.2), POR, r, .05).scale = (1, 1.15, 1)
    box((1.75, .62, 1.35), (0, .95, 1.75), POR, r, .16); box((1.85, .7, .16), (0, .95, 2.48), POR, r, .07); cyl(.09, .1, (.98, .9, 2.1), mat("C9CED6", .2, 1), r, rot=(math.pi / 2, 0, 0)); H = box((.1, .42, .1), (1.02, .7, 2.1), mat("C9CED6", .2, 1), r, .03)
    L = empty((0, .5, 1.24), r); cyl(.76, .1, (0, .16, .74), POR, L, .05, (math.pi / 2, 0, 0)).scale = (1, 1.05, 1); cyl(.55, .1, (0, .12, .74), mat("FFE3EE", .3), L, .04, (math.pi / 2, 0, 0)); f = Face(L, 0, .04, .8, 1.35)
    cyl(.55, .05, (0, -.15, 1.262), mat("DFF3FB", .2, coat=.5), r, .02); return r, f, H
TO, TF, TH = toilet()
def hime():
    """音を出す小さな箱の姫"""
    r = empty(); box((1.05, .3, .8), (0, 0, 0), mat("FFF4FA", .25, coat=.7), r, .13); box((1.07, .2, .16), (0, 0, -.3), PK, r, .05)
    for i in range(5): box((.05, .03, .1), (-.2 + i * .1, -.11, -.3), WHITE, r, .01)
    c = empty((0, 0, .38), r); cyl(.27, .12, (0, 0, .06), GOLD, c)
    for i in range(6): a = i * math.pi / 3; cyl(.055, .24, (math.cos(a) * .22, math.sin(a) * .22, .2), GOLD, c, v=12); ball(.05, (math.cos(a) * .22, math.sin(a) * .22, .34), mat("FF4F8B", .3, coat=1), c, seg=10)
    f = Face(r, 0, -.17, .1, .85); M = ball(.09, (0, -.17, -.04), mat("8A1F3E", .5), r); return r, f, M
HI, HF, HM = hime(); HI2, HF2, HM2 = hime()
NS = [note8(mat(c, .4, emit=.5), .8) for c in ("FF4F8B", "FFB400", "3A86FF", "9B6BFF", "2EC4B6", "FF7F11")]
WV = ring_wave("FF4F8B", 4, .03)
LADY = Person("9B6BFF", "4A2E22", "long", 1.0)
DROP = [ball(.13 + .05 * (i % 3), HIDE, WAT, seg=14) for i in range(26)]
# ---- 13リットル（x=20） ----
box((18, .2, 18), (20, 3, 5), mat("2F6BE0", .85), bevel=0); box((18, 14, .2), (20, -2, -.1), mat("5B94FF", .7), bevel=0)
def bottle():
    r = empty(); cyl(.33, .95, (0, 0, .5), WAT, r, .1); cyl(.335, .3, (0, 0, .5), WHITE, r, .01); cyl(.13, .2, (0, 0, 1.08), WAT, r); cyl(.15, .13, (0, 0, 1.2), BLUE, r); text("1L", .3, (0, -.35, .5), BLUE, r); return r, None
BT = [bottle()[0] for _ in range(13)]
SPOT = [(20 + (i - 2) * .78, .5, 0) for i in range(5)] + [(20 + (i - 1.5) * .78, .5, 1.27) for i in range(4)] + [(20 + (i - 1) * .78, .5, 2.54) for i in range(3)] + [(20, .5, 3.81)]
# ---- お願いの看板（x=40） ----
SIGN = empty((39.1, -.6, 0)); cyl(.06, 1.6, (0, .05, .8), mat("C98A4B", .6), SIGN); box((1.9, .14, 1.15), (0, 0, 1.95), mat("3DBE7B", .4, coat=.4), SIGN, .1); text("節水", .58, (0, -.09, 2.2), WHITE, SIGN); SF = Face(SIGN, 0, -.1, 1.74, .8)
for x in (0, 20, 40): area((x - 4, -8, 9), (x, 0, 1.5), 4, 800, (1, .95, .9)); area((x + 5, -7, 5), (x, 0, 1.5), 5, 340, (.87, .93, 1))

C0 = ((0, .2, 2.2), (0, -8.4, 3.4)); STL = ((.1, 0, 2.0), (.1, -11.0, 3.3)); BOT = ((20, .5, 2.35), (20, -12.4, 3.0)); HC = ((1.0, 1.2, 3.55), (1.0, -6.4, 3.7)); HW = ((.4, .6, 2.6), (.4, -9.6, 3.4))
SG = ((40, 0, 1.9), (40, -10.4, 2.9)); CUT = .001
FL = [S[1] + D[1] * f for f in (.52, .66, .8)]; BOTT = [S[2] + D[2] * (.04 + .05 * i) for i in range(13)]; POP = S[3] + D[3] * .3; FALL = S[4] + D[4] * .58; CALM = S[5] + D[5] * .5; HOME = S[6] + D[6] * .55
MOVES = [(S[1] - .2, .7, STL), (S[2] - .08, CUT, BOT), (S[3] - .08, CUT, HW), (POP - .1, .8, HC), (S[4] - .08, CUT, SG), (S[5] - .08, CUT, HW), (S[6] - .1, .7, HC), (HOME, 1.1, C0)]
HPOS = (1.35, 1.72, 3.55)
json.dump(dict(fl=FL, bott=BOTT, pop=POP, fall=FALL, calm=CALM, home=HOME), open(f"{W}/events.json", "w"))
def sing(t, r, f, M, on):
    a = abs(math.sin(math.pi * t / (BAR / 4))) if on else 0; M.scale = (.5 + .7 * a, .5, .2 + 1.2 * a); f.set(t, ph=1); [setattr(o, "hide_render", on) for o in f.m]; M.hide_render = not on
def update(t):
    look(*cams(t, C0, MOVES)); intro = t < S[1] - .2 or t > HOME + .2; room = t < S[2] - .08 or S[3] - .08 <= t < S[4] - .08 or t >= S[5] - .08
    fl = max([math.exp(-(t - a) * 3.2) if t >= a else 0 for a in FL]); shake = (.035 * math.sin(t * 42) if t < S[0] - .1 or t > END - .5 else 0) + .06 * math.sin(t * 45) * fl
    TO.location = (-.35, 0, 0); tired = S[1] + D[1] * .5 < t < S[2]
    TO.rotation_euler = (0, shake, 0); q = beat(t, BAR, .035); TO.scale = (1.15 + q, 1.15, 1.15 - q); TF.set(t, tired, 0); TH.rotation_euler = (0, .7 * fl, 0)
    # 何度も流す人
    LADY.r.location = HIDE
    if S[1] - .2 < t < S[2]:
        w = ease(t, S[1] - .2, .7); LADY.at(t, 4.2 - 2.7 * w, -.9, rot=-.35, walk=1 if w < 1 else 0, arms=(.2, 1.7 if fl > .5 else .6), sad=True, ph=1)
    if t >= S[5] - .08 and t < HOME + .8:
        c = ease(t, CALM, .4); LADY.at(t, 1.45 + 3.5 * ease(t, S[6] - .5, .7), -1.0, rot=-.25, up=hop(t, CALM, .45, .35) + beat(t, BAR, .06) * c, arms=(.2 + 1.3 * c,) * 2, sad=c < .5, ph=1)
    for i, o in enumerate(DROP):
        k = i % 3; u = (t - FL[k] - .02 * (i // 3)) / .9; a = i * 2.4
        if 0 < u < 1: o.location = (-.35 + math.cos(a) * 1.9 * u, -.4 - .6 * abs(math.sin(a)) * u, 1.5 + 3.4 * u - 4.6 * u * u)
        else: o.location = HIDE
    # ボトル13本
    for i, b in enumerate(BT):
        u = ease(t, BOTT[i], .28); x, y, z = SPOT[i]; b.location = (x, y, z + 5 * (1 - u) + beat(t, BAR, .05) * (u == 1)) if S[2] - .1 < t < S[3] and u > 0 else HIDE; b.rotation_euler = (0, .1 * math.sin(t * 5 + i) * (u == 1) * .4, 0)
    # 姫
    on = t > POP; vis = (POP - .02 < t < S[4] - .08) or (S[5] - .08 < t)
    g = back(t, POP, .45); d = ease(t, HOME + .3, .5)
    HI.location = (HPOS[0], HPOS[1], HPOS[2] + beat(t, BAR, .12)) if vis and d < 1 else HIDE; k = max(.01, 1.15 * g * (1 - d)); HI.scale = (k,) * 3
    HI.rotation_euler = (0, .12 * math.sin(2 * math.pi * t / (BAR / 2)), 0); sing(t, HI, HF, HM, True)
    nx, nz = HPOS[0], HPOS[2]
    for i, o in enumerate(NS):
        u = (t / BAR * .9 + i / 6) % 1; a = i * 1.05 + .5; o.location = (nx + math.cos(a) * (.6 + 1.3 * u), 1.87, nz + .2 + math.sin(a) * .5 * u + 1.5 * u) if vis and d < .3 and g >= .9 else HIDE
        o.rotation_euler = (0, .3 * math.sin(t * 5 + i), 0); o.scale = (.3 + .8 * math.sin(math.pi * u),) * 3
    for i, o in enumerate(WV):
        u = (t / (BAR / 2) + i / 4) % 1; o.scale = (.4 + 1.9 * u,) * 3; o.location = HIDE
        if S[5] - .08 < t < S[6]: o.location = (nx, 1.2 - 1.2 * u, nz)
        if intro: o.location = (-.35, -.3, 1.6); o.scale = (.9 + 1.3 * u,) * 3
    # 看板がぺたんと倒れる
    s = S[4] - .08 <= t < S[5] - .08; e = ease(t, FALL, .35); SIGN.rotation_euler = (-1.3 * e, .05 * math.sin(t * 5) * (1 - e), 0); SF.set(t, e > 0 or t > FALL - .3); SIGN.scale = (1.1,) * 3
    SIGN.location = (39.1, -1.0, .08 * e)
    HI2.location = (40.9, -.6, 2.5 + beat(t, BAR, .15) + hop(t, FALL + .35, .45, .4)) if s else HIDE; HI2.scale = (1.35,) * 3; HI2.rotation_euler = (0, .1 * math.sin(t * 6), .2); sing(t, HI2, HF2, HM2, t > FALL + .3)
run(update, dict(to=(-.35, 0, 3.4), lady=(1.5, -.9, 2.6), hime=(1.35, 1.7, 4.6), sign=(39.1, -1, 3.1), h2=(40.9, -.6, 3.7), top=(20, .5, 5.2)))
