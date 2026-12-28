"""飛行機のオーバーセールス。ひな壇型の客室・18万人の群衆・離陸する飛行機の3セット"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../common"))
from kit import *

SEATM, SEATD, CUSH, ARM = mat("3F7BFF", .6), mat("2B57C9", .6), mat("6FA0FF", .6), mat("F4F1E8", .5)
WALL, FLO, STEP_, SKY, FRAME = mat("FFF3DF", .8), mat("F2C48D", .8), mat("E9A86A", .8), mat("8FD8FF", .8, emit=.3), mat("FFFFFF", .5)
RED, GOLD, NAVY, TICK = mat("FF3B4E", .5), mat("FFCB2E", .5), mat("23305E", .6), mat("FF9A3C", .6)
SKIN = [mat("FFD3A8", .6), mat("F2B98A", .6), mat("C98B5E", .6)]
CLO = [mat(c, .6) for c in ("FF6B6B", "2EC4B6", "FFD166", "9B5DE5", "F15BB5", "43AA8B", "F9844A", "4D96FF", "B5E48C", "FF8FAB")]
HAIR = [mat(c, .7) for c in ("3A2A25", "6B4423", "1F1F2E", "B5651D")]

# ---------- 客室 ----------
POS = [(x, r * 1.7, r * 2.05) for r in range(3) for x in (-1.75, 0, 1.75)]
for r in range(3):
    box((7.2, 1.7, 2.05), (0, r * 1.7 + .1, r * 2.05 - 1.025), FLO); box((7.2, .1, .16), (0, r * 1.7 - .78, r * 2.05 - .06), STEP_)
box((7.2, 7, .3), (0, -4.2, -.15), FLO)
box((7.6, .3, 11), (0, 4.6, 5.4), WALL)
for x in (-3.65, 3.65): box((.3, 12, 11), (x, 0, 5.4), WALL)
for x in (-2.2, 0, 2.2):
    cyl(.62, .1, (x, 4.42, 7.35), FRAME, rot=(math.pi / 2, 0, 0)).scale = (1, 1.25, 1); cyl(.47, .14, (x, 4.4, 7.35), SKY, rot=(math.pi / 2, 0, 0)).scale = (1, 1.25, 1)
class Seat:
    def __init__(s, p):
        s.p = p; s.o = o = empty(p)
        box((1.25, .95, .4), (0, 0, .3), SEATD, o, .12); box((1.1, .9, .2), (0, -.06, .55), CUSH, o, .08)
        box((1.25, .34, 1.35), (0, .42, 1.1), SEATM, o, .14); box((.95, .3, .5), (0, .38, 1.85), CUSH, o, .12)
        for q in (-1, 1): box((.18, .85, .16), (q * .68, -.02, .82), ARM, o, .06)
        s.f = Face(o, 0, .22, 1.35, 1.25)
SEATS = [Seat(p) for p in POS]

class Person:
    def __init__(s, i, hat=False):
        s.r = empty(HIDE); s.b = b = empty((0, 0, 0), s.r); c = NAVY if hat else CLO[i % 10]; sk = SKIN[i % 3]; h = HAIR[i % 4]
        ball(.46, (0, 0, .58), c, b, (1, .82, 1.12)); ball(.47, (0, 0, 1.4), sk, b, seg=32)
        ball(.5, (0, .08, 1.52), h, b, (1.02, .96, .92), 32)
        if i % 3 == 1:
            for q in (-1, 1): ball(.2, (q * .52, .1, 1.5), h, b)
        if i % 3 == 2: ball(.22, (0, .1, 2.05), h, b)
        if hat: cyl(.34, .2, (0, 0, 1.98), NAVY, b, .05); cyl(.36, .06, (0, 0, 1.9), GOLD, b, .02); box((.4, .12, .16), (0, -.36, .92), RED, b, .05)
        s.f = Face(b, 0, -.44, 1.36, 1.05, cheeks=False)
        for q in (-1, 1): ball(.075, (q * .31, -.335, 1.27), PINK, b, (1, .25, .6)).rotation_euler = (.2, 0, q * .75)
        s.feet = [ball(.15, (q * .2, -.05, .1), NAVY, s.r, (1, 1.4, .7)) for q in (-1, 1)]
        s.h = [ball(.13, (q * .5, -.12, .72), sk, b) for q in (-1, 1)]
    def put(s, p, t=0, sad=False, k=1, rz=0, walk=0, tilt=0, ph=0, sq=0):
        s.r.location = p; s.r.scale = (k * (1 + sq), k * (1 + sq), k * (1 - sq)); s.b.rotation_euler = (0, tilt + .08 * math.sin(t * 12) * walk, rz); s.b.location.z = abs(math.sin(t * 12)) * .14 * walk
        for i, f in enumerate(s.feet): f.location.z = .1 + .14 * max(0, math.sin(t * 12 + i * math.pi)) * walk
        s.f.set(t, sad, ph)
    def hands(s, l=(0, 0, 0), r=(0, 0, 0)):
        for h, q, d in zip(s.h, (-1, 1), (l, r)): h.location = (q * .5 + d[0], -.12 + d[1], .72 + d[2])
P = [Person(i) for i in range(11)]; CREW = Person(3, True)

def ticket():
    o = empty(HIDE); box((.78, .06, .42), (0, 0, 0), TICK, o, .03); box((.2, .07, .42), (.29, 0, 0), FRAME, o, .02)
    f = Face(o, -.1, -.05, .04, .5); return o, f
TK = [ticket() for _ in range(13)]
COIN = empty(HIDE); cyl(.48, .14, (0, 0, 0), GOLD, COIN, .04, (math.pi / 2, 0, 0)); COF = Face(COIN, 0, -.09, .05, .95)
WING = [ball(.32, (q * .62, .05, .12), FRAME, COIN, (1.2, .25, .65)) for q in (-1, 1)]
ENV = empty(HIDE); box((.8, .08, .52), (0, 0, 0), FRAME, ENV, .02); box((.12, .1, .53), (0, 0, 0), RED, ENV, .01); box((.81, .1, .1), (0, 0, 0), RED, ENV, .01)
PUFF = [ball(.3, HIDE, FRAME) for _ in range(16)]
def puff(base, t, a, c):
    for i in range(8):
        x = (t - a) / .6; o = PUFF[base + i]
        if 0 < x < 1:
            an = i * math.pi / 4; r = .25 + .85 * x ** .5; o.location = (c[0] + r * math.cos(an), c[1] - .5, c[2] + 1.1 + r * math.sin(an)); o.scale = (1.5 * math.sin(math.pi * x ** .6) + .01,) * 3
        else: o.location = HIDE

# ---------- 群衆（x=60） ----------
def crowd():
    bpy.ops.mesh.primitive_uv_sphere_add(radius=1, segments=12, ring_count=8); b = bpy.context.object; v0 = [tuple(v.co) for v in b.data.vertices]; f0 = [tuple(p.vertices) for p in b.data.polygons]; bpy.data.objects.remove(b)
    G = {}
    for i in range(61):
        for j in range(58):
            if i == 30 and j == 6: continue
            x, y = 60 + (i - 30) * .95 + (j % 2) * .45, (j - 6) * 1.0; c = random.randrange(6)
            G.setdefault(CLO[c], []).append(((x, y, .42), (.32, .28, .42))); G.setdefault(SKIN[c % 3], []).append(((x, y, 1.05), (.32,) * 3)); G.setdefault(HAIR[c % 4], []).append(((x, y + .05, 1.14), (.34, .33, .3)))
    for m, L in G.items():
        vs = [(p[0] + a * s[0], p[1] + b_ * s[1], p[2] + c * s[2]) for p, s in L for a, b_, c in v0]; n = len(v0)
        me = bpy.data.meshes.new("cr"); me.from_pydata(vs, [], [tuple(k + q * n for k in f) for q in range(len(L)) for f in f0]); me.update()
        o = bpy.data.objects.new("cr", me); sc.collection.objects.link(o); fin(o, m)
    box((90, 90, .2), (60, 30, -.1), mat("FFE9B8", .9), bevel=0)
crowd()
box((160, .3, 90), (60, 60, 30), mat("7FD0FF", .9, emit=.35), bevel=0)
# ---------- 外（x=-300） ----------
box((200, 90, .3), (-300, 30, -.15), mat("8BD17C", .9), bevel=0); box((200, 5, .32), (-300, 2, -.14), mat("6E7488", .9), bevel=0)
for i in range(30): box((2, .3, .34), (-350 + i * 4, 2, -.13), FRAME, bevel=0)
box((300, .3, 160), (-300, 75, 30), mat("7FD0FF", .9, emit=.35), bevel=0)
def cloud(x, y, z, k):
    for a, b, c in ((-1, 0, .7), (0, .35, 1), (1, 0, .75), (.2, -.2, .8)): ball(c * k, (x + a * k, y, z + b * k), mat("FFFFFF", .8, emit=.3))
for x, z, k in ((-306, 9, 1.6), (-294, 14, 2.1), (-303, 19, 1.4), (-290, 6, 1.3), (-312, 15, 1.8)): cloud(x, 24, z, k)
PL = empty(HIDE); ball(1.15, (0, 0, 0), FRAME, PL, (2.9, 1, 1), 32); box((3.6, .1, .3), (-.2, -1.1, -.35), RED, PL, .04)
prism([(-3.1, .3), (-2.0, .6), (-3.0, 2.3), (-3.7, 2.3)], .22, (0, 0, 0), RED, PL)
w = prism([(-.9, 0), (.9, 0), (-.6, -2.6), (-1.3, -2.6)], .2, (0, -.8, -.25), SEATM, PL); w.rotation_euler = (-1.25, 0, 0)
for i in range(6): cyl(.17, .1, (-1.9 + i * .52, -1.02, .38), SKY, PL, rot=(math.pi / 2, 0, 0))
PLF = Face(PL, 2.15, -.82, .22, 1.3)

for x in (0, 60, -300):
    area((x - 5, -9, 14), (x, 1, 3), 5, 1900, (1, .97, .92))
area((6, -8, 6), (0, 1, 3), 5, 420, (.9, .95, 1)); area((60, 10, 30), (60, 20, 0), 12, 9000, (1, 1, 1)); area((-300, -12, 16), (-300, 10, 8), 10, 4500, (1, 1, 1))

HOOK = ((0, .1, 1.35), (0, -9.4, 1.9)); FULL = ((0, 1.6, 3.35), (0, -14.0, 5.2)); EMP = ((0, 1.7, 3.25), (0, -6.2, 3.7)); FRONT = ((0, 0, 1.55), (0, -11.4, 2.7))
CUT = S[0] + D[0] * .5; HOME = S[6] + D[6] * .56
NOS = [S[1] + D[1] * .55, S[1] + D[1] * .72]; FLY = S[2] + .45; GONE = S[3] + D[3] * .3; IN = S[3] + D[3] * .6; FULLT = IN + .55
ENVT = S[4] + D[4] * .3; OFF = S[4] + D[4] * .62; SWAP = OFF + .5; TAKE = S[6] + .45
json.dump(dict(cut=CUT, home=HOME, nos=NOS, fly=FLY, gone=GONE, sit=IN, full=FULLT, env=ENVT, off=OFF, swap=SWAP, take=TAKE), open(f"{W}/events.json", "w"))
sit = lambda i: (POS[i][0], POS[i][1] - .22, POS[i][2] + .52)
ANCH = {}

def hook(t, k):
    """1つの席を2人で取り合う。k=ドンの強さ"""
    push = .1 * math.sin(t * 9) + .1 * k
    for i, q in ((0, -1), (1, 1)):
        P[i].put((q * (1.18 - push * .4), -.75, .0), t, True, 1.12, -q * .75, .5, -q * .12, i); P[i].hands(*(((0, 0, 0), (.1, -.1, 1.05)) if q < 0 else ((-.1, -.1, 1.05), (0, 0, 0))))
        o, f = TK[i]; o.location = (q * .62, -1.5, 2.3 + .06 * math.sin(t * 9 + i)); o.rotation_euler = (0, -q * .15, 0); o.scale = (1.1,) * 3; f.set(t, True)

def update(t):
    for p in P + [CREW]: p.r.location = HIDE; p.hands()
    for o, _ in TK: o.location = HIDE; o.scale = (1,) * 3; o.rotation_euler = (0, 0, 0)
    COIN.location = ENV.location = PL.location = HIDE
    for i, s in enumerate(SEATS): s.o.location = s.p; s.f.set(t, False, i); s.o.rotation_euler = (0, 0, 0); s.o.scale = (1, 1, 1)
    puff(0, t, NOS[0], POS[4]); puff(8, t, NOS[1], POS[2])
    if t > S[2]: puff(0, t, GONE, POS[4])
    if t < CUT or t >= HOME:
        u = t if t < CUT else t - END
        z = ease(t, .1, .5) if t < CUT else 0; look(HOOK[0], mix((0, -9.4, 1.9), (0, -8.3, 1.8), z)); hook(u, z); SEATS[1].f.set(t, True)
        SEATS[1].o.rotation_euler = (0, .05 * math.sin(u * 9), 0)
    elif t < S[1] - .1:                      # 券が降ってくる：席より多い
        look(FULL[0], mix(FULL[1], (0, -13.2, 5.0), ease(t, CUT, 2)))
        for i, (o, f) in enumerate(TK[:12]):
            a = CUT + .12 + i * .11 + (.25 if i > 8 else 0); e = cl((t - a) / .4); q = POS[i] if i < 9 else ((-1.6, 0, 1.6)[i - 9], -1.9, .35)
            o.location = (q[0], q[1] - .6, q[2] + 1.0 * (i < 9) + (1 - e) ** 1 * 8 + hop(t, a + .4, .3, .35)) if t > a else HIDE
            o.scale = (1.5,) * 3; o.rotation_euler = (0, .5 * math.sin(i * 5) * (1 - e) + .12 * math.sin(t * 10 + i) * (i > 8), 0); f.set(t, i > 8, i)
        for i, s in enumerate(SEATS): s.f.set(t, t > CUT + 1.4)
    elif t < S[2] - .1:                      # 予約したのに来ない
        look(FULL[0], (0, -13.4, 5.0))
        for i in range(9):
            if (i == 4 and t > NOS[0] + .1) or (i == 2 and t > NOS[1] + .1): SEATS[i].f.set(t, True); continue
            p = sit(i); P[i].put((p[0], p[1], p[2] + hop(t, S[1] + i * .05, .35, .3)), t, False, .86, 0, 0, 0, i)
    elif t < S[3] - .1:                      # 空席からコインが飛び去る
        look(EMP[0], mix(EMP[1], (0, -5.2, 3.6), ease(t, S[2], 3)))
        for i in (0, 1, 2, 3, 5, 6, 7, 8):
            if i != 2: P[i].put(sit(i), t, False, .86, (.5 if i == 3 else -.5 if i == 5 else 0), 0, 0, i)
        SEATS[4].f.set(t, True); e = cl((t - FLY) / 2.4); SEATS[4].o.scale = (1, 1, 1 - .06 * ease(t, FLY, .3) + .03 * math.sin(t * 6))
        COIN.location = (.95 * math.sin(e * 5) * (1 - e * .4), .75, 3.55 + 3.9 * e ** 1.5 + .1 * math.sin(t * 14)); COIN.scale = (1.15,) * 3; COF.set(t, False)
        for q, w_ in zip((-1, 1), WING): w_.rotation_euler = (0, q * .6 * math.sin(t * 22), 0)
    elif t < S[4] - .1:                      # 1人多く予約 → 1人来ない → ぴったり満席
        look(FULL[0], (0, -13.8, 5.0)); cheer = lambda i: hop(t, FULLT + .1 + (i % 3) * .07, .4, .45) + hop(t, FULLT + .6 + (i % 3) * .07, .4, .3)
        for i in range(9):
            if i == 4 and t > GONE + .1: SEATS[4].f.set(t, True); continue
            p = sit(i); P[i].put((p[0], p[1], p[2] + cheer(i)), t, False, .86, 0, 0, 0, i)
        a, b = (0, -2.1, 0), sit(4); e = ease(t, IN, .55); q = mix(a, b, e)
        P[9].put((q[0], q[1] - 1.4 * math.sin(math.pi * e), q[2] + 1.6 * math.sin(math.pi * e) + cheer(4)), t, t < GONE + .3, 1 - .14 * e, 0, .6 * (t < GONE), 0, 9)
        if t < IN + .1: o, f = TK[9]; o.location = (.8, -2.5, 1.2 + .1 * math.sin(t * 8)); f.set(t); P[9].hands((0, 0, 0), (.2, -.2, .4))
    elif t < S[5] - .1:                      # 全員来た！ お礼を払って便を変えてもらう
        look(FRONT[0], mix(FRONT[1], (0, -10.6, 2.6), ease(t, S[4], 3)))
        shake = .06 * math.sin(t * 30) * (t < ENVT)
        for i in range(9):
            if i == 1: continue
            p = sit(i); P[i].put((p[0] + shake, p[1], p[2]), t, t < ENVT, .86, 0, 0, 0, i)
        SEATS[1].f.set(t, True); e = ease(t, OFF, .45); q = mix(sit(1), (-.15, -2.0, 0), e); w_ = ease(t, SWAP + .35, .9)
        P[1].put((q[0] - 3.6 * w_, q[1], q[2] + .8 * math.sin(math.pi * e) + hop(t, OFF - .5, .35, .3)), t, t < ENVT, .86 + .1 * e, -.9 * (0 < w_ < 1), w_ > 0, 0, 1)
        e2 = ease(t, SWAP, .5); q2 = mix((-1.45, -2.1, 0), sit(1), e2)
        P[9].put((q2[0], q2[1], q2[2] + 1.3 * math.sin(math.pi * e2)), t, t < SWAP, 1 - .14 * e2, 0, .7 * (t < ENVT), 0, 9)
        c = ease(t, ENVT - .5, .5); cx = 4.2 - 2.85 * c; CREW.put((cx, -2.2, 0), t, False, 1.05, .45, c < 1, 0, 5); CREW.hands((-.15, -.25, .35), (0, 0, 0))
        g = ease(t, OFF + .15, .4); ENV.location = mix((cx - .85, -2.65, 1.2 + .06 * math.sin(t * 8)), (P[1].r.location.x + .1, -2.65, .72), g) if t > ENVT - .5 else HIDE; ENV.scale = (1.25,) * 3
    elif t < S[6] - .1:                      # 18万人に1人
        e = ease(t, S[5] + .5, 3.0); look(mix((60, 0, 1.5), (60, 11, 0), e), mix((60, -5.5, 6.2), (60, -24, 27), e))
        P[0].put((60, 0, hop(t, S[5] + .2, .4, .4) + .25 * abs(math.sin(t * 7)) * e), t, True, 1.3 + .5 * e, 0, 0, 0, 0)
    else:                                    # 離陸
        e = ease(t, TAKE - .2, 1.9); x = -301.6 + .5 * (t - S[6]) + .6 * e; z = 1.4 + 8.2 * e
        look((-300.2, 2, 5.2), (-300.2, -17.5, 5.6)); PL.location = (x, 1.5, z + .05 * math.sin(t * 40) * (1 - e)); PL.rotation_euler = (0, -.42 * math.sin(math.pi * min(1, e * 1.1) ** .7) if e < .9 else -.1, 0); PLF.set(t); PL.scale = (.95,) * 3

run(update, dict(seat=(0, .3, 1.6), empty=(0, 1.9, 3.6), s4=(0, 1.2, 4.3), s2=(1.75, -.4, 2.0), front=(0, -2.1, 2.1), crew=(1.7, -2.2, 2.2), one=(60, 0, 2.6)), manga=True)
