"""富士山の8合目から上がパカッと外れ、国と神社が綱引き。古い記録の巻物が出てきて神社のものに"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../common"))
from umi import *
FY, FH, FR, CUT = 34, 12.5, 19, .72
BASE = fuji((0, FY, -.3), FH, FR, z1=CUT, rings=36, haze=.35)
TOP = empty((0, FY, -.3)); TOPM = fuji((0, 0, 0), FH, FR, TOP, z0=CUT, rings=24, haze=.35)
rc = FR * (.075 + .925 * (1 - CUT) ** 1.55); GOLDG = glow("FFD25E", 2.2)
RING = cyl(rc * .97, .12, (0, FY, -.3 + CUT * FH), GOLDG, v=80)
torii((0, -13.5, 0), name="", w=3.9, h=12)
shore(17, 52)
FE = empty((0, -FR * (.075 + .925 * (1 - .42) ** 1.55) - .45, FH * .42), BASE); FE.rotation_euler = (-.75, 0, 0); FF = Face(FE, 0, 0, 0, 5.2)
WOOD, PAPER, INK, VERM = mat("9A6B45", .7), mat("FFF7E6", .6, emit=.12), mat("2A1B18", .6), mat("C8321E", .5)
STONE, ROOF, CREAM = mat("8C8F98", .7), mat("4F7F78", .5), mat("FFF0D2", .5)
# 所有者の札
SIGN = empty(); cyl(.1, 2.4, (0, 0, .4), WOOD, SIGN); box((3.5, .2, 1.9), (0, 0, 2.3), WOOD, SIGN); box((3.25, .06, 1.65), (0, -.11, 2.3), PAPER, SIGN, .02)
mincho("持ち主", .62, (0, -.16, 2.72), INK, SIGN); mincho("？", .95, (0, -.16, 1.98), VERM, SIGN)
# 国の役所
def limbs(r, z, col): return [ball(.24, (q * 1.25, -.35, z), mat(col, .5), r, seg=14) for q in (-1, 1)]
KUNI = empty(); box((2.6, 1.4, .3), (0, 0, .15), STONE, KUNI); box((2.3, 1.1, 1.7), (0, .05, 1.1), mat("C9CCD4", .6), KUNI)
for x in (-1.0, 1.0): cyl(.13, 1.6, (x, -.58, 1.1), mat("E6E8EE", .6), KUNI)
prism([(-1.4, 0), (1.4, 0), (0, .75)], 1.4, (0, 0, 1.95), mat("A9ADB8", .6), KUNI); mincho("国", .5, (0, -.73, 2.2), INK, KUNI); KF = Face(KUNI, 0, -.56, 1.2, 1.35); limbs(KUNI, .75, "E6E8EE")
# 神社
JIN = empty(); box((2.5, 1.5, .3), (0, 0, .15), STONE, JIN); box((2.0, 1.1, 1.3), (0, .05, .95), CREAM, JIN)
for x in (-1.0, 1.0): cyl(.12, 1.35, (x, -.55, .95), RED, JIN)
box((2.3, .14, .14), (0, -.6, 1.58), RED, JIN)
P_ = [(-1.75, 0), (-1.2, .22), (-.6, .6), (0, 1.1), (.6, .6), (1.2, .22), (1.75, 0), (1.7, -.13), (0, .35), (-1.7, -.13)]
prism(P_, 1.8, (0, 0, 1.72), ROOF, JIN, .03); prism([(-1.2, 0), (0, .95), (1.2, 0)], 1.6, (0, 0, 1.75), mat("7A3B22", .6), JIN, .02); box((.18, 2.0, .18), (0, 0, 2.85), ROOF, JIN)
for q in (-1, 1): o = box((.08, .1, .9), (q * .2, -.95, 3.15), ROOF, JIN, .01); o.rotation_euler = (0, q * .5, 0)
JF = Face(JIN, 0, -.52, .98, 1.3); limbs(JIN, .7, "FFF0D2")
# 綱
ROPE = [cyl(.09, 1, (0, 0, 0), mat("D9B777", .8), rot=(0, math.pi / 2, 0), bevel=0, v=14) for _ in range(2)]; KNOT = ball(.36, (0, 0, 0), VERM, None, (.6, 1, 1.1), 16)
def rope(o, a, b): o.location = mix(a, b, .5); o.scale = (1, 1, max(.01, math.dist(a, b))); 
RAFT = [box((3.4, 2.4, .35), (0, 0, 0), WOOD, bevel=.08) for _ in range(2)]
# 古い記録の巻物
SC = empty(); SHEET = box((1, .05, 2.3), (0, 0, 0), mat("EAD3A0", .8, emit=.25), SC, 0); ROLL = [cyl(.2, 2.6, (0, -.02, 0), mat("8A4B2A", .5), SC, .03) for _ in (0, 1)]; [ball(.14, (0, -.02, z), GOLD, r) for r in ROLL for z in (-1.35, 1.35)]
TX = [vtxt(s, .36, ((1.35 - i * .62), -.06, 0), INK if i else VERM, SC) for i, s in enumerate(("江戸時代", "山の頂の", "ことを記す", "古い記録"))]; SF = cyl(.3, .06, (-1.45, -.05, -.65), VERM, SC, .01, (math.pi / 2, 0, 0))
# 木づち
GV = empty(); cyl(.42, 1.3, (0, 0, 1.5), mat("7A4426", .4, coat=.5), GV, .06, (0, math.pi / 2, 0)); [cyl(.45, .14, (x, 0, 1.5), GOLD, GV, .02, (0, math.pi / 2, 0)) for x in (-.4, .4)]; cyl(.1, 2.0, (0, 0, .5), mat("9A6B45", .5), GV)
PAD = cyl(.8, .25, (0, 0, 0), mat("7A4426", .4, coat=.5))

CZ = -.3 + CUT * FH; TOPZ = -.3 + FH * .97
C0 = ((2.6, -13.5, 6.4), (2.6, -41, 3.6)); CF = ((0, FY, 6.2), (0, -6.5, 6.2)); CT = ((0, FY, CZ + 1.7), (0, 8, CZ + 4.2)); CB = ((0, 6, 3.9), (0, -15, 4.6)); CS = ((0, 6, 3.6), (0, -7.5, 3.6)); CJ = ((0, FY - 8, 5.6), (0, -9, 5.8))
HOME = S[6] + D[6] * .52; OPEN = S[1] + .25; JOIN = S[2] + .1; TUG = S[3] + D[3] * .35; SCR = S[4] + D[4] * .42; HIT = S[5] + D[5] * .2; GIVE = S[5] + D[5] * .56
MOVES = [(S[0] + D[0] * .45, 1.1, CF), (S[1] - .1, .7, CT), (S[3] - .15, .8, CB), (S[4] + .3, .9, CS), (S[5] - .1, .8, CB), (GIVE - .35, .9, CJ), (HOME, 1.3, C0)]
json.dump(dict(open=OPEN, join=JOIN, tug=TUG, scr=SCR, hit=HIT, give=GIVE, home=HOME, x=S[0] + D[0] * .62), open(f"{W}/events.json", "w"))

def update(t):
    drift(t); look(*cams(t, C0, MOVES)); FF.set(t, S[3] < t < SCR)
    # 山頂：外れて浮き、綱引きで揺れ、神社へ渡され、最後に戻る
    u = back(t, OPEN, .5) if t > OPEN else 0
    lift = 1.5 * u; sway = 0
    if S[3] - .1 < t < S[5]: sway = .5 * math.sin((t - TUG) * 5) * ease(t, TUG, .3) * (1 - ease(t, SCR, .5))
    cl_ = ease(t, HOME - .1, .8); lift *= 1 - cl_
    TOP.location = (sway, FY, -.3 + lift + (.12 * math.sin(t * 3) * u + hop(t, GIVE + .35, .45, .8)) * (1 - cl_)); TOP.rotation_euler = (0, sway * .12, 0)
    RING.location.z = CZ + .02 if 0 < u and cl_ < .95 else -9; k = 1 + .02 * math.sin(t * 8); RING.scale = (k, k, 1)
    # 札
    SIGN.location = (0, FY - .3, TOPZ - .3 + hop(t, S[0] + D[0] * .62, .4, .5)) if t < S[1] + .05 or t > HOME + .75 else HIDE; s = 1.3 if t < S[1] else 1.3 * back(t, HOME + .75, .4); SIGN.scale = (max(.01, s),) * 3
    # 神社：山頂に登場 → 綱引き → 山頂を受け取る
    tug = S[3] - .1 < t < GIVE - .1; sc_ = 1.25
    if t < S[3] - .1: g = back(t, JOIN, .45) if t > JOIN else 0; JIN.location = (0, FY - rc - .2, CZ - .35 + hop(t, S[2] + 1.6, .4, .5)) if g > 0 else HIDE; JIN.scale = (max(.01, sc_ * g),) * 3
    elif tug: JIN.location = (3.05, 6, .42); JIN.scale = (1,) * 3
    else: g = back(t, GIVE + .1, .45) if t > GIVE + .1 else 0; g *= 1 - ease(t, HOME + .2, .5); JIN.location = (0, FY - rc - .2, CZ - .35 + hop(t, GIVE + .8, .4, .6) + hop(t, GIVE + 1.3, .4, .6)) if g > .01 else HIDE; JIN.scale = (max(.01, sc_ * g),) * 3
    KUNI.location = (-3.05, 6, .42) if tug else HIDE; JF.set(t, ph=1); KF.set(t, t > HIT, ph=2)
    pull = .35 * math.sin((t - TUG) * 5) * ease(t, TUG, .3) * (1 - ease(t, SCR, .4)); lose = 1.0 * ease(t, HIT, .5)
    for o, q in ((KUNI, -1), (JIN, 1)):
        if tug: o.location.x += pull + (0 if q > 0 else lose * .3); o.rotation_euler = (0, .16 * q * (1 - ease(t, SCR, .4)) + (.04 * math.sin(t * 20) if TUG < t < SCR else 0), 0); o.location.z += hop(t, HIT + .15, .4, .5) * (q > 0) + hop(t, HIT + .65, .4, .5) * (q > 0)
        else: o.rotation_euler = (0, 0, 0)
    for o, q in zip(RAFT, (-1, 1)): o.location = (q * 3.05, 6, .2) if tug else HIDE
    if tug and t < SCR + .4:
        h = .42 + .75; a, b = (-3.05 + 1.25 + pull, 5.65, h), (3.05 - 1.25 + pull, 5.65, h); KNOT.location = (pull, 5.65, h); rope(ROPE[0], a, KNOT.location); rope(ROPE[1], tuple(KNOT.location), b)
    else: KNOT.location = HIDE; ROPE[0].location = ROPE[1].location = HIDE
    # 巻物：海からせり上がって開く
    r = ease(t, SCR - .35, .55); w = .3 + 3.5 * ease(t, SCR + .2, .7); off = ease(t, HIT - .35, .3); last = t > S[6] - .1 and t < HOME + .6
    SC.location = (0, 4.2, -2 + 5.4 * r + .06 * math.sin(t * 3)) if t < HIT and off < 1 and r > 0 else HIDE; SC.scale = (1 - .99 * off,) * 3
    if last: q = back(t, S[6] - .1, .4) * (1 - ease(t, HOME + .2, .4)); w = 3.8; SC.location = (0, 6, 3.3); SC.scale = (max(.01, q * 1.0),) * 3
    SHEET.scale.x = w; ROLL[0].location.x, ROLL[1].location.x = -w / 2, w / 2
    for i, o in enumerate(TX): o.hide_render = abs(o.location.x) > w / 2 - .25
    SF.hide_render = w < 3.4
    # 木づち
    on = HIT - .5 < t < GIVE - .1; GV.location = (.9, 3.9, 1.2) if on else HIDE; PAD.location = (-.55, 3.9, .55) if on else HIDE
    GV.rotation_euler = (0, -1.45 * ease(t, HIT - .12, .12) + .5 * (ease(t, HIT, .25)) , 0)
run(update, dict(top=(0, FY - 2, CZ + 1.5), kuni=(-3.05, 6, 3.6), jin=(3.05, 6, 3.9), jt=(0, FY - rc, CZ + 3.6), cut=(rc, FY, CZ)))
