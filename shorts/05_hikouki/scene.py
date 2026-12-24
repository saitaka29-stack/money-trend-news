"""屋根をはずした飛行機。座席のお客さんが、それぞれ違う値札を持っている"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../common"))
from kit import *

box((200, .3, 120), (0, 75, 20), mat("BFE8FF", .9, emit=.35), bevel=0)
SKY = mat("7CCBF5", .9, emit=.12); box((160, 160, .3), (0, 20, -9), SKY, bevel=0)
BODY, TRIM, FLOOR, SEATM, SH = mat("F7F9FC", .3, coat=.5), mat("FF6B4A", .35, coat=.4), mat("C5D3E6", .6), mat("3F6FD8", .5), mat("FFFFFF", .4)
SKIP = mat("9FB4D6", .5)
PLANE = empty()
def flat(pts, h, z, m, bevel=.1):
    """xy平面の形を高さhで立てる"""
    e = prism(pts, h, (0, 0, 0), m, PLANE, bevel); e.rotation_euler = (math.pi / 2, 0, 0); e.location = (0, 0, z); return e
# prism(x,z)を倒すと z→-y になるので、yは符号を反転して渡す
def hull(w, y0, y1, nose, n=14):
    p = [(w * math.cos(a), -(y0 - nose * math.sin(a))) for a in [math.pi * i / n for i in range(n + 1)]]
    return p + [(-w, -y1), (-w * .45, -(y1 + 3.2)), (w * .45, -(y1 + 3.2)), (w, -y1)]
flat(hull(2.95, -.6, 8.2, 2.5), 1.6, -.95, BODY, .3); flat(hull(2.98, -.6, 8.2, 2.53), .28, -.75, TRIM, .05)
flat([(x * .93, y * .985) for x, y in hull(2.95, -.6, 8.2, 2.4)], .1, -.12, FLOOR, .02)
for q in (-1, 1):
    box((.22, 9.0, 1.15), (q * 2.86, 3.9, .4), BODY, PLANE, .1)
    for j in range(6): box((.06, .62, .5), (q * 2.74, .2 + j * 1.5, .5), mat("9BE1FF", .2, emit=.4), PLANE, .1)
    flat([(q * 2.8, -2.6), (q * 2.8, -6.4), (q * 9.5, -8.8), (q * 9.5, -7.3)], .28, -.9, BODY, .1)
    cyl(.6, 1.7, (q * 5.0, 3.6, -1.2), TRIM, PLANE, .15, (math.pi / 2, 0, 0), 24)
    flat([(q * .5, -9.6), (q * .5, -11.2), (q * 3.8, -11.9), (q * 3.8, -11.0)], .2, .0, TRIM, .06)
e = prism([(0, 0), (1.9, 0), (2.4, 2.8), (1.5, 2.8)], .22, (0, 9.0, .1), TRIM, PLANE); e.rotation_euler = (0, 0, math.pi / 2)
for q in (-1, 1): box((.75, .1, .42), (q * .48, -2.72, .02), EYE, PLANE, .06).rotation_euler = (.5, 0, q * .12)
box((4.2, .12, .75), (0, -1.45, .25), BODY, PLANE, .06)

NR = 4; SX = (-1.92, -.86, .86, 1.92); DY = 2.0
rnd = random.Random(7); SHIRT = ["FF5A5F", "FFB400", "2EC4B6", "8338EC", "FF8FAB", "7BC950", "FF7F11", "3A86FF"]; HAIR = ["5B3A29", "2B2118", "8A4B2A", "22222A"]
PAIR = (0, 1)                                              # 最前列の左の2人
GREEN, YEL, REDT = mat("1FBF5B", .4, emit=.35), mat("FFB400", .4, emit=.35), mat("F0383E", .4, emit=.35); GRAY = mat("8C93A3", .5, emit=.2)
PR = [("¥12,000", GREEN), ("¥20,000", YEL), ("¥28,000", REDT), ("0円", GRAY)]
def card(parent, kinds):
    r = empty(parent=parent); c = {}
    for k in kinds:
        s, m = PR[k]; g = empty(parent=r); box((1.0, .08, .46), (0, 0, 0), m, g, .1); box((1.05, .05, .52), (0, .04, 0), SH, g, .1); text(s, .255 if k < 3 else .36, (0, -.06, 0), WHITE, g); c[k] = g
    return r, c
SEATS = []
for i in range(NR * 4):
    r_, c_ = divmod(i, 4); x, y = SX[c_], r_ * DY; e = empty((x, y, 0), PLANE)
    box((.86, .2, 1.35), (0, .5, .72), SEATM, e, .12); box((.86, .75, .3), (0, .1, .16), SEATM, e, .08); box((.6, .06, .3), (0, .4, 1.28), SKIP, e, .06)
    SEATS.append((x, y, e))
SF = [Face(SEATS[i][2], 0, .38, .86, 1.0) for i in range(NR * 4)]
KEEP = 2                                                    # 空席のまま飛ぶ席（最前列・通路の右）
LATE = [1, 6, 15]                                           # 直前に来る人の席
early = [0, 11, 5, 14, 8, 7]; mid = [3, 9, 12, 4, 10, 13]
KIND = {**{i: 0 for i in early}, **{i: 1 for i in mid}, **{i: 2 for i in LATE}}
P = {i: Person(SHIRT[i % 8], HAIR[(i * 3 + i // 4) % 4], parent=PLANE, k=.86) for i in range(NR * 4) if i != KEEP}
box((.2, .06, .34), (0, -.46, .62), mat("1D3557", .4), P[1].body, .02)     # 直前に来る人はネクタイ
CARD = {i: card(PLANE, (0, 1, 2, 3) if i == KEEP else (0, 1, 2)) for i in range(NR * 4)}
STAR = [cyl(.62, .05, (0, 0, 0), mat("FFE03A", .4, emit=1.0), PLANE, v=28) for _ in LATE]
CLOUD = []
for i in range(16):
    e = empty(); s = rnd.uniform(1.0, 1.9)
    for x, y, z, r in ((0, 0, 0, 1), (1.1, .1, -.15, .75), (-1.1, -.1, -.15, .7), (.4, .6, .1, .7)): ball(r * s, (x * s, y * s, z * s), mat("FFFFFF", .8, emit=.25), e, (1, 1, .7), 18)
    CLOUD.append((e, rnd.choice((-1, 1)) * rnd.uniform(5.5, 13), i / 16, rnd.uniform(-7.5, -4.5)))

area((-6, -7, 15), (0, 4, 0), 6, 1900, (1, .95, .88)); area((8, 2, 13), (0, 6, 0), 6, 1100, (.88, .94, 1)); area((0, 14, 12), (0, 6, 0), 6, 700, (1, .95, .9))

XM = (SX[0] + SX[1]) / 2; kx, ky = SEATS[KEEP][0], SEATS[KEEP][1]
C0 = ((XM, .1, 1.25), (XM, -6.3, 4.0)); WIDE = ((0, 2.0, 0), (0, -9.8, 12.6)); CK = ((kx, ky, .95), (kx + .3, ky - 6.0, 3.6)); ALL = ((0, 2.3, 0), (0, -7.5, 13.4))
FLY = S[2] + D[2] * .45; ZERO = S[2] + D[2] * .66; RESET = S[4] - .3; HOME = S[6] + D[6] * .34
MOVES = [(S[1] - .35, .9, WIDE), (S[2] - .1, .8, CK), (S[4] - .35, .8, ALL), (HOME, 1.1, C0)]
SIT = {}
for n, i in enumerate(early): SIT[i] = S[4] + .1 + n * .24
for n, i in enumerate(LATE): SIT[i] = S[4] + D[4] * .56 + n * .42
for n, i in enumerate(mid): SIT[i] = S[5] + .15 + n * .4
RSV = S[4] + D[4] * .42
json.dump(dict(fly=FLY, zero=ZERO, reset=RESET, home=HOME, rsv=RSV, sit=sorted(SIT.values()), late=[SIT[i] for i in LATE], keep=KEEP), open(f"{W}/events.json", "w"))
SPD = lambda t: t / END * 2 + .55 * ease(t, FLY, 1.0)          # 雲の流れ（ループでつながる）
OFFS = 1 - .55

def update(t):
    look(*cams(t, C0, MOVES)); q = ease(t, FLY - .1, .5) * (1 - ease(t, FLY + 1.0, .9))
    PLANE.location = (0, 0, .08 * math.sin(t * 2 * math.pi * 6 / END) + .7 * q); PLANE.rotation_euler = (-.10 * q, .012 * math.sin(t * 2 * math.pi * 4 / END), 0)
    ph = SPD(t) + .45 * ease(t, S[6], END - S[6])                 # 全体でちょうど3周
    for e, x, o, z in CLOUD:
        u = (o + ph) % 1; e.location = (x, -22 + 52 * u, z); g = min(1, u * 8, (1 - u) * 8); e.scale = (max(.01, g),) * 3
    for i, p in P.items():
        x, y, e = SEATS[i]; s = SIT[i]; out = ease(t, RESET + (i % 5) * .03, .35) if t < s - .01 else 1 - ease(t, s, .55)
        p.r.location = (x, y - .02, .28 + 4.2 * out) if out < .98 else HIDE; p.r.scale = (.86 * (1 - .5 * out),) * 3
        b = abs(math.sin((t if t < RESET else t - END) * math.pi / .6 + i)) * .05; p.body.location.z = b + hop(t, s + .5, .3, .22)
        look_ = 0
        if i in PAIR:                                        # 値札を見くらべる
            tt = t if t < S[4] else t - HOME
            if (t < S[1]) or t > HOME: look_ = (.5 if i == 0 else -.5) * ease(tt, .7, .3) * (1 - ease(tt, 2.6, .3))
        p.body.rotation_euler = (0, 0, look_); p.set(t, i == 1 and (.75 < t < S[1] or t > HOME + .9) and t < END - .35, i)
    for i, f in enumerate(SF): f.set(t, i == KEEP and (ZERO < t < RESET), i)
    for i, (r, c) in CARD.items():
        x, y, e = SEATS[i]; z = 2.12; show = 0; k = KIND.get(i, 1)
        if i == KEEP:
            k = 3 if ZERO < t < RESET else 1 if t < RESET else 0 if t < S[5] + .2 else (0, 1, 1, 2)[min(3, int((t - S[5] - .2) / .75))]
            show = ease(t, S[1] + .2, .3) * (1 - ease(t, HOME, .4)); z = 1.75 + hop(t, ZERO, .4, .5) - 1.0 * ease(t, S[3] + .55, .35) * (t < RESET); z += hop(t, S[5] + .95, .25, .2) + hop(t, S[5] + 2.45, .25, .2)
        elif t < RESET: show = 1 if i in PAIR and t < S[1] else (back(t, .15 + (i == 1) * .25, .25) if t < S[1] - .1 or i in PAIR else back(t, S[1] + .35 + (i * 7 % 16) * .06, .25)) if i in PAIR or t > S[1] else 0; show *= (1 - ease(t, RESET, .2)) * (1 if i in PAIR or t < S[2] or t > S[4] else 1 - ease(t, S[2], .3))
        elif t > SIT[i] + .4: show = back(t, SIT[i] + .4, .25)
        else:                                                # まだ売れていない席：値段は時期で変わる
            show = .82 * ease(t, RESET + .5, .3) * (0 if i in LATE and t > RSV else 1); k = 0 if t < S[4] + D[4] * .5 else 1; z = 1.55
        if i not in PAIR and i != KEEP: show *= 1 - ease(t, HOME + .2, .5)
        r.location = (x, y - .25, z); r.rotation_euler = (-.42 if t < S[1] - .1 or t > HOME + .5 else -.75, .05 * math.sin(t * 5 + i), .35 * ease(t, S[3] + .55, .35) * (i == KEEP and t < RESET)); r.scale = (max(.001, show * (1.0 if i != KEEP else 1.1)),) * 3
        for q_, g in c.items(): g.location = (0, 0, 0) if q_ == k else HIDE
    for n, o in enumerate(STAR):
        i = LATE[n]; x, y, e = SEATS[i]; g = back(t, RSV + n * .1, .25) * (1 - ease(t, SIT[i], .3)) if t > RSV else 0
        o.location = (x, y - .05, .42) if g > .01 else HIDE; o.scale = (g * (1 + .08 * math.sin(t * 10)),) * 2 + (1,)

run(update, dict(p0=lambda t: (SX[0], -.25, 2.6), p1=lambda t: (SX[1], -.25, 2.6), keep=(kx, ky, 2.5), late0=(SX[1], 0, 1.3), late1=(SX[2], DY, 1.3), late2=(SX[3], 3 * DY, 1.3)))
