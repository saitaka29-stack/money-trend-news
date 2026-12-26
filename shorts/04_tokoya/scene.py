"""10分カットのお店のジオラマ。いらない物が空へ飛んでいき、イスとハサミと吸い取り機だけが残る"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../common"))
from kit import *

FL, WALL, SH = mat("FFF3DF", .4, coat=.3), mat("8EDCD2", .8), mat("FFFFFF", .35, coat=.3)
RED, BLU, STEEL, NAVY = mat("FF5252", .35, coat=.4), mat("2F7BF6", .35, coat=.4), mat("D3D9E2", .22, .9), mat("22304F", .5)
box((80, 80, .3), (0, 5, -.75), mat("FFC24A", .9), bevel=0); box((60, .2, 60), (0, 14, 8), mat("FFD25E", .9, emit=.4), bevel=0)
cyl(4.3, .5, (0, .3, -.25), FL, bevel=.12, v=72); cyl(4.45, .3, (0, .3, -.5), mat("F08A3C", .5), bevel=.1, v=72)
for i in range(-4, 5):
    h = math.sqrt(max(0, 4.1 ** 2 - (i * .9) ** 2)); box((.03, 2 * h, .01), (i * .9, .3, .003), mat("EBD9B8", .6), bevel=0); box((2 * h, .03, .01), (0, .3 + i * .9, .003), mat("EBD9B8", .6), bevel=0)
box((6.4, .3, 6.4), (0, 2.9, 3.2), WALL, bevel=.12); box((6.6, .5, .3), (0, 2.85, 6.4), SH)
torus(1.28, .13, (0, 2.6, 3.0), SH).scale = (1, 1.25, 1); cyl(1.25, .08, (0, 2.66, 3.0), mat("CFF3FF", .25, emit=.25), rot=(math.pi / 2, 0, 0)).scale = (1, 1.25, 1)
# 時計（10分ごとに針が進む）
CLK = empty((-2.1, 2.55, 5.0)); cyl(.78, .2, (0, 0, 0), RED, CLK, rot=(math.pi / 2, 0, 0), bevel=.05); cyl(.65, .06, (0, -.12, 0), SH, CLK, rot=(math.pi / 2, 0, 0))
for i in range(12): a = i * math.pi / 6; box((.05, .03, .12 if i % 3 else .18), (.53 * math.sin(a), -.16, .53 * math.cos(a)), NAVY, CLK, 0).rotation_euler = (0, a, 0)
HAND = empty((0, -.18, 0), CLK); box((.08, .04, .5), (0, 0, .22), RED, HAND, .02); cyl(.08, .06, (0, -.2, 0), NAVY, CLK, rot=(math.pi / 2, 0, 0))
# サインポール
POLE = empty((2.5, 2.35, 4.2)); cyl(.3, 1.9, (0, 0, 0), SH, POLE)
for z in (-1.05, 1.05): cyl(.38, .24, (0, 0, z), STEEL, POLE, .05)
for j, m in enumerate((RED, BLU)):
    line([(.31 * math.cos(u * .5 + j * math.pi), .31 * math.sin(u * .5 + j * math.pi), -.92 + u * .0615) for u in range(31)], .075, m, POLE)
# イス
cyl(.75, .14, (0, .1, .08), STEEL, bevel=.05); cyl(.17, .8, (0, .1, .5), STEEL)
box((1.55, 1.3, .3), (0, 0, .95), RED, bevel=.12); box((1.45, .3, 1.5), (0, .72, 1.75), RED, bevel=.13)
for q in (-1, 1): box((.2, 1.1, .16), (q * .88, -.02, 1.42), NAVY, bevel=.06); box((.12, .12, .4), (q * .88, .2, 1.2), STEEL)

# 主役のお客さん（髪がばくはつ）
HZ = 2.78; MAN = empty(); HAIR = mat("6A3B22", .65)
ball(.86, (0, 0, 1.62), mat("BFE9FF", .5), MAN, (1, .82, .85), 32); ball(.62, (0, 0, HZ), mat("FFCF9E", .5), MAN, seg=36)
ball(.655, (0, .1, HZ + .13), HAIR, MAN, (1, .96, .95), 36); MF = Face(MAN, 0, -.575, HZ - .1, 1.45)
random.seed(8); CH = []
n = 46
for i in range(n):                                            # 球面にほぼ均等に散らす
    z = 1 - 2 * (i + .5) / n; a = i * 2.39996; r = math.sqrt(1 - z * z); d = Vector((r * math.cos(a), r * math.sin(a), z))
    if d.z < -.45 or (d.y < -.38 and d.z < .42): continue
    s = random.uniform(.27, .4); o = ball(s, (0, 0, 0), HAIR, seg=18)
    CH.append((o, d, random.uniform(.0, 1), (random.uniform(-1.9, 1.9), random.uniform(-1.9, -.9), .14)))
CH.sort(key=lambda c: -c[1].x + .3 * c[2])

# ハサミくん
SCI = empty(); ARM = []
for q in (-1, 1):
    e = empty((0, q * .03, 0), SCI); ARM.append(e)
    prism([(-1.55, .02), (-1.2, -.12), (0, -.17), (.12, 0), (0, .13)] if q < 0 else [(-1.55, -.02), (0, -.13), (.12, 0), (0, .17), (-1.2, .12)], .06, (0, 0, 0), STEEL, e, .015)
    box((.6, .1, .14), (.35, 0, 0), BLU, e, .05); torus(.27, .085, (.86, 0, q * -.06), BLU, e)
cyl(.36, .2, (0, -.1, 0), mat("FFC21A", .35, coat=.4), SCI, rot=(math.pi / 2, 0, 0), bevel=.06); SF = Face(SCI, 0, -.23, .03, .8)

# 吸い取り機くん
VAC = empty(); GRN = mat("35C46A", .35, coat=.4)
box((1.15, 1.0, 1.25), (0, 0, .78), GRN, VAC, .25); box((1.17, 1.02, .2), (0, 0, .4), SH, VAC, .06); VF = Face(VAC, 0, -.53, .95, 1.2)
for x in (-.38, .38):
    for y in (-.3, .3): cyl(.16, .14, (x, y, .16), NAVY, VAC, rot=(0, math.pi / 2, 0), bevel=.03)
HOSE = [ball(.15, (0, 0, 0), NAVY, seg=14) for _ in range(22)]; NOZ = empty(); cyl(.3, .4, (0, 0, 0), GRN, NOZ, .06); cyl(.24, .06, (0, 0, -.2), EYE, NOZ)

# やめる物：シャンプー台・予約帳・雑誌
def sink():
    r = empty(); box((1.1, .9, .9), (0, .1, .45), SH, r, .1); ball(.68, (0, 0, 1.08), SH, r, (1.1, .95, .5)); ball(.55, (0, -.03, 1.27), mat("7FD6FF", .15, emit=.2), r, (1.1, .95, .3))
    line([(0, .55, 1.2), (0, .55, 1.95), (0, .4, 2.1), (0, .1, 2.1), (0, 0, 1.95)], .07, STEEL, r); cyl(.17, .12, (0, 0, 1.9), STEEL, r)
    for i in range(7): ball(.13 + .05 * (i % 3), (-.45 + i * .15, -.25 + .12 * (i % 2), 1.4), WHITE, r, seg=14)
    return r, Face(r, 0, -.4, .55, 1.2)
def book():
    r0 = empty(); box((1.0, .8, 1.35), (0, .1, .68), mat("F08A3C", .5), r0, .1); r = empty((0, 0, 1.3), r0); box((1.25, .3, 1.5), (0, 0, .85), BLU, r, .06); box((1.15, .24, 1.4), (.05, -.0, .85), SH, r, .03); box((1.25, .06, 1.5), (0, -.17, .85), BLU, r, .03)
    box((.95, .03, .42), (0, -.21, 1.28), SH, r, .03); text("予約", .34, (0, -.235, 1.28), NAVY, r)
    return r0, Face(r, 0, -.24, .72, 1.25)
def mags():
    r = empty(); cs = ("8338EC", "2EC4B6")
    for i, c in enumerate(cs): box((1.3, .95, .2), (.05 * (-1) ** i, 0, .12 + i * .21), mat(c, .4, coat=.3), r, .04)
    e = box((1.0, .08, 1.15), (0, .05, 1.1), mat("FF8FAB", .4, coat=.3), r, .03); text("雑誌", .32, (0, -.01, 1.4), WHITE, r)
    return r, Face(r, 0, -.03, .93, 1.05)
ITEM = [sink(), book(), mags()]; HOME_P = [(-2.55, .75, 0), (2.5, .75, 0), (2.05, -1.75, 0)]

# 並ぶお客さん6人
Q = [person(a, b, .92, c) for a, b, c in (("FF7F11", "2B2B2B", "FFCF9E"), ("8338EC", "8A8F99", "FFDDB8"), ("2EC4B6", "6A3B22", "E8B07E"), ("FF5A8A", "2B2B2B", "FFCF9E"), ("3A86FF", "C98A3A", "FFDDB8"), ("7BC950", "3B2417", "D99B6A"))]

area((-5, -8, 12), (0, 0, 2), 5, 1100, (1, .95, .87)); area((7, -7, 7), (0, 0, 2), 5, 560, (.87, .93, 1)); area((0, 1, 13), (0, 1, 0), 5, 320, (1, .92, .8))

C0 = ((0, 0, 2.75), (0, -8.6, 3.5)); WIDE = ((0, .3, 2.5), (0, -14.2, 6.3)); CUT = ((0, 0, 2.1), (0, -12.2, 4.4)); LINE = ((0, .3, 2.35), (0, -16.0, 6.8))
f3 = lambda i, k: S[i] + D[i] * k
HOME = f3(6, .52); GROW = f3(6, .62); FLY = [f3(2, .06), f3(2, .42), f3(2, .78)]
SNIP, SUCK = f3(3, .0), f3(3, .68); Q0 = f3(4, .23); QD = D[4] * .5 / 6; BACK = f3(5, .0); GONE = f3(5, .6)
MOVES = [(S[1] - .25, .8, WIDE), (S[3] - .25, .7, CUT), (S[4] - .2, .7, LINE), (S[5] - .1, .7, WIDE), (HOME, 1.1, C0)]
json.dump(dict(fly=FLY, snip=SNIP, suck=SUCK, q0=Q0, qd=QD, back=BACK, gone=GONE, grow=GROW, home=HOME), open(f"{W}/events.json", "w"))
SEAT = (0, -.12, 1.08)

def update(t):
    look(*cams(t, C0, MOVES)); POLE.rotation_euler = (0, 0, t * 2.5)
    turn = ease(t, S[4], .4) - ease(t, S[5] - .1, .5)              # 主役が席をゆずる
    j = hop(t, .2, .4, .16) + hop(t, S[1] + .1, .4, .2) + hop(t, f3(6, .0), .4, .25) + hop(t, f3(6, .2), .4, .25)
    MAN.location = (3.0 * turn if t < S[4] + .45 else 3 * turn, 0, j + 1.2 * math.sin(math.pi * turn)); MAN.location = HIDE if turn > .97 else MAN.location
    fresh = SNIP + 1.2 < t < GROW
    MF.set(t, ph=1); MAN.rotation_euler = (0, .04 * math.sin(t * 4), 0)
    # 髪：切られて落ち、吸い込まれ、最後にまた伸びる
    nz = Vector((-.9 + 1.0 * math.sin(t * 5) * cl((t - SUCK) * 3), -1.5 + .3 * math.cos(t * 7), .62))
    for i, (o, d, rnd, fl) in enumerate(CH):
        u = i / len(CH); g = 1 if t < GROW else back(t, GROW + rnd * .18, .4); c = SNIP + .1 + u * 1.35; s = SUCK + rnd * .75
        w = 1 + .035 * math.sin(t * 7 + i) + hop(t, .25, .45, .22) + hop(t, S[0] + D[0] * .52, .45, .22); at = Vector((0, .05, HZ + .1)) + Vector((d.x * 1.0, d.y * .8, d.z * .95)) * w * (.55 + .45 * max(0, g)) + Vector((0, 0, j)); o.scale = (max(.02, g),) * 3
        if c < t < GROW:
            e = cl((t - c) / .5); fv = Vector(fl); at = Vector((at.x + (fv.x - at.x) * e, at.y + (fv.y - at.y) * e, at.z + (fv.z - at.z) * e * e + .5 * math.sin(math.pi * e) * .4)); o.scale = (1 - .3 * e,) * 3
            if t > s: e = ease(t, s, .3); at = at.lerp(nz, e); o.scale = (.7 * (1 - e) + .02,) * 3
            if t > s + .3: at = Vector(HIDE)
        o.location = at
    # ハサミ
    cut = SNIP < t < SNIP + 1.6 or Q0 < t < Q0 + 6 * QD; x = 1.75 - 2 * 0
    p = keyed(t, [(S[1] - .3, (4.6, -1.0, 6.5)), (S[1] + .35, (1.75, -.9, 4.7)), (SNIP - .2, (1.75, -.9, 4.7)), (SNIP + .1, (1.95, -.95, 3.3)), (SNIP + .8, (1.0, -1.05, 4.15)), (SNIP + 1.5, (.35, -1.05, 4.2)), (SUCK + .2, (1.9, -.9, 4.5)),
        (HOME, (1.9, -.9, 4.5)), (HOME + .8, (4.6, -1.0, 6.5))])
    SCI.location = (p[0], p[1], p[2] + .1 * math.sin(t * 4)); a = .16 + (.26 * abs(math.sin(t * 13)) if cut else .12 * abs(math.sin(t * 3)))
    ARM[0].rotation_euler = (0, a, 0); ARM[1].rotation_euler = (0, -a, 0); SF.set(t, ph=2)
    SCI.rotation_euler = (0, -.35 + .1 * math.sin(t * 3) - 2 * math.pi * ease(t, f3(6, .22), .6), 0); SCI.scale = (1 + .25 * (ease(t, S[6], .4) - ease(t, HOME, .5)),) * 3
    # 吸い取り機
    vz = 9 * (1 - ease(t, S[3] - .3, .45)) + 9 * ease(t, HOME - .3, .5) + hop(t, S[3] + .15, .3, .2); VAC.location = (-2.45, -.35, vz); VF.set(t, ph=3)
    on = SUCK - .1 < t < SUCK + 1.15; VAC.scale = (1 + (.05 * math.sin(t * 40) if on else 0), 1, 1 - (.05 * math.sin(t * 40) if on else 0))
    rest = Vector((-1.55, -1.35, .75 + vz)); e = ease(t, SUCK - .35, .35) - ease(t, SUCK + 1.15, .4); np_ = rest.lerp(nz + Vector((0, 0, vz)), e); NOZ.location = np_
    a0 = Vector((-2.45, -.3, 1.4 + vz)); a1 = a0 + Vector((.2, -.3, 1.9)); a2 = np_ + Vector((-.1, 0, 1.6))
    for i, o in enumerate(HOSE):
        u = i / (len(HOSE) - 1); o.location = a0 * (1 - u) ** 3 + a1 * 3 * u * (1 - u) ** 2 + a2 * 3 * u * u * (1 - u) + np_ * u ** 3
        q = 1 + (.35 * max(0, math.sin(t * 22 + i * .9)) if on else 0); o.scale = (q,) * 3
    # いらない物
    for i, ((r, f), h) in enumerate(zip(ITEM, HOME_P)):
        up = cl((t - FLY[i]) / .75) ** 2; dn = ease(t, BACK + i * .28, .4); up2 = cl((t - GONE - i * .12) / .6) ** 2; dn2 = ease(t, HOME + .35 + i * .1, .5)
        z = 11 * (up if t < BACK else (1 - dn) if t < GONE else up2 if t < HOME + .3 else 1 - dn2)
        sq = hop(t, FLY[i] - .16, .2, .25); r.location = (h[0], h[1], h[2] + z + hop(t, S[1] + .5 + i * .12, .3, .2)); r.scale = (1.05 + sq, 1.05 + sq, 1.05 - sq)
        r.rotation_euler = (0, 7 * (up if t < BACK else up2 if GONE < t < HOME + .3 else 0) * (-1) ** i, .3 * (-1) ** (i + 1) * -1); f.set(t, (FLY[i] - .15 < t < BACK) or GONE < t < HOME + .3, i)
    # 6人が順番に座る
    HAND.rotation_euler = (0, 2 * math.pi * cl((t - Q0) / (6 * QD)) if t > Q0 else 0, 0); CLK.scale = (1 + .5 * (ease(t, S[4], .4) - ease(t, S[5], .4)),) * 3
    for i, p in enumerate(Q):
        a = Q0 + i * QD; k = max(0, i - max(0, (t - Q0) / QD)); line_ = (-1.55 - .0 * k, -1.7, 0)
        wait = (-.95 - .6 * min(k, 3.9) - .0, -1.75 + .28 * (i % 2), 0)
        if t < S[4] - .1 or t > S[5] + .4: p[0].location = HIDE; continue
        arr = back(t, S[4] - .1 + i * .07, .4); q0 = (wait[0], wait[1], 8 * (1 - arr))
        e = ease(t, a - .02, .2); o = ease(t, a + QD - .02, .24) if i < 5 else ease(t, S[5] - .25, .3); pos = mix(mix(q0, SEAT, e), (3.6, -1.6, 0), o); z = pos[2] + .9 * math.sin(math.pi * e) + 1.0 * math.sin(math.pi * o)
        p[0].location = (pos[0], pos[1], z) if o < 1 else HIDE; walk(p, t + i * .3, .4 if e == 0 else 0); p[2].set(t, ph=i)

run(update, dict(sink=(-2.55, .3, 2.7), book=(2.5, .5, 3.1), mag=(2.05, -1.8, 1.9), clock=(-2.1, 2.4, 5.0), vac=(-2.45, -.6, 2.2), seat=(0, -.6, 3.8)))
