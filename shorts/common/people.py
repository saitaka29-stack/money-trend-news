"""漫画風3Dの人物と、よく使う動き（manga.py の上に作る）"""
from manga import *
sin, cos, pi = math.sin, math.cos, math.pi
def one(fn): r = rig(empty()); fn(r); return r
beat = lambda t, a=.05, p=.42: a * abs(sin(t * pi / p))
def slam(t, a, h=6): return h * (1 - ease(t, a - .16, .16)) if t < a else 0
def squash(t, a): x = t - a; return .28 * math.exp(-x * 9) * cos(x * 26) if x > 0 else 0
def jolt(t, a, k=.03): x = t - a; return k * sin(x * 45) * math.exp(-x * 7) if x > 0 else 0
def limbs(parent, sh, col, hand, r=.095, hr=.15):
    """腕2本。sh=肩の位置（右側）。pose(左手, 右手) で動かす"""
    arms = [tube([(0, 0, 0), (0, 0, -1)], r, col, parent, .02) for _ in (0, 1)]; hands = [ball(hr, (0, 0, 0), hand, parent, seg=18) for _ in (0, 1)]
    def pose(L, R):
        for q, a, h, p in zip((-1, 1), arms, hands, (L, R)):
            s = Vector((q * sh[0], sh[1], sh[2])); v = Vector(p) - s; a.location = s; a.rotation_euler = v.to_track_quat("-Z", "Y").to_euler(); a.scale = (1, 1, max(.01, v.length)); h.location = p
    return pose
def person(shirt, hair, style="spiky", skin="FFD2A6", glasses=False, phones=False, collar=None):
    """style: spiky つんつん / side 七三 / bob おかっぱ / bun おだんご"""
    r = rig(empty()); b = empty((0, 0, 0), r); sk, sh, hm = mat(skin), mat(shirt), mat(hair)
    ball(.46, (0, 0, .62), sh, b, (1, .82, 1.12), 28); h = empty((0, 0, 1.45), b); ball(.56, (0, 0, .02), sk, h, (1, .95, .95), 48)
    ball(.6, (0, .11, .1), hm, h, (1.02, .95, 1), 48)
    if collar: [setattr(prism([(-.02, .16), (.24, .16), (.05, -.1)] if q > 0 else [(-.24, .16), (.02, .16), (-.05, -.1)], .06, (0, -.36, .9), mat(collar), b, 0), "rotation_euler", (-.35, 0, 0)) for q in (-1, 1)]
    if style in ("spiky", "bun"):
        for i in range(7): a = -1.15 + i * .383; prism([(-.17, 0), (.17, 0), (.05, -.33 - .07 * (i % 2))], .12, (.55 * sin(a), -.5 * cos(a) + .02, .47 - .03 * abs(i - 3)), hm, h, 0).rotation_euler = (-.42, 0, a)
    if style == "spiky": [setattr(prism([(-.13, 0), (.13, 0), (q * .16, .34)], .14, (q * .14, .05, .62), hm, h, 0), "rotation_euler", (0, q * .5, 0)) for q in (-1, 0, 1)]
    if style == "bun": ball(.27, (0, .12, .78), hm, h); tube([(-.3, .1, .72), (.3, .1, .84)], .025, mat("E8352E"), h, .012)
    if style == "side":
        for i in range(6): a = -1.1 + i * .4; prism([(-.2, .02), (.2, .06), (.2, -.16), (-.1, -.2)], .12, (.53 * sin(a), -.5 * cos(a) + .02, .47 - .02 * abs(i - 2)), hm, h, 0).rotation_euler = (-.5, 0, a)
    if style == "bob":
        for i in range(6): a = -.95 + i * .38; prism([(-.16, .05), (.16, .05), (.15, -.2), (-.15, -.2)], .12, (.55 * sin(a), -.5 * cos(a) + .02, .45), hm, h, 0).rotation_euler = (-.4, 0, a)
        for q in (-1, 1): ball(.24, (q * .53, .02, -.18), hm, h, (.62, 1.1, 1.5))
    f = Face(h, 0, -.545, -.04, 1.02, True)
    if glasses:
        for q in (-1, 1): tube([(q * .215 + .17 * cos(pi * i / 12), -.62, -.03 + .16 * sin(pi * i / 12)) for i in range(25)], .024, BLK, h)
        tube([(-.05, -.62, -.02), (.05, -.62, -.02)], .022, BLK, h)
    ph = empty((0, 0, 0), h)
    if phones:
        tube([(.62 * cos(pi * i / 20), .02, .06 + .68 * sin(pi * i / 20)) for i in range(21)], .035, mat("C9CFD8", .02), ph, .015)
        for q in (-1, 1): ball(.21, (q * .61, -.02, -.02), mat("FF7A1A"), ph, (.55, 1, 1), 20)
    pose = limbs(b, (.36, -.05, .9), sh, sk); feet = [ball(.17, (q * .2, -.05, .1), mat("3A2C33"), r, (1, 1.4, .7)) for q in (-1, 1)]; pose((-.55, -.1, .4), (.55, -.1, .4))
    return dict(r=r, b=b, h=h, f=f, pose=pose, feet=feet, ph=ph)
def walk(p, t, v=1, w=10):
    p["b"].location.z = abs(sin(t * w)) * .1 * v
    for i, f in enumerate(p["feet"]): f.location.z = .1 + .16 * max(0, sin(t * w + i * pi)) * v
def put(p, loc, k=1, rz=0): p["r"].location = loc; p["r"].scale = (k,) * 3; p["r"].rotation_euler = (0, 0, rz)
def pixel(rows, m, parent=None, c=.1, dep=.3):
    """ドット絵を立体にする（rows は # の並び）"""
    H_, W_ = len(rows), len(rows[0]); on = lambda x, y: 0 <= y < H_ and 0 <= x < W_ and rows[y][x] == "#"; vs, fs, ix = [], [], {}
    def v(x, y, d):
        if (x, y, d) not in ix: ix[(x, y, d)] = len(vs); vs.append(((x - W_ / 2) * c, (d - .5) * dep, (H_ - y) * c))
        return ix[(x, y, d)]
    for y in range(H_):
        for x in range(W_):
            if not on(x, y): continue
            a, b_ = (x, y), (x + 1, y); c_, d = (x + 1, y + 1), (x, y + 1)
            fs.append((v(*d, 0), v(*c_, 0), v(*b_, 0), v(*a, 0))); fs.append((v(*a, 1), v(*b_, 1), v(*c_, 1), v(*d, 1)))
            for (dx, dy), p, q in (((0, -1), a, b_), ((1, 0), b_, c_), ((0, 1), c_, d), ((-1, 0), d, a)):
                if not on(x + dx, y + dy): fs.append((v(*p, 0), v(*q, 0), v(*q, 1), v(*p, 1)))
    me = bpy.data.meshes.new("px"); me.from_pydata(vs, [], fs); me.update(); o = bpy.data.objects.new("px", me); sc.collection.objects.link(o)
    o = fin(o, m, parent, 0); me.shade_flat(); return o
