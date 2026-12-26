"""置き薬。薬売りが箱を置いて走り去り、季節がめぐり、使った分だけお金をもらう。最後は日本中の家に箱が光る"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../common"))
from kit import *

SH, WOOD, DARK, NAVY = mat("FFFFFF", .4, coat=.2), mat("C98A4B", .55), mat("8A5A33", .6), mat("22304F", .5)
RED, GOLD, CREAM = mat("E5383B", .4, coat=.4), mat("FFC21A", .35, .3), mat("FFF1D6", .7)
SKY, GRASS = own("8ED8F5", .9, emit=.5), own("8FD16A", .9)
SEASON = [("9BD8F5", "8FD16A", "FF9CC2"), ("5CC8F7", "4FB85A", "2F9E4F"), ("FFD9A0", "D9B45A", "F2762E"), ("CFE3F2", "F3F7FB", "FFFFFF")]      # 春夏秋冬：空・草・木の葉
box((160, .2, 90), (0, 46, 10), SKY, bevel=0); box((160, 100, .3), (0, 20, -.17), GRASS, bevel=0)
box((160, 2.3, .06), (0, -2.0, .0), mat("F0D9A8", .9), bevel=0)                                                                     # 道
for x, h, w in ((-9, 9, 9), (3, 11.5, 11), (14, 8, 9)):                                                                              # 立山のような山なみ
    prism([(-w, 0), (w, 0), (w * .4, h * .55), (0, h), (-w * .45, h * .5)], 1.5, (x, 40 + abs(x) * .22, -.5), mat("6E93C9", .9), None, .2); prism([(-w * .29, h * .68), (w * .27, h * .7), (0, h * 1.02)], 1.8, (x, 40 + abs(x) * .22, -.5), SH, None, .1)

for i in range(9): ball(5.5, (-28 + i * 7, 37.5, -.5), GRASS, None, (1, .5, .42))

# 主役の家（手前の壁がない）
WALL, TAT = mat("FFE9C7", .8), mat("CBD98A", .8)
box((6.6, 4.4, .35), (0, 2.2, .17), DARK, bevel=.05); box((6.3, 4.2, .08), (0, 2.2, .38), TAT, bevel=.02)
for x in (-2.1, 0, 2.1): box((.05, 4.2, .02), (x, 2.2, .43), mat("7F9148", .7), bevel=0)
box((6.6, .2, 4.4), (0, 4.4, 2.4), WALL)
for x in (-3.25, 3.25): box((.2, 4.4, 4.4), (x, 2.2, 2.4), WALL); box((.3, .3, 4.5), (x, .05, 2.4), DARK)
ROOF = mat("3F6FB5", .45, coat=.3)
box((6.8, .3, .35), (0, .05, 4.65), DARK)
r_ = prism([(-4.2, 0), (4.2, 0), (2.4, 1.9), (-2.4, 1.9)], 5.6, (0, 2.0, 4.8), ROOF, None, .15); box((5.0, .5, .3), (0, 2.0, 6.8), ROOF, bevel=.1)
for i in range(9): line([(-3.6 + i * .9, -.85, 4.95), (-2.1 + i * .525, -.85, 6.6)], .05, mat("2F5795", .5))
# 窓（季節が見える）
WX = -.1; box((1.9, .12, 1.7), (WX, 4.28, 2.75), DARK); WIN = own("9BD8F5", .4, emit=.6); box((1.65, .12, 1.45), (WX, 4.22, 2.75), WIN, bevel=.02)
LEAF = own("FF9CC2", .7); ball(.48, (WX + .2, 4.12, 2.75), LEAF, None, (1, .25, .8)); box((.12, .06, .7), (WX + .2, 4.13, 2.3), DARK); box((1.7, .08, .06), (WX, 4.08, 2.75), DARK); box((.06, .08, 1.5), (WX, 4.08, 2.75), DARK)
FLAKE = [ball(.09, HIDE, LEAF, None, (1, .4, 1), 10) for _ in range(34)]
# 外の木
for x, y, k in ((-5.0, 3.0, 1.25), (5.3, 3.6, 1.35), (-7.6, 7, 1.5), (8.2, 8, 1.6)):
    cyl(.22 * k, 1.8 * k, (x, y, .9 * k), DARK); [ball(q * k, (x + a * k, y, b * k), LEAF) for a, b, q in ((0, 2.7, 1.0), (-.65, 2.2, .75), (.65, 2.25, .75))]
# 棚（箱の定位置）
box((2.0, 1.1, .7), (1.85, 2.3, .77), WOOD, bevel=.08); [box((.85, .05, .5), (1.85 + q * .46, 1.74, .77), DARK, bevel=.04) for q in (-1, 1)]

# 薬箱くん：前に顔、上のふたが開く
def kbox(k=1):
    r = empty(); box((1.5, 1.0, 1.15), (0, 0, .58), RED, r, .1); box((1.52, 1.02, .1), (0, 0, .22), GOLD, r, .03)
    text("くすり", .3, (0, -.52, .92), WHITE, r); hinge = empty((0, .48, 1.16), r); box((1.58, 1.06, .2), (0, -.48, .06), mat("B4232A", .4, coat=.4), hinge, .07); box((.26, .1, .2), (0, -1.02, .0), GOLD, hinge, .03)
    r.scale = (k,) * 3; return r, Face(r, 0, -.52, .55, 1.35), hinge
BOX, BF, LID = kbox()
MED = []
for i, (c, n) in enumerate((("3A86FF", "腹"), ("2EC4B6", "熱"), ("FF9F1C", "傷"), ("8338EC", "頭"))):
    r = empty(); box((.42, .16, .56), (0, 0, 0), SH, r, .05); box((.44, .175, .3), (0, 0, -.03), mat(c, .4), r, .03); box((.2, .02, .06), (0, -.095, -.03), WHITE, r, .01); box((.06, .02, .2), (0, -.095, -.03), WHITE, r, .01); MED.append(r)

# 薬売り（笠と背負い箱）と、家の人
MAN = person("2F7BF6", "2B2B2B", 1.0); bpy.ops.mesh.primitive_cone_add(radius1=.74, radius2=.06, depth=.5, location=(0, .02, 2.02), vertices=40); fin(bpy.context.object, mat("E3B866", .7), MAN[1], .03)
box((.95, .6, 1.2), (0, .72, .95), mat("7A4B8C", .6), MAN[1], .1); box((.97, .62, .12), (0, .72, 1.1), SH, MAN[1], .02); text("くすり", .21, (0, -.445, .72), WHITE, MAN[1])
KID = person("FF9F1C", "6A3B22", .95); COIN = [coin(.26) for _ in range(4)]; HEART = []
for i in range(5):
    e = empty(); m = mat("FF4D7D", .4, emit=.4); [ball(.13, (q * .09, 0, .06), m, e, (1, .6, 1), 14) for q in (-1, 1)]; prism([(-.2, .02), (.2, .02), (0, -.22)], .13, (0, 0, 0), m, e, .03); HEART.append(e)

# 村：遠くまで並ぶ家と、光る薬箱
VIL = []
ROOFS = [mat(c, .5) for c in ("3F6FB5", "C8553D", "4B9B8E", "8A6FB0", "D98E32")]
vs = [(x * 5.2 + (j % 2) * 2.6, 10 + j * 5.0) for j in range(5) for x in range(-3, 4)] + [(-8.6, 1.6), (8.8, 1.6), (-10.5, -7), (10.5, -7)]
for i, (x, y) in enumerate(vs):
    r = empty((x, y, 0)); box((2.7, 2.2, 1.8), (0, 0, .9), WALL, r, .06); prism([(-1.8, 0), (1.8, 0), (.9, 1.1), (-.9, 1.1)], 2.8, (0, 0, 1.75), ROOFS[(i * 3 + i // 7) % 5], r, .1); box((1.5, .1, 1.2), (0, -1.1, .8), DARK, r, .03)
    b = empty((0, -1.6, .02), r); box((1.0, .75, .85), (0, 0, .43), mat("E5383B", .4, emit=.45), b, .08); box((1.05, .8, .16), (0, 0, .9), mat("B4232A", .4, emit=.3), b, .05); box((.7, .04, .3), (0, -.39, .5), mat("FFE03A", .4, emit=.9), b, .02)
    VIL.append((r, b, math.hypot(x, y - 2)))

area((-6, -9, 13), (0, 2, 2), 6, 1700, (1, .95, .86)); area((7, -8, 7), (0, 2, 2), 5, 620, (.88, .94, 1)); area((0, -1.2, 4.3), (0, 3.5, 1), 2.2, 170, (1, .9, .75))
sl = bpy.data.lights.new("sun", "SUN"); sl.energy = 1.0; sl.angle = .2; so = bpy.data.objects.new("sun", sl); sc.collection.objects.link(so); so.rotation_euler = (.75, .35, 0)

f3 = lambda i, k: S[i] + D[i] * k
C0 = ((-.15, 0, 1.8), (-.15, -11.9, 3.3)); CLOSE = ((0, -1.4, 1.35), (0, -7.4, 2.4)); ROOM = ((0, 2, 2.1), (0, -11.0, 3.7)); SEAS = ((0.1, 2.6, 1.95), (0, -8.9, 3.0)); PAIR = ((0, .5, 1.95), (0, -10.4, 3.4)); BIG = ((0, 13, 0), (0, -23, 26))
RUN = f3(0, .38); PUT = f3(2, .28); SEA0 = S[3] - .2; SEA1 = f3(3, .37); POPM = [SEA0 + .25 + i * .3 for i in range(3)]; BACKM = f3(3, .30); PAY = f3(3, .69); JOY = f3(4, .1); BYE = f3(4, .56); A1 = f3(5, .46); A2 = f3(5, .78); LIGHT = f3(6, .0) - .1; HOME = f3(6, .80)
MOVES = [(S[1] - .25, .6, CLOSE), (S[2] - .2, .7, ROOM), (S[3] - .3, .6, SEAS), (BACKM - .1, .7, PAIR), (S[5] - .1, .6, ROOM), (LIGHT, 1.5, BIG), (HOME, 1.35, C0)]
json.dump(dict(run=RUN, put=PUT, sea=[SEA0, SEA1], popm=POPM, back=BACKM, pay=PAY, joy=JOY, bye=BYE, a1=A1, a2=A2, light=LIGHT, home=HOME), open(f"{W}/events.json", "w"))
ROADP, SHELF = (0, -1.75, .03), (1.85, 2.2, 1.12)

def update(t):
    look(*cams(t, C0, MOVES))
    # 季節（春→夏→秋→冬→春）
    u = cl((t - SEA0) / (SEA1 - SEA0 + .5)) * 4; i = int(u) % 4; k = cl((u % 1 - .55) / .45) if u < 4 else 0; a, b = SEASON[i], SEASON[(i + 1) % 4]
    for m, n in ((SKY, 0), (GRASS, 1), (LEAF, 2), (WIN, 0)): tint(m, a[n], b[n], k)
    rnd = random.Random(5)
    for o in FLAKE:
        x, y, v, ph = rnd.uniform(-5.5, 5.5), rnd.uniform(-1.6, -.3), rnd.uniform(2.2, 3.4), rnd.random() * 6; on = 0 < u < 4 and t > SEA0
        o.location = (x + .35 * math.sin(t * 3 + ph), y, 6 - (t * v + ph) % 6) if on else HIDE; o.rotation_euler = (t * 3 + ph, 0, t * 2)
    # 薬箱
    place = ease(t, PUT, .55); back_ = ease(t, HOME + .25, .7); p = mix(ROADP, SHELF, place - back_); z = p[2] + 1.6 * math.sin(math.pi * cl(place)) * (place < 1) + 1.4 * math.sin(math.pi * back_)
    lid = (ease(t, S[1], .3) - ease(t, S[2] - .3, .25)) + (ease(t, SEA0 + .05, .25) - ease(t, f3(4, .3), .3)) + (ease(t, S[5] + .1, .3) - ease(t, LIGHT, .3)); LID.rotation_euler = (-1.75 * cl(lid), 0, 0)
    lonely = RUN + .5 < t < S[1] - .1
    BOX.location = (p[0], p[1], z + hop(t, .1, .35, .22) + hop(t, S[1] + .02, .4, .3) + hop(t, PUT + .6, .3, .15) + sum(hop(t, q - .08, .25, .1) for q in POPM) + hop(t, f3(6, .2), .4, .2) + hop(t, S[2] - .02, .3, .2))
    sq = hop(t, .45, .2, .12) + hop(t, S[1] + .42, .2, .12) + hop(t, PUT + .55, .2, .1); BOX.scale = (1.12 + sq, 1.12 + sq, 1.12 - sq); BOX.rotation_euler = (0, .05 * math.sin(t * 5), .3 * math.sin((t - RUN) * 2.5) * lonely); BF.set(t, lonely, 1)
    # 薬：箱から飛び出して、家の人のもとへ
    kx = (-1.65, 1.55, .42)
    for i, r in enumerate(MED):
        r.location = HIDE; r.rotation_euler = (0, .2 * math.sin(t * 4 + i), 0); r.scale = (1.15,) * 3; top = Vector((p[0] - .48 + i * .32, p[1] - i * .05, z + 1.15)); ts = (-.48 + i * .32)
        show = cl(lid) if (S[1] - .1 < t < S[2]) else 0
        used = i < 3
        if show > .05: r.location = top + Vector((0, 0, .75 * show + .05 * math.sin(t * 6 + i)))
        elif SEA0 < t < S[4] + 1.2 or S[5] + .1 < t < LIGHT + .3:
            base = top + Vector((0, 0, .3)); r.location = base
            if t < S[5]:
                if used and t > POPM[i]:
                    e = ease(t, POPM[i], .5); r.location = base.lerp(Vector((kx[0] + .1, kx[1] - .5, 1.5)), e) + Vector((0, 0, 1.1 * math.sin(math.pi * e))); r.scale = (1.15 * (1 - .9 * cl(e * 3 - 2)),) * 3
                    if e >= 1: r.location = HIDE
                    if t > PAY + .35 + i * .12: e = back(t, PAY + .35 + i * .12, .35); r.location = base + Vector((0, -.0, .9 * (1 - e))); r.scale = (1.15 * max(.01, e),) * 3      # 補充
            elif i == 1: e = ease(t, A1, .5); r.location = base.lerp(Vector((kx[0] + .75, kx[1] - .35, 1.6)), e) + Vector((0, 0, 1.2 * math.sin(math.pi * e)))
    # 家の人：おなかが痛い → 薬で元気
    sick = SEA0 - .1 < t < SEA0 + .5 or any(q - .02 < t + .12 < q + .3 for q in POPM[1:]) or S[5] < t < A1 + .4
    KID[0].location = (kx[0], kx[1], kx[2] + sum(hop(t, q + .42, .25, .28) for q in POPM) + hop(t, JOY, .35, .4) + hop(t, JOY + .4, .35, .3) + hop(t, A1 + .55, .35, .4)); KID[1].rotation_euler = (.28 if sick else 0, .1 * math.sin(t * 30) if sick else .05 * math.sin(t * 4), 0)
    KID[2].set(t, sick, 3); KID[0].rotation_euler = (0, 0, .35)
    # 薬売り
    KEY = [(RUN, (-1.45, -1.7, .03)), (RUN + .75, (7.5, -1.7, .03))]; KEY2 = [(S[2] - .25, (-6, -1.6, .03)), (S[2] + .5, (-1.4, -1.3, .03)), (PUT + .6, (-1.3, -1.3, .03)), (PUT + 1.45, (7, -1.6, .03))]
    KEY3 = [(BACKM, (7.5, -1.4, .03)), (BACKM + .7, (.25, -.95, .03)), (BYE + .7, (.25, -.95, .03)), (BYE + 1.7, (7.5, -1.4, .03))]; KEY4 = [(A2 - .55, (7.5, -1.4, .03)), (A2 + .05, (.25, -.95, .03)), (LIGHT + .5, (.25, -.95, .03))]; KEY5 = [(HOME + .2, (-14, -1.7, .03)), (HOME + 1.0, (-1.45, -1.7, .03))]
    K = KEY if t < S[1] + .5 else KEY2 if t < S[3] - .2 else KEY3 if t < BYE + 1.8 else KEY4 if t < LIGHT + .6 else KEY5
    q, n = keyed(t, K), keyed(t + .06, K); v = (n[0] - q[0]) / .06; m = cl(abs(v) / 2); MAN[0].location = q; walk(MAN, t * 1.5, m); MAN[1].rotation_euler.z = cl(v / 4) * 1.25 - cl(-v / 4) * 1.25 + (0 if m > .1 else {id(KEY): .35, id(KEY2): .9, id(KEY3): -.35, id(KEY4): -.35, id(KEY5): .35}[id(K)])
    MAN[1].location.z += hop(t, .5, .35, .2) + hop(t, PAY + .7, .35, .3) + hop(t, A2 + .6, .35, .3); MAN[2].set(t, ph=2)
    # コイン：家の人 → 薬売り
    for i, e in enumerate(COIN):
        e.location = HIDE; e.rotation_euler = (0, 0, t * 8 + i)
        for a, n_ in ((PAY, 3), (A2, 4)):
            w = cl((t - a - i * .13) / .5)
            if i < n_ and 0 < w < 1: e.location = Vector((kx[0] + .3, kx[1] - .6, 1.5)).lerp(Vector((.25, -1.5, 1.4)), w) + Vector((0, 0, 1.2 * math.sin(math.pi * w)))
    for i, e in enumerate(HEART):
        w = (t - JOY - i * .28) / 1.3; x = (kx[0], .55)[i % 2] + .25 * math.sin(i * 2 + t * 3); e.location = (x, -1.0 if i % 2 else 1.0, 2.5 + 1.3 * w) if 0 < w < 1 else HIDE; e.scale = (1.3 * math.sin(math.pi * cl(w)) + .01,) * 3
    # 村の箱が次々に光る
    for i, (r, b, d) in enumerate(VIL):
        u = back(t, LIGHT + .7 + d * .045, .35) - ease(t, HOME + .5, .3); b.scale = (max(.001, 1.25 * u),) * 3; b.location.z = .02 + hop(t, f3(6, .52) + d * .02, .35, .5)
        r.location.z = 0

run(update, dict(box=(0, -2, 1.9), shelf=(1.85, 2, 3.0), kid=(-1.65, 1.3, 2.9), man=(.25, -1.0, 2.7), belly=(-1.25, 1.0, 1.2)))
