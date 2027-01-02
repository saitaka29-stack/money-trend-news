"""漫画ショートの部品その13（98・99で使用）：訳あり品くん、いつもの商品くん、店員、卵くん、ニワトリ、ひよこ、飼料と電気の重り、売り場の棚"""
from comic_brand import *
class Ure(Thing):
    """売れ残りの箱くん。角がへこみ、ばんそうこうつき。cry=True で涙が落ちる"""
    def __init__(s, c="D9A05B", lab="訳あり", dent=True, lc="FFD23F", size=.5):
        m = M(c); s.base(.95, m, hz=.8, r=.17, fx=.4); b = s.b; prism([(-.9, .1), (.9, .1), (.9, 1.95), (.5, 1.78) if dent else (.5, 1.95), (-.9, 1.95)], 1.2, (0, 0, 0), m, b, .08)
        box((1.4, .1, .5), (0, -.62, .42), M(lc), b, .03); text(lab, size, (0, -.69, .42), M("1A1420"), b); s.f = SFace(b, 0, -.64, 1.3, 1.5)
        if dent: [setattr(box((.5, .06, .17), (-.58, -.63, 1.78), M("FFF0DC"), b, .04), "rotation_euler", (0, a, 0)) for a in (.6, -.6)]
        s.dr = [drop(1.5) for _ in range(4)]
        for d in s.dr: d.parent = b
    def put(s, loc, t, mode="", cry=False, **k):
        super().put(loc, t, mode, **k)
        for i, d in enumerate(s.dr):
            u = (t * 1.5 + i * .5 + (.25 if i > 1 else 0)) % 1; q = -1 if i % 2 else 1; d.location = (q * (.36 + .35 * u), -.75, 1.25 + .3 * math.sin(math.pi * u) - .9 * u) if cry else (0, 0, -60)
def product(c, lab="定番"): return Ure(c, lab, False, "FFFFFF")
class Egg(Thing):
    def __init__(s, c="FFF1DC", king=False):
        m = M(c); s.base(.86, m, hz=.85, r=.16, fx=.34); o = ball(1, (0, 0, 1.2), m, s.b, seg=40)
        for v in o.data.vertices: z = v.co.z; v.co.x *= .9 - .14 * z; v.co.y *= .9 - .14 * z; v.co.z = z * 1.18
        s.f = SFace(s.b, 0, -.9, 1.1, 1.5); s.cr = crown(s.b, (0, 0, 2.2), 1.05) if king else None
class Hen(Thing):
    def __init__(s, c="FFFFFF"):
        m = M(c); r = M("F0383E"); s.base(.95, m, hz=.85, r=.2, fx=.3); b = s.b; ball(.95, (0, .1, .95), m, b, (1, 1, .88), 32); ball(.66, (0, -.1, 1.8), m, b, (1, .95, 1.05), 28); [ball(.19, (0, -.05 + .2 * i, 2.5 + .1 * (i == 1)), r, b, (.7, 1, 1.25), 14) for i in range(3)]
        cone(.15, .01, .36, (0, -.86, 1.72), M("FFB020"), b, 14, 0).rotation_euler = (math.pi / 2, 0, 0); ball(.13, (0, -.74, 1.47), r, b, (.9, .6, 1.4), 12); [setattr(ball(.3, (q * .3, .95, 1.45), m, b, (.6, .8, 1.2), 14), "rotation_euler", (.4, 0, 0)) for q in (-1, 0, 1)]
        s.f = SFace(b, 0, -.72, 1.9, 1.15); [setattr(l, "location", (0, 0, -.22)) for l in s.f.f.m]
        for f in s.l.ft: f.data.materials[0] = M("FFB020")
class Chick(Thing):
    def __init__(s):
        m = M("FFE04A"); s.base(.8, m, hz=.7, r=.18, fx=.28); b = s.b; ball(.85, (0, 0, .9), m, b, (1, .92, .95), 32); cone(.13, .01, .3, (0, -.9, .84), M("FF8A1F"), b, 14, 0).rotation_euler = (math.pi / 2, 0, 0); [line([(0, 0, 1.65), (q * .16, 0, 1.95)], .04, m, b) for q in (-1, 0, 1)]
        s.f = SFace(b, 0, -.78, 1.05, 1.35); [setattr(l, "location", (0, 0, -.2)) for l in s.f.f.m]
        for f in s.l.ft: f.data.materials[0] = M("FF8A1F")
def minihens(n): return copies(lambda: [ball(.42, (0, 0, .45), M("FFFFFF"), None, (1, 1, .9), 18), ball(.3, (0, -.08, .9), M("FFFFFF"), None, seg=16), ball(.12, (0, -.05, 1.22), M("F0383E"), None, (.7, 1.2, 1), 10), ball(.07, (0, -.42, .86), M("FFB020"), None, (1, 1.5, .8), 10)] + [ball(.045, (q * .13, -.34, .96), EYE, seg=8) for q in (-1, 1)], n)
def nest(x, y, z, k=1): e = empty((x, y, z)); e.scale = (k,) * 3; torus(.62, .22, (0, 0, .2), M("D9A441"), e, (0, 0, 0)); cyl(.6, .12, (0, 0, .1), M("B8842F"), e); return e
def rack(x, cols, rows, cw=2.0, rh=1.55, z0=.2, c="C98A4B", y=.3):
    """棚板。戻り値は各マスの足元の位置（上の段から）"""
    w = cw * cols + .3; [box((w, 1.5, .16), (x, y, z0 + rh * r - .08), M(c), None, .03) for r in range(rows + 1)]; [box((.18, 1.5, rh * rows + .2), (x + q * w / 2, y, z0 + rh * rows / 2), M("8A5A33"), None, .03) for q in (-1, 1)]; box((w, .1, rh * rows), (x, y + .75, z0 + rh * rows / 2), M("F4DDB4"), None, 0)
    return [(x + (i - (cols - 1) / 2) * cw, y - .25, z0 + rh * r) for r in reversed(range(rows)) for i in range(cols)]
def crisp():
    """小さい立体文字をくっきり出す。run(update) の直前に呼ぶ"""
    import comic
    comic.NOINK = True
    for o in bpy.data.objects:
        if o.type == "FONT": o.data.extrude = 0; o.visible_shadow = False
