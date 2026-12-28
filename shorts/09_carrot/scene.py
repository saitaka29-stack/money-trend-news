"""ベビーキャロット：赤ちゃん? → まな板で変身 → 農家の悩み → 売れ残りの山 → 機械 → 電話 → お店で大人気"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../common"))
from cast import *
P0, P1, P2, P3, P4, P5, P6 = [stage(i) for i in range(7)]
BLUE, PNK = mat("4CC9F0", .3, coat=.6), mat("FF7FA5", .3, coat=.6)
# ---- 0 赤ちゃん？ ----
wall(P0, "8EDDD0", 7, .7); floor(P0, "FFE8B8"); [ball(.28, (-4 + (i % 6) * 1.6 + .8 * (i // 6 % 2), 6.8, 2 + 1.5 * (i // 6)), mat("B8F0E6", .8, emit=.8), P0, (1, .1, 1)) for i in range(36)]
box((5.0, 2.2, .5), (0, .3, .25), mat("FFFFFF", .5), P0, .15); BIB = []; M0 = []
for i in range(3):
    r, f = mini(P0); pc = empty((0, 0, 0), r); cyl(.17, .05, (0, -.34, .54), BLUE if i != 1 else PNK, pc, .02, (math.pi / 2, 0, 0)); ball(.075, (0, -.4, .54), WHITE, pc); bpy.ops.mesh.primitive_torus_add(location=(0, -.42, .46), rotation=(math.pi / 2, 0, 0), major_radius=.09, minor_radius=.022); fin(bpy.context.object, YEL, pc)
    ms = empty((0, 0, 0), r); [ball(.12, (q * .1, -.32, .575), mat("3A2418", .7), ms, (1.15, .4, .5)).__setattr__("rotation_euler", (0, q * .35, 0)) for q in (-1, 1)]; [ball(.06, (q * .235, -.31, .62), mat("3A2418", .7), ms, (1, .4, 1)) for q in (-1, 1)]
    M0.append((r, f, pc, ms))
RAT = empty(parent=P0); cyl(.06, .8, (0, 0, .4), WHITE, RAT); ball(.3, (0, 0, .95), PNK, RAT); ball(.31, (0, 0, .95), WHITE, RAT, (1.02, 1.02, .25))
# ---- 1 まな板 ----
wall(P1, "FFD27A", 7, .65); box((60, 20, .4), (0, -1, -.2), mat("8FC9B9", .6), P1, 0)
for x in range(-5, 6):
    for z in range(6): box((.94, .06, .94), (x, 6.8, 1.4 + z), mat("FFF6E0" if (x + z) % 2 else "FFE4AA", .4, emit=.45), P1, .03)
box((5.2, 2.6, .22), (0, 0, .11), WOOD, P1, .08); BIG, BIGF = carrot(P1); CH = []
for i in range(4):                      # 輪切り（横に寝かせた4切れ）
    e = empty(parent=P1); u0 = .2 + i * .2; q0, q1 = [.05 + .43 * u ** .62 for u in (u0, u0 + .2)]; o = tube([(0, -.2, q0 * .92), (0, -.17, q0), (0, .17, q1), (0, .2, q1 * .92)], ORANGE, e); o.rotation_euler = (0, math.pi / 2, 0); CH.append(e)
M1 = [mini(P1) for i in range(4)]; KN = empty(parent=P1); prism([(-1.2, 0), (.9, 0), (1.0, .55), (-1.2, .55)], .05, (0, 0, 0), STEEL, KN, .01).rotation_euler = (0, 0, math.pi / 2); box((.16, 1.1, .34), (0, 1.75, .38), DARK, KN, .06)
PEEL = [box((.22, .1, .03), HIDE, mat("FFB066", .5), P1, .01) for i in range(30)]
# ---- 2 農家の悩み ----
wall(P2, "8FD3FF", 14, .75); floor(P2, "9A6540", .9); [cloud(P2, l, k) for l, k in (((-3, 12.6, 7.6), 1.1), ((2.8, 12.7, 9), 1.3))]; ball(1.1, (2.8, 13.2, 6.3), YEL, P2, seg=32)
for x, k in ((-5, 3.6), (1.5, 4.4), (7, 3.4)): ball(k, (x, 12.5, -1.6), mat("6BBF59", .8), P2, (1.6, .4, 1))
lf = mat("3DAA4B", .6)
for j in range(5):
    box((30, .75, .3), (0, 1.8 + j * 1.75, .1), mat("7C4C2E", .95), P2, .12); spikes([((-7 + i * .85 + .2 * (j % 2), 1.8 + j * 1.75, .22), (.5 * math.cos(a), .5 * math.sin(a), 1), .08, .6) for i in range(17) for a in (0, 1.6, 3.1, 4.7)], lf, P2, 4)
FAR, FF, FH = person(P2, "3A86FF", "straw"); [box((.12, .06, .62), (q * .2, -.4, .86), mat("8A4B2A", .7), FAR, .02) for q in (-1, 1)]; BADC = [pack(carrot(None, b, br, False)[0]) for b, br in ((.45, False), (-.5, False), (0, True), (.7, False))]
PILE2 = [inst(BADC[i % 4], P2) for i in range(16)]; ONE, ONEF = carrot(P2, .5); QM = [ball(.12, HIDE, mat("6EC6FF", .1, emit=.5), P2, seg=10) for i in range(3)]
# ---- 3 売れ残り ----
wall(P3, "B9C4D6", 8, .55); floor(P3, "7E8AA3"); CR = mat("C98B52", .8)
for z in (.35, .95): box((5.0, .1, .42), (0, -1.0, z), CR, P3, .03); box((5.0, .1, .42), (0, 1.0, z), CR, P3, .03); box((.1, 2.0, .42), (-2.45, 0, z), CR, P3, .03); box((.1, 2.0, .42), (2.45, 0, z), CR, P3, .03)
for q in (-1, 1): box((.16, .14, 1.3), (q * 2.4, -1.05, .65), WOOD2, P3, .03)
BAD = [carrot(P3, b, br) for b, br in ((.5, False), (0, True), (-.55, False), (.75, False), (0, True))]; PILE3 = [inst(BADC[(i * 3 + 1) % 4], P3) for i in range(26)]
# ---- 4 機械 ----
wall(P4, "FFC9DE", 8, .65); floor(P4, "E9A5C3"); MC = empty(parent=P4); m = mat("2EC4B6", .35, coat=.5); box((2.2, 1.7, 2.3), (0, 0, 1.75), m, MC, .16); box((1.5, .1, 1.0), (0, -.86, 2.1), mat("173B57", .2, coat=1), MC, .08); prism([(-1.1, .9), (1.1, .9), (.55, 0), (-.55, 0)], 1.2, (0, 0, 2.9), YEL, MC, .05); GEAR = [empty((q * .36, -.95, 2.1), MC) for q in (-1, 1)]; MCF = Face(MC, 0, -.9, 1.3, 1.1)
for g_, k in zip(GEAR, (1, .8)): cyl(.27 * k, .08, (0, 0, 0), GOLD, g_, .01, (math.pi / 2, 0, 0)); [box((.12, .08, .72 * k), (0, 0, 0), GOLD, g_, .01).__setattr__("rotation_euler", (0, a, 0)) for a in (0, math.pi / 3, 2 * math.pi / 3)]
box((8, 1.3, .24), (1.9, -.05, .6), DARK, P4, .1); [cyl(.2, 1.34, (-1.6 + i * .75, -.05, .3), STEEL, P4, .02, (math.pi / 2, 0, 0)) for i in range(10)]; IN = [carrot(P4, b, br) for b, br in ((.5, False), (0, True), (-.55, False), (.7, False))]; OUTM = [mini(P4) for i in range(9)]; PUFF = [ball(.25, HIDE, WHITE, P4, seg=14) for i in range(8)]
# ---- 5 電話 ----
wall(P5, "7CC6FE", 8, .65); floor(P5, "B9794A", .5); cyl(1.35, .14, (0, 0, 1.1), WOOD, P5, .04); cyl(.16, 1.1, (0, 0, .55), WOOD2, P5); PH = empty(parent=P5); prism([(-.75, 0), (.75, 0), (.5, .62), (-.5, .62)], .95, (0, 0, 0), RED, PH, .1); cyl(.27, .08, (0, -.5, .3), WHITE, PH, .02, (math.pi / 2 - .1, 0, 0)); [ball(.035, (.18 * math.cos(a), -.56, .3 + .18 * math.sin(a)), DARK, PH, seg=8) for a in [2 * math.pi * i / 8 for i in range(8)]]
RCV = empty(parent=P5); box((1.3, .3, .2), (0, 0, .12), RED, RCV, .09); [ball(.23, (q * .56, 0, 0), RED, RCV, (1, 1, .8)) for q in (-1, 1)]; F5, F5F, F5H = person(P5, "3A86FF", "straw"); [box((.12, .06, .62), (q * .2, -.4, .86), mat("8A4B2A", .7), F5, .02) for q in (-1, 1)]
BUB = empty(parent=P5); ball(1.55, (0, .3, 0), WHITE, BUB, (1.2, .12, .85), 40); [ball(a, p, WHITE, BUB, (1, .3, 1)) for a, p in ((.2, (-1.15, .2, -1.35)), (.12, (-1.5, .2, -1.7)))]; M5 = [mini(BUB) for i in range(3)]; RING = [prism([(0, 0), (.5, .12), (.5, -.12)], .06, HIDE, YEL, P5, .01) for i in range(6)]
# ---- 6 お店 ----
wall(P6, "FFE29A", 7, .65); floor(P6, "D9C7A8", .4); box((5.0, 1.4, .9), (0, .5, .45), mat("3DAA4B", .6), P6, .06); [box((5.0, 1.2, .12), (0, .9 + j * .7, 1.0 + j * .85), WOOD, P6, .04) for j in range(3)]; [box((5.0, .1, .85), (0, 1.5 + j * .7, 1.4 + j * .85), WOOD2, P6, .02) for j in range(3)]
for i in range(9): o = box((.6, 1.9, .1), (-2.4 + i * .6, 1.2, 5.0), mat("FF8420" if i % 2 == 0 else "FFF7EA", .6), P6, .02); o.rotation_euler = (.4, 0, 0)
MCOL = pack(mini(None)[0]); SHF = [inst(MCOL, P6) for i in range(21)]; HR = mini(P6); H6 = [mini(P6) for i in range(2)]; SHOP = [person(P6, c, h, k, g) for c, h, k, g in (("FF7FA5", None, "5B3A29", True), ("2EC4B6", "cap", "2F6BE6", False))]; SP = [star(parent=P6, k=.9) for i in range(10)]; HMS = [empty((0, 0, 0), HR[0])]

RAT_T = .3; ADULT = S[0] + D[0] * .62; CHOP = S[1] + D[1] * .3; MORPH = S[1] + D[1] * .72; HEAP = S[3] + D[3] * .12; RUN = S[4] + .05; RINGT = S[5] - 1.0; PICK = S[5] + D[5] * .3; WANT = S[5] + D[5] * .56; BACK = S[6] - .16; HOME = S[6] + D[6] * .5
json.dump(dict(adult=ADULT, chop=CHOP, morph=MORPH, heap=HEAP, run=RUN, ring=RINGT, pick=PICK, want=WANT, back=BACK, home=HOME), open(f"{W}/events.json", "w"))
C0 = ((0, 0, 1.75), (0, -9.4, 2.7)); SHOTS = [(0, 0, C0, ((0, 0, 1.75), (.4, -10.8, 3.0))), (S[1] - .16, 1, ((0, 0, 1.4), (-1.2, -11.6, 5.4)), ((0, 0, 1.4), (.4, -10.4, 4.6))), (S[2] - .16, 2, ((0, 0, 2.2), (-.8, -13.4, 3.6)), ((0, 0, 2.1), (.2, -12, 3.2))),
    (S[3] - .16, 3, ((0, 0, 2.0), (-1, -13.6, 5.4)), ((0, 0, 1.9), (.5, -11.8, 4.6))), (S[4] - .16, 4, ((0, 0, 2.4), (-.8, -14, 4.0)), ((.3, 0, 2.3), (.6, -12.8, 3.7))), (RINGT, 5, ((0, 0, 2.5), (0, -11.2, 3.4)), ((0, 0, 2.7), (0, -13.6, 3.7))),
    (BACK, 6, ((0, 0, 2.3), (-.8, -13.6, 4.2)), ((0, 0, 2.2), (0, -12.2, 3.8))), (HOME, 0, ((0, 0, 1.75), (.3, -11, 3.1)), C0)]
R4 = random.Random(5); RN = [R4.random() for _ in range(400)]
def heap(i, w=5): r = i % 13; x = (-2 + r) if r < 5 else (-1.5 + r - 5) if r < 9 else (-1 + r - 9) if r < 12 else 0; return x * w / 5, (0 if r < 5 else .55 if r < 9 else 1.05 if r < 12 else 1.5), .45 * (i // 13)
def update(t):
    n = shot(t, SHOTS); bg.inputs[1].default_value = (.5, .45, .6, .55, .5, .6, .5, .5)[n]
    if n in (0, 7):
        for k, (r, f, pc, ms) in enumerate(M0):
            x = (-1.45, 0, 1.45)[k]; y = (.35, -.25, .35)[k]; s = (1.55, 1.95, 1.55)[k]; a = ADULT + k * .1; e = ease(t, a, .22) if n == 0 else 1 - ease(t, END - .55, .25)
            put(r, (x, y, .5 + hop(t, .05 + k * .1, .35, .3) + hop(t, a, .4, .5) + (sum(hop(t, HOME + .15 + k * .12 + q * .55, .42, .4) for q in range(6)) if n else 0)), s, (0, .1 * math.sin(t * 5 + k), 0)); f.set(t, ph=k)
            v = t - a if n == 0 else -1; put(pc, (0, 0, 0) if v < 0 and e < .5 else (0, -2.6 * v, 2.2 * v - 4 * v * v) if 0 <= v < .8 else HIDE, None, (v * 9 if v > 0 else 0, 0, 0)); put(ms, (0, 0, 0) if e > .05 else HIDE, max(.01, e)); f.m[0].hide_render = f.m[1].hide_render = True
        put(RAT, (2.0, -1.6, .75), .9, (.3, .4 + .6 * math.sin(t * 16) * (t < ADULT), 0)) if n == 0 and t < ADULT else put(RAT, HIDE)
    if n == 1:
        c = t < CHOP; put(BIG, (-1.6, 0, .72) if c else HIDE, 1.32, (0, math.pi / 2, 0)); BIGF.set(t, ph=1); BIG.rotation_euler = (math.pi / 2 * 0, math.pi / 2, 0); g = ease(t, MORPH, .3)
        for i, e in enumerate(CH): x = (i - 1.5) * (.55 + .5 * ease(t, CHOP + i * .22, .25)); put(e, (x, 0, .72 + hop(t, CHOP + i * .22, .3, .25)) if not c and g < .5 else HIDE, 1.32 * (1 - .4 * g), (12 * g, 0, 0))
        j = cl((t - CHOP + .12) / .22 % 1) if CHOP - .12 < t < CHOP + .85 else 0; i = int(max(0, (t - CHOP + .12) / .22)); put(KN, ((min(i, 4) - 2) * .8, -.2, 1.1 + 1.3 * abs(math.cos(math.pi * j))) if t < CHOP + 1 and t > S[1] else HIDE, 1.1)
        for i, (r, f) in enumerate(M1): put(r, ((i - 1.5) * 1.15, -.2, .22 + hop(t, MORPH + .25 + i * .07, .4, .5) + hop(t, MORPH + .8 + i * .07, .4, .2)) if g >= .5 else HIDE, 1.45, (0, .08 * math.sin(t * 6 + i), 6.283 * ease(t, MORPH + .1, .4))); f.set(t, ph=i)
        for i, o in enumerate(PEEL): u = (t - MORPH - .02 * (i % 6)) / .7; a = i * 2.4; o.location = (1.6 * (RN[i] - .5) * 2 + math.cos(a) * 1.6 * u, math.sin(a) * u - .4, .9 + 3.2 * u * (.5 + RN[i + 40]) - 4 * u * u) if 0 < u < 1 else HIDE; o.rotation_euler = (u * 9, i, u * 7)
    if n == 2:
        put(FAR, (-1.15, -.6, .03 * abs(math.sin(t * 6))), 1.45, (0, .07 * math.sin(t * 3), .25)); FF.set(t, sad=True, ph=1); FH[0].location = (-.3, -.42, 1.75); FH[1].location = (.3, -.42, 1.75); put(ONE, (1.3, -1.5, .1 + hop(t, S[2] + .3, .4, .3)), .95, (0, .1 * math.sin(t * 4), 0)); ONEF.set(t, sad=True, ph=2)
        for i, o in enumerate(PILE2): x, z, y = heap(i, 2.9); put(o, (1.35 + x * .7, .25 + y, .3 + z * .75), .62, (0, 1.2 + 1.2 * (RN[i] - .5), (RN[i + 30] - .5) * 2))
        for i, o in enumerate(QM): u = (t * 1.1 + i / 3) % 1; put(o, (-.35 + .4 * u, -1.0, 2.7 + .6 * u - 1.4 * u * u), math.sin(math.pi * u) + .1)
    if n == 3:
        for i, o in enumerate(PILE3): x, z, y = heap(i, 4.2); a = S[3] - .3 + i * D[3] * .5 / 26; u = cl((t - a) / .35); put(o, (x, .5 - y * 1.0, .55 + z + 6 * (1 - u) ** 1.5) if u > 0 else HIDE, .72, (0, 1.4 + 1.4 * (RN[i] - .5), (RN[i + 30] - .5) * 2))
        for k, (r, f) in enumerate(BAD): a = S[3] + D[3] * .5 + k * .14; u = ease(t, a, .3); put(r, ((k - 2) * 1.0, -.72, -1.6 + 2.6 * u + .05 * math.sin(t * 5 + k)), .92, (0, .13 * math.sin(t * 5 + k * 1.3), 0)); f.set(t, sad=True, ph=k * .6)
    if n == 4:
        v = t - RUN; put(MC, (0, 0, .05 * abs(math.sin(t * 22))), (1 + .02 * math.sin(t * 25), 1, 1 - .02 * math.sin(t * 25)), (0, .015 * math.sin(t * 31), 0)); MCF.set(t, ph=1)
        for g_, q in zip(GEAR, (1, -1)): g_.rotation_euler = (0, q * t * 7, 0)
        for i, (r, f) in enumerate(IN): u = cl((v - i * .62) / .75); p = keyed(u, [(0, (-3.3, -.2, 4.6)), (.55, (-.3, -.2, 6.0)), (1, (0, 0, 3.4))]); put(r, p if 0 < u < 1 else HIDE, .8 * (1 - .35 * u), (0, -4 * u, 0)); f.set(t, sad=u < .4, ph=i)
        for i, (r, f) in enumerate(OUTM): x = .6 + (v - .6 - i * .38) * 1.45; put(r, (x, -.35, .73 + .22 * abs(math.sin(t * 8 + i))) if .6 < x < 4.6 else HIDE, 1.0, (0, .1 * math.sin(t * 8 + i), 0)); f.set(t, ph=i * .5)
        for i, o in enumerate(PUFF): u = (t * 1.2 + i / 8) % 1; put(o, ((-1.35 if i % 2 else 1.35) * (1 + .5 * u), .2, 2.6 + 1.6 * u), 1.3 * math.sin(math.pi * u))
    if n == 5:
        ring = t < PICK - .1; b = .16 * abs(math.sin(t * 26)) * ring * ((t - RINGT) % 1.0 < .7); put(PH, (0, -.1, 1.18 + b), 1.15, (0, .1 * math.sin(t * 40) * (b > 0), 0)); p = ease(t, PICK - .1, .25)
        fx = -3.6 + 2.15 * ease(t, S[5] - .2, .5); put(F5, (fx, -.2, .12 * abs(math.sin(t * 12)) * (t < PICK) + hop(t, WANT + .1, .4, .45) + hop(t, WANT + .6, .4, .35)), 1.35, (0, .05 * math.sin(t * 5), .35)); F5F.set(t, ph=1)
        put(RCV, mix((0, -.1, 1.93 + b * 1.5), (fx + .72, -.75, 1.95 + hop(t, WANT + .1, .4, .45) + hop(t, WANT + .6, .4, .35)), p), 1 + .0 * p, (0, 1.35 * p, 0)); w = back(t, WANT, .35); put(BUB, (.95, .6, 4.9), max(.001, w) * .98 if t > WANT else .001)
        for k, (r, f) in enumerate(M5): put(r, ((k - 1) * .95, -.15, -.72 + .18 * abs(math.sin(t * 7 + k))), 1.12, (0, .08 * math.sin(t * 7 + k), 0)); f.set(t, ph=k)
        for i, o in enumerate(RING): a = math.pi * (.1 + .16 * i); put(o, (1.35 * math.cos(a), -.3, 1.7 + 1.25 * math.sin(a)) if b > .03 else HIDE, 1, (0, -a, 0))
    if n == 6:
        for i, o in enumerate(SHF): j = i // 7; put(o, (-2.1 + (i % 7) * .7, .85 + j * .7, 1.06 + j * .85 + .12 * abs(math.sin(t * 6 + i * .5))), .62)
        for k, (o, f, h) in enumerate(SHOP): q = (-1, 1)[k]; put(o, (q * 1.75, -1.1, sum(hop(t, S[6] + .1 + k * .2 + z * .6, .42, .35) for z in range(5))), 1.15, (0, .06 * math.sin(t * 5), -q * -.35)); f.set(t, ph=k)
        put(HR[0], (0, -1.5, .1 + .25 * abs(math.sin(t * 6))), 1.7, (0, .1 * math.sin(t * 6), 0)); HR[1].set(t, ph=2)
        for k, (r, f) in enumerate(H6): put(r, HIDE)
        for i, o in enumerate(SP): u = ((t - BACK) * .8 + i / 10) % 1; put(o, (5.4 * (RN[i + 200] - .5), .2, 2.6 + 3.6 * RN[i + 240]), math.sin(math.pi * u), (0, t * 2 + i, 0))
run(update, dict(mid=at(0, (0, -.3, 3.0)), mc=at(4, (0, 0, 4.6)), far=at(2, (-1.1, -.6, 3.9)), bub=at(5, (.95, .6, 6.5)), ph=at(5, (0, 0, 3.4))))
