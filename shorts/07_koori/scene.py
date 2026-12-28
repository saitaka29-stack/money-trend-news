"""飲み物の氷：グラス → 凍った湖 → 船旅 → 砂浜で大失敗 → 酒場で無料の一杯 → グラス"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../common"))
from cast import *
P0, P1, P2, P3, P4 = [stage(i) for i in range(5)]
def glass(p, k=1, col="FF9A2E", lv=2.1):
    r = empty(parent=p); r.scale = (k,) * 3; g = alpha("DDF3FF", .16)
    tube([(0, 0, 1.3), (0, .12, 1.36), (0, 3.7, 1.58)], g, r, n=48, cap=False); tube([(0, 3.62, 1.56), (0, 3.7, 1.6), (0, 3.78, 1.56)], alpha("FFFFFF", .55), r, n=48, cap=False); cyl(1.32, .16, (0, 0, .08), alpha("EAF8FF", .5), r, .03)
    liq = tube([(0, .16, 1.27), (0, lv, 1.27 + .1 * lv)], mat(col, .12, coat=1, emit=.25), r, n=48); return r, liq
# ---- 0 グラス ----
wall(P0, "173B57", 6, .5); box((60, 12, .4), (0, 1, -.2), mat("8A4B2A", .35, coat=.5), P0, 0)
for z in (2.6, 6.2):
    box((14, .9, .16), (0, 5.2, z), WOOD2, P0, .03)
    for i in range(9):
        c = ("2EC4B6", "FF6B6B", "FFD166", "7A5CFF", "4CC9F0")[(i * 2 + int(z)) % 5]; cyl(.3, 1.2, (-4.4 + i * 1.1, 5.1, z + .7), mat(c, .2, coat=.6, emit=.35), P0, .06); cyl(.11, .6, (-4.4 + i * 1.1, 5.1, z + 1.55), mat(c, .2, coat=.6, emit=.35), P0, .03)
G0, _ = glass(P0); HERO, HF, HAT = icecube(P0, hat=True); I2, _ = icecube(P0, False); STRAW = cyl(.11, 5.2, (.95, .55, 3.1), RED, P0, .02, (0, .22, 0))
SPL = [ball(.09 + .03 * (i % 3), HIDE, mat("FFB75C", .1, coat=1, emit=.3), P0, seg=12) for i in range(14)]
# ---- 1 凍った湖 ----
wall(P1, "9FD4F5", 14, .75); floor(P1, "D3F0FF", .15)
for x, y, s in ((-6, 12, 4.5), (0, 13, 5.5), (6, 12, 4.2)): ball(s, (x, y, -1.6), WHITE, P1, (1.3, .5, 1))
for x, y, k in ((-4, 7, 1.2), (-2.6, 9, 1), (3.6, 7.5, 1.3), (5, 9, 1.1), (1.8, 10, .9), (-5.4, 5, 1)):
    cyl(.16 * k, .8, (x, y, .4), WOOD2, P1)
    for j in range(3):
        bpy.ops.mesh.primitive_cone_add(radius1=(1 - .22 * j) * k, depth=1.2 * k, location=(x, y, (1 + .7 * j) * k), vertices=24); fin(bpy.context.object, mat("2F7D5B", .7), P1)
    ball(.18 * k, (x, y, 3 * k), WHITE, P1)
box((3.6, 3.0, .04), (0, .1, .01), mat("1E5E96", .1, coat=1), P1, .02)
CUT = [(icecube(P1), (i - 1) * 1.12, (1 - j) * 1.1 + .1) for j in range(2) for i in range(3)]
MER, MF, MH = person(P1, "2F6BE6", "top"); SAW = empty(parent=P1); box((1.5, .05, .32), (.75, 0, 0), STEEL, SAW, .01); spikes([((.08 + i * .125, 0, -.15), (0, 0, -1), .06, .12) for i in range(12)], STEEL, SAW, 4); box((.2, .1, .5), (-.05, 0, 0), WOOD2, SAW, .04)
SNOW = [ball(.06, HIDE, WHITE, P1, seg=8) for i in range(40)]
# ---- 2 海と船 ----
wall(P2, "8FD3FF", 14, .75); WV = waves(P2, 8, y0=-4.35); SH = ship(P2); ball(.95, (0, 0, .95), mat("E2B878", .95), SH, (1.35, .75, .62))
DECK = [icecube(SH) for i in range(3)]; _x, _, _h = icecube(P2, False, True); _h.parent = DECK[1][0]; _x.location = HIDE
SUN = ball(1.2, (3.2, 13, 7.6), YEL, P2, seg=32); [cloud(P2, l, k) for l, k in (((-3.4, 12.5, 7.4), 1.2), ((1.5, 12.8, 5.2), .9), ((-5, 12.6, 4.6), 1))]
ISL = empty(parent=P2); ball(2.6, (0, 0, -.7), mat("F2D79B", .9), ISL, (1.3, .7, .5)); palm(ISL, (-.4, 0, .4), 1); palm(ISL, (.9, .3, .3), .75, -.5)
DUST = [box((.13, .13, .07), HIDE, mat(("E2B878", "D3A35F")[i % 2], .9), P2, .01) for i in range(60)]
# ---- 3 砂浜 ----
wall(P3, "7FD0F5", 14, .8); floor(P3, "F5DDA5", .9); box((60, 7, .1), (0, 11, .1), mat("2F9FE0", .2, coat=.5), P3, 0); palm(P3, (-3.4, 3, 0), 1.35, .9); palm(P3, (3.6, 4, 0), 1.2, -.9); ball(1.3, (0, 13, 9), YEL, P3, seg=32)
MELT = [icecube(P3) for i in range(3)]; PUD = [ball(1, HIDE, mat("8FD8FF", .05, coat=1, emit=.2), P3, seg=32) for i in range(3)]
ISLE = [person(P3, "FF6F59", None, "2B1D16", True), person(P3, "2EC4B6", "straw"), person(P3, "FFC145", None, "3A2418")]; MER3, MF3, _ = person(P3, "2F6BE6", "top")
DROP = [ball(.07, HIDE, mat("BFE8FF", .05, coat=1, emit=.4), P3, seg=10) for i in range(12)]
# ---- 4 酒場 ----
wall(P4, "7A3E2A", 6, .3); floor(P4, "5E3524"); box((9, 1.3, 1.3), (0, 0, .65), WOOD, P4, .06); box((9.4, 1.6, .16), (0, 0, 1.36), mat("D08B4E", .35, coat=.5), P4, .04)
for z in (4.4, 6.4):
    box((8, .8, .14), (0, 5, z), WOOD2, P4, .03)
    for i in range(7): c = ("2EC4B6", "FF6B6B", "FFD166", "7A5CFF", "4CC9F0")[(i + int(z)) % 5]; cyl(.26, 1.0, (-3 + i, 5, z + .57), mat(c, .2, coat=.6, emit=.35), P4, .05); cyl(.1, .5, (-3 + i, 5, z + 1.3), mat(c, .2, emit=.35), P4, .02)
for x in (-1.8, 1.8): line([(x, 1, 7.2), (x, 1, 12)], .03, DARK, P4); ball(.36, (x, 1, 7), GLOW, P4)
BAR, BF, BH = person(P4, "FFFFFF", None, "2B1D16"); box((.4, .1, .16), (0, -.42, .98), RED, BAR, .04); MER4, MF4, MH4 = person(P4, "2F6BE6", "top")
CUPS = [glass(P4, .3, c, 2.4)[0] for c in ("FF9A2E", "FF5D8F", "57C84D")]; FREE = [icecube(P4) for i in range(3)]
CUST = [person(P4, c, h, k, g) for c, h, k, g in (("2EC4B6", None, "5B3A29", True), ("FF7F50", "cap", "3A2A66", False), ("9B5DE5", None, "2B1D16", False))]
ST = [star(parent=P4, k=1.1) for i in range(12)]

SAIL = S[0] + D[0] * .4; HATT = S[0] + D[0] * .12; UP = S[1] + D[1] * .55; GO = S[2] + D[2] * .4; FLOP = S[3] + D[3] * .3; POUR = S[4] + D[4] * .42; SIP = S[5] - .62; WOW = S[5] + D[5] * .1; BACK = S[6] - .16; OUT = END - .3
json.dump(dict(sail=SAIL, hat=HATT, up=UP, go=GO, flop=FLOP, pour=POUR, sip=SIP, wow=WOW, back=BACK, out=OUT), open(f"{W}/events.json", "w"))
SHOTS = [(0, 0, ((0, 0, 2.5), (0, -12.5, 4.6)), ((0, 0, 2.5), (.5, -11.2, 4.2))), (SAIL, 2, ((0, 0, 2.2), (-1, -13.5, 3.2)), ((0, 0, 2.2), (.6, -12.4, 3.0))),
    (S[1] - .16, 1, ((-.25, 0, 1.9), (-1.6, -13.6, 6.2)), ((-.1, 0, 1.9), (.8, -12.6, 5.4))), (S[2] - .16, 2, ((0, 0, 1.9), (0, -10, 4.4)), ((.3, 0, 2.0), (0, -14.5, 4.2))),
    (S[3] - .16, 3, ((0, 0, 1.9), (-1, -13.6, 4.4)), ((0, 0, 1.6), (.6, -12.6, 3.6))), (S[4] - .16, 4, ((0, 0, 2.4), (-1, -12.6, 4.8)), ((0, 0, 2.3), (.3, -11.4, 4.2))),
    (SIP - .35, 4, ((0, 0, 2.4), (0, -12.4, 3.8)), ((0, 0, 2.5), (0, -11.2, 3.6))), (BACK, 0, ((0, 0, 2.5), (.6, -11.0, 4.0)), ((0, 0, 2.5), (0, -12.5, 4.6)))]
R4 = random.Random(3); RN = [R4.random() for _ in range(300)]
def update(t):
    n = shot(t, SHOTS); bg.inputs[1].default_value = (.45, .6, .65, .6, .7, .4, .4, .45)[n]
    # 0 グラスの氷：上から落ちて鳴る。最後はまた上へ跳ねて、冒頭につながる
    if n in (0, 7):
        z = 1.62 + 5.2 * (1 - cl((t + .1) / .3)) ** 1.3 if t < 1 else 1.62 + 5.4 * ease(t, OUT, .3) ** 1.5
        bob = .07 * math.sin(t * 5); put(HERO, (-.12, -.25, z + bob - hop(t, .2, .3, .28) + hop(t, S[6] + D[6] * .22, .4, .35)), 1.62, (.02, .1 * math.sin(t * 3.2) + .12 * math.exp(-t * 3) * math.sin(t * 24), .12 * math.sin(t * 2.1))); HF.set(t, ph=1)
        put(HAT, (0, 0, 1 + 3.2 * (1 - ease(t, HATT, .28))) if t < S[1] and t >= HATT - .02 or t > BACK and t < OUT else HIDE)
        put(I2, (.62, .62, 1.55 + .06 * math.sin(t * 4 + 2)), .95, (.2, .5, .5 + .1 * math.sin(t * 2)))
        for i, o in enumerate(SPL):
            u = (t - .16) / .55; a = i * 2.4; o.location = (math.cos(a) * (.5 + 1.3 * u), math.sin(a) * .8 * u - .5, 2.3 + (3.4 + i % 4) * u - 5.2 * u * u) if 0 < u < 1 else HIDE
    # 1 湖から切り出す
    if n == 2:
        s = t < UP; q = .32 * math.sin(t * 11) * s; put(MER, (-2.0, -1.0, hop(t, UP, .4, .35) + hop(t, UP + .6, .4, .3)), 1.15, (0, .08 * math.sin(t * 11) * s, .5)); MF.set(t, ph=2); put(SAW, (-1.4 + q, -1.3, .75), 1.15, (0, .4, .1))
        for k, ((c, f), x, y) in enumerate(CUT):
            u = back(t, UP + k * .11, .4); put(c, (x, y, -.93 + 1.05 * u + hop(t, UP + .45 + k * .11, .4, .45) + (.03 * math.sin(t * 13 + k) if s else 0)), 1.04); f.set(t, ph=k * .8)
        for i, o in enumerate(SNOW): o.location = (-4.5 + 9 * RN[i] + .3 * math.sin(t + i), -5 + 11 * RN[i + 50], 7 - (t * 1.3 + 7 * RN[i + 100]) % 7)
    # 2 船。0文目は航海中、2文目はおがくずをかけて島へ
    if n in (1, 3):
        first = n == 1; wave_move(WV, t); g = ease(t, GO, (S[3] - GO) * .8); x = -.5 + 1.2 * (t - SAIL) / 1.8 if first else -1.0 * g
        put(SH, (x, 1.1, .25 + .16 * math.sin(t * 2.6)), 1, (0, .06 * math.sin(t * 2.6 + 1), .05)); put(ISL, (9.5 - 6.4 * g, 5.2, .3) if not first else HIDE)
        for k, (c, f) in enumerate(DECK): put(c, ((k - 1) * .92, -.28, 1.06 + .05 * math.sin(t * 6 + k) + hop(t, GO + .1 + k * .1, .35, .2) * (not first) + hop(t, SAIL + .5 + k * .15, .35, .25) * first), .8 if k == 1 else .7, (0, .06 * math.sin(t * 4 + k), 0)); f.set(t, ph=k)
        put(_h, (0, 0, 1)); a = S[2] - .1
        for i, o in enumerate(DUST):
            u = (t - a - RN[i] * 1.0) / .5; tz = 1.2 + .5 * RN[i + 60]; o.location = HIDE if first or u < 0 else (x - 1.15 + 2.3 * RN[i + 120], .55 + .5 * RN[i + 180], max(tz + .25, 6.5 - 5 * u) + .16 * math.sin(t * 2.6)) if u < 1 or i % 2 == 0 and RN[i + 180] > .3 else HIDE; o.rotation_euler = (i + 5 * u * (u < 1), i * 2, 0)
    # 3 溶けていく
    if n == 4:
        m = ease(t, S[3] + .2, D[3] - .3)
        for k, (c, f) in enumerate(MELT):
            put(c, ((k - 1) * 1.35 + .15, -1.3, .02), (1.18 + .28 * m, 1.18 + .1 * m, 1.18 * (1 - .68 * m))); f.set(t, sad=t > FLOP - .4, ph=k); put(PUD[k], ((k - 1) * 1.35 + .15, -1.35, .0), (.01 + 1.05 * m, .01 + .85 * m, .03))
        for i, o in enumerate(DROP): u = (t * 1.3 + RN[i]) % 1; o.location = (((i % 3) - 1) * 1.35 + (RN[i + 9] - .5) * 1.1, -2.0, 1.1 * (1 - .6 * m) * (1 - u * u)) if m > .02 else HIDE
        for k, (o, f, _) in enumerate(ISLE): put(o, (-.55 + k * 1.45, 1.0 + .3 * (k == 1), 0), 1.12, (0, .1 * math.sin(t * 3 + k * 2), .16 * math.sin(t * 6 + k))); f.set(t, sad=t > FLOP - .3, ph=k + 1)
        put(MER3, (-2.05, .5, 0), 1.05, (0, .08 * math.sin(t * 12) * (t > FLOP), .3)); MF3.set(t, sad=t > FLOP - .3, ph=3)
    # 4 酒場：無料の氷 → ひと口 → 目が輝く
    if n in (5, 6):
        a = n == 5; g = [ease(t, POUR + k * .22, .32) for k in range(3)]
        for k in range(3):
            x = (k - 1) * 1.65; up = 0 if a else ease(t, SIP, .3) * (1 - ease(t, WOW + .1, .3)); put(CUPS[k], (x, -.35 - .5 * up, 1.44 + .55 * up), .3 * 1.08, (-.35 * up, 0, 0)); c, f = FREE[k]
            p = mix((-3.0 + k * .8, -.45, 1.44 + (k == 1) * 0), (x, -.42, 2.12), g[k]) if a else (x, -.42 - .5 * up, 2.12 + .55 * up); put(c, (p[0], p[1], p[2] + (1.1 * math.sin(math.pi * g[k]) if a else .03 * math.sin(t * 5 + k))), .68 - .1 * g[k], (0, 6.283 * g[k] if a else .1 * math.sin(t * 4 + k), 0)); f.set(t, ph=k)
        put(BAR, (1.0, 1.25, 1.25 + hop(t, POUR + .5, .4, .3)) if a else (0, 1.5, 1.2 + hop(t, WOW + .2, .4, .3)), 1.2); BF.set(t, ph=1); put(MER4, (-1.0, 1.25, 1.25 + hop(t, POUR, .4, .25)) if a else HIDE, 1.2); MF4.set(t, ph=2)
        for k, (o, f, h) in enumerate(CUST):
            j = 0 if a else sum(hop(t, WOW + .08 * k + q * .5, .42, .55) for q in range(6)); put(o, ((k - 1) * 1.75, 1.25, 1.42 + j) if not a else HIDE, 1.15, (.12 * (0 if a else ease(t, SIP, .3) * (1 - ease(t, WOW, .2))), 0, .1 * math.sin(t * 6 + k) * (t > WOW))); f.set(t, ph=k); 
        if not a: put(BAR, HIDE)
        for i, o in enumerate(ST):
            u = ((t - WOW) * .9 + i * .083) % 1; put(o, (-2.9 + 5.8 * RN[i + 30], 2.2, 3.4 + 3.0 * u) if t > WOW and not a else HIDE, 1.1 * math.sin(math.pi * u), (0, t * 2 + i, 0))
run(update, dict(ice=at(0, (0, -.8, 3.4)), ship=at(2, (0, .5, 3)), isl=at(2, (3, 4, 4.6)), q0=at(3, (-.55, 1, 2.5)), q1=at(3, (.9, 1.3, 2.7)), q2=at(3, (2.35, 1, 2.5)), free=at(4, (-2.1, -.4, 2.5)), cup=at(4, (0, -.4, 2.6))))
