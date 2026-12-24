"""スーパーのカート置き場。カートが100円玉をぱくっと食べ、返しに来ると出してくれる"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../common"))
from kit import *

SH, CH, INK = mat("FFFFFF", .4), mat("C6CFDA", .25, .6), mat("2B2F3A", .5)
RED, YEL, GRN = mat("FF5548", .4, coat=.4), mat("FFD23A", .45, coat=.3), mat("2EB872", .45, coat=.3)
bg.inputs[1].default_value = .62
box((120, .2, 70), (0, 30, 20), mat("9ADCFB", .9, emit=.75), bevel=0)
box((120, 60, .3), (0, 5, -.15), mat("8C97A6", .9), bevel=0); box((120, 5, .12), (0, 7.2, .03), mat("D9DEE3", .8), bevel=.03)
# お店
box((30, 3, 6.2), (3, 11, 3.1), mat("FFF1DC", .8)); box((30.2, .4, 1.3), (3, 9.4, 5.6), GRN, bevel=.08); box((30.2, .42, .25), (3, 9.38, 4.85), mat("FF8A1F", .4), bevel=.04)
for x in (0, 10, -9): text("スーパー", 1.0, (x, 9.15, 5.62), WHITE)
for x in range(-10, 17, 3): box((2.4, .1, 3.2), (x, 9.45, 2.2), mat("BFEAFF", .2, emit=.35), bevel=.03); box((2.5, .12, .12), (x, 9.4, 2.3), SH, bevel=0)
# 駐車場
for x in (6.4, 8.8, 11.2, 13.6): box((.12, 4.6, .02), (x, 3.0, .01), SH, bevel=0); box((.12, 4.0, .02), (x, -4.4, .01), SH, bevel=0)
for x in (-10.4, -7.6, -4.8): box((.12, 4.6, .02), (x, 4.4, .01), SH, bevel=0)
def car(x, y, col, r=0):
    o = empty((x, y, 0)); m = mat(col, .3, coat=.6); o.rotation_euler = (0, 0, r); o.scale = (1.05,) * 3
    box((1.7, 3.0, .75), (0, 0, .62), m, o, .22); box((1.45, 1.7, .7), (0, .2, 1.2), mat("CDEFFF", .15, coat=.6), o, .2); box((1.4, 1.5, .12), (0, .2, 1.56), m, o, .06)
    for a in (-.82, .82):
        for b in (-.95, .95): cyl(.32, .22, (a, b, .32), INK, o, rot=(0, math.pi / 2, 0), v=24)
    Face(o, 0, -1.5, .74, 1.1); return o
car(7.6, 3.2, "3A86FF"); car(12.4, 3.2, "FFB400"); LEAVE = car(10.0, 3.2, "FF8FAB"); car(-9.0, 4.4, "7BC950"); car(-6.2, 4.4, "FF8FAB")

# ---------- カート（-y が正面） ----------
def cart(col, hero=False):
    r = empty(); b = empty((0, 0, 0), r); m = mat(col, .4, coat=.4)
    box((1.15, .14, .82), (0, -.72, 1.12), m, b, .07)
    for z, w, q in ((.78, .44, .0), (1.12, .5, .03), (1.46, .56, .06)): line([(-w, -.7, z), (-w - q, .72, z + .06), (w + q, .72, z + .06), (w, -.7, z)], .032, CH, b)
    for s in (-1, 1):
        for y in (-.4, -.1, .2, .5): line([(s * .45, y, .76), (s * .57, y, 1.5)], .02, CH, b)
        line([(s * .5, .7, 1.5), (s * .5, .98, 1.72)], .04, CH, b); line([(s * .5, .66, 1.45), (s * .48, .5, .3), (s * .42, -.62, .26)], .045, CH, b); line([(s * .42, -.62, .26), (s * .42, -.4, .8)], .035, CH, b)
        for y in (-.6, .5): cyl(.14, .1, (s * .45, y, .14), INK, r, rot=(0, math.pi / 2, 0), v=20)
    box((1.0, 1.35, .04), (0, 0, .74), CH, b, .01); cyl(.065, 1.15, (0, .98, 1.74), m, b, rot=(0, math.pi / 2, 0), v=16)
    f = Face(b, 0, -.8, 1.24, 1.12); mo = None
    if hero:
        mo = box((.46, .08, .3), (0, -.785, .95), mat("5A1420", .6), b, .04)
        box((.28, .05, .07), (0, -.81, .86), PINK, mo, .02).location = (0, -.03, -.08)
    return dict(r=r, b=b, f=f, mo=mo)
HERO = cart("FF5548", True); ROW = [cart("FF5548") for _ in range(3)]; STR = [cart(c) for c in ("FF5548",) * 4]
# カート置き場
for x in (-1.15, 1.15):
    cyl(.07, 3.3, (x, 3.6, 1.65), CH); cyl(.07, 3.3, (x, 1.0, 1.65), CH); box((.08, 4.2, .08), (x, 2.4, .62), YEL, bevel=.02)
box((2.7, 3.4, .14), (0, 2.3, 3.32), mat("CFEFE0", .4), bevel=.04); box((2.9, .16, .72), (0, .62, 3.55), YEL, bevel=.08); text("カート置き場", .4, (0, .52, 3.55), INK)

# ---------- 100円玉（しるしだけの、まるいキャラ） ----------
def coin():
    r = empty(); s = mat("DCE3EC", .28, .35, emit=.12)
    cyl(.5, .13, (0, 0, 0), s, r, .03, (math.pi / 2, 0, 0), 48); cyl(.43, .15, (0, 0, 0), mat("F3F7FB", .35, .15, emit=.12), r, .01, (math.pi / 2, 0, 0), 48)
    text("100", .34, (0, -.085, .17), mat("55617C", .5), r); return r, Face(r, 0, -.07, -.1, .75)
COIN, CF_ = coin(); CO2, CF2 = coin()
BUB = [ball(r, (0, 0, 0), mat("FFFFFF", .8, emit=.4), None, s, 28) for r, s in ((.95, (1.15, .3, .9)), (.2, (1, .5, 1)), (.12, (1, .5, 1)))]
MAN = Person("3A86FF"); STAFF = Person("FFC83A", "2B2F3A", apron="2EB872")
SWT = [ball(.08, (0, 0, 0), mat("5BC8FF", .2, emit=.4), None, (.8, .8, 1.3), 10) for _ in range(4)]
TEAR = [ball(.07, (0, 0, 0), mat("5BC8FF", .2, emit=.4), None, (.8, .8, 1.3), 10) for _ in range(8)]
STAR = [ball(.08, (0, 0, 0), mat("FFF27A", .4, emit=1.2), None, seg=8) for _ in range(10)]
# 値札
TAG = empty(); box((2.5, .16, 1.15), (0, 0, 0), YEL, TAG, .12); text("値段", .62, (-.45, -.1, 0), INK, TAG)
ARW = empty((.8, -.14, 0), TAG); prism([(-.13, .4), (-.13, -.05), (-.34, -.05), (0, -.45), (.34, -.05), (.13, -.05), (.13, .4)], .1, (0, 0, 0), RED, ARW, .02)

for x in (-7, 0, 10): area((x - 3, -9, 11), (x, 0, 1), 6, 760, (1, .95, .88))
area((10, -2, 13), (10, 0, 0), 6, 500, (.9, .95, 1))

# ---------- 時間割 ----------
C0 = ((.3, 0, 1.8), (1.5, -8.0, 3.0)); LOT = ((10, -1.7, .3), (10, -13.4, 13.0)); CAR = ((-7.2, 0, 2.05), (-6.9, -11.0, 3.6)); YARD = ((.1, 1, 2.5), (.3, -14.0, 4.6)); PAY = ((-.45, 0, 1.75), (-.2, -9.6, 3.0))
BITE1, SPIT, BITE2 = S[0] + .32, S[0] + D[0] * .5, S[0] + D[0] * .82; HOME = S[6] + D[6] * .5; GIVE = S[6] + D[6] * .12
DOCKT = S[4] + D[4] * .97; THINK = S[3] + D[3] * .1; DROPP = S[5] + D[5] * .5
json.dump(dict(bite=[BITE1, BITE2], spit=SPIT, give=GIVE, home=HOME, dock=DOCKT, think=THINK, price=DROPP), open(f"{W}/events.json", "w"))
SPOT = [(8.2, -3.5), (11.8, -4.4), (12.3, -.8), (7.9, -.5)]; OUTP = [(3.5, -3.0), (16.5, -5.0), (16.5, -.2), (3.5, .2)]; SR = [.5, -.7, .35, -.3]
RT = [(5.6, -5.2), (8.2, -4.5), (11.8, -5.4), (13.6, -4.4), (13.7, -1.2), (12.3, .15), (10, -.3), (7.9, .3), (6.6, -1.2), (6.6, -3.0)]
def atd(p):
    return min((math.dist(along(RT, k * .1), p), k * .1) for k in range(int(length(RT) * 10)))[1]
ATD = [atd(p) for p in SPOT]
def bite(t, a):  # 口のあき具合
    return ease(t, a - .22, .16) * (1 - ease(t, a + .04, .12))
def offer(t): return (1.28, -1.3, 1.8 + .06 * math.sin(t * 2 * math.pi / (END / 24)))
MOUTH = (0, -.86, .97)

def update(t):
    x = keyed(t, [(S[4], (-7.0, 0, 0)), (DOCKT, (0, 0, 0))])[0]
    look(*cams(t, C0, [(S[1] - .15, .7, LOT), (S[3] - .3, .8, CAR), (S[4] + .1, D[4] * .85, ((-.6, 0, 1.95), (-.4, -10.6, 3.4))), (S[5] - .1, .7, YARD), (S[6] - .15, .6, PAY), (HOME, .8, C0)]))
    # 主役のカート
    away = S[1] + .7 < t < DOCKT
    turn = ease(t, S[4] - .15, .3) * (1 - ease(t, DOCKT - .35, .35)); th = .95 * turn
    HERO["r"].location = (x if away else 0, 0, 0); HERO["r"].rotation_euler = (0, 0, th + (.12 if away and t < S[4] else 0))
    chew = sum(math.sin((t - a) * 22) * .07 * (0 < t - a < .55) for a in (BITE1, BITE2)); sp = hop(t, SPIT - .05, .3, .12) + hop(t, GIVE - .05, .3, .14) + hop(t, DOCKT, .3, .1)
    HERO["b"].scale = (1 - chew * .6, 1, 1 + chew + sp); HERO["b"].location.z = sp * .6 + .04 * abs(math.sin(t * 14)) * turn
    HERO["f"].set(t, ph=1); [setattr(m, "hide_render", True) for m in HERO["f"].m]
    op = max(bite(t, BITE1), bite(t, BITE2), bite(t, SPIT + .1), bite(t, GIVE + .1), ease(t, END - .25, .25) * .5, (1 - ease(t, 0, .1)) * .5 if t < .12 else 0)
    HERO["mo"].scale = (.75 + .35 * op, 1, .16 + 1.0 * op)
    for i, c in enumerate(ROW): c["r"].location = (0, 1.05 + i * .72, 0); c["f"].set(t, ph=i); c["b"].location.z = hop(t, S[5] + .3 + i * .12, .35, .25)
    # 100円玉
    COIN.rotation_euler = (0, 0, .1 * math.sin(t * 4)); s = 1
    o = offer(t)
    if t < BITE1: u = ease(t, .1, BITE1 - .1); p = mix(o, MOUTH, u); s = 1 - .45 * u
    elif t < SPIT: p = HIDE
    elif t < BITE2:
        u = ease(t, SPIT, .3); v = ease(t, BITE2 - .3, .3); p = mix(mix(MOUTH, o, u), MOUTH, v); s = 1 - .45 * (1 - u * (1 - v)); p = (p[0], p[1], p[2] + .5 * math.sin(math.pi * u))
    elif t < GIVE: p = HIDE
    elif t < HOME + .75:
        u = ease(t, GIVE, .45); hand = (-1.45, -.95, 1.0); mp = -4 * ease(t, HOME - .05, .7); p = mix(MOUTH, (hand[0] + mp, hand[1], hand[2]), u); p = (p[0], p[1], p[2] + 1.3 * math.sin(math.pi * u)); s = .6 + .15 * u; COIN.rotation_euler.y = 2 * math.pi * u
    else: u = back(t, HOME + .75, .4); p = mix((3.4, -1.35, 2.2), o, u); COIN.rotation_euler.y = 0
    if t < GIVE: COIN.rotation_euler.y = 0
    COIN.location = p; COIN.scale = (s,) * 3; CF_.set(t, ph=2)
    # 迷子のカートと、集める店員さん
    lot = S[1] - .1 < t < S[3] + .6; L = length(RT); sc_ = L * ease(t, S[2] - .1, D[2] * 1.05) if t > S[2] - .1 else 0
    n = 0
    for i, c in enumerate(STR):
        if not lot: c["r"].location = HIDE; continue
        a = S[1] + .25 + i * .32; p = mix(OUTP[i], SPOT[i], ease(t, a, 1.0)); r = SR[i] + 1.5 * (1 - ease(t, a, 1.0)); order = ATD[i]
        if sc_ > order:
            k = ease(sc_, order, 1.3); rk = sum(ATD[j] < order for j in range(4)); q = along(RT, max(0, sc_ - 1.25 * (rk + 1))); p = mix(p, q, k)
            q2 = along(RT, max(0, sc_ - 1.25 * (rk + 1)) + .3); r = r * (1 - k) + k * max(-1.4, min(1.4, math.atan2(q2[0] - q[0], -(q2[1] - q[1]))))
        c["r"].location = (*p, 0); c["r"].rotation_euler = (0, 0, r); c["f"].set(t, sad=sc_ <= order, ph=i); c["b"].location.z = .05 * abs(math.sin(t * 9 + i)) if sc_ <= order else 0
        for j in (0, 1):
            u = (t * 1.3 + i * .3 + j * .5) % 1; y = 1 if j else -1; d = TEAR[i * 2 + j]
            d.location = (p[0] + y * (.3 + .25 * u) * math.cos(r) + .9 * math.sin(r), p[1] - .9 * math.cos(r), 1.2 + .3 * math.sin(math.pi * u) - .7 * u) if t > a + 1 and sc_ <= order else HIDE
    if not lot or sc_ > 0:
        for i, d in enumerate(TEAR):
            if not lot or sc_ > ATD[i // 2]: d.location = HIDE
    LEAVE.location.y = 3.2 - 14 * ease(t, S[1] + D[1] * .55, 1.5) if t < S[3] + .8 else 3.2
    if S[2] - .1 <= t < S[3] + .5:
        p, q = along(RT, sc_), along(RT, min(L, sc_ + .2)); STAFF.set(t, (*p, 0), max(-1.2, min(1.2, math.atan2(q[0] - p[0], -(q[1] - p[1])))) if q != p else 0, 1, sad=True)
        for i, d in enumerate(SWT): u = (t * 1.8 + i / 4) % 1; d.location = (p[0] + (-1) ** i * (.5 + .5 * u), p[1] - .2, 2.0 + .7 * math.sin(math.pi * u * .8))
    else:
        for d in SWT: d.location = HIDE
        STAFF.set(t, (2.1, .2, 0) if S[4] < t < HOME + .8 else HIDE, -.15, 0, hop(t, S[5] + .5, .4, .35) + hop(t, S[5] + 1.0, .4, .35) + hop(t, DROPP + .3, .4, .35), ph=3)
    # お客さん
    if S[3] - .8 < t < HOME + .8:
        w = turn if t < DOCKT else (1 if t > HOME - .05 else 0); hx, hy = math.sin(th), -math.cos(th)
        side = (x - 1.35, -.1); push = (x - 1.5 * hx, -1.5 * hy); p = mix(side, push, turn) if t < DOCKT else (-1.35 - 4 * ease(t, HOME - .05, .7), -.1)
        MAN.set(t, (*p, 0), .95 * turn + (.35 * (1 - turn) if t > DOCKT else 0) - 1.2 * ease(t, HOME - .1, .2), w, hop(t, S[3] + D[3] * .55, .4, .35) + hop(t, GIVE + .5, .4, .4) + hop(t, GIVE + .95, .35, .3), ph=2)
    else: MAN.set(t, HIDE)
    # 吹き出し：預けた100円を思い出す
    k = back(t, THINK, .35) * (1 - ease(t, S[4] - .05, .25)) if t > THINK else 0
    for o, q in zip(BUB, ((-7.6, 0, 3.85), (-8.1, -.2, 2.85), (-8.2, -.3, 2.55))):
        o.location = q if k > .01 else HIDE; b = o.get("s") or list(o.scale); o["s"] = b; o.scale = [v * max(k, .001) for v in b]
    CO2.location = (-7.6, -.5, 3.85 + .07 * math.sin(t * 7)) if k > .01 else HIDE; CO2.scale = (1.15 * max(k, .001) * (1 + .12 * hop(t, S[3] + D[3] * .55, .5, 1)),) * 3; CF2.set(t)
    # 値札
    k = back(t, S[5] + D[5] * .42, .35) * (1 - ease(t, S[6] - .2, .25)) if t > S[5] + D[5] * .42 else 0
    TAG.location = (0, .4, 4.75) if k > .01 else HIDE; TAG.scale = (max(k, .001) * 1.15,) * 3; ARW.location.z = .12 - .28 * ((t * 1.6) % 1)
    for i, o in enumerate(STAR):
        u = (t - GIVE - .42) / .7; a = i / 10 * 2 * math.pi; o.location = (-1.45 + 1.1 * u * math.cos(a), -1.1, 1.2 + 1.1 * u * math.sin(a)) if 0 < u < 1 else HIDE; o.scale = (1.3 * math.sin(math.pi * cl(u)) + .001,) * 3

run(update, dict(lot=(10, 0, 0)))
