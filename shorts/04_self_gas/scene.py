"""セルフのガソリンスタンド。手前の給油場から、壁が下がって裏の部屋へ。店員がボタンを押すと光が走り、ガソリンが出る"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../common"))
from kit import *

RED, CREAM, WH2 = mat("F2413D", .35, coat=.4), mat("FFF0D9", .7), mat("FFFFFF", .4)
GREY, DARK, STEEL = mat("9AA6BC", .8), mat("232B45", .5), mat("C9CED6", .25, 1)
GAS, SKIN, GLASS = mat("FF9A1F", .3, emit=1.0), mat("FFCF9E", .5), mat("9BE3FF", .15, coat=1)
G_ON, SCR = mat("1FD35F", .4, emit=.8), mat("7FD0F2", .5, emit=.35)

# 背景・地面
box((90, .2, 60), (0, 34, 12), mat("6CCBF0", .9, emit=.25), bevel=0)
box((90, 80, .3), (0, 10, -.15), GREY, bevel=0)
box((7.4, 3.4, .06), (.3, .2, .03), mat("AEB8CB", .8), bevel=.02)
for x in (-3.6, 4.2): box((.12, 7, .03), (x, 1.5, .02), WH2, bevel=0)
CAN = empty()                                           # 屋根（引きの場面では上に外れる）
box((9.4, 5, .75), (.3, 1.4, 6.6), WH2, CAN, .1); box((9.5, 5.1, .28), (.3, 1.4, 6.6), RED, CAN, .08)
for x in (-3.9, 4.5): box((.32, .32, 6.4), (x, 2.6, 3.2), WH2, CAN, .06)

# 店：手前の壁は下に下がる
box((8.2, .25, 7.2), (0, 13, 3.6), CREAM)
for x in (-4.0, 4.0): box((.25, 4.6, 7.2), (x, 10.8, 3.6), CREAM)
box((8, 4.4, .1), (0, 10.8, .05), mat("E2B88A", .7), bevel=0)
WALL = empty((0, 8.45, 0)); box((8.2, .25, 7.2), (0, 0, 3.6), CREAM, WALL)
box((8.5, .5, .8), (0, -.1, 6.9), RED, WALL, .1); text("SELF", .85, (0, -.4, 6.9), WHITE, WALL)
box((2.0, .12, 3.6), (0, -.14, 1.8), DARK, WALL); box((1.7, .06, 3.2), (0, -.2, 1.75), GLASS, WALL)
for x in (-2.6, 2.6): box((2.0, .12, 2.0), (x, -.14, 2.7), WH2, WALL); box((1.75, .06, 1.75), (x, -.2, 2.7), GLASS, WALL)

# ---------- キャラ ----------
def car(col, parent=None):
    """-y を向いた車。前面に顔"""
    r = empty((0, 0, 0), parent); b = empty((0, 0, 0), r); m = mat(col, .25, coat=1)
    box((2.0, 3.0, .95), (0, 0, .85), m, b, .26); box((1.7, 1.75, .85), (0, .25, 1.6), m, b, .28)
    box((1.42, .06, .5), (0, -.63, 1.64), GLASS, b, .1)
    for s in (-1, 1):
        box((.06, 1.25, .46), (s * .85, .25, 1.64), GLASS, b, .1)
        for y in (-.9, .95):
            cyl(.38, .3, (s * .92, y, .38), DARK, r, rot=(0, math.pi / 2, 0), bevel=.07); cyl(.19, .32, (s * .93, y, .38), WH2, r, rot=(0, math.pi / 2, 0))
    box((1.9, .16, .2), (0, -1.5, .5), WH2, b, .07)
    cyl(.17, .08, (1.01, -.15, 1.02), DARK, b, rot=(0, math.pi / 2, 0))
    return r, b, Face(b, 0, -1.53, 1.0, 1.75)
def pump(parent=None, face=True):
    r = empty((0, 0, 0), parent)
    box((1.35, .95, .25), (0, 0, .12), STEEL, r); box((1.2, .8, 2.9), (0, 0, 1.6), WH2, r, .14); box((1.24, .84, .55), (0, 0, 2.95), RED, r, .14)
    box((1.24, .84, .3), (0, 0, .55), RED, r, .05); box((.95, .06, .5), (0, -.41, 2.32), DARK, r, .05)
    return r, Face(r, 0, -.42, 1.62, 1.35) if face else None
def man(top, cap=None, hair="5B3A29"):
    r = empty(); b = empty((0, 0, 0), r)
    ball(.5, (0, 0, .62), mat(top, .5), b, (1, .85, 1.15), 32); ball(.47, (0, 0, 1.45), SKIN, b, seg=32)
    if cap:
        ball(.5, (0, .05, 1.6), mat(cap, .5), b, (1, .97, .82), 32); box((.72, .4, .07), (0, -.48, 1.72), mat(cap, .5), b, .03)
    else: ball(.5, (0, .07, 1.56), mat(hair, .6), b, (1, .97, .92), 32)
    f = Face(b, 0, -.43, 1.4, 1.05)
    for q in (-1, 1): ball(.17, (q * .22, -.05, .1), DARK, r, (1, 1.4, .7))
    return r, b, f, [ball(.15, (0, 0, 0), SKIN, r) for _ in range(2)]

CAR, CB, CF = car("FFC928"); CAR.location = (-.95, .1, 0); CAR.rotation_euler = (0, 0, -.36)
PMP, PF = pump(); PMP.location = (2.25, .7, 0)
BAR = box((1, .05, .2), (.5, 0, 0), GAS, empty((1.85, .25, 2.32)), .02)       # 給油メーター
# ノズルとホース（車の給油口は計算で出す）
ca, sa = math.cos(-.36), math.sin(-.36)
INL = (-.95 + 1.01 * ca + .15 * sa, .1 + 1.01 * sa - .15 * ca, 1.02)
NZ = empty(INL); NZ.rotation_euler = (0, .25, -.36)
cyl(.06, .45, (.12, 0, 0), STEEL, NZ, rot=(0, math.pi / 2, 0)); box((.42, .2, .26), (.5, 0, 0), RED, NZ, .06); box((.34, .13, .08), (.5, 0, -.24), DARK, NZ, .02)
HS = Vector((INL[0] + .62, INL[1] - .36, INL[2] - .15)); HE = Vector((1.65, .35, 2.2))
def bez(u):
    a, b, c, d = HS, HS + Vector((.55, -.35, -1.35)), HE + Vector((-.45, -.6, -2.1)), HE
    return a * (1 - u) ** 3 + b * 3 * u * (1 - u) ** 2 + c * 3 * u * u * (1 - u) + d * u ** 3
line([tuple(bez(i / 30)) for i in range(31)], .075, DARK)
FLOW = [ball(.13, HIDE, GAS, seg=14) for _ in range(11)]
CUS, CUB, CUF, CUH = man("3A86FF"); CUS.location = (1.02, 1.0, 0); CUS.scale = (1.3,) * 3
QS = [text("?", .9, HIDE, mat("FF3D7F", .4, emit=.7)) for _ in range(2)]

# ---------- 裏の部屋 ----------
STF, STB, STFC, STH = man("F2413D", cap="F2413D"); STF.location = (0, 10.9, .72); STF.scale = (1.45,) * 3
box((4.6, 1.1, .18), (0, 9.6, 1.35), mat("C98B5A", .5), bevel=.06); box((4.3, .9, 1.3), (0, 9.65, .65), mat("F6D7AE", .6), bevel=.05)
box((1.0, .8, .22), (0, 9.5, 1.54), DARK, bevel=.07); BTN = cyl(.32, .26, (0, 9.45, 1.74), G_ON, bevel=.07)
box((5.7, .2, 3.0), (0, 12.6, 5.2), DARK, bevel=.12)
PANX = (-1.38, 1.38)
for x in PANX: box((2.55, .06, 2.6), (x, 12.46, 5.2), SCR, bevel=.05)
MN = empty((PANX[0], 12.35, 4.25)); MN.scale = (.56, .1, .56)                 # 画面1：給油のようす
mr, mb, mf = car("FFC928", MN); mr.location = (-.75, 0, 0); mp, _ = pump(MN, False); mp.location = (1.35, 0, 0)
line([(.3, -.8, 1.0), (.55, -.8, .5), (.9, -.8, 1.0), (.95, -.8, 2.2)], .08, DARK, MN)
FIRE = empty((PANX[1], 12.3, 5.1)); FL = empty((0, 0, 0), FIRE)               # 画面2：火気なし
prism([(-.5, -.45), (-.3, -.75), (.3, -.75), (.5, -.45), (.48, 0), (.3, .4), (.16, .15), (0, .8), (-.2, .25), (-.36, .4), (-.5, 0)], .12, (0, 0, 0), mat("FF6A1F", .5, emit=.5), FL, .05)
prism([(-.26, -.5), (0, -.65), (.26, -.5), (.24, -.2), (0, .15), (-.24, -.2)], .12, (0, -.07, 0), mat("FFD23A", .5, emit=.5), FL, .04)
FFC = Face(FL, 0, -.16, -.3, .75)
RING = empty((0, -.2, 0), FIRE); line([(math.cos(i * math.pi / 20) * .98, 0, math.sin(i * math.pi / 20) * .98) for i in range(41)], .09, mat("FF2A2A", .4, emit=.6), RING)
line([(-.69, 0, .69), (.69, 0, -.69)], .09, mat("FF2A2A", .4, emit=.6), RING)

# 光の線：ボタン → 給油機
def wire(px, py): j = 3.0 if py < 3 else 6.9; return [(0, 9.0, .08), (0, j, .08), (px, j, .08), (px, py, .08)]
WIRES = [wire(2.25, 1.3), wire(-1.15, 5.1), wire(4.2, 5.1)]
ON = mat("35F07A", .4, emit=1.6)
for w in WIRES[:1]: line(w, .05, mat("5D6A86", .6))
PUL = [[ball(.17, HIDE, ON, seg=14) for _ in range(9)] for _ in WIRES]
# 引きの場面に来る車2台
EXT = []
for i, (c, px) in enumerate((("FF7FB0", -1.15), ("4FD1A5", 4.2))):
    r, b, f = car(c); p, pf = pump(); EXT.append((r, b, f, p, pf, px))

area((-5, -8, 13), (0, 1, 1), 5, 1300, (1, .95, .87)); area((7, -7, 7), (0, 1, 1), 5, 600, (.86, .93, 1)); area((0, 6.6, 8.5), (0, 11, 2), 3, 420, (1, .95, .88)); area((0, 5.5, 4.5), (0, 11, 2.6), 3, 150, (1, .95, .88))

# ---------- 進行 ----------
C0 = ((.32, 0, 2.6), (.32, -12.6, 3.8)); CLOSE = ((.3, 0, 1.75), (-.1, -11.0, 3.7)); ROOM = ((0, 11, 3.55), (0, -1.2, 4.6)); BTC = ((0, 10.2, 2.35), (0, 3.6, 4.7)); WIDE = ((.35, 4.6, .6), (.35, -9.8, 16.2))
REV = S[0] + D[0] * .4; PRESS = S[3] + D[3] * .3; GAS0 = PRESS + 1.15; HOME = END - 1.25; WAVE = S[6] + D[6] * .3; BACKR = S[4] + D[4] * .48
MOVES = [(REV, .75, ROOM), (S[1] - .35, .7, CLOSE), (S[2] - .35, .75, ROOM), (S[3] - .25, .5, BTC), (PRESS + .25, .8, CLOSE), (BACKR, .75, ROOM), (S[5] - .2, .9, WIDE), (WAVE, .8, ROOM), (HOME, .95, C0)]
TAPS = [S[0] + D[0] * .72, S[0] + D[0] * .9]; GOFF = S[6] - .1
CHK = [S[2] + D[2] * .4, S[2] + D[2] * .7]
json.dump(dict(rev=REV, press=PRESS, gas=GAS0, home=HOME, wave=WAVE, back=BACKR, taps=TAPS, chk=CHK), open(f"{W}/events.json", "w"))
wob = lambda t, w, a: a * math.sin(t * w)
def dip(t, a): return max(0, math.sin(math.pi * cl((t - a) / .28)))

def update(t):
    look(*cams(t, C0, MOVES)); le = t - END
    WALL.location.z = -7.4 * (ease(t, REV + .05, .5) - ease(t, HOME + .25, .6))
    CAN.location.z = 16 * (ease(t, S[5] - .2, .5) - ease(t, WAVE + .1, .5))
    gas = GAS0 < t < GOFF; sad = t < REV + .5 or S[1] - .4 < t < GAS0 or t > HOME
    # 車・給油機・お客さん（最初と最後の動きは周期をそろえてつなぐ）
    p = t if t < END / 2 else le
    CB.location.z = .05 * abs(math.sin(t * 9)) if gas else 0
    CB.location.z += hop(t, GAS0 + .1, .4, .3) + hop(t, GAS0 + .55, .35, .2); CB.rotation_euler = (0, wob(p, 5, .035) if sad else 0, 0)
    CF.set(t, sad); PF.set(t, sad, 1); PMP.rotation_euler = (0, wob(p, 6, .03) if sad else wob(t, 12, .015) if gas else 0, 0)
    CUB.rotation_euler = (0, wob(p, 5, .06), -.25); CUF.set(t, sad, 2); CUB.location.z = hop(t, GAS0 + .2, .4, .25)
    CUH[0].location = tuple((Vector((NZ.location.x + .5, NZ.location.y - .22, 1.08)) - CUS.location) / 1.3); CUH[1].location = (.5, -.2, .75 + (.55 * ease(t, GAS0, .3) if gas else 0))
    j = dip(t, S[1] + .35) + dip(t, S[1] + .8) + dip(t, S[1] + 1.25); NZ.rotation_euler = (0, .25 + .13 * j, -.36)
    for i, q in enumerate(QS):
        show = t < REV + .4 or t > HOME + .1; k = 1 if t < REV + .4 else ease(t, HOME + .1, .4)
        q.location = (-1.75 + i * 3.2, -.9, 3.05 + i * .2 + .1 * math.sin(p * 6 + i)) if show else HIDE; q.scale = (k,) * 3; q.rotation_euler = (math.pi / 2, wob(p, 4, .15), 0)
    BAR.parent.scale = (max(.001, .8 * cl((t - GAS0) / (GOFF - GAS0))) if t < HOME + .4 else .001, 1, 1)
    for i, o in enumerate(FLOW):
        u = ((t * .9 + i / 11) % 1); d = (t - GAS0) * 1.6
        o.location = bez(1 - u) if gas and u < d else HIDE
    # 店員
    tap = sum(dip(t, a) for a in TAPS) + dip(t, PRESS) + sum(dip(t, S[5] + .5 + k * .8) for k in range(4) if S[5] + .5 + k * .8 < WAVE - .3)
    k = 1.45; wv = ease(t, WAVE + .3, .3) * (1 - ease(t, HOME + .3, .3))
    look2 = ease(t, S[2] + .1, .3) * (1 - ease(t, S[3] - .3, .3)) + ease(t, BACKR + .4, .3) * (1 - ease(t, S[5] - .2, .3))
    side = .45 if t < CHK[0] + .3 or t > S[3] else -.45
    STB.rotation_euler = (-.12 * look2, 0, side * look2 + wob(t, 7, .07) * wv); STB.location.z = .04 * abs(math.sin(t * 5)) + hop(t, WAVE + .5, .4, .15)
    BTN.location.z = 1.74 - .13 * min(1, tap)
    # 手はボタンの上。押すと下がる。最後は手をふる
    q = min(1, tap); up = Vector((.95 - .85 * q, 9.35, 1.72 + .2 * q + .35 * math.sin(math.pi * q))); hi = Vector((1.15 + .22 * math.sin(t * 12), 10.4, 3.1))
    STH[0].location = (up.lerp(hi, wv) - Vector(STF.location)) / k; STH[1].location = (-.55, -.25, .85 + .5 * wv + .08 * math.sin(t * 12) * wv)
    STH[0].scale = (1.15,) * 3; STFC.set(t, ph=3)
    # 画面
    a = back(t, CHK[0], .3) if S[2] - .4 < t < S[3] else 1
    RING.scale = (max(.01, a),) * 3; FL.rotation_euler = (0, wob(t, 8, .08), 0); FFC.set(t, True, 1); mf.set(t, False, 1)
    mr.location.z = hop(t, CHK[1], .4, .3) + hop(t, BACKR + .9, .4, .3)
    # 光
    for w, ps in enumerate(PUL):
        L = length(WIRES[w])
        for i, o in enumerate(ps):
            o.location = HIDE
            if w == 0 and PRESS + .1 < t < S[5] - .3:
                s = (t - PRESS - .1) * 11 - i * .42
                if 0 < s < L: o.location = along(WIRES[w], s)
            elif S[5] + .5 < t < WAVE + .5:
                s = ((t - S[5] - .5) * 7 - i * L / 9); s = s % L if s > 0 else -1
                if s > 0: o.location = along(WIRES[w], s)
    # ほかの車
    for i, (r, b, f, pu, pf, px) in enumerate(EXT):
        on = S[5] - .6 < t < WAVE + .75; e = back(t, S[5] - .1 + i * .2, .5) * (1 - ease(t, WAVE + .15, .45))
        pu.location = (px, 4.5, 0) if on else HIDE; r.location = (px - 1.9 - (1 - ease(t, S[5] - .1 + i * .2, .7)) * 0, 4.3, 0) if on else HIDE
        pu.scale = r.scale = (max(.01, e),) * 3; b.location.z = .06 * abs(math.sin(t * 9 + i)); f.set(t, ph=i); pf.set(t, ph=i + 1)

run(update, dict(fire=(PANX[1], 12.3, 6.7), noz=(PANX[0], 12.3, 6.7), btn=(0, 9.45, 1.9), staff=(0, 10.9, 3.1), cus=(1.0, 1, 2.9), car=(-1, 0, 2.3), pump=(2.35, .7, 3.4)))
