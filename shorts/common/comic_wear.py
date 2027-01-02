"""漫画ショートの部品その10（73・74で使用）：服のキャラ（作業着・ワンピース・Tシャツ）、値札、積み木、工場、段ボール箱、ハンマー、幕つきの舞台"""
from comic_market import *
class Wear(Thing):
    """服のキャラ。kind: work=作業着 dress=ワンピース tee=Tシャツ"""
    def __init__(s, kind="tee", c="FF5A8A", c2="FFFFFF"):
        m, n = M(c), M(c2); s.base(1.12, M("FFD2A6") if kind != "work" else M("FFE9A8"), hz=.95, r=.17, fx=.36); b = s.b
        if kind == "dress": body = [(-1.2, .1), (1.2, .1), (.62, 1.35), (.72, 2.3), (.35, 2.45), (-.35, 2.45), (-.72, 2.3), (-.62, 1.35)]
        else: body = [(-.85, .1), (.85, .1), (.82, 2.15), (.4, 2.45), (-.4, 2.45), (-.82, 2.15)]
        prism(body, .8, (0, 0, 0), m, b, .12)
        for q in (-1, 1):
            p = [(q * .68, 2.3), (q * 1.42, 1.55), (q * 1.12, 1.2), (q * .66, 1.6)]; prism(p if q < 0 else p[::-1], .62, (0, 0, 0), m, b, .08)
        fz = 1.5
        if kind == "work":
            box((1.72, .86, .17), (0, 0, .48), n, b, .02); box((.06, .05, .62), (0, -.43, .9), M("1A1420"), b, 0)
            for q in (-1, 1): p = [(0, 2.12), (q * .5, 2.58), (q * .62, 2.2), (q * .2, 1.98)]; prism(p if q < 0 else p[::-1], .9, (0, 0, 0), n, b, .03); box((.44, .08, .36), (q * .48, -.42, .86), m, b, .03); box((.48, .1, .1), (q * .48, -.44, 1.03), n, b, .02)
        elif kind == "dress":
            box((1.3, .86, .16), (0, 0, 1.0), n, b, .04); [ball(.11, (x, -.42, z), n, b, seg=12) for x, z in ((-.75, .4), (-.25, .55), (.25, .4), (.75, .5))]; [ball(.2, (q * .2, -.42, 2.33), n, b, (1.2, .5, .8), 14) for q in (-1, 1)]; fz = 1.68
        else: cyl(.25, .1, (0, -.38, 2.22), n, b, .02, (math.pi / 2, 0, 0)); prism([(-.3, .55), (.3, .55), (0, 1.0)], .1, (0, -.42, 0), n, b, .02)
        s.f = SFace(b, 0, -.46, fz, 1.45 if kind != "dress" else 1.25, M("F4F0FA") if kind == "work" else None)
class Price(Thing):
    """値札くん。say(i) で書いてある値段を切りかえる"""
    def __init__(s, labels, c="FFD23F", size=.62):
        m = M(c); s.base(1.5, m, hz=1.0, r=.18, fx=.5); b = s.b; prism([(-1.45, .15), (1.45, .15), (1.45, 1.95), (.8, 2.5), (-.8, 2.5), (-1.45, 1.95)], .5, (0, 0, 0), m, b, .1); cyl(.17, .56, (0, 0, 2.2), M("FFFFFF"), b, .02, (math.pi / 2, 0, 0))
        box((2.5, .1, .78), (0, -.25, .64), M("FFFFFF"), b, .04); s.x = [text(l, size, (0, -.34, .64), M("D8324A"), b) for l in labels]; s.f = SFace(b, 0, -.3, 1.7, 1.25); s.say(0)
    def say(s, i):
        for j, o in enumerate(s.x): o.hide_render = j != i
class Block:
    """積み木（文字つき）"""
    def __init__(s, txt, c, w=2.8, h=1.0, size=.52, tc="FFFFFF"): s.o = empty(); box((w, 1.5, h), (0, 0, h / 2), M(c), s.o, .1); text(txt, size, (0, -.8, h / 2), M(tc), s.o)
    def put(s, loc, k=1, rot=0, sq=0): s.o.location = loc; s.o.scale = (k * (1 + sq * .4), k, k * (1 - sq)); s.o.rotation_euler = (0, rot, 0)
class Factory:
    """顔つきの巨大な工場。口（出口）が右下にある"""
    def __init__(s, c="8C7BE0", roof="5B48B8"):
        o = s.o = empty(); m = M(c); box((5.6, 2.4, 3.4), (0, 0, 1.7), m, o, .1)
        for i in range(3): x = -2.8 + 1.87 * i; prism([(x, 0), (x + 1.87, 0), (x, 1.15)], 2.4, (0, 0, 3.4), M(roof), o, .03)
        for x in (-2.1, -1.2): cyl(.28, 1.9, (x, .5, 4.6), M("E0483C"), o); cyl(.3, .25, (x, .5, 5.3), M("FFFFFF"), o)
        box((2.0, .2, 1.45), (1.35, -1.18, .74), M("2A2438"), o, .05); [box((.5, .08, .4), (-2.0 + .85 * i, -1.22, .6), M("FFF0A8"), o, .02) for i in range(3)]; s.f = SFace(o, -.6, -1.24, 2.2, 2.7)
    def put(s, loc, t, mode="", k=1, sq=0, rot=0): s.o.location = loc; s.o.scale = (k * (1 + sq * .4), k, k * (1 - sq)); s.o.rotation_euler = (0, rot, 0); s.f.set(t, mode)
class Carton(Thing):
    """段ボール箱"""
    def __init__(s, txt=None):
        m = M("D9A566"); s.base(.85, m, hz=.6, r=.15, fx=.36); b = s.b; box((1.6, 1.3, 1.35), (0, 0, .72), m, b, .05); box((.3, 1.33, 1.38), (0, 0, .72), M("F0CD96"), b, .03); s.f = SFace(b, 0, -.7, .85, 1.25)
        if txt: text(txt, .36, (0, -.72, .28), M("1A1420"), b)
def hammer(): e = empty(); cyl(.13, 2.6, (0, 0, -1.3), M("8A4B2A"), e); cyl(.55, 1.7, (0, 0, 0), M("FF4D5E"), e, .08, (0, math.pi / 2, 0)); [cyl(.6, .2, (q * .75, 0, 0), M("FFD23F"), e, .04, (0, math.pi / 2, 0)) for q in (-1, 1)]; return e
def helmet(w, c="FFD23F"): e = empty((0, 0, 2.5), w.b); dome(.62, .6, (0, 0, 0), M(c), e); cyl(.75, .1, (0, -.08, .03), M(c), e, .03); return e
def stage(x, c="D8324A", dk="A31F38"):
    box((9, 4, .5), (x, .6, .25), M("B5713A"), None, .05); [cyl(.42, 7.5, (x + q * (2.75 + .7 * i), 1.5 - .2 * i, 4.0), M(c if i % 2 == 0 else dk)) for q in (-1, 1) for i in range(3)]; [ball(.8, (x - 3.2 + 1.28 * i, 1.0, 7.0), M(c), None, (1, .5, .8), 20) for i in range(6)]
