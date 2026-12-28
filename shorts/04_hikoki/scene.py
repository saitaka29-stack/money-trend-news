"""飛行機の予約。上が開いた飛行機の中を見せる。場面ごとにカメラをパッと切りかえる（漫画のコマ）"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../common"))
from manga import *

SEAT, SEAT2, WH_, RED, GOLD = mat("2F7BF6"), mat("5B9BFF"), mat("FAFBFF"), mat("FF4D4D"), mat("FFC21A")
NAVY, FLOOR, GRAY = mat("22304F"), mat("FFE3B0"), mat("C3CBDA")
BC = ["FF5A5F", "3AC47D", "FF9F1C", "9B5DE5", "FF7AB6", "17B8C9", "FFD23F", "7BC950", "F2784B", "6C8CFF", "E8508A", "2FBFA0"]

# ---------- 部品 ----------
def flat(pts, h, loc, m, parent=None, bevel=.06):
    n = len(pts); vs = [(x, y, -h / 2) for x, y in pts] + [(x, y, h / 2) for x, y in pts]
    fs = [tuple(range(n))[::-1], tuple(range(n, 2 * n))] + [(i, (i + 1) % n, n + (i + 1) % n, n + i) for i in range(n)]
    me = bpy.data.meshes.new("f"); me.from_pydata(vs, [], fs); me.update()
    o = bpy.data.objects.new("f", me); sc.collection.objects.link(o); o.location = loc
    return fin(o, m, parent, bevel)
def grid(rows, m, parent, thick=0):
    n = len(rows[0]); vs = [p for r in rows for p in r]
    fs = [(a * n + b, a * n + b + 1, a * n + n + b + 1, a * n + n + b) for a in range(len(rows) - 1) for b in range(n - 1)]
    me = bpy.data.meshes.new("g"); me.from_pydata(vs, [], fs); me.update()
    o = bpy.data.objects.new("g", me); sc.collection.objects.link(o); fin(o, m, parent)
    if thick: d = o.modifiers.new("s", "SOLIDIFY"); d.thickness = thick; d.offset = 0
    return o
def seat(parent, loc):
    r = empty(loc, parent)
    box((1.16, .8, .3), (0, 0, .3), SEAT2, r, .1); box((1.16, .3, 1.5), (0, .42, .9), SEAT, r, .13)
    box((.8, .1, .34), (0, .26, 1.4), WH_, r, .05)
    for q in (-1, 1): box((.14, .72, .2), (q * .62, .02, .6), NAVY, r, .05)
    return r, Face(r, 0, .24, .98, 1.15, cheeks=False)
def bean(i):
    """お客さん"""
    r = empty(); m = mat(BC[i % 12]); d = NAVY if i % 3 else mat("7A4A2B")
    ball(.47, (0, 0, .6), m, r, (1, .88, 1.28), 32)
    f = Face(r, 0, -.4, .76, .95)
    for q in (-1, 1): ball(.12, (q * .47, -.08, .5), m, r, seg=16); ball(.13, (q * .2, -.08, .05), NAVY, r, (1, 1.35, .7), 16)
    k = i % 6
    if k == 0: ball(.4, (0, .03, 1.05), d, r, (1.02, 1, .55)); box((.5, .34, .06), (0, -.38, 1.03), d, r, .03)              # 帽子
    elif k == 1: [ball(.12, (x, -.05, 1.2 + .05 * (x == 0)), d, r, (1, 1, 1.5), 14) for x in (-.15, 0, .15)]                   # 髪
    elif k == 2: [ball(.17, (q * .17, -.1, 1.22), RED, r, (1.1, .6, .8), 14) for q in (-1, 1)]; ball(.08, (0, -.16, 1.22), GOLD, r, seg=12)
    elif k == 3: cyl(.42, .06, (0, 0, 1.08), d, r); cyl(.25, .36, (0, 0, 1.24), d, r); cyl(.265, .08, (0, 0, 1.15), RED, r)
    elif k == 4: ball(.44, (0, .1, .98), d, r, (1.05, .95, .62)); ball(.18, (0, .16, 1.35), d, r)                              # おだんご
    else: ball(.17, (0, 0, 1.28), WH_, r); cyl(.4, .16, (0, 0, 1.06), RED, r, bevel=.05)
    return r, f

# ---------- 飛行機（PL の中に全部入れる） ----------
PL = empty((0, 0, 1.1))
RW = 2.05
def sect(y, w, z0=0): return [(w * math.cos(a), y, z0 + .75 + 1.35 * (w / RW) * math.sin(a)) for a in [-math.pi * i / 20 for i in range(21)]]
grid([sect(y, RW) for y in (-2.9, 0, 3, 5.4)] + [sect(5.4 + d, RW * (1 - .5 * (d / 3) ** 2)) for d in (.8, 1.6, 2.3, 3)], WH_, PL, .14)
for q in (-1, 1): box((.22, 8.3, .2), (q * RW, 1.25, .82), RED, PL, .08)
flat([(-1.9, -2.9), (1.9, -2.9), (1.9, 5.5), (-1.9, 5.5)], .12, (0, 0, 0), FLOOR, PL, 0)
box((3.9, .16, 1.3), (0, 5.5, .6), GRAY, PL, .06)
NOSE = [[(2.12 * math.sin(a) * math.cos(b), -2.85 - 2.0 * math.cos(a), .72 + 1.42 * math.sin(a) * math.sin(b)) for b in [2 * math.pi * j / 48 for j in range(49)]] for a in [math.pi / 2 * i / 16 for i in range(17)]]
grid(NOSE, WH_, PL); box((3.6, .12, 1.7), (0, -2.82, .7), GRAY, PL, .3)
PH = empty((0, -4.42, 1.62), PL); PH.rotation_euler = (-.75, 0, 0); PF = Face(PH, 0, .1, .1, 3.1)
for q in (-1, 1):
    w = flat([(q * 1.9, -.6), (q * 6.6, 2.4), (q * 6.6, 3.5), (q * 1.9, 2.6)][::q], .2, (0, 0, .1), WH_, PL); w2 = flat([(q * 5.5, 1.72), (q * 6.62, 2.4), (q * 6.62, 3.52), (q * 5.5, 3.3)][::q], .24, (0, 0, .1), RED, PL)
    cyl(.5, 1.4, (q * 3.4, .3, -.4), SEAT, PL, rot=(math.pi / 2, 0, 0), bevel=.1); cyl(.36, .06, (q * 3.4, -.42, -.4), NAVY, PL, rot=(math.pi / 2, 0, 0))
    flat([(q * .6, 7.0), (q * 2.9, 8.2), (q * 2.9, 8.8), (q * .6, 8.3)][::q], .16, (0, 0, 1.0), RED, PL)
FIN = prism([(-1.1, 0), (.9, 0), (1.1, 2.4), (.3, 2.4)], .22, (0, 7.6, 1.0), RED, PL); FIN.rotation_euler = (0, 0, math.pi / 2)
SP = [(x, y) for y in (-1.75, -.3, 1.15, 2.6, 4.05) for x in (-1.12, 1.12)]
SEATS = [seat(PL, (x, y, .06)) for x, y in SP]
P = [bean(i) for i in range(12)]

# 地面・雲
GND = empty(); box((80, 80, .3), (0, 10, -.15), mat("A9DDB3"), GND, 0); box((9.5, 80, .04), (0, 10, .02), mat("8D97AD"), GND, 0)
for i in range(9): box((.3, 1.6, .03), (0, -22 + i * 5, .06), WH_, GND, 0)
CL = []
for i in range(9):
    e = empty(); CL.append((e, random.uniform(-1, 1), i / 9, -1 if i % 2 else 1))
    for a, b, s in ((-.7, 0, .7), (0, .15, 1), (.8, 0, .75)): ball(s, (a, 0, b), WH_, e, (1, .8, .75), 20)

# ---------- 小さな舞台（席の取り合い・空席・協力金） ----------
HX = 60; HERO, HF = seat(None, (HX, 0, 0)); HERO.scale = (1.5,) * 3
HG = box((40, 40, .3), (HX, 8, -.16), mat("FFD84D"), bevel=0)
def coin(parent, x, y, z): return cyl(.42, .13, (x, y, z), GOLD, parent, .04)
CX = 90; box((40, 40, .3), (CX, 8, -.16), mat("FF9EBB"), bevel=0)
COINS = [[coin(None, 0, 0, 0) for _ in range(n)] for n in (4, 8)]
PUFF = [[ball(.3, HIDE, WH_, seg=16) for _ in range(7)] for _ in range(4)]

# ---------- 時間割り ----------
TK = S[2] + D[2] * .33; ZERO = S[2] + D[2] * .62                          # 離陸・空席のアップ
LINE = S[3] - .12; GONE3 = S[3] + D[3] * .24; BOARD = S[3] + D[3] * .5
SHORT = S[4] - .12; HAI = S[4] + D[4] * .42; SWAP = HAI + .55
COIN = S[5] - .12; C1T = S[5] + D[5] * .5; C2T = S[5] + D[5] * .72
FLY = S[6] - .12; LOOP = END - .5; HIT = .2
G1 = [S[1] + D[1] * .55, S[1] + D[1] * .72]
BRD = [BOARD + k * .13 for k in range(10)]
json.dump(dict(hit=HIT, gone1=G1, line1=S[1] - .12, takeoff=TK, zero=ZERO, empty=S[2] - .12, line=LINE, gone3=GONE3, board=[b + .45 for b in BRD], short=SHORT, hai=HAI, swap=SWAP,
               coin=COIN, c1=C1T, c2=C2T, fly=FLY, loop=LOOP), open(f"{W}/events.json", "w"))
SEATED = lambda k: PL.matrix_world @ Vector((SP[k][0], SP[k][1] - .08, .5))
def lineup(i): return Vector(((i % 6 - 2.5) * 1.02, -8.1 if i < 6 else -6.9, .05))
MISS = (3, 7)                                                              # 来ない2人（並び順）
COME = [i for i in range(12) if i not in MISS]
VOL = 2                                                                    # 便を変えてくれる人の席
NOW = {}

def put(i, loc, t, sad=False, s=1.12, rot=0, sq=1, tilt=0):
    r, f = P[i]; r.location = loc; r.scale = (s * (2 - sq), s * (2 - sq), s * sq); r.rotation_euler = (-tilt, rot, 0); f.set(t, sad, i)
def puff(k, c, t, a):
    x = (t - a) / .5
    for j, b in enumerate(PUFF[k]):
        if not 0 <= x < 1: b.location = HIDE; continue
        u = j * 2 * math.pi / 7; b.location = Vector(c) + Vector((math.cos(u) * (.3 + .8 * x), -.3, .7 + math.sin(u) * (.3 + .8 * x))); b.scale = (1.35 * (1 - x) + .05,) * 3
def cut(a, tg, ps, zoom=.06, d=2.5):
    """場面の間ずっと、ゆっくり寄る"""
    e = cl((NOW["t"] - a) / d) * zoom; look(tg, mix(ps, tg, e))

def update(t):
    NOW["t"] = t
    for r, _ in P: r.location = HIDE
    for c in COINS:
        for o in c: o.location = HIDE
    for e, *_ in CL: e.location = HIDE
    for k in range(4): puff(k, (0, 0, 0), 0, 9)
    PL.location = (0, 0, 1.1); PL.rotation_euler = (0, 0, 0); GND.location = (0, 0, 0); PF.set(t, False, 1)
    for k, (r, f) in enumerate(SEATS): f.set(t, False, k)
    HERO.location = (HX, 0, 0); HERO.scale = (1.5,) * 3; HF.set(t, True)
    fly = 0
    def sit(k, i, sad=False): put(i, SEATED(k) + Vector((0, 0, .05 * abs(math.sin(t * 5 + k)))), t, sad, 1.05, tilt=.5)
    if t < S[1] - .12 or t >= LOOP:                                        # 1 席の取り合い
        u = t if t < LOOP else t - END; a = u - HIT
        cut(0 if t < LOOP else END, (HX, 0, 1.75), (HX, -11.5, 4.0), .08)
        if a < 0: x = 1.02 - a * 6.5; z = .1 + abs(math.sin(u * 14)) * .3; r = .3; sq = 1
        else:
            b = math.exp(-a * 5) * math.sin(a * 16) if a < 1 else 0
            x = 1.02 + .5 * abs(b) + .1 * math.sin(t * 9); z = 1.25 * ease(a, 0, .15) + .1 + .08 * abs(math.sin(t * 9)); r = -.16 - .2 * abs(b); sq = 1 - .3 * math.exp(-a * 9)
            HERO.scale = (1.5 * (1 + .12 * math.exp(-a * 6)), 1.5, 1.5 * (1 - .22 * math.exp(-a * 6) * abs(math.cos(a * 14))))
        put(0, (HX - x * .95, -.1, z), t, a > 0, 1.55, r, sq); put(5, (HX + x * .95, -.1, z), t, a > 0, 1.55, -r, sq)
        return
    if t < S[2] - .12:                                                     # 2 予約した人が消える
        cut(S[1], (0, -7.6, 1.0), (0, -18.2, 4.0), .08)
        for j, i in enumerate((0, 3, 5, 4)):
            loc = Vector(((j - 1.5) * 1.08, -8, .05 + hop(t, S[1] + .1 + j * .12, .4, .5)))
            if j in (1, 3):
                g = G1[0 if j == 1 else 1]
                puff(0 if j == 1 else 1, loc, t, g)
                if t > g + .1: continue
            put(i, loc, t, t > G1[0] and j == 2 or t > G1[1])
        PL.location = (0, 0, 1.1); return
    if t < LINE:                                                           # 3 空席のまま飛び立つ
        emp = (3, 4, 7)
        for k in range(10):
            if k in emp: SEATS[k][1].set(t, True, k)
        if t < ZERO:
            e = max(0, t - TK); up = 14 * e ** 2; GND.location.z = -up * 3; PL.location = (.05 * math.sin(t * 40) * (t > TK - .4), 0, 1.1); PL.rotation_euler = (.12 * ease(t, TK, .5) * -1, 0, 0)
            fly = e > 0
            cut(S[2], (0, .3, 1.2), (0, -12.4, 14.0), .1, 1.6)
        else:
            cut(ZERO, (HX, 0, 1.4), (HX, -10.2, 3.4), .12); HERO.scale = (1.5, 1.5, 1.5 * (1 + .03 * math.sin(t * 8))); return
        bpy.context.view_layer.update()
        for k in range(10):
            if k not in emp: sit(k, k)
    elif t < SHORT:                                                        # 4 多めに受け付ける
        cut(LINE, (0, -1.9, .9), (0, -14.9, 16.6), .05, 4)
        for i in range(12):
            loc = lineup(i) + Vector((0, 0, hop(t, LINE + .05 + i * .035, .35, .5)))
            if i in MISS:
                puff(MISS.index(i), loc, t, GONE3 + .2 * MISS.index(i))
                if t < GONE3 + .1 + .2 * MISS.index(i): put(i, loc, t, tilt=.5)
                continue
            k = COME.index(i); e = ease(t, BRD[k], .45); q = loc.lerp(SEATED(k), e) + Vector((0, 0, 3.0 * math.sin(math.pi * e)))
            put(i, q, t, False, 1.05, 0, 1 - .3 * hop(t, BRD[k] + .42, .2, 1), .5)
    elif t < COIN:                                                         # 5 1人多い → 手をあげる人
        cut(SHORT, (0, -.9, 1.2), (0, -10.6, 11.4), .08)
        PF.set(t, t < SWAP, 1); e = ease(t, SWAP, .5); f2 = ease(t, SWAP + .05, .5)
        for k in range(10):
            i = COME[k]
            if k == VOL:
                h = hop(t, HAI, .3, .9) + hop(t, HAI + .3, .25, .5); put(i, SEATED(k) + Vector((-2.9 * e, -.6 * e, h + 1.8 * math.sin(math.pi * e) - .9 * e)), t, False, 1.05, tilt=.5)
            else: sit(k, i)
        ex = PL.matrix_world @ Vector((0, -.9, .75)); put(3, ex.lerp(SEATED(VOL), f2) + Vector((0, 0, 1.6 * math.sin(math.pi * f2) + (.35 * abs(math.sin(t * 9)) if f2 == 0 else 0))), t, f2 < .8, 1.05, tilt=.5)
    elif t < FLY:                                                          # 6 協力金
        cut(COIN, (CX, 0, 1.55), (CX, -11.4, 4.2), .08)
        put(COME[VOL], (CX, .2, .02 + hop(t, C1T, .4, .7) + hop(t, C2T, .45, 1.0) + .06 * abs(math.sin(t * 8))), t, False, 1.7, .08 * math.sin(t * 8))
        for c, a, x in ((COINS[0], C1T, -1.55), (COINS[1], C2T, 1.55)):
            for j, o in enumerate(c):
                e = cl((t - a - j * .035) / .2)
                if e > 0: o.location = (CX + x + .04 * ((j * 7) % 3 - 1), -.5, .1 + j * .15 + 4 * (1 - e) ** 2)
    else:                                                                  # 7 満席で飛ぶ
        fly = 1; GND.location.z = -200; PL.location = (.25 * math.sin(t * 2.4), 0, 1.1 + .18 * math.sin(t * 3.6)); PL.rotation_euler = (-.1, .06 * math.sin(t * 2.4), 0)
        bpy.context.view_layer.update(); cut(FLY, (0, .1, 1.1), (0, -13.2, 13.6), .1, 4)
        for k in range(10): sit(k, COME[k] if k != VOL else 3)
    if fly:
        for e, x, ph, q in CL:
            u = (ph + t * .9) % 1; e.location = (q * (3.4 + 2.2 * abs(x)), -12 + 32 * u, -3.5 + x); e.scale = (1.1,) * 3

W3 = lambda o, dz=0: (lambda: o.matrix_world.translation + Vector((0, 0, dz)))
run(update, dict(empty=W3(SEATS[3][0], 2.0), vol=W3(P[COME[VOL]][0], 1.9), extra=W3(P[3][0], 1.7), plane=W3(PL, 1.5), g1=(-.54, -8, 1.9), g2=(1.62, -8, 1.9),
                 miss0=tuple(lineup(3) + Vector((0, 0, 1.6))), miss1=tuple(lineup(7) + Vector((0, 0, 1.6))), c1=(CX - 1.55, -.5, 1.35), c2=(CX + 1.55, -.5, 1.95)))
