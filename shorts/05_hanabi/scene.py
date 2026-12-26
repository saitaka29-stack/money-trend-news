"""夏の夜の海。町の灯りとお金が花火になり、みんなの上でひらく"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../common"))
from umi import *
SH = shore(); FX = -9; GOLD, RED, BLUE, PK, GRN, WHT = "FFC36B", "FF5A4E", "6FA8FF", "FF8FC0", "8FE0A8", "FFF3DC"
WOOD = rough("6E4A36", "4E3327", 2, .3); MATR = rough("B03A32", "9A2F2B", 6, .15, .9)
def lantern(s, k=1, parent=None, on=1.):
    """名前入りの提灯"""
    g = empty(parent=parent); im = Image.new("RGBA", (256, 256), "#FFD9A0"); d = ImageDraw.Draw(im)
    for y in range(0, 256, 18): d.line((0, y, 256, y), fill="#E8B477", width=2)
    n = len(s); z = 74 if n > 2 else 92
    for i, c in enumerate(s): d.text((128, 128 + (i - (n - 1) / 2) * z), c, font=mincho("", z), fill="#6B2320", anchor="mm")
    m = picmat(im, "lt" + "".join(f"{ord(c):x}" for c in s) + f"{rnd.random():.4f}"[2:], .8 * on); vs, fs, uv = [], [], []; nu, nv = 24, 14
    for j in range(nv + 1):
        v = j / nv; z_ = (v - .5) * .62; r = .27 * (1 - (2 * abs(v - .5)) ** 3.2 * .45) + .007 * (j % 2)
        for i in range(nu + 1): a = math.pi * 2 * i / nu; vs.append((-math.sin(a) * r, math.cos(a) * r, z_)); uv.append((i / nu * 2 - .5, v))
    for j in range(nv):
        for i in range(nu): a = j * (nu + 1) + i; fs.append((a, a + 1, a + nu + 2, a + nu + 1))
    me = bpy.data.meshes.new("l"); me.from_pydata(vs, [], fs); l = me.uv_layers.new()
    for lp in me.loops: l.data[lp.index].uv = uv[lp.vertex_index]
    me.materials.append(m); me.shade_smooth(); o = bpy.data.objects.new("l", me); sc.collection.objects.link(o); o.parent = g
    for z_ in (-.33, .33): cyl(.17, .06, (0, 0, z_), mat("2A1D1A", .5), g, .01, v=24)
    g.scale = (k,) * 3; return g, m
# 場面1と7：ふたりと花火
G0 = empty(); friend(-.36, 5.6, 1.5, parent=G0, lean=.05); friend(.36, 5.6, 1.5, "3A2A22", False, False, G0, -.05); box((9, 1.2, 1.3), (0, 5.5, .8), WALLM, G0, .05)
F0 = Fireworks([(.12, 0, 90, 47, 21, GOLD, RED), (1.35, -15, 100, 38, 13, PK, WHT), (2.1, 14, 95, 52, 15, BLUE, WHT), (3.0, -4, 90, 44, 18, GOLD, GRN)], parent=G0, dx=FX)
s6 = S[6]; F6 = Fireworks([(s6 + .15, -12, 95, 42, 14, PK, WHT), (s6 + .75, 13, 95, 50, 15, BLUE, GOLD), (s6 + 1.5, 0, 90, 38, 15, GRN, WHT), (s6 + 2.3, -15, 100, 54, 13, GOLD, RED), (s6 + 3.0, 15, 95, 40, 14, PK, GOLD),
    (s6 + 3.7, 0, 90, 48, 23, GOLD, RED), (s6 + 4.4, -14, 100, 36, 12, BLUE, WHT), (s6 + 4.6, 14, 100, 56, 12, WHT, PK)], parent=G0, dx=FX)
lamp((-1.2, 3.2, 3.6), 32, (1, .72, .5), .5, G0)
# 場面2：町の会社の提灯と花火玉
G1 = empty(); SHOP = []
for i, s in enumerate(["酒屋", "米屋", "魚屋", "花屋", "工務店", "温泉", "菓子屋", "薬局"]):
    x = (-1.75, 1.7, -.85, .95, -2.1, 2.2, -1.1, 1.05)[i]; y = 7.5 + (i // 2) * 1.5; g, m = lantern(s, 1.25, G1); g.location = (x, y, .62); box((.75, .75, .14), (x, y, .02), WOOD, G1, .02); SHOP.append((g, x, y))
BALL = empty((0, 11, 4.6), G1); ball(.85, (0, 0, 0), rough("9C7850", "7E5C3A", 3, .25, .85), BALL, seg=40)
for a in (0, 1.05, 2.1):
    b = cyl(.862, .1, (0, 0, 0), rough("C9A878", "B08E5E", 3, .2, .85), BALL, .0, (math.pi / 2, 0, a), 48)
card(.62, 1.15, picmat(sign("協賛", .62, 1.15, "#8C2A22", "#F7ECD2", True, .75), "kyo", .35), BALL, (0, -.9, 0)); CO1 = [coin(.17, G1) for _ in range(32)]
L1 = lamp((0, 8, 3), 60, (1, .7, .4), .6, G1)
# 場面3：積み上がる費用
G2 = empty(); STK = []
box((4.4, 1.7, .22), (0, 9, .12), WOOD, G2, .03)
for i, (s, n) in enumerate((("警備", 24), ("人手", 17), ("火薬", 13))):
    x = (i - 1) * 1.38; STK.append([]); rr = random.Random(i)
    for k in range(n): c = cyl(.46, .115, (x + rr.uniform(-.03, .03), 9.1 + rr.uniform(-.03, .03), 0), COIN if k % 2 else mat("D9A03E", .3, metal=.85), G2, .02, v=36); STK[-1].append(c)
    card(.95, .42, picmat(sign(s, .95, .42, "#5A2A20", "#F7ECD2"), "cs" + str(i), .4), G2, (x, 8.35, .47)).rotation_euler.x = -.12
L2 = lamp((-2, 5, 4), 130, (1, .75, .5), .6, G2)
# 場面4：10のうち8
G3 = empty(); SEAT = []
for i in range(10):
    x = -1.35 if i % 2 == 0 else 1.35; y = 6.8 + (i // 2) * 3.1; g = empty((x, y, 0), G3); box((1.9, 1.7, .2), (0, 0, .15), WOOD, g, .03); box((1.72, 1.52, .05), (0, 0, .27), MATR, g, .01)
    for q in (-.4, .4): box((.5, .5, .1), (q, .1, .34), rough("E8D3A8", "D8BF90", 6, .1, .9), g, .04)
    cyl(.03, 1.5, (.8, .65, .95), mat("2A1D1A", .5), g, 0, v=8); l, m = lantern("席", .85, g, .02); l.location = (.8, .58, 1.55); SEAT.append((g, m, lamp((.5, 0, 1.3), 0, (1, .68, .38), .3, g)))
# 場面5：いちばん高い席
G4 = empty(); P4 = empty((0, 9, 0), G4); box((4.2, 3.2, .3), (0, 0, .2), WOOD, P4, .04); box((3.8, 2.8, .05), (0, 0, .37), MATR, P4, .01)
for q in (-.72, .72): box((1.15, 1.0, .34), (q, .1, .58), rough("F1E4CC", "E2D2B4", 5, .12, .9), P4, .12); box((1.15, .26, .95), (q, -.45, .85), rough("F1E4CC", "E2D2B4", 5, .12, .9), P4, .1)
cyl(.035, 3.1, (0, .9, 1.9), mat("3A2620", .5), P4, 0, v=10); bpy.ops.mesh.primitive_cone_add(radius1=1.75, radius2=.05, depth=.55, location=(0, .9, 3.35), vertices=28); u_ = bpy.context.object; u_.data.materials.append(rough("C8403A", "B23430", 2, .08, .7)); u_.parent = P4
for q in (-1, 1): l, m = lantern("特等", 1.15, P4); l.location = (q * 1.75, -1.1, 1.3); cyl(.035, 1.9, (q * 1.75, -.95, 1.2), mat("2A1D1A", .5), P4, 0, v=8)
L4 = lamp((0, -2.2, 2.4), 90, (1, .72, .42), .5, P4); s4 = S[4]; F4 = Fireworks([(s4 + .5, -9, 95, 45, 15, GOLD, RED), (s4 + 1.75, 8, 95, 50, 18, GOLD, WHT)], parent=G4, dx=FX)
# 場面6：無料の場所のみんな
G5 = empty(); box((14, 1.2, 1.5), (0, 8, .75), WALLM, G5, .05)
lamp((-1.5, 4.8, 4.2), 60, (1, .72, .5), .6, G5)
HAIR = ("2A1E1C", "3A2A22", "4A3A34", "1E1818"); rr = random.Random(2)
for i in range(8): friend(-2.6 + i * .74 + rr.uniform(-.06, .06), 8.1, 1.6 + rr.uniform(-.05, .0), HAIR[i % 4], i % 3 != 1, i % 3 == 0, G5, rr.uniform(-.06, .06))
s5 = S[5]; F5 = Fireworks([(s5 + 1.45, 0, 90, 50, 22, GOLD, RED), (s5 + 2.3, -14, 95, 40, 13, PK, WHT), (s5 + 2.9, 14, 95, 42, 14, BLUE, WHT)], parent=G5, dx=FX); CO5 = [coin(.2, G5, glow("FFC860", 1.3)) for _ in range(26)]
json.dump(dict(cuts=[S[i] - .12 for i in range(1, 7)], boom=[q[0] for F in (F0, F4, F5, F6) for q in F.shells], coin1=S[1] + .3, stack=S[2] + .3, seat=S[3] + 2.0, coin5=S[5] + .05), open(f"{W}/events.json", "w")); json.dump({}, open(f"{W}/anchors.json", "w"))
SHT = Shots([(0, ("sh", "0"), ((0, 17, 4.1), (0, -.6, 2.55)), ((0, 17, 4.2), (0, .5, 2.55)), 30),
    (S[1] - .12, ("sh", "1"), ((0, 11, 2.7), (-1.0, -.6, 1.8)), ((0, 11, 3.1), (.5, .3, 1.9)), 32),
    (S[2] - .12, ("sh", "2"), ((0, 9, 1.9), (1.3, .6, 1.6)), ((0, 9, 2.3), (-.7, 0, 2.1)), 32),
    (S[3] - .12, ("sh", "3"), ((0, 14, 1.5), (0, -2.2, 4.3)), ((0, 14, 1.8), (0, -.8, 4.9)), 30),
    (S[4] - .12, ("sh", "4"), ((0, 9, 2.8), (1.2, .2, 1.8)), ((0, 9, 3.0), (-.2, 1.2, 2.0)), 30),
    (S[5] - .12, ("sh", "5"), ((0, 18, 5.0), (.6, .2, 2.7)), ((0, 18, 5.4), (-.2, 1.0, 2.8)), 28),
    (S[6] - .12, ("sh", "0"), ((0, 17, 4.2), (0, .4, 2.55)), ((0, 17, 4.1), (0, -.6, 2.55)), 30)],
    {"sh": SH, "0": G0, "1": G1, "2": G2, "3": G3, "4": G4, "5": G5})
def update(t):
    i, u, dt = SHT.set(t); tick(t, [1., .55, .5, .62, .9, 1., 1.][i])
    F0.o.hide_render = i != 0; F6.o.hide_render = i != 6; F0.l.hide_render = i != 0; F6.l.hide_render = i != 6
    if i == 0: F0.set(t)
    if i == 6: F6.set(t)
    if i == 1:
        BALL.rotation_euler = (0, 0, .25 * math.sin(t * .9)); BALL.location.z = 4.6 + .07 * math.sin(t * 1.6); BALL.scale = (1 + .12 * ease(t, S[1] + .8, 2.2),) * 3
        for k, (g, x, y) in enumerate(SHOP): g.location.z = .62 + .03 * math.sin(t * 1.5 + k)
        for k, c in enumerate(CO1):
            g, x, y = SHOP[k % 8]; e = cl((t - S[1] - .25 - k * .07) / 1.1); a, b = Vector((x, y - .1, 1.2)), Vector((0, 10.6, 4.4)); p = a.lerp(b, e * e * (3 - 2 * e)) + Vector((x * .5 * math.sin(math.pi * e), 0, .7 * math.sin(math.pi * e)))
            c.location = p if 0 < e < 1 else HIDE; c.rotation_euler.z = t * 5 + k
    if i == 2:
        for q, st_ in enumerate(STK):
            for k, c in enumerate(st_): a = S[2] + .15 + q * .12 + k * .095; e = cl((t - a) / .22) if k > 3 else 1; c.location.z = .3 + k * .117 + (1 - e * e) * 1.6 if e > 0 else -60
    if i == 3:
        for k, (g, m, l) in enumerate(SEAT):
            on = ease(t, S[3] + 1.75 + k * .17, .15) if k < 8 else 0; setpic(m, .03 + .95 * on); l.data.energy = 26 * on; g.location.z = .03 * math.sin(t * 1.4 + k) + hop(t, S[3] + 1.75 + k * .17, .3, .12) * (k < 8)
    if i == 4: F4.set(t)
    if i == 5:
        F5.set(t)
        for k, c in enumerate(CO5): e = cl((t - S[5] - k * .035) / 1.0); r = random.Random(k); c.location = Vector((2.6 + r.uniform(-.5, .5), 8.6, 1.9)).lerp(Vector((r.uniform(-.6, .6), 26, 13.5)), e * e) + Vector((.8 * math.sin(math.pi * e), 0, 0)) if 0 < e < 1 else HIDE; c.rotation_euler.z = t * 6 + k
go(update)
