"""子ども服店。店内（x=0）→ 町（x=60）→ 売上の柱（x=100）→ 店内に戻る"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../common"))
from kit import *
from cast import *
P = json.load(open(f"{W}/ph.json")); at = lambda i, j: S[i] + D[i] * P[i][j]
sun()
PAL = ["FF6B6B", "FFB703", "2EC4B6", "4D96FF", "9B5DE5", "FF8FAB", "7BC950", "FF7F11"]

# ---------- 店内 ----------
FLO = mat("FFF1DC", .4, coat=.25)
box((60, 60, .3), (0, 5, -.46), mat("FFC46B", .9), bevel=0); box((9.4, 15.6, .3), (0, 6.6, -.15), FLO, bevel=.08)
for i in range(-4, 5): box((.03, 15.4, .02), (i, 6.6, .005), mat("F3DDBE", .5), bevel=0)
for j in range(15): box((9.2, .03, .02), (0, j - .5, .005), mat("F3DDBE", .5), bevel=0)
box((9.6, .25, 5), (0, 14.4, 2.5), mat("BFE7F5", .8))
for x in (-4.75, 4.75): box((.2, 15.6, 1.3), (x, 6.6, .65), mat("BFE7F5", .8))
for i in range(5): ball(.42, (-3.6 + i * 1.8, 14.2, 3.9), mat(PAL[(i * 3) % 8], .5), scale=(1, .3, 1))
text("子ども服", 1.0, (0, 14.2, 2.6), mat("FF6B6B", .4, emit=.2))
RAIL = mat("9AA3B5", .3, .6); RACK = []
for j, y in enumerate((2.2, 5.0, 7.8, 10.6)):
    for q in (-1, 1):
        x0, x1 = q * 2.05, q * 4.5
        line([(x0, y, 0), (x0, y, 1.75), (x1, y, 1.75), (x1, y, 0)], .05, RAIL)
        for i in range(2):
            s, b, f = shirt(PAL[(j * 3 + i * 5 + (q > 0) * 2) % 8], face=j < 3, k=1.25)
            RACK.append((s, b, f, q * (2.68 + i * 1.18), y, j * 2 + i + (q > 0)))
WEED = empty(HIDE); wm = mat("A9743A", .8)
for i in range(9):
    bpy.ops.mesh.primitive_torus_add(major_radius=.42 - .03 * (i % 3), minor_radius=.028, major_segments=24, minor_segments=6, rotation=(i * .7, i * 1.1, i * .4)); fin(bpy.context.object, wm, WEED)
MOM = Person("F28482", "3B2A22"); DAD = Person("2A9D8F", "2B2320")
ST = [stroller("FF6F91"), stroller("3A86FF")]
CROWD = [Person(PAL[(i * 3 + 1) % 8], ["5B3A29", "2B2320", "C98B4A", "7A4A2E"][i % 4], 1.05) for i in range(12)]
CLERK = [Person("FFFFFF", h, 1.15, "2EA86B") for h in ("4A2C20", "1F1F2B")]
ARW = empty(HIDE); am = mat("FF3D7F", .4, emit=.7)
box((3.0, .16, .06), (0, 0, .05), am, ARW, .02)
for q in (-1, 1): prism([(0, -.32), (q * .5, 0), (0, .32)][::q], .06, (q * 1.45, 0, .05), am, ARW, .01).rotation_euler = (-math.pi / 2, 0, 0)
# たたんだ服の山（ハンガーの列とくらべる）
PILE = []
for i in range(6):
    o = empty(HIDE); c = mat(PAL[(i * 3) % 8], .7); box((1.15, .9, .2), (0, 0, 0), c, o, .09); box((.5, .5, .05), (0, -.18, .1), mat("FFFFFF", .7), o, .02); PILE.append(o)
HERO = [shirt(c, k=1.75) for c in ("FF6B6B", "FFB703", "4D96FF")]

# ---------- 町 ----------
TX = 60
box((60, 60, .3), (TX, 5, -.15), mat("8FD694", .9), bevel=0); box((60, 3.0, .04), (TX, -4.2, .02), mat("6C7689", .9), bevel=0)
for i in range(-9, 10): box((1, .16, .05), (TX + i * 2, -4.2, .03), WHITE, bevel=0)
box((60, 3.4, .06), (TX, -.8, .02), mat("E8DCC8", .9), bevel=0)
def shop(col, k=1):
    r = empty(HIDE); w = mat("FFF7EA", .6); c = mat(col, .45, coat=.3)
    box((3.4, 2.4, 2.5), (0, 0, 1.25), w, r, .12); box((3.7, 2.7, .35), (0, 0, 2.6), c, r, .12)
    for i in range(6): box((.6, .9, .1), (-1.5 + i * .6, -1.55, 1.12), c if i % 2 == 0 else WHITE, r, .03).rotation_euler = (.35, 0, 0)
    box((1.1, .1, .95), (0, -1.2, .48), mat("6FC3DF", .2, coat=.6), r, .04)
    box((2.2, .16, .6), (0, -1.3, 3.05), c, r, .1); text("子ども服", .42, (0, -1.4, 3.05), WHITE, r)
    return r, Face(r, 0, -1.22, 1.85, 1.9)
SHOP = [shop("FF6B6B"), shop("FFB703"), shop("4D96FF")]
SWEAT = [ball(.13, HIDE, mat("5BC8FF", .1, emit=.3, coat=1), scale=(1, .6, 1.4), seg=14) for _ in range(4)]
for x, y in ((-7, 5), (-4.6, 6.5), (0.3, 7), (5, 6.3), (7.5, 5)):
    cyl(.18, 1.2, (TX + x, y, .6), mat("8A5A3B", .8)); ball(1.0, (TX + x, y, 1.9), mat("3FA45B", .9), scale=(1, 1, 1.15))
cloud(TX - 4, 14, 9.5, 1.3); cloud(TX + 4.5, 15, 11.5, 1.1); cloud(TX, 16, 14.5, 1)
TOWN = [Person(PAL[(i * 5 + 2) % 8], ["5B3A29", "2B2320", "C98B4A"][i % 3], .95) for i in range(10)]

# ---------- 売上の柱 ----------
CX = 260
box((60, 60, .3), (CX, 5, -.15), mat("5AB9EA", .9), bevel=0)
box((60, .3, 40), (CX, 12, 10), mat("8AD2F5", .9), bevel=0)
COST, PROF = box((2.6, 1.5, 1), (0, 0, .5), mat("FF5A5F", .5, coat=.3), empty((CX, 0, 0)), 0), box((2.6, 1.5, 1), (0, 0, .5), GOLD, empty((CX, 0, 0)), 0)
CR, PR = COST.parent, PROF.parent
CE, PE = empty((CX, 0, 0)), empty((CX, 0, 0)); CF, PF = Face(CE, 0, -.8, 0, 2.0), Face(PE, 0, -.8, 0, 2.0)
COINS = [coin(.9) for _ in range(8)]

IN0 = ((0, 5.4, .9), (0, -13.6, 9.6)); IN1 = ((0, 4.6, 1.2), (0, -7.2, 5.4)); INA = ((0, 3.2, .6), (0, -8.6, 8.8))
HER = ((0, 3.4, 1.35), (0, -7.0, 2.7)); INC = ((0, 6.2, .5), (0, -9.4, 13.6))
T1 = ((TX - 1.9, 0, 1.9), (TX - 1.9, -14.5, 6.0)); T2 = ((TX, 0, 1.7), (TX, -18.5, 8.0)); CO = ((CX, 0, 2.6), (CX, -13.5, 4.2))
FULL = S[1] + .1; EMP = at(1, 1) + 1.0; PILEOUT = at(3, 1); NEW = at(5, 1); SPLIT = at(5, 2); BAR = S[6] + .55; HOME = at(6, 1) - .1
MOVES = [(S[1] - .2, .7, IN1), (S[2] - .15, .6, INA), cut(S[3] - .12, HER), cut(S[4] - .12, INC), cut(S[5] - .15, T1), (NEW - .1, .7, T2), cut(S[6] - .12, CO), cut(HOME, IN0)]
json.dump(dict(full=FULL, emp=EMP, pile=PILEOUT, new=NEW, split=SPLIT, bar=BAR, home=HOME, ph=P), open(f"{W}/events.json", "w"))

def update(t):
    look(*cams(t, IN0, MOVES))
    inside = t < S[3] - .12 or S[4] - .12 <= t < S[5] - .15 or t >= HOME
    hero = S[3] - .12 <= t < S[4] - .12
    # つるした服。お客がいないと退屈そうに揺れる
    for s, b, f, x, y, n in RACK:
        s.location = (x, y, 1.62); j = S[4] + .5 + n * .1
        b.rotation_euler = (0, .1 * math.sin(t * 3 + n), .12 * math.sin(t * 2 + n) + (.8 * math.sin((t - j) * 14) * math.exp(-(t - j) * 4) if t > j else 0))
        if f: f.set(t, t < S[1] - .1, n)
    # 冒頭と最後：枯れ草が転がる
    u = t / 3.6 if t < S[1] else (t - HOME) / 3.6 - .02 if t > HOME else -1
    x = -4.2 + 8.6 * u; show(WEED, 0 <= u < 1, (x, .4, .42 + .35 * abs(math.sin(u * 13)))); WEED.rotation_euler = (0, u * 16, 0)
    # ひとりだけのお客さん
    if t < S[1] or t >= HOME: MOM.set(t, (0, 5.6), .35 * math.sin(t * 1.6), wave=False, ph=1)
    elif EMP + .15 < t < S[2] - .1: p, y, w = follow(t, [(EMP + .15, (.2, 9.5)), (S[2], (0, 4.2))]); MOM.set(t, p, y, w, 1)
    else: MOM.set(t, None)
    DAD.set(t, None)
    for i, (r, b, f) in enumerate(ST): r.location = HIDE; f.set(t, ph=i)
    # 混んだ店 → ぽんっと消えて空く
    for i, c in enumerate(CROWD):
        x, y = -1.5 + (i % 4) * 1.0 + .3 * (i // 4 % 2), 1.4 + (i // 4) * 1.7
        a, b = FULL + i * .035, EMP + i * .03
        if a < t < b + .3 and t < S[2]:
            c.set(t, (x + .06 * math.sin(t * 23 + i), y), .25 * math.sin(t * 5 + i), .5, i, sad=True)
            c.r.scale = (1.05 * max(.01, back(t, a, .25)) * (1 - ease(t, b, .28)) + .001,) * 3
        else: c.set(t, None)
    # ベビーカーがすれ違う
    ARW.location = HIDE
    if S[2] - .1 <= t < S[3] - .12:
        u = ease(t, S[2] - .1, D[2] + .3)
        for i, (p, col) in enumerate(((MOM, 0), (DAD, 1))):
            r, b, f = ST[i]; q = 1 - 2 * i; y = (8.6 - 7.0 * u) if i == 0 else (1.0 + 7.4 * u); x = -.95 * q
            r.location = (x, y, .04 * abs(math.sin(t * 16))); r.rotation_euler = (0, 0, 0 if i == 0 else math.pi); b.rotation_euler = (0, .12 * math.sin(t * 9 + i), 0)
            p.set(t, (x, y + 1.35 * q), 0 if i == 0 else math.pi, 1, i)
        k = max(.001, back(t, at(2, 1) + 1.0, .3)); show(ARW, t > at(2, 1) + 1.0, (0, .9, .02)); ARW.scale = (k * 1.05, 1, 1)
    # ハンガーの服と、たたむ服の山
    for i, (s, b, f) in enumerate(HERO):
        show(s, hero, (-2.0 + 2.0 * i, 1.2, 2.95 + hop(t, S[3] + .25 + i * .18, .35, .3))); f.set(t, ph=i)
        b.rotation_euler = (0, .14 * math.sin(t * 4 + i * .8), 0)
    for i, o in enumerate(PILE):
        g = t - PILEOUT - (5 - i) * .06; on = hero and t > S[3] + .7
        z = .12 + i * .21 + 2.2 * (1 - ease(t, S[3] + .7 + i * .05, .25))
        if g > 0: z += 7 * g - 9 * g * g
        show(o, on and g < 1.2, (0 + (max(0, g) * 9 * (1 if i % 2 else -1)), -.6, z)); o.rotation_euler = (0, max(0, g) * 6 * (1 if i % 2 else -1), 0)
    # 店員さんは2人
    if S[4] - .12 <= t < S[5] - .15:
        a = S[4]
        for i, c in enumerate(CLERK):
            q = 1 - 2 * i; ks = [(a + .1, (-q * 1.0, 2.2)), (a + 1.0, (-q * 1.1, 6.0)), (a + 1.9, (-q * 1.2, 8.6)), (a + 2.6, (-q * .95, 4.0))]
            p, y, w = follow(t, ks); c.set(t, p, y, w, i, wave=t > a + 2.5)
    else: [c.set(t, None) for c in CLERK]
    # 町：混んだら、もう1軒
    sh = 1 if FULL and at(5, 0) < t < SPLIT + .8 else 0
    tm = S[5] - .15 <= t < S[6]
    for i, (r, f) in enumerate(SHOP):
        x = (TX - 1.9, TX + 3.0, TX + 8)[i]
        if i == 0:
            show(r, tm, (x - .4 * ease(t, NEW, .6), 2.2, 0)); q = sh * .035 * math.sin(t * 34); r.scale = (1 + q + .06 * sh, 1, 1 - q)
            f.set(t, sad=t < SPLIT + .6)
        elif i == 1:
            k = max(.001, back(t, NEW + .1, .45)); show(r, tm and t > NEW + .1, (x - .5, 2.2, 0)); r.scale = (k, k, k * (1 + .1 * math.sin((t - NEW) * 16) * math.exp(-(t - NEW) * 4 if t > NEW else 0))); f.set(t, ph=1)
        else: show(r, False)
    for i, o in enumerate(SWEAT):
        u = (t * 1.5 + i * .27) % 1; show(o, tm and t < SPLIT + .5, (TX - 1.9 + (-1 if i % 2 else 1) * (1.7 + u * .5), .8, 2.6 + .5 * math.sin(u * 3) - u * .6))
    for i, c in enumerate(TOWN):
        if not tm: c.set(t, None); continue
        row, col = i // 5, i % 5; h1 = (TX - 1.9 - 1.7 + col * .85 + row * .3, -.8 - row * 1.0)
        ks = [(S[5] - .3, (h1[0] - 3.5 + col * 1.4, h1[1] - 1.6)), (S[5] + .5 + i * .02, h1)]
        if i % 2: ks += [(SPLIT + i * .06, h1), (SPLIT + .95 + i * .06, (TX + 1.0 + (i // 2) * .78, -1.0 - (i // 2 % 2) * .9))]
        p, y, w = follow(t, ks); c.set(t, p, y if w > .1 else math.pi if t < NEW else 0, w, i, jump=hop(t, SPLIT + 1.2 + i * .03, .35, .3))
    # 費用がへると、同じ売上でも利益がふえる
    e = ease(t, BAR, .9); ch = 3.7 - 1.9 * e; ph = 4.7 - ch; w = 1 + .02 * math.sin(t * 8)
    CR.scale = (w, 1, ch); PR.scale = (w, 1, ph); PR.location.z = ch; CE.location.z = ch / 2; PE.location.z = ch + ph / 2 + .05
    CF.set(t, sad=e > .3); PF.set(t, ph=1); pk = .55 + .45 * e; PE.scale = (pk,) * 3; PE.location.y = .8 * (pk - 1)
    for i, o in enumerate(COINS):
        u = (t - BAR - .4 - i * .09) / .8; q = 1 if i % 2 else -1
        show(o, 0 < u < 1, (CX + q * (.6 + u * (1.6 + i * .12)), -1, 4.6 + 3 * u - 4.5 * u * u)); o.rotation_euler = (0, 0, u * 7)

run(update, dict(clerk0=(-1.0, 4.0, 3.1), clerk1=(1.0, 4.0, 3.1), arw=(0, .9, 0), cost=(CX, -.8, .9), prof=(CX, -.8, 4.0), top=(CX, -.8, 5.3), s1=(TX - 2.3, 0, 4.2), s2=(TX + 2.5, 0, 4.2), pile=(0, -.6, 1.5)))
