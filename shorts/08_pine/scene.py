"""パイナップルのレンタル：王様 → 雪の温室 → お金持ち → 貸し出しの店 → パーティーと次の家 → 船で大量に到着 → 王様"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../common"))
from cast import *
P0, P1, P2, P3, P4, P5, P6 = [stage(i) for i in range(7)]
def curtains(p, col, y=5):
    m = mat(col, .75)
    for q in (-1, 1): [cyl(.34, 14, (q * (2.15 + i * .5), y + .12 * (i % 2), 6), m, p, 0, v=20) for i in range(8)]
    [ball(.95, (-3.6 + i * 1.44, y - .3, 8.4), m, p, (1, .45, .8)) for i in range(6)]
# ---- 0 王様 ----
wall(P0, "5B2A86", 6, .45); floor(P0, "7A2E3A", .7); curtains(P0, "B3203A")
cyl(1.5, .3, (0, 0, .15), GOLD, P0, .05); cyl(1.2, .9, (0, 0, .75), mat("FFF4E0", .3, coat=.6), P0, .06); box((2.0, 1.7, .4), (0, 0, 1.36), mat("8E1F4F", .7), P0, .16)
for x in (-1, 1):
    for y in (-.85, .85): ball(.11, (x, y, 1.3), GOLD, P0)
KING, KF, KC = pineapple(P0, crown=True); ADM = [person(P0, c, h, k, g) for c, h, k, g in (("2F6BE6", "top", "3B2A22", False), ("FF7FA5", None, "B0702F", True))]; FORK = empty(parent=P0)
box((.09, .06, 1.1), (0, 0, 0), STEEL, FORK, .02); box((.42, .06, .1), (0, 0, .58), STEEL, FORK, .02); [box((.07, .05, .42), (q * .165, 0, .8), STEEL, FORK, .01) for q in (-1, 0, 1)]
SP0 = [star(parent=P0, k=.8) for i in range(9)]
# ---- 1 雪の温室 ----
wall(P1, "7F9CC4", 14, .6); floor(P1, "EAF3FF", .8)
for x, k in ((-5, 4), (1, 5), (6, 4)): ball(k, (x, 12.5, -1.4), WHITE, P1, (1.4, .4, 1))
box((4.8, 3.4, .3), (0, .4, .1), mat("8C6A4F", .8), P1); GL = alpha("CFF1FF", .16); FR = mat("FFFFFF", .4)
for x in (-2.35, 0, 2.35): box((.1, .1, 3.2), (x, 2.05, 1.75), FR, P1, .02)
for x in (-2.35, 2.35): box((.12, .12, 3.2), (x, -1.2, 1.75), FR, P1, .02); box((.1, 3.3, .1), (x, .4, 3.35), FR, P1, .02); line([(x, -1.2, 3.35), (x * .0, -1.2, 4.9)], .06, FR, P1); line([(x, 2.05, 3.35), (0, 2.05, 4.9)], .06, FR, P1)
line([(0, -1.2, 4.9), (0, 2.05, 4.9)], .06, FR, P1); box((4.8, .1, .1), (0, -1.2, 3.35), FR, P1, .02); box((4.7, .04, 3.1), (0, 2.1, 1.75), GL, P1, 0)
box((4.9, .5, .25), (0, -1.25, .1), WHITE, P1, .1); cyl(.75, .7, (0, .2, .6), mat("C8643B", .7), P1, .05); cyl(.66, .1, (0, .2, .95), mat("5A3A28", .9), P1); BABY, BBF = pineapple(P1)
STOVE = box((.8, .7, .9), (1.7, 1.2, .7), DARK, P1, .08); FIRE = box((.45, .06, .4), (1.7, .84, .65), mat("FF7A1A", .4, emit=2.5), P1, .05); cyl(.13, 3.4, (1.7, 1.4, 2.8), DARK, P1)
GARD = [person(P1, c, h, k) for c, h, k in (("3DAA4B", "straw", "4A3226"), ("B5763A", "cap", "6B4A35"))]; SNOW = [ball(.07, HIDE, WHITE, P1, seg=8) for i in range(46)]; SWEAT = [ball(.06, HIDE, mat("6EC6FF", .1, emit=.5), P1, seg=8) for i in range(6)]
# ---- 2 お金持ち ----
wall(P2, "1F6F78", 7, .45); floor(P2, "3A2E4F", .3); box((3.2, 16, .06), (0, 2, .02), mat("B3203A", .8), P2, 0)
for x in (-2.7, 2.7): box((.12, .12, 2.4), (x, 6.6, 5.2), GOLD, P2); box((2.0, .1, 2.6), (x * .78, 6.8, 5.2), GOLD, P2, .08); box((1.7, .12, 2.3), (x * .78, 6.75, 5.2), mat("F0D9B5", .8, emit=.2), P2, .03)
RICH, RF, RH = person(P2, "7B2CBF", "top"); PR, PRF, PRC = pineapple(P2, crown=True); cyl(.55, .1, (0, 0, -.04), GOLD, PR, .03)
BOW = [person(P2, c, h, k, g) for c, h, k, g in (("2F6BE6", None, "4A3226", False), ("FF7FA5", None, "B0702F", True), ("2EC4B6", None, "2B1D16", False), ("FFB703", "cap", "6B4A35", False))]; SP2 = [star(parent=P2, k=1) for i in range(12)]
# ---- 3 貸し出しの店（夜） ----
wall(P3, "1B2450", 9, .5); floor(P3, "4B5578"); MOON = ball(.9, (2.2, 8.4, 8), mat("FFF3B0", .5, emit=1.4), P3, seg=32); [ball(.06, (-4.5 + 9 * ((i * 37 % 23) / 23), 8.7, 5 + 5.5 * ((i * 17 % 19) / 19)), GLOW, P3, seg=8) for i in range(22)]
box((4.9, 1.1, 1.1), (0, .4, .55), WOOD, P3, .06); box((5.1, 1.3, .14), (0, .4, 1.15), mat("D08B4E", .4), P3, .04); box((4.9, .2, 4.4), (0, 2.9, 2.2), mat("6B4430", .8), P3, .03); box((4.5, .7, .12), (0, 2.5, 2.75), WOOD2, P3, .03)
for x in (-2.35, 2.35): cyl(.08, 4.1, (x, -.3, 2.05), WHITE, P3)
for i in range(9): o = box((.56, 2.4, .1), (-2.24 + i * .56, .9, 4.35), mat("E5383B" if i % 2 == 0 else "FFF7EA", .6), P3, .02); o.rotation_euler = (.35, 0, 0)
SHELF = [pineapple(P3) for i in range(3)]; RENT, RNF = pineapple(P3); KEEP, KPF, _ = person(P3, "3DAA4B", "cap", "2F7D3A"); BUY, BYF, _ = person(P3, "FF7FA5", None, "B0702F", True); COIN = [cyl(.2, .07, HIDE, GOLD, P3, .02, (math.pi / 2, 0, 0)) for i in range(4)]
# ---- 4 パーティー ----
wall(P4, "6A1B4D", 7, .5); floor(P4, "D9A25F", .35); box((4.6, 1.8, .16), (0, .2, 1.1), WHITE, P4, .06); box((4.4, 1.6, 1.05), (0, .2, .54), mat("F3E9FF", .8), P4, .08); cyl(.75, .1, (0, .1, 1.23), GOLD, P4, .03); STAR, STF, STC = pineapple(P4, crown=True)
line([(0, 1.5, 7.0), (0, 1.5, 14)], .04, GOLD, P4); [(ball(.19, (1.7 * math.cos(a), 1.5 + .7 * math.sin(a), 6.9), GLOW, P4), line([(0, 1.5, 7.2), (1.7 * math.cos(a), 1.5 + .7 * math.sin(a), 6.7)], .04, GOLD, P4)) for a in [2 * math.pi * i / 8 for i in range(8)]]
for i in range(9): prism([(-.3, 0), (.3, 0), (0, -.6)], .04, (-3.6 + i * .9, 5, 6.3 - .35 * math.sin(math.pi * i / 8)), mat(("FFD166", "2EC4B6", "FF6B6B")[i % 3], .6, emit=.4), P4, 0)
GUE = [person(P4, c, h, k, g) for c, h, k, g in (("2F6BE6", "top", "3B2A22", False), ("FFB703", None, "B0702F", True), ("2EC4B6", None, "2B1D16", False), ("FF7FA5", None, "6B4A35", True))]; SP4 = [star(parent=P4, k=.9) for i in range(10)]
# ---- 5 夜の町を荷車で次の家へ ----
wall(P5, "2A3370", 12, .55); floor(P5, "56608A"); box((60, 3.2, .04), (0, -.8, .02), mat("8C93B5", .8), P5, 0); ball(1, (-2.4, 11, 9), mat("FFF3B0", .5, emit=1.4), P5, seg=32); TOWN = empty(parent=P5)
for i in range(7):
    h = 3.6 + (i % 3) * .7; x = i * 3.5; box((2.9, 2.4, h), (x, 4, h / 2), mat(("F2B8A0", "BFD3EE", "F6DFA0")[i % 3], .8), TOWN, .05); prism([(-1.75, 0), (1.75, 0), (0, 1.4)], 2.8, (x, 4, h), mat(("8C4A5E", "4A5C8C", "A65E3A")[i % 3], .7), TOWN)
    [box((.55, .08, .7), (x + q * .75, 2.78, h - 1.0), YEL, TOWN, .03) for q in (-1, 1)]; box((.75, .08, 1.35), (x, 2.78, .68), WOOD2, TOWN, .04)
CART = empty(parent=P5); box((2.2, 1.3, .2), (0, 0, .85), WOOD, CART, .05); box((2.2, .1, .35), (0, -.65, 1.05), WOOD2, CART, .03); line([(1.1, 0, .9), (2.2, 0, 1.0)], .06, WOOD2, CART); WH = []
for x in (-.65, .65):
    for y in (-.76, .76):
        w = empty((x, y, .48), CART); cyl(.48, .1, (0, 0, 0), WOOD2, w, .02, (math.pi / 2, 0, 0)); [box((.08, .14, .8), (0, 0, 0), mat("E9BE5B", .6), w, .01).__setattr__("rotation_euler", (0, a, 0)) for a in (0, math.pi / 2)]; WH.append(w)
RIDE, RDF, RDC = pineapple(CART, crown=True); PULL, PLF, _ = person(P5, "3DAA4B", "cap", "2F7D3A")
# ---- 6 船でたくさん届く ----
wall(P6, "FFD9A0", 14, .7); WV = waves(P6, 6, y0=1.6); box((60, 14, 1.0), (0, -5.6, -.35), mat("B7A48C", .8), P6, .05); SHIP = ship(P6, True); [cloud(P6, l, k) for l, k in (((-3, 12.6, 8), 1), ((3, 12.7, 9.4), 1.2))]
SMK = [ball(.3, HIDE, mat("F4F4F8", .9, emit=.3), P6, seg=16) for i in range(10)]; K6, K6F, K6C = pineapple(P6, crown=True); PC = pack(pineapple(None)[0]); PILE = [inst(PC, P6) for i in range(34)]
BUY6 = [person(P6, c, h, k, g) for c, h, k, g in (("2F6BE6", "top", "3B2A22", False), ("FFB703", None, "B0702F", True))]

FORKT = S[0] + D[0] * .28; TAG = S[0] + D[0] * .55; GROW = S[1] + D[1] * .3; SHOW = S[2] + .1; HAND = S[3] + D[3] * .5; NEXT = S[4] + D[4] * .66; ARR = S[5] - .75; POUR = S[5] + D[5] * .12; FALL = S[5] + D[5] * .66; BACK = S[6] - .16; CROWN = S[6] + D[6] * .55
json.dump(dict(fork=FORKT, tag=TAG, grow=GROW, show=SHOW, hand=HAND, next=NEXT, arr=ARR, pour=POUR, fall=FALL, back=BACK, crown=CROWN), open(f"{W}/events.json", "w"))
SHOTS = [(0, 0, ((0, 0, 2.9), (0, -12.2, 3.8)), ((0, 0, 2.9), (.5, -13.4, 4.1))), (S[1] - .16, 1, ((0, 0, 2.3), (-1.4, -14.6, 4.2)), ((0, 0, 2.2), (.6, -12.6, 3.8))),
    (S[2] - .16, 2, ((0, 0, 2.2), (0, -11.8, 3.0)), ((0, 0, 2.2), (0, -14.0, 4.2))), (S[3] - .16, 3, ((0, 0, 2.4), (-.9, -13.6, 3.8)), ((0, 0, 2.3), (.4, -12.4, 3.5))),
    (S[4] - .16, 4, ((0, 0, 2.6), (.6, -13.8, 4.4)), ((0, 0, 2.5), (-.4, -12.2, 4.0))), (NEXT, 5, ((0, 0, 2.2), (0, -13.6, 3.2)), ((0, 0, 2.2), (0, -12.8, 3.2))),
    (ARR, 6, ((0, 0, 2.4), (-.6, -14.4, 5.4)), ((0, 0, 2.3), (.3, -13.2, 5.0))), (BACK, 0, ((0, 0, 2.9), (.8, -13.2, 4.2)), ((0, 0, 2.9), (0, -12.2, 3.8)))]
R4 = random.Random(8); RN = [R4.random() for _ in range(400)]
def twinkle(L, t, a, b, w=5.4, z0=2.2, h=4.0, y=1.6):
    for i, o in enumerate(L): u = ((t - a) * .7 + i / len(L)) % 1; put(o, (w * (RN[i + 200] - .5), y, z0 + h * RN[i + 240]) if a < t < b else HIDE, math.sin(math.pi * u), (0, t * 2 + i, 0))
def update(t):
    n = shot(t, SHOTS); bg.inputs[1].default_value = (.45, .6, .5, .4, .5, .42, .65, .45)[n]
    if n in (0, 7):
        e = ease(t, CROWN, .3) if n else 1; put(KING, (0, 0, 1.5 + hop(t, FORKT + .35, .4, .4) + hop(t, TAG, .4, .25) + (hop(t, CROWN + .25, .4, .4) + hop(t, S[6] + .1, .4, .2)) * (n == 7)), 1.18, (0, .05 * math.sin(t * 4), .16 * math.sin(t * 2.2) + 6.283 * ease(t, TAG, .5))); KF.set(t, sad=n == 0 and FORKT < t < TAG - .1, ph=1)
        put(KC, (0, 0, 2.02 + .35 + 3 * (1 - e)))
        for k, (o, f, _) in enumerate(ADM): q = (-1, 1)[k]; put(o, (q * 2.05, -.55, hop(t, .25 + k * .15, .4, .25) + hop(t, TAG + .4 + k * .1, .4, .3) + hop(t, CROWN + .4 + k * .1, .4, .4)), 1.12, (0, 0, -q * -.4)); f.set(t, ph=2 + k)
        g = ease(t, FORKT, .3) * (1 - ease(t, TAG - .15, .25)); put(FORK, (-1.5 + .55 * g, -1.0, 1.1 + 1.0 * g) if n == 0 and g > .01 else HIDE, 1.1, (0, 1.0, 0)); twinkle(SP0, t, 0 if n == 0 else CROWN, END + 1)
    if n == 1:
        g = .25 + .5 * ease(t, GROW, D[1] * .55); put(BABY, (0, .2, .95 + .03 * math.sin(t * 6)), g, (0, .06 * math.sin(t * 4), 0)); BBF.set(t, ph=1); FIRE.scale = (1 + .1 * math.sin(t * 17), 1, 1 + .15 * math.sin(t * 13))
        for k, (o, f, h) in enumerate(GARD): q = (-1, 1)[k]; put(o, (q * 1.55, -.5, .22 + .07 * abs(math.sin(t * 7 + k))), 1.05, (0, .1 * math.sin(t * 7 + k), -q * -.5)); f.set(t, sad=t < GROW, ph=k + 1)
        for i, o in enumerate(SNOW): o.location = (-4.5 + 9 * RN[i] + .3 * math.sin(t + i), (-3.4 if i % 5 == 0 else 2.6) + 5 * RN[i + 50], 9 - (t * 1.4 + 9 * RN[i + 100]) % 9)
        for i, o in enumerate(SWEAT): u = (t * 1.6 + i / 6) % 1; q = (-1, 1)[i % 2]; o.location = (q * (1.55 + .7 * u), -.8, 2.0 + .8 * u - 1.6 * u * u)
    if n == 2:
        u = back(t, SHOW, .4); put(RICH, (0, .3, hop(t, SHOW + .2, .4, .2)), 1.35, (0, .04 * math.sin(t * 4), 0)); RF.set(t, ph=1); put(PR, (0, -.55, 1.15 + 2.55 * u + .05 * math.sin(t * 4)), .78, (0, .06 * math.sin(t * 3), .4 * math.sin(t * 2))); PRF.set(t, ph=2); put(PRC, (0, 0, 2.38))
        for q, h in zip((-1, 1), RH): h.location = (q * (.56 - .16 * u), -.14 - .3 * u, .78 + 1.05 * u)
        PR.location = (0, 1.3 - 1.05 * u, 1.35 * 2.45 * u + .05 * math.sin(t * 4) + .15)
        for k, (o, f, _) in enumerate(BOW): b = .55 * max(0, math.sin(t * 5 - k * .5)); x = (-2.3, -1.45, 1.45, 2.3)[k]; put(o, (x, (-.2, -1.1, -1.1, -.2)[k], 0), .92, (b * .5, 0, (.9 if x < 0 else -.9))); f.set(t, ph=k)
        twinkle(SP2, t, SHOW + .3, S[3], 5.6, 3, 4, 1.2)
    if n == 3:
        for k, (o, f) in enumerate(SHELF): put(o, ((k - 1) * 1.45, 2.4, 2.8 + hop(t, S[3] + .15 * k, .35, .15)), .5, (0, .05 * math.sin(t * 4 + k), 0)); f.set(t, ph=k)
        g = ease(t, HAND, .5); put(RENT, (-.55 + .95 * g, -.25 - .75 * g, 1.22 - .1 * g + .9 * math.sin(math.pi * g)), .62, (0, .05 * math.sin(t * 5), 6.283 * g)); RNF.set(t, ph=1)
        put(KEEP, (-1.05, 1.35, .75 + hop(t, HAND - .1, .4, .25)), 1.12); KPF.set(t, ph=3); put(BUY, (1.5, -1.05, hop(t, HAND + .5, .4, .4) + hop(t, HAND + .95, .4, .3)), 1.15, (0, 0, -.55)); BYF.set(t, ph=2)
        for i, o in enumerate(COIN): u = cl((t - HAND + .35 - i * .09) / .4); o.location = mix((1.0, -1.3, 1.3), (-.9, .1, 1.35), u) if 0 < u < 1 else HIDE; o.location.z += 1.0 * math.sin(math.pi * u)
    if n == 4:
        put(STAR, (0, .1, 1.28 + .12 * abs(math.sin(t * 6))), .98, (0, .06 * math.sin(t * 6), t * 1.0 % 6.283 if False else .5 * math.sin(t * 2.5))); STF.set(t, ph=1); put(STC, (0, 0, 2.37))
        for k, (o, f, h) in enumerate(GUE): x, y = ((-1.95, .9), (-1.5, -1.2), (1.5, -1.2), (1.95, .9))[k]; put(o, (x, y, .5 * abs(math.sin(t * 6 + k * .8)) * .7), 1.0, (0, .1 * math.sin(t * 6 + k), .7 if x < 0 else -.7)); f.set(t, ph=k)
        twinkle(SP4, t, S[4] - .2, NEXT, 5.6, 3, 3)
    if n == 5:
        v = t - NEXT; TOWN.location.x = -3 - v * 4.2; put(CART, (-.55, -.8, .05 * abs(math.sin(t * 13))), 1); put(RIDE, (-.05, 0, .95), .92, (0, .06 * math.sin(t * 9), .2)); RDF.set(t, ph=1); put(RDC, (0, 0, 2.37)); put(PULL, (1.95, -.8, .16 * abs(math.sin(t * 11))), 1.05, (0, .18, .5)); PLF.set(t, ph=2)
        for w in WH: w.rotation_euler = (0, v * 8, 0)
    if n == 6:
        wave_move(WV, t, -.55); g = ease(t, ARR - .3, 1.3); put(SHIP, (-5.5 + 5.6 * g, 3.4, .7 + .08 * math.sin(t * 3)), 1.35, (0, .03 * math.sin(t * 3), 0))
        for i, o in enumerate(SMK): u = (t * .7 + i / 10) % 1; put(o, (-5.5 + 5.6 * g + (-2.0 if i % 2 else -1.0) - 1.3 * u, 3.8, 4.8 + 2.4 * u), .5 + 1.7 * u)
        for i, o in enumerate(PILE):
            r = i % 17; x = (-2.55 + (r % 6) * 1.02) if r < 6 else (-2.05 + ((r - 6) % 5) * 1.02) if r < 11 else (-1.5 + ((r - 11) % 4) * 1.0); z = .15 + (0 if r < 6 else .75 if r < 11 else 1.45); y = .55 if i < 17 else 1.3; a0 = POUR + i * (S[6] - POUR - .75) / 34; u = cl((t - a0) / .4)
            put(o, (x + (y > 1) * .3, y, z + 7 * (1 - u) ** 1.5 + hop(t, a0 + .4, .25, .15)) if u > 0 else HIDE, .56, (0, (RN[i] - .5) * .5, (RN[i + 40] - .5) * .9))
        f = t > FALL; put(K6, (0, -1.7, .15 + hop(t, POUR + .3, .35, .25)), .98, (0, .05 * math.sin(t * 4) + (.12 * math.sin(t * 9) if POUR < t < FALL else 0), 0)); K6F.set(t, sad=t > POUR + .3, ph=1); v = t - FALL
        put(K6C, (0, 0, 2.37) if not f else (1.25 * min(1, v / .5) + .1, -.7 * min(1, v / .5), max(.1, 2.37 + 1.6 * v - 9 * v * v)), None, (0, 0 if not f else min(1.75, v * 4), 0))
        for k, (o, fc, _) in enumerate(BUY6): q = (-1, 1)[k]; put(o, (q * 2.0, -1.6, hop(t, S[5] + D[5] * .3 + k * .2, .4, .3) + .06 * abs(math.sin(t * 6 + k))), 1.0, (0, 0, (.3 if q < 0 else -.3) + q * 2.4 * ease(t, FALL - .2, .4))); fc.set(t, ph=k)
run(update, dict(king=at(0, (0, -.8, 5.6)), p5=at(5, (0, 0, 4)), rent=at(3, (0, 0, 3.4)), k6=at(6, (0, -1.7, 3.9)), door=at(5, (0, 3, 3))))
