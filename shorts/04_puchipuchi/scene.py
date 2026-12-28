"""プチプチ：壁紙で失敗 → 温室で失敗 → コンピューターを守ってヒーローに"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../common"))
from manga import *
SHEET, BUB, BUB2 = mat("BFE9FF"), mat("86D3FF"), mat("5DBBF2")
WOOD, CARD = mat("D99A5B"), mat("D9A066")

class Puchi:
    def __init__(s):
        s.r = empty(); s.b = empty(parent=s.r); box((2.3, .14, 2.7), (0, 0, 1.75), SHEET, s.b, .05); s.p = {}; proto = None
        for i in range(5):
            for j in range(6):
                x, z = (i - 2) * .43, .68 + j * .43
                if abs(x) < .6 and 1.3 < z < 2.3: continue
                b = empty((x, -.06, z), s.b); s.p[i, j] = b
                if not proto: proto = ell(.19, .15, .19, (0, 0, 0), BUB, b, 28); pe = ball(.028, (-.055, -.15, .03), BLACK, b, seg=14)
                else: copy(proto, (0, 0, 0), b); copy(pe, (-.055, -.15, .03), b)
                copy(pe, (.055, -.15, .03), b)
        ell(.63, .2, .5, (0, -.02, 1.78), BUB, s.b, 32); s.f = MFace(s.b, 0, -.22, 1.84, 1.0)
        s.h, s.ft = limbs(s.r, 1.4, 1.5, "5DBBF2", -.1, .5)
    def set(s, t, mood="happy", up=0, walk=0):
        s.f.set(t, mood); w = math.sin(t * 12)
        for i, q in enumerate((-1, 1)):
            s.h[i].location = (q * (1.38 + .08 * up), -.15, 1.4 + 1.5 * up + .07 * math.sin(t * 7 + i)); s.ft[i].location.z = .15 + .2 * max(0, w * q) * walk

O = lambda k: k * 40.       # 場面ごとに横へずらして置く
def at(o, k, x=0, y=0, z=0): o.location = (O(k) + x, y, z)
P = [Puchi() for _ in range(6)]        # 場面ごとのプチプチ
# --- 0/2: 部屋の壁
R0 = empty((O(0), 0, 0)); box((9, .3, 9), (0, .6, 4.2), mat("FFB7C5"), R0); floor("D99A5B", R0, .7)
WP = empty((0, .4, 0), R0); box((8.6, .06, 7.4), (0, 0, 4.3), mat("EEF8FF"), WP, 0); pb = None
for i in range(15):
    for j in range(13):
        x, z = (i - 7) * .58, .95 + j * .56
        pb = copy(pb, (x, -.04, z), WP) if pb else ell(.22, .16, .22, (x, -.04, z), mat("CDEBFF"), WP, 28)
SOFA = empty((-2.3, -.7, 0), R0); so = mat("FF8A3D"); box((2.0, 1, .7), (0, 0, .45), so, SOFA, .15); box((2.0, .35, 1.3), (0, .4, .9), so, SOFA, .15)
for q in (-1, 1): box((.35, 1.05, .95), (q * 1.0, 0, .6), so, SOFA, .12)
LAMP = empty((2.75, -.5, 0), R0); cyl(.4, .1, (0, 0, .05), BLACK, LAMP); cyl(.05, 2.6, (0, 0, 1.3), BLACK, LAMP); prism([(-.55, 0), (.55, 0), (.3, .7), (-.3, .7)], .7, (0, 0, 2.5), mat("FFE27A"), LAMP)
LADY = Person("B45CFF", "3A2A55", "long", 1.1)
FIN = empty(); sk = mat("FFD2A6"); fb = empty(parent=FIN); fb.rotation_euler = (-.8, 0, -.35)      # 指
GV = mat("FFFFFF"); ell(.16, .16, .56, (0, 0, -.42), GV, fb, 32); ell(.44, .34, .4, (.24, .02, -1.05), GV, fb, 32)      # 白い手袋の人さし指
for k_ in range(3): ell(.14, .2, .21, (.17 + k_ * .24, -.2, -.84 - k_ * .04), GV, fb, 20)
th = ell(.13, .14, .3, (-.1, -.26, -1.12), GV, fb, 20); th.rotation_euler = (0, -.7, 0); cyl(.4, .24, (.26, .02, -1.5), GV, fb, .06); cyl(.31, 1.5, (.28, .02, -2.3), mat("FF4040"), fb, 0)
# --- 1: 発明家と機械
at(R1 := empty(), 1); floor("C9B8FF", R1); GR = mat("8E9BB3"); RL = []
box((2.7, 1.5, 1.2), (0, 1, .6), GR, R1, .1); box((2.7, 1.5, .5), (0, 1, 3.5), GR, R1, .1)
for q in (-1, 1): box((.25, 1.5, 2.6), (q * 1.25, 1, 2.2), GR, R1, .05)
for z in (1.75, 2.75):
    e = empty((0, .7, z), R1); cyl(.48, 2.2, (0, 0, 0), mat("FF5A5F"), e, .05, (0, math.pi / 2, 0)); RL.append(e)
    for a in range(4): box((2.1, .1, .1), (0, math.cos(a * math.pi / 2) * .47, math.sin(a * math.pi / 2) * .47), W1, e, 0)
for x, c in ((-.7, "FF4040"), (-.2, "FFC21A"), (.3, "3CCB6A")): ball(.13, (x, .2, .85), mat(c), R1)
FILM = []
for q in (0, 1):
    for i in range(4): FILM.append((box((1.9, .05, .85), (0, .55 + q * .4, 0), (SHEET, W1)[i % 2], R1, 0), q, i))
OUTS = empty(parent=R1); I1, I2 = Person("3A86FF", "5B3A29", "tache", 1.05), Person("3CCB6A", "2B2B3A", "glasses", 1.05)
# --- 3: 温室
at(R3 := empty(), 3); floor("EAF6FF", R3); FR = mat("2F9E63"); GLS = mat("D6F5E8")
box((4.0, .1, 2.2), (0, 1.4, 1.1), GLS, R3, 0)
for x in (-2, 2):
    for y in (-.9, 1.4): box((.14, .14, 2.2), (x, y, 1.1), FR, R3, 0)
for y in (-.9, 1.4): prism([(-2.1, 0), (2.1, 0), (0, 1.3)], .1, (0, y, 2.2), GLS if y > 0 else FR, R3, 0) if y > 0 else [line([(-2.1, y, 2.2), (0, y, 3.5), (2.1, y, 2.2)], .08, FR, R3), line([(-2.1, y, 2.2), (2.1, y, 2.2)], .07, FR, R3)]
PL = []
for i in range(3):
    e = empty(((i - 1) * 1.25, -.1, 0), R3); prism([(-.3, 0), (.3, 0), (.42, .55), (-.42, .55)], .7, (0, 0, 0), mat("E2703A"), e); s_ = empty((0, 0, .5), e); cyl(.06, .7, (0, 0, .3), FR, s_)
    for q in (-1, 1): l_ = ell(.33, .1, .15, (q * .28, 0, .35), mat("4CC96B"), s_, 16); l_.rotation_euler.y = -q * .5
    for a in range(6): ball(.14, (math.cos(a * math.pi / 3) * .22, 0, .8 + math.sin(a * math.pi / 3) * .22), mat(("FF6FA5", "FFC21A", "FF7F50")[i]), s_, seg=14)
    ball(.19, (0, -.08, .8), W1, s_, seg=20); PL.append((e, s_, MFace(s_, 0, -.26, .82, .36, False)))
SNOW = [ball(.07 + .03 * random.random(), (0, 0, 0), W1, R3, seg=10) for _ in range(46)]; SP = [(random.uniform(-3.4, 3.4), random.uniform(-2.4, 2), random.random()) for _ in SNOW]
# --- 4: 運搬
at(R4 := empty(), 4); floor("FFE08A", R4)
def computer():
    r = empty(); b = empty(parent=r); box((2.0, 1.2, 2.7), (0, 0, 1.35), mat("7C8FB5"), b, .08); box((1.8, .06, 1.0), (0, -.6, 2.05), mat("DCE6F7"), b, .04); re = []
    for q in (-1, 1):
        e = empty((q * .45, -.66, 2.08), b); cyl(.36, .08, (0, 0, 0), BLACK, e, .01, (math.pi / 2, 0, 0)); re.append(e)
        for a in range(3): cyl(.09, .12, (math.cos(a * 2.09) * .19, 0, math.sin(a * 2.09) * .19), W1, e, 0, (math.pi / 2, 0, 0), 14)
    for i in range(6): box((.18, .08, .12), (-.65 + i * .26, -.6, .3), mat(("FF4040", "FFC21A", "3CCB6A")[i % 3]), b, .02)
    return r, b, re, MFace(b, 0, -.63, 1.0, 1.05)
CP, CPB, REEL, CF = computer(); BAND = empty(parent=CPB); box((2.12, 1.32, .5), (0, 0, 1.42), SHEET, BAND, .05)
for i in range(6): copy(P[0].b.children[2].children[0] if 0 else pb, (-.88 + i * .35, -.66, 1.42), BAND)
CART = empty(parent=R4); box((2.4, 1.5, .16), (0, 0, .5), so, CART)
for x in (-.9, .9):
    for y in (-.6, .6): cyl(.24, .16, (x, y, .24), BLACK, CART, .02, (math.pi / 2, 0, 0), 24)
line([(-1.15, 0, .5), (-1.6, 0, 1.6)], .07, so, CART); MOV = Person("FF5A5F", "2B2B3A", "helmet", 1.05)
# --- 5: ピボット
at(R5 := empty(), 5); floor("FFD1E8", R5); TT = empty((0, 0, 0), R5); cyl(1.75, .3, (0, 0, .15), mat("FF5A8A"), TT, .05, v=64); prism([(-.35, 0), (.35, 0), (0, .5)], .2, (0, -1.35, .32), mat("FFE27A"), TT, .02).rotation_euler.x = math.pi / 2
ROL = empty((-1.95, 1.4, 0), R5); g1, g2 = mat("9AA0AE"), mat("C4C9D4"); box((1.9, .2, 3.2), (0, 0, 1.6), g2, ROL)
for i in range(4):
    for j in range(7): copy(pb, (-.65 + i * .43, -.1, .3 + j * .43), ROL)
def parcel(k=1, c=CARD):
    r = empty(); b = empty(parent=r); box((1.5 * k, 1.2 * k, 1.3 * k), (0, 0, .65 * k), c, b, .03); box((.3 * k, 1.23 * k, 1.33 * k), (0, 0, .655 * k), mat("F3D9A4"), b, 0); return r
PAR = parcel(1.25); PAR.parent = R5
# --- 6: 主役
at(R6 := empty(), 6); floor("A8E6CF", R6); cyl(1.6, .7, (0, 0, .35), mat("FFC21A"), R6, .05, v=64); cyl(1.65, .14, (0, 0, .7), W1, R6, .03, v=64)
CROWN = empty(); prism([(-.5, 0), (.5, 0), (.6, .65), (.27, .32), (0, .75), (-.27, .32), (-.6, .65)], .3, (0, 0, 0), mat("FFC21A"), CROWN, .03)
for x, c in ((-.6, "FF4040"), (0, "3A86FF"), (.6, "FF4040")): ball(.09, (x, 0, .7 if x else .8), mat(c), CROWN)
FAN = [Person(c, h, s, .8) for c, h, s in (("FF5A5F", "5B3A29", "short"), ("B45CFF", "3A2A55", "long"), ("3A86FF", "5B3A29", "tache"), ("3CCB6A", "2B2B3A", "glasses"))]
BXS = [parcel(.7) for _ in range(4)]; CONF = [box((.13, .03, .13), (0, 0, 0), mat(c), None, 0) for c in ("FF4040", "3A86FF", "FFC21A", "FF6FA5") for _ in range(9)]; CS = [(random.uniform(-3, 3), random.uniform(-2, 1.5), random.random(), random.random()) for _ in CONF]

# ---------- 時刻 ----------
s_, d_ = S, D
OUTT = S[0] + D[0] * .56; PRESS = [.14, .62, 1.05]; MADE = S[1] + D[1] * .5
PEEL = S[2] + D[2] * .74; COLD = S[3] + D[3] * .42; FAIL3 = S[3] + D[3] * .62
FALL = S[4] + D[4] * .32; HIT = S[4] + D[4] * .56; WRAP = S[4] + D[4] * .76; SPIN = S[5] + D[5] * .28; HERO = S[6] + D[6] * .62; LOOP = END - .42
CUT = [0, S[1] - .12, S[2] - .12, S[3] - .12, S[4] - .12, S[5] - .12, S[6] - .12, LOOP]
json.dump(dict(cut=CUT, out=OUTT, press=PRESS, made=MADE, peel=PEEL, cold=COLD, fail3=FAIL3, fall=FALL, hit=HIT, wrap=WRAP, spin=SPIN, hero=HERO, loop=LOOP), open(f"{W}/events.json", "w"))
PB = [(3, 1), (4, 4), (1, 1)]
def view(k, tg, ps): look((O(k) + tg[0], *tg[1:]), (O(k) + ps[0], *ps[1:]))
SETS = [R0, R1, R3, R4, R5, R6]
def update(t):
    n = shot(t, CUT); u = t - CUT[n]
    for i, r in enumerate(SETS): show(r, {0: 0, 1: 1, 2: 0, 3: 2, 4: 3, 5: 4, 6: 5, 7: 0}[n] == i)
    for o in P + []: at(o.r, 0, z=-60)
    for o in (LADY, I1, I2, MOV, *FAN): at(o.r, 0, z=-60)
    for o in (FIN, CP, CROWN, *BXS, *CONF): o.location = HIDE
    if n in (0, 7):
        p = P[0]; tt = t if n == 0 else t - LOOP - .42 ; at(p.r, 0, 0, .2, .55); p.set(t, "shock" if n == 0 and any(0 <= t - a < .3 for a in PRESS) else "happy")
        for b in p.p.values(): b.scale = (1, 1, 1)
        fx = None
        for a, k in zip(PRESS, PB):
            if tt >= a: p.p[k].scale = (1.15, .12, 1.15) if tt - a > .05 else (1.1, .5, 1.1)
        i = min(range(3), key=lambda i: abs(tt - PRESS[i] - (.15 if tt > PRESS[i] else 0))); k = PB[i]; q = p.p[k].location; dz = min(.9, abs(tt - PRESS[i]) * 4.5)
        fb.rotation_euler = (-.8, 0, (.12, .3, -.12)[i])
        FIN.location = (O(0) + q.x, q.y - .02 - dz, q.z + .55 - dz * .3)
        e = ease(t, OUTT, .55) if n == 0 else 0
        view(0, mix((0, 0, 2.15), (0, 0, 2.9), e), mix((.25, -5.2, 2.3), (0, -12.2, 3.4), e))
        if n == 0 and t > OUTT: FIN.location = HIDE
        at(LADY.r, 0, 1.75, -1.2) if e > .3 else None; LADY.set(t, "shock", up=.6)
    if n == 1:
        for i, e in enumerate(RL): e.rotation_euler.x = (1 if i else -1) * t * 5
        for o, q, i in FILM: o.location.z = 3.6 + (i * .85 - t * 1.6) % 3.4
        g = ease(t, MADE, .6); p = P[1]; at(p.r, 1, 0, -1.0 - .5 * g, .0 + (0 if g > .99 else .2)); p.r.scale = (.75 * max(.02, g),) * 3; p.set(t, "joy", up=.9 * g)
        if t < MADE: p.r.location.z = -60
        p.b.scale = squash(p, t, MADE + .3)
        at(I1.r, 1, -1.8, -.9, hop(t, MADE + .2) + hop(t, MADE + .65)); at(I2.r, 1, 1.75, -.9, hop(t, MADE + .35) + hop(t, MADE + .8))
        m = "happy" if t < MADE else "shock"; I1.set(t, m, 0, .9 if t > MADE else .3 + .2 * math.sin(t * 9)); I2.set(t, m, 1, .9 if t > MADE else .3 - .2 * math.sin(t * 9))
        e = ease(t, MADE - .2, .7); view(1, mix((0, 0, 2.0), (0, 0, 1.7), e), mix((.8, -13.2, 3.4), (0, -12.2, 3.0), e))
    if n == 2:
        p = P[2]; x = max(0, t - PEEL); at(p.r, 0, -.5, .15 - min(1.6, x * 3), .75 - (0 if x == 0 else min(.75, x * x * 9))); p.set(t, "happy" if t < S[2] + D[2] * .5 else "sad")
        p.r.rotation_euler = (.25 * ease(t, PEEL, .3) * 0 , .28 * ease(t, PEEL, .15), 0)
        e = ease(t, S[2] + D[2] * .55, .4); at(LADY.r, 0, 1.6, -1.4); LADY.set(t, "shock" if t < S[2] + D[2] * .5 else "angry", up=.25 * e)
        view(0, (0, 0, 2.6), (0, -12.0 + u * .15, 3.2))
    else: P[2].r.rotation_euler = (0, 0, 0)
    if n == 3:
        p = P[3]; g = back(t, CUT[3] + .25, .45); fl = ease(t, FAIL3, .4)
        at(p.r, 3, 1.25 * fl, -.6 - 1.4 * fl, 3.0 + 3 * (1 - g) - 3.0 * fl); p.r.scale = (.72,) * 3
        p.r.rotation_euler = (0, 0, 0); p.set(t, "happy" if t < COLD else "sad", up=.9 if t < COLD else 0)
        c = ease(t, COLD, .4)
        for i, (e, st, f) in enumerate(PL): st.rotation_euler.y = c * (.55 + .08 * math.sin(t * 30 + i)) * (1 if i else -1); st.scale = (1 - .15 * c,) * 3; f.set(t, "joy" if t < COLD else "sad", i)
        for o, (x, y, ph) in zip(SNOW, SP): o.location = (x + .2 * math.sin(t * 3 + ph * 9), y, 6 - ((t * 2.2 + ph * 6) % 6))
        view(3, (0, 0, 2.35), (0, -11.8 + .15 * u, 3.4))
    if n == 4:
        p = P[4]; roll = ease(t, CUT[4], FALL - CUT[4]); cx = -2.6 + 1.4 * roll; CART.location = (cx, 0, 0); at(MOV.r, 4, cx - 2.0, 0); MOV.set(t, "happy" if t < FALL else "shock", 0, 0 if t < FALL else .9, 1 if t < FALL else 0)
        x = cl((t - FALL) / (HIT - FALL)); px = 1.1
        if t < FALL: CP.location = (O(4) + cx, 0, .6); CP.rotation_euler = (0, .1 * math.sin(t * 13), 0)
        elif t < HIT: CP.location = (O(4) + cx + (px - cx) * x, -.4 * x, .6 + 2.6 * math.sin(math.pi * min(1, x * 1.05)) * 1.0 + .1 * x); CP.rotation_euler = (0, 2 * math.pi * ease(x, 0, 1), 0)
        else:
            y = t - HIT; CP.location = (O(4) + px + .75 * ease(t, HIT + .6, .25), -.4 + .5 * ease(t, HIT, .4), .25 + (1.5 * abs(math.sin(math.pi * y / .7)) if y < .7 else 0) * 1.0 + (0 if t < WRAP else 0)); CP.rotation_euler = (0, 0, 0)
        CPB.scale = squash(CPB, t, HIT, .3); CF.set(t, "happy" if t < FALL else "shock" if t < HIT + .3 else "joy"); show(BAND, t > WRAP - .1)
        for e in REEL: e.rotation_euler.y = t * 6
        if t < HIT + .6:      # 下に飛びこんで受け止める
            j = ease(t, FALL + (HIT - FALL) * .35, (HIT - FALL) * .5); at(p.r, 4, px + 4 * (1 - j), -.9, .1); p.r.rotation_euler = (-1.25, 0, 0); p.r.scale = (1.15,) * 3; p.b.scale = squash(p, t, HIT, .5); p.r.location.y = -2.2 + .3 * j
            p.set(t, "angry" if t < HIT else "joy", up=.4)
        else:
            j = ease(t, HIT + .6, .25); at(p.r, 4, px - 1.3 * j, -2.0 + 1.0 * j, hop(t, WRAP, .5, .8)); p.r.rotation_euler = (-1.25 * (1 - j), 0, 0); p.r.scale = (.8 + .35 * (1 - j),) * 3; p.b.scale = (1, 1, 1); p.set(t, "joy", up=.95 * j)
        e = ease(t, FALL, .35); f = ease(t, WRAP - .15, .35); a = mix((-1.6, 0, 2.0), (.2, 0, 2.3), e), mix((-1.6, -10.5, 2.8), (.2, -12.5, 2.6), e)
        q = .1 * math.exp(-max(0, t - HIT) * 7) * math.sin(t * 70) if t > HIT else 0
        a = mix(a[0], (px - .15, 0, 1.8), f), mix(a[1], (px - .15, -11.4, 1.9), f); view(4, (a[0][0], 0, a[0][2] + q), (a[1][0], a[1][1], a[1][2] + q))
    else: P[4].b.scale = (1, 1, 1)
    if n == 5:
        p = P[5]; e = back(t, SPIN, .7); an = math.radians(-32) + e * (2 * math.pi + math.radians(64)); at(p.r, 5, 0, 0, .3); p.r.scale = (.78,) * 3; p.r.rotation_euler = (0, 0, an); TT.rotation_euler = (0, 0, an)
        p.set(t, "sad" if t < SPIN else "joy", up=.9 * ease(t, SPIN + .5, .3)); PAR.location = (1.95, 1.2, hop(t, SPIN + .75, .4, .5) + hop(t, SPIN + 1.3, .4, .4)); ROL.rotation_euler = (0, -.12, 0)
        view(5, (0, 0, 1.9), (0, -13.2, 4.0))
    if n == 6:
        p = P[3]; h = ease(t, HERO, .3); at(p.r, 6, 0, 0, .77 + hop(t, HERO, .5, .9) + (.12 * abs(math.sin(t * 9)) if t > HERO + .5 else 0)); p.r.scale = (1.0,) * 3; p.r.rotation_euler = (0, 0, 0); p.set(t, "sad" if t < S[6] + D[6] * .3 else "happy" if t < HERO else "joy", up=h)
        CROWN.location = (O(6), -.05, 3.92 + 4 * (1 - ease(t, HERO - .3, .35)) + p.r.location.z - .77) if t > HERO - .3 else HIDE
        for i, o in enumerate(FAN):
            x = (-2.35, 2.35, -1.35, 1.35)[i]; at(o.r, 6, x, (-1.0, -1.0, -2.4, -2.4)[i], hop((t + i * .13) % .5, 0, .5, .3) if t > HERO else 0); o.set(t, "happy" if t < HERO else "joy", i, h)
        for i, o in enumerate(BXS): o.location = (O(6) + (-3.0, 3.0, -2.2, 2.2)[i], (1.6, 1.6, 1.9, 1.9)[i], (0, 0, .9, .9)[i])
        for o, (x, y, a, b) in zip(CONF, CS):
            if t > HERO: v = t - HERO; o.location = (O(6) + x, y - 1.5, 7.5 - ((v * (2.5 + b) + a * 3) % 7.5)); o.rotation_euler = (t * 7 * a, t * 5, b * 6)
        e = ease(t, HERO - .2, .5); view(6, mix((0, 0, 2.1), (0, 0, 2.5), e), mix((0, -11.6, 2.6), (0, -13.2, 3.0), e))
A_ = lambda o, dz=0: (lambda: tuple(o.matrix_world.translation + Vector((0, 0, dz))))
run_manga(update, dict(face=A_(P[0].f.root), b0=A_(P[0].p[PB[0]]), b1=A_(P[0].p[PB[1]]), b2=A_(P[0].p[PB[2]]), lady=A_(LADY.f.root, .9), p2=A_(P[2].f.root), comp=A_(CF.root, 1), p4=A_(P[4].f.root), pots=(O(3), -.1, 1.5)))
