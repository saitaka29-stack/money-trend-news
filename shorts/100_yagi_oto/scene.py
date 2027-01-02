"""音のオーディション。ヤギが歌い、指輪が勝ち、ヤギはまた出番を待つ（最後は最初の画に戻る）"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../common"))
from people import *
BAR = END / T["bars"]; e8 = BAR / 8
HOOK = [(0, 1, 0), (1, 1, 0), (2, 1.5, 7), (4, 1, 4), (5, 1, 4), (6, 2, 9)]
CUR, GOLD, WOOD = mat("5B2BB8", .8), mat("FFBE1A", .22, .85), mat("E39A4B", .45, coat=.3)
SILV, CREAM = mat("E8ECF4", .18, .9), mat("FFF6E6", .6)

# ---- ステージ（x=0） ----
box((60, 60, .3), (0, 0, -.75), mat("2A1B52", .9), bevel=0)
box((9, 5, .6), (0, .6, -.3), WOOD, bevel=.08)
for i in range(9): box((.03, 4.9, .01), (-4 + i, .6, .005), mat("B9742F", .6), bevel=0)
for i in range(34): cyl(.3, 11, (-7 + i * .425, 3.3 + .12 * (i % 2), 4.5), CUR if i % 2 else mat("6E39D6", .8), v=16, bevel=0)
for q in (-1, 1):
    for i in range(5): cyl(.36, 11, (q * (3.3 + i * .5), 2.2, 4.5), mat("FF4F8B", .7) if i % 2 else mat("E8336F", .7), v=16, bevel=0)
BULB = [ball(.13, (-4.2 + i * .7, -1.95, -.3), mat("FFE58A", .4, emit=3), seg=12) for i in range(13)]
# ヤギ
def goat():
    r = empty(); w, h, b = mat("FFFFFF", .75), mat("C79A62", .5), mat("F4DEC6", .6)
    for i in range(14):
        a = i * 2.4; ball(.36, (math.cos(a) * .42, .35 + math.sin(a) * .42, .95 + .32 * math.sin(i * 1.7)), w, r, seg=16)
    ball(.66, (0, .35, .95), w, r)
    for x in (-.35, .35):
        for y in (0, .7): cyl(.12, .5, (x, y, .28), b, r, .03); cyl(.14, .16, (x, y, .08), mat("4A3728", .5), r, .03)
    H = empty((0, -.25, 1.55), r)
    ball(.5, (0, 0, .28), w, H, (1, .9, 1)); ball(.36, (0, -.3, .08), b, H, (1, .85, .8))
    for q in (-1, 1):
        ball(.2, (q * .62, .02, .32), b, H, (1.5, .5, .7)).rotation_euler = (0, q * .45, 0)
        pts = [(q * (.2 + .1 * i), .05 + .06 * i * i * .25, .68 + .17 * i - .012 * i * i) for i in range(6)]
        for i, p in enumerate(pts): ball(.125 - .016 * i, p, h, H, seg=14)
    ball(.2, (0, .0, .78), w, H); ball(.14, (-.14, -.05, .72), w, H); ball(.14, (.14, -.05, .72), w, H)
    for q in (-1, 1): ball(.03, (q * .1, -.6, .17), mat("B98A72", .5), H, seg=10)
    f = Face(H, 0, -.43, .42, 1.15); [setattr(o, "hide_render", True) for o in f.m]
    for o in f.m: o.location = (0, -.17, -.3)
    M = ball(.15, (0, -.58, -.02), mat("7A1F2E", .5), H); TG = ball(.08, (0, -.05, -.05), PINK, M, (1.1, .9, .6))
    BR = ball(.13, (0, -.42, -.3), w, H, (.8, .7, 1.7))
    return r, H, f, M, BR
GO, GH, GF, GM, GB = goat()
MIC = empty((.95, -1.0, 0)); cyl(.3, .08, (0, 0, .04), EYE, MIC); cyl(.035, 1.7, (0, 0, .85), SILV, MIC); ball(.17, (-.06, -.03, 1.82), mat("3A3F4E", .4, .6), MIC, (1, 1, 1.2))
# 候補たち
def bubble():
    r = empty(); ball(.5, (0, 0, .55), mat("7FD8FF", .08, coat=1, emit=.15), r, seg=32); ball(.1, (-.2, -.4, .78), WHITE, r); return r, Face(r, 0, -.48, .55, .95)
def ringc():
    r = empty(); bpy.ops.mesh.primitive_torus_add(major_radius=.42, minor_radius=.12, location=(0, 0, .55), rotation=(math.pi / 2, 0, 0), major_segments=48)
    fin(bpy.context.object, GOLD, r); ball(.33, (0, .02, .55), CREAM, r, (1, .25, 1)); return r, Face(r, 0, -.12, .56, .8)
BU, BUF = bubble(); RI, RIF = ringc(); BU2, BUF2 = bubble(); RI2, RIF2 = ringc()
NC = [mat(c, .4, coat=.3) for c in ("FF5A5F", "FFB400", "2EC4B6", "3A86FF", "FF8FAB", "7BC950", "FF7F11", "9B6BFF")]
CROWD = []
for i in range(24):
    r = empty(); ball(.27, (0, 0, .28), NC[i * 3 % 8], r, (1.1, .8, .9), 16); box((.07, .07, .75), (.24, 0, .62), NC[i * 3 % 8], r, .02); box((.34, .07, .15), (.38, 0, .95), NC[i * 3 % 8], r, .03)
    CROWD.append((r, Face(r, -.02, -.21, .32, .5, cheeks=False), ((i % 8 - 3.5) * .8 + (.2 if i // 8 % 2 else -.2), 1.5 - (i // 8) * .72, 1.35 - (i // 8) * .62)))
STAND = [box((7, .72, h), (0, 1.5 - k * .72, h / 2), mat("8B5CF6", .6), bevel=.04) for k, h in ((0, 1.35), (1, .73))]
PROD = Person("3A86FF", "3A2A20", "", 1.0, glasses=True); CLIP = box((.5, .06, .62), (.0, -.62, .8), WOOD, PROD.b, .02); box((.4, .02, .5), (0, -.66, .79), WHITE, PROD.b, .01)

# ---- 娘の部屋（x=20） ----
def room(x, wall, floor):
    box((16, .3, 16), (x, 2.6, 5), mat(wall, .85), bevel=0); box((16, 14, .3), (x, -2, -.15), mat(floor, .7), bevel=0)
room(20, "FFD3DE", "FFEFD8")
for i in range(5): ball(.34, (17.2 + i * 1.4, 2.4, 5.0 + .35 * (i % 2)), NC[i], scale=(1, .15, 1)).name = "deco"
GIRL = Person("FF8FAB", "4A2E22", "twin", 1.15)
HP = mat("3A86FF", .35, coat=.5)
line([(math.cos(math.pi * i / 14) * .55, .02, 1.62 + math.sin(math.pi * i / 14) * .5) for i in range(15)], .05, HP, GIRL.b); [ball(.17, (q * .54, -.02, 1.52), HP, GIRL.b, (.6, 1, 1.1)) for q in (-1, 1)]
box((4.6, 1.1, .16), (20, -1.25, .92), WHITE, bevel=.05); [box((.16, .9, .9), (20 + q * 2.0, -1.25, .42), mat("FFC2D1", .5)) for q in (-1, 1)]
GO2, GH2, GF2, GM2, GB2 = goat()

# ---- 指輪が家具をたたく（x=40） ----
room(40, "BFE6D8", "E9C79A")
CAB = empty((40, .2, 0)); box((3.0, 1.2, 1.7), (0, 0, .95), WOOD, CAB, .08); box((3.2, 1.35, .14), (0, 0, 1.84), mat("C97F35", .4, coat=.4), CAB)
for z in (.62, 1.28): box((2.6, .08, .55), (0, -.62, z), mat("F2B468", .45, coat=.3), CAB); ball(.09, (0, -.7, z), GOLD, CAB)
for q in (-1, 1): box((.2, .9, .2), (q * 1.2, 0, .06), WOOD, CAB)
LAMP = empty((39.0, .25, 1.9)); cyl(.28, .08, (0, 0, .04), SILV, LAMP); cyl(.05, .6, (0, 0, .35), SILV, LAMP); cyl(.36, .42, (0, 0, .82), mat("FFF0B8", .5, emit=.9), LAMP)
KN = ring_wave("FF4F8B", 3, .045)

# ---- 画面を見ていなくても（x=60） ----
room(60, "3B4A8C", "56407A")
SOFA = mat("FF9F5A", .6); box((3.0, 1.1, .6), (60, .3, .5), SOFA, bevel=.15); box((3.0, .4, 1.3), (60, .85, 1.0), SOFA, bevel=.15); [box((.45, 1.1, 1.0), (60 + q * 1.5, .3, .62), SOFA, bevel=.15) for q in (-1, 1)]
USER = Person("2EC4B6", "2B211C", "", 1.0); MASK = box((.95, .2, .3), (0, -.38, 1.46), mat("7B61FF", .5), USER.b, .08)
TV = empty((58.55, -1.5, 0)); box((1.9, .2, 1.25), (0, 0, 1.0), EYE, TV, .05); box((1.7, .04, 1.05), (0, -.1, 1.0), mat("BFE9FF", .4, emit=.7), TV, .02); box((.6, .4, .3), (0, 0, .2), EYE, TV)
WV = ring_wave("FFE03A", 4, .035)
IDEA = empty((60.9, .1, 3.1)); ball(.62, (0, 0, .2), WHITE, IDEA, (1.25, .25, 1), 32); ball(.13, (-.55, 0, -.5), WHITE, IDEA); ball(.08, (-.72, 0, -.72), WHITE, IDEA); NT = note8(mat("FF4F8B", .4, emit=.3), 1.15, IDEA); NT.location = (-.12, -.25, .0)

for x in (0, 20, 40, 60): area((x - 4, -7, 9), (x, 0, 1), 4, 720, (1, .95, .87)); area((x + 5, -7, 5), (x, 0, 1), 5, 300, (.86, .92, 1))
area((0, -1, 9), (0, .3, 1), 1.2, 420, (1, .92, .75))

C0 = ((.05, -.3, 2.02), (.05, -7.2, 2.25)); SIDE = ((-.1, 0, 1.5), (-.1, -10.6, 2.6)); WIDE = ((0, .5, 1.75), (0, -14.6, 4.2)); GOATC = ((.1, -.2, 1.6), (.1, -8.4, 2.4))
ROOM = ((20, -.4, 1.45), (20, -10.2, 3.0)); ROOMC = ((20, 0, 1.75), (20, -7.6, 2.5))
CABC = ((40, 0, 2.0), (40, -9.0, 3.0)); CABZ = ((40, 0, 2.35), (40, -7.4, 3.0)); SOFC = ((59.5, 0, 1.65), (59.5, -10.4, 2.7)); END1 = ((0, 0, 1.7), (0, -11.5, 2.8))
CUT = .001
L2, D2 = S[2], D[2]; CROWDT = L2 + .1; GOATJ = L2 + D2 * .62
PICK = S[3] + D[3] * .6
KNOCK = [round((S[4] + D[4] * f) / (BAR / 4)) * (BAR / 4) for f in (.3, .48, .66)]
LOGO = S[5] + D[5] * .3; HOME = S[6] + D[6] * .52
MOVES = [(S[0] + .1, 1.0, GOATC), (S[1] - .1, .6, SIDE), (L2 - .1, .7, WIDE), (S[3] - .08, CUT, ROOM), (PICK - .3, .8, ROOMC), (S[4] - .08, CUT, CABC), (KNOCK[0] - .3, .7, CABZ), (S[5] - .08, CUT, SOFC), (S[6] - .08, CUT, END1), (HOME, 1.0, C0)]
FIN = END - BAR * .5
SONG = [(p * e8, d * e8) for p, d, _ in HOOK] + [(GOATJ, .55), (S[3] + D[3] * .62, .4), (END - 3 * e8, 2.8 * e8)]
json.dump(dict(crowd=CROWDT, goat=GOATJ, pick=PICK, knock=KNOCK, logo=LOGO, home=HOME, fin=SONG[-1][0]), open(f"{W}/events.json", "w"))

def sing(t, H, f, M, B, base=0, sad=False, ph=0):
    a = max([math.sin(math.pi * cl((t - s) / d)) ** .5 if 0 < t - s < d else 0 for s, d in SONG] + [0])
    M.scale = (.55 + .6 * a, .6, .25 + 1.15 * a); M.location.z = -.02 - .08 * a; B.location.z = -.3 - .14 * a
    H.rotation_euler = (-.22 * a + (.35 if sad else 0), .07 * math.sin(t * math.pi * 2 / (BAR / 2)), 0)
    f.set(t, False, ph); [setattr(o, "hide_render", True) for o in f.m]; M.hide_render = False
    if a: [setattr(e, "scale", (1.05, .5, .28)) for e in f.eyes]                     # 気持ちよさそうに目を閉じる
    return a
def update(t):
    look(*cams(t, C0, MOVES)); stage = t < S[3] - .08 or t >= S[6] - .08
    fin_ = t >= S[6] - .08
    sad = S[6] - .08 <= t < HOME - .1
    a = sing(t, GH, GF, GM, GB, 0, sad)
    gx, gz = 0, beat(t, BAR, .07)
    if S[1] - .2 < t < L2: gx = 1.25 * ease(t, S[1] - .2, .5)
    if L2 <= t < S[3]: gx = 1.25 * (1 - ease(t, L2 - .1, .5)); gz = hop(t, GOATJ, .5, .7) + hop(t, GOATJ + .55, .4, .4)
    if sad: gx, gz = 1.55, 0
    if HOME - .1 <= t: gx = 1.55 * (1 - ease(t, HOME - .1, .7)); gz += hop(t, HOME - .1, .7, .5) * (t < HOME + .6)
    GO.location = (gx, -.6, gz); GO.rotation_euler = (0, 0, .25 * (S[1] < t < L2) + .2 * sad)
    MIC.location = (.95 + (0 if t < S[1] or t > HOME else 6 * ease(t, S[1] - .2, .4)), -1.25, 0)
    for i, b in enumerate(BULB): k = 1.25 if int(t / (BAR / 4)) % 2 == i % 2 else .75; b.scale = (k,) * 3
    # 担当者
    w = ease(t, S[1] - .3, .6); PROD.at(t, -4.5 + 3.1 * w, -.8, 0, .25, arms=(.5, .9 if (t * 2) % 1 < .5 else 1.1), walk=1 if 0 < w < 1 else 0, sad=t < S[1] + D[1] * .9, tilt=.1 * math.sin(t * 4), ph=1)
    if not S[1] - .3 < t < L2 - .05: PROD.r.location = HIDE
    # 候補がどんどん集まる
    on = L2 - .1 < t < S[3]
    for o in STAND: o.location.z = (1.35 if o is STAND[0] else .73) / 2 if on else -60
    for i, (r, f, p) in enumerate(CROWD):
        s = CROWDT + i * D2 * .5 / 24; u = back(t, s, .3); r.location = (p[0], p[1], (p[2] if i < 16 else 0) + beat(t + i * .1, BAR, .12)) if on and t > s else HIDE
        if i // 8 == 2: r.location.y = .12
        r.scale = (max(.01, u),) * 3; r.rotation_euler = (0, .12 * math.sin(t * 6 + i), 0); f.set(t, ph=i * .3)
    # 指輪と泡
    for o, f, x in ((BU, BUF, -2.0), (RI, RIF, 2.0)):
        o.location = (x, -.9, beat(t + .1 * x, BAR, .15)) if on and t > CROWDT + .4 else HIDE; o.scale = (1.25,) * 3; f.set(t, ph=x)
    if fin_:
        RI.location = (-1.1, -.5, .72 + beat(t, BAR, .2)) if t < HOME + 1.2 else HIDE; RI.scale = (1.5,) * 3
    PODB.location.z = .36 if fin_ and t < HOME + 1.2 else -60; PODB.location.x = -1.1 - 5 * ease(t, HOME - .1, .9)
    if fin_ and t < HOME + 1.2: RI.location.x = PODB.location.x
    # 娘が選ぶ
    q = ease(t, PICK, .4); GIRL.at(t, 20, .2, .62, -.35 * q + .25 * math.sin(t * 3) * (1 - q), up=hop(t, PICK, .45, .3) + beat(t, BAR, .05), arms=(.2, .2 + 1.6 * q), sad=False, ph=1)
    rm = S[3] - .1 <= t < S[4] - .08; z = 1.0
    BU2.location = (18.7, -1.35, z + beat(t, BAR, .1)) if rm else HIDE; BUF2.set(t, q > .5)
    GO2.location = (19.95, -1.5, z - .02) if rm else HIDE; GO2.scale = (.42,) * 3; sing(t, GH2, GF2, GM2, GB2, sad=q > .5, ph=.4)
    # 指輪
    if rm: RI2.location = (21.3, -1.35, z + beat(t + .2, BAR, .1) + .55 * q); RI2.scale = (1 + .45 * q,) * 3; RI2.rotation_euler = (0, 0, .5 * math.sin(t * 9) * q)
    elif S[4] - .08 <= t < S[5] - .08:
        h = min([abs(t - k) for k in KNOCK]); RI2.scale = (1.55,) * 3; y = 1.92 + min(.75, 5 * h)
        RI2.location = (40.2, -.15, y); RI2.rotation_euler = (0, .3 * min(1, h * 4), 0)
    else: RI2.location = HIDE
    RIF2.set(t, ph=2)
    sh = max([math.exp(-(t - k) * 9) if t >= k else 0 for k in KNOCK]); CAB.scale = (1 + .05 * sh, 1, 1 - .07 * sh); LAMP.location.z = 1.9 + .25 * sh * abs(math.sin(t * 20))
    last = max([k for k in KNOCK if k <= t] + [-9])
    for i, o in enumerate(KN): u = (t - last - i * .1) / .7; o.location = (40.2, -.5, 2.1) if 0 < u < 1 else HIDE; o.scale = (.3 + 1.5 * cl(u),) * 3
    # ソファ
    USER.at(t, 60, .05, .62, .0, up=beat(t, BAR, .05) + hop(t, LOGO + 1.0, .4, .2), arms=(.3 + 1.1 * ease(t, LOGO + .9, .3), .3), ph=2, tilt=.06 * math.sin(t * 3))
    for i, o in enumerate(WV):
        u = ((t - S[5]) * .8 + i / 4) % 1; o.location = (58.55 + 1.3 * u, -1.6 + .6 * u, 1.0 + .6 * u) if S[5] < t < S[6] else HIDE; o.scale = (.3 + 1.1 * u,) * 3
    k = max(.01, back(t, LOGO + .8, .4)); IDEA.scale = (k,) * 3; NT.rotation_euler = (0, .2 * math.sin(t * 8), 0)
PODB = box((1.5, 1.1, .72), (0, -.5, .36), GOLD, bevel=.06)
run(update, dict(goat=(0, -.6, 3.4), g2=(1.5, -.6, 3.1), prod=(-1.4, -.8, 2.4), ring=(20, 0, 3.0), kn=(40, 0, 3.9), idea=(60.9, 0, 4.0), pod=(-1.1, -.5, 2.4)))
