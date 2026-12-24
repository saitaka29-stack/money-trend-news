"""感謝のCM風。おじぎするゲーム機→100人のうち光るのは1人だけ→その1人のコインで街に明かり→対戦相手とにぎわい→フリーミアムのピラミッド"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../common"))
from kit import *
X1, X2, X3, X4 = 26.0, 52.0, 78.0, 104.0                  # 100人・夜の街・対戦・ピラミッド
W_, PUR, DPU, GOLD, RIM = mat("FFFFFF", .4, coat=.2), mat("8B5CF6", .35, coat=.5), mat("4C2A9E", .5), mat("FFC629", .25, .35, .12), mat("E89B0C", .3, .4)
RED, TEAL, BLUE, PNK, GRN, GREY, NAVY = mat("FF4B55", .4, coat=.3), mat("16C2B0", .4, coat=.3), mat("3A86FF", .4, coat=.3), mat("FF7FB0", .4, coat=.3), mat("45CC6B", .4, coat=.3), mat("AEB4C8", .6), mat("1D2547", .6)

def solid(o):
    """ベベルなどを焼き込んだメッシュを返す"""
    bpy.context.view_layer.update(); return bpy.data.meshes.new_from_object(o.evaluated_get(bpy.context.evaluated_depsgraph_get()))
def merge(parts):
    """(メッシュ, 位置, 倍率, 素材) を1つのメッシュにまとめる。大人数でも軽い"""
    bm = bmesh.new(); ms = []
    for i, (me, p, k, m) in enumerate(parts):
        n = len(bm.verts); f0 = len(bm.faces); bm.from_mesh(me); bm.verts.ensure_lookup_table(); bm.faces.ensure_lookup_table()
        for v in bm.verts[n:]: v.co = Vector((v.co.x * k[0] + p[0], v.co.y * k[1] + p[1], v.co.z * k[2] + p[2]))
        for f in bm.faces[f0:]: f.material_index = i; f.smooth = True
        ms.append(m)
    me = bpy.data.meshes.new("mini"); bm.to_mesh(me); bm.free(); [me.materials.append(m) for m in ms]; return me
SPH = ball(1, HIDE, W_, seg=20).data; SPS = ball(1, HIDE, W_, seg=10).data; TOR = cyl(1, 1, HIDE, W_, None, 0, v=6).data
def mini(c, sad=False, crown=False):
    q = [(SPH, (0, 0, .42), (.36, .32, .42), c), (SPH, (0, 0, .98), (.4, .37, .38), c)]
    for s in (-1, 1): q += [(SPS, (s * .14, -.35, 1.0), (.055, .04, .085), EYE), (SPS, (s * .25, -.31, .9), (.06, .03, .035), PINK), (SPS, (s * .38, -.06, .5), (.1, .1, .17), c)]
    for x in (-.06, -.03, 0, .03, .06): q.append((SPS, (x, -.355, .87 + (7 if not sad else -7) * x * x), (.022, .03, .016), EYE))
    if crown: q += [(TOR, (0, 0, 1.36), (.24, .24, .12), GOLD)] + [(SPS, (.2 * math.cos(i * 1.257 - math.pi / 2), .2 * math.sin(i * 1.257 - math.pi / 2), 1.48), (.07, .07, .11), GOLD) for i in range(5)]
    return merge(q)
COL = [RED, TEAL, BLUE, PNK, GRN]; MM = [mini(c) for c in COL]; MG, MK = mini(GREY, True), mini(GOLD, crown=True)
def ob(me): o = bpy.data.objects.new("m", me); sc.collection.objects.link(o); o.location = HIDE; return o
def coin(r_=.3):
    o = empty(); cyl(r_, .1, (0, 0, .05), GOLD, o, .02, v=24); cyl(r_ * .7, .02, (0, 0, .105), RIM, o, 0, v=24); o.location = HIDE; return o
def console(k=1):
    """架空の携帯ゲーム機のキャラ"""
    r = empty(); hip = empty((0, 0, .5), r); b = empty((0, 0, -.5), hip)
    box((2.3, .6, 3.3), (0, 0, 2.2), PUR, b, .22); box((1.95, .1, 1.6), (0, -.3, 2.85), DPU, b, .1); box((1.75, .06, 1.4), (0, -.36, 2.85), mat("BDF5E4", .3, emit=.35), b, .06)
    f = Face(b, 0, -.4, 2.95, 1.7)
    cyl(.36, .1, (-.6, -.31, 1.45), DPU, b, .03, (math.pi / 2, 0, 0)); ball(.22, (-.6, -.42, 1.45), W_, b); cyl(.04, .5, (0, 0, 4.05), DPU, b); ball(.2, (0, 0, 4.4), GOLD, b)
    for x, z, c in ((.42, 1.3, RED), (.8, 1.6, GOLD)): cyl(.17, .16, (x, -.33, z), c, b, .04, (math.pi / 2, 0, 0))
    a = []
    for q in (-1, 1):
        cyl(.17, .6, (q * .5, 0, .35), DPU, r, .05); ball(.27, (q * .5, -.12, .12), W_, r, (1, 1.35, .6))
        e = empty((q * 1.15, -.05, 2.0), b); ball(.18, (q * .14, 0, -.28), PUR, e, (1, 1, 1.9)); ball(.21, (q * .2, 0, -.66), W_, e); a.append(e)
    r.scale = (k,) * 3; return r, hip, f, a

box((240, 70, .4), (60, 12, -.2), mat("CDB8FF", .8), bevel=0)
# ---------- ごあいさつの舞台 ----------
box((22, .2, 18), (0, 7, 9), mat("FFC4DE", .9), bevel=0); box((3.2, 14, .06), (0, 0, .04), RED, bevel=0)
SUN = empty((0, 6.6, 4.6)); [box((.9, .05, 15), (0, 0, 0), mat("FFDCEB", .9), SUN, 0) for _ in range(6)]
for i, o in enumerate(SUN.children): o.rotation_euler = (0, i * math.pi / 6, 0); o.location.y = -i * .06      # 同じ面に重ねると黒く抜ける
CO, HIP, CFc, CA = console(1.0)
GU = [ob(MM[i % 5]) for i in range(16)]
HEART = [ball(.16, HIDE, mat("FF4B8D", .4, emit=.3), seg=12) for _ in range(12)]
# ---------- 100人 ----------
box((26, .2, 18), (X1, 14, 9), mat("8FD8FF", .9), bevel=0); box((26, 26, .1), (X1, 2, 0), mat("B7ECFF", .9), bevel=0)
HUN = []; ONE_ = 34
for i in range(100): HUN.append((ob(MM[(i * 7 + i // 10) % 5]), ob(MG), (X1 + (i % 10 - 4.5) * .66, -2.2 + (i // 10) * .98, 0)))
KING = ob(MK)
# ---------- 夜の街 ----------
box((26, .2, 18), (X2, 9, 9), mat("232A5E", .9), bevel=0); box((26, 20, .1), (X2, 1, 0), mat("3A3F7D", .9), bevel=0)
BLD = []; WIN0, WIN1 = mat("2C315F", .6), mat("FFE27A", .4, emit=2.2)
for i, (x, y, w, h, c) in enumerate(((-2.5, 2.2, 1.4, 2.7, RED), (-1.0, 3.4, 1.5, 4.3, BLUE), (.7, 3.2, 1.7, 5.2, PUR), (2.4, 2.4, 1.4, 3.3, TEAL), (-3.6, 3.8, 1.3, 4.6, TEAL), (3.7, 4.0, 1.4, 4.7, PNK))):
    box((w, 1.2, h), (X2 + x, y, h / 2), c, bevel=.1); on, off = [], []
    for j in range(int(h / .75) - 1):
        for q in (-1, 1): p = (X2 + x + q * w * .22, y - .62, .8 + j * .75); on.append(box((w * .24, .06, .4), p, WIN1, bevel=0)); off.append(box((w * .24, .05, .4), p, WIN0, bevel=0))
    BLD.append((on, off, (X2 + x, y, h)))
WHEEL = empty((X2 - .2, 5.2, 6.4)); [ball(.2, (1.7 * math.cos(i * math.pi / 5), 0, 1.7 * math.sin(i * math.pi / 5)), GOLD if i % 2 else PNK, WHEEL, seg=14) for i in range(10)]; line([(1.7 * math.cos(i * math.pi / 16), 0, 1.7 * math.sin(i * math.pi / 16)) for i in range(33)], .06, W_, WHEEL)
for i in range(5): line([(0, 0, 0), (1.7 * math.cos(i * 1.257), 0, 1.7 * math.sin(i * 1.257))], .03, W_, WHEEL)
CNS = [coin(.27) for _ in range(18)]; PAYER = ob(MK)
# ---------- 対戦 ----------
box((26, .2, 18), (X3, 9, 9), mat("FFB26B", .9), bevel=0); box((26, 20, .1), (X3, 1, 0), mat("FFD9A0", .9), bevel=0)
box((5.4, 3.0, .6), (X3, .3, .3), W_, bevel=.1); box((5.5, 3.1, .14), (X3, .3, .62), RED, bevel=.05)
for q in (-1, 1): box((.12, .12, 1.4), (X3 + q * 2.6, 1.7, 1.3), BLUE, bevel=.03)
for z in (1.3, 1.8): box((5.2, .06, .06), (X3, 1.7, z), GOLD, bevel=0)
P1, P2 = ob(MM[2]), ob(MM[0]); P1S = ob(MG); FANS = [ob(MM[(i * 3) % 5]) for i in range(24)]
for o in (P1, P2, P1S): o.scale = (1.5,) * 3
SPK = [ball(.1, HIDE, mat("FFF08A", .4, emit=2), seg=8) for _ in range(10)]
# ---------- ピラミッド ----------
box((26, .2, 18), (X4, 9, 9), mat("A9F0DD", .9), bevel=0)
TIER = [(5.9, .9, TEAL), (4.3, .9, BLUE), (1.9, .9, GOLD)]; z0 = 0; TZ = []
for w, h, c in TIER: box((w, 2.0, h), (X4, .8, z0 + h / 2), c, bevel=.12); z0 += h; TZ.append(z0)
PY = [(ob(MM[(i * 2) % 5]), (X4 - 2.55 + i * .73, -.75, 0)) for i in range(8)] + [(ob(MM[(i * 3) % 5]), (X4 + q * (1.75 + .0 * i), .2, TZ[1 - 1])) for i, q in enumerate((-1, 1))] + [(ob(MM[(i * 3 + 1) % 5]), (X4 + q * 2.5, .3, TZ[0])) for i, q in enumerate((-1, 1))] + [(ob(MM[(i + 2) % 5]), (X4 + q * 1.5, .3, TZ[1])) for i, q in enumerate((-1, 1))]
TOP = ob(MK); TOP.scale = (1.25,) * 3
area((-4, -10, 12), (0, 0, 3), 5, 1100, (1, .96, .9)); area((6, -11, 6), (0, 0, 3), 5, 620, (.95, .95, 1)); area((0, 2, 14), (0, 0, 3), 5, 320, (1, .95, .9))
RIG = empty(); LT = [o for o in sc.collection.objects if o.type == "LIGHT"]; LP = [o.data.energy for o in LT]
for o in LT: o.parent = RIG
s0, d0, s1, d1, s2, d2, s3, d3, s4, d4, s5, d5, s6, d6 = [v for p in zip(S, D) for v in p]
CUT = [s1 - .2, s2 - .18, s3 - .18, s4 - .18, s5 - .18, s6 - .18]
BOW = s0 + d0 * .3; LIT = s1 + d1 * .55; PAY = s2 + d2 * .2; NO = s3 + d3 * .74; VS = s4 + .1; CR = s4 + d4 * .27; KNG = s5 + d5 * .3; THX = s6 + d6 * .5
json.dump(dict(cut=CUT, bow=BOW, lit=LIT, pay=PAY, no=NO, vs=VS, crowd=CR, king=KNG, thx=THX), open(f"{W}/events.json", "w"))
def put(o, on, p): o.location = p if on else HIDE
def update(t):
    n = sum(t >= c for c in CUT); u = t - ([0] + CUT)[n]; X = [0, X1, X2, X1, X3, X4, 0][n]; e = ease(t, END - .6, .6)
    if n == 0: tg, ps = (0, 0, 2.5), (0, -11.4 - .15 * u, 3.0)
    elif n == 1: q = ease(t, LIT - .2, 1.2); tg, ps = (X1, 1.0, .9), (X1, -13.2 + .5 * q, 8.6 - .3 * q)
    elif n == 2: tg, ps = (X2, 0, 2.2), (X2, -14.6 + .2 * u, 3.2)
    elif n == 3: q = ease(t, NO - .1, .25); tg, ps = (X1, 1.0 - 1.2 * q, .9 + 1.0 * q), (X1, -12.7 - .7 * q, 8.3 - 3.4 * q)
    elif n == 4: q = ease(t, CR - .1, .5); tg, ps = (X3, 0, 1.8 + .1 * q), (X3, -11.6 - 2.0 * q, 3.4 + .9 * q)
    elif n == 5: tg, ps = (X4, 0, 1.9), (X4, -14.0 + .15 * u, 3.4)
    else: tg, ps = (0, 0, 2.5), (0, mix((-13.4,), (-11.4,), e)[0], 3.0)
    look(tg, ps); RIG.location.x = X
    for l, p in zip(LT, LP): l.data.energy = p * ((.38 + .5 * ease(t, PAY + .4, d2 * .6)) if n == 2 else 1)
    # ゲーム機
    st = n in (0, 6); jump = n == 3 and t > NO - .25
    put(CO, st or jump, (X, 0, .05 + hop(t, .02, .3, .0)) if st else (X1, -3.6, .05 + 6 * (1 - ease(t, NO - .25, .25)) + hop(t, NO + .05, .3, .3))); CO.scale = (1.0 if st else .82,) * 3
    a0 = BOW if n == 0 else THX; bow = 1.0 * ease(t, a0 - .15, .35) * (1 - ease(t, a0 + (.95 if n == 0 else .7), .35)) if st else 0
    HIP.rotation_euler = (bow, .03 * math.sin((t - (END if n == 6 else 0)) * 3) * st, .25 * math.sin(t * 16) * jump * (t > NO)); CFc.set(t, False, 1)
    wv = ease(t, s0 + d0 * .72, .25) * (1 - ease(t, s0 + d0 * 1.02, .2)) if n == 0 else 0
    for q, a in zip((-1, 1), CA): a.rotation_euler = (0, -q * (.12 + (2.2 + .25 * math.sin(t * 14)) * (wv if q > 0 else 0) + (1.9 + .5 * math.sin(t * 18)) * jump), 0)
    SUN.rotation_euler = (0, t * .12 if n == 0 else (t - END) * .12, 0)
    for i, o in enumerate(GU):
        k = ease(t, CUT[5] + .1 + i * .03, .3) * (1 - e); q = -1 if i % 2 else 1; j = i // 2
        put(o, n == 6 and k > .01, (q * (1.75 + (j % 4) * .62), .4 + (j // 4) * 1.1 - .25 * (j % 4), .1 * abs(math.sin(t * 7 + i)) + .02)); o.scale = (max(.01, k) * .95,) * 3
    for i, o in enumerate(HEART):
        v = (t * .55 + i * .29) % 1; put(o, n == 6 and e < .1, (-3 + (i * 2.3) % 6, 1.4, 1 + 5.5 * v)); o.scale = (1.3 * math.sin(math.pi * v) + .01,) * 3
    # 100人：1人だけ金色に。S3ではみんなしょんぼり→元気に
    gr = n == 1 and t > LIT or n == 3 and t < NO + .1
    for i, (o, g, p) in enumerate(HUN):
        z = hop(t, CUT[0] + .05 + (i % 10 + i // 10) * .03, .35, .35) + (hop(t, NO + .15 + (i % 10) * .04, .4, .5) + hop(t, NO + .6 + (i % 7) * .05, .4, .4) if n == 3 else 0)
        king = i == ONE_; on = n in (1, 3); put(o, on and not gr and not (king and n == 3), (p[0], p[1], z)); put(g, on and gr and not king, (p[0], p[1], 0)); o.scale = g.scale = (.78, .78, .78 * (.94 if gr else 1))
    p = HUN[ONE_][2]; k = back(t, LIT, .35) if n == 1 and t > LIT else 1 if n == 3 else 0; put(KING, n == 1 and t > LIT, (p[0], p[1], .9 * ease(t, LIT, .3) + .12 * math.sin(t * 5))); KING.scale = (max(.01, k) * 1.35,) * 3
    # 街：コインが飛ぶと順に明かりがつく
    put(PAYER, n == 2, (X2, -2.0, .1 * abs(math.sin(t * 6)))); PAYER.scale = (1.35,) * 3
    for i, (on, off, top) in enumerate(BLD):
        li = t > PAY + .5 + i * d2 * .1
        for a, b in zip(on, off): a.hide_render = not li; b.hide_render = li
    for i, o in enumerate(CNS):
        a = PAY + i * d2 * .038; v = cl((t - a) / .55); tp = BLD[i // 3][2]; x, y, z = mix((X2, -2.0, 1.9), (tp[0], tp[1] - .6, tp[2] * .75), v); put(o, n == 2 and 0 < v < 1, (x, y, z + 1.6 * math.sin(math.pi * v))); o.rotation_euler = (math.pi / 2, 0, t * 7)
    WHEEL.rotation_euler = (0, t * .3 + 2.5 * ease(t, PAY + 1.2, 2), 0)
    # 対戦：ひとりぼっち→相手→観客
    v2 = t > VS + .35; put(P1S, n == 4 and not v2, (X3 - 1.2, .2, .7)); at = .3 * max(0, math.sin((t - VS) * 7)) if v2 else 0
    put(P1, n == 4 and v2, (X3 - 1.2 + at, .2, .7 + hop(t, VS + .35, .35, .5))); put(P2, n == 4 and t > VS + .2, (X3 + 1.2 - at, .2, .7 + 6 * (1 - ease(t, VS + .2, .22)))); P1.rotation_euler = (0, .2 * at, .55); P2.rotation_euler = (0, -.2 * at, -.55)
    for i, o in enumerate(SPK): v = ((t - VS) * 7 / (2 * math.pi) % 1); w = i * .628; put(o, n == 4 and t > VS + .9 and .22 < v < .5, (X3 + 3.2 * (v - .2) * math.cos(w), -.5, 1.9 + 3.2 * (v - .2) * math.sin(w)))
    for i, o in enumerate(FANS):
        k = ease(t, CR + (i * 7 % 24) * .025, .22); bk = i < 12; j = i % 12
        put(o, n == 4 and k > 0, (X3 - 3.6 + j * .65, 2.7 + .6 * (j % 2), .5 + 1.0 * k - 1.0 + .5 * abs(math.sin(t * 8 + i)) * k + .7) if bk else (X3 - 3.3 + j * .6, -2.3 - .5 * (j % 2), -1.0 + 1.0 * k + .28 * abs(math.sin(t * 8 + i * 1.7)) * k)); o.rotation_euler = (0, 0, 0 if bk else math.pi)
    # ピラミッド
    for i, (o, p) in enumerate(PY): k = ease(t, s5 + .05 + i * .06, .2); put(o, n == 5 and k > 0, (p[0], p[1], p[2] + 3 * (1 - k) + .1 * abs(math.sin(t * 6 + i)) * k)); o.scale = (.88,) * 3
    k = ease(t, KNG, .25); put(TOP, n == 5 and k > 0, (X4, .6, TZ[2] + 4 * (1 - k) + .15 * abs(math.sin(t * 6))))
run(update, dict(king=lambda: (HUN[ONE_][2][0], HUN[ONE_][2][1], 3.0), t0=(X4, -.3, .45), t1=(X4, -.3, 1.35), t2=(X4, -.3, 2.25)))
