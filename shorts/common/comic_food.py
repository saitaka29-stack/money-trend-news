"""漫画ショートの部品その10（90〜92で使用）：カレーの箱、値札くん、指輪くん、松茸くん、松の木、落ち葉、枝、かご、植木鉢、ガスコンロ"""
from comic_market import *
def copies(make, n):
    """同じ形を軽くたくさん並べる（1つにまとめた形の複製）。make() は部品のリストを返す"""
    me = joined(make()); L = []
    for _ in range(n): o = bpy.data.objects.new("i", me); sc.collection.objects.link(o); o.location = HIDE; L.append(o)
    return L
class Curry(Thing):
    """カレーの箱（架空）。hot=頭が燃えている"""
    def __init__(s, lab, c, size=.5, hot=False):
        m = M(c); s.base(.92, m, hz=.95, r=.18, fx=.42); b = s.b; box((1.75, .8, 2.5), (0, 0, 1.28), m, b, .08); box((1.79, .84, .68), (0, 0, 2.14), M("FFFFFF"), b, .03); text(lab, size, (0, -.45, 2.14), M("1A1420"), b)
        ball(.62, (0, -.42, .52), M("FFFFFF"), b, (1.1, .15, .5), 28); ball(.42, (-.18, -.5, .54), M("FFF8E6"), b, (1, .2, .55), 20); ball(.42, (.2, -.52, .5), M("8A4B1F"), b, (1, .2, .55), 20); s.f = SFace(b, 0, -.43, 1.3, 1.4); s.fl = [Flame() for _ in range(3 if hot else 0)]
        for f in s.fl: f.o.parent = b
    def put(s, loc, t, *a, **k):
        super().put(loc, t, *a, **k)
        for i, f in enumerate(s.fl): f.put(((i - 1) * .5, .05, 2.45), t, .62 if i == 1 else .45, i)
def minibox(c, n): return copies(lambda: [box((1.1, .7, 1.0), (0, 0, .5), M(c), None, .05), box((1.13, .73, .28), (0, 0, .8), M("FFFFFF"), None, .02)] + [ball(.07, (q * .2, -.36, .42), EYE, seg=10) for q in (-1, 1)], n)
class Price(Thing):
    """値札くん"""
    def __init__(s, lab="¥", c="FFD23F", size=.8):
        m = M(c); s.base(1.15, m, hz=.8, r=.17, fx=.42); b = s.b; prism([(-1.1, .1), (1.1, .1), (1.1, 1.9), (.5, 2.6), (-.5, 2.6), (-1.1, 1.9)], .4, (0, 0, 0), m, b, .08); cyl(.16, .44, (0, 0, 2.28), M("1A1420"), b, 0, (math.pi / 2, 0, 0)); text(lab, size, (0, -.24, 1.62), M("D8324A"), b); s.f = SFace(b, 0, -.24, .85, 1.5)
class Ring(Thing):
    """銀の指輪くん（特定のブランドに似せない）"""
    def __init__(s, c="C9D4E4"):
        m = M(c); s.base(1.0, m, hz=1.0, r=.16, fx=.4); b = s.b; torus(.82, .2, (0, 0, 1.0), m, b); box((1.75, .6, 1.2), (0, 0, 2.05), m, b, .28); box((1.5, .64, .96), (0, 0, 2.05), M("E9F0FA"), b, .22); s.f = SFace(b, 0, -.34, 2.1, 1.45)
class Matsu(Thing):
    """松茸くん"""
    def __init__(s):
        m = M("F0DDB8"); s.base(.72, m, hz=.75, r=.15, fx=.3); b = s.b; cone(.72, .58, 1.7, (0, 0, .9), m, b, 32, .08); cyl(.95, .16, (0, 0, 1.68), M("D8B784"), b, .05); dome(1.22, .95, (0, 0, 1.7), M("9A6236"), b)
        [ball(r, (x, y, z), M("6E4324"), b, (1.3, .5, .55), 14) for r, x, y, z in ((.16, -.6, -.72, 2.22), (.14, .55, -.78, 2.2), (.15, 0, -.72, 2.42), (.09, -.3, -.66, .35), (.09, .38, -.62, .45))]; s.f = SFace(b, 0, -.66, 1.08, 1.4)
def minimatsu(n): return copies(lambda: [cyl(.26, .7, (0, 0, .35), M("F0DDB8"), None, .05, v=16), cyl(.38, .07, (0, 0, .66), M("D8B784"), None, 0, v=20), dome(.47, .38, (0, 0, .68), M("9A6236"))] + [ball(.055, (q * .11, -.25, .42), EYE, seg=8) for q in (-1, 1)], n)
class Pine:
    """アカマツ"""
    def __init__(s, k=1, c="3E9B57"):
        s.o = empty(); m = M(c); d = M("2F7A45"); o = cyl(.26, 4.4, (0, 0, 2.2), M("B5653A"), s.o, .05); [line([(0, 0, z), (q * 1.1, 0, z + .5)], .1, M("B5653A"), s.o) for z, q in ((2.9, 1), (3.5, -1))]
        for x, z, r, q in ((1.15, 3.5, .85, m), (-1.2, 4.15, .9, d), (0, 5.0, 1.15, m), (.55, 4.55, .75, d)): ball(r, (x, 0, z), q, s.o, (1.25, .9, .5), 24)
        s.o.scale = (k,) * 3
def leaves(n):
    cs = ("C9792B", "A9561F", "E0A03A"); L = []
    for c in cs: L += copies(lambda c=c: [prism([(-.34, 0), (-.1, .17), (.34, 0), (-.1, -.17)], .07, (0, 0, 0), M(c), None, .01)], (n + 2) // 3)
    return L[:n]
def leafrain(L, x, t, t0, w=7, top=9, k=1):
    """ひらひら落ちる葉"""
    for i, o in enumerate(L):
        u = (t - t0) * (.28 + .03 * (i % 5)) - (i * .37 % 1) * .8
        if u < 0: o.location = HIDE; continue
        u %= 1; o.location = (x + ((i * .618) % 1 - .5) * w + .5 * math.sin(t * 3 + i), -1.8 + (i * .41 % 1) * 3, top * (1 - u)); o.rotation_euler = (.6 * math.sin(t * 4 + i), t * 2 + i, .8 * math.sin(t * 3 + i * 2)); o.scale = (k,) * 3
class Mound:
    """落ち葉の山。h=0〜1 で積もる"""
    def __init__(s, n=46, w=3.6):
        s.o = empty(); ball(1, (0, 0, 0), M("B5662A"), s.o, (w, 1.5, 1), 36); L = leaves(n); s.l = []
        for i, o in enumerate(L): a = math.pi * (i * .618 % 1); q = .15 + .8 * (i * .381 % 1); s.l.append((o, (w * math.cos(a) * math.sqrt(1 - (q * .85) ** 2), -1.5 * math.sqrt(max(0, 1 - q * q)) * math.sin(a) * 1.04, q))); o.rotation_euler = (.5 * math.sin(i), .35 * math.sin(i * 1.3), i * .9)
    def put(s, loc, h): 
        s.o.location = loc if h > .02 else HIDE; s.o.scale = (1, 1, max(.02, h))
        for o, p in s.l: o.location = (loc[0] + p[0], loc[1] + p[1] - .05, loc[2] + p[2] * h) if h > .02 else HIDE; o.scale = (1.25,) * 3
def stick(): e = empty(); line([(-.7, 0, 0), (0, 0, .05), (.7, 0, -.03)], .09, M("8A5A33"), e); line([(.1, 0, .04), (.4, 0, .32)], .06, M("8A5A33"), e); return e
def basket(p):
    """背中のかご"""
    e = empty((0, .62, .95), p.b); cone(.42, .6, 1.2, (0, 0, 0), M("C98A4B"), e, 24); [line([(x, 0, .3), (x * 1.8, 0, 1.15)], .07, M("8A5A33"), e) for x in (-.35, -.1, .15, .38)]; return e
class Pot(Thing):
    """植木鉢くん"""
    def __init__(s): m = M("E07B4A"); s.base(1.15, m, hz=.7, r=.16, fx=.42); cone(.78, 1.1, 1.5, (0, 0, .85), m, s.b, 36); cyl(1.2, .32, (0, 0, 1.6), m, s.b, .06); cyl(1.02, .1, (0, 0, 1.74), M("5A3A26"), s.b, 0); s.f = SFace(s.b, 0, -1.02, .95, 1.6)
class Stove(Thing):
    """ガスコンロくん"""
    def __init__(s):
        m = M("8FA3BF"); s.base(1.7, m, hz=.8, r=.18, fx=.7); b = s.b; box((3.3, 1.7, 1.3), (0, 0, .85), m, b, .12); [cyl(.16, .12, (q * 1.3, -.88, .85), M("FF5A5F"), b, .02, (math.pi / 2, 0, 0)) for q in (-1, 1)]; cyl(.75, .16, (0, 0, 1.56), M("2A2438"), b, .03); s.f = SFace(b, 0, -.88, .9, 1.6); s.fl = []
        for i in range(5): e = empty(((i - 2) * .32, -.1, 1.6), b); cone(.19, .01, .75, (0, 0, .38), M("3FA9FF"), e, 14, 0); cone(.1, .01, .4, (0, -.12, .25), M("C9F0FF"), e, 12, 0); s.fl.append(e)
    def put(s, loc, t, *a, **k):
        super().put(loc, t, *a, **k)
        for i, e in enumerate(s.fl): e.scale = (1, 1, 1 + .3 * math.sin(t * 21 + i * 2))
def hills(x, c=("8FD08A", "6DBB74")): [ball(r, (x + dx, 4.5, -.6), M(c[i % 2]), None, (1.3, .35, 1), 32) for i, (dx, r) in enumerate(((-3.2, 3.2), (2.9, 3.9), (.2, 2.6)))]
def hammer(k=1): e = empty(); e.scale = (k,) * 3; cyl(.08, 1.0, (0, 0, .4), M("C47F3A"), e, v=16); cyl(.2, .62, (0, 0, .95), M("7C879B"), e, rot=(0, math.pi / 2, 0), v=24); return e
def heart(r=.4, d=.18, c="FF4D6D"):
    p = [(r * math.sin(q) ** 3, r / 16 * (13 * math.cos(q) - 5 * math.cos(2 * q) - 2 * math.cos(3 * q) - math.cos(4 * q))) for q in (2 * math.pi * i / 30 for i in range(30))]; e = empty(); prism(p[::-1], d, (0, 0, 0), M(c), e, .04); return e
def mark(ok):
    """○×の札"""
    s = Sign("", 1, 1.6, 1.5)
    if ok: torus(.5, .13, (0, -.18, 0), M("1FAF55"), s.o)
    else: [setattr(box((1.35, .14, .28), (0, -.2, 0), M("E0262F"), s.o, .03), "rotation_euler", (0, a, 0)) for a in (.785, -.785)]
    return s
