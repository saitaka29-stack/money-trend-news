"""東京の落とし物。交番の扉から現金の雪崩 → 3つの滑り台（持ち主・拾った人・東京都）→ 届けた人にもチャンス → お財布が帰宅 → 交番に戻る。
言葉に合わせる時刻は 作業フォルダの marks.json（文の番号, 文の中の割合）。"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../common"))
from kit import *
MK = json.load(open(f"{W}/marks.json")); at = lambda k: S[MK[k][0]] + D[MK[k][0]] * MK[k][1]
WHT, CREAM, NAVY, BLUE = mat("F6F4EE", .6), mat("FFE9C2", .6), mat("26346E", .5), mat("2F7BF6", .35, coat=.4)
RED, INK, SKIN, GOLD = mat("EF3B3F", .35, coat=.4), mat("1B1726", .5), mat("FFC79A", .6), mat("FFB81C", .28, .45, coat=.4)
BILL, BILL2, WOOD, STEEL = mat("7FD39A", .6), mat("D9F5DF", .6), mat("A9683A", .6), mat("B9C3CE", .3, .7)
ORG, HAIR, LAMP = mat("FF8A1F", .5), mat("6B3B22", .6), mat("FF2A2A", .3, emit=1.3)
XB = 16.; HX, FX, CX = XB - 1.95, XB + .15, XB + 1.95       # 家・拾った人・東京都

# ---------- 背景 ----------
box((90, .2, 50), (8, 9, 10), mat("62BDF2", .9), bevel=0)
for x, z, k in ((-3, 7.6, 1), (2.8, 8.6, .8), (12.6, 9.2, 1), (19.4, 8.2, .8)):
    for dx, r in ((-.8, .5), (0, .75), (.85, .55)): ball(r * k, (x + dx * k, 8, z), mat("FFFFFF", .9), scale=(1.2, .5, .8))
random.seed(5)
for i in range(30):                                        # 遠くの街並み
    h = random.uniform(2, 5.2); x = -9 + i * 1.25; box((1.15, .6, h), (x, 7.4 + (i % 3) * .1, h / 2), mat(("8ACDF3", "9AD6F7", "7CC3EE")[i % 3], .9), bevel=.05)
box((60, 9.5, .3), (8, 1.9, -.15), mat("D9CDBB", .8), bevel=.06); box((60, .3, 8), (8, -2.75, -4.3), mat("5A4A7A", .8)); box((60, .5, .3), (8, -2.7, -.12), WHT)

# ---------- 交番 ----------
for q in (-1, 1): box((1.05, .5, 2.68), (q * 1.72, .6, 1.34), WHT)
box((4.5, .52, 1.2), (0, .6, 3.22), WHT); box((4.5, 2.6, .1), (0, 2, .02), CREAM); box((4.4, .1, 3.7), (0, 2.6, 1.85), mat("3A2F52", .8))
box((5.0, 3.2, .28), (0, 1.5, 3.95), NAVY, bevel=.08); box((3.2, .18, .74), (0, .28, 3.2), NAVY, bevel=.08); text("KOBAN", .56, (0, .17, 3.2), WHT)
cyl(.34, .16, (0, .2, 4.15), INK); ball(.33, (0, .2, 4.42), LAMP)
DOORS = [empty((q * .62, .3, 0)) for q in (-1, 1)]
for e in DOORS:
    box((1.24, .1, 2.6), (0, 0, 1.32), STEEL, e, .05); box((.98, .12, 1.5), (0, -.02, 1.65), mat("BFEAFF", .2, emit=.15), e, .04)

# ---------- お金 ----------
def copy(proto, parent=None):
    r = empty(parent=parent)
    for o in proto: c = o.copy(); sc.collection.objects.link(c); c.parent = r
    return r
PB = [box((.86, .46, .035), (0, 0, 0), BILL, None, .012), cyl(.14, .045, (0, 0, 0), BILL2, bevel=.004, v=20), box((.74, .34, .04), (0, 0, 0), BILL2, None, .005), box((.68, .28, .044), (0, 0, 0), BILL, None, .005)]
PC = [cyl(.2, .07, (0, 0, 0), GOLD, bevel=.015, v=24), cyl(.13, .085, (0, 0, 0), mat("FFD65C", .3, .35), bevel=.01, v=20)]
for o in PB + PC: o.location = (0, 0, 0)
def wallet(m, m2):
    r = empty(); box((1.0, .3, .74), (0, 0, .37), m, r, .1); box((1.04, .34, .26), (0, 0, .64), m2, r, .08); cyl(.08, .06, (0, -.19, .56), GOLD, r, rot=(math.pi / 2, 0, 0))
    box((.8, .06, .2), (0, .04, .84), BILL, r, .01)
    for q in (-1, 1): ball(.12, (q * .25, -.03, .02), INK, r, (1, 1.3, .6))
    return r, Face(r, 0, -.17, .33, .95)
WR, WB = wallet(RED, mat("C9282F", .4)), wallet(BLUE, mat("1F5DC8", .4))
HEAP = []                                                  # (物, 出発時刻, 着地点, 回転)
random.seed(11)
for i in range(118):
    r = 2.35 * random.random() ** .6; a = random.uniform(0, 6.28); x = r * math.cos(a) * 1.0; y = -.95 + r * math.sin(a) * .5
    z = max(.04, 1.45 * (1 - r / 2.35) * random.uniform(.75, 1.05)); ob = copy(PC if i % 3 == 2 else PB)
    HEAP.append((ob, random.uniform(0, .5) if i % 5 < 2 else .4 + (S[1] - 1.5) * (.55 * z / 1.45 + .45 * random.random()) if i % 5 > 2 else random.uniform(.3, 1.1), (x, max(-2.25, y), z + .04), [random.uniform(-.5, .5), random.uniform(-.5, .5), random.uniform(0, 6)]))
HEAP.sort(key=lambda h: h[1])

# ---------- 滑り台 ----------
TOP = (XB, 7.05)
PATHS = [[TOP, (XB - .45, 6.2), (HX + .1, 4.3), (HX, 2.2)], [TOP, (XB + .1, 6.0), (FX, 4.4), (FX, 2.45)], [TOP, (XB + .5, 6.2), (CX - .1, 4.6), (CX, 3.1)]]
for (p, w, m) in zip(PATHS, (1.05, .34, .38), (mat("FF6F91", .35, coat=.5), mat("FFC531", .35, coat=.5), mat("5AD1C8", .35, coat=.5))):
    for i, (a, b) in enumerate(zip(p, p[1:])):
        d = math.dist(a, b); an = math.atan2(b[0] - a[0], b[1] - a[1])
        for off, ww, yy, dep in ((0, w, .62, .1), (-w / 2, .09, .45, .4), (w / 2, .09, .45, .4)):
            o = box((ww, dep, d + (w * .3 if not off else .05)), ((a[0] + b[0]) / 2 + off * math.cos(an), yy + i * .004, (a[1] + b[1]) / 2 - off * math.sin(an)), m, bevel=.03); o.rotation_euler = (0, an, 0)
prism([(-1.75, 1.25), (1.75, 1.25), (.75, 0), (-.75, 0)], .5, (XB, .1, 6.75), NAVY); box((3.7, .7, .2), (XB, .1, 8.0), WHT, bevel=.06)
random.seed(3); HOP = empty((XB, .15, 7.95))
for i in range(44):
    a = random.uniform(-1.4, 1.4); o = copy(PC if i % 3 == 0 else PB, HOP); o.location = (a, random.uniform(-.2, .25), .1 + (1 - abs(a) / 1.5) * random.uniform(.1, .75)); o.rotation_euler = (random.uniform(.2, 1.2), random.uniform(-.6, .6), random.uniform(-.6, .6))

# 家（持ち主）
HOME = empty((HX, .1, 0)); box((1.7, 1.0, 1.35), (0, 0, .68), CREAM, HOME, .06); prism([(-1.08, 0), (1.08, 0), (0, .85)], 1.2, (0, 0, 1.33), RED, HOME)
HF = Face(HOME, 0, -.53, 1.02, 1.15); box((.5, .08, .6), (0, -.5, .32), WOOD, HOME); ball(.04, (.15, -.56, .32), GOLD, HOME)
# 拾った人
def person(body, hat):
    r = empty(); b = empty(parent=r); ball(.6, (0, 0, .62), body, b, (1, .85, 1.05), 32); ball(.52, (0, -.1, 1.38), SKIN, b, (1, .9, .92), 32); f = Face(b, 0, -.56, 1.4, 1.25)
    for q in (-1, 1): ball(.17, (q * .25, -.2, .08), INK, b, (1, 1.3, .6))
    if hat: cyl(.5, .3, (0, 0, 1.84), NAVY, b, .06).scale = (1.05, .95, 1); cyl(.6, .1, (0, 0, 2.0), NAVY, b, .04); box((.75, .4, .07), (0, -.5, 1.72), INK, b, .03); ball(.09, (0, -.5, 1.88), GOLD, b)
    else: ball(.56, (0, .06, 1.5), HAIR, b, (1, .92, .84), 28); ball(.2, (0, -.36, 1.83), HAIR, b, (1.9, .8, .7))
    arms = [ball(.17, (q * .62, -.25, .8), SKIN, b) for q in (-1, 1)]
    return r, b, f, arms
FP, PO = person(ORG, False), person(BLUE, True)
FPILE = empty((FX, -.75, 0)); random.seed(8)
for i in range(26):
    a, q = random.uniform(0, 6.28), random.random(); o = copy(PC if i % 2 else PB, FPILE); o.location = (.75 * q * math.cos(a), .3 * q * math.sin(a), .04 + .36 * (1 - q) * random.random()); o.rotation_euler = (random.uniform(-.4, .4), random.uniform(-.4, .4), a)
# 東京都（一般的なビル）
CITY = empty((CX, .1, 0)); G1, G2 = mat("8FA3C4", .5), mat("FFE48A", .5, emit=.5)
box((1.5, 1.0, 1.9), (0, 0, .95), G1, CITY, .05)
for q in (-1, 1):
    box((.52, .8, 1.1), (q * .45, 0, 2.4), G1, CITY, .05)
    for j in range(3): box((.34, .06, .12), (q * .45, -.41, 2.12 + j * .28), G2, CITY, .01)
CF = Face(CITY, 0, -.53, 1.35, 1.35); box((1.36, .1, .42), (0, -.52, .45), NAVY, CITY, .05); text("TOKYO", .3, (0, -.58, .45), WHT, CITY)
# カレンダー
CAL = empty(); box((1.5, .1, 1.5), (0, 0, 0), WHT, CAL, .06); box((1.5, .13, .38), (0, 0, .62), RED, CAL, .05)
for q in (-.4, .4): cyl(.05, .3, (q, -.04, .8), STEEL, CAL)
NUM = [text(str(i), 1.05, (0, -.07, -.16), INK, CAL) for i in (1, 2, 3)]
# 贈り物・ハート
GIFT = empty(); box((.72, .72, .6), (0, 0, .3), mat("FF6F91", .4), GIFT, .05); box((.8, .8, .16), (0, 0, .66), mat("FF8FAA", .4), GIFT, .04); box((.14, .82, .77), (0, 0, .385), GOLD, GIFT, .02)
for q in (-1, 1): ball(.17, (q * .16, 0, .84), GOLD, GIFT, (1.2, .5, .8))
def heart():
    r = empty(); m = mat("FF4F7B", .4, emit=.3)
    for q in (-1, 1): ball(.13, (q * .085, 0, .06), m, r, (1, .5, 1), 14)
    prism([(-.2, 0.01), (.2, 0.01), (0, -.24)], .1, (0, 0, .03), m, r, .02); return r
HEARTS = [heart() for _ in range(5)]
SPARK = [copy(PC) for _ in range(10)]

area((-4, -9, 10), (1, 0, 1), 4, 1050, (1, .95, .86)); area((6, -9, 6), (2, 0, 1), 5, 620, (.9, .94, 1))
area((XB - 3, -9, 11), (XB, 0, 3), 4, 1050, (1, .95, .86)); area((XB + 6, -9, 6), (XB, 0, 3), 5, 620, (.9, .94, 1))

# ---------- 時刻 ----------
C0 = ((0, 0, 2.05), (0, -11.6, 3.2)); C0B = ((0, 0, 1.7), (0, -13.0, 3.6)); CT = ((XB, 0, 7.1), (XB, -11, 7.6)); CW = ((XB, 0, 4.0), (XB, -17.6, 5.2))
CH = ((HX + .35, 0, 1.75), (HX + .2, -9.4, 2.6)); CF_ = ((FX, 0, 2.0), (FX - .1, -9.4, 2.9)); CC = ((CX - .35, 0, 2.0), (CX - .2, -9.6, 2.9)); CD = ((0, 0, 1.75), (0, -10.8, 2.7))
LOOP = END - 1.0; OPEN = -.5                              # 0秒目にはもうお金が飛び出している
OWN, CAL0, FIN, CITYT, HAND, CHN, GOH = [at(k) for k in ("owner", "cal", "finder", "city", "hand", "chance", "home")]
MOVES = [(.3, 1.6, C0B), (S[1] - .3, .5, CT), (S[1] + D[1] * .45, 1.0, CW), (OWN + .55, .7, CH), (S[3] - .25, .6, CF_), (S[4] - .25, .6, CC), (S[5] - .28, .5, CD), (S[6] - .28, .5, CH), (LOOP - .3, .5, C0)]
FL = [(OWN - .55, S[3] - .5, .125), (FIN - .75, S[4] - .5, .3), (CITYT - .75, S[5] - .5, .27)]     # 滑り台ごとの流れる時間と間隔（太さに合わせる）
ITEMS = []
for j, (a, b, dt) in enumerate(FL):
    for i in range(int((b - a) / dt)): ITEMS.append((j, a + i * dt, i))
POOL = [(copy(PB), copy(PC)) for _ in range(34)]; SPD = 4.6; LEN = [length(p) for p in PATHS]
json.dump(dict(open=OPEN, own=OWN, cal=CAL0, fin=FIN, city=CITYT, hand=HAND, chance=CHN, home=GOH, loop=LOOP, flow=FL, heap=[h[1] for h in HEAP], arrive=[(LEN[j] / SPD) for j in range(3)]), open(f"{W}/events.json", "w"))
W3 = [(CAL0 + (FIN - CAL0) * k) for k in (0, .33, .62, .97)]

def update(t):
    look(*cams(t, C0, MOVES))
    # 交番の扉と雪崩
    u = t - END if t > LOOP else t; sh = 0; op = ease(u, OPEN, .13) if t < S[1] + .3 or t > LOOP else 0
    if t > LOOP and u < OPEN: sh = .045 * math.sin(u * 2 * math.pi * 6)
    for q, e in zip((-1, 1), DOORS): e.location = (q * (.62 + 1.12 * op) + sh, .3 - .06 * abs(sh) * 10, .02 * abs(sh) * 10)
    for i, (o, a, p, rot) in enumerate(HEAP):
        a += OPEN
        if S[1] + .3 < t < LOOP or u < a: o.location = HIDE; continue
        k = cl((u - a) / .6); s0 = ((i * 37 % 17 / 17 - .5) * 1.3, .9, .4 + (i * 23 % 13) / 13 * 1.7)
        x, y, z = mix(s0, p, k); z += (1.0 + (i % 7) * .16) * math.sin(math.pi * k)
        o.location = (x, y, z); o.rotation_euler = tuple(r + (1 - k) * (5 + i % 4) for r in rot)
    # ホッパー
    HOP.location.z = 7.95 - 1.1 * ease(t, OWN, S[5] - OWN) + .03 * math.sin(t * 9); HOP.location.x = XB + .02 * math.sin(t * 23) * (t > OWN - .5)
    # 流れるお金
    live = [(j, a, i) for j, a, i in ITEMS if a <= t < a + LEN[j] / SPD]
    for n, (b, c) in enumerate(POOL):
        b.location = c.location = HIDE
        if n < len(live):
            j, a, i = live[n]; u = (t - a) * SPD; x, z = along(PATHS[j], u); o = c if (i % 3 == 0 or j and i % 2) else b; w = (.34, .03, .04)[j]
            o.location = (x + w * math.sin(i * 2.4), .33 - .05 * (i % 3), z); o.rotation_euler = (1.35 + .2 * math.sin(i), math.sin(i * 3 + t * 5) * (.5 if j == 0 else 1.2), .3 * math.sin(i * 5)); o.scale = (1 if j == 0 else .62 if o is b else .8,) * 3
    # 赤いお財布：雪崩のてっぺん → 滑り台の入口で首をかしげる → 家へ
    r, f = WR; rot = 0; p = HIDE; s = 1
    if t < S[1] - .02:
        a = .55; k = cl((t - a) / .6)
        if t > a: p = mix((0, .9, 1.2), (0, -1.2, 1.38), k); p = (p[0], p[1], p[2] + 1.3 * math.sin(math.pi * k) + hop(t, a + .62, .3, .2) + .04 * abs(math.sin(t * 5))); rot = (1 - k) * 6.28
    elif t < OWN: p = (XB, -.45, 8.1 + .06 * abs(math.sin(t * 6))); rot = .22 * math.sin((t - S[1]) * 4); s = 1.5
    elif t < S[5] - .25:
        u = (t - OWN) * 5.2; L = LEN[0]
        if u < L: x, z = along(PATHS[0], u); p = (x, -.2, z - .2); rot = -.35 * math.sin(math.pi * u / L); s = 1.5 - .5 * cl(u / 2)
        else:
            a = OWN + L / 5.2 + .1; k = ease(t, a, .45); p = (HX + 1.15 * k, -.95 * k, .0 + .9 * math.sin(math.pi * k) + hop(t, a + .5, .35, .3) + hop(t, a + .95, .35, .25) + .05 * abs(math.sin(t * 6)))
            if t < a: p = HIDE
    elif t > S[6] - .25 and t < LOOP + .3:
        k = ease(t, S[6] - .3, GOH - S[6] + .2); p = (HX + 1.95 - .9 * k, -1.0, .32 * abs(math.sin(math.pi * 3 * k)))
        if t > GOH: q = cl((t - GOH) / .7); p = (HX + 1.05 - 1.05 * q, -1.0 + .35 * q, .3 * abs(math.sin(math.pi * 2 * q))); s = 1 - .25 * q; p = (p[0], p[1], p[2] + .05 * abs(math.sin(t * 7)))
        rot = .1 * math.sin(t * 9)
    r.location = p; r.rotation_euler = (0, rot, 0); r.scale = (s,) * 3; f.set(t, False)
    # 家・ビル
    h = OWN + LEN[0] / 5.2
    hb = hop(t, h, .4, .25) + hop(t, h + .5, .35, .18) + hop(t, GOH + .7, .4, .3) + hop(t, GOH + 1.15, .35, .2); HOME.location.z = hb; HOME.scale = (1 + .03 * math.sin(t * 5),) * 2 + (1 - .03 * math.sin(t * 5),); HF.set(t, False, 1)
    c = CITYT + LEN[2] / SPD - .7; CITY.location.z = hop(t, c, .4, .22) + hop(t, c + .5, .35, .15); CITY.scale = (1 + .02 * math.sin(t * 5),) * 2 + (1,); CF.set(t, False, 2)
    # 拾った人
    r, b, f, arms = FP; g = FIN + LEN[1] / SPD - .75; joy = 0
    if t < S[5] - .25: x, y = FX, 0; joy = ease(t, g, .2); z = joy * .22 * abs(math.sin((t - g) * 7)); b.rotation_euler = (0, .06 * math.sin(t * 3), 0)
    else: x, y = -1.35, -1.1; joy = ease(t, CHN + .1, .2); z = joy * .25 * abs(math.sin((t - CHN) * 7)); b.rotation_euler = (0, 0, .45 * (1 - joy))
    if t > S[6] - .25: x, y, z = HIDE
    r.location = (x, y, z); r.scale = (.92,) * 3 if x > 5 else (1.05,) * 3; f.set(t, False, 2)
    for q, o in zip((-1, 1), arms): o.location = (q * (.64 + .1 * joy), -.25, .8 + 1.2 * joy)
    k = ease(t, g, S[4] - .4 - g) if g < t < S[5] - .25 else 0; FPILE.location = (FX, -.75, 0) if k else HIDE; FPILE.scale = (.4 + .8 * k,) * 3
    # おまわりさん
    r, b, f, arms = PO; k = HAND + .5; vis = S[5] - .3 < t < S[6] - .25
    r.location = (1.35, -1.1, hop(t, k, .35, .2)) if vis else HIDE; r.scale = (1.08,) * 3; b.rotation_euler = (0, 0, -.45 + .3 * ease(t, CHN, .3)); f.set(t, False, 3); sal = ease(t, k + .1, .25)
    arms[0].location = (-.64 + .2 * sal, -.25 - .32 * sal, .8 + .82 * sal); arms[1].location = (.64, -.25, .8)
    # 青いお財布：拾った人 → おまわりさん
    r, f = WB; k = ease(t, HAND, .5)
    if vis: p = mix((-.75, -1.8, .3), (.72, -1.8, .12), k); r.location = (p[0], p[1], p[2] + .9 * math.sin(math.pi * k)); r.rotation_euler = (0, 6.28 * k, 0)
    elif t > S[6] - .25 and t < LOOP + .3: k = ease(t, S[6] + .1, D[6] * .9); r.location = (HX + 3.4 - 1.75 * k, -1.35, .28 * abs(math.sin(math.pi * 5 * k))); r.rotation_euler = (0, .1 * math.sin(t * 8), 0)
    else: r.location = HIDE
    r.scale = (.8,) * 3; f.set(t, False, 4)
    # カレンダー
    n = sum(t >= w for w in W3[1:3]); fl = max(0, 1 - (t - W3[n]) / .22) if t >= W3[0] else 0
    up = 1 - back(t, W3[0] - .1, .3) + ease(t, W3[3] - .1, .3) * 1.4; CAL.location = (FX, -.9, 3.35 + 4 * up) if S[3] - .2 < t < FIN + .4 else HIDE
    CAL.rotation_euler = (-.5 * fl, 0, .05 * math.sin(t * 5)); CAL.scale = (1.05,) * 3
    for i, o in enumerate(NUM): o.hide_render = i != n
    # 贈り物・コイン・ハート
    k = back(t, CHN, .35); GIFT.location = (-.35, -2.0, .1 + .55 * math.sin(math.pi * cl((t - CHN) / .5))) if CHN < t < S[6] - .25 else HIDE; GIFT.scale = (max(.01, 1.15 * k),) * 3; GIFT.rotation_euler = (0, 0, .5 + .25 * math.sin(t * 4))
    for i, o in enumerate(SPARK):
        u = t - CHN - .15 - (i % 3) * .3; a = i * 2.4
        o.location = (1.3 * math.cos(a) * u * 1.2, -1.6 + .3 * math.sin(a), .8 + 3.4 * u - 4.6 * u * u) if 0 < u < .85 and t < S[6] - .25 else HIDE; o.rotation_euler = (t * 7 + i, t * 5, 0)
    for i, o in enumerate(HEARTS):
        for a in (h + .1, GOH + .75):
            u = t - a - i * .2
            if 0 < u < 1.3 and (t < S[3] - .2 or t > S[6]): o.location = (HX + (i - 2) * .42 + .1 * math.sin(u * 6), -.75, 2.0 + u * 1.1); o.scale = (1.5 * min(1, u * 5) * (1 - cl((u - .9) / .4)) + .001,) * 3; break
            o.location = HIDE

for o in PB + PC: o.location = HIDE                        # 複製の元は隠す（複製し終えてから）
run(update, dict(door=(0, 0, 3.9), home=(HX, -.5, 2.5), finder=(FX, -.5, 2.2), city=(CX, -.5, 3.2), cal=(FX, -.9, 4.4), gift=(0, -1.75, 1.6), f2=(-1.35, -1.1, 2.4), chute=(XB, 0, 6.5)))
