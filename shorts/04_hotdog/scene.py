"""夕暮れの倉庫型の店を断面で見せる。上は売り場、床下は会員カードの金庫"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../common"))
from kit import *

NAVY, GOLD, CREAM = mat("22345F", .35, coat=.5), mat("F2B632", .28, metal=.55), mat("FFF4DC", .5)
STEEL, DARK, WOOD = mat("8C97AB", .4, metal=.4), mat("262B3D", .6), mat("8A5A3A", .55, coat=.2)
EARTH, WARM, RED, INK = mat("4A3540", .95), mat("FFD48A", .5, emit=3), mat("E5484D", .4), mat("1B1D2A", .5)
bg.inputs[0].default_value = (.42, .45, .75, 1); bg.inputs[1].default_value = .38

# ---------- 空・街・地面 ----------
for z, h, c in ((-1, 6, "E08A62"), (4, 4, "A8638A"), (8, 4, "5B4B8A"), (15, 10, "333467")): box((50, .1, h), (0, 16 + z * .01, z), mat(c, 1, emit=.5), bevel=0)
for i, (x, h) in enumerate(((-7.5, 5), (-5.6, 3.2), (5.5, 3.8), (7.6, 5.8))):
    box((1.7, 1, h), (x, 12, h / 2), mat("2C2B4E", .9), bevel=0)
    for j in range(int(h * 3)):
        if (j * 7 + i) % 3: box((.2, .05, .26), (x - .5 + (j % 3) * .5, 11.45, .5 + j // 3 * .85), WARM, bevel=0)
for x in (-8.65, 8.65): box((10, 7, 16), (x, 3.5, -8.02), EARTH, bevel=.1)
box((8, 7, 10), (0, 3.5, -10.93), EARTH, bevel=.05)
for i in range(26):
    q = -1 if i % 2 else 1
    ball(random.uniform(.08, .22), (q * random.uniform(3.95, 6.5), -.02, random.uniform(-7.5, -.6)), mat("6B5060", .9), scale=(1.3, .5, .8), seg=12)

# ---------- 売り場 ----------
box((7.4, 7, .45), (0, 3.5, -.225), mat("9A95A3", .35, coat=.4), bevel=.04)
box((7.4, .2, 6.6), (0, 6.6, 3.2), mat("3A4468", .8), bevel=0)
for q in (-1, 1): box((.22, 6.6, 6.6), (q * 3.6, 3.4, 3.2), mat("333C5E", .8), bevel=.03)
box((7.7, 6.9, .22), (0, 3.4, 6.6), mat("262D4A", .7), bevel=.04)
for x in (-3.3, -1.1, 1.1, 3.3): box((.12, .9, 5.4), (x, 5.6, 2.7), mat("D9822B", .5), bevel=.02)
CR = [mat(c, .7) for c in ("B98556", "C79A6B", "A87749", "BF8B5E", "9C7350", "D0A878")]
for z in (.15, 2.0, 3.85):
    box((6.7, 1, .12), (0, 5.6, z), mat("D9822B", .5), bevel=.01)
    for i in range(6):   # 段ボール箱（テープと札つき）
        h, x = random.uniform(.72, 1.0), -2.72 + i * 1.09; g = z + .06
        for j in range(1 + (random.random() < .45)):
            k = h if j == 0 else .5; w = .98 if j == 0 else .7
            box((w, .75, k), (x, 5.4, g + k / 2), CR[(i * 5 + j * 2 + int(z * 3)) % 6], bevel=.025); box((.13, .02, k), (x, 5.02, g + k / 2), mat("E8D3A6", .5), bevel=0)
            if j == 0: box((.24, .02, .17), (x + .3, 5.02, g + k * .3), CREAM, bevel=0)
            g += k
for x in (-2, 0, 2):
    cyl(.02, 1.6, (x, 2.2, 5.7), DARK, v=8, bevel=0); cyl(.34, .22, (x, 2.2, 4.92), DARK, v=28); ball(.2, (x, 2.2, 4.8), WARM, scale=(1, 1, .7))
box((6.6, 1.3, .95), (0, 1.75, .47), WOOD, bevel=.06); box((6.8, 1.5, .1), (0, 1.75, 1.0), CREAM, bevel=.04)
for i in range(12): box((.03, .03, .8), (-3.02 + i * .55, 1.09, .47), mat("6E452C", .6), bevel=0)
CT = 1.05

# ---------- 主役 ----------
def hotdog():
    r = empty(); b = mat("E3A254", .5, coat=.25)
    box((2.3, 1.0, .1), (0, 0, .06), CREAM, r, .04)
    for y in (-.5, .5): box((2.3, .07, .3), (0, y, .17), RED, r, .03)
    ball(1, (0, .27, .5), b, r, (.98, .3, .42), 40)
    line([(x / 10, .0, .70 + .10 * (x / 11) ** 2) for x in range(-11, 12)], .22, mat("B5432F", .3, coat=.7), r)
    for q in (-1, 1): ball(.22, (q * 1.1, 0, .80), mat("B5432F", .3, coat=.7), r)
    ball(1, (0, -.27, .46), b, r, (.98, .32, .42), 40)
    line([(-.9 + i * .06, -.06 + .09 * math.sin(i * 1.25), .915 + .10 * ((-.9 + i * .06) / 1.1) ** 2) for i in range(31)], .042, mat("FFC21A", .35, coat=.6), r)
    return r, Face(r, 0, -.575, .5, 1.05, cheeks=False)
HOT, HF = hotdog()
def cup():
    r = empty(); cyl(.27, .85, (0, 0, .43), RED, r, .05); cyl(.275, .28, (0, 0, .42), CREAM, r, .01); cyl(.3, .08, (0, 0, .88), CREAM, r, .03)
    line([(0, 0, .85), (.02, 0, 1.2), (.17, 0, 1.33)], .035, CREAM, r)
    return r, Face(r, 0, -.265, .46, .5, cheeks=False)
CUP, CF = cup()
def board(w, h, s, states, frame):
    r = empty(); box((w, .1, h), (0, 0, 0), frame, r, .06); box((w - .14, .04, h - .14), (0, -.05, 0), CREAM, r, .03)
    pole = cyl(.045, 3.2, (0, .1, -1.6), STEEL, r, .01, v=14)
    return r, [text(a, s, (0, -.08, -.01), m, r) for a, m in states]
HB, HT = board(1.75, .82, .62, [("180円", mat("D22F35", .5))], GOLD)
UP = mat("D22F35", .5); DN = mat("148A55", .5)
def price(a, b, c): return [(a, INK), (b, UP), (c, UP), (b, DN), (a, INK)]
LB, LT = board(1.12, .56, .37, price("230円", "270円", "310円"), NAVY); RB, RT = board(1.12, .56, .37, price("400円", "470円", "550円"), NAVY)
def milk():
    r = empty(); w, b = mat("F7F7F2", .4, coat=.3), mat("4C7FB8", .4, coat=.3)
    box((.62, .55, .78), (0, 0, .4), w, r, .04); box((.63, .56, .16), (0, 0, .13), b, r, .04)
    prism([(-.31, 0), (.31, 0), (.09, .26), (-.09, .26)], .55, (0, 0, .77), b, r, .03).rotation_euler = (0, 0, math.pi / 2)
    box((.56, .08, .12), (0, 0, 1.07), w, r, .02); return r, Face(r, 0, -.29, .52, .75, cheeks=False)
def coffee():
    r = empty(); cyl(.34, .8, (0, 0, .42), mat("5A3524", .35, coat=.4), r, .06); cyl(.345, .3, (0, 0, .4), mat("D8B98A", .6), r, .01)
    cyl(.35, .12, (0, 0, .87), GOLD, r, .03); return r, Face(r, 0, -.34, .46, .7, cheeks=False)
MIL, MF = milk(); COF, OF = coffee()

# ---------- レジと会員カード ----------
def register():
    r = empty(); g = mat("7F8AA3", .4, coat=.3)
    box((1.25, .8, .38), (0, 0, .2), g, r, .06); box((1.1, .05, .2), (0, -.4, .2), DARK, r, .02)
    box((1.05, .5, .62), (0, .1, .68), g, r, .09); box((.88, .04, .44), (0, -.16, .7), mat("CFE8DD", .4, emit=.35), r, .03)
    return r, Face(r, 0, -.19, .75, .72, cheeks=False)
REG, RF = register()
def card(k=1, face=True):
    r = empty(); w, h = 1.62 * k, 1.02 * k
    box((w, .1 * k, h), (0, 0, 0), NAVY, r, .05 * k); box((w * .99, .11 * k, .27 * k), (0, 0, .29 * k), GOLD, r, .01 * k)
    if face:
        text("会員カード", .235 * k, (0, -.065 * k, .295 * k), INK, r)
        return r, Face(r, 0, -.06 * k, -.09 * k, .85 * k, mat("FFF4DC", .3, emit=.8), cheeks=False)
    return r
CARD, KF = card()
SLOT = box((2.0, .3, .03), (1.0, .35, .01), mat("FFC94A", .4, emit=2.5), bevel=0)

# ---------- 床下の金庫 ----------
VZ = -5.75
box((7.3, .2, 5.4), (0, 6, -3.1), mat("4B5878", .5, metal=.3), bevel=0)
box((7.3, 6.4, .2), (0, 3.2, VZ - .1), mat("5A6380", .4, coat=.3), bevel=.03)
for q in (-1, 1): box((.2, 6.4, 5.4), (q * 3.62, 3.2, -3.1), mat("414C6A", .5, metal=.3), bevel=.02)
for x in (-2.4, 0, 2.4): box((.1, .06, 5.2), (x, 5.88, -3.1), STEEL, bevel=.02)
cyl(1.35, .3, (0, 5.8, -3), STEEL, rot=(math.pi / 2, 0, 0), v=56, bevel=.08); cyl(1.05, .34, (0, 5.75, -3), mat("6B7690", .35, metal=.5), rot=(math.pi / 2, 0, 0), v=56, bevel=.05)
for i in range(3):
    a = i * math.pi / 3; line([(-.62 * math.cos(a), 5.4, -3 - .62 * math.sin(a)), (.62 * math.cos(a), 5.4, -3 + .62 * math.sin(a))], .06, GOLD)
for q in (-1, 1): box((.06, 5, .06), (q * 3.45, 3, -.62), WARM, bevel=0)
SHUT = empty((0, -.04, -.46)); box((7.3, .12, 5.4), (0, 0, -2.7), mat("5A4650", .9), SHUT, .02)
for i in range(1, 9): box((7.3, .03, .05), (0, -.07, -i * .6), mat("453540", .9), SHUT, 0)
GLO = empty(); ball(.72, (0, 0, 0), mat("3D7FC4", .35, coat=.5), GLO, seg=40)
for a, e, s in ((0, .5, .42), (.9, -.2, .36), (2.0, .4, .5), (3.1, -.3, .4), (4.0, .5, .5), (5.1, -.1, .42)):
    ball(s, (.42 * math.cos(a) * math.cos(e), .42 * math.sin(a) * math.cos(e), .42 * math.sin(e)), mat("5FAE6E", .5), GLO, seg=20)
# カードは地球から飛び出して、床に山を作る
PILE = []
for i in range(120):
    a, q = random.uniform(0, 6.283), math.sqrt(random.random()); lay = i / 120
    x, y = 2.75 * q * math.cos(a), 3.1 + 1.6 * q * math.sin(a)
    c = card(.36, False); z = VZ + .06 + lay * 1.35 * (1 - q) ** .8 + random.uniform(0, .08)
    PILE.append((c, (x, y, z), (math.pi / 2 + random.uniform(-.35, .35), random.uniform(-.25, .25), random.uniform(0, 6.28)), random.random()))
# 利益の塔：10段のうち、下の5段が会費の分
TOW = [(cyl(1.0, .33, (0, 1.2, 0), GOLD, bevel=.05, v=48), cyl(1.03, .33, (0, 1.2, 0), mat("3E6FD0", .35, coat=.5, emit=.12), bevel=.05, v=48)) for _ in range(10)]

# ---------- お客さん ----------
def guest(c, hair):
    r = empty(); b = empty(parent=r); sk = mat("F2C096", .55)
    ball(.42, (0, 0, .55), mat(c, .6), b, (1, .85, 1.15), 28); ball(.38, (0, 0, 1.22), sk, b, seg=28); ball(.41, (0, .07, 1.31), mat(hair, .6), b, (1, .97, .9), 28)
    k = card(.42, False); k.parent = b; k.location = (.5, -.25, .95); k.rotation_euler = (0, -.15, 0); ball(.1, (.5, -.2, .72), sk, b, seg=14)
    return r, b, Face(b, 0, -.345, 1.18, .85, cheeks=False)
GU = [guest("5B6C8F", "2B2430"), guest("A8573F", "5B3A29"), guest("3F6F62", "77747E")]

area((-4, -7, 9), (0, 1.5, 1.5), 4, 620, (1, .84, .64)); area((6, -6, 5), (0, 1.5, 1.5), 5, 260, (.68, .78, 1)); area((0, 2.6, 5.9), (0, 4, 1), 4, 170, (1, .8, .55))
area((0, -4.5, -2.0), (0, 3, -4.2), 4, 520, (1, .86, .66)); area((0, 3, -.6), (0, 3, -6), 4, 260, (1, .82, .55))

# ---------- 流れ ----------
C0 = ((0, 1.4, 2.38), (0, -5.3, 2.75)); SHOP = ((0, 1.4, 2.35), (0, -9.7, 3.2)); DUO = ((0, .4, 1.25), (0, -8.6, 2.0))
VAU = ((0, 2, -3.05), (0, -8.6, -2.5)); TOWC = ((0, 1.2, -3.55), (0, -8.2, -3.1)); GST = ((0, 1.2, 1.85), (0, -9.6, 3.6)); WIDE = ((0, 1, .2), (0, -15.2, 1.6))
s, d = S, D
NG = s[2] + d[2] * .3; OK = s[2] + d[2] * .55; DIVE = s[3] - .22; TW = s[4] - .05; HALF = s[4] + d[4] * .47
CUT = s[5] + d[5] * .16; HOME = s[6] + d[6] * .56
MOVES = [(s[1] - .3, .8, SHOP), (s[2] - .25, .7, DUO), (DIVE + .1, .9, VAU), (s[4] - .25, .7, TOWC), (s[5] - .25, .85, GST), (s[6] - .25, .9, WIDE), (HOME, 1.2, C0)]
RISE = [s[1] + d[1] * .16, s[1] + d[1] * .38]; FALL = [CUT, CUT + .5]
json.dump(dict(rise=RISE, stay=s[1] + d[1] * .72, ng=NG, ok=OK, dive=DIVE, tower=TW, half=HALF, fall=FALL, home=HOME), open(f"{W}/events.json", "w"))

def update(t):
    look(*cams(t, C0, MOVES))
    beat = .05 * abs(math.sin(math.pi * t / .5)) if t < s[1] or t > HOME + 1 else 0
    if t > HOME + 1: beat = .05 * abs(math.sin(math.pi * (t - END) / .5))
    st = s[1] + d[1] * .72
    HOT.location = (-.3, 1.65, CT + beat + hop(t, st, .4, .22) + hop(t, s[5] + d[5] * .62, .4, .25)); HOT.scale = (.92,) * 3
    CUP.location = (1.12, 1.6, CT + beat * .8 + hop(t, st + .12, .4, .18)); HF.set(t); CF.set(t, ph=1)
    HB.location = (0, 2.15, 2.92); HB.rotation_euler = (0, .06 * math.sin((t - st) * 26) * cl(1 - (t - st) / .6) * (t > st), 0)
    # まわりの値札：上がって、会費の話のあとに下がる
    lv = sum(back(t, a, .35) for a in RISE) - sum(back(t, a, .35) for a in FALL)
    far = 1.1 * (1 - ease(t, s[1] - .3, .7) + ease(t, HOME, .8))
    n = 0 if t < RISE[0] else 1 if t < RISE[1] else 2 if t < FALL[0] else 3 if t < FALL[1] else 4
    for q, (b, ts, o, f) in zip((-1, 1), ((LB, LT, MIL, MF), (RB, RT, COF, OF))):
        b.location = (q * (2.05 + far), 2.15, 2.5 + .62 * lv); o.location = (q * (2.05 + far * .5), 1.6, CT + hop(t, FALL[1] + .1, .4, .2)); f.set(t, sad=RISE[0] < t < FALL[0], ph=2 + q)
        for i, x in enumerate(ts): x.hide_render = i != n
    # レジは首を振り、会員カードが跳び出して、床下へ
    a = back(t, s[2] - .1, .4) - ease(t, DIVE, .25); on = a > .01
    REG.location = (-1.08, .35, 0) if on else HIDE; REG.scale = (max(.01, a),) * 3
    REG.rotation_euler = (0, 0, .3 * math.sin((t - NG) * 16) * (NG < t < NG + .75)); RF.set(t, sad=t > NG)
    g = back(t, OK - .08, .45); dv = cl((t - DIVE) / .55)
    CARD.location = (1.0, .35, 1.2 + hop(t, OK, .45, .5) + hop(t, OK + .7, .35, .2) + .5 * math.sin(math.pi * min(1, dv * 2)) * (dv < .5) - 5.5 * max(0, dv - .3) ** 2 * 2) if OK - .08 < t and dv < 1 else HIDE
    CARD.scale = (max(.01, g),) * 3; CARD.rotation_euler = (0, 0, .25 * math.sin(t * 3) * (1 - dv)); KF.set(t, ph=1)
    SLOT.location.z = .01 if OK - .1 < t < DIVE + .8 else -.05
    # 床下のシャッター
    SHUT.scale = (1, 1, max(.001, 1 - ease(t, DIVE + .1, .8))); SHUT.location.z = -.46 if t < DIVE + .95 else -60
    # 地球とカード
    v = back(t, s[3] - .1, .5) - ease(t, s[4] - .3, .35); gp = Vector((0, 2.6, -1.75 + .06 * math.sin(t * 3)))
    GLO.location = gp if v > .01 else HIDE; GLO.scale = (max(.01, v),) * 3; GLO.rotation_euler = (.3, 0, t * 1.1)
    for i, (c, p, r, u) in enumerate(PILE):
        a = s[3] + .15 + (d[3] - .5) * i / 120; e = cl((t - a) / .6)
        if e <= 0 or t > HOME + 1.1: c.location = HIDE; continue
        q = gp.lerp(Vector(p), e); q.z += 1.1 * math.sin(math.pi * e) * (.4 + .6 * u); q.x += (p[0] * .5) * math.sin(math.pi * e)
        c.location = q; w = (1 - e) * 7 * (u - .5); c.rotation_euler = (r[0] + w, r[1] + w, r[2])
    # 利益の塔
    for i, (gd, bl) in enumerate(TOW):
        a = TW + i * .1; e = ease(t, a, .22); z = VZ + .17 + i * .345 + 2.2 * (1 - e) ** 2
        h = HALF + i * .07; blue = i < 5 and t >= h; up = 1 + .16 * math.sin(math.pi * cl((t - h) / .3)) * (i < 5)
        vis = t > a and t < HOME + 1.1
        gd.location = (0, 1.2, z) if vis and not blue else HIDE; bl.location = (0, 1.2, z) if vis and blue else HIDE; bl.scale = (up, up, 1)
    # お客さん
    for i, (r, b, f) in enumerate(GU):
        x1 = (-1.7, -.05, 1.6)[i]; q = -1 if i < 2 else 1; a = s[5] + d[5] * .38 + i * .18; e = ease(t, a, .75); o = ease(t, HOME - .1, .7)
        r.location = (x1 + q * 5.2 * (1 - e) + q * 5.2 * o, .2, 0) if e > 0 and o < 1 else HIDE; r.scale = (.8,) * 3
        m = 0 < e < 1 or 0 < o < 1; b.location.z = .12 * abs(math.sin(t * 12)) * m + hop(t, a + .85, .35, .22) + hop(t, a + 1.2, .35, .22)
        b.rotation_euler = (0, .06 * math.sin(t * 12) * m, 0); f.set(t, ph=i)

run(update, dict(hot=(0, 1.6, 3.5), lb=(-2.12, 2.1, 4.2), rb=(2.12, 2.1, 4.2), reg=(-1.08, .3, 1.45), card=(1.0, .3, 2.0), shop=(0, 1.5, 4.3), vault=(0, 1.5, -1.35),
    top=(0, 1.2, -1.95), mid=(0, .2, VZ + .86), topl=(0, .2, VZ + 2.6)))
