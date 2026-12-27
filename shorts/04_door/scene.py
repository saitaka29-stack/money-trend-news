"""車のドアの音。ドアがキャラになり、外の板・ゴム・カギの3つの音が重なって「ボムッ」になる"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../common"))
from kit import *

box((80, 60, .3), (0, 10, -.15), mat("FFD98A", .9), bevel=0); box((80, .3, 60), (0, 16, 20), mat("FFDFA0", .9, emit=.42), bevel=0)
cyl(3.7, .12, (0, 0, .03), mat("FFF6E0", .5, coat=.3), bevel=.05, v=80)
TIRE, RIM, GLASS, SEAT, DARK, SILV = mat("26262E", .7), mat("F4F4F8", .3, coat=.5), mat("BFE6FF", .15, coat=1), mat("F2A65A", .7), mat("3A3440", .8), mat("DDE3EA", .25, .6)

class Car:
    """左が前。運転席のドアは前側(x=-1)が軸"""
    def __init__(s, col, face=True):
        r = s.root = empty(); m = mat(col, .28, coat=.8)
        prism([(-2.6, .42), (-1.02, .42), (-1.02, 1.55), (-2.3, 1.42), (-2.62, 1.12)], 2.0, (0, 0, 0), m, r, .1)
        prism([(1.12, .42), (2.5, .42), (2.58, 1.1), (2.42, 1.56), (1.12, 1.56)], 2.0, (0, 0, 0), m, r, .1)
        prism([(1.12, 1.5), (2.4, 1.5), (1.95, 2.6), (1.12, 2.6)], 1.84, (0, 0, 0), m, r, .06)
        prism([(1.24, 1.62), (2.16, 1.62), (1.84, 2.42), (1.24, 2.42)], 1.9, (0, 0, 0), GLASS, r, .04)
        prism([(-.56, 2.5), (1.95, 2.5), (1.8, 2.7), (-.36, 2.7)], 1.86, (0, 0, 0), m, r, .07)
        for y in (-.88, .88): line([(-1.05, y, 1.5), (-.5, y, 2.58)], .06, m, r)
        prism([(-1.03, 1.55), (-.97, 1.55), (-.44, 2.52), (-.5, 2.52)], 1.7, (0, 0, 0), GLASS, r, 0)
        box((2.2, 1.96, .2), (.05, 0, .5), DARK, r, .03); box((2.2, .12, .95), (.05, .9, 1.07), DARK, r, .03)
        box((.75, 1.3, .3), (.35, 0, .85), SEAT, r, .1); box((.26, 1.3, 1.1), (.8, 0, 1.4), SEAT, r, .1).rotation_euler = (0, .12, 0)
        line([(-.95, -.4, 1.25), (-.45, -.4, 1.5)], .04, DARK, r); w = ring(.27, .04, DARK, r, (-.42, -.4, 1.5)); w.rotation_euler = (math.pi / 2, 0, 1.3)
        for x in (-1.75, 1.75):
            cyl(.6, 2.02, (x, 0, .52), DARK, r, rot=(math.pi / 2, 0, 0), bevel=.02)
            for y in (-.92, .92):
                cyl(.48, .3, (x, y, .48), TIRE, r, rot=(math.pi / 2, 0, 0), bevel=.07); cyl(.27, .34, (x, y, .48), RIM, r, rot=(math.pi / 2, 0, 0), bevel=.05)
        for y in (-.62, .62): ball(.2, (-2.5, y, 1.08), mat("FFF7C8", .2, emit=.6, coat=1), r, (.7, 1, 1)); ball(.13, (2.52, y, 1.15), mat("FF4D4D", .2, emit=.3), r, (.5, 1, 1.3))
        box((.2, 2.06, .2), (-2.6, 0, .56), RIM, r, .08); box((.2, 2.06, .2), (2.54, 0, .56), RIM, r, .08)
        h = s.door = empty((-1.0, -.99, 0), r)
        box((2.08, .17, .96), (1.05, 0, 1.06), m, h, .06); box((1.9, .06, .8), (1.05, .1, 1.06), SEAT, h, .04)
        fr = [(.03, 0, 1.5), (.52, 0, 2.5), (2.05, 0, 2.5), (2.05, 0, 1.5)]; line(fr, .06, m, h)
        prism([(.08, 1.5), (2.02, 1.5), (2.02, 2.46), (.55, 2.46)], .03, (0, 0, 0), GLASS, h, 0)
        box((.34, .1, .09), (1.78, -.12, 1.36), SILV, h, .04); box((.2, .26, .24), (.2, -.2, 1.62), m, h, .07)
        s.face = Face(h, .92, -.09, 1.1, 1.15)
    def set(s, t, loc, ang, shake=0, squash=0):
        s.root.location = (loc[0] + shake * .07 * math.sin(t * 75), loc[1], loc[2]); s.root.scale = (1 + squash * .025, 1, 1 - squash * .05)
        s.root.rotation_euler = (0, shake * .02 * math.sin(t * 60), 0); s.door.rotation_euler = (0, 0, -ang)

HERO, TIN = Car("FF5147"), Car("9FB0C2")
PLAT = empty(); box((6.6, 3, .28), (0, 0, -.16), mat("FFFFFF", .4, coat=.3), PLAT, .08); box((6.62, 3.02, .08), (0, 0, -.2), mat("3A86FF", .4), PLAT, .03)

# 音の3人組
def part(k):
    r = empty()
    if k == 0: box((2.5, .3, 1.3), (0, 0, 0), mat("FF5147", .28, coat=.8), r, .14); f = Face(r, 0, -.17, .1, 1.6); box((.42, .1, .11), (.9, -.18, .45), SILV, r, .05)
    if k == 1:
        g = mat("7D88A8", .65); pts = [(math.cos(a) * .85, 0, math.sin(a) * .72) for a in [2 * math.pi * i / 40 for i in range(41)]]
        line(pts, .27, g, r); f = Face(r, 0, -.27, -.66, .8)
    if k == 2:
        g = mat("FFC21A", .25, coat=.8); box((1.25, .5, 1.05), (0, 0, -.2), g, r, .14); f = Face(r, 0, -.27, -.15, 1.1)
        line([(math.cos(a) * .4, 0, .4 + math.sin(a) * .42) for a in [math.pi * i / 16 for i in range(17)]], .1, SILV, r)
    return r, f
PARTS = [part(k) for k in range(3)]; HOMES = [(-.15, -1.3, 6.75), (-1.75, -1.3, 4.35), (1.65, -1.3, 4.35)]
WCOL = [mat("3A86FF", .4, emit=1), mat("2EC47A", .4, emit=1), mat("FF4FA0", .4, emit=1)]
WAVES = [[ring(1, .035 / (1 + .5 * k), WCOL[k]) for _ in range(3)] for k in range(3)]
SOFT = [ring(1, .022, mat("FFFFFF", .4, emit=1)) for _ in range(3)]
SPIKE = empty(); [line([(math.cos(a) * r0, 0, math.sin(a) * r0), (math.cos(a) * r1, 0, math.sin(a) * r1)], .06, mat("FF3344", .4, emit=.8), SPIKE)
    for i in range(12) for a in [2 * math.pi * i / 12] for r0, r1 in [(.75, 1.25 + .35 * (i % 2))]]

# 響きを調べる人と、音のグラフ
ENG = Person("3A86FF", hat="FFC21A"); WR = empty((.62, -.35, .9), ENG.body); box((.12, .1, .75), (0, 0, .2), SILV, WR, .03); ring(.17, .07, SILV, WR, (0, 0, .68))
BRD = empty(); box((5.0, .2, 2.7), (0, 0, 0), mat("2C2A4A", .5, coat=.3), BRD, .15); box((5.25, .16, 2.95), (0, .06, 0), RIM, BRD, .18)
RED, GRN = [[box((.32, .16, 1), (-1.92 + i * .48, -.18, 0), mat(c, .4, emit=.7), BRD, .06) for i in range(9)] for c in ("FF4D5E", "35D07F")]
JAG, SMO = [.5, 1.9, .7, 2.2, .4, 1.8, .9, 2.1, 1.2], [2.0, 1.95, 1.75, 1.45, 1.1, .8, .55, .35, .22]
GUEST = Person("8338EC", hair="3B2A22")
def heart(m):
    pts = []
    for i in range(28): a = 2 * math.pi * i / 28; pts.append((.026 * 16 * math.sin(a) ** 3, .026 * (13 * math.cos(a) - 5 * math.cos(2 * a) - 2 * math.cos(3 * a) - math.cos(4 * a))))
    return prism(pts[::-1], .16, (0, 0, 0), m, None, .04)
HEARTS = [heart(mat("FF4F86", .3, emit=.3, coat=.5)) for _ in range(7)]
Q = text("?", 1.5, HIDE, mat("3A86FF", .4, emit=.3)); Q.data.extrude = .1

area((-6, -9, 12), (0, 0, 2), 5, 1500, (1, .95, .88)); area((7, -6, 9), (0, 0, 2), 5, 650, (.88, .94, 1))

def view(x, z, w, dx=-3.4, up=1.6): d = w / .48; return ((x, 0, z), (x + dx, -math.sqrt(d * d - dx * dx), z + up))
C0, C1, C2, C4, C5, C6 = view(-.1, 1.75, 6.3), view(0, 3.5, 7.1, -2.4, 1.2), view(0, 3.35, 7.3, -1.6, 1), view(.1, 2.5, 6.9, -2.6), view(-.45, 2.0, 7.5), view(-.1, 2.0, 6.6)
LAST = S[6] + 4.42; BACK = END - .7
MOVES = [(S[1] - .35, .7, C1), (S[2] - .15, .8, C2), (S[4] - .2, .8, C4), (S[5] - .2, .7, C5), (S[6] - .1, .7, C6), (S[6] + 2.4, 1.3, C0)]
# (閉まる瞬間, 次に開き始める時刻)
SHUT = [(.42, 1.75), (S[0] + 3.35, S[1] - .15), (S[1] + 1.62, S[2] + .1), (S[3] + 4.02, S[4] + .02), (S[4] + 1.3, S[4] + 2.15), (S[4] + 3.62, S[5] + .1), (S[5] + 3.0, S[6] + 1.5), (LAST, BACK)]
BAD = S[4] + 1.3; TINS = S[1] + .3
OPEN = 1.08
def angle(t, shut):
    a = OPEN
    for c, o in shut:
        if t < c - .3: return a
        if t < c: return OPEN * (1 - ((t - c + .3) / .3) ** 2)
        a = OPEN * ease(t, o, .62) if t >= o else .035 * math.exp(-(t - c) * 9) * abs(math.sin((t - c) * 22))
    return a
DROP = S[1] - .4; MERGE = S[3] + 3.1; FLY = [S[2] + u for u in (1.05, 2.05, 3.15)]; HIT = [S[3] + u for u in (.12, 1.0, 2.12)]
json.dump(dict(shut=[c for c, _ in SHUT], bad=BAD, tin=TINS, fly=FLY, hit=HIT, merge=MERGE, drop=DROP, last=LAST), open(f"{W}/events.json", "w"))

def update(t):
    look(*cams(t, C0, MOVES))
    since = min([t - c for c, _ in SHUT if t >= c] or [9]); bad = abs(t - since - BAD) < .02
    sq = math.exp(-since * 7) * math.cos(since * 18) if since < 1 else 0
    HERO.set(t, (0, 0, .09 + (hop(t, S[1] + 2.6, .4, .3))), angle(t, SHUT), shake=math.exp(-since * 5) if bad and since < 1 else 0, squash=0 if bad else sq)
    HERO.face.set(t, sad=bad and since < .8)
    # 上の段の安っぽい車
    up = 4.35 + 9 * (1 - ease(t, DROP, .4)) + 9 * ease(t, S[2] - .2, .5); on = DROP < t < S[2] + .4
    PLAT.location = (0, 0, up) if on else HIDE; u = t - TINS
    TIN.set(t, (0, 0, up + hop(t, S[1] + 2.25, .4, .3)) if on else HIDE, angle(t, [(TINS, 99)]), shake=math.exp(-u * 4) if 0 < u < 1.3 else 0)
    TIN.face.set(t, sad=u > 0, ph=1)
    SPIKE.location = HIDE
    for v, z in ((u, 5.9), (t - BAD, 1.6)):
        if 0 <= v < .35: SPIKE.location = (.9, -1.5, z); k = .7 + 1.6 * v; SPIKE.scale = (k,) * 3
    for i, r in enumerate(SOFT):
        v = since - i * .1; ok = 0 <= v < .62 and not bad; r.location = (.75, -1.25 - .1 * i, 1.55) if ok else HIDE
        if ok: k = .5 + 2.6 * (1 - (1 - v / .62) ** 2); r.scale = (k, k, max(.05, 1 - v / .62))
    # 音の3人組：ドアから飛び出し、順番に鳴って、またドアへ戻る
    for k, (r, f) in enumerate(PARTS):
        a, z = ease(t, FLY[k], .5), ease(t, MERGE + k * .12, .55); door = (.2, -1.3, 1.4)
        if t < FLY[k] or z >= 1: r.location = HIDE
        else:
            p = mix(mix(door, HOMES[k], a), door, z); h = t - HIT[k]; amp = (math.exp(-h * (2.2 + k)) if 0 < h < 1.6 else 0)
            fr, am = ((14, .16), (26, .09), (62, .05))[k]
            r.location = (p[0] + am * amp * math.sin(h * fr), p[1], p[2] + .06 * math.sin(t * 3 + k * 2) + am * amp * math.cos(h * fr * .9))
            s = (.25 + .75 * a) * (1 - .75 * z) * (1 + .12 * amp); r.scale = (s * (1 + .1 * amp * math.sin(h * fr)), s, s * (1 - .1 * amp * math.sin(h * fr))); r.rotation_euler = (0, 2 * math.pi * z, 0)
        f.set(t, ph=k)
        for i, w in enumerate(WAVES[k]):
            v = t - HIT[k] - i * (.2, .13, .07)[k]; life = (.95, .7, .45)[k]
            if 0 <= v < life: q = v / life; g = (1.0, .8, .6)[k] + (2.0, 1.2, .8)[k] * q; w.location = (HOMES[k][0], -1.0, HOMES[k][2]); w.scale = (g, g, max(.05, 1 - q))
            else: w.location = HIDE
    # 調べる人とグラフ
    e = ease(t, S[4] - .1, .5) - ease(t, S[5] - .25, .45); BRD.location = (0, 1.6, 4.75 + 9 * (1 - e)) if e > 0 else HIDE
    ENG.root.location = (2.15 + 4 * (1 - e), -2.3, .1) if e > 0 else HIDE; fix = S[4] + 2.45 < t < S[4] + 3.2
    ENG.walk(t * 13, 1 if 0 < e < 1 else 0, -.75 if e >= 1 else 1.2 * (1 if t > S[5] - .3 else -1), hop(t, S[4] + 3.7)); ENG.face.set(t, ph=1)
    WR.rotation_euler = (0, -.5 + (.7 * math.sin((t - S[4]) * 22) if fix else 0), 0)
    g, b = t - (S[4] + 3.62), t - BAD
    for i in range(9):
        vb = .12 + (JAG[i] * math.exp(-b * .7) * (.72 + .28 * math.sin(b * 38 + i * 2)) if b > 0 else 0)
        vg = .12 + (SMO[i] * back(g, 0, .3) * (.96 + .04 * math.sin(g * 9 + i * .6)) if g > 0 else 0)
        o, x = (GRN[i], RED[i]) if t > S[4] + 3.55 else (RED[i], GRN[i]); h = vg if t > S[4] + 3.55 else vb * (1 - ease(t, S[4] + 2.2, .4)) + .06
        o.scale = (1, 1, h); o.location.z = -1.12 + h / 2; x.location.z = -90
    # お客さん
    e = ease(t, S[5] - .15, .6) - ease(t, S[6] + 2.3, .7); ear = t > S[5] + 2.3
    GUEST.root.location = (-3.0 - 4.5 * (1 - e), -2.5, .1) if e > 0 else HIDE; GUEST.walk(t * 13, 1 if 0 < e < 1 else 0, (.95 if ear else -.25) if e >= 1 else (1.2 if t < S[6] else -1.2), hop(t, S[5] + 3.1) + hop(t, S[6] + .3))
    GUEST.face.set(t, sad=S[5] + .8 < t < S[5] + 2.4, ph=2)
    k = back(t, S[5] + .85, .3) * (1 - ease(t, S[5] + 2.35, .25)) if t > S[5] + .85 else 0; Q.location = (-1.7, -.6, 2.45 + .08 * math.sin(t * 5)) if k > 0.01 else HIDE; Q.scale = (max(k, .01),) * 3
    for i, h in enumerate(HEARTS):
        v = t - (S[5] + 3.05 + i * .32); q = v / 1.9
        if 0 < q < 1: h.location = (.5 + 1.7 * math.sin(i * 2.4) + .15 * math.sin(v * 5), -1.6, 2.2 + 3.4 * q); s = min(1, q * 6) * min(1, (1 - q) * 4) * (.9 + .25 * (i % 3)); h.scale = (s,) * 3
        else: h.location = HIDE

run(update, dict(p0=(-.15, -1.3, 7.75), p1=(-1.75, -1.3, 5.55), p2=(1.65, -1.3, 5.5), tin=(.9, -1.2, 7.4), hero=(.9, -1.2, 2.9), hood=(-1.75, -.6, 3.5)))
