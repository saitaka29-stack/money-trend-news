"""漫画ショートの小物：床、回転体、けむり、紙ふぶき、スーツ姿の人。comic_cast の後に読み込む"""
from comic_cast import *
def floor(x, c, w=18): return box((w, 16, .3), (x, -2, -.15), M(c), bevel=0)
def lathe(prof, m, parent=None, n=28):
    """(半径, 高さ) の列を回して作る形"""
    vs = [(r * math.cos(2 * math.pi * i / n), r * math.sin(2 * math.pi * i / n), z) for r, z in prof for i in range(n)]
    fs = [(j * n + i, j * n + (i + 1) % n, (j + 1) * n + (i + 1) % n, (j + 1) * n + i) for j in range(len(prof) - 1) for i in range(n)]
    me = bpy.data.meshes.new("l"); me.from_pydata(vs, [], fs); me.update(); o = bpy.data.objects.new("l", me); sc.collection.objects.link(o); return fin(o, m, parent)
SMK = [ball(.5, HIDE, M("FFFFFF"), seg=14) for _ in range(9)]
CF = [box((.2, .04, .2), HIDE, M(c), bevel=0) for c in ("FF5A5F", "3A86FF", "FFD23F", "2EC4B6", "FF7BAC", "8338EC") * 3]
def puff(c, u, k=1):
    """けむり。u=出てからの秒"""
    if 0 <= u < .5:
        for i, o in enumerate(SMK): q = i * 2.4; r = (.5 + 1.9 * u ** .6) * k; o.location = (c[0] + r * math.cos(q), c[1] - .7, c[2] + r * math.sin(q)); o.scale = (max(.01, 1.5 * k * (1 - u / .5)),) * 3
def confetti(t, t0, c, w=3.0):
    for i, o in enumerate(CF):
        u = t - t0 - .02 * i; q = i * 2.4
        if u >= 0: o.location = (c[0] + w * math.cos(q) * min(1, u * 2.4), c[1] - .5, c[2] + (1.2 + (i % 4) * .5) * min(1, u * 3) - 2.0 * u * u); o.rotation_euler = (t * 7 + i, t * 5, i)
class Suit(Person):
    """スーツとネクタイの人。brow=おこり眉"""
    def __init__(s, i, col="2B3A67", tie="E0355B", brow=False):
        super().__init__(i); ball(.515, (0, 0, .62), M(col), s.b, (1, .86, 1.09), 32)
        prism([(-.16, .2), (.16, .2), (0, -.2)][::-1], .06, (0, -.43, .92), M("FFFFFF"), s.b, .01); prism([(-.05, .16), (.05, .16), (.08, -.16), (0, -.24), (-.08, -.16)][::-1], .06, (0, -.47, .84), M(tie), s.b, .01)
        s.bw = [box((.24, .06, .06), (q * .24, -.52, 1.64), EYE, s.b, .01) for q in (-1, 1)] if brow else []; s.mad(brow)
    def mad(s, on):
        for q, b in zip((-1, 1), s.bw): b.scale = (1 if on else .001,) * 3; b.rotation_euler = (0, -q * .5, 0)
def hide_all(people, objs):
    for p in people: p.off()
    for o in list(objs) + SMK + CF: o.location = HIDE
