"""わざと盗ませたジャガイモ：兵士が護衛 → 嫌われ者 → 畑に見張り → のぞく町の人 → 夜は留守 → 持ち帰り → 欲しがる人の波 → 冒頭へ"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../common"))
from comic import *
from comic_cast import *
import comic, comic_cast
P = json.load(open(f"{W}/phrases.json")); JA = any("ぁ" <= c <= "ん" for c in json.load(open(f"{W}/lines.json"))[0])
at = lambda i, j, k=0: S[i] + P[i][j][0] + k
GOLD, BRN, GRN = M("FFC92E"), M("A9713A"), M("3FAE4A")
# ---------- 夜の色 ----------
def bg_night(w, h, k, t, a="26357A", b="131B4D", c=""):
    X_, Y_ = grid(w, h, k); im = rgb(a) + (rgb(b) - rgb(a)) * np.clip(1 - Y_ / (h / k), 0, 1)[..., None]
    for i in range(46):
        r = np.random.default_rng(i); x, y, q = r.uniform(0, 1080), r.uniform(0, 1000), 3 + 3 * abs(math.sin(t * 3 + i)); im[np.abs(X_ - x) + np.abs(Y_ - y) < q] = rgb("FFF6C8")
    m = np.hypot(X_ - 860, Y_ - 470); im[m < 122] = rgb("0D1238"); im[m < 112] = rgb("FFF0A0"); im[np.hypot(X_ - 895, Y_ - 440) < 24] = rgb("F0D878"); im[np.hypot(X_ - 825, Y_ - 505) < 16] = rgb("F0D878")
    return im / np.array([.60, .68, .98], np.float32)
comic.BG["night"] = bg_night; _toon = comic.toon
comic.toon = lambda p, k, t, b: _toon(p, k, t, b) * (np.array([.60, .68, .98], np.float32) if b[0] == "night" else 1)

# ---------- 登場人物 ----------
def person(i, coat, hair):
    a, b = CL[i % 6], HR[i % 6]; CL[i % 6], HR[i % 6] = coat, hair; p = Person(i); CL[i % 6], HR[i % 6] = a, b; return p
class Potato:
    def __init__(s, crown=False):
        s.o = empty(); s.b = empty((0, 0, 0), s.o); c, d = M("DDA45E"), M("A8712F")
        ball(.8, (0, 0, .8), c, s.b, (1.08, .85, 1), 40); ball(.36, (.52, .02, 1.2), c, s.b, seg=28); ball(.34, (-.55, .02, .48), c, s.b, seg=28)
        for x, z in ((-.5, 1.18), (.12, 1.36), (.62, .5), (-.1, .28)): ball(.055, (x, -.66 * math.sqrt(max(.05, 1 - (x / .86) ** 2 - ((z - .8) / .8) ** 2)), z), d, s.b, (1.5, .5, .8), 12)
        s.f = Face(s.b, 0, -.65, .88, 1.5); s.t = [ball(.09, HIDE, M("7FE0FF"), s.b, (1, .6, 1.5)) for _ in range(4)]
        s.c = empty((0, 0, 1.5), s.b); cyl(.42, .26, (0, 0, .1), GOLD, s.c, .02); [prism([(-.13, 0), (.13, 0), (0, .36)], .1, (.36 * math.cos(q), .36 * math.sin(q), .2), GOLD, s.c, .01) for q in (math.pi * j / 3 for j in range(6))]
        ball(.09, (0, -.42, .1), M("FF3D5A"), s.c, seg=16); s.a = [ball(.15, (0, 0, 0), c, s.b, seg=16) for _ in "ab"]
    def put(s, loc, t, k=1, sad=False, cry=False, crown=0, sq=0, arm=0, rot=0, ph=0):
        s.o.location = loc; s.o.scale = (k * (1 + sq * .6), k * (1 + sq * .6), k * (1 - sq)); s.o.rotation_euler = (0, rot, 0); s.f.set(t, sad, ph)
        s.c.location = (0, .05, 1.5) if crown else HIDE; s.c.scale = (max(.01, crown),) * 3
        for q, h in zip((-1, 1), s.a): h.location = (q * (.95 + .05 * arm), -.15, .62 + .7 * arm + arm * .1 * math.sin(t * 20 + q))
        for i, b in enumerate(s.t):
            u = (t * 1.3 + i * .5) % 1; q = -1 if i % 2 else 1; b.location = (q * (.38 + .28 * u), -.78, .78 - .55 * u + .22 * math.sin(math.pi * u)) if cry else HIDE
    def off(s): s.o.location = HIDE
class Guard:
    def __init__(s, i):
        s.p = person(i, "2F62D9", "3A2A20"); b = s.p.b; K = M("1C1C28"); cyl(.4, .8, (0, .05, 2.25), K, b, .05); cyl(.5, .08, (0, -.08, 1.88), K, b, .02); ball(.13, (0, -.37, 2.2), GOLD, b, (1, .5, 1.2), 16); ball(.16, (0, .05, 2.8), M("FF4A4A"), b, (1, 1, 1.4), 16)
        for q in (-1, 1): box((.11, .06, 1.0), (0, -.43, .66), M("FFFFFF"), b, .01).rotation_euler = (0, q * .62, 0)
        s.br = [box((.27, .07, .07), (q * .24, -.52, 1.63), K, b, .01) for q in (-1, 1)]
        for q, o in zip((-1, 1), s.br): o.rotation_euler = (0, -q * .42, 0)
        s.s = empty(); cyl(.06, 3.7, (0, 0, 1.85), BRN, s.s, 0, v=14); prism([(-.2, 0), (0, -.14), (.2, 0), (0, .62)], .1, (0, 0, 3.75), M("DCE6F2"), s.s, .01); cyl(.1, .1, (0, 0, 3.6), GOLD, s.s, v=14)
    def put(s, loc, t, side=1, tilt=0, k=1, sad=False, ph=0, sq=0, turn=0):
        """side: 槍を持つ側。tilt: 槍のかたむき"""
        x = side * .72; s.p.put(loc, t, ph, k=k, sad=sad, sq=sq, turn=turn, hands=[(-.56, -.1, .75), (x, -.42, .95)] if side > 0 else [(x, -.42, .95), (.56, -.1, .75)])
        s.s.location = (loc[0] + x * k, loc[1] - .5 * k, loc[2] + .1); s.s.rotation_euler = (0, tilt, 0); s.s.scale = (k,) * 3
    def off(s): s.p.off(); s.s.location = HIDE
def joined(parts):
    bpy.ops.object.select_all(action="DESELECT")
    for o in parts: o.select_set(True)
    bpy.context.view_layer.objects.active = parts[0]; bpy.ops.object.convert(target="MESH"); bpy.ops.object.join(); o = bpy.context.object; bpy.ops.object.transform_apply(); o.location = HIDE; return o.data
def inst(me, loc=HIDE): o = bpy.data.objects.new("i", me); sc.collection.objects.link(o); o.location = loc; return o
def floor(x, c): box((18, 13, .3), (x, -2.5, -.15), M(c), bevel=0)

PO = Potato(); P2 = Potato(); GU = [Guard(i) for i in (0, 3, 6)]; MAN = person(1, "1E9E8A", "F4F0EA"); ball(.17, (0, -.42, 1.02), M("FFFFFF"), MAN.b, (1.3, .6, 1), 16)
VL = [person(i, c, h) for i, c, h in ((0, "FF7A3D", "4A2E20"), (1, "F2C230", "B5482F"), (2, "E05A9C", "6B4226"), (3, "7C5CE0", "221A1A"), (5, "FF5A5F", "D98A3D"))]
MP = joined([ball(.24, (0, 0, .22), M("DDA45E"), None, (1.15, .9, 1), 16), ball(.03, (-.08, -.21, .27), EYE, seg=8), ball(.03, (.08, -.21, .27), EYE, seg=8)]); SP = [inst(MP) for _ in range(12)]
# ---------- 0: 赤い台座 ----------
floor(0, "FFF0D2"); cyl(1.7, .3, (0, 0, .15), M("C22F4A"), None, .06, v=48); cyl(1.05, .75, (0, 0, .6), M("FFFFFF"), None, .05, v=48); cyl(1.2, .14, (0, 0, 1.0), GOLD, None, .04, v=48); ball(1, (0, 0, 1.18), M("E8385A"), None, (1.15, 1.0, .26), 32)
PZ = 1.36
# ---------- 200: 町の広場 ----------
A1 = 200; floor(A1, "E9DFF5"); box((2.2, 1.4, .9), (A1, -.5, .45), M("B98250"), bevel=.06); box((2.5, 1.65, .16), (A1, -.5, .95), M("E8A95B"), bevel=.04)
# ---------- 400: 畑 ----------
A2 = 400; box((26, 17, .3), (A2, 1, -.15), M("8FCB62"), bevel=0)
MLF = joined([ball(.3, (.24 * math.cos(q), .24 * math.sin(q), .3 + .1 * (j % 2)), GRN, None, (1, .8, .75), 14) for j, q in enumerate(math.pi * j / 2.5 for j in range(5))] + [ball(.27, (0, 0, .6), M("5CCB5A"), None, (1, 1, .8), 14)] + [ball(.09, (x, -.2, z), M("FFFFFF"), None, seg=8) for x, z in ((.12, .72), (-.2, .55))])
for r in range(3): box((8.6, .95, .3), (A2, .3 + r * 1.5, .06), M("8A5A34"), bevel=.12)
LF = [(A2 - 3.6 + i * 1.03, .3 + r * 1.5) for r in range(3) for i in range(8)]; LO = [inst(MLF, (x, y, .15)) for x, y in LF]
for y in (4.6,):
    for i in range(12): box((.18, .14, 1.3), (A2 - 5.5 + i, y, .65), M("FFF6E3"), bevel=.03)
    for z in (.5, 1.0): box((12, .1, .16), (A2, y + .1, z), M("FFF6E3"), bevel=.02)
# ---------- 600: のぞく柵 / 700: 空想 ----------
A3 = 600; floor(A3, "D7F0B8"); [box((.95, .2, 1.75), (A3 - 4 + i * 1.0, -1.5, .87), M("D79A55" if i % 2 else "C98845"), bevel=.05) for i in range(9)]
A4 = 700; floor(A4, "FFE58A"); [box((.42, .42, .42), (A4 + x, y, .22), M(c), bevel=.03).__setattr__("rotation_euler", (.5, .6, z)) for x, y, c, z in ((-1.9, -.8, "FF4D7D", .3), (1.9, -.8, "38B6FF", .9), (-1.4, -1.5, "4BE08A", .5), (1.35, -1.5, "FF9B2F", .1), (-2.5, .2, "9A6BFF", .6), (2.5, .2, "FF4D7D", 0))]
# ---------- 800: しげみ / 1000: 食卓 ----------
A5 = 800; floor(A5, "8FCB62"); [ball(.8, (A5 + x, -1.0 + .2 * (i % 2), .3), GRN, None, (1.1, .8, .85), 20) for i, x in enumerate((-2.6, -1.5, -.45, .6, 1.6, 2.7))]
A6 = 1000; floor(A6, "FFE9C9"); box((5.4, 1.8, 1.0), (A6, -.6, .5), M("D9534F"), bevel=.08); box((5.7, 2.0, .16), (A6, -.6, 1.05), M("FFFFFF"), bevel=.05); cyl(1.1, .1, (A6, -.7, 1.18), M("BFE0FF"), None, .03)

# ---------- 時間割 ----------
CUT = [s - .12 for s in S]; HIT = .42
B1 = at(1, 1, D[1] * .3); B3 = at(3, 1, -.05); B4 = at(4, 2, -.05); B5 = at(5, 1 if JA else 2, -.05); L5 = at(5, 2 if JA else 3)
G6 = at(6, 1); BREAK = END - .34; DROPS = [at(2, 1 if JA else 2, .1 + i * .22) for i in range(3)]
json.dump(dict(cut=CUT, hit=HIT, b1=B1, b3=B3, b4=B4, b5=B5, l5=L5, g6=G6, brk=BREAK, drops=DROPS), open(f"{W}/events.json", "w"))
def bounce(q, a=.2): return a * math.exp(-q * 6) * abs(math.cos(q * 15)) if q > 0 else 0
def guards2(t, a, jump=0, sq=0):
    for i, s in enumerate((-1, 1)): GU[i].put((s * 2.35, -.35, jump), t, -s, s * -.37 * a, 1.12, ph=i, sq=sq)
def spuds(f):
    for i, o in enumerate(SP):
        r = f(i)
        if r: o.location, o.scale, o.rotation_euler = r[0], (r[1],) * 3, (0, r[2], 0)
def para(w, i): return (1.5 * w - i * 1.75 + 5.6) % 8.4 - 4.2      # 泥棒の行列（ぐるぐる続く）
def update(t):
    for p in [PO, P2, MAN] + GU + VL: p.off()
    for o in SP: o.location = HIDE
    if t < CUT[1]:
        q = t - HIT; a = back(t, HIT - .18, .26); guards2(t, a, .5 * hop(t, .02, HIT - .02, 1), bounce(q, .14)); PO.put((0, -.05, PZ + (.5 * hop(t, HIT, .3, 1))), t, 1.2, sad=t < 1.5, sq=bounce(q - .3, .16), rot=.05 * math.sin(t * 5))
        sh = .1 * math.exp(-q * 5) * math.sin(q * 60) if q > 0 else 0; z = 1.5 * ease(t, HIT, CUT[1] - HIT)
        return [dict(cam=((0, 0, 2.15 + sh), (0, -14 + z, 3.7)), poly=FULL, bg=("burst",), anc=dict(po=(0, -.8, 1.9), g=(2.3, -.4, 3.3)))]
    if t < CUT[2]:
        e = ease(t, B1 - .05, .22); u, d = split(e, 930); b = ease(t, CUT[1] + .15, .5); PO.put((A1, -.55, 1.03), t, .95, True, True, sq=.04 * math.sin(t * 12))
        for i, (x, y) in enumerate(((-1.75, -.2), (1.75, -.2), (-1.0, 1.6), (1.1, 1.6))): s = -1 if x < 0 else 1; VL[i].put((A1 + x + s * .55 * b, y + .1, 0), t, i, sad=True, arm=.75, rot=s * .22 * b, k=1.08)
        r = [dict(cam=((A1, 0, 1.5 + .05 * e), (A1, -12.6 + .5 * e, 3.6)), poly=u, bg=("dots", "E3D4FF", "B79BE8"), anc=dict(po=(A1, -.6, 2.6), l=(A1 - 2.3, -.2, 2.6), r=(A1 + 2.3, -.2, 2.6)))]
        if e > .02: P2.put((0, -.05, PZ), t, 1.35, True, True, sq=.05 * math.sin(t * 13)); r.append(dict(cam=((0, 0, 1.72), (0, -10.6, 2.8)), poly=d, bg=("gloom",), anc=dict(p2=(0, 0, 3.4))))
        return r
    if t < CUT[3]:
        MAN.put((A2 - 1.95 if t > DROPS[0] - .25 else A2 - 1.95 + .0, -2.6, .3 * hop(t, S[2], .35, 1)), t, 1, arm=1 if t > DROPS[0] - .2 else 0, k=1.15)
        for i, (x, y) in enumerate(((-.1, -.9), (1.35, -1.0), (2.7, -.9))): q = t - DROPS[i]; GU[i].put((A2 + x, y, 9 * (1 - cl((q + .28) / .28)) ** 1.3), t, 1, 0, 1.12, ph=i, sq=bounce(q, .28)) if q > -.28 else None
        sh = sum(.09 * math.exp(-(t - x) * 8) * math.sin((t - x) * 60) for x in DROPS if t > x)
        return [dict(cam=((A2, 0, 1.4 + sh), (A2, -14.2 + .7 * ease(t, CUT[2], 2), 5.2)), poly=FULL, bg=("dots", "BFE9FF", "7CCBF5"), anc=dict(man=(A2 - 1.95, -2.6, 2.8), g=(A2 + 1.35, -1, 3.6)))]
    if t < CUT[4]:
        e = ease(t, B3, .22); u, d = split(e, 940)
        for i in range(4): VL[i].put((A3 - 2.25 + i * 1.5, -.7, .55 * back(t, CUT[3] + .05 + i * .1, .3) + .12 * abs(math.sin(t * 6 + i * 2)) - .5 * e * 0), t, i, k=1.05, rot=.08 * math.sin(t * 4 + i))
        r = [dict(cam=((A3, 0, 1.75), (A3, -11.6 + .5 * e, 2.7)), poly=u, bg=("dots", "FFE3A6", "FFC861"), anc=dict(v=(A3 - .75, -.7, 3.1), v2=(A3 + 1.2, -.7, 3.1)))]
        if e > .02: P2.put((A4 + .5, -.3, .2 * abs(math.sin(t * 6))), t, 1.12, crown=back(t, B3 + .2, .3) if t > B3 + .2 else 0, arm=1, ph=1); r.append(dict(cam=((A4, 0, .75), (A4, -11.2, 2.3)), poly=d, bg=("burst",), anc=dict(p=(A4, 0, 3.2))))
        return r
    if t < CUT[5]:
        e = ease(t, B4, .22); u, d = split(e, 960); w = max(0, t - CUT[4] - .35)
        for i in range(3): x = -2.2 + i * 1.7 + 3.4 * w; GU[i].put((A2 + x, -1.0, .22 * abs(math.sin(t * 9 + i))), t, 1, .12 * math.sin(t * 9 + i), 1.12, ph=i, turn=.55 * ease(t, CUT[4] + .2, .25))
        r = [dict(cam=((A2, 0, 1.4 + .1 * e), (A2, -14.0 + 1.2 * e, 5.0 - 1.2 * e)), poly=u, bg=("night",), anc=dict(g=(A2 - .5 + 3.4 * w, -1, 3.4)))]
        if e > .02:
            g = back(t, B4 + .1, .3); MAN.put((A5 + .75, -.35, -1.2 + 1.35 * g), t, 1, k=1.35, rot=.06 * math.sin(t * 5), hands=[(-.3, -.62, 1.02), (.62, -.1, .75)]); MAN.f.eyes[0].scale = (1.35, .5, .16)
            r.append(dict(cam=((A5, 0, .75), (A5, -9.6, 1.7)), poly=d, bg=("night",), anc=dict(m=(A5 + .4, -.6, 2.6))))
        return r
    if t < CUT[6]:
        e = ease(t, B5, .22); u, d = split(e, 900); w = t - CUT[5]
        for i in range(4):
            x = para(w, i); z = .28 * abs(math.sin(t * 8 + i * 1.3)); VL[i].put((A2 + x, -1.1 - .25 * (i % 2), z), t, i, arm=1, k=1.1, rot=.1, turn=.4)
        def f(i):
            if i < 8: v, s = i // 2, (i % 2) * .5 - .25; x = para(w, v); return ((A2 + x + s, -1.5 - .25 * (v % 2), 2.42 + .28 * abs(math.sin(t * 8 + v * 1.3))), 1.25, .3 * math.sin(t * 9 + i))
        spuds(f)
        r = [dict(cam=((A2, 0, 1.4), (A2, -13.6 + .8 * e, 4.6 - .6 * e)), poly=u, bg=("night",), anc=dict(v=(A2 - .6, -1.1, 3.2)))]
        if e > .02:
            j = .3 * abs(math.sin(t * 8)); P2.put((A6, -.7, 1.22 + .15 * abs(math.sin(t * 7))), t, .95, crown=1, arm=1); VL[4].put((A6 - 2.0, .5, .3 + j), t, 1, arm=1, k=1.1); MAN.put((A6 + 2.0, .5, .3 + .3 * abs(math.sin(t * 8 + 1))), t, 2, arm=1, k=1.1)
            r.append(dict(cam=((A6, 0, 1.75), (A6, -11.6, 3.3)), poly=d, bg=("burst", "FFC2D1", "FF9DB5"), anc=dict(p=(A6, -.7, 3.2))))
        return r
    dr = ease(t, BREAK, .28); guards2(t, back(t, CUT[6] + .05, .25) * (1 - dr), 0); PO.put((0, -.05, PZ + .12 * abs(math.sin(t * 7)) * (1 - dr)), t, 1.2, crown=1 - dr if dr < .95 else 0, arm=1 - dr, sad=dr > .5)
    for i, v in enumerate(VL):
        g = back(t, G6 - .15 + i * .07, .28) * (1 - dr); v.put((-2.6 + i * 1.3, -3.4 - .35 * (i % 2), -3.9 + 2.75 * g + .3 * abs(math.sin(t * 9 + i * 1.7)) * g), t, i, arm=1, k=1.05, turn=math.pi) if g > .02 else None
    return [dict(cam=((0, 0, 2.15), (0, -14 + .5 * (1 - dr) * ease(t, CUT[6], 1), 3.7)), poly=FULL, bg=("burst",), anc=dict(po=(0, -.8, 1.9)))]
run(update)
