"""漫画ショートの部品その5（40〜42で使用）：目が飛び出す驚き顔、物につけられる表情つきの顔、手足、降ってくるコイン、しずく"""
from comic_fun import *
def shock_parts(b, x, y, z, k):
    """白目むき＋大口"""
    ink = M("14110F"); o = []
    for q in (-1, 1): o += [ball(.17 * k, (x + q * .22 * k, y - .02, z + .05 * k), M("14110F"), b, (1.12, .5, 1.3), 24), ball(.155 * k, (x + q * .22 * k, y - .06 * k, z + .05 * k), M("FFFFFF"), b, (1.1, .5, 1.28), 24), ball(.04 * k, (x + q * .22 * k, y - .15 * k, z + .05 * k), ink, b, seg=12)]
    return o + [ball(.13 * k, (x, y - .0, z - .33 * k), M("8E1B2E"), b, (1.0, .5, 1.35), 24)]
class SFace:
    """物につける顔。mode: ""=にこ sad=しょんぼり shock=びっくり grin=悪い顔"""
    def __init__(s, b, x, y, z, k=1, ink=None):
        s.f = Face(b, x, y, z, k, ink or EYE); s.s = shock_parts(b, x, y, z, k); i = ink or EYE
        s.g = [line([(x + q * .34 * k, y - .05, z + .22 * k), (x + q * .08 * k, y - .05, z + .1 * k)], .032 * k, i, b) for q in (-1, 1)] + [prism([(x - .2 * k, z - .1 * k), (x + .2 * k, z - .1 * k), (x + .13 * k, z - .24 * k), (x - .13 * k, z - .24 * k)], .06, (0, y - .02, 0), M("FFFFFF"), b, .01)]
    def set(s, t, mode="", ph=0):
        s.f.set(t, mode == "sad", ph)
        for o in s.s: o.hide_render = mode != "shock"
        for o in s.g: o.hide_render = mode != "grin"
        if mode == "shock":
            for e in s.f.eyes: e.scale = (.001,) * 3
        if mode in ("shock", "grin"): s.f.m[0].hide_render = s.f.m[1].hide_render = True
class Limbs:
    """手足。w=体の半幅"""
    def __init__(s, o, b, w, m, y=-.1, hz=.7, r=.16, fx=.32):
        s.w, s.y, s.hz, s.fx = w, y, hz, fx; s.h = [ball(r, (0, 0, 0), m, b, seg=16) for _ in (0, 1)]; s.ft = [ball(r * 1.15, (0, 0, 0), M("2A2438"), o, (1, 1.4, .75), 16) for _ in (0, 1)]
    def set(s, t, arm=0, run=0):
        for i, (q, h, f) in enumerate(zip((-1, 1), s.h, s.ft)):
            u = math.sin(t * 20 + i * math.pi) * run; h.location = (q * (s.w + .16 + .08 * arm), s.y - .3 * u, s.hz + .85 * arm + .09 * arm * math.sin(t * 20 + q)); f.location = (q * s.fx, -.1 - .4 * u, .12 + .25 * max(0, u))
class Thing:
    """体（s.b）に形を足して使う、手足つきの物キャラ"""
    def base(s, w, m, **k): s.o = empty(); s.b = empty((0, 0, 0), s.o); s.l = Limbs(s.o, s.b, w, m, **k)
    def put(s, loc, t, mode="", k=1, arm=0, run=0, rot=0, sq=0, turn=0, ph=0, bob=1):
        s.o.location = loc; s.o.scale = (k * (1 + sq * .5), k * (1 + sq * .5), k * (1 - sq)); s.o.rotation_euler = (0, rot, turn); s.b.location.z = .16 + .05 * bob * abs(math.sin(t * 7 + ph)); s.f.set(t, mode, ph); s.l.set(t, arm, run)
class Shock(Emo):
    """Emo に shock（びっくり）を足した人物"""
    def __init__(s, i, staff=False): super().__init__(i, staff); s.g_["shock"] = shock_parts(s.b, 0, -.47, 1.42, 1.15)
    def emo(s, mode, t=0, ph=0):
        super().emo(mode, t, ph)
        if mode == "shock":
            for e in s.f.eyes: e.scale = (.001,) * 3
class Rain:
    """降ってくるコイン（またはほかの物）"""
    def __init__(s, n=14, make=None): s.c = [(make or coin)(1) for _ in range(n)]; s.r = [(random.uniform(-3, 3), random.uniform(-1.5, 2), random.random(), random.uniform(.8, 1.3)) for _ in range(n)]
    def off(s): [setattr(c, "location", HIDE) for c in s.c]
    def fall(s, x, t, t0, top=9, k=1):
        for c, (dx, y, p, v) in zip(s.c, s.r):
            u = (t - t0) * v * .75 - p * .8; c.location = (x + dx, y, top - (u % 1) * (top + 1)) if u > 0 else HIDE; c.rotation_euler = (0, t * 3 + p * 6, t * 7 + p * 9); c.scale = (k,) * 3
def drop(k=1, c="58C4FF"):
    e = empty(); e.scale = (k,) * 3; ball(.12, (0, 0, 0), M(c), e, (1, .8, 1), 14); cone(.105, .005, .2, (0, 0, .13), M(c), e, 14, 0); return e
def gone(*a):
    for o in a:
        if isinstance(o, (list, tuple)): gone(*o)
        elif hasattr(o, "off") and isinstance(o, Rain): o.off()
        else: (o.o if hasattr(o, "o") else o).location = HIDE
