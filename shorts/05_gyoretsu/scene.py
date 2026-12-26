"""遊園地。ドラゴン型コースターと、ふつうの列・追い越す列。時間に値段がつく様子を見せる"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../common"))
from chara import *

sky("86D4FF"); box((120, 120, .4), (0, 20, -.2), mat("F6D9A6", .9), bevel=0)
for x, y, q in ((-11, 30, 6), (1, 33, 8), (12, 30, 6.5)): ball(q, (x, y, -1.5), mat("79C864", .9), scale=(1.3, .6, 1))
for x, y, z in ((-7, 32, 14), (5, 32, 17)):
    for d, q in ((-1.3, 1), (0, 1.5), (1.4, 1.1)): ball(q, (x + d, y, z), mat("FFFFFF", .9, emit=.5), scale=(1, .5, .75))
# 観覧車
FW = empty((-6.2, 25, 6.5)); WH = mat("FFFFFF", .4)
bpy.ops.mesh.primitive_torus_add(major_radius=4.2, minor_radius=.14, rotation=(math.pi / 2, 0, 0)); fin(bpy.context.object, mat("FF7FA5", .4), FW)
for k in range(4): box((8.3, .12, .12), (0, 0, 0), WH, FW).rotation_euler = (0, k * math.pi / 4, 0)
CAB = [box((.95, .8, .95), (0, 0, 0), mat(c, .4), bevel=.2) for c in ("FF5A5F", "FFB400", "2EC4B6", "3A86FF") * 2]
for q in (-1, 1): line([(-6.2, 25, 6.5), (-6.2 + q * 2.4, 25, 0)], .16, WH)

# コースターの道（1周 u=0〜1）
def P(u):
    a = 2 * math.pi * u; return Vector((3.7 * math.sin(a), 12.2 - 3.0 * math.cos(a), 1.25 + 1.55 * (1 - math.cos(a)) + 1.15 * math.sin(a * 3) * (1 - math.cos(a)) / 2))
N = 160; PT = [P(i / N) for i in range(N + 1)]; CUM = [0]
for a, b in zip(PT, PT[1:]): CUM.append(CUM[-1] + (b - a).length)
LT = CUM[-1]
def at(s):
    s %= LT; i = next(k for k in range(N) if CUM[k + 1] >= s); f = (s - CUM[i]) / (CUM[i + 1] - CUM[i]); p = PT[i].lerp(PT[i + 1], f)
    d = (PT[(i + 2) % N] - PT[i]).normalized(); return p, d
RAIL = mat("3A62D8", .35, coat=.5)
for q in (-1, 1):
    ps = []
    for i in range(N + 1):
        d = (PT[(i + 1) % N] - PT[i - 1 if i else N - 1]); n = Vector((d.y, -d.x, 0)).normalized(); ps.append(PT[i] + n * .3 * q)
    line(ps, .075, RAIL)
for i in range(0, N, 3): p, d = PT[i], (PT[(i + 1) % N] - PT[i]); box((.75, .12, .07), p + Vector((0, 0, -.05)), WH, bevel=.01).rotation_euler = (0, 0, math.atan2(d.y, d.x) - math.pi / 2)
for i in range(0, N, 12): p = PT[i]; cyl(.09, p.z, (p.x, p.y, p.z / 2 - .1), WH, v=14)
# 乗り場
box((4.6, 1.5, .5), (0, 7.9, .25), mat("FF8FAB", .5), bevel=.08); 
for q in (-1, 1): cyl(.1, 3.1, (q * 2.1, 7.5, 1.7), WH)
prism([(-2.7, 0), (2.7, 0), (2.2, .7), (-2.2, .7)], 1.3, (0, 7.5, 3.2), mat("FF5A5F", .4, coat=.4)); text("ドラゴンコースター", .46, (0, 6.82, 3.55), WHITE)

# ドラゴン列車：頭はDragonの頭だけを借りる
DR = Dragon(body="E8453C", belly="FFE3A0", wing="FFB400")
for o in list(DR.body.children):
    if o not in (DR.head, *DR.wings): 
        for c in list(o.children): bpy.data.objects.remove(c)
        bpy.data.objects.remove(o)
for o in list(DR.root.children):
    if o is not DR.body: bpy.data.objects.remove(o)
DR.arms = []
for w in DR.wings: w.parent = DR.head; w.location = (w.location.x * 1.2, .42, .05); w.scale = (.8,) * 3
def car():
    ball(.55, (0, 0, .28), mat("E8453C", .4, coat=.4), None, (.95, 1.1, .8), 24); ball(.42, (0, 0, .14), mat("FFE3A0", .5), None, (.95, 1.2, .8), 20)
    for q in (-1, 1): ball(.15, (q * .47, 0, .1), mat("FFB400", .4), None, (.5, 1, 1), 14)
CARS = [inst(merge(car)) for _ in range(1)]; CARS += [inst(CARS[0].data) for _ in range(5)]
def tailp(): bpy.ops.mesh.primitive_cone_add(radius1=.4, radius2=.02, depth=1.2, rotation=(-math.pi / 2, 0, 0)); fin(bpy.context.object, mat("E8453C", .4, coat=.4)).location = (0, .4, .28)
TAIL = inst(merge(tailp))

# 人
HAP = [person(*c) for c in SHIRTS]; SADP = [person(*c, sad=True) for c in SHIRTS]; VIPM = person("FFC21F", "4A2E22", gold=True); VIPS = [person(c, h, gold=True) for c, h in SHIRTS]
RID = [inst(HAP[(i * 5 + 1) % 6]) for i in range(5)]
# ふつうの列：つづら折り
Q = [(-2.6, -3.2), (1.3, -3.2), (1.3, -1.5), (-2.6, -1.5), (-2.6, .2), (1.3, .2), (1.3, 1.9), (-2.6, 1.9), (-2.6, 3.6), (1.3, 3.6), (1.3, 5.3), (-.6, 5.3), (-.6, 6.9)]
LQ = length(Q); GAP = .95; NP = int(LQ / GAP); LINE = [inst(HAP[i % 6]) for i in range(NP + 1)]
ROPE = mat("7A4AE0", .4); POSTM = mat("FFD23F", .3, coat=.4)
for y in (-2.35, -.65, 1.05, 2.75, 4.45):
    x0, x1 = (-3.2, .7) if round((y + 2.35) / 1.7) % 2 == 0 else (-2.0, 1.9)
    line([(x0, y, .62), (x1, y, .62)], .045, ROPE)
    for k in range(4): cyl(.07, .75, (x0 + (x1 - x0) * k / 3, y, .37), POSTM, v=14)
# 追い越す列
FX = 2.65; box((1.05, 11.4, .05), (FX, .9, .02), mat("FFC93C", .5, emit=.1), bevel=.02)
for y in range(-4, 7, 2): prism([(-.28, 0), (.28, 0), (0, .36)], .03, (FX, y - .2, .06), WH, bevel=0).rotation_euler = (-math.pi / 2, 0, 0)
for x in (2.05, 3.25):
    line([(x, -4.6, .62), (x, 6.4, .62)], .05, mat("E8453C", .4))
    for y in range(-4, 7, 2): cyl(.075, .78, (x, y - .5, .38), POSTM, v=14)
VIP = inst(VIPM); VQ = [inst(VIPS[i % 6]) for i in range(11)]
GATE = empty(HIDE); box((1.5, .25, .85), (0, 0, 1.35), mat("E5383B", .4, coat=.4), GATE, .1); text("売り切れ", .33, (0, -.15, 1.36), WHITE, GATE)
for q in (-1, 1): cyl(.07, 1.1, (q * .55, 0, .5), WH, GATE)

# 時計
class Clock:
    def __init__(s, col):
        s.r = empty(HIDE); cyl(1, .3, (0, 0, 0), mat(col, .35, coat=.5), s.r, .08, (math.pi / 2, 0, 0)); cyl(.84, .06, (0, -.16, 0), mat("FFFFFF", .5, emit=.15), s.r, .02, (math.pi / 2, 0, 0))
        for q in (-1, 1): ball(.24, (q * .62, 0, .86), mat(col, .35, coat=.5), s.r)
        for k in range(12): a = k * math.pi / 6; box((.06, .03, .13), (.7 * math.sin(a), -.2, .7 * math.cos(a)), EYE, s.r, .01).rotation_euler = (0, a, 0)
        s.f = Face(s.r, 0, -.24, -.18, 1.25); s.h = []
        for l, w in ((.6, .06), (.4, .09)): e = empty((0, -.29, 0), s.r); s.h.append(e); box((w, .04, l), (0, 0, l / 2), EYE, e, .02)
        ball(.07, (0, -.31, 0), EYE, s.r)
    def set(s, t, loc, k, spin, sad=False): put(s.r, loc, max(.001, k)); s.h[0].rotation_euler = (0, spin, 0); s.h[1].rotation_euler = (0, spin / 12 + 1, 0); s.f.set(t, sad)
CB, CS = Clock("8E7CC3"), Clock("FF8A1F")
CO = coin(.3); BUILD = [inst(CO) for _ in range(84)]; PAY = [inst(CO) for _ in range(16)]
sun((.5, .8, -1.2), 2.2); area((-8, -8, 14), (0, 3, 0), 6, 900, (.9, .95, 1))

C0 = ((.95, -.3, 1.35), (1.75, -11.2, 4.5)); RIDE = ((0, 11.2, 3.3), (.3, -7.0, 8.0)); MID = ((.4, .6, 1.9), (.9, -14.6, 9.6)); PILE = ((-.6, 9.0, 3.2), (-1.8, -9.6, 7.4)); ALL = ((.2, 3.6, 1.2), (.2, -14.5, 15.0)); FAST = ((1.2, 1.2, .9), (2.3, -11.8, 8.8)); TIME = ((.2, -1.6, 3.0), (.2, -13.0, 5.6))
S1, S2, S3, S4, S5, S6 = S[1:]; LIM = S5 + D[5] * .64; HOMET = S6 + D[6] * .72
MOVES = [(S1 - .3, .9, RIDE), (S2 - .2, .9, MID), (S3 - .15, .7, PILE), (S4 - .1, .9, ALL), (S5 - .15, .8, FAST), (S6 - .1, .7, TIME), (HOMET, 1.0, C0)]
PAYT = [S4 + D[4] * .3 + i * .17 for i in range(16)]
json.dump(dict(lim=LIM, home=HOMET, pay=PAYT, buy=S2 + D[2] * .55), open(f"{W}/events.json", "w"))
def headto(o, d, k, loc): put(o, loc, k, (math.asin(max(-1, min(1, -d.z))) * -1 * -1, 0, math.atan2(d.y, d.x) + math.pi / 2))
# ふつうの列の進み（人数ぶん＝6の倍数進むとつながる）
STEPS = [.9, 1.9, 2.9, S1 + 1, S1 + 2.6, S2 + .6, S3 + 1, S4 + .6, S4 + 1.8, S4 + 3.0, LIM + .5, LIM + 1.3]
def shift(t): return sum(ease(t, a, .45) for a in STEPS)

def update(t):
    look(*cams(t, C0, MOVES))
    s = 5 * LT * t / END + LT * .27; p, d = at(s)
    for k, o in enumerate(CAB): a = k * math.pi / 4 + t * .25; o.location = (-6.2 + 4.2 * math.sin(a), 24.7, 6.5 + 4.2 * math.cos(a) - .3)
    FW.rotation_euler = (0, t * .25, 0)
    stuck = S5 + D[5] * .2 < t < LIM + .3
    yaw = lambda d: math.atan2(d.y, d.x) + math.pi / 2
    DR.pose(t, (p.x, p.y, p.z - 1.55), 1.8, yaw(d), .5, .55 if not stuck else 0, sad=stuck); DR.root.rotation_euler = (math.asin(-d.z) * -1, 0, yaw(d))
    h = (-yaw(d) + math.pi) % (2 * math.pi) - math.pi; DR.head.rotation_euler = (0, 0, max(-1.0, min(1.0, h)))
    for i, o in enumerate(CARS):
        p, d = at(s - 1.45 - 1.25 * i); put(o, p + Vector((0, 0, .12)), 1.3, (-math.asin(-d.z), 0, yaw(d)))
        if i < 5: put(RID[i], p + Vector((0, 0, .42)), .95, (-math.asin(-d.z), .1 * math.sin(t * 9 + i), yaw(d)))
    p, d = at(s - 1.45 - 1.25 * 6 + .1); put(TAIL, p + Vector((0, 0, .12)), 1.3, (-math.asin(-d.z), 0, yaw(d)))
    # ふつうの列
    off = shift(t); w = off % 1
    for i, o in enumerate(LINE):
        q = (i + w) * GAP
        if q > LQ: o.location = HIDE; continue
        x, y = along(Q, q); x2, y2 = along(Q, min(q + .1, LQ)); c = (i - int(off)) % 6
        sad = stuck or S2 - .1 < t < S2 + D[2] * .5; o.data = (SADP if sad else HAP)[c]
        walk = 0 < w < 1; jump = hop(t, S2 + .3 + i * .03, .3, .2) + (abs(math.sin(t * 13 + i)) * .1 if walk else 0)
        if stuck: x += .04 * math.sin(t * 30 + i * 2)
        turn = .9 * math.sin(i * 1.7 + t * .8) * .35
        if t < 3.6 or t > HOMET: turn = max(-1.2, min(1.2, math.atan2(vipx(t)[0] - x, -(vipx(t)[1] - y)))) if abs(vipx(t)[1] - y) < 3.4 and vipx(t)[1] - y < 1 else turn
        put(o, (x, y, jump), 1, (0, 0, turn))
    # 追い越す人
    x, y = vipx(t); mv = t < S1 or t > HOMET or S2 + .6 < t < S3; put(VIP, (x, y, .05 + abs(math.sin(t * 12)) * .14 * mv) if t < S3 + .5 or t > S6 - .2 else HIDE, 1.12, (0, 0, (.5 * math.sin(t * 2.2) - .35) if mv else -.25))
    # 時計
    k1 = back(t, S2 + .15, .4) * (1 - ease(t, S3 - .1, .3)); buy = S2 + D[2] * .5
    CB.set(t, (-1.0, .4, 4.0 + .1 * math.sin(t * 3)), k1 * (1.25 + .35 * ease(t, S2 + .3, 1.2)) if k1 > 0 and t < S4 else .001, t * 9, True)
    k2 = back(t, S2 + .35, .4) * (1 - ease(t, S3 - .1, .3)); tm = back(t, S6 + D[6] * .36, .5) * (1 - ease(t, HOMET - .05, .5))
    if t < S4: CS.set(t, (FX + .1, y, 2.75 + .08 * math.sin(t * 4)), k2 * (.95 - .5 * ease(t, buy, .5)) + .0 if k2 > 0 else .001, t * (9 if t < buy else 2) if t < buy else buy * 9 + (t - buy) * 2)
    else: CS.set(t, (.2, -2.6, 3.7 + hop(t, S6 + D[6] * .7, .4, .4) + .1 * math.sin(t * 3)), 1.5 * tm if tm > 0 else .001, t * 5)
    # もう1台つくるお金
    for i, o in enumerate(BUILD):
        g = S3 + .15 + i * .022; e = ease(t, g, .25); c = i % 6; lv = i // 6
        put(o, (-2.6 + (c % 3) * .62, 6.2 - (c // 3) * .62, .15 + lv * .2 + 3 * (1 - e)) if g < t < S4 + .3 else HIDE, 1.05, (math.pi / 2, 0, 0))
    # 券を買った人：お金が乗り場へ、人は追い越す列へ
    for i, (o, a) in enumerate(zip(PAY, PAYT)):
        e = (t - a) / .8; yy = -3.4 + (i * 2.3) % 8; put(o, arc((FX, yy, 1.7), (0, 7.2, 4.6), cl(e), 1.6) if 0 < e < 1 else HIDE, 1.2, (0, 0, t * 9))
    for i, o in enumerate(VQ):
        a = S4 + D[4] * .22 + i * .5
        full = S5 + D[5] * .12; v = (t - a) * 2.6
        yy = -5.6 + v; stop = 5.9 - i * .92
        if t > LIM: stop += (t - LIM - .3) * 4 * (t > LIM + .3)
        yy = min(yy, stop); on = t > a and yy < 7.0 and t < S6 + .6
        mvg = yy < stop - .01
        put(o, (FX, yy, .05 + abs(math.sin(t * 12 + i)) * .13 * mvg) if on else HIDE, 1.05, (0, 0, .4 * math.sin(t * 2 + i)))
    g = ease(t, LIM - .1, .3) * (1 - ease(t, S6 - .1, .3)); put(GATE, (FX, -4.9, 5 * (1 - g)) if LIM - .1 < t < S6 + .2 else HIDE, 1.2)

def vipx(t):
    if t < S1 + .5: return FX, -3.6 + 1.75 * t
    if t < S4: return FX, -3.2 + 1.15 * max(0, t - S2 - .5)
    return FX + 1.3 * (END - t), -3.6 - .5 * (END - t)

run(update, dict(vip=(FX, -3, 3.4), big=(-1.0, .4, 5.9), pile=(-1.9, 5.8, 3.4), stn=(0, 7, 4.6), mid=(.2, -2.6, 5.7), lane=(FX, -1, 2.0), q=(-.7, -1, 2.0)))
