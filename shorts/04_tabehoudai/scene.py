"""食べ放題を大きな天びんで見せる。左の皿＝固定費の重り、右の皿＝お客さんの席"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../common"))
from kit import *

box((60, .2, 60), (0, 9, 8), mat("FFB59E", .9), bevel=0); box((60, 40, .4), (0, 0, -.2), mat("F58F7C", .8), bevel=0)
for i in range(-7, 8): box((.55, .05, 30), (i * 1.6, 8.85, 8), mat("FFC3AF", .9), bevel=0)      # 壁紙のしま
box((60, .12, 2.6), (0, 8.8, 1.3), mat("D9705E", .8), bevel=0)
GOLD, WOOD, RED, SH = mat("FFBE1A", .25, .7), mat("C98A4B", .5), mat("E5383B", .35, coat=.4), mat("FFFFFF", .3, coat=.4)
IRON, IRON2, CREAM = mat("4B5674", .3, .3, coat=.5), mat("6A4C93", .3, .2, coat=.5), mat("FFF1D6", .6)
TOP = 10.6
cyl(1.0, .4, (0, 1.4, .2), GOLD, bevel=.1); cyl(.17, TOP, (0, 1.4, TOP / 2), GOLD); ball(.4, (0, 1.2, TOP), RED)
BEAM = empty((0, 1.1, TOP)); box((4.5, .22, .28), (0, 0, 0), GOLD, BEAM, .08)
PAN = [empty(), empty()]                                  # 左・右の皿
X = 2.12; ROPES = []
for i, p in enumerate(PAN):
    box((3.95, 3.0, .26), (0, 0, -.13), WOOD, p, .1); box((4.05, .1, .34), (0, -1.5, -.13), GOLD, p, .04)
    for x in (-1.85, 1.85):
        o = cyl(.045, 1, (0, 0, 0), GOLD, bevel=0, v=10); ROPES.append((o, i, x))
L, R_ = PAN

def weight(s, w, h, m, z, size):
    r = empty((0, 0, z), L); prism([(-w / 2, 0), (w / 2, 0), (w * .4, h), (-w * .4, h)], 1.5, (0, 0, 0), m, r, .14)
    cyl(.3, .22, (0, 0, h + .1), m, r); text(s, size, (0, -.79, h * .32), WHITE, r)
    f = Face(r, 0, -.8, h * .74, 1.5); return r, f
RENT, RF = weight("家賃", 3.3, 2.05, IRON, 0, .8); STAFF, SF = weight("人件費", 2.7, 1.85, IRON2, 2.2, .62)
def meat(parent):
    r = empty(parent=parent); cyl(.4, .07, (0, 0, .04), SH, r, v=24); 
    for q in (-1, 0, 1): e = box((.2, .42, .1), (q * .2, 0, .13), mat("D9354A", .4, coat=.4), r, .05); box((.05, .4, .11), (q * .2, 0, .132), mat("FFC9C4", .5), r, .02)
    return r
MEATS = [meat(L) for _ in range(3)]                       # 左にちょこんと乗る材料費

# 右の皿：2列の席
box((3.7, .55, .1), (0, -1.1, .85), CREAM, R_); box((3.5, .4, .8), (0, -1.05, .4), RED, R_)
box((3.8, 1.3, .95), (0, .85, .47), mat("FFD9A8", .6), R_, .06); box((3.7, .35, .1), (0, .1, 1.7), CREAM, R_); box((3.5, .25, .8), (0, .12, 1.3), RED, R_)
SEAT = [(0, -.45, .2, 1.12), (-1.42, -.4, .3, .84), (1.42, -.4, .3, .84), (-1.2, .8, 1.15, .9), (0, .8, 1.15, .9), (1.2, .8, 1.15, .9)]
CHAIR = []
for x, y, z, k in SEAT:
    e = empty((x, y, z), R_); c = mat("37B5A5", .4, coat=.3); box((.8, .16, 1.25), (0, .42, .95), c, e, .1); box((.8, .6, .14), (0, .15, .35), c, e, .05); CHAIR.append(e)
COLS = [("FF7F11", "2B2118", 1.25), ("3A86FF", "5B3A29", 1), ("FF5A8A", "8A4B2A", 1), ("2EA86B", "22222A", 1), ("8338EC", "5B3A29", 1), ("FFB400", "2B2118", 1)]
P = [Person(c, h, parent=R_, k=SEAT[i][3], fat=f) for i, (c, h, f) in enumerate(COLS)]
NAP = box((.42, .06, .36), (0, -.5, .85), SH, P[0].body, .03)
PLATES = []
for q in (-1, 1):
    for n in range(11):
        o = cyl(.36, .07, (0, 0, 0), SH if n % 2 else mat("8FD3FF", .3, coat=.4), R_, v=28, bevel=.02); PLATES.append((q, n, o))
BITE = meat(R_)
CO = [cyl(.24, .08, (0, 0, 0), GOLD, rot=(math.pi / 2, 0, 0), v=24) for _ in range(6)]
# 店長
BOSS = Person("FFFFFF", "FFFFFF", k=1.05); BOSS.r.location = (0, -1.9, 0); cyl(.36, .5, (0, .05, 2.05), SH, BOSS.body, bevel=.08); ball(.44, (0, .05, 2.35), SH, BOSS.body, (1, 1, .6))
box((.55, .1, .5), (0, -.4, .5), RED, BOSS.body, .05)
SW = [ball(.09, (q * .5, -.3, 1.75), mat("6FD3FF", .1, coat=1), BOSS.body, (.7, .7, 1.2), 12) for q in (-1, 1)]

area((-5, -10, 14), (0, 0, 5), 5, 1500, (1, .95, .88)); area((7, -9, 6), (0, 0, 4), 5, 700, (.88, .93, 1)); area((0, 4, 15), (0, 0, 6), 5, 400, (1, .9, .7))

LEAVE = S[2] - .25; SIT = {1: S[4] + .15, 2: S[4] + 1.15, 3: S[4] + 2.1, 4: S[4] + 3.0, 0: S[5] + .1, 5: S[6] + 1.35}
FULL, HOME = 1, S[6] + D[6] * .45
MT = [S[5] + D[5] * .5 + i * .45 for i in range(3)]       # 材料費が増える時刻
DROP = (S[2] + .15, S[2] + .85)
U = [(0, .75), (LEAVE, .75), (LEAVE + .5, -.75), (S[4] + .4, -1.05)] + [(SIT[i] + .75, u) for i, u in ((1, -.55), (2, -.1), (3, .3), (4, .65))] + [(SIT[0] + .8, 1.0), (MT[0] + .2, 1.0), (MT[2] + .5, .7), (SIT[5] + .45, .7), (SIT[5] + 1.0, .75), (END, .75)]
def lift(t):
    u = keyed(t, [(a, (b,)) for a, b in U])[0]
    for a, g in ((LEAVE + .5, .12), (DROP[0] + .32, .13), (DROP[1] + .32, .13), *[(SIT[i] + .75, .07) for i in SIT]):
        if t > a: u += -g * math.exp(-(t - a) * 4) * math.sin((t - a) * 13)
    return u
def zl(t): return 3.7 + lift(t)
def zr(t): return 3.7 - lift(t)
ZE = 3.7 - .75
C0 = ((X, -1, ZE + 1.05), (X, -10.6, ZE + 2.7)); WIDE = ((0, 0, 4.45), (0, -19.4, 7.2)); CL = ((-X + .5, 0, 4.6), (-1.0, -13.2, 6.0)); CR = ((X - .3, 0, 5.6), (1.5, -12, 7.4))
MOVES = [(S[1] - .35, .9, WIDE), (S[2] + .2, .9, CL), (S[3] + 1.0, .8, CR), (S[4] - .25, .7, WIDE), (HOME, 1.1, C0)]
json.dump(dict(leave=LEAVE, sit=[SIT[i] for i in range(6)], drop=DROP, meat=MT, home=HOME), open(f"{W}/events.json", "w"))

def update(t):
    look(*cams(t, C0, MOVES)); u = lift(t); th = math.asin(max(-1, min(1, u / 2.25)))
    BEAM.rotation_euler = (0, th, 0)
    L.location, R_.location = (-X, 0, 3.7 + u), (X, 0, 3.7 - u)
    for o, i, x in ROPES:
        a = Vector(((-X if i == 0 else X) + x, 1.1, 3.7 + (u if i == 0 else -u))); b = Vector(((-1 if i == 0 else 1) * 2.12 * math.cos(th), 1.1, TOP + (u if i == 0 else -u) * .95)); d = b - a
        o.location = (a + b) / 2; o.scale = (1, 1, d.length); o.rotation_euler = d.to_track_quat("Z", "Y").to_euler()
    for (o, z, a, f) in ((RENT, 0, DROP[0], RF), (STAFF, 2.2, DROP[1], SF)):
        o.location.z = z + hop(t, a, .35, .9) + hop(t, S[3] + .1 + z * .05, .4, .35); f.set(t, u > .1, 1 + z)
        q = 1 - .1 * math.exp(-(t - a - .35) * 8) if t > a + .35 else 1; o.scale = (2 - q, 1, q)
    for i, o in enumerate(MEATS):
        e = back(t, MT[i], .3) if t > S[5] else 1 - ease(t, LEAVE, .3)
        o.location = (-1.1 + i * 1.1, -1.3, 0); o.scale = (max(.001, 1.6 * e),) * 3
    for i, p in enumerate(P):
        x, y, z, k = SEAT[i]; g = ease(t, LEAVE + i * .05, .45); s = ease(t, SIT[i], .7)
        out = g if t < SIT[i] else 1 - s
        p.r.location = (x + (5.2 - x) * out, y - .4 * out, z + 1.9 * math.sin(math.pi * out) + (0 if out < 1 else -60))
        p.r.rotation_euler = (0, 0, -.5 * math.sin(math.pi * out)); beat = abs(math.sin((t if t < S[4] else t - END) * math.pi / .5))
        p.body.location.z = .07 * beat * (1 + .3 * (i % 2)) + hop(t, SIT[i] + .7, .3, .2); p.set(t, False, i)
    for i, e in enumerate(CHAIR): e.rotation_euler = (0, .09 * math.sin(t * 9 + i), 0) if S[3] + .9 < t < S[4] - .1 else (0, 0, 0)
    # 大食いのお皿の山（最後の高さと最初の高さをそろえてループさせる）
    n0 = 7 + t * 1.0 if t < LEAVE else -1 if t < SIT[0] + .8 else min(7, (t - SIT[0] - .8) * 3.2)
    for q, n, o in PLATES:
        h = n0 - n; o.location = (q * .74 + .03 * math.sin(n * 2.1), -1.12, .95 + n * .085 + .5 * (1 - cl(h * 3))) if h > 0 and n0 > 0 else HIDE
    ea = t if t < LEAVE else t - END; m = (ea * 1.6) % 1; on = t < LEAVE or t > SIT[0] + .8
    BITE.location = (0, -1.12 + .15 * m, .95 + .72 * ease(m, .1, .6)) if on and m < .72 else HIDE; BITE.scale = (1.0 - .4 * m,) * 3
    if on: P[0].hands[0].location.z = P[0].hands[1].location.z = .72 + .3 * ease(m, .1, .6) * (m < .72)
    # 料金のコインが左へ飛んで、固定費を軽くする
    for i, o in enumerate(CO):
        e = cl((t - SIT[i] - .55) / .7)
        x, y, z, k = SEAT[i]; a = Vector((X + x, y - .6, zr(t) + z + 1.8)); b = Vector((-X + 1.2, -1.2, zl(t) + .1))
        o.location = a.lerp(b, e) + Vector((0, -.5, 2.0 * math.sin(math.pi * e))) if 0 < e < 1 else HIDE; o.rotation_euler = (math.pi / 2, 0, t * 9); o.scale = (1.5,) * 3
    sad = (u < 0 and t > LEAVE) or t < S[1]; BOSS.set(t, sad, 2)
    for o in SW: o.location.z = 1.75 - .3 * ((t * 1.6) % 1) if sad else -50
    bk = 1 - ease(t, S[1] - .35, .8) + ease(t, HOME, .8); BOSS.r.location = (X * bk, -1.9 - .5 * bk, .25 * bk)
    BOSS.r.rotation_euler = (0, .1 * math.sin(t * 14) if sad else 0, 0); BOSS.body.location.z = 0 if sad else .18 * abs(math.sin(t * 6))

run(update, dict(staff=lambda t: (-X, -.8, zl(t) + 4.3), rent=lambda t: (-X, -.8, zl(t) + 1.0), meat=lambda t: (-X, -1.2, zl(t) + .1), left=lambda t: (-X, -1.4, zl(t) - .5),
    seat5=lambda t: (X + 1.2, .8, zr(t) + 3.1), c0=lambda t: (X, -.45, zr(t) + 1.7), c1=lambda t: (X - 1.42, -.4, zr(t) + 1.7), c2=lambda t: (X + 1.42, -.4, zr(t) + 1.7), c3=lambda t: (X - 1.2, .8, zr(t) + 2.9), c4=lambda t: (X, .8, zr(t) + 2.9), c5=lambda t: (X + 1.2, .8, zr(t) + 2.9)))
