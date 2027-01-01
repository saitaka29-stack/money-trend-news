"""漫画ショートの部品その8（63〜65で使用）：海賊、宝箱、契約書、銀貨の山、波、海賊船、石のお金、海の中、球根、チューリップ、風車、天びん"""
from comic_world import *
SILV, SILD, WOOD, WOODD = "DCE4F0", "A9B6CC", "B9763C", "7A4A26"
def setp(o, loc, k=1, rot=0, turn=0, tilt=0): o.location = loc; o.scale = (max(.001, k),) * 3; o.rotation_euler = (tilt, rot, turn); return o
def copies(me, n):
    r = []
    for _ in range(n): o = bpy.data.objects.new("i", me); sc.collection.objects.link(o); o.location = HIDE; r.append(o)
    return r
def coin_mesh(a=SILV, b=SILD): return joined([cyl(.3, .1, (0, 0, 0), M(a), v=20), cyl(.19, .13, (0, 0, 0), M(b), v=16)])
def planks(x, c="C98A4B", d="8F5A2E", n=9):
    """木の甲板"""
    floor(x, c); [box((.07, 13, .02), (x + (i - n / 2 + .5) * 1.5, -2.5, .01), M(d), bevel=0) for i in range(n)]
def rail(x, y=2.2):
    box((16, .3, .3), (x, y, 1.75), M(WOODD), bevel=.06); [cyl(.13, 1.7, (x - 7 + i * 1.0, y, .85), M(WOOD), v=14) for i in range(15)]
def skull(parent, loc, k=1, bones=True):
    e = empty(loc, parent); e.scale = (k,) * 3; w, i = M("FFFFFF"), M("1A1420"); ball(.3, (0, 0, .08), w, e, (1, .35, .9), 20); box((.3, .16, .2), (0, 0, -.2), w, e, .05); [ball(.085, (q * .12, -.1, .06), i, e, (1, .5, 1.1), 12) for q in (-1, 1)]
    if bones:
        for q in (-1, 1): line([(-.45 * q, .04, -.42), (.45 * q, .04, .0 - .02)], .05, w, e)
    return e

# ---------- 海賊 ----------
class Pirate(Shock):
    """cap=True は船長帽、それ以外はバンダナ。hk=True で右手（画面の左側）がフック"""
    def __init__(s, i, cap=False, beard=False, patch=False, band="E0483C"):
        super().__init__(i); b = s.b; s.hkon = False; k = M("2A2438")
        if cap:
            prism([(-.98, .1), (-.5, -.12), (.5, -.12), (.98, .1), (.72, .42), (.3, .74), (-.3, .74), (-.72, .42)], .3, (0, -.28, 1.98), k, b, .08); ball(.5, (0, .1, 1.98), k, b, (1, .9, .8)); line([(-.95, -.46, 2.1), (-.5, -.46, 1.9), (.5, -.46, 1.9), (.95, -.46, 2.1)], .05, M("FFD23F"), b); skull(b, (0, -.48, 2.36), .72, False)
        else:
            ball(.56, (0, .02, 1.66), M(band), b, (1.0, .98, .72), 28); [ball(.13, (.5 + .1 * j, .15, 1.68 - .2 * j), M(band), b, (1, .6, 1.4), 12) for j in (0, 1)]; [ball(.055, (x, -.5 + abs(x) * .18, 1.82), M("FFFFFF"), b, seg=10) for x in (-.24, 0, .24)]
        if beard: [ball(.17, (x, -.34, z), M(HR[i % 6]), b, seg=14) for x, z in ((-.38, 1.18), (-.2, 1.02), (0, .96), (.2, 1.02), (.38, 1.18))]
        if patch: ball(.15, (.235, -.47, 1.45), k, b, (1.1, .5, 1.1), 18); line([(.05, -.42, 1.62), (.235, -.53, 1.5), (.5, -.25, 1.38)], .03, k, b)
        box((1.0, .9, .13), (0, 0, .5), k, b, .04); box((.24, .1, .2), (0, -.45, .5), M("FFD23F"), b, .02)
        e = s.hk = empty(HIDE, b); cyl(.17, .2, (0, 0, 0), k, e, .03); line([(0, 0, .1), (0, 0, .24)] + [(.15 - .15 * math.cos(a), 0, .24 + .16 * math.sin(a)) for a in [math.pi * j / 10 * 1.42 for j in range(1, 11)]], .055, M(SILV), e)
    def go(s, loc, t, mode="", hook=None, **k):
        if hook is not None: s.hkon = hook
        super().go(loc, t, mode, **k); s.h[0].hide_render = s.hkon; h = s.h[0].location; s.hk.location = (h.x, h.y, h.z) if s.hkon else HIDE; s.hk.scale = (1.35,) * 3; return s
class Chest:
    """顔つきの宝箱。op=0 閉じる、1 開く"""
    def __init__(s):
        s.o = empty(); b = s.b = empty((0, 0, 0), s.o); w, d, g = M(WOOD), M(WOODD), M("FFD23F"); box((3.2, 1.9, 1.5), (0, 0, .75), w, b, .08); [box((.28, 1.98, 1.56), (q * 1.35, 0, .76), g, b, .04) for q in (-1, 1)]; box((3.26, 1.96, .16), (0, 0, .1), d, b, .03)
        s.l = empty((0, .92, 1.5), b); L = []
        pts = [(1.0 * math.cos(math.pi * j / 10), .85 * math.sin(math.pi * j / 10)) for j in range(11)]
        for x, wd_, m, k in ((0, 3.2, w, 1), (-1.35, .28, g, 1.05), (1.35, .28, g, 1.05)):
            p = prism([(a * .95 * k, z * k) for a, z in pts], wd_, (x, -.92, 0), m, s.l, .05); p.rotation_euler = (0, 0, math.pi / 2)
        box((.5, .14, .5), (0, -1.9, .05), g, s.l, .06)
        s.g = [ball(.5, (x, y, 1.45), g, b, (1, .9, .55), 16) for x in (-1, -.35, .35, 1) for y in (-.45, .3)] + [ball(.16, (x, -.7, 1.72), M(c), b, seg=10) for x, c in ((-.8, "FF4D6D"), (.2, "3A86FF"), (.9, "2EC4B6"))]; s.f = SFace(b, 0, -.97, .78, 1.7)
    def put(s, loc, t, mode="", op=0, k=1, sq=0, rot=0): s.o.location = loc; s.o.scale = (k * (1 + sq * .5), k, k * (1 - sq)); s.o.rotation_euler = (0, rot, 0); s.l.rotation_euler = (-1.9 * op, 0, 0); [setattr(o, "hide_render", op < .05) for o in s.g]; s.f.set(t, mode)
class Scroll:
    """羊皮紙の契約書。文字は direct.py で描く（rows() が題と各行の左右の位置を返す）"""
    def __init__(s, n, w=4.2, h=4.6):
        s.o = empty(); s.n, s.w, s.h = n, w, h; p, d = M("F8E3B0"), M("D9B777"); box((w, .12, h), (0, 0, 0), p, s.o, .03); [cyl(.24, w + .5, (0, -.05, q * h / 2), d, s.o, .05, (0, math.pi / 2, 0)) for q in (-1, 1)]; [ball(.2, (x * (w / 2 + .3), -.05, q * h / 2), M(WOODD), s.o, seg=14) for q in (-1, 1) for x in (-1, 1)]
        s.st = empty((w * .36, -.14, h / 2 - .75), s.o); cyl(.36, .08, (0, 0, 0), M("D8324A"), s.st, .03, (math.pi / 2, 0, 0)); skull(s.st, (0, -.08, 0), .75, False)
    def put(s, loc, k=1): setp(s.o, loc, k); s.p = (loc, k)
    def rows(s):
        (x, y, z), k = s.p; f = lambda a, b: (x + a * k, y - .1, z + b * k); d = {"ti": f(-.3, s.h / 2 - .75)}
        for j in range(s.n): q = s.h / 2 - 1.55 - j * (s.h - 2.0) / max(1, s.n - .4); d[f"l{j}"] = f(-s.w * .24, q); d[f"r{j}"] = f(s.w * .2, q)
        return d
class Pile:
    """コインの山。g=0〜1 で高くなる"""
    def __init__(s, R_=2.9, H=3.0, n=230, a=SILV, b=SILD):
        s.o = empty(); s.c = []; s.H = H; cone(R_ * .97, .5, H * .95, (0, 0, H * .46), M(b), s.o, 40, .1); me = coin_mesh(a, b); rnd = random.Random(8)
        for o in copies(me, n): q = rnd.uniform(0, 2 * math.pi); u = math.sqrt(rnd.uniform(.02, 1)); r = R_ * u; o.parent = s.o; o.location = (r * math.cos(q), r * math.sin(q), .12 + H * (1 - u) * .97); o.rotation_euler = (rnd.uniform(-.7, 1.2), rnd.uniform(-.8, .8), q); o.scale = (1.15,) * 3
    def put(s, loc, g=1): s.o.location = loc if g > .02 else HIDE; s.o.scale = (.55 + .45 * g, .55 + .45 * g, max(.02, g))
def sack(c="C9A06A", label=None):
    e = empty(); m = M(c); ball(.62, (0, 0, .55), m, e, (1, .85, .92), 24); cone(.2, .42, .4, (0, 0, 1.2), m, e, 20, .03); torus(.2, .06, (0, 0, 1.06), M("E0483C"), e, (0, 0, 0)); cyl(.28, .08, (0, -.53, .58), M("FFD23F"), e, .02, (math.pi / 2, 0, 0))
    return e
class Cannon:
    def __init__(s):
        s.o = empty(); k = M("3A3550"); s.g = empty((0, 0, .95), s.o); c = cone(.58, .42, 2.3, (-.5, 0, 0), k, s.g, 30, .05); c.rotation_euler = (0, -math.pi / 2, 0); ball(.58, (.65, 0, 0), k, s.g, seg=24); torus(.46, .1, (-1.62, 0, 0), M("5B5478"), s.g, (0, math.pi / 2, 0)); ball(.16, (1.28, 0, 0), k, s.g, seg=12); box((1.7, 1.0, .4), (.2, 0, .5), M(WOOD), s.o, .06); [cyl(.42, .2, (x, y, .42), M(WOODD), s.o, .03, (math.pi / 2, 0, 0)) for x in (-.4, .8) for y in (-.6, .6)]
    def put(s, loc, kick=0, k=1): setp(s.o, (loc[0] + .5 * kick, loc[1], loc[2]), k); s.g.rotation_euler = (0, .12 + .2 * kick, 0)
# ---------- 海 ----------
class Sea:
    """波の帯。時刻で横に流れる"""
    def __init__(s, x, ys=(1.5, -.2, -1.9, -3.6), cs=("2F86D6", "3F9CE6", "59B4F2", "8AD0FA"), z=0, a=.28, step=-.28):
        s.x = x; s.w = []
        for i, (y, c) in enumerate(zip(ys, cs)):
            n = 112; L = 16; pts = [(-L / 2, -6), (L / 2, -6)] + [(L / 2 - L * j / n, a * math.sin((L / 2 - L * j / n) * math.pi) ) for j in range(n + 1)]; s.w.append((prism(pts, .5, (x, y, z + step * i), M(c), None, 0), y, z + step * i))
    def put(s, t, v=1.2, rough=1):
        for i, (o, y, z) in enumerate(s.w): o.location = (s.x + ((t * v * (1 if i % 2 else -1) + i * .6) % 2) - 1, y, z + .12 * rough * math.sin(t * 3 + i * 1.3)); o.scale = (1, 1, rough) if rough != 1 else (1, 1, 1)
class PShip:
    """海賊船（横向き、顔つき）"""
    def __init__(s, c="8A4B2A", sail="FFF4DC"):
        s.o = empty(); b = s.b = empty((0, 0, 0), s.o); m, d, g = M(c), M("5E3018"), M("FFD23F"); prism([(-2.3, 0), (2.0, 0), (2.9, 1.75), (2.0, 1.5), (-1.3, 1.5), (-1.5, 2.3), (-2.8, 2.3)], 1.6, (0, 0, 0), m, b, .1); line([(-2.62, -.83, 1.5), (-1.4, -.83, 1.42), (2.0, -.83, 1.4), (2.75, -.83, 1.55)], .07, g, b); cyl(.1, 1.7, (3.2, 0, 2.0), d, b, 0, (0, 1.05, 0))
        for x, h in ((-.9, 5.2), (1.1, 4.6)): cyl(.11, h, (x, 0, 1.4 + h / 2), d, b, 0)
        prism([(-1.25, 0), (1.25, 0), (1.05, 1.0), (1.2, 2.1), (-1.2, 2.1), (-1.05, 1.0)], .1, (-.9, -.25, 2.7), M(sail), b, .03); prism([(-1.0, 0), (1.0, 0), (.85, .8), (.95, 1.7), (-.95, 1.7), (-.85, .8)], .1, (1.15, -.3, 2.6), M(sail), b, .03); skull(b, (-.9, -.36, 3.85), 1.5); prism([(0, 0), (1.3, .25), (0, .6)], .06, (-.9, 0, 6.1), M("E0483C"), b, .01)
        for x in (-1.9, 1.75): cyl(.24, .14, (x, -.82, .85), M("2A2438"), b, .02, (math.pi / 2, 0, 0), 20)
        s.f = SFace(b, .05, -.84, .78, 1.9, M(INKW))
    def put(s, loc, t, mode="", k=1, rock=.06, turn=0): s.o.location = (loc[0], loc[1], loc[2] + 1.5 * rock * math.sin(t * 4)); s.o.scale = (k,) * 3; s.o.rotation_euler = (0, rock * math.sin(t * 3), turn); s.f.set(t, mode)
def bolt(c="FFE03A"): e = empty(); prism([(.1, 2.6), (-.75, .9), (-.1, 1.0), (-.5, -.9), (.75, 1.35), (.12, 1.25), (.75, 2.6)], .15, (0, 0, 0), M(c), e, .02); return e
def splash(n=10):
    return [ball(.2 + .06 * (i % 3), HIDE, M("DDF3FF" if i % 2 else "8AD0FA"), seg=14) for i in range(n)]
def dosplash(L, t, t0, p, k=1):
    for i, o in enumerate(L):
        u = t - t0; q = (i / (len(L) - 1) - .5) * 2; z = p[2] + (7.5 - 2.5 * abs(q)) * k * u - 9 * u * u; o.location = (p[0] + q * 3.4 * k * u, p[1] - .5 * (i % 2), z) if 0 < u < 1.1 and z > p[2] - .5 else HIDE
# ---------- 石のお金・海の中 ----------
def ring(R_, r, d, m, parent, n=60, wob=.03):
    vs, fs = [], []
    for j in range(n):
        q = 2 * math.pi * j / n; w = 1 + wob * (.5 * math.sin(q * 2 + 1) + .5 * math.sin(q * 5) + .3 * math.sin(q * 9)); c, s_ = math.cos(q), math.sin(q)
        vs += [(R_ * w * c, -d / 2, R_ * w * s_), (R_ * w * c, d / 2, R_ * w * s_), (r * c, d / 2, r * s_), (r * c, -d / 2, r * s_)]
    for j in range(n):
        a, b = 4 * j, 4 * ((j + 1) % n); fs += [(a, b, b + 1, a + 1), (a + 1, b + 1, b + 2, a + 2), (a + 2, b + 2, b + 3, a + 3), (a + 3, b + 3, b, a)]
    me = bpy.data.meshes.new("r"); me.from_pydata(vs, [], fs); me.update(); o = bpy.data.objects.new("r", me); sc.collection.objects.link(o); return fin(o, m, parent, .1)
class Stone(Thing):
    """まん中に穴のあいた石のお金"""
    def __init__(s, c="C9C2B4", d="A39B8C"):
        m = M(c); s.base(1.55, m, hz=1.3, r=.2, fx=.5); b = s.b; e = empty((0, 0, 1.62), b); ring(1.6, .34, .6, m, e); s.f = SFace(b, 0, -.34, .98, 1.75)
        [ball(r, (x, -.3, z), M(d), b, (1.3, .15, .8), 14) for r, x, z in ((.13, -1.0, 2.2), (.1, .95, 2.35), (.14, .25, 2.75), (.09, -.4, 2.6), (.1, 1.2, 1.5))]
class Under:
    """海の底：砂、海草、魚、泡"""
    def __init__(s, x, c="F3DDA0"):
        s.x = x; floor(x, c); s.w = []
        for i, (dx, y, h, cc) in enumerate(((-3.0, .6, 9, "2FA36B"), (-2.5, 1.1, 7, "3FC27F"), (2.7, .8, 10, "2FA36B"), (3.2, .2, 6, "3FC27F"))): s.w.append([ball(.2, (x + dx, y, .2 + j * .33), M(cc), None, (.8, .5, 1.2), 12) for j in range(h)])
        [ball(r, (x + dx, y, .1), M(c_), None, (1.2, 1, .7), 18) for r, dx, y, c_ in ((.55, -2.5, -.9, "8E9BC9"), (.4, 2.5, -1.3, "A9B4DC"), (.3, 3.0, -1.1, "FF8FA0"))]
        s.fi = []
        for c_ in ("FF8A3D", "FFD23F", "FF7BAC"): e = empty(HIDE); ball(.42, (0, 0, 0), M(c_), e, (1.3, .6, .9), 20); prism([(0, 0), (.5, -.38), (.5, .38)], .12, (.42, 0, 0), M(c_), e, .03); ball(.1, (-.3, -.22, .08), M("FFFFFF"), e, seg=12); ball(.055, (-.33, -.3, .08), EYE, e, seg=10); s.fi.append(e)
        s.bu = [ball(.1 + .05 * (i % 3), HIDE, M("DDF3FF"), seg=12) for i in range(14)]
    def put(s, t, fish=True, burst=None):
        for i, w in enumerate(s.w):
            for j, o in enumerate(w): o.location.x = s.x + (-3.0, -2.5, 2.7, 3.2)[i] + .035 * j * j * .35 * math.sin(t * 2.2 + i + j * .35)
        for i, e in enumerate(s.fi): u = (t * (.9 + .25 * i) + i * 3.1) % 9 - 4.5; e.location = (s.x - u, 1.6 + .4 * i, 4.9 + .95 * i + .2 * math.sin(t * 3 + i)) if fish else HIDE
        for i, o in enumerate(s.bu):
            u = (t * .55 + i * .37) % 1; o.location = (s.x + (i * 1.7 % 6.4) - 3.2 + .15 * math.sin(t * 5 + i), .9 - (i % 3), 8.5 * u)
            if burst is not None and 0 < t - burst < .9: v = t - burst; q = (i / 13 - .5) * 2; o.location = (s.x + q * 3.2 * min(1, v * 2.2), -2, .6 + (5 - 3 * abs(q)) * v)
        return s
class Islander(Shock):
    """花の首かざりをした島の人"""
    def __init__(s, i, c="FF7BAC"): super().__init__(i); [ball(.1, (.42 * math.cos(q), .36 * math.sin(q) - .02, .98), M(c if j % 2 else "FFFFFF"), s.b, seg=10) for j, q in enumerate([2 * math.pi * k / 14 for k in range(14)])]; ball(.13, (.4, -.22, 1.9), M(c), s.b, seg=12); ball(.06, (.42, -.33, 1.92), M("FFD23F"), s.b, seg=10)
class Canoe:
    def __init__(s):
        s.o = empty(); m, d = M(WOOD), M(WOODD); prism([(-2.0, 0), (2.0, 0), (2.9, 1.2), (2.3, .85), (-2.3, .85), (-2.9, 1.2)], 1.5, (0, 0, 0), m, s.o, .08); line([(-2.4, -.8, .72), (2.4, -.8, .72)], .06, M("FFD23F"), s.o); cyl(.09, 4.6, (-1.5, .2, 3.0), d, s.o, 0); prism([(0, 0), (2.5, .3), (.1, 3.2)], .08, (-1.4, .2, 2.0), M("FFE3B0"), s.o, .02)
    def put(s, loc, t, rot=0, k=1): setp(s.o, loc, k, rot + .04 * math.sin(t * 4))
def house(x, y=1.4, k=1, c="E3A857"):
    e = empty((x, y, 0)); e.scale = (k,) * 3; box((2.2, 1.6, 1.3), (0, 0, .85), M("C98A5B"), e, .05); prism([(-1.7, 0), (1.7, 0), (0, 1.9)], 2.1, (0, 0, 1.45), M(c), e, .06); box((.7, .1, .95), (0, -.82, .7), M("5E3018"), e, .03); return e
# ---------- 球根・チューリップ ----------
def onion(b, k=1, c="D9924A", d="A9652B"):
    pts = []; m = M(c); ball(.95 * k, (0, 0, .95 * k), m, b, (1, .92, .9), 36); cone(.5 * k, .07 * k, .85 * k, (0, 0, 1.98 * k), m, b, 28, .04)
    for a in range(-2, 3):
        q = a * .5; line([((.97 * math.sin(q) * math.cos(p)) * k, (-.9 * math.cos(q) * math.cos(p)) * k, (.95 + .87 * math.sin(p)) * k) for p in [math.pi * (j / 14 - .5) * .9 for j in range(4, 15)]], .018 * k, M(d), b) if a in (-2, 2) else None
    [line([(x * k, 0, .12 * k), (x * 1.7 * k, -.1, -.1 * k)], .025 * k, M("EBD9B0"), b) for x in (-.3, -.1, .1, .3)]
class Bulb(Thing):
    """顔つきの球根。bite=True でかじりあと"""
    def __init__(s, sprout=True):
        m = M("D9924A"); s.base(.98, m, hz=.75, r=.17, fx=.38); onion(s.b); s.f = SFace(s.b, 0, -.86, .92, 1.5); s.b_ = [ball(r, (x, -.24, z), M("FFF6E0"), s.b, seg=18) for r, x, z in ((.3, .62, 1.55), (.27, .85, 1.25), (.24, .42, 1.75))]
        s.bite(False)
        if sprout: [ball(.16, (q * .1, 0, 2.5), M("58B85C"), s.b, (.55, .45, 1.6), 14) for q in (-1, 1)]
    def bite(s, on): [setattr(o, "hide_render", not on) for o in s.b_]; return s
class Tulip:
    """赤い筋の入った白いチューリップ。g=0〜1 でのびる"""
    def __init__(s, c="FFFFFF", r="E8304A"):
        s.o = empty(); g = M("43A85B"); s.st = cyl(.1, 1, (0, 0, .5), g, s.o, 0); s.lf = []
        for q in (-1, 1): l = ball(.5, (q * .42, 0, .75), g, s.o, (.3, .2, 1.6), 18); l.rotation_euler = (0, q * .42, 0); s.lf.append(l)
        h = s.h = empty((0, 0, 1), s.o)
        for i, (x, y, rz) in enumerate(((-.3, .25, -.1), (.3, .25, .1), (-.5, .0, -.22), (.5, .0, .22), (0, -.28, 0))): p = ball(.55, (x, y, .75), M(c), h, (.85, .7, 1.55), 24); p.rotation_euler = (0, rz, 0)
        for x, z0, z1 in ((-.62, .5, 1.3), (-.78, .55, 1.1), (.62, .5, 1.3), (.78, .55, 1.1)): line([(x * (1 + .05 * math.sin(j * 2)), -.42 + .9 * (abs(x) - .6) + .3 * abs(j / 6 - .45) ** 2, z0 + (z1 - z0) * j / 6) for j in range(7)], .05, M(r), h)
        for x, z0 in ((-.16, 1.08), (0, .98), (.16, 1.08)): line([(x, -.28 - .385 * math.sqrt(max(0, 1 - ((z0 + .42 * j / 5 - .75) / .8525) ** 2 - (x / .4675) ** 2)), z0 + .42 * j / 5) for j in range(6)], .045, M(r), h)
        s.f = SFace(h, 0, -.69, .66, 1.1)
    def put(s, loc, t, mode="", g=1, k=1, rot=0, H=2.0): s.o.location = loc if g > .02 else HIDE; s.o.scale = (k,) * 3; s.o.rotation_euler = (0, rot, 0); L = max(.05, H * g); s.st.scale = (1, 1, L); s.st.location.z = L / 2; s.h.location.z = L; s.h.scale = (max(.02, g),) * 3; [setattr(l, "scale", (.3 * g + .01, .2 * g + .01, 1.6 * g + .01)) for l in s.lf]; s.f.set(t, mode)
def sailor(p):
    b = p.b; ball(.5, (0, .03, 1.95), M("FFFFFF"), b, (1, 1, .55), 28); torus(.44, .11, (0, .0, 1.86), M("3A5BD9"), b, (0, 0, 0)); box((.62, .1, .3), (0, -.42, .95), M("FFFFFF"), b, .04); prism([(-.14, 0), (.14, 0), (0, -.3)][::-1], .1, (0, -.48, .92), M("3A5BD9"), b, .02)
def dutch(p, c="2A2438"):
    """つば広帽とえりかざりの商人"""
    b = p.b; cyl(.85, .09, (0, 0, 1.88), M(c), b, .03); cone(.44, .36, .62, (0, .02, 2.2), M(c), b, 30, .04); cyl(.455, .13, (0, .02, 1.99), M("FFD23F"), b, .02); [ball(.15, (.5 * math.cos(q), .42 * math.sin(q), 1.0), M("FFFFFF"), b, seg=12) for q in [2 * math.pi * k / 13 for k in range(13)]]
def windmill(x, y=1.8, k=1):
    e = empty((x, y, 0)); e.scale = (k,) * 3; cone(1.15, .75, 3.6, (0, 0, 1.8), M("FFF1DC"), e, 8, .04); cone(.95, .05, 1.0, (0, 0, 4.1), M("C2453C"), e, 8, .03); box((.6, .1, 1.0), (0, -1.05, .5), M("7A4A26"), e, .03); [box((.4, .1, .45), (0, -.93 + .03 * 0, z), M("6CC3F5"), e, .02) for z in (1.9,)]; h = empty((0, -1.15, 3.6), e)
    for i in range(4): a = empty((0, 0, 0), h); a.rotation_euler = (0, i * math.pi / 2, 0); box((.1, .08, 2.3), (0, 0, 1.15), M("7A4A26"), a, 0); box((.5, .05, 1.6), (.28, 0, 1.4), M("FFFFFF"), a, .02); [box((.52, .07, .05), (.28, -.02, .85 + .37 * j), M("C98A5B"), a, 0) for j in range(4)]
    ball(.18, (0, -.08, 0), M("FFD23F"), h, seg=14); return h
class Balance:
    """天びん。a>0 で左が下がる"""
    def __init__(s):
        s.o = empty(); g, d = M("FFC93C"), M("C98A1E"); cone(1.0, .5, .5, (0, 0, .25), d, s.o, 30, .05); cyl(.13, 4.2, (0, 0, 2.3), g, s.o); ball(.25, (0, 0, 4.5), d, s.o); s.a = empty((0, 0, 4.3), s.o); box((4.3, .18, .2), (0, 0, 0), g, s.a, .06); s.p = []
        for q in (-1, 1): e = empty((q * 2.0, 0, 0), s.o); [line([(0, 0, 0), (u * .8, 0, -1.9)], .03, d, e) for u in (-1, 1)]; cyl(1.1, .14, (0, 0, -1.95), g, e, .04); s.p.append(e)
    def put(s, loc, a=0, k=1):
        setp(s.o, loc, k); s.a.rotation_euler = (0, -a, 0)
        for q, e in zip((-1, 1), s.p): e.location = (q * 2.0 * math.cos(a), 0, 4.3 + q * 2.0 * math.sin(a))
        return [(loc[0] + k * e.location.x, loc[1], loc[2] + k * (e.location.z - 1.88)) for e in s.p]
