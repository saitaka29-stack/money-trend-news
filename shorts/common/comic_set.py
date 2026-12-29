"""漫画ショートの小道具：床・レンガ・銀行・ポスト・山・紙ふぶきなど（13〜15で使用）"""
from comic_cast import *
P = json.load(open(f"{W}/phrases.json")); LN = json.load(open(f"{W}/lines.json")); JA = any("ぁ" <= c <= "ん" for c in LN[0])
def at(i, ja, en, k=0):
    """文 i の途中の時刻。日本版は句の番号（小数可）、海外版は文の長さの割合"""
    if not JA: return S[i] + D[i] * en + k
    j = int(ja); p = P[i][j]; return S[i] + p[0] + (p[1] - p[0]) * (ja - j) + k
def floor(x, c): return box((16, 13, .3), (x, -2.5, -.15), M(c), bevel=0)
def grp(loc=HIDE, parent=None): return empty(loc, parent)
def squash(t, t0, a=.16): q = t - t0; return a * math.exp(-q * 6) * abs(math.cos(q * 15)) if q > 0 else 0
def shake(t, t0, a=.12): q = t - t0; return a * math.exp(-q * 5) * math.sin(q * 60) if q > 0 else 0
def bounce(t, t0, h=.5, w=7): return h * abs(math.sin((t - t0) * w)) if t > t0 else 0
def fall(t, t0, h, d=.28):
    """t0 に着地する落下の高さ"""
    x = cl((t0 - t) / d); return h * (1 - (1 - x) ** 2) if t < t0 else .25 * math.exp(-(t - t0) * 9) * abs(math.sin((t - t0) * 16))
def person(i, cap=False):
    p = Person(i, cap)
    if cap: p.g.scale = (0, 0, 0)
    return p

class Brick:
    """切手つきのレンガ"""
    def __init__(s, c="C8553D", stamp=True):
        s.o = grp(); box((1.3, .7, .72), (0, 0, .36), M(c), s.o, .07); s.f = Face(s.o, -.1 if stamp else 0, -.35, .44, .82)
        if stamp: box((.32, .05, .3), (.44, -.36, .5), WHITE, s.o, 0); box((.24, .06, .22), (.44, -.37, .5), M("3A86FF"), s.o, 0)
        s.ft = [ball(.12, (q * .3, -.05, 0), M("2A2438"), s.o, (1, 1.4, .8), 14) for q in (-1, 1)]
    def put(s, loc, t, ph=0, k=1, rot=0, walk=False, sad=False, turn=0):
        s.o.location = loc; s.o.scale = (k,) * 3; s.o.rotation_euler = (0, rot, turn); s.f.set(t, sad, ph)
        for q, f in zip((0, math.pi), s.ft): f.location.z = .16 * max(0, math.sin(t * 16 + ph + q)) if walk else 0
def parcel(c="D9A066", k=1):
    """ひもをかけた小包"""
    e = grp(); box((1.1 * k, .85 * k, .75 * k), (0, 0, .375 * k), M(c), e, .05); box((.12 * k, .88 * k, .78 * k), (-.12 * k, 0, .375 * k), M("FFF3DC"), e, 0); box((.26 * k, .04, .24 * k), (.33 * k, -.44 * k, .5 * k), M("3A86FF"), e, 0); return e
class Bank:
    """レンガが積み上がる銀行。put の a=0 バラバラ → 1 完成"""
    def __init__(s, sign="BANK"):
        s.o = grp(); s.p = []; cr = M("FFF1D6"); add = lambda *o: s.p.append((empty((0, 0, 0), s.o), o))
        def part(f): e = empty((0, 0, 0), s.o); f(e); s.p.append(e)
        part(lambda e: (box((4.2, 2.0, .28), (0, 0, .14), cr, e, .04), box((3.9, 1.8, .2), (0, 0, .36), cr, e, .04)))
        for i in range(5):
            def band(e, i=i):
                z = .46 + .22 + i * .44; box((3.3, 1.3, .42), (0, .05, z), M("C8553D" if i % 2 else "B8472F"), e, .02)
                for j in range(-3, 4): box((.05, .04, .42), (j * .5 + (.25 if i % 2 else 0), -.61, z), M("F0C9A8"), e, 0)
            part(band)
        part(lambda e: [cyl(.19, 2.2, (x, -.78, 1.56), cr, e, v=20) for x in (-1.5, 1.5)])
        part(lambda e: (box((3.9, 1.9, .66), (0, 0, 2.98), cr, e, .04), text(sign, .72, (0, -.98, 2.98), M("1F3A5F"), e)))
        part(lambda e: prism([(-2.1, 0), (2.1, 0), (0, .95)], 1.9, (0, 0, 3.31), M("E8C07A"), e))
        box((1.75, .08, .95), (0, -.62, 1.68), cr, s.p[3], .03); s.f = Face(s.p[3], 0, -.7, 1.76, 1.9)
    def put(s, loc, t, a=1, k=1, sq=0, rot=0, sad=False):
        s.o.location = loc; s.o.scale = (k * (1 + sq * .6), k * (1 + sq * .6), k * (1 - sq)); s.o.rotation_euler = (0, rot, 0); s.f.set(t, sad); n = len(s.p)
        for i, e in enumerate(s.p):
            u = cl(a * (n * .5 + 1) - i * .5); u = 1 - (1 - u) ** 2; e.location = (0, 0, 7 * (1 - u)); e.rotation_euler = (0, .5 * (1 - u) * (1 if i % 2 else -1), 0)
class Post:
    """赤いポスト。上が開いている"""
    def __init__(s):
        s.o = grp(); r = M("E8322E"); box((2.7, 1.9, 2.3), (0, 0, 1.45), r, s.o, .16); box((3.0, 2.1, .3), (0, 0, 2.6), M("B81F22"), s.o, .08)
        [box((.3, .3, .5), (x, y, .2), M("2A2438"), s.o) for x in (-.95, .95) for y in (-.5, .5)]; box((1.6, .1, .16), (0, -.98, 2.12), M("2A2438"), s.o, .02); s.f = Face(s.o, 0, -.97, 1.5, 1.9)
    def put(s, loc, t, sq=0, sad=False, rot=0): s.o.location = loc; s.o.scale = (1 + sq * .7, 1 + sq * .7, 1 - sq); s.o.rotation_euler = (0, rot, 0); s.f.set(t, sad)
def mount(x, y, r, h, c, snow=True):
    bpy.ops.mesh.primitive_cone_add(radius1=r, depth=h, location=(x, y, h / 2), vertices=7); o = fin(bpy.context.object, M(c)); o.data.shade_flat()
    if snow: bpy.ops.mesh.primitive_cone_add(radius1=r * .36, depth=h * .35, location=(x, y - .02, h * .84), vertices=7); fin(bpy.context.object, WHITE).data.shade_flat()
def house(x, y, c, r="8A5A3C", k=1):
    box((1.3 * k, 1.1 * k, 1.0 * k), (x, y, .5 * k), M(c)); prism([(-.85 * k, 0), (.85 * k, 0), (0, .65 * k)], 1.3 * k, (x, y, 1.0 * k), M(r)); box((.3 * k, .06, .55 * k), (x - .25 * k, y - .56 * k, .28 * k), M("5A3A28"), None, 0); box((.3 * k, .06, .3 * k), (x + .3 * k, y - .56 * k, .6 * k), M("BFE9FF"), None, 0)
def coin(r=.32, k=1): e = grp(); cyl(r, .1, (0, 0, 0), M("FFC928"), e, .02, (math.pi / 2, 0, 0), 24); cyl(r * .7, .12, (0, 0, 0), M("FFE27A"), e, .01, (math.pi / 2, 0, 0), 24); return e
class Bits:
    """紙ふぶき（または好きな物）が舞い落ちる"""
    def __init__(s, n=26, objs=None): s.o = objs or [box((.2, .03, .13), HIDE, M(CL[i % 6]), None, 0) for i in range(n)]
    def off(s):
        for o in s.o: o.location = HIDE
    def rain(s, t, t0, c, w=6, h=7, v=3.2):
        for i, o in enumerate(s.o):
            q = (t - t0) * v - (i * .37 % 1) * h * .8
            if q < 0: o.location = HIDE; continue
            o.location = (c[0] + ((i * .618) % 1 - .5) * w + .25 * math.sin(t * 5 + i), c[1] - (i % 3) * .4, c[2] + h - q % h); o.rotation_euler = (t * 4 + i, t * 6 + i, i)
    def up(s, t, t0, c, w=5, h=5):
        for i, o in enumerate(s.o):
            q = t - t0 - (i % 7) * .05; a = (i * .618 % 1 - .5) * 2
            if q < 0: o.location = HIDE; continue
            o.location = (c[0] + a * w * .5 * min(1.6, q * 1.7), c[1] - (i % 3) * .35, c[2] + (6 + i % 4) * q - 5.5 * q * q); o.rotation_euler = (t * 5 + i, t * 7 + i, i)
