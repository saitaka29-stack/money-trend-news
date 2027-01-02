"""人のキャラ（拍手・笑い・泣き・歩きができる）。kit を読み込んだあとに使う"""
from kit import *
MOUTH = mat("8E1B2C", .5)
class Person:
    def __init__(s, body, skin="FFCF9E", hair="5B3A29", hat=None, glasses=False, shades=False, mustache=False, legs=False, parent=None):
        s.r = empty(parent=parent); s.b = empty(parent=s.r); SK = mat(skin, .5); B = mat(body, .5); INK = mat("14110F", .35, coat=.3)
        ball(.5, (0, 0, .62), B, s.b, (1, .85, 1.15)); s.h = empty((0, 0, 1.45), s.b); ball(.47, (0, 0, 0), SK, s.h)
        if hair: ball(.5, (0, .07, .11), mat(hair, .6), s.h, (1, .97, .92))
        s.f = Face(s.h, 0, -.43, -.03, 1.05)
        s.mo = ball(.12, (0, -.435, -.17), MOUTH, s.h, (1, .35, .8)); s.mt = ball(.05, (0, -.475, -.215), PINK, s.h, (1.2, .3, .6))
        if hat:
            cyl(.52, .07, (0, .03, .33), INK, s.h); cyl(.34, .55, (0, .03, .62), INK, s.h); cyl(.35, .1, (0, .03, .42), mat(hat, .4), s.h)
        if mustache:
            for q in (-1, 1): ball(.085, (q * .085, -.47, -.085), INK, s.h, (1.25, .5, .5)).rotation_euler = (0, q * .35, 0)
        if glasses:
            for q in (-1, 1):
                o = line([(q * .22 + .15 * math.cos(a * math.pi / 10), -.52, -.02 + .15 * math.sin(a * math.pi / 10)) for a in range(21)], .018, INK, s.h)
            line([(-.07, -.53, 0), (.07, -.53, 0)], .016, INK, s.h)
        if shades:
            for q in (-1, 1): box((.3, .07, .2), (q * .2, -.5, -.02), INK, s.h, .05)
            box((.2, .04, .05), (0, -.51, .03), INK, s.h, .01)
        s.hd = [ball(.15, (0, 0, 0), SK, s.b, seg=16) for _ in "12"]
        s.ft = [ball(.17, (q * .22, -.05, .1), mat("22304F", .5), s.r, (1, 1.4, .7), 16) for q in (-1, 1)] if legs else []
    def at(s, p, rz=0, k=1): s.r.location = p; s.r.rotation_euler = (0, 0, rz); s.r.scale = (k,) * 3
    def set(s, t, mood="smile", ph=0, hands=None, bob=0, tilt=0, turn=0, walk=0):
        """mood: smile / flat / sad / laugh / sleep,  hands: None=下げる, 数字=拍手の開き(0〜1), [(x,y,z)×2]=自由"""
        s.f.set(t, mood in ("sad", "flat"), ph); s.b.location.z = bob; s.b.rotation_euler = (0, tilt, 0); s.h.rotation_euler = (0, 0, turn)
        op = mood == "laugh"
        for o in (s.mo, s.mt): o.hide_render = not op
        if op: s.f.m[0].hide_render = s.f.m[1].hide_render = True; k = .75 + .3 * abs(math.sin(t * 13 + ph)); s.mo.scale = (1.15, .35, k)
        if op or mood == "sleep":
            for e in s.f.eyes: e.scale = (1.15, .5, .28)
        if hands is None: P = [(q * .5, -.22, .62) for q in (-1, 1)]
        elif isinstance(hands, (int, float)): P = [(q * (.1 + .36 * hands), -.68, .98 + .05 * hands) for q in (-1, 1)]
        else: P = hands
        for o, p in zip(s.hd, P): o.location = p
        for i, f in enumerate(s.ft): f.location.z = .1 + .16 * max(0, math.sin(t * 11 + i * math.pi)) * walk
def clapgap(t, period, ph=0): return abs(math.sin(math.pi * (t / period + ph)))      # t が period の倍数のとき手が合う
def star(r, d, loc, m, parent=None):
    return prism([(r * (1 if i % 2 == 0 else .48) * math.sin(-i * math.pi / 5), r * (1 if i % 2 == 0 else .48) * math.cos(i * math.pi / 5)) for i in range(10)][::-1], d, loc, m, parent, .05)
