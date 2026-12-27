"""新幹線の車内清掃。散らかった車内 → 駅 → 1人1両の分担 → 仕上げ → 時間どおりに発車"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../common"))
from kit import *

SHELL, SEAT, SEAT2 = mat("F4F6FA", .3, coat=.4), mat("2F6BE6", .6), mat("22469E", .6)
AIS, STEEL, ORG, YEL = mat("AEB9CC", .5), mat("B9C2D0", .35, .6), mat("FF7F11", .35, coat=.4), mat("FFD21F", .4)
GLASS, WOOD, STRAW, RED = mat("BFE6FF", .3, emit=.5), mat("A8703A", .6), mat("F2C14E", .7), mat("E5383B", .35, coat=.4)
NAVY, TEAL = mat("22304F", .5), mat("14B8A6", .35, coat=.5)

def broom(col="FF7F11", cap_="22469E"):                 # ほうきのキャラ（帽子つき）
    r = empty(); m = mat(col, .35, coat=.4)
    prism([(-.55, 0), (.55, 0), (.34, .75), (-.34, .75)], .42, (0, 0, 0), STRAW, r, .06)
    for i in range(5): box((.03, .03, .55), (-.36 + i * .18, -.225, .28), mat("D9A130", .7), r, 0)
    box((.86, .5, .16), (0, 0, .78), m, r, .06); cyl(.09, 1.0, (0, .12, 2.0), WOOD, r)
    ball(.46, (0, 0, 1.28), mat("FFE3C2", .5), r, (1, .85, .92), 32)
    ball(.47, (0, .05, 1.5), mat(cap_, .5), r, (1, .88, .72), 32); box((.6, .2, .07), (0, -.4, 1.55), mat(cap_, .5), r, .03)
    return r, Face(r, 0, -.375, 1.22, 1.0)

# ---- 車内（手前から奥へ通路が続く） ----
ROWS = 9; GAP = 1.55
box((7.2, 17, .3), (0, 6, -.15), AIS, bevel=0); box((1.2, 17, .04), (-.6 + .1, 6, .01), mat("8FA0BD", .6), bevel=0)
for q in (-1, 1):
    box((.25, 17, 4.6), (q * 3.65, 6, 2.2), SHELL, bevel=0); box((1.0, 17, .1), (q * 3.1, 6, 4.0), SHELL, bevel=.03)
    for j in range(ROWS): box((.06, .95, 1.05), (q * 3.5, j * GAP + .1, 2.35), GLASS, bevel=.1)
box((30, .3, 16), (0, 14.3, 7.6), mat("DCE8F7", .5, emit=.25)); box((1.5, .1, 3.0), (-.5, 14.1, 1.5), mat("7FB2E5", .3, coat=.5), bevel=.08)
box((3.4, .1, .75), (-.5, 14.05, 3.7), mat("14110F", .3), bevel=.05)
def seat(n):
    r = empty(); w = .92
    for i in range(n):
        x = (i - (n - 1) / 2) * (w + .06)
        box((w, .8, .26), (x, -.08, .55), SEAT, r, .1); s = box((w, .26, 1.25), (x, .32, 1.15), SEAT, r, .11); s.rotation_euler = (-.16, 0, 0)
        h = box((w * .72, .3, .34), (x, .41, 1.62), WHITE, r, .07); h.rotation_euler = (-.16, 0, 0)
    box((n * w * .9, .4, .4), (0, 0, .22), NAVY, r, .05)
    return r
SEATS = [(seat(2 if q < 0 else 3), q, j) for j in range(ROWS) for q in (-1, 1)]
def sx(q): return -2.35 if q < 0 else 1.75
HB, HBF = broom()
# ゴミと忘れ物
JUNK = []
for k in range(26):
    e = empty(); c = ("E5383B", "2EC4B6", "FF8FAB", "7BC950")[k % 4]
    if k % 3 == 0: cyl(.15, .42, (0, 0, .15), mat(c, .4, coat=.4), e, rot=(0, math.pi / 2, .6)); cyl(.155, .1, (0, 0, .15), WHITE, e, rot=(0, math.pi / 2, .6))
    elif k % 3 == 1: ball(.2, (0, 0, .18), mat("FFFDF6", .8), e, (1.1, .9, .8), 8); ball(.13, (.14, .05, .24), mat("FFFDF6", .8), e, seg=8)
    else: box((.42, .3, .14), (0, 0, .09), mat(c, .5), e, .03)
    JUNK.append((e, [-.75, .3, -1.3, -.15, .65][k % 5] * (1 if k < 9 else .6) - .15 + .1 * math.sin(k * 3), -3.3 + k * .42))
UMB = empty(); cyl(.03, 1.5, (0, 0, .75), WOOD, UMB)
bpy.ops.mesh.primitive_cone_add(radius1=.2, radius2=.03, depth=1.0, location=(0, 0, .55), rotation=(math.pi, 0, 0), vertices=16); fin(bpy.context.object, mat("FF4D8D", .4, coat=.4), UMB, .01)
UF = Face(UMB, 0, -.2, .85, .5)

# ---- 駅のホーム（別の場所） ----
X = 60
box((50, 70, .3), (X, 15, -1.6), mat("8C97AB", .9), bevel=0); box((60, .2, 40), (X, 48, 14), mat("8FD3F4", .9, emit=.45), bevel=0)
box((5.2, 60, 1.5), (X + 4.8, 18, -.75), mat("DDE3EC", .6), bevel=.05); box((.35, 60, .04), (X + 2.65, 18, .02), YEL, bevel=0)
for q in (-1, 1): box((.14, 60, .14), (X - .4 + q * .9, 18, -1.38), STEEL, bevel=0)
for j in range(5): box((.3, .3, 6), (X + 6, 3 + j * 6, 3), WHITE)
box((4, 34, .25), (X + 5.6, 16, 6.1), mat("F59E0B", .5))
TR = empty((X - .4, 0, 0))
box((3.5, 40, 3.1), (0, 23.5, 1.05), SHELL, TR, .5)
ball(1, (0, 3.6, .55), SHELL, TR, (1.76, 5.0, 2.05), 48)
box((3.56, 40, .22), (0, 23.5, .75), TEAL, TR, .03)
for j in range(16): box((3.56, .75, .62), (0, 5.5 + j * 1.6, 1.65), EYE, TR, .1)
ball(1, (0, 1.1, 1.93), EYE, TR, (1.02, 1.5, .62), 32)
TF = Face(TR, 0, -1.16, .75, 3.0)
for o in TF.m: o.location.y = -.2
box((3.3, 7, .2), (0, 6.2, -.62), TEAL, TR, .08)
box((1.0, .08, 1.9), (1.74, 8.2, 1.1), GLASS, TR, .05).rotation_euler = (0, 0, math.pi / 2)
def peg(c):
    r = empty(); ball(.36, (0, 0, .42), mat(c, .5), r, (1, .9, 1.25)); ball(.33, (0, 0, 1.05), mat("FFD9B3", .5), r)
    return r, Face(r, 0, -.29, 1.05, .75)
PEG = [peg(c) for c in ("FF5A5F", "FFB400", "3A86FF", "8338EC", "7BC950", "FF8FAB")]
SW, SWF = broom()

# ---- 1人1両（車両を上から見る） ----
Y5 = -90
box((60, 60, .3), (0, Y5, -.6), mat("FFC94D", .85), bevel=0)
CARS = []
for i in range(5):
    e = empty((0, Y5 + 6.0 - i * 3.0, 0)); CARS.append(e)
    box((6.6, 2.4, .3), (0, 0, -.2), AIS, e, .1)
    for y in (-1.2, 1.2): box((6.6, .16, .75), (0, y, .12), SHELL, e, .05)
    for x in (-3.3, 3.3): box((.16, 2.5, .75), (x, 0, .12), SHELL, e, .05)
    for k in range(6):
        for y, h in ((.72, .7), (-.78, .55)):
            box((.5, h, .3), (-2.6 + k * 1.04, y, .15), SEAT, e, .06); box((.16, h, .6), (-2.4 + k * 1.04, y, .3), SEAT2, e, .05)
TEAM = [broom(c, h) for c, h in (("FF7F11", "22469E"), ("E5383B", "0F766E"), ("2EC4B6", "7C2D12"), ("8338EC", "B91C1C"), ("7BC950", "22469E"))]

area((-1, -7, 9), (0, 5, 1), 5, 900, (1, .96, .9)); area((0, 5, 5.6), (0, 6, 0), 5, 330, (1, .97, .92)); area((0, 11, 5.4), (0, 11, 0), 3, 160, (1, .97, .92))
area((0, -9, 2.6), (0, 0, 1.2), 3, 260, (1, .95, .9)); area((X + 1, -14, 3), (X + 1, 0, 1), 4, 500, (1, .95, .9))
area((X - 6, -12, 12), (X, 2, 0), 6, 2300, (1, .95, .88)); area((X + 9, -8, 7), (X, 4, 1), 5, 900, (.88, .94, 1))
area((-5, Y5 - 9, 13), (0, Y5, 0), 6, 1900, (1, .95, .88)); area((7, Y5 - 4, 9), (0, Y5, 0), 5, 700, (.88, .94, 1))

IN0 = ((-.2, 2.5, 1.35), (-.35, -8.2, 5.1)); IN1 = ((-.4, 2.2, 1.0), (-.45, -7.0, 3.6)); IN2 = ((-.1, 3.4, 1.0), (-.2, -8.0, 6.3))
ST0 = ((X + .9, 2, 1.0), (X + 3.0, -16, 4.6)); ST1 = ((X + 1.5, 4.5, 1.0), (X + 5.6, -10.5, 5.6)); ST2 = ((X + .7, 2, .8), (X + 2.0, -15, 2.6))
a6, d6 = S[5], D[5]; TURN = a6 + d6 * .28; LOST = a6 + d6 * .5; GO = S[6] + D[6] * .55; BACK = END - .7
JOIN = [S[4] + .25 + i * .22 for i in range(5)]; SWEEP = S[0] + D[0] * .4
json.dump(dict(turn=TURN, lost=LOST, go=GO, back=BACK, join=JOIN, sweep=SWEEP, off=S[2] + .1, on=S[2] + D[2] * .75), open(f"{W}/events.json", "w"))
SC = [(-1, "in0"), (S[1] - .15, "st0"), (S[2] - .15, "st1"), (S[3] - .15, "in1"), (S[4] - .15, "cars"), (S[5] - .15, "in2"), (S[6] - .15, "go"), (BACK, "in0")]

def update(t):
    a, k = [s for s in SC if s[0] <= t][-1]; u = t - a
    bg.inputs[0].default_value = (.8, .88, 1, 1)
    if k == "in0":
        s = 0 if a > 0 else u; look(*[mix(p, q, .5 * ease(s, SWEEP, 1.6)) for p, q in zip(IN0, IN1)])
    elif k == "st0": look(*cams(u, ST0, [(.8, 2, ST2)]))
    elif k == "st1": look(*cams(u, ST1, []))
    elif k == "in1": look(*IN1)
    elif k == "in2": look(*[mix(p, q, ease(u, 0, 3)) for p, q in zip(IN2, IN0)])
    elif k == "cars": look((0, Y5 - 2.0, 0), (0, Y5 - 11.6 + .4 * u, 17.6 - .4 * u))
    else: look(*cams(t, ST2, [(GO, 1.2, ((X + .7, 2, 1.6), (X + 2.6, -15.5, 3.6)))]))
    # 車内
    clean = 0 if k == "in0" else 0
    if k == "in0" and a < 0: front = -3.6 + 13 * ease(t, SWEEP, S[1] - SWEEP - .2)
    elif k == "in2": front = -3.6 + 14 * ease(t, S[5], d6 * .42)
    else: front = -9
    for i, (e, x, y) in enumerate(JUNK):
        g = cl((front - y) / .8); e.location = (x, y + 1.2 * g, .02 + 1.6 * math.sin(math.pi * g) + (.05 * abs(math.sin(t * 6 + i)) if k == "in1" else 0)) if g < 1 else HIDE
        e.scale = (1.7 * (1 - g * .8),) * 3; e.rotation_euler = (4 * g, 0, i * 1.7)
    HB.scale = (1.15,) * 3; HB.rotation_euler = (0, 0, 0); hy = max(-1.2, front - .2); fast = -3.55 < front < 9.3
    HB.location = (-.5 + (.35 * math.sin(t * 16) if fast else 0), hy if k != "in1" else -.9, .02 + (abs(math.sin(t * 16)) * .12 if fast else .03 * math.sin(t * 6)))
    HB.rotation_euler = (0, .22 * math.sin(t * 16) if fast else .05 * math.sin(t * 5), 0)
    if k == "in1": HB.rotation_euler = (0, .1 * math.sin(t * 13), .5 * math.sin(t * 8)); HB.location.z = .1 * abs(math.sin(t * 11))
    if k == "in2" and front > 9: HB.location = (-.5, 1.0, hop(t, LOST + .5, .4, .4) + hop(t, LOST + 1.0, .4, .3)); HB.rotation_euler = (0, 0, 0)
    HBF.set(t, sad=k == "in1")
    for s, q, j in SEATS:
        r = ease(t, TURN + j * .09, .45) if k == "in2" else 0
        s.location = (sx(q), j * GAP, 0); s.rotation_euler = (0, 0, math.pi * (1 + r) if k != "in2" else math.pi * r)
    if k == "in2":
        e = ease(t, LOST, .5); UMB.location = mix((1.0, .1, .75), (.45, .6, .95), e); UMB.location.z += .9 * math.sin(math.pi * e) + hop(t, LOST + .5, .4, .4) * (e >= 1); UMB.scale = (1.15,) * 3; UMB.rotation_euler = (0, .5 * (1 - e), 0)
    elif k in ("in0", "in1"): UMB.location = (.75, .3, .15); UMB.rotation_euler = (0, .55, 0); UMB.scale = (1.15,) * 3
    else: UMB.location = HIDE
    UF.set(t, ph=2)
    # 駅
    TF.set(t, ph=1); arr = 1 - ease(t, S[1] - .5, 1.2); leave = max(0, t - GO)
    TR.location = (X - .4, 26 * arr + (0 if k != "go" else -5.5 * leave ** 2.2), .04 * abs(math.sin(t * 9)) if k == "go" or arr > 0 else 0)
    door = (X + 1.6, 8.2); mid = S[2] + D[2] * .5
    for i, (p, f) in enumerate(PEG):
        f.set(t, ph=i); on = i >= 3; st = (S[2] - .1 + i * .25) if not on else (S[2] + D[2] * .74 + (i - 3) * .22)
        wait = (X + 3.6 + (i % 3) * .95, 4.6 - (i % 3) * .7) if on else (X + 4.0 + (i % 3) * .9, 1.0 + (i % 3) * .8)
        g = ease(t, st, .9); g = 1 - g if on else g; x, y = mix(door, wait, g)
        p.location = (x, y, .0 + abs(math.sin(t * 12 + i)) * .14 * (0 < g < 1)) if (g > .02 and k in ("st1", "st0", "go")) and not (k == "go") and not (k == "st0" and not on) else HIDE
        p.scale = (1.2,) * 3
    SWF.set(t); SW.scale = (1.2,) * 3
    if k == "st1": g = ease(t, S[2] + D[2] * .28, .5) - ease(t, S[2] + D[2] * .68, .4); SW.location = (X + 3.0, 4.2, abs(math.sin(t * 12)) * .2); SW.scale = (max(.01, g) * 1.35,) * 3; SW.rotation_euler = (0, .2 * math.sin(t * 12), 0)
    elif k == "go": SW.location = (X + 3.6, .6, hop(t, S[6] + .3, .4, .3) + hop(t, GO, .4, .4)); SW.scale = (1.5,) * 3; SW.rotation_euler = (.38 * math.sin(math.pi * cl((t - S[6] - D[6] * .2) / 1.1)), 0, 0)   # おじぎで見送り
    else: SW.location = HIDE
    # 1人1両
    for i, (r, f) in enumerate(TEAM):
        g = back(t, JOIN[i], .35); w = cl((t - S[4] - D[4] * .45) / .3); f.set(t, ph=i)
        r.location = (-2.2 + 2.2 * (1 - math.cos(max(0, t - S[4] - D[4] * .45) * 2.6)) * w if w else -2.2, CARS[i].location.y - .1, .05 + (4 * (1 - cl((t - JOIN[i]) / .3)) ** 2) + abs(math.sin(t * 11 + i)) * .12 * w)
        if t < JOIN[i]: r.location = HIDE
        r.scale = (.92,) * 3; r.rotation_euler = (-.55, .2 * math.sin(t * 13 + i) * w, 0); CARS[i].location.z = -hop(t, JOIN[i] + .25, .25, .15)

run(update, dict(board=(-.5, 14, 3.7), umb=(.45, .6, 2.4), seat=(1.75, 3, 1.8), junk=(-.5, 1.5, .4), door=(X + 1.6, 8.2, 2.6)))
