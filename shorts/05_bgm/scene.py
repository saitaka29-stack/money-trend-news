"""スーパーの曲の速さで、お客さんの足が変わる。メトロノームが指揮をして、歩幅も曲も同じ拍で動く"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../common"))
from kit import *

P = 4.8                                   # 棚の模様がくり返す幅
box((60, 40, .3), (0, 5, -.15), mat("B4DDD3", .45, coat=.2), bevel=0); box((60, .3, 40), (0, 3.2, 15), mat("9ADFD0", .9, emit=.25), bevel=0)
SCR = empty(); SH = mat("FFFFFF", .4, emit=.08); WOOD = mat("FFB866", .5)
COL = [mat(c, .4, coat=.3) for c in ("FF5A5F", "FFB400", "2EC4B6", "3A86FF", "8338EC", "FF8FAB", "7BC950", "FF7F11")]
for i in range(-14, 15): box((.04, 12, .02), (i * 1.2, -4, .005), mat("93C7BA", .5), SCR, 0)
box((34, .1, 4.1), (0, 2.1, 2.05), mat("FFF1D6", .7), SCR, 0); box((34, 1.3, .35), (0, 1.45, .17), mat("FF7F50", .4), SCR, .04)
LEV = (.38, 1.68, 2.98)
for z in LEV: box((34, 1.25, .1), (0, 1.45, z), SH, SCR, .03)
box((34, 1.45, .28), (0, 1.4, 4.22), mat("FF7F50", .4, emit=.1), SCR, .06)
for i in range(-7, 8): box((.09, 1.3, 4), (i * 2.4, 1.45, 2.1), SH, SCR, .02)

def milk(p, m, k=1):
    w = mat("FFFFFF", .35, coat=.3); box((.52 * k, .46 * k, .62 * k), (0, 0, .31 * k), w, p, .04); box((.53 * k, .47 * k, .16 * k), (0, 0, .1 * k), m, p, .03)
    prism([(-.26 * k, 0), (.26 * k, 0), (.08 * k, .22 * k), (-.08 * k, .22 * k)], .46 * k, (0, 0, .61 * k), m, p, .02); return .36 * k, -.24 * k
def can(p, m, k=1):
    cyl(.25 * k, .66 * k, (0, 0, .33 * k), m, p, v=24, bevel=.05); cyl(.255 * k, .2 * k, (0, 0, .36 * k), WHITE, p, v=24, bevel=0); return .37 * k, -.25 * k
def snack(p, m, k=1):
    box((.56 * k, .24 * k, .74 * k), (0, 0, .37 * k), m, p, .11 * k); return .38 * k, -.13 * k
def apple(p, m, k=1):
    ball(.32 * k, (0, 0, .3 * k), mat("FF4B4B", .25, coat=.8), p, (1, 1, .92)); line([(0, 0, .55 * k), (.05 * k, 0, .74 * k)], .03 * k, mat("6B4226"), p); ball(.1 * k, (.14 * k, 0, .68 * k), COL[6], p, (1.3, .6, .5)); return .3 * k, -.31 * k
KIND = [milk, can, snack, apple]
CH = []      # 顔つきの商品 (親, 顔, 元の位置)
for rep in range(-3, 4):
    for lv, z in enumerate(LEV):
        for i in range(8):
            x = rep * P + (i + .5) * .6; j = (i * 3 + lv * 5) % 8; star = (lv, i) in ((0, 2), (0, 6), (1, 1), (1, 5), (2, 3), (2, 7))
            o = empty((x, 1.05 if star else 1.2, z + .05), SCR); zz, y = KIND[(i + lv * 2) % 4](o, COL[j], 1.12 if star else .92)
            if star: CH.append((o, Face(o, 0, y - .01, zz + .05, .68), o.location.copy(), i + lv * 3 + rep))

def cart(m):
    r = empty()
    prism([(-.55, 0), (.6, .06), (.78, .72), (-.68, .72)], .06, (0, -.42, .62), m, r, .02); prism([(-.55, 0), (.6, .06), (.78, .72), (-.68, .72)], .06, (0, .42, .62), m, r, .02)
    box((1.15, .84, .07), (0, 0, .64), m, r, .02); box((.07, .84, .68), (.68, 0, 1.0), m, r, .02).rotation_euler = (0, .25, 0)
    line([(-.62, -.42, 1.3), (-.95, -.42, 1.42), (-.95, .42, 1.42), (-.62, .42, 1.3)], .045, mat("FF5A5F", .4), r)
    for y in (-.36, .36):
        line([(-.5, y, .62), (-.42, y, .25), (.62, y, .25)], .035, mat("8896A8", .3, .5), r)
        for x in (-.42, .6): cyl(.13, .09, (x, y, .13), mat("2B2B38", .5), r, rot=(math.pi / 2, 0, 0), v=20)
    return r
HERO, HC = Person("3A86FF"), cart(mat("FFB400", .35, coat=.4))
PAL = [(Person("FF5A8A", hair="3B2A22"), cart(mat("2EC4B6", .35, coat=.4))), (Person("7BC950", hair="C98A3B"), cart(mat("8338EC", .35, coat=.4)))]
GOODS = []
for k, (f, m) in enumerate(((snack, COL[0]), (milk, COL[3]), (apple, COL[0]))):
    o = empty(); z, y = f(o, m, 1.2); GOODS.append((o, Face(o, 0, y - .01, z + .05, .74)))

# メトロノームの指揮者
MET = empty(); prism([(-.95, 0), (.95, 0), (.5, 2.1), (-.5, 2.1)], .8, (0, 0, 0), WOOD, MET, .14); prism([(-.6, .95), (.6, .95), (.4, 1.92), (-.4, 1.92)], .1, (0, -.4, 0), mat("FFF6E0", .5), MET, .05)
box((2.15, .95, .22), (0, 0, -.02), mat("C97B3A", .5), MET, .08); MF = Face(MET, 0, -.44, .58, 1.5)
ARM = empty((0, -.52, .95), MET); line([(0, 0, 0), (0, 0, 1.75)], .045, mat("5A6478", .3, .5), ARM); box((.42, .16, .32), (0, 0, 1.2), mat("FF4D6D", .3, emit=.2, coat=.6), ARM, .06)
STAND = empty(); cyl(1.35, .16, (0, 0, -.2), mat("FFFFFF", .4, coat=.4), STAND, v=48, bevel=.05)
def note(m):
    r = empty(); b = empty((0, 0, 0), r)
    for x in (-.24, .24): ball(.17, (x, 0, 0), m, b, (1.2, .8, .85), 16); line([(x + .15, 0, 0), (x + .15, 0, .68)], .04, m, b)
    prism([(-.13, .58), (.43, .66), (.43, .82), (-.13, .74)], .09, (0, 0, 0), m, b, .02); return r
NOTES = [note(mat(c, .35, emit=.35, coat=.5)) for c in ("FF4FA0", "3A86FF", "FFB400", "8338EC", "2EC47A", "FF7F11", "FF4FA0", "3A86FF")]
DASH = [box((1.1, .03, .05), (0, 0, 0), mat("FFFFFF", .4, emit=1), None, .01) for _ in range(9)]
# 棒グラフ（高さの比は本当に 1 : 1.38）
BH = 2.35; BARS = []
for c, x, h in (("6FA8FF", -1.3, BH), ("FF5A8A", 1.3, BH * 1.38)):
    r = empty((x, -1.6, 0)); b = box((1.5, 1.0, 1), (0, 0, .5), mat(c, .35, coat=.5), r, .0); BARS.append((r, b, Face(r, 0, -.53, .95, 1.6), h))
GOLD = [cyl(.26, .1, (0, 0, 0), mat("FFCB2E", .25, .3, emit=.2), rot=(math.pi / 2, 0, 0), bevel=.03) for _ in range(9)]

area((-6, -9, 12), (0, 0, 2), 5, 1500, (1, .95, .88)); area((7, -7, 9), (0, 0, 2), 5, 750, (.88, .94, 1))

# ---------- 曲の拍（画面の動きと音楽の両方がこれに合わせる） ----------
FAST, SLOW = 150, 64
def bpm(t, slow):
    f = 1 - ease(t, S[0] + 1.7, .7) + ease(t, S[1] + 1.35, .4) - ease(t, S[3] - .35, .6)
    return slow + (FAST - slow) * cl(f)
def beats(slow):
    n = 60; o = [0.]
    for i in range(int(END * n) + 2): o.append(o[-1] + bpm(i / n, slow) / 60 / n)
    return o
SLOW = min((SLOW + k * .05 for k in range(-160, 160)), key=lambda q: abs((beats(q)[round(END * 60)] + 1) % 2 - 1) + abs(q - 64) * .002)   # つなぎ目で足がそろう遅さ
BT = beats(SLOW)
def at(L, t): x = max(0, t) * 60; i = min(int(x), len(L) - 2); return L[i] + (L[i + 1] - L[i]) * (x - i)
beat = lambda t: at(BT, t)
def go(t): return 1 - ease(t, S[3] + 2.0, .35) + ease(t, S[4] - .15, .3)
PS = [0.]
for i in range(len(BT) - 1): PS.append(PS[-1] + (BT[i + 1] - BT[i]) * 1.3 * go(i / 60))
gap = (-(at(PS, END)) + P / 2) % P - P / 2
pos = lambda t: at(PS, t) + gap * cl((t - S[4]) / (END - S[4]))
PICK = [S[5] + u for u in (.25, 1.1, 2.0)]; BAR = [S[4] + .15, S[4] + 1.0]
json.dump(dict(beat=[BT[i] for i in range(0, len(BT), 3)], slow=S[0] + 1.7, fast=S[1] + 1.35, slow2=S[3] - .35, pick=PICK, bar=BAR), open(f"{W}/events.json", "w"))

def view(x, z, w, dx=-1.2, up=1.5): d = w / .48; return ((x, 0, z), (x + dx, -math.sqrt(d * d - dx * dx), z + up))
C0, C1, C2, C3, C4 = view(.35, 3.3, 7.3), view(0, 5.55, 5.0), view(.1, 3.1, 8.6, -2), view(.35, 2.7, 6.1), view(0, 2.9, 6.6, 0, 1)
MOVES = [(S[1] - .3, .7, C1), (S[2] - .3, .6, C2), (S[3] - .3, .8, C3), (S[4] - .25, .6, C4), (S[5] - .2, .7, C3), (S[6] - .1, .9, C0)]

def shopper(p, c, x, y, t, ph, w, turn, show, up=0):
    p.root.location = (x - .55, y, 0) if show else HIDE; c.location = (x + .95, y, .0) if show else HIDE
    p.walk(ph, w, turn, up); c.rotation_euler = (0, .025 * math.sin(ph * 2) * w, 0)

def update(t):
    look(*cams(t, C0, MOVES)); b = beat(t); q = (bpm(t, SLOW) - SLOW) / (FAST - SLOW); g = go(t); ph = math.pi * b
    SCR.location.x = -((pos(t) + P / 2) % P - P / 2)
    on = t < S[4] - .05 or t > S[5] - .1
    look_ = ease(t, S[3] + 2.0, .3) * (1 - ease(t, S[4] - .1, .3))           # 立ち止まって棚を見る
    shopper(HERO, HC, 0, -1.15, t, ph, (.45 + .55 * q) * g, 1.05 + 1.15 * look_ - (.45 if t > S[5] and q < .1 else 0) * 1, on, hop(t, S[3] + 2.75, .35, .25)); HERO.body.rotation_euler.y += .16 * q
    HERO.face.set(t, ph=1)
    e = ease(t, S[2] - .25, .55); z = ease(t, S[3] - .5, .8)
    for i, (p, c) in enumerate(PAL):
        x = (3.5, -3.3)[i] + ((7, -7)[i]) * (1 - e) + (8, 0)[i] * z - (0, 8)[i] * z
        shopper(p, c, x, (-.5, -2.0)[i], t, ph + 1.3 + i, 1, 1.05, S[2] - .3 < t < S[3] + .4); p.body.rotation_euler.y += .16; p.face.set(t, ph=i * 2)
    # 棚の商品：素通りされるとしょんぼり、見てもらえるとぴょこぴょこ
    for o, f, l, k in CH:
        sad = q > .5 and t > S[1]; f.set(t, sad=sad, ph=k * .37)
        o.location.z = l.z + (0 if q > .5 or S[4] < t < S[5] else (.05 + .13 * look_) * abs(math.sin(ph + k * 1.1) if look_ < .5 else math.sin(t * 7 + k)))
    # 商品がカゴへ
    for i, (o, f) in enumerate(GOODS):
        dst = Vector((.55 + .42 * i, -1.15 - .1 * (i == 1), .78 + .09 * (i == 1))); a = ease(t, PICK[i], .5); f.set(t, ph=i); o.scale = (1,) * 3; o.rotation_euler = (0, .12 * (i - 1), 0)
        if t < S[1] or t >= PICK[i] + .5: o.location = dst + Vector((0, 0, .03 * abs(math.sin(ph))))
        elif t >= PICK[i]: o.location = Vector((.3 + .6 * i, .7, 1.75)).lerp(dst, a) + Vector((0, 0, 1.3 * math.sin(math.pi * a))); o.rotation_euler = (0, 2 * math.pi * a, 0)
        else: o.location = HIDE
        if not on: o.location = HIDE
    # 指揮者と音符
    mz = 4.62 + .05 * math.sin(t * 2) + 5 * (ease(t, S[4] - .2, .4) - ease(t, S[5] - .2, .5)); MET.location = STAND.location = (0, .3, mz); MF.set(t)
    ARM.rotation_euler = (0, (.62 - .12 * q) * math.cos(math.pi * b), 0); MET.rotation_euler = (0, .05 * math.cos(math.pi * b), 0)
    for i, n in enumerate(NOTES):
        v = (b * (.16 if q < .5 else .16) + i / len(NOTES)) % 1; sd = -1 if i % 2 else 1; r = 1.2 + 2.0 * v
        n.location = (sd * r, -.3 - .2 * i % 3 * .1, mz + .9 + .8 * v + .35 * math.sin(v * 9 + i)); k = .85 * min(1, v * 6) * min(1, (1 - v) * 5); n.scale = (max(k, .01),) * 3; n.rotation_euler = (0, .3 * math.sin(math.pi * b + i), 0)
    for i, d in enumerate(DASH):
        x = 5 - ((t * 13 + i * 3.7) % 10); d.location = (x, -1.9 - .1 * (i % 3), .5 + (i * .83) % 3.2) if q > .6 and (t < S[1] - .2 or S[2] < t < S[3]) else HIDE
    for i, (r, o, f, h) in enumerate(BARS):
        out = ease(t, S[5] - .25, .4); k = max(.01, back(t, BAR[i], .55 + .35 * i)) * (1 - out); show = BAR[i] - .02 < t < S[5] + .15; r.location.z = 0 if show else -60
        o.scale = (1, 1, max(.02, h * k)); o.location.z = max(.02, h * k) / 2; r.scale = (max(.01, 1 - out),) * 3; f.set(t, ph=i)
        top = max(.35, h * k - .75)
        for e_ in f.eyes: e_.location.z = top
        for m_ in f.m: m_.location.z = top - .95
        for m_ in f.cheeks: m_.location.z = top - .14
        r.rotation_euler = (0, 0, 0)
    for i, c in enumerate(GOLD):
        v = t - (BAR[1] + .75 + i * .17); u = v / 1.5
        if 0 < u < 1: c.location = (1.3 + 1.25 * math.sin(i * 2.6), -2.3, 3.3 + 2.3 * u - 1.2 * u * u); c.rotation_euler = (math.pi / 2, 0, t * 5 + i); s_ = min(1, u * 6) * min(1, (1 - u) * 5); c.scale = (max(.01, s_),) * 3
        else: c.location = HIDE

run(update, dict(met=(0, .3, 7.4), barA=(-1.3, -1.6, BH + .55), barB=(1.3, -1.6, BH * 1.38 + .55)))
