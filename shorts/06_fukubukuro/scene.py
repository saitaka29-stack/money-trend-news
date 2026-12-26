"""ドラゴンの宝物屋。去年の宝を福袋につめ、お客さんを呼び、となりの新しい宝も売れる"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../common"))
from chara import *

WOOD, WD2, WALL = mat("C98A4B", .6), mat("A5672F", .6), mat("FFE7C2", .85)
sky("FFD9A0", 40); box((90, 90, .4), (0, 0, -.2), mat("E9B872", .8), bevel=0)
box((11, .3, 8.4), (0, 8.2, 4.2), WALL, bevel=0)
for x in range(-5, 6): box((.05, 24, .02), (x, -3, .005), mat("D9A25C", .8), bevel=0)
RED, WH = mat("E5383B", .45, coat=.3), mat("FFFFFF", .45)
# のれんと「初売り」
box((8.6, .2, .16), (0, 7.7, 7.55), WD2)
for i, c in enumerate("初売り"): box((1.7, .08, 1.35), ((i - 1) * 1.8, 7.6, 6.75), RED, bevel=.03); text(c, 1.05, ((i - 1) * 1.8, 7.53, 6.75), WHITE)
for x in (-3.55, 3.55):                                    # ちょうちん
    ball(.55, (x, 7.1, 6.5), mat("FFB23E", .5, emit=.5), scale=(1, 1, 1.15)); cyl(.3, .12, (x, 7.1, 7.1), EYE); cyl(.3, .12, (x, 7.1, 5.9), EYE)
def kado():                                                # 門松
    cyl(.42, .7, (0, 0, .35), mat("C9A15A", .8)); cyl(.45, .12, (0, 0, .4), mat("8A5A2A", .8))
    for x, y, h in ((-.17, 0, 1.7), (.17, 0, 1.45), (0, -.14, 1.2)):
        cyl(.14, h, (x, y, .5 + h / 2), mat("6DBE5A", .4), v=18); cyl(.105, .03, (x, y, .5 + h), mat("E8F5C8", .5), v=18)
    for k in range(9): ball(.17, (.38 * math.cos(k * .7), .38 * math.sin(k * .7), .82 + .08 * (k % 2)), mat("2F8F4E", .7), seg=10)
    for x in (-.2, .25): ball(.09, (x, -.42, .85), RED, seg=12)
KM = merge(kado); [inst(KM, (x, 5.2, 0)) for x in (-4.1, 4.1)]

# 宝
def gem(c):
    def b():
        m = mat(c, .12, .1, .12, 1); bpy.ops.mesh.primitive_cone_add(vertices=8, radius1=.02, radius2=.34, depth=.36, location=(0, 0, .18)); fin(bpy.context.object, m)
        bpy.ops.mesh.primitive_cone_add(vertices=8, radius1=.34, radius2=.2, depth=.14, location=(0, 0, .43)); fin(bpy.context.object, m)
    me = merge(b); me.polygons.foreach_set("use_smooth", [False] * len(me.polygons)); return me
def crown():
    cyl(.33, .2, (0, 0, .1), GOLD)
    for k in range(6): a = k * math.pi / 3; bpy.ops.mesh.primitive_cone_add(radius1=.13, radius2=.02, depth=.32, location=(.27 * math.cos(a), .27 * math.sin(a), .33)); fin(bpy.context.object, GOLD); ball(.06, (.27 * math.cos(a), .27 * math.sin(a), .5), RED, seg=10)
def cup():
    cyl(.17, .08, (0, 0, .04), GOLD); cyl(.05, .25, (0, 0, .18), GOLD, bevel=0); ball(.25, (0, 0, .45), GOLD, None, (1, 1, .9)); cyl(.26, .06, (0, 0, .6), GOLD2)
    for q in (-1, 1): bpy.ops.mesh.primitive_torus_add(major_radius=.12, minor_radius=.03, location=(q * .27, 0, .46), rotation=(math.pi / 2, 0, 0)); fin(bpy.context.object, GOLD)
def vase(): ball(.27, (0, 0, .27), mat("3A86FF", .25, coat=1)); cyl(.12, .25, (0, 0, .55), mat("3A86FF", .25, coat=1)); cyl(.17, .06, (0, 0, .67), WH); cyl(.272, .07, (0, 0, .28), WH)
def bear():
    m = mat("C98A5A", .8); ball(.24, (0, 0, .24), m); ball(.21, (0, -.02, .57), m)
    for q in (-1, 1): ball(.08, (q * .15, 0, .74), m, seg=12); ball(.09, (q * .21, -.1, .3), m, seg=12); ball(.09, (q * .13, -.16, .08), m, seg=12); ball(.028, (q * .08, -.21, .6), EYE, seg=10)
    ball(.08, (0, -.2, .52), mat("F6DDB8", .7), seg=12)
CO = coin(.27)
TR = [gem("FF4F7B"), merge(crown), gem("35A7FF"), merge(cup), gem("3FCF6E"), merge(vase), merge(bear), gem("A56BFF")]
def egg(): ball(.34, (0, 0, .4), mat("FFF4DC", .3, coat=.6), None, (1, 1, 1.2)); [ball(.09, (.3 * math.cos(a), .3 * math.sin(a), z), mat("FF7FA5", .4), seg=12) for a, z in ((-1.2, .5), (-2.0, .3), (-1.7, .65), (-.7, .3))]
EGG = merge(egg)
def star(): prism([((.36 if k % 2 == 0 else .16) * math.sin(k * math.pi / 5), (.36 if k % 2 == 0 else .16) * math.cos(k * math.pi / 5)) for k in range(9, -1, -1)], .16, (0, 0, .36), mat("FFE14A", .25, emit=.5, coat=.6), bevel=.04)
STAR = merge(star)

# 奥の棚と去年の宝
for z in (1.0, 2.35, 3.7, 5.0): box((6.0, 1.0, .14), (-.0, 7.3, z), WOOD, bevel=.03)
for x in (-3.0, 0, 3.0): box((.16, 1.0, 5.1), (x, 7.3, 2.55), WD2, bevel=.03)
SL = [(-2.62 + i * .75, 7.05, z + .07) for z in (1.0, 2.35, 3.7) for i in range(8)]
SL += [(-2.3 + i * .92, 7.1, 5.07) for i in range(6)]
FLOOR = [(-3.2, 4.6, 0), (-2.5, 5.2, 0), (-1.9, 5.7, 0), (2.0, 5.7, 0), (2.7, 5.1, 0), (3.2, 4.5, 0), (-2.9, 5.0, .5), (2.6, 5.4, .55), (3.4, 5.5, 0), (-3.5, 5.7, 0)]
OLD = [inst(TR[(i * 3 + i // 8) % 8]) for i in range(len(SL + FLOOR))]; OP = SL + FLOOR

# 福袋
def bagm(front="福"):
    def b():
        w, h = 1.12, 2.0
        for q in (-1, 1): box((2 * w, .1, h), (0, q * .55, h / 2), RED, bevel=.04); box((.1, 1.1, h), (q * (w - .05), 0, h / 2), RED, bevel=.04)
        box((2 * w, 1.1, .1), (0, 0, .06), RED); box((2 * w - .2, 1.0, .05), (0, 0, h - .5), mat("7A1626", .8), bevel=0)
        box((2 * w + .04, .06, .16), (0, -.6, h - .14), GOLD); box((2 * w + .04, .06, .1), (0, -.6, .2), GOLD)
        for y in (-.62, .6): line([(.55 * math.cos(math.pi * k / 14), y, h - .1 + .5 * math.sin(math.pi * k / 14)) for k in range(15)], .055, WH) if y > 0 else None
        cyl(.5, .05, (0, -.62, 1.22), WH, None, .01, (math.pi / 2, 0, 0)); text(front, .74, (0, -.66, 1.22), RED)
        Face(None, 0, -.63, .56, 1.1).set(0)
    return merge(b)
BM = bagm(); BAG = inst(BM); SB = [inst(BM) for _ in range(5)]
DR = Dragon(body="35B58A", wing="FF8A3D", fire=False)
# 新しい宝の台（右）
box((2.0, 1.3, .95), (3.0, 2.3, .48), mat("FFFFFF", .4), bevel=.08); box((2.1, 1.4, .12), (3.0, 2.3, 1.0), mat("FF8FAB", .4, coat=.3), bevel=.04); text("新しい宝", .42, (3.0, 1.62, .55), RED)
NEWP = [(2.35, 2.05, 1.06), (3.0, 2.05, 1.06), (3.65, 2.05, 1.06), (2.35, 2.6, 1.06), (3.0, 2.6, 1.06), (3.65, 2.6, 1.06)]
NEW = [inst(EGG if i % 2 else STAR) for i in range(6)]
SPARK = [inst(STAR) for _ in range(10)]
HAP = [person(*c) for c in SHIRTS]; CU = [inst(HAP[i % 6]) for i in range(12)]
PAY = [inst(CO) for _ in range(12)]; SPC = [inst(EGG if i % 3 == 0 else STAR if i % 3 == 1 else TR[6]) for i in range(9)]
GOLDM = [inst(CO) for _ in range(8)]
# 広告の輪
RINGS = []
for k in range(4): bpy.ops.mesh.primitive_torus_add(major_radius=1, minor_radius=.045, major_segments=64); RINGS.append(fin(bpy.context.object, mat("FFE03A", .5, emit=.8)))
sun((.45, .9, -1.1), 1.9); area((-6, -7, 10), (0, 3, 1), 6, 900, (1, .93, .85)); area((0, 2, 9), (0, 7, 3), 4, 380, (1, .9, .75))

S1, S2, S3, S4, S5, S6 = S[1:]; BX, BY = 0, .2
C0 = ((0, .2, 1.75), (0, -9.8, 3.7)); SHELF = ((0, 6.0, 1.1), (0, -11.5, 6.0)); PACK = ((0, 3.6, 2.1), (0, -12.0, 8.0)); CROWD = ((.2, 1.8, 1.0), (.2, -14.6, 11.5)); NEXT = ((1.7, 1.6, 1.2), (1.2, -10.4, 6.6)); INSIDE = ((0, .3, 2.1), (0, -9.4, 6.4)); AD = ((0, 1.2, 1.0), (0, -14.0, 12.5))
HOMET = S6 + D[6] * .74; OUTT = S1 - .35; EMPTY = S2 + D[2] * .62
MOVES = [(S1 - .3, .9, SHELF), (S2 - .15, .9, PACK), (S3 - .1, .9, CROWD), (S4 - .1, .8, NEXT), (S5 - .1, .8, INSIDE), (S6 - .1, .9, AD), (HOMET, 1.0, C0)]
SEL = [S4 + D[4] * .3 + i * .36 for i in range(6)]
FALL = S1 + D[1] * .72
json.dump(dict(empty=EMPTY, home=HOMET, sel=SEL, fall=FALL, special=S5 + D[5] * .38), open(f"{W}/events.json", "w"))
CPOS = [(-2.9, -.7), (-1.9, -1.6), (-.65, -2.1), (.65, -2.1), (1.9, -1.6), (2.9, -.7), (-3.2, -2.3), (-1.4, -3.1), (0, -3.5), (1.4, -3.1), (3.2, -2.3), (2.4, -3.8)]
CIN = [S3 + .1 + i * .2 for i in range(12)]

def update(t):
    look(*cams(t, C0, MOVES))
    start = t < OUTT or t > HOMET + .2; per = 2 * math.pi * round(END / .7) / END
    # 袋
    wob = math.sin(t * per) if start else 0; sq = hop(t, S5 + D[5] * .5, .3, .1) + (.05 * abs(math.sin(t * 13)) if S2 + .3 < t < EMPTY + .3 else 0)
    fs = S2 - .3 < t < S2 + .1
    put(BAG, (BX, BY, hop(t, S3 + .1, .4, .3) + hop(t, S6 + .2, .4, .35) + hop(t, S6 + D[6] * .6, .4, .4)), (1 + sq, 1 + sq, 1 - sq), (0, .03 * wob, 0))
    for i, o in enumerate(SB):                             # となりに並ぶ福袋
        q = back(t, S3 - .5 + i * .1, .35) * (1 - ease(t, S5 - .3, .3)) if t < S5 + .1 else back(t, S6 - .05 + i * .08, .35) * (1 - ease(t, HOMET - .15, .3))
        px = ((-2.35, 1.0), (2.0 if t > S6 - .2 else 1.75, 4.0), (-3.2, 2.7), (-1.55, 2.9), (0, 3.2))[i]
        put(o, (px[0], px[1], hop(t, S3 + .5 + i * .3, .35, .2)), max(.001, q) * .62)
    # ドラゴン：袋の中 → 奥の棚の前 → 袋の横 → 袋の中
    inn = (BX, BY + .1, .86 + .16 * wob); shop = (0, 4.6, 1.35)
    pk = (0, 2.7, 1.3); keys = [(OUTT, inn), (OUTT + .85, shop), (S2 - .2, shop), (S2 + .4, pk), (S3 - .5, pk), (S3 + .1, (0, 3.9, 0)), (S6 - .1, (0, 2.0, 0)), (HOMET - .1, (0, 2.0, 0)), (HOMET + .75, inn)]
    if S3 + .1 < t < S6 - .6: p = (0, 1.95, 0)
    else: p = inn if start and not HOMET < t < HOMET + .9 else keyed(t, keys)
    if S3 - .5 <= t <= S3 + .1: p = mix((0, 2.7, 1.3), (0, 1.95, 0), ease(t, S3 - .5, .6))
    if S6 - .6 <= t < HOMET - .1: p = (0, 1.95, 0)
    if HOMET - .1 <= t: p = mix((0, 1.95, 0), inn, ease(t, HOMET - .1, .8))
    j = 1.9 * math.sin(math.pi * cl((t - OUTT) / .85)) + 1.5 * math.sin(math.pi * cl((t - HOMET + .1) / .8)); busy = S2 + .3 < t < EMPTY + .3
    sad = S1 + .5 < t < S2 - .1
    up = 1.15 * (1 - ease(t, HOMET - .1, .5)) if t > S3 - .5 else 0
    DR.pose(t, (p[0] + (.05 * math.sin(t * 34) if sad else 0), p[1], p[2] + j + .08 * math.sin(t * 4) * (OUTT + .8 < t < HOMET) + up * cl((t - S3 + .5) / .6) + (hop(t, S3 + 1, .4, .35) + hop(t, SEL[3], .4, .4) + hop(t, S6 + D[6] * .55, .4, .4))), 1.15,
        .35 * math.sin(t * 2.4) * (S3 < t < HOMET), .8 if OUTT < t < HOMET + .8 else .15, .75 if t < 1.6 or busy or S3 + .4 < t < S3 + 2.2 or S6 + D[6] * .5 < t < HOMET else 0, sad, wave=1 if busy or S3 + .2 < t < S4 or t > S6 and t < HOMET else (.5 if start else 0), nod=-.1 if start else 0)
    # 宝：袋からはみ出す（冒頭）／棚 → 袋
    for i, (o, q) in enumerate(zip(OLD, OP)):
        g = S2 + .25 + i * (EMPTY - S2 - .1) / len(OP); e = cl((t - g) / .6); r = (0, 0, .4 * math.sin(i))
        if start and i < 9:
            a = i * 2.4; xx = (-.9, -.62, .62, .9, -.95, .95, -.7, .7, .85)[i]; put(o, (xx * 1.0, BY - .33 + (i % 2) * .72 * (i > 3), 1.72 + .06 * math.sin(t * per + i) + .12 * (i % 3)), 1.15, (0, .25 * math.sin(i * 3), a)); continue
        if t > HOMET - .2: o.location = HIDE if i < 9 else q; o.scale = (max(.001, 1.12 * back(t, HOMET - .2 + i * .012, .3)),) * 3; o.rotation_euler = r; continue
        jig = .03 * math.sin(t * 25 + i) if S1 + .5 < t < S2 else 0; z = 0; x = q[0]; y = q[1]
        if i == 29:                                        # 棚の上から1つ落ちる
            f = cl((t - FALL) / .55); y -= 1.5 * f; x += .5 * f; z = -q[2] * f * f + hop(t, FALL + .55, .3, .4)
        if e <= 0: put(o, (x + jig, y, q[2] + z), 1.12, r)
        elif e < 1: put(o, arc((x, y, q[2] + z), (BX + .5 * math.sin(i * 2), BY, 1.5), e * e * (3 - 2 * e), 1.6), 1.12, (e * 6, e * 5, 0))
        else: o.location = HIDE
    top = S2 + 1.2 < t < HOMET - .3                         # 袋の口からのぞく金貨と宝
    for i, o in enumerate(GOLDM): put(o, (BX - .87 + i * .25, BY - .3 + .5 * (i % 2), 1.86 + .1 * (i % 3) + .8 * hop(t, S6 + D[6] * .6 + i * .04, .5, .5)) if top else HIDE, 1.05, (0, i, i * 2))
    # お客さん
    for i, o in enumerate(CU):
        x, y = CPOS[i]; a = CIN[i]; e = ease(t, a, 1.1); far = (x * 1.7, y - 9)
        if t > S6: a = S6 + D[6] * .42 + i * .07
        if t < S5 + .5: q = mix(far, (x, y), e)
        else: e2 = ease(t, S6 + .15 + i * .09, 1.1); q = mix(far, (x, y), e2) if t < HOMET else mix((x, y), (x * 2.3, y - 9), ease(t, HOMET - .1, .8))
        if S5 + .5 <= t < S6: o.location = HIDE; continue
        if t < S3 or t > HOMET + .8: o.location = HIDE; continue
        nx = 0
        if S4 - .1 < t < S5 + .5 and i in (3, 4, 5, 9, 10): d = ease(t, S4 + .1, .7); tgt = {3: (1.35, -.1), 4: (2.3, .4), 5: (3.3, .4), 9: (1.9, -1.0), 10: (3.0, -1.0)}[i]; q = mix(q, tgt, d); nx = d
        if S4 - .1 < t < S5 + .5 and i in (2, 7, 8, 11): q = mix(q, {2: (-2.2, .5), 7: (-3.0, .4), 8: (-2.3, -.9), 11: (4.4, -.8)}[i], ease(t, S4 - .1, .6))
        if t < S6: q = (q[0] + (5.5 if q[0] > 0 else -5.5) * ease(t, S5 - .15, .6), q[1])
        mv = 0 < e < 1 if t < S4 else 0
        o.location = (q[0], q[1], abs(math.sin(t * 13 + i)) * (.18 if mv or t > S6 else .05)); o.scale = (1.0,) * 3
        o.rotation_euler = (0, 0, .3 * math.sin(t * 1.5 + i * 2) + math.pi * .0)
    # 新しい宝が売れる
    for i, (o, q) in enumerate(zip(NEW, NEWP)):
        e = cl((t - SEL[i]) / .6); w = CPOS and [(2.3, .4), (3.3, .4), (3.0, -1.0), (1.9, -1.0), (1.35, -.1), (3.3, .4)][i]
        if t > S5 + .5: e = 0
        put(o, arc(q, (w[0] + .3 + 5.5 * ease(t, S5 - .15, .6), w[1] - .3, .75), e * e * (3 - 2 * e), 1.2), (1 + .06 * math.sin(t * 6 + i)) * (1.1 - .3 * e) * (back(t, S5 + .5, .3) if t > S5 + .5 else 1) + .001, (0, 0, .4 * math.sin(t * 3 + i)))
    for i, o in enumerate(PAY):
        a = SEL[i % 6] + .25 + .12 * (i // 6); e = (t - a) / .65; w = [(2.3, .4), (3.3, .4), (3.0, -1.0), (1.9, -1.0), (1.35, -.1), (3.3, .4)][i % 6]
        put(o, arc((w[0], w[1], 1.3), (0, 1.9, 2.0), cl(e), 1.4) if 0 < e < 1 else HIDE, 1.15, (0, 0, t * 9))
    for i, o in enumerate(SPARK): v = (t * .8 + i / 10) % 1; put(o, (2.1 + (i * .61) % 1.9, 1.7, 1.2 + 1.5 * v) if S4 < t < S5 else HIDE, .35 * math.sin(math.pi * v) + .001, (0, t * 3 + i, 0))
    # 福袋のために用意した品
    for i, o in enumerate(SPC):
        a = S5 + D[5] * .34 + i * .2; e = (t - a) / .65; x = (-1, 0, 1)[i % 3] * .7
        put(o, (x, BY - .05, 5.6 - 4.1 * cl(e) ** 2) if 0 < e < 1 else HIDE, 1.35, (0, 0, t * 3 + i))
    for k, o in enumerate(RINGS): v = ((t - S6) * .75 + k / 4) % 1; put(o, (0, BY, .12) if S6 + .1 < t < HOMET else HIDE, (1.5 + 3.3 * v, 1.5 + 3.3 * v, 1 - .9 * v))

run(update, dict(bag=(0, 0, 3.0), new=(3.0, 2.3, 2.4), shelf=(0, 7, 5.9), drag=(0, 1.9, 3.8)))
