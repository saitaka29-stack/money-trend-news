"""駅の断面。改札→階段→ホーム→電車。メロディが届く範囲で、人が走ったり歩いたりする"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../common"))
from kit import *

H = 4.2; FLR, WALL, SH = mat("C9C2E2", .6), mat("FFE9C9", .85, emit=.12), mat("FFFFFF", .4)
box((80, .3, 60), (0, 14, 12), mat("8FD3FF", .9, emit=.5), bevel=0); box((40, 5.6, 1), (0, -1.6, -.5), FLR, bevel=.06); box((60, 60, .3), (0, 0, -3), mat("6C7A9C", .9), bevel=0)
box((40, .34, .04), (0, .62, .01), mat("FFC81E", .5), bevel=.01); box((40, .1, .5), (0, -4.42, -.4), mat("8E9BC0", .6), bevel=0)
for i in range(-9, 10): box((.03, 5.4, .02), (i * 1.1, -1.6, .005), mat("ABA2CC", .6), bevel=0)
# 上の階と階段
box((9, 2.2, .34), (4.8, .3, H - .17), mat("B7A7E8", .5, coat=.2), bevel=.05); box((9, .16, 2.5), (4.8, 1.4, H + 1.25), WALL, bevel=.02); box((9.4, 2.7, .22), (4.8, .2, H + 2.6), mat("7B61D9", .4, coat=.3), bevel=.07)
NST = 12; X1, X2 = .35, -3.0
for i in range(NST):
    x = X1 + (X2 - X1) * (i + .5) / NST; z = H * (1 - (i + 1) / NST); box(((X1 - X2) / NST + .02, 1.5, .24), (x, .25, z + .02), mat("CFC3F2", .5) if i % 2 else SH, bevel=.03)
for y in (-.52, 1.02): line([(X1, y, H + .75), (X2, y, .75)], .055, mat("7B61D9", .4, coat=.4)); line([(X1, y, H - .12), (X2 + .1, y, -.08)], .11, mat("B7A7E8", .5))
for q in (0, .33, .66, 1): line([(X1 + (X2 - X1) * q, -.52, H * (1 - q)), (X1 + (X2 - X1) * q, -.52, H * (1 - q) + .75)], .04, mat("7B61D9", .4))
GATE = empty((2.55, 0, H))
for y in (-.62, 1.0): box((.95, .24, .82), (0, y, .41), mat("4C7DFF", .4, coat=.4), GATE, .08); box((.5, .2, .06), (.05, y, .84), mat("2EE59D", .3, emit=.6), GATE, .02)
GF = Face(GATE, 0, -.75, .5, .8)
CLK = empty((1.5, 1.25, H + 1.75)); cyl(.42, .12, (0, 0, 0), SH, CLK, rot=(math.pi / 2, 0, 0)); ring(.42, .05, mat("FF7F50", .4), CLK); line([(0, -.1, 0), (0, -.1, .28)], .03, EYE, CLK); line([(0, -.1, 0), (.18, -.1, .06)], .03, EYE, CLK)
for x, z, k in ((-2.4, 8.2, 1), (2.6, 9.3, .8), (-2.0, 6.3, .7)):
    for dx, r in ((-.6, .42), (0, .6), (.6, .45)): ball(r * k, (x + dx * k, 9, z), mat("FFFFFF", .9, emit=.35), None, (1.2, .5, .8), 20)

# 電車（ドアは x=.9〜2.3）
CR, BL, IN = mat("FFFDF5", .3, coat=.6), mat("26B6A6", .35, coat=.6), mat("FFD79A", .7, emit=.35)
TR = empty(); D1, D2, TOP = .9, 2.3, 3.45
for a, b in ((-9, D1), (D2, 11)): box((b - a, .3, TOP - .1), ((a + b) / 2, 1.5, (TOP + .1) / 2), CR, TR, .05); box((b - a, .06, .34), ((a + b) / 2, 1.34, .62), BL, TR, .01)
box((D2 - D1 + .1, .3, .85), ((D1 + D2) / 2, 1.5, TOP - .425), CR, TR, .03); box((20, 2.6, .3), (1, 2.6, TOP + .08), BL, TR, .1); box((20, .1, 3.4), (1, 3.9, 1.7), IN, TR, 0); box((20, 2.5, .12), (1, 2.7, .02), mat("B08968", .7), TR, 0)
for x in (-2.55, 4.0): box((1.75, .08, 1.0), (x, 1.36, 2.15), mat("BFE6FF", .12, coat=1), TR, .08)
DOOR = [empty((0, 0, 0), TR) for _ in range(2)]
for q, d in zip((-1, 1), DOOR):
    x = 1.6 + q * .35; box((.7, .1, 2.5), (x, 1.62, 1.33), mat("DDE6F0", .3, coat=.6), d, .03); box((.42, .13, 1.0), (x, 1.61, 1.75), mat("BFE6FF", .12, coat=1), d, .05)
TF = Face(TR, -.32, 1.31, 1.85, 1.75)

def speaker(k, col):
    r = empty(); b = empty((0, 0, 0), r); box((1.25 * k, .6 * k, .95 * k), (0, 0, 0), mat(col, .35, coat=.6), b, .13 * k)
    for x in (-.62, .62): cyl(.3 * k, .12 * k, (x * k * 1.12, -.12 * k, 0), mat("2C2A4A", .5), b, rot=(math.pi / 2, 0, 0), bevel=.03); cyl(.17 * k, .16 * k, (x * k * 1.12, -.13 * k, 0), mat("8C88B8", .4), b, rot=(math.pi / 2, 0, 0), bevel=.03)
    return r, b, Face(b, 0, -.31 * k, .06 * k, 1.05 * k)
HX, HZ = -.05, 3.3
HS, HB, HF = speaker(.82, "FF5A8A"); line([(0, 0, .3), (0, 0, .75)], .05, SH, HS)
TX, TZ = 1.6, 2.98
TS, TB, TSF = speaker(.56, "FFC21A")
BELL = empty(); BB = empty((0, 0, 0), BELL); cyl(.62, .2, (0, 0, 0), mat("D9A21B", .3, .2, coat=.5), BB, rot=(math.pi / 2, 0, 0), bevel=.08); ball(.56, (0, -.05, 0), mat("FF4338", .25, coat=.9), BB, (1, .55, 1), 32); BF = Face(BB, 0, -.33, .02, 1.15)
NOTEM = [mat(c, .35, emit=.35, coat=.5) for c in ("FF4FA0", "3A86FF", "FFB400", "8338EC", "2EC47A", "FF7F11")]
def note(m):
    r = empty()
    for x in (-.2, .2): ball(.14, (x, 0, 0), m, r, (1.2, .8, .85), 16); line([(x + .13, 0, 0), (x + .13, 0, .56)], .035, m, r)
    prism([(-.11, .48), (.36, .55), (.36, .68), (-.11, .61)], .08, (0, 0, 0), m, r, .02); return r
NOTES = [note(m) for m in NOTEM]
BIG = [ring(1, .014, mat("FF4FA0", .4, emit=1.1)) for _ in range(6)]; SML = [ring(1, .035, mat("12C9A8", .4, emit=1.1)) for _ in range(3)]
ZIG = empty(); [line([(math.cos(a) * r0, 0, math.sin(a) * r0), (math.cos(a) * r1, 0, math.sin(a) * r1)], .05, mat("FF3344", .4, emit=.8), ZIG) for i in range(14) for a in [2 * math.pi * i / 14] for r0, r1 in [(.8, 1.15 + .25 * (i % 2))]]

# 乗客。改札→階段→ホーム→電車の道を、同じ間隔で歩く
PEO = [Person(c, hair=h) for c, h in (("3A86FF", "5B3A29"), ("FF5A8A", "2E2320"), ("7BC950", "C98A3B"), ("FFB400", "3B2A22"), ("8338EC", "5B3A29"), ("FF7F11", "2E2320"), ("2EC4B6", "7A4B2A"), ("FF5A5F", "3B2A22"))]
ROUTE = [(5.2, .2, H), (X1, .2, H), (X2, .2, 0), (X2 + .15, -.55, 0), (1.35, -.55, 0), (1.6, .9, .05), (1.6, 2.7, .1), (4.6, 3.1, .1)]
CUM = [0]; [CUM.append(CUM[-1] + math.dist(a, b)) for a, b in zip(ROUTE, ROUTE[1:])]
SP = 2.75; CYC = SP * len(PEO)
TURN = [-1.15, -1.15, 0, 1.15, 2.6, 3.1, 1.6]

area((-5, -10, 13), (0, 0, 3), 6, 1900, (1, .96, .9)); area((7, -7, 9), (0, 0, 2.5), 5, 800, (.9, .94, 1))

# ---------- 時間割 ----------
SWAP = S[1] + 2.3; CLOSE = S[3] + 2.3; REOPEN = S[4] + .1; ON = S[4] + 1.75
def runk(t): return max(ease(t, .3, .25) * (1 - ease(t, S[1] - .1, .1)), ease(t, S[3] + .9, .35) * (1 - ease(t, S[3] + 2.75, .2)))
def stop(t): return ease(t, S[2] + 1.6, .3) * (1 - ease(t, S[3] + .7, .3))          # 曲に気づいて立ち止まる
n = 60; DS, PH = [0.], [0.]
for i in range(int(END * n) + 2):
    t = i / n; r = runk(t); g = 1 - stop(t); DS.append(DS[-1] + (.95 * g * (1 - r) + 5.2 * r) / n); PH.append(PH[-1] + (6 * g * (1 - r) + 15 * r) / n)
at = lambda L, t: L[min(int(max(0, t) * n + .5), len(L) - 1)]
gD = -at(DS, END) % CYC; gP = -at(PH, END) % (2 * math.pi)
fixk = lambda t: ease(t, S[1] + .8, 1.2)                         # つなぎ目の帳じりは、人が映らない寄りの間に合わせる
dist_ = lambda t: at(DS, t) + gD * fixk(t); phase = lambda t: at(PH, t) + gP * fixk(t)
MEL = [(.05, S[1] - .15), (SWAP + .15, S[4] - .1)]; TML = [(ON, END)]
json.dump(dict(swap=SWAP, close=CLOSE, reopen=REOPEN, on=ON, mel=MEL, run=[[.35, S[1] - .1], [S[3] + 1.0, S[3] + 2.85]], stop=S[2] + 1.6), open(f"{W}/events.json", "w"))

def view(x, z, w, dx=-.9, up=1.3): d = w / .48; return ((x, 0, z), (x + dx, -math.sqrt(d * d - dx * dx), z + up))
C0, C1, C2, C4 = view(-.05, 3.55, 7.5), view(HX, 3.25, 4.3), view(-.05, 3.2, 7.5), view(1.5, 2.15, 4.7)
MOVES = [(S[1] - .3, .6, C1), (S[2] - .15, .7, C2), (S[4] - .1, .8, C4), (S[5] - .15, .8, C0)]
INSIDE = CUM[5]

def update(t):
    look(*cams(t, C0, MOVES)); r = runk(t); st = stop(t); ph = phase(t); D = dist_(t); near = S[1] + .25 < t < S[2] - .1 or S[4] + .6 < t < S[5] - .1
    for i, p in enumerate(PEO):
        d = (D + i * SP) % CYC; seg = 0
        while seg < len(ROUTE) - 2 and d > CUM[seg + 1]: seg += 1
        hide = d >= CUM[-1] - .3 or S[1] + .3 < t < S[2] - .3 or (t > CLOSE + .1 and t < REOPEN + .5 and d > CUM[4] + .5)
        if t > CLOSE - .1 and t < S[4] + .5 and not hide: d = min(d, CUM[4] - .05 - .02 * i); seg = min(seg, 3)      # 閉まったドアの前で止まる
        q = along(ROUTE, d); p.root.location = q if not hide else HIDE; p.root.scale = (.64,) * 3
        a, b = TURN[max(0, seg)], TURN[min(len(TURN) - 1, seg + 1)]; turn = a + (b - a) * ease(d, CUM[seg + 1] - .35, .35)
        turn = turn * (1 - .75 * st) if seg < 4 else turn; lost = ease(t, CLOSE + .2, .3) * (1 - ease(t, S[4] + .3, .2))
        p.walk(ph + i * 1.3, (.55 + .6 * r) * (1 - st) * (1 - lost * (1 - r)), turn, hop(t, S[2] + 1.7 + i * .06, .35, .3)); p.body.rotation_euler.y += (.3 if TURN[seg] > 0 else -.3) * r * (seg < 4)
        for h in p.hands: h.location.z = .72 + .28 * r * abs(math.sin(ph + i * 1.3 + (h is p.hands[0]) * 1.6))
        p.face.set(t, sad=r > .5 or lost > .5, ph=i * .4)
    c = ease(t, CLOSE - .15, .3) * (1 - ease(t, REOPEN, .5))
    DOOR[0].location.x, DOOR[1].location.x = -.66 * (1 - c), .66 * (1 - c)
    TF.set(t, sad=CLOSE < t < S[4], ph=1); GF.set(t, ph=2); GATE.location.z = H
    # ベル → ホームのスピーカー → 電車のスピーカー
    ring_ = S[1] - .1 < t < SWAP - .1; e = ease(t, S[1] - .25, .25) * (1 - back(t, SWAP - .15, .25))
    BELL.location = (HX, -.75, HZ + .05) if S[1] - .25 < t < SWAP + .1 else HIDE; k = max(.01, e) * 1.25; BELL.scale = (k,) * 3; BB.rotation_euler = (0, .16 * math.sin(t * 66) * ring_, 0); BB.location.x = .05 * math.sin(t * 81) * ring_; BF.set(t, sad=True)
    ZIG.location = (HX, -.8, HZ + .05) if ring_ and int(t * 8) % 2 else HIDE; ZIG.scale = (1.05 + .12 * math.sin(t * 50),) * 3
    playing = any(a <= t < b for a, b in MEL); tp = t >= ON
    k = 1 if t < S[1] - .15 else max(.01, back(t, SWAP, .35)); show = t < S[1] - .15 or t > SWAP; HS.location = (HX, -.6, HZ) if show else HIDE
    bt = abs(math.sin(t * math.pi / .42)); HS.scale = (k * (1 + .07 * bt * playing), k, k * (1 - .06 * bt * playing)) if show else (1,) * 3; HB.rotation_euler = (0, .07 * math.sin(t * math.pi / .42) * playing, 0)
    HF.set(t, ph=3)
    if S[4] + .3 < t < END - .3:
        for e_ in HF.eyes: e_.scale = (1.25, .5, .16)          # 役目を終えて、おやすみ
    g = back(t, S[4] + 1.35, .4) if t < S[5] + 5 else 1; g = max(.01, g) if t > S[4] else 1; w_ = 1 + .55 * (ease(t, S[4] + 1.35, .3) - ease(t, S[5] - .2, .5))
    TS.location = (TX, 1.12, TZ); k = g * w_; TS.scale = (k * (1 + .07 * bt * tp), k, k * (1 - .06 * bt * tp)); TB.rotation_euler = (0, .07 * math.sin(t * math.pi / .42) * tp, 0); TSF.set(t)
    # 音の輪：ホームからは改札まで、電車からはドアのまわりだけ
    for i, w in enumerate(BIG):
        u = (t / 1.7 + i / len(BIG)) % 1; born = t - u * 1.7; ok = any(a - .02 <= born and t < b for a, b in MEL); s = .5 + 4.9 * u
        w.location = (HX, -1.0, HZ) if ok else HIDE; w.scale = (s, s, max(.05, 1.6 * (1 - u) + .2))
    for i, w in enumerate(SML):
        u = (t / 1.3 + i / 3) % 1; born = t - u * 1.3; s = .35 + .95 * u; w.location = (TX, .75, TZ - .25 * u) if tp and born >= ON - .02 else HIDE; w.scale = (s, s, max(.05, 1 - u))
    for i, o in enumerate(NOTES):
        u = (t / 2.2 + i / len(NOTES)) % 1; born = t - u * 2.2; sd = -1 if i % 2 else 1; o.rotation_euler = (0, .3 * math.sin(t * 5 + i), 0); k = min(1, u * 6) * min(1, (1 - u) * 5)
        if any(a <= born and t < b for a, b in MEL): o.location = (HX + sd * (.7 + 2.2 * u), -1.3, HZ - .1 + .9 * u + .25 * math.sin(u * 9 + i)); k *= .85
        elif tp and born >= ON: o.location = (TX + sd * (.45 + .5 * u), .6, TZ - .5 + .5 * u + .1 * math.sin(u * 9 + i)); k *= .5
        else: o.location = HIDE; k = .01
        o.scale = (max(.01, k),) * 3

run(update, dict(stairs=(-1.9, -.5, 3.0), gate=(2.55, -.7, H + 1.05), door=(1.6, 1.3, 1.4), ts=(TX, 1.1, TZ + .55), hs=(HX, -.6, HZ + .5)))
