"""無音のアルバム。にぎやかなステージ → 音が止まる → 眠るファンの横でスマホが一晩中再生 → 無料ライブ"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../common"))
from kit import *

GOLD, WOOD, DARK = mat("FFBE1A", .22, .85), mat("D98E4A", .45, coat=.3), mat("241B3A", .6)
RED, BLUE, TEAL, CREAM = mat("E8364F", .6), mat("2F7BF6", .3, coat=.5), mat("21BFA6", .3, coat=.5), mat("FFF4E0", .4, coat=.3)
STEEL, NAVY, SCR = mat("D5DAE2", .2, 1), mat("22304F", .5), mat("16264F", .3, emit=.25)
LIME = mat("3DF08A", .4, emit=1.2)
BX = 40                                                # 寝室は x=40 に置く
STOP = S[0] - .18                                      # ここで音がプツッと止まる
LIVE = S[5] + D[5] * .5                                # 無料ライブに切り替わる
COIN0 = S[0] + D[0] * .6

# ---------- ステージ ----------
box((40, 40, .3), (0, 5, -.75), DARK, bevel=0)
box((7.6, 6.4, .6), (0, .9, -.3), WOOD, bevel=.1)
for i in range(-3, 4): box((.025, 6.2, .02), (i, .9, .003), mat("B8703A", .6), bevel=0)
for i in range(22): cyl(.3, 9, (-5.0 + i * .476, 3.9 + .12 * (i % 2), 3.7), RED, v=20, bevel=0)
box((40, .3, 30), (0, 5.2, 8), mat("2B1740", .8), bevel=0)
box((11, .5, .9), (0, 3.3, 7.4), mat("B81E3C", .6), bevel=.15)
LAMPS = [ball(.13, (-3.3 + i * .6, -2.28, -.3), mat("FFE58A", .4, emit=2.2), seg=12) for i in range(12)]
CONES = []
for q in (-1, 1):
    box((1.15, .9, 2.9), (q * 2.95, 2.3, 1.45), mat("2A2340", .5), bevel=.08)
    for z, r in ((.85, .42), (2.05, .34)):
        cyl(r + .07, .06, (q * 2.95, 1.84, z), STEEL, rot=(math.pi / 2, 0, 0)); CONES.append(ball(r, (q * 2.95, 1.84, z), mat("4A4266", .5), scale=(1, .35, 1)))

def drum():
    r = empty((0, 1.5, 0)); b = empty((0, 0, 0), r)
    cyl(.95, .9, (0, 0, .98), BLUE, b, .05, (math.pi / 2, 0, 0)); cyl(1.0, .12, (0, -.45, .98), GOLD, b, .04, (math.pi / 2, 0, 0)); cyl(.88, .1, (0, -.5, .98), CREAM, b, .03, (math.pi / 2, 0, 0))
    for q in (-1, 1): cyl(.42, .45, (q * .5, .05, 2.15), BLUE, b); cyl(.43, .06, (q * .5, .05, 2.39), CREAM, b)
    cy = []
    for q in (-1, 1): cyl(.035, 2.5, (q * 1.35, .1, 1.3), STEEL, r); c = empty((q * 1.35, .1, 2.6), r); cyl(.52, .04, (0, 0, 0), GOLD, c, .01); cy.append(c)
    st = []
    for q in (-1, 1): e = empty((q * .75, -.55, 2.95), r); box((.07, .07, .95), (0, 0, -.1), WOOD, e, .03); ball(.15, (0, 0, .38), CREAM, e, seg=14); st.append(e)
    return r, b, cy, st, Face(b, 0, -.56, 1.08, 1.5)
def guitar():
    r = empty((-1.6, -.25, 0)); b = empty((0, 0, 0), r); m = mat("FF8A1F", .3, coat=.6)
    ball(.72, (0, 0, .82), m, b, (1, .3, .92), 32); ball(.52, (0, 0, 1.52), m, b, (1, .36, .85), 32)
    box((.2, .14, 1.5), (0, -.1, 2.5), mat("6B3F22", .5), b); box((.38, .15, .5), (0, -.08, 3.4), m, b, .06)
    for k in range(3): box((.015, .02, 1.9), (-.05 + k * .05, -.2, 2.35), STEEL, b, 0)
    for q in (-1, 1):
        ball(.15, (q * .28, -.05, .1), NAVY, r, (1, 1.3, .7))
        for z in (3.27, 3.5): ball(.06, (q * .24, -.08, z), GOLD, b, seg=10)
    return r, b, Face(b, 0, -.24, .95, 1.25)
def keys():
    r = empty((1.75, -.25, 0)); b = empty((0, 0, 0), r)
    box((1.75, .75, .62), (0, 0, 1.15), TEAL, b, .1); ks = []
    for i in range(8): ks.append(box((.175, .5, .1), (-.7 + i * .2, -.08, 1.5), WHITE, b, .02))
    for i in (0, 1, 3, 4, 5): box((.1, .3, .1), (-.6 + i * .2, .05, 1.56), EYE, b, .02)
    for q in (-1, 1): box((.14, .14, .9), (q * .65, 0, .42), NAVY, r, .03)
    return r, b, ks, Face(b, 0, -.4, 1.2, 1.15)
DR, DB, CY, ST, DF = drum(); GR_, GB, GF = guitar(); KR, KB, KS, KF = keys()

def note(m):
    r = empty(); ball(.17, (0, 0, 0), m, r, (1.15, .6, .85), 14); box((.05, .06, .62), (.16, 0, .3), m, r, .01); box((.26, .06, .11), (.28, 0, .56), m, r, .02).rotation_euler = (0, .5, 0); return r
NC = [mat(c, .4, emit=.5) for c in ("FFE03A", "FF6FA5", "5BE8FF", "8CF06A")]
NOTES = [note(NC[i % 4]) for i in range(10)]
COINS = []
for i in range(30):
    e = empty(); cyl(.25, .07, (0, 0, 0), GOLD, e, .02, (math.pi / 2, 0, 0), 24); cyl(.17, .09, (0, 0, 0), mat("FFD95A", .25, .7), e, .01, (math.pi / 2, 0, 0), 20); COINS.append(e)

# スマホ（原点＝下の端）
def phone(k=1):
    r = empty(); box((1.5, .2, 2.7), (0, 0, 1.35), mat("F7F8FC", .25, coat=.6), r, .1); box((1.34, .05, 2.5), (0, -.1, 1.35), SCR, r, .02)
    f = Face(r, 0, -.15, 1.98, 1.15, ink=WHITE)
    return r, f
BP, BPF = phone()                                      # ステージに出てくる大きいスマホ
text("無音アルバム", .2, (0, -.14, 1.47), mat("FFE03A", .4, emit=.9), BP)
ROWS = []
for i in range(4):
    z = 1.16 - i * .26; text(str(i + 1), .15, (-.53, -.14, z), WHITE, BP); box((.6, .02, .025), (-.08, -.14, z), mat("8FA3D8", .4, emit=.6), BP, 0); text("0:3" + "1212"[i], .13, (.45, -.14, z), WHITE, BP)

# 観客
CROWD = []
for i in range(11):
    e = empty(); c = mat(("FFB400", "2EC4B6", "FF5A8A", "8338EC", "7BC950")[i % 5], .5)
    ball(.36, (0, 0, 0), mat(("5B3A29", "2B2233", "A8652F")[i % 3], .6), e, seg=20); ball(.42, (0, 0, -.6), c, e, (1, .8, 1), 20)
    for q in (-1, 1): ball(.11, (q * .48, 0, .28), mat("FFCF9E", .5), e, seg=12); line([(q * .36, 0, -.5), (q * .48, 0, .25)], .07, c, e)
    CROWD.append((e, -3.0 + (i % 6) * 1.15 + (.55 if i >= 6 else 0), -2.95 - (.75 if i >= 6 else 0)))
SIGN = empty(); box((4.4, .18, 1.0), (0, 0, 0), mat("FFE03A", .4, emit=.35), SIGN, .1); text("FREE LIVE", .66, (0, -.11, 0), mat("E8364F", .5), SIGN)
for q in (-1, 1): box((.05, .05, 3), (q * 1.7, 0, 1.9), STEEL, SIGN, 0)

# ---------- 寝室 ----------
box((56, 90, .3), (BX, 20, -.15), mat("35407F", .9), bevel=0); box((56, .3, 60), (BX, 34, 10), mat("1B2459", .9), bevel=0)
STAR = mat("FFF3B0", .4, emit=2.5)
for i in range(46): ball(random.uniform(.05, .13), (BX + random.uniform(-15, 15), 33, random.uniform(3, 26)), STAR, seg=8)
MOON = ball(1.7, (BX, 32, 12), mat("FFE58A", .5, emit=.9), scale=(1, .4, 1), seg=32)
SK = mat("FFCF9E", .5); QC = ["FF7FA3", "4DA3FF", "FFC23D", "6BD08A", "A37BFF", "FF8A5B"]
BEDS = []
for j in range(4):
    for i in range(3):
        r = empty((BX + (i - 1) * 4.5, j * 4.7, 0)); q = mat(QC[(i * 2 + j + 5) % 6], .7); n = len(BEDS)
        box((2.1, 3.2, .45), (0, 0, .35), WOOD, r, .08); box((2.0, 3.0, .35), (0, 0, .7), CREAM, r, .12); box((2.2, .2, 1.9), (0, 1.65, .95), WOOD, r, .12)
        box((1.35, .75, .32), (0, 1.1, .98), WHITE, r, .15)
        h = empty((0, .85, 1.38), r); h.rotation_euler = (-.55, 0, 0)
        ball(.52, (0, 0, 0), SK, h, seg=32); ball(.55, (0, .09, .1), mat(("5B3A29", "2B2233", "C77A35")[(i + j) % 3], .6), h, (1, .95, .95), 32); f = Face(h, 0, -.48, -.06, 1.15)
        b = ball(1, (0, -.45, .88), q, r, (1.02, 1.2, .48), 32); box((2.08, 2.1, .2), (0, -.5, .84), q, r, .09); box((2.0, .32, .16), (0, .42, 1.02), WHITE, r, .07)
        box((1.0, .9, .75), (1.75, .35, .375), WOOD, r, .07); ball(.07, (1.75, -.13, .42), GOLD, r, seg=10)
        p, pf = phone(); p.parent = r; p.location = (1.75, .3, .75); p.scale = (.68,) * 3
        box((1.0, .03, .15), (0, -.14, .62), mat("5468A8", .4, emit=.3), p, .01); bar = box((1, .04, .15), (.5, 0, 0), LIME, None, .0); hb = empty((-.5, -.15, .62), p); bar.parent = hb
        prism([(-.13, -.16), (.17, 0), (-.13, .16)], .04, (0, -.14, 1.12), WHITE, p, .01)
        BEDS.append((r, h, f, b, p, pf, hb, n))
BEDS.sort(key=lambda b: 0 if b[7] == 1 else 1)
FLY = [cyl(.27, .09, (0, 0, 0), GOLD, None, .02, (math.pi / 2, 0, 0), 20) for _ in range(48)]
PILE = []
for i in range(90):                                    # 手前に積もるコインの山
    a = i * 2.4; q = math.sqrt(((i * 37) % 90 + .5) / 90) * (1 - .55 * i / 90); z = .06 + i / 90 * 1.25 * (1 - q * .55)
    PILE.append(cyl(.29, .1, (0, 0, 0), GOLD, None, .02, (random.uniform(-.25, .25), random.uniform(-.25, .25), 0), 18)); PILE[-1]["p"] = (BX + 2.1 * q * math.cos(a), -4.3 + 1.0 * q * math.sin(a), z)
BAN = empty(); cyl(.78, .14, (0, 0, 0), mat("FF2A2A", .4, emit=.4), BAN, .05, (math.pi / 2, 0, 0)); box((1.05, .1, .26), (0, -.07, 0), WHITE, BAN, .03)

area((-5, -8, 11), (0, 0, 1), 4, 1000, (1, .94, .85)); area((6, -7, 6), (0, 0, 1.5), 4, 480, (.85, .88, 1)); area((0, 1, 7), (0, 1, 1), 3, 170, (1, .6, .8))
area((BX - 7, -9, 15), (BX, 3, 0), 6, 1500, (.72, .8, 1)); area((BX + 8, -6, 9), (BX, 2, 1), 5, 700, (.95, .85, 1)); area((BX, 8, 16), (BX, 8, 0), 8, 800, (.7, .8, 1))

# ---------- カメラ ----------
C0 = ((0, .2, 1.95), (0, -12.2, 3.5)); CP = ((0, -1.2, 1.55), (0, -8.6, 2.4)); CL = ((0, -.4, 2.1), (0, -16.2, 4.6))
B1 = ((BX + .55, .2, 1.0), (BX - .2, -8.6, 5.0)); B2 = ((BX + 1.72, .2, 1.55), (BX + 1.5, -5.6, 2.4)); B3 = ((BX, 3.0, -.3), (BX, -16.5, 15.5))
CUT1, CUT2 = S[2] - .17, LIVE - .05
PH = S[1] + .15                                        # 大きいスマホが降りてくる
BANT = S[5] + D[5] * .28
DING = [S[3] + D[3] * .42]                             # 30秒たってコインが出る
while DING[-1] < S[5] - .6: DING.append(DING[-1] + .8)
def camera(t):
    if t < CUT1: return cams(t, C0, [(S[1] - .1, .8, CP)])
    if t < CUT2: return cams(t, B1, [(S[3] - .1, .7, B2), (S[4] - .05, 1.5, B3), (S[5] - .1, .6, B2)])
    return cams(t, CL, [(S[6] + .3, D[6] + .3, C0)])
json.dump(dict(stop=STOP, coin=COIN0, phone=PH, cut1=CUT1, live=LIVE, ban=BANT, ding=DING, wide=S[4]), open(f"{W}/events.json", "w"))

def update(t):
    look(*camera(t))
    u = t - END if t > LIVE - .2 else t                  # 最後と最初がつながる拍
    p = u * math.pi * 2.2; loud = t < STOP or t > LIVE
    calm = ease(t, S[1] - .1, .5) * (1 - ease(t, LIVE - .3, .2)); g = 1 - calm
    hit = lambda o: abs(math.sin(p + o))
    DB.scale = (1 + .04 * hit(0) * g, 1, 1 + .05 * hit(1.5) * g); DB.location.z = .1 * hit(0) * g
    for i, c in enumerate(CY): c.rotation_euler = (.22 * math.sin(p * 2 + i) * g, .18 * math.sin(p * 2 + i * 2) * g, 0)
    for i, s in enumerate(ST): s.location.z = 2.95 + .38 * math.sin(p * 2 + i * math.pi) * g; s.rotation_euler = (0, (.5 if i == 0 else -.5) + .35 * math.sin(p * 2 + i * math.pi) * g, 0)
    GB.rotation_euler = (0, -.06 + .14 * math.sin(p) * g, .15 * math.sin(p * .5)); GB.location.z = .24 * hit(.6) * g
    KB.rotation_euler = (0, .1 * math.sin(p + 1) * g, 0); KB.location.z = .16 * hit(1.1) * g
    for i, k in enumerate(KS): k.location.z = 1.5 - .07 * max(0, math.sin(p * 2 + i * 2.1)) * g
    for i, f in enumerate((DF, GF, KF)): f.set(t, sad=STOP + .15 < t < COIN0, ph=i)
    for i, c in enumerate(CONES): c.scale = (1, .35 + (.3 * hit(0) if loud else 0), 1)
    # 音符：鳴っている間だけ飛び、止まると落ちる
    for i, n in enumerate(NOTES):
        ph = ((u if loud else STOP) * .9 + i * .37) % 1; x = (-2.6 + i * .58) ; z = 2.4 + 2.6 * ph; y = .2 - .8 * (i % 3) * .5
        n.scale = (1.25 * min(1, ph * 5, (1 - ph) * 6 + .15),) * 3; n.rotation_euler = (0, .3 * math.sin(p + i), 0)
        if not loud:
            d = t - STOP; z = max(.15, z - 9 * d * d); n.rotation_euler = (0, min(1.5, d * 4), 0)
            if t > S[0] + .9: z = -3
        n.location = (x, y, z)
    # お金の雨（冒頭と最後）
    for i, c in enumerate(COINS):
        a = COIN0 + (i % 15) * .07 if t < S[3] else S[6] + D[6] * .5 + i * .06; d = t - a; x = -2.5 + (i * 1.73) % 5.0; y = -1.55 + .55 * math.sin(i * 2.2)
        if d < 0 or CUT1 < t < CUT2 or (t < S[3] and i >= 15): c.location = HIDE; continue
        z = 6.5 - 6 * d * d; end = math.sqrt(6.25 / 6)
        if d > end: q = d - end; z = .25 - .19 * ease(d, end + .1, .26) + max(0, 1.3 * q - 3.6 * q * q)
        sh = 1 - ease(t, END - .55, .45) if t > S[6] else 1
        c.location = (x, y, z); c.scale = (max(.001, sh),) * 3; c.rotation_euler = (1.45 * ease(d, end, .36), 0, d * 7 if d < end + .36 else i)
    # 大きいスマホ
    BP.location = (0, -1.9, 7 * (1 - back(t, PH, .5))) if PH < t < CUT1 else HIDE; BP.rotation_euler = (0, .04 * math.sin(t * 3), 0); BPF.set(t, ph=1)
    # 観客・看板
    live = LIVE - .1 < t
    dn = ease(t, S[6] + D[6] * .62, .7)
    for i, (e, x, y) in enumerate(CROWD): e.location = (x, y, .15 + .32 * abs(math.sin(p + i * .9)) - 2.6 * dn) if live else HIDE
    SIGN.location = (0, -1.0, 4.95 + 4 * (1 - back(t, LIVE + .1, .5)) + 5 * ease(t, S[6] + D[6] * .55, .7)) if live else HIDE
    # ---------- 寝室 ----------
    nx = [d for d in DING if d <= t]
    for k, (r, h, f, b, ph, pf, hb, n) in enumerate(BEDS):
        br = math.sin(t * 2.2 + n); b.scale = (1.02, 1.2, .48 + .05 * br); h.location.z = 1.38 + .02 * br
        f.set(t, ph=n)
        for e in f.eyes: e.scale = (1.25, .5, .16)
        pf.set(t, sad=t > BANT, ph=n + 1)
        # 再生バー：30秒でいっぱいになる
        if not nx: v = cl((t - S[3] + .1) / (DING[0] - S[3] + .1)) if t > S[3] - .1 else .05 + .1 * ((t - CUT1) % 3) / 3
        else: v = cl((t - nx[-1]) / .8)
        hb.scale = (max(.02, v if t < BANT else .4), 1, 1)
        ph.location.z = .75 + (hop(t, nx[-1], .3, .16) if nx and (k == 0 or t > S[4]) else 0); ph.rotation_euler = (0, .03 * math.sin(t * 5 + n) if t < BANT else 0, 0)
    for i, c in enumerate(FLY):                          # スマホから飛び出すコイン
        k, m = i % 12, i // 12; bed = BEDS[k]; c.location = HIDE
        fire = [d for j, d in enumerate(DING) if j % 4 == m and d <= t]
        if not fire or t > S[5] - .1 or (k and fire[-1] < S[4] - .1): continue
        d = (t - fire[-1] - .07 * (k % 5)) / 1.25
        if not 0 < d < 1: continue
        a = Vector((BX + 1.75 + (bed[7] % 3 - 1) * 4.5, bed[7] // 3 * 4.7 + .3, 2.7)); e = Vector((BX + random.Random(i).uniform(-1, 1), -4.3, .8))
        if fire[-1] < S[4] - .5: e = a + Vector((-1.1 + .5 * m, -1.2, -1.9))
        c.location = a.lerp(e, d) + Vector((0, 0, (.9 if fire[-1] < S[4] - .5 else 4) * math.sin(math.pi * d))); c.rotation_euler = (math.pi / 2, 0, t * 9 + i)
    got = cl((t - S[4] - .5) / (S[5] - S[4] - .7)) * 90
    for i, c in enumerate(PILE): x, y, z = c["p"]; c.location = (x, y, z + .8 * (1 - cl(got - i))) if got > i and t > S[4] else HIDE
    MOON.location = (BX - 6 + 12 * ease(t, S[4], S[5] - S[4]), 32, 15 - .08 * 0)
    MOON.location.z = 13 + 4 * math.sin(math.pi * ease(t, S[4], S[5] - S[4]))
    w = cl((t - BANT) / .18); BAN.location = (BX + 1.75, -.1, 1.28) if t > BANT and t < CUT2 else HIDE; BAN.scale = (1.9 - 1.25 * w,) * 3

run(update, dict(phone=(BX + 1.75, .2, 1.2), ptop=(BX + 1.75, .2, 2.75), head=(BX, .8, 2.0), pile=(BX, -4.3, 1.6), big=(0, -2, 2.9)))
