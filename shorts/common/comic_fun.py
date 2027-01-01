"""漫画ショートの部品その4（22〜24で使用）：表情を変えられる人物、涙と汗、3Dの看板"""
from comic_more import *
class Emo(Person):
    """mode: ""=ふつう hold=笑いをこらえる laugh=大笑い angry=ぶっきらぼう flat=しらけ顔"""
    def __init__(s, i, staff=False):
        super().__init__(i, staff); b, k = s.b, M("14110F"); sk = M(SKIN[i % 5]); s.g_ = {}
        def grp(n, *o): s.g_.setdefault(n, []).extend(o)
        for q in (-1, 1):
            x = q * .24; grp("laugh", line([(x - q * .11, -.53, 1.57), (x + q * -.0 + q * .07 * -1 + q * .12, -.55, 1.47), (x - q * .11, -.53, 1.37)][::1], .03, k, b))
            grp("hold", ball(.2, (q * .33, -.33, 1.2), M("FF9E8F"), b, (1, .8, .9), 20), ball(.08, (q * .5, -.42, 1.72 - .12 * q), M("58C4FF"), b, (.8, .6, 1.4), 12))
            e = box((.26, .07, .075), (x, -.55, 1.62), k, b, .01); e.rotation_euler = (0, q * .45 * -1, 0); grp("angry", e)
            e = box((.24, .07, .06), (x, -.53, 1.49), k, b, .01); grp("flat", e)
        grp("laugh", ball(.23, (0, -.42, 1.17), M("8E1B2E"), b, (1.15, .55, .95), 28), ball(.13, (0, -.53, 1.06), M("FF7F92"), b, (1.1, .4, .6), 16), box((.28, .05, .07), (0, -.545, 1.31), M("FFFFFF"), b, .02))
        grp("hold", line([(-.16 + .04 * j, -.53, 1.2 + (.025 if j % 2 else -.025)) for j in range(9)], .024, k, b))
        grp("angry", line([(.13 * math.cos(math.pi * j / 10), -.53, 1.16 + .08 * math.sin(math.pi * j / 10)) for j in range(11)], .026, k, b)); grp("flat", line([(-.13, -.53, 1.19), (.13, -.53, 1.19)], .024, k, b))
        s.tr = [ball(.09, (q * .5, -.48, 1.4), M("58C4FF"), b, (1, .6, 1.3), 12) for q in (-1, 1)]
    def emo(s, mode, t=0, ph=0):
        for n, L in s.g_.items():
            for o in L: o.hide_render = n != mode
        for i, o in enumerate(s.tr):
            o.hide_render = mode != "laugh"; u = (t * 2.2 + i * .5 + ph) % 1; o.location = ((-1, 1)[i] * (.45 + .4 * u), -.45, 1.45 + .35 * math.sin(math.pi * u) - .3 * u)
        if mode in ("laugh", "flat"):
            for e in s.f.eyes: e.scale = (.001,) * 3
        if mode: s.f.m[0].hide_render = s.f.m[1].hide_render = True
    def go(s, loc, t, mode="", **k): s.put(loc, t, **k); s.emo(mode, t, k.get("ph", 0)); return s
class Sign:
    """立体の看板。txt は画面に出す言葉"""
    def __init__(s, txt, size, w, h, c="FFFFFF", tc="1A1420", rim="1A1420"):
        s.o = empty(); box((w + .16, .16, h + .16), (0, 0, 0), M(rim), s.o, .05); box((w, .2, h), (0, -.02, 0), M(c), s.o, .05)
        for j, l in enumerate(txt.split("\n")): text(l, size, (0, -.14, ((len(txt.split("\n")) - 1) / 2 - j) * size * 1.25), M(tc), s.o)
    def put(s, loc, k=1, rot=0, turn=0): s.o.location = loc; s.o.scale = (max(.001, k),) * 3; s.o.rotation_euler = (0, rot, turn)
def hideall(*a):
    for o in a: (o.o if hasattr(o, "o") else o).location = HIDE
def seat(x, y=.55, c="D8324A", k=1):
    e = empty((x, y, 0)); e.scale = (k,) * 3; box((1.45, .35, 1.75), (0, .15, 1.0), M(c), e, .16); box((1.45, 1.0, .35), (0, -.35, .4), M(c), e, .12); [box((.2, 1.1, .3), (q * .8, -.3, .8), M("7A1F33"), e, .07) for q in (-1, 1)]; return e
