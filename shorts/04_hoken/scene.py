"""100軒の町とドラゴン。1軒燃える→全員が金貨を出し合う→ツボ→建て直る"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../common"))
from chara import *

box((120, 120, .4), (0, 20, -.2), mat("8FD06A", .9), bevel=0)
sky()
for x, y, q in ((-9, 27, 6), (2, 31, 8), (12, 27, 6.5)): ball(q, (x, y, -1.5), mat("7CC45C", .9), scale=(1.3, .6, 1))
for x, y, z in ((-6, 26, 13), (5, 27, 16), (0, 27, 10.5)):
    for d, q in ((-1.3, 1), (0, 1.5), (1.4, 1.1)): ball(q, (x + d, y, z), mat("FFFFFF", .9, emit=.5), scale=(1, .5, .75))
box((3.0, 27, .06), (0, 8.4, .0), mat("F3DDAE", .8), bevel=0)
for j in range(13): box((13, .5, .05), (0, j * 1.6 - .95, -.005), mat("F3DDAE", .8), bevel=0)

def house(wall, roof, state="ok"):
    def b():
        w = mat(wall, .55); r = mat(roof, .4, coat=.3)
        box((.96, .86, .84), (0, 0, .42), w, bevel=.07)
        prism([(-.66, 0), (.66, 0), (0, .62)], 1.08, (0, 0, .82), r, bevel=.06)
        box((.16, .16, .4), (.32, .1, 1.24), r, bevel=.02)
        box((.24, .06, .2), (0, -.43, .1), mat("8A5A3A" if state != "burn" else "1B1718", .6), bevel=.03)
        Face(None, 0, -.45, .52, .95, cheeks=state != "burn").set(0, state != "ok")
        if state == "burn":
            for x, z, s in ((-.3, 1.05, .16), (.25, .98, .2), (.0, 1.3, .13)): ball(s, (x, -.42, z), mat("0F0D0E", .9), scale=(1, .5, 1), seg=12)
    return merge(b)
ROOF = ["FF5A5F", "3A86FF", "FFB400", "8338EC", "FF8A3D", "2EC4B6"]; OK = [house("FFF6E6", r) for r in ROOF]; SAD = [house("FFF6E6", r, "sad") for r in ROOF]; BURN = house("4A4144", "2B2527", "burn")
# 100軒：通りの両側4列×13段から、ツボの両どなり4軒を抜く
XS = [1.75, 3.05, 4.35, 5.65]; CELLS = [(q * x, j * 1.6, j) for j in range(13) for x in XS for q in (-1, 1)]
CELLS = [c for c in CELLS if not (c[2] == 3 and abs(c[0]) < 3.5)]; assert len(CELLS) == 100
HI = next(i for i, c in enumerate(CELLS) if c[2] == 0 and abs(c[0] - 1.75) < .01); HP = CELLS[HI]
H = [inst(OK[(i * 5 + c[2]) % 6]) for i, c in enumerate(CELLS)]; VAR = [(i * 5 + c[2]) % 6 for i, c in enumerate(CELLS)]
VAR[HI] = 0
# ツボ
POT = empty((0, 4.8, 0)); CL = mat("E07A3F", .4, coat=.5)
ball(.95, (0, 0, .85), CL, POT, (1, 1, .92), 36); cyl(.62, .34, (0, 0, 1.72), CL, POT, .06); cyl(.74, .16, (0, 0, 1.9), mat("F6B26B", .4, coat=.4), POT, .05)
PF = Face(POT, 0, -.92, 1.0, 1.7); HEAP = ball(.6, (0, 0, 1.9), GOLD, POT, (1, 1, .6))
CO = coin(.27); HEAPC = [inst(CO, (.4 * math.cos(i * 2.4) * (i % 4 + 1) / 4, .4 * math.sin(i * 2.4) * (i % 4 + 1) / 4 - .1, .5 - .08 * (i % 4)), HEAP) for i in range(14)]
for i, c in enumerate(HEAPC): c.rotation_euler = (i, i * 2, i * 3); c.scale = (1, 1, 1.5)
FLY = [inst(CO) for _ in CELLS]; OUT = [inst(CO) for _ in range(34)]; COST = [inst(CO) for _ in range(6)]
# 建て直しにかかる金貨の山
TOWER = [inst(CO) for _ in range(40)]
# 保険会社
OFF = empty(HIDE); box((1.5, .9, 1.9), (0, 0, .95), mat("DCEBFF", .4), OFF, .08); box((1.6, 1.0, .5), (0, 0, 2.0), mat("2F6BE0", .4, coat=.4), OFF, .08); text("保険会社", .33, (0, -.52, 2.0), WHITE, OFF)
for q in (-1, 1): box((.3, .06, .3), (q * .45, -.45, .45), mat("7FC4FF", .3, emit=.3), OFF, .03)
OF = Face(OFF, 0, -.47, 1.25, 1.35)
# 炎と煙、的
FL = [ball(1, HIDE, mat(c, .6, emit=1.2), seg=14) for c in ("FF5A1F", "FF9A1F", "FFD93B") * 5]; SM = [ball(1, HIDE, mat(c, .9), seg=14) for c in ("5C5558", "8A8286", "A9A1A5") * 3]
MARK = empty(HIDE); RM = mat("FF2222", .4, emit=.5)
prism([(-.55, 0), (0, -.75), (.55, 0)], .3, (0, 0, .75), RM, MARK); box((.42, .3, .6), (0, 0, 1.0), RM, MARK)
DR = Dragon()
sun((-.55, .75, -1.15), 2.3); area((9, -6, 14), (0, 6, 0), 6, 900, (.86, .93, 1)); area((-1, -7, 5), (.5, 1, 1.6), 3, 200, (1, .95, .9))

hx, hy = HP[0], HP[1]
C0 = ((.3, -.2, 1.95), (.1, -10.2, 3.9)); WIDE = ((0, 8.0, 0), (0, -13.5, 22.0)); LOW = ((0, 4.6, 1.2), (0, -13.0, 11.5)); POTC = ((.45, 2.0, 1.2), (.3, -10.2, 7.4)); INS = ((.95, 4.8, 1.3), (.6, -3.6, 9.2))
S1, S2, S3, S4, S5, S6 = S[1:]; COSTT = S1 + D[1] * .42; NEW = S4 + D[4] * .66; FEE = S5 + D[5] * .52; HOMET = S6 + D[6] * .62
MOVES = [(S1 - .25, .8, WIDE), (COSTT - .35, .8, ((1.3, 0, 1.2), (.9, -8.4, 3.6))), (S2 - .2, .8, LOW), (S3 - .15, .9, WIDE), (S4 - .3, .9, POTC), (S5 - .15, .8, INS), (S6 - .1, .8, WIDE), (HOMET, 1.1, C0)]
HOV = (-1.15, -1.2, 2.15); JUMP = [S2 + .15 + k * .42 for k in range(6)]; PICK = [HI + 9, 33, 18, 45, 6, HI + 10]
GO = [S3 + .45 + D[3] * .6 * ((i * 37) % 100) / 100 for i in range(100)]
json.dump(dict(cost=COSTT, jump=JUMP, go=GO, new=NEW, fee=FEE, home=HOMET, pour=S4 + .75), open(f"{W}/events.json", "w"))
mouth = lambda o: (o[0], o[1], o[2] + 1.95)

def update(t):
    look(*cams(t, C0, MOVES))
    burnt = .55 < t < NEW; fire = cl((t + .3) / .3) * (1 - ease(t, 1.15, .3)) if t < 3 else 0
    if t > END - .12: fire = .5
    # 家
    for i, (o, c) in enumerate(zip(H, CELLS)):
        d = math.hypot(c[0], c[1] - 4.8); sad = S2 - .1 < t < S3 + .1 and i != HI; z = 0; s = 1
        near = math.hypot(c[0] - hx, c[1] - hy) < 2.4
        if t < 1.9 and near: sad = True
        if t < S1: z += hop(t, 2.5 + .07 * d, .4, .3) + hop(t, 3.1 + .07 * d, .4, .3)
        z += hop(t, S1 + .3 + c[2] * .07, .4, .55) + hop(t, GO[i] - .1, .35, .35)
        if t > S6: z += .32 * abs(math.sin((t - S6) * math.pi * 2 + (c[2] + (c[0] > 0)) * math.pi / 2)) * (1 - ease(t, HOMET + .3, .6))
        x = c[0] + (.045 * math.sin(t * 38 + i * 2) if sad else 0)
        if i == HI:
            m = BURN if burnt else OK[0]
            if burnt: s = 1 - .06 * abs(math.sin(t * 9)) * (t < 1.4); z = hop(t, .6, .3, .1)
            elif t > NEW: q = max(.05, back(t, NEW, .45)); s = (q, q, q); z += hop(t, NEW + .4, .4, .5)
            if burnt and t > NEW - .3: s = (1 - .3 * ease(t, NEW - .3, .3),) * 3
        else: m = SAD[VAR[i]] if sad else OK[VAR[i]]
        o.data = m; put(o, (x, c[1], z), s)
    # ドラゴン
    a = t * 1.15; circ = (2.6 * math.sin(a), 3.4 + 2.2 * math.cos(a), 4.0 + .3 * math.sin(t * 3)); u = ease(t, 1.5, 1.3) if t < HOMET - .5 else 1 - ease(t, HOMET - .3, 1.3)
    far = (-9, 14, 9); away = ease(t, S1 + .2, 1.2) * (1 - ease(t, S2 - .6, 1.1)) if t < S2 + 1 else ease(t, S3 - .3, 1.0)
    bob = .1 * math.sin(2 * math.pi * round(END / .9) * t / END)
    p = mix(mix((HOV[0], HOV[1], HOV[2] + bob), circ, u), far, away * u); turn = mix((.85,), (-math.pi / 2 - a + math.pi,), u)[0] if t < HOMET - .5 else .85 * (1 - u)
    if u > .5: turn = math.sin(t * 1.2) * .5
    DR.pose(t, p, 1.0, turn, 1, .35 + .65 * fire if fire > .05 else (.6 if S2 < t < S3 - .4 else 0), tilt=.12)
    DR.blow(t, (hx - .15, hy - .35, .85), fire if t < 3 or t > END - .12 else 0)
    for i, o in enumerate(FL):
        g = cl(t / .25) * (1 - ease(t, 1.7, .8)) if t < 3 else 0; v = (t * 1.7 + i / 15) % 1
        put(o, (hx + .5 * math.sin(i * 2.4), hy - .25 + .3 * math.cos(i * 1.7) - .2 * v, .6 + 1.35 * v), (.3 * (1 - v) * g + .001, .3 * (1 - v) * g + .001, .42 * (1 - v) * g + .001) if g > .02 else .001)
    for i, o in enumerate(SM):
        v = (t * .5 + i / 9) % 1; on = 1.2 < t < NEW and (t < S2 or t > S4 - .6)
        put(o, (hx + .2 * math.sin(i * 3 + t) + .2 * v, hy + .1, 1.4 + 1.7 * v) if on else HIDE, .24 * math.sin(math.pi * v) + .01)
    # 建て直し費用の山
    for i, o in enumerate(TOWER):
        g = COSTT + .1 + i * .028; e = ease(t, g, .3); k = i // 4; on = g < t < S2 + .3
        put(o, (hx + 1.1 - .0 + (i % 4 % 2) * .5 - 1.35 - .5, hy - 1.15 - (i % 4 // 2) * .4, .08 + k * .12 + 2.5 * (1 - e)) if on else HIDE, 1, (math.pi / 2, 0, 0))
    # 狙いの輪
    k = sum(t >= j for j in JUMP) - 1; on = 0 <= k and t < S3 - .1
    if on: c = CELLS[PICK[k]]; q = back(t, JUMP[k], .25); put(MARK, (c[0], c[1], 1.6 + .25 * abs(math.sin(t * 9))), max(.1, q) * 1.25)
    else: MARK.location = HIDE
    # 金貨：家→ツボ
    n = 0
    for i, (o, c) in enumerate(zip(FLY, CELLS)):
        e = (t - GO[i]) / .85; n += e >= 1
        put(o, arc((c[0], c[1], 1.4), (0, 4.8, 2.1), ease(e, 0, 1), 2.2) if 0 < e < 1 else HIDE, 1.25, (0, 0, t * 9 + i))
    out = cl((t - S4 - .75) / 1.5); lv = n / 100 * (1 - .75 * out) if t < S5 else max(.25, 0) + .4 * ease(t, S5 - .1, .4)
    if t > S6 + 1: lv *= 1 - ease(t, HOMET - .3, .5)
    HEAP.scale = (.1 + .9 * cl(lv * 3), .1 + .9 * cl(lv * 3), .05 + .85 * lv); HEAP.location.z = 1.62 + .33 * cl(lv * 4)
    POT.scale = (1 + .05 * math.sin(t * 24) * (0 < n < 100),) * 3; POT.location.z = hop(t, S4 + .1, .4, .35) + hop(t, S5 + .3, .4, .35); PF.set(t, ph=2)
    for i, o in enumerate(OUT):                            # ツボ→焼けた家
        e = (t - S4 - .7 - i * .045) / .6; put(o, arc((0, 4.7, 2.2), (hx, hy - .1, .9), cl(e), 1.6) if 0 < e < 1 else HIDE, 1, (0, 0, t * 9 + i))
    # 保険会社と経費
    q = back(t, FEE - .35, .4) * (1 - ease(t, S6 - .15, .3)); put(OFF, (2.35, 4.7, 0) if t > FEE - .35 and q > .02 else HIDE, max(.02, q) * 1.15); OF.set(t, ph=1)
    for i, o in enumerate(COST):
        e = (t - FEE - .35 - i * .2) / .6; put(o, arc((0, 4.6, 2.3), (2.35, 4.5, 2.4), cl(e), 1.1) if 0 < e < 1 else HIDE, 1, (0, 0, t * 9))

run(update, dict(pot=(0, 4.8, 2.9), hero=(hx, hy, 1.9), off=(2.35, 4.7, 3.0), town=(0, 8, 0), drag=(-1.1, .4, 4.2)))
