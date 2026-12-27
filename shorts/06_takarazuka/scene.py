"""失敗したプールが劇場になる。プールの館内（x=0）と、電車の走る沿線（x=300）の2か所を行き来する。"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../common"))
import cine; from cine import *
FOG.col = "D8A08C"; FOG.k = .0036
s, d = S, D; TX = 300
WALL = plain("wall", "D9C7A4", .9); PLASTER = plain("plaster", "EADCC0", .9); DWOOD = wood("dwood", "3A2013", "6E4124", (5, 5, .5), .45); LWOOD = wood("lwood", "7A4A26", "B57B45", (5, .5, 5), .5); XWOOD = wood("xwood", "5E3318", "965C30", (.4, 5, 5), .4)
BRASS = plain("brass", "D8A64A", .3, metal=1); BLACK = plain("black", "181414", .5)
def tiles(a, b, k, ca=0):
    def f(q):
        p = pos(q); o = q.n("VectorMath", operation="ADD"); q.put(o.inputs[0], q.scale(p, (k, k, k))); o.inputs[1].default_value = (0, 0, .4); s_ = sep(q, o.outputs[0])
        g = q.m("ADD", q.m("ADD", *[q.m("LESS_THAN", q.m("FRACT", s_[i]), .06) for i in (0, 1)]), q.m("LESS_THAN", q.m("FRACT", s_[2]), .06)); c = q.mix(q.m("MINIMUM", g, 1), q.mix(q.noise(p, .8, 2), a, b), "8E9A94")
        if not ca: return pbr(q, c, .25)
        v = q.noise(q.scale(p, (1, 1, .4)), 1.3, 0, q.m("MULTIPLY", tm(q), .4)); l = q.m("POWER", q.m("MAXIMUM", 0, q.m("SUBTRACT", 1, q.m("ABSOLUTE", q.m("MULTIPLY", q.m("SUBTRACT", v, .5), 5)))), 5)
        return pbr(q, c, .35, emit="BFF6EE", es=q.m("MULTIPLY", l, q.m("MULTIPLY", val(q, "wet"), .4)))
    return f
DECK = new("deck", tiles("C9BFA8", "E2D8C0", 2)); BASIN = new("basin", tiles("6FAFB4", "9BD0CF", 2, 1))
# ---------- 館内 ----------
hall = empty(); X0, YE = 6.2, 20.5
for q_ in (-1, 1): box((X0 - 3.6, 26, .3), (q_ * (X0 + 3.6) / 2, 8, -.15), DECK, hall, .02)
box((7.2, 3.6, .3), (0, 20.2, -.15), DECK, hall, .02); box((7.2, 5, .3), (0, -4.5, -.15), DECK, hall, .02)
for q_ in (-1, 1): box((.1, 20.4, 2.2), (q_ * 3.65, 8.2, -1.25), BASIN, hall, 0); box((.28, 20.6, .1), (q_ * 3.62, 8.2, .03), PLASTER, hall, .03)
box((7.4, 20.6, .1), (0, 8.2, -2.2), BASIN, hall, 0); box((7.4, .1, 2.2), (0, 18.42, -1.25), BASIN, hall, 0); box((7.4, .1, 2.2), (0, -2.02, -1.25), BASIN, hall, 0); box((7.4, .28, .1), (0, 18.45, .03), PLASTER, hall, .03)
def arch_wall(x):
    """アーチ窓の並ぶ壁。窓の部分を抜いた板を作る"""
    v, f = [], []; HW, PIT, ZB, ZS, TOP = 1.05, 3.1, 1.0, 3.3, 5.6
    for k in range(8):
        yc = -3.2 + k * PIT; ar = [(yc + HW * math.cos(math.pi * i / 16), ZS + HW * math.sin(math.pi * i / 16)) for i in range(17)]
        lo, hi = yc - PIT / 2, yc + PIT / 2
        def quad(*p): n = len(v); v.extend((x, a, b) for a, b in p); f.append(tuple(range(n, n + len(p))))
        quad((lo, 0), (hi, 0), (hi, ZB), (lo, ZB)); quad((lo, ZB), (yc - HW, ZB), (yc - HW, ZS), (lo, ZS)); quad((yc + HW, ZB), (hi, ZB), (hi, ZS), (yc + HW, ZS))
        quad((hi, ZS), (hi, TOP), (yc, TOP), *ar[:9][::-1]); quad((yc, TOP), (lo, TOP), (lo, ZS), *ar[8:][::-1])
        for z in (1.0, 1.8, 2.6, 3.3): box((.07, 2 * HW, .06), (x, yc, z), DWOOD, hall, 0)
        for y in (-HW, -.35, .35, HW): box((.07, .06, 2.3 + (.95 if abs(y) < 1 else 0)), (x, yc + y, 2.15 + (.45 if abs(y) < 1 else 0)), DWOOD, hall, 0)
        line([(x, a, b) for a, b in ar], .06, DWOOD, hall); box((.34, .34, 5.6), (x, lo, 2.8), PLASTER, hall, .04)
    o = mesh("wall", v, f, WALL, hall, False); m = o.modifiers.new("s", "SOLIDIFY"); m.thickness = .22; m.offset = 0
for q_ in (-1, 1): arch_wall(q_ * X0)
for k in range(9):      # 小屋組みと屋根
    y = -4.7 + k * 3.1; box((12.6, .2, .26), (0, y, 5.6), DWOOD, hall, .02); box((.18, .18, 1.9), (0, y, 6.6), DWOOD, hall, .02)
    for q_ in (-1, 1): line([(q_ * 6.3, y, 5.65), (0, y, 7.7)], .12, DWOOD, hall); line([(q_ * 3, y, 5.6), (q_ * 1.6, y, 7.1)], .07, DWOOD, hall)
for q_ in (-1, 1):
    for a, b, m in ((6.4, 2.3, LWOOD),): mesh("roof", [(q_ * a, -6, 5.7), (q_ * a, 26, 5.7), (q_ * b, 26, 7.03), (q_ * b, -6, 7.03)], [(0, 1, 2, 3)], m, hall, False)
    for k in range(7): line([(q_ * (.3 + k * .33), -6, 7.65 - (.3 + k * .33) * .32), (q_ * (.3 + k * .33), 26, 7.65 - (.3 + k * .33) * .32)], .025, DWOOD, hall)
# 奥の壁と、脱衣場＝舞台
SW, SH = 4.3, 4.1; END_Y = 20.2
for q_ in (-1, 1): box((X0 - SW + .3, .3, 8), (q_ * (X0 + SW + .3) / 2, END_Y, 4), WALL, hall, 0); box((.42, .5, SH + .2), (q_ * (SW + .05), END_Y - .12, SH / 2), DWOOD, hall, .04)
box((2 * SW + .8, .3, 4), (0, END_Y, SH + 2.0), WALL, hall, 0); box((2 * SW + 1.0, .5, .5), (0, END_Y - .12, SH + .15), DWOOD, hall, .04)
doors = []                                       # 脱衣場の戸（8枚）
for k in range(8):
    e = empty((-SW + (k + .5) * SW / 4, END_Y - .02, 0), hall); w = SW / 4; box((w - .04, .08, SH), (0, 0, SH / 2), LWOOD, e, .02)
    for i in range(12): box((w - .16, .05, .1), (0, -.05, 1.9 + i * .16), DWOOD, e, .01)
    ball(.045, ((.36 if k % 2 == 0 else -.36), -.08, 1.35), BRASS, e); doors.append(e)
plate = empty((0, END_Y - .4, SH + .15), hall); box((1.9, .06, .42), (0, 0, 0), PLASTER, plate, .02)
for i, ch in enumerate("場衣脱"): kanji(ch, .3, (-.5 + i * .5, -.04, 0), BLACK, plate)
stage = empty((0, 0, 0), hall); box((2 * SW, 6.2, .9), (0, END_Y + 3.0, .45), XWOOD, stage, .03); box((2 * SW + .1, .1, .9), (0, END_Y - .1, .45), DWOOD, stage, .02)
def backdrop(q):
    p = sep(q, pos(q)); z = q.m("DIVIDE", p[2], 5.4); c = q.ramp(z, [(.16, "2E6C8E"), (.34, "7FB9BE"), (.36, "F2C98B"), (.7, "F6E3B4"), (1, "9CC3CC")])
    dd = q.m("SQRT", q.m("ADD", q.m("POWER", q.m("SUBTRACT", p[0], 1.9), 2), q.m("POWER", q.m("SUBTRACT", p[2], 3.5), 2))); c = q.mix(q.m("LESS_THAN", dd, .62), c, "D8402A")
    mt = q.m("LESS_THAN", p[2], q.m("ADD", 1.95, q.m("MULTIPLY", 1.5, q.m("EXPONENT", q.m("MULTIPLY", q.m("ABSOLUTE", q.m("ADD", p[0], 1.6)), -.75))))); c = q.mix(q.m("MULTIPLY", mt, q.m("GREATER_THAN", p[2], 1.9)), c, "5E7E8E")
    return pbr(q, c, .9, emit=c, es=q.m("MULTIPLY", val(q, "lit"), .35))
box((2 * SW, .1, 5), (0, END_Y + 5.9, 2.9), new("backdrop", backdrop), stage, 0)
for q_ in (-1, 1): box((.1, 6, 5), (q_ * (SW + .05), END_Y + 3, 2.5), DWOOD, stage, 0)
WAVE = plain("wave", "2F7FA8", .5); FOAM = plain("foam", "E9F4F0", .6); waves = []
for j in range(3):
    xs_ = np.linspace(-SW, SW, 60); zz = .28 + .13 * np.abs(np.sin(xs_ * 2.4 + j)); y = END_Y + 1.6 + j * .75; e = empty((0, 0, 0), stage); waves.append(e)
    o = mesh("wv", [(x, y, .8) for x in xs_] + [(x, y, .95 + z + j * .13) for x, z in zip(xs_, zz)], grid(60, 2), WAVE, e, False); line([(x, y - .02, .95 + z + j * .13) for x, z in zip(xs_, zz)], .035, FOAM, e)
def peachm(q): p = sep(q, q.n("TexCoord").outputs["Object"]); c = q.ramp(q.m("ADD", .5, q.m("MULTIPLY", p[2], .45)), [(.1, "F7D9A8"), (.5, "F5A79A"), (.95, "E8607A")]); return pbr(q, c, .7, emit=c, es=q.m("MULTIPLY", val(q, "lit"), .18))
peach = empty((0, END_Y + 2.0, 1.95), stage); pv = []; ns, nt = 48, 26
for j in range(nt):
    for i in range(ns):
        a, b = 2 * math.pi * i / ns, math.pi * j / (nt - 1); cr = 1 - .13 * math.exp(-(min(abs(a - 1.5 * math.pi), abs(a + .5 * math.pi)) / .16) ** 2) * math.sin(b); r = math.sin(b) * cr
        pv.append((r * math.cos(a), r * math.sin(a), math.cos(b) * .95 + .22 * math.exp(-(b / .3) ** 2)))
mesh("peach", pv, [(j * ns + i, j * ns + (i + 1) % ns, (j + 1) * ns + (i + 1) % ns, (j + 1) * ns + i) for j in range(nt - 1) for i in range(ns)], new("peach", peachm), peach)
LEAF = plain("leaf", "4E8A3C", .6)
for q_ in (-1, 1): o = ball(.42, (q_ * .42, -.1, -.86), LEAF, peach, (1.2, .5, .18)); o.rotation_euler = (0, -q_ * .35, 0)
VEL = new("velvet", lambda q: pbr(q, q.mix(q.noise(q.scale(pos(q), (3, 3, .6)), 2), "6E0A14", "A81824"), .75, emit="A01020", es=.1, spec=.15)); VELF = new("velvetf", lambda q: pbr(q, q.mix(q.noise(q.scale(pos(q), (3, 3, .6)), 2), "4A060C", "7E0E18"), .75, emit="A01020", es=.12, spec=.15), fog=False)
def drape(w, h, folds, m, parent, amp=.12):
    n = folds * 8; xs_ = np.linspace(-w / 2, w / 2, n); nz = 14; v = []
    for j in range(nz):
        z = -h * j / (nz - 1)
        for i, x in enumerate(xs_): v.append((x, amp * math.sin(i / 8 * 2 * math.pi) * (.55 + .45 * j / nz) , z))
    return mesh("drape", v, [f_[::-1] for f_ in grid(n, nz)], m, parent)
cur = [empty((0, END_Y + .35, SH + .1), stage) for _ in range(2)]
for e, q_ in zip(cur, (-1, 1)): drape(SW, SH - .8, 11, VEL, e); box((SW, .3, .09), (0, 0, -(SH - .8) + .02), BRASS, e, .02)
drape(2 * SW, .85, 22, VEL, empty((0, END_Y + .12, SH + .12), stage), .08); FOOT = glow("foot", "FFE2A0", "lit", 3.5)
for k in range(13): ball(.06, (-3.9 + k * .65, END_Y - .12, .97), FOOT, stage, seg=12)
# 客席とお客さん（水の抜けたプールの中）
seats = []; heads = []; HAIR = plain("hair", "17120F", .45); SKIN = plain("skin", "D9A883", .6); KIM = [plain("kim%d" % i, c, .8) for i, c in enumerate(("394B6B", "7A2F3A", "4F6448", "8A6A3A", "5B4668", "2F3338", "A35A4A"))]
FLOORZ = -2.15; base_seat = []
def person(parent, loc, k, sc_=1.):
    e = empty(loc, parent); e.scale = (sc_,) * 3; m = KIM[k % 7]; ball(.27, (0, 0, .22), m, e, (1, .72, 1.25), 14); cyl(.065, .16, (0, 0, .58), SKIN, e, 0, v=10); ball(.15, (0, 0, .74), HAIR, e, (1, 1.05, 1.12), 14); o = ball(.125, (0, .05, .7), SKIN, e, (.95, 1, 1.1), 12)
    if k % 3 == 0: ball(.085, (0, -.05, .92), HAIR, e, seg=10)
    if k % 5 == 1: cyl(.2, .025, (0, 0, .82), KIM[5], e, 0, v=16); cyl(.13, .12, (0, 0, .88), KIM[5], e, .02, v=16)
    return e
for j in range(8):
    y = 2.2 + j * 1.95; e = empty((0, y, FLOORZ), hall); seats.append(e); h = .95 - j * .05
    box((6.4, .5, .08), (0, 0, h), XWOOD, e, .02); box((6.4, .08, .5), (0, -.3, h + .38), XWOOD, e, .02)
    for x in (-3, -1, 1, 3): box((.09, .45, h), (x, 0, h / 2), DWOOD, e, .01)
    for i in range(8): heads.append((person(e, (-2.85 + i * .81 + random.uniform(-.08, .08), .02, h + .1), random.randrange(100), 1.0 + random.uniform(-.06, .08)), j, i))
# 水・浮き輪・落ち葉
def waterm(q):
    p = pos(q); t = tm(q); h = q.m("ADD", q.noise(q.scale(p, (1, 1, 1)), 1.2, 2, q.m("MULTIPLY", t, .3)), q.m("MULTIPLY", q.noise(p, 4.5, 1, q.m("MULTIPLY", t, .5)), .2)); bp = q.n("Bump"); bp.inputs["Strength"].default_value = .22; bp.inputs["Distance"].default_value = .2; q.put(bp.inputs["Height"], h)
    a = q.n("BsdfTransparent"); a.inputs[0].default_value = srgb("8FCBD0"); b = q.n("BsdfGlossy"); b.inputs["Roughness"].default_value = .05; q.t.links.new(bp.outputs[0], b.inputs["Normal"]); f = q.n("Fresnel"); f.inputs[0].default_value = 1.45; q.t.links.new(bp.outputs[0], f.inputs["Normal"])
    x = q.n("MixShader"); q.put(x.inputs[0], q.m("MINIMUM", q.m("ADD", f.outputs[0], .06), 1)); q.t.links.new(a.outputs[0], x.inputs[1]); q.t.links.new(b.outputs[0], x.inputs[2]); return x.outputs[0]
wat = mesh("water", [(-3.6, -2, 0), (3.6, -2, 0), (3.6, 18.4, 0), (-3.6, 18.4, 0)], [(0, 1, 2, 3)], new("water", waterm), hall, False); wat.visible_shadow = False
bpy.ops.mesh.primitive_torus_add(major_radius=.55, minor_radius=.17, major_segments=40, minor_segments=14); buoy = bpy.context.object; buoy.parent = hall
buoy.data.materials.append(new("buoy", lambda q: (lambda p: pbr(q, q.mix(q.m("GREATER_THAN", q.m("SINE", q.m("MULTIPLY", q.m("ARCTAN2", p[1], p[0]), 4)), 0), "F2EBDD", "C8372C"), .4))(sep(q, q.n("TexCoord").outputs["Object"])))); buoy.data.shade_smooth()
lv = []; LEAFD = plain("leafd", "B0602A", .7)
for i in range(16): o = ball(.1, (0, 0, 0), LEAFD, hall, (1, .6, .06), 10); lv.append((o, random.uniform(-3.2, 3.2), random.uniform(0, 13), random.uniform(0, 6)))
PET = plain("petal", "F7B9C4", .6, emit="F7B9C4", es=.3); pet = [(ball(.055, (0, 0, 0), PET, hall, (1, .7, .1), 8), random.uniform(-4, 4), random.uniform(5, 20), random.uniform(0, 7), random.uniform(.5, .9)) for _ in range(70)]
# 手前の大きな幕（画面に固定）
near = empty((0, 0, -1.4), rig); near.rotation_euler = (-math.pi / 2, 0, 0); near.scale = (.14,) * 3
front = empty((0, 0, 0), near); drape(7, 10.5, 15, VELF, empty((0, 0, 5.2), front), .16); box((7, .34, .22), (0, 0, -5.2), new("fringe", lambda q: pbr(q, "E0B050", .4, 1, emit="C08A30", es=.15), fog=False), front, .03)
# ---------- 沿線と電車 ----------
line_ = empty((TX, 0, 0)); GRASS = new("grass", lambda q: pbr(q, q.mix(q.noise(q.scale(pos(q), (.6, 1.4, 1)), .8, 4), "4C5A28", "A89A4A"), .95, bump=q.noise(pos(q), 4, 3), bs=.8, bd=.2)); BAL = new("bal", lambda q: pbr(q, q.mix(q.noise(pos(q), 7, 3), "5F564E", "A09484"), .95, bump=q.noise(pos(q), 7, 3), bs=1, bd=.12)); IRON = plain("iron", "5A5550", .35, metal=.8)
box((400, 260, .4), (0, 105, -.62), GRASS, line_, 0); box((400, 3.6, .4), (0, 0, -.4), BAL, line_, .1)
for y in (-.72, .72): box((400, .09, .14), (0, y, -.09), IRON, line_, 0)
for k in range(110): box((.26, 2.4, .12), (-44 + k * .8, 0, -.2), DWOOD, line_, .01)
for k in range(5): x = -32 + k * 16; cyl(.11, 6.4, (x, 2.4, 3), DWOOD, line_); box((.09, 2.7, .1), (x, 1.2, 5.6), DWOOD, line_, 0)
line([(-150, 0, 5.3), (150, 0, 5.3)], .02, BLACK, line_)
MAR = new("maroon", lambda q: pbr(q, q.mix(q.noise(pos(q), 1.5), "4A1418", "6A2024"), .25, spec=.6)); CREAM = plain("cream", "E8DAB8", .5); WINL = glow("winl", "FFD28A", "train", 1.6); train = empty((0, 0, 0), line_); L_ = 11.
box((L_, 2.3, 1.15), (0, 0, 1.15), MAR, train, .08); box((L_, 2.3, .34), (0, 0, 2.95), MAR, train, .04); box((L_ + .02, 2.32, .06), (0, 0, 1.76), CREAM, train, 0); box((L_, .5, .9), (0, .85, 2.25), plain("inn", "B98A55", .7), train, 0); box((L_ - .1, .04, .92), (0, .58, 2.27), WINL, train, 0)
for k in range(11): box((.13, 2.3, 1.0), (-L_ / 2 + .07 + k * (L_ - .14) / 10, 0, 2.28), MAR, train, .02)
rv = []; nxr = 2
for x in (-L_ / 2 - .25, L_ / 2 + .25):
    for i in range(13): a = math.pi * i / 12; rv.append((x, -1.32 * math.cos(a), 3.1 + .52 * math.sin(a) ** .8))
mesh("troof", rv, [(i, i + 1, 13 + i + 1, 13 + i) for i in range(12)] + [tuple(range(12, -1, -1)), tuple(range(13, 26)), (0, 13, 25, 12)], plain("rooft", "4B4A4C", .6), train)
for x in (-3.6, -2.6, 2.6, 3.6):
    for y in (-.72, .72): cyl(.42, .14, (x, y, .4), IRON, train, .02, (math.pi / 2, 0, 0))
for x in (-3.1, 3.1): box((2.0, 1.7, .32), (x, 0, .5), BLACK, train, .04)
line([(1.0, 0, 3.6), (-1.3, 0, 5.3)], .035, BLACK, train); LAMP = glow("lamp", "FFF0C8", "train", 6); ball(.17, (L_ / 2 + .06, 0, 2.0 + 1.25), LAMP, train); box((.05, 2.3, 1.2), (L_ / 2, 0, 1.2), MAR, train, .02)
for k, (x, w) in enumerate(((-4.9, 0), (4.9, 0))): box((.9, .06, 2.2), (x, -1.16, 1.75), CREAM if w else DWOOD, train, .03); box((.6, .07, .8), (x, -1.18, 2.3), WINL, train, 0)
few = [person(train, (-1.9, -.35, 1.55), 6)]; many = [person(train, (-3.9 + i * .56 + random.uniform(-.1, .1), -.35 + (i % 2) * .3, 1.5), i * 7 + 3, 1.05) for i in range(15)]
plat = empty((0, 0, 0), line_); box((26, 3.2, .8), (0, -3.35, .0), PLASTER, plat, .05); box((26, .3, .06), (0, -1.95, .42), CREAM, plat, .01)
for x in (-6, 6): box((.2, .2, 3.6), (x, -4.4, 2.2), DWOOD, plat, .02)
sg = empty((0, -4.2, .4), plat); box((.1, .1, 2.6), (-1.1, 0, 1.3), DWOOD, sg, .02); box((.1, .1, 2.6), (1.1, 0, 1.3), DWOOD, sg, .02); box((2.5, .1, .95), (0, -.03, 2.3), PLASTER, sg, .03)
for i, ch in enumerate("宝塚"): kanji(ch, .72, (-.5 + i * 1.0, -.1, 2.3), BLACK, sg)
def robe(e, k):
    n = 20; prof_ = ((0, .2), (.0, .3), (-.75, .24), (-.78, 0)); v = [(r_ * math.cos(2 * math.pi * i / n), r_ * .8 * math.sin(2 * math.pi * i / n), z) for z, r_ in ((.25, .27), (-.1, .235), (-.72, .25)) for i in range(n)]
    mesh("robe", v, [(j * n + i, (j + 1) * n + i, (j + 1) * n + (i + 1) % n, j * n + (i + 1) % n) for j in range(2) for i in range(n)], KIM[k % 7], e); cyl(.245, .16, (0, 0, .02), KIM[(k + 3) % 7], e, 0)
    for q_ in (-1, 1): o = ball(.1, (q_ * .27, .02, .1), KIM[k % 7], e, (.8, .9, 3.2), 12); o.rotation_euler = (0, -q_ * .1, 0); ball(.05, (q_ * .3, .04, -.22), SKIN, e, seg=10); box((.12, .2, .08), (q_ * .09, .04, -.76), BLACK, e, .02)
    return e
wait = [robe(person(plat, (x, y, 1.4), k, 1.25), k) for k, (x, y) in enumerate(((-4.2, -2.6), (-3.1, -3.0), (2.3, -2.7), (3.3, -2.4), (4.4, -3.1), (-1.9, -2.4)))]
X_TREE = new("tree", lambda q: pbr(q, q.mix(q.noise(pos(q), 2.2, 4), "1D2A14", "7A7230"), .95, bump=q.noise(pos(q), 3, 3), bs=1, bd=.4, spec=.1))
for k in range(150): r = random.uniform(.7, 1.9); ball(r, (random.uniform(-46, 46), random.uniform(20, 46), r * .5 - .3), X_TREE, line_, (1, 1, random.uniform(.8, 1.3)), 10)
HILL = new("hill", lambda q: pbr(q, q.mix(q.ramp(q.noise(pos(q), .5, 4), [(.35, 0.), (.65, 1.)]), "26301C", "6B6236"), .95, bump=q.noise(pos(q), .8, 4), bs=1, bd=1.2, spec=.1))
ridge(TX and 120, TX - 130, TX + 60, 17, 1, [(TX - 52, 26, .8), (TX - 18, 15, 1.0), (TX + 14, 20, .5)], HILL); ridge(180, TX - 70, TX + 190, 23, 2, [(TX + 40, 30, .85), (TX + 85, 30, .9), (TX, 28, .4)], HILL)
# ---------- 空と光 ----------
sky([(0, "C77F6E"), (.05, "E89A6E"), (.13, "F6BE74"), (.26, "F3D79C"), (.45, "CFCDBE"), (.75, "8FA9BC"), (1, "6F8FB2")], puff="EE8E7C")
su = sunlamp((.86, .3, -.44), 4.0, (1, .7, .42), .03)
def lamp(loc, tg, size, col): l = bpy.data.lights.new("a", "AREA"); l.size = size; l.color = col; l.energy = 0; o = bpy.data.objects.new("a", l); sc.collection.objects.link(o); o.location = loc; o.rotation_euler = (Vector(tg) - Vector(loc)).to_track_quat("-Z", "Y").to_euler(); return l
fill = lamp((0, -7, 6.5), (0, 10, 0), 6, (.9, .92, 1)); sp1 = lamp((-2.6, END_Y + .9, 4.7), (0, END_Y + 2.5, 1.2), 1, (1, .9, .7)); sp2 = lamp((2.6, END_Y + .9, 4.7), (0, END_Y + 2.5, 1.2), 1, (1, .85, .75)); kl = lamp((0, 0, 0), (0, 1, 0), 4, (1, .85, .7)); ko = sc.collection.objects[-1]; ko.parent = stand; ko.location = (-2, -4.5, 3); ko.rotation_euler = Vector((2, 4.5, -3)).to_track_quat("-Z", "Y").to_euler(); tl = lamp((TX - 6, -9, 7), (TX, 0, 1.5), 5, (1, .78, .55))
# ---------- 動き ----------
EV = dict(train1=s[1] - .2, cold=s[2] - .25, drain=s[3] + .1, seats=s[3] + d[3] * .3, turn=s[3] + d[3] * .62, show=s[4] - .3, open=s[4] + .1, train2=s[5] - .2, hall=s[6] - .25, drop=s[6] + d[6] * .47, rise=s[6] + d[6] * .47 + .75)
json.dump(EV, open(f"{W}/events.json", "w"))
HOME = ((0, 9, 1.75), (0, -6.6, 2.5)); T1, T2 = EV["train1"], EV["train2"]
SHOTS = [(0, [(0, *HOME), (T1, (0, 9.5, 1.3), (0, -4.6, 2.1))], 32),
    (T1, [(T1, (TX - 1.5, 0, 3.5), (TX + 1.5, -16.5, 1.5)), (EV["cold"], (TX + 1.5, 0, 3.6), (TX + 3, -15.5, 1.5))], 36),
    (EV["cold"], [(EV["cold"], (.6, 6, -.2), (-1.8, -3.0, 1.6)), (EV["drain"], (.4, 7, -.2), (-1.0, -2.6, 1.35)), (EV["drain"] + 1.4, (0, 10, .6), (0, -4.5, 3.3)), (EV["show"], (0, 13, 1.0), (0, -2.0, 3.0))], 34),
    (EV["show"], [(EV["show"], (0, 20, 1.9), (0, 5.5, 1.5)), (T2, (0, 21, 2.2), (0, 9.2, 1.5))], 40),
    (T2, [(T2, (TX, -2, 3.2), (TX - 2.5, -15.5, 2.2)), (EV["hall"], (TX, -2, 3.1), (TX - .5, -13.8, 2.1))], 40),
    (EV["hall"], [(EV["hall"], (0, 14, 1.6), (0, -4.5, 3.0)), (EV["drop"] + .55, (0, 17, 1.7), (0, -1.0, 2.6))], 36),
    (EV["drop"] + .55, [(EV["drop"] + .55, (0, 8.8, 1.7), (0, -7.2, 2.55)), (END, *HOME)], 32)]
def update(t):
    settime(t); shot(t, SHOTS); E = lambda a, u=.6: ease(t, a, u)
    outside = T1 <= t < EV["cold"] or T2 <= t < EV["hall"]; pool = t < EV["show"] or t >= EV["drop"] + .55; theater = not pool
    dr = 1. if theater else E(EV["drain"], 1.5) if t < EV["show"] else 0.; lvl = -.3 - 1.8 * dr; wat.location = (0, 0, lvl); wat.hide_render = dr > .985
    th = theater; lit = 1.0 if theater else .6 * E(EV["turn"], .5) if t < EV["show"] else 0
    cold = E(EV["cold"] - .01, .01) * (1 - E(EV["drain"] + .5, .8)) if t < EV["show"] else 0
    setval(skyw=.15 * math.sin(2 * math.pi * t / END), wet=1 - dr, lit=lit, train=1.)
    buoy.location = (1.15 + .25 * math.sin(t * .4), 4.4 + .3 * math.sin(t * .3), lvl + .05 + .02 * math.sin(t * 1.7)); buoy.rotation_euler = (.03 * math.sin(t * 1.4), .03 * math.sin(t * 1.1 + 1), .25 * math.sin(t * .3)); buoy.hide_render = dr > .6
    for o, x, y, p in lv: o.location = (x + .12 * math.sin(t * .4 + p), y + .1 * math.sin(t * .3 + p), lvl + .015); o.rotation_euler = (0, 0, p + .2 * math.sin(t * .3 + p)); o.hide_render = dr > .6
    for j, e in enumerate(seats):
        k = 1. if theater else back(t, EV["seats"] + j * .13, .4) if t < EV["show"] else 0; e.location.z = FLOORZ - 1.6 * (1 - k); on = k > .02; hide([o for o in e.children if o.type == "MESH"], not on)
    ppl = EV["hall"] <= t < EV["drop"] + .55; some = EV["show"] <= t < T2
    for e, j, i in heads: hide(e.children, not (ppl or some)); e.rotation_euler = (0, .04 * math.sin(t * 1.5 + i * 2 + j), 0)
    k = 1. if theater else E(EV["turn"], .9) if t < EV["show"] else 0                    # 戸が左右に開いて舞台になる
    for i, e in enumerate(doors): q_ = -1 if i < 4 else 1; n = (3 - i) if i < 4 else (i - 4); e.location.x = q_ * (SW / 4) * (n + .5) + q_ * k * (SW - (SW / 4) * n) ; e.location.y = END_Y + .2 + .1 * n * k
    plate.location.z = SH + .15; hide(plate.children, k > .5); hide(tree_objs(stage), k < .01)
    op = E(EV["open"], 1.3) if theater else 0
    for e, q_ in zip(cur, (-1, 1)): e.scale = (1 - .8 * op, 1, 1); e.location.x = q_ * (SW / 2 + .8 * op * SW / 2)
    peach.location = (.5 * math.sin(t * 1.1), END_Y + 2.0, 1.95 + .09 * math.sin(t * 2.4)); peach.rotation_euler = (0, .12 * math.sin(t * 1.3), 0)
    for i, e in enumerate(waves): e.location.x = .22 * math.sin(t * 1.5 + i * 2)
    for o, x, y, p, v in pet: z = 5.4 - ((t * v + p) % 7.); o.hide_render = not theater or z < -.9 or op < .3; o.location = (x + .4 * math.sin(t * 1.2 + p), y, z); o.rotation_euler = (t * 2 + p, t * 1.4 + p, p)
    z = 11.; 
    if t >= EV["drop"]: z = 11 * (1 - E(EV["drop"], .5)) if t < EV["rise"] else 11 * E(EV["rise"], END - EV["rise"] - .25) ** 1.2
    front.location = (0, 0, z); hide(tree_objs(front), t < EV["drop"] or z > 10.9); kl.energy = 0; f_ = 50 / cd.lens; near.scale = (.15 * f_, .14, .15 * f_)
    second = t >= T2; train.location.x = (-15 + 11.0 * (1 - math.exp(-(t - T2) * .95)) * 1.42) if second else (-11 + (t - T1) * 5.2)
    hide([o for e in few for o in e.children], second); hide([o for e in many for o in e.children], not second); hide(tree_objs(plat), not second)
    for i, e in enumerate(wait): e.location.z = 1.4 + .03 * abs(math.sin(t * 3 + i))
    su.energy = 4.0 if outside else 7.0 if pool else 1.2; bg.inputs[1].default_value = .95 if outside else 1.35 if pool else .55; fill.energy = 0 if outside else (1100 if pool else 420); fill.color = (.62, .8, 1) if cold > .5 else (1, .88, .74)
    if t >= EV["drop"] + .55: k = E(EV["drop"] + .55, .7); su.energy = 1.2 + 5.8 * k; fill.energy = 420 + 680 * k; bg.inputs[1].default_value = .55 + .8 * k     # 幕の裏で少しずつ明るく
    if cold > 0: su.energy = 7.0 - 6 * cold; bg.inputs[1].default_value = 1.35 - .6 * cold; fill.energy = 1100 - 500 * cold
    sp1.energy = sp2.energy = 260 * lit; tl.energy = 500 if outside else 0
run(update, {}, samples=int(os.environ.get("SPP", 6)), bounces=3, transparent=6)
