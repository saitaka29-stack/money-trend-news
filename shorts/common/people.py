"""人のキャラと小物（kit.py の部品で作る）"""
from kit import *
SKIN = mat("FFCF9E", .5)
def head_hair(hair, style, B):
    h = mat(hair, .6)
    ball(.5, (0, .07, 1.56), h, B, (1, .97, .92), 32)
    if style == "long": ball(.46, (0, .2, 1.2), h, B, (1.02, .7, 1.15))
    if style == "twin": [ball(.19, (q * .55, .1, 1.5), h, B, (.9, .9, 1.35)) for q in (-1, 1)]
    if style == "bun": ball(.2, (0, .15, 2.08), h, B)
    if style == "cap":
        c = mat("FF5A5F", .5); ball(.53, (0, .05, 1.66), c, B, (1, 1, .8)); cyl(.3, .05, (0, -.48, 1.72), c, B, bevel=.02)
class Person:
    """-y を向いて立つ人。at() で位置・向き・はね・腕を決める"""
    def __init__(s, col, hair="5B3A29", style="", k=1, glasses=False, legs=True):
        s.r = empty(); s.b = empty((0, 0, 0), s.r); s.k = k; c = mat(col, .5)
        ball(.5, (0, 0, .62), c, s.b, (1, .85, 1.15), 32); ball(.47, (0, 0, 1.45), SKIN, s.b, seg=32); head_hair(hair, style, s.b)
        s.f = Face(s.b, 0, -.43, 1.42, 1.05); s.arm = []
        for q in (-1, 1):
            a = empty((q * .44, -.05, .86), s.b); s.arm.append(a); ball(.13, (0, 0, -.2), c, a, (1, 1, 1.7)); ball(.12, (0, 0, -.43), SKIN, a)
        if glasses:
            for q in (-1, 1): cyl(.15, .03, (q * .22, -.53, 1.43), mat("BFE3FF", .2, emit=.3), s.b, rot=(math.pi / 2, 0, 0), bevel=.005); 
            box((.16, .03, .03), (0, -.54, 1.45), EYE, s.b, .005)
            for q in (-1, 1): line([(q * .22 + math.cos(i * math.pi / 8) * .16, -.55, 1.43 + math.sin(i * math.pi / 8) * .16) for i in range(17)], .018, EYE, s.b)
        s.ft = [ball(.17, (q * .22, -.05, .1), mat("22304F", .5), s.r, (1, 1.4, .7)) for q in (-1, 1)] if legs else []
    def at(s, t, x, y, z=0, rot=0, up=0, arms=(0, 0), walk=0, sad=False, ph=0, tilt=0):
        """arms: 0=下ろす 1=横 2=頭の横まで上げる"""
        s.r.location = (x, y, z); s.r.rotation_euler = (0, 0, rot); s.r.scale = (s.k,) * 3
        s.b.location.z = up + abs(math.sin(t * 11 + ph)) * .16 * walk; s.b.rotation_euler = (0, tilt + .07 * math.sin(t * 11 + ph) * walk, 0)
        for q, a, v in zip((1, -1), s.arm, arms): a.rotation_euler = (-.25 * v, q * (.25 + 1.25 * v), 0)
        for i, f in enumerate(s.ft): f.location.z = .1 + .16 * max(0, math.sin(t * 11 + ph + i * math.pi)) * walk
        s.f.set(t, sad, ph)
def ring_wave(col, n, r=.05, emit=1.6, segs=40):
    """広がる音の輪（xz平面）。位置と大きさは動きの側で決める"""
    m = mat(col, .4, emit=emit)
    return [line([(math.cos(2 * math.pi * i / segs), 0, math.sin(2 * math.pi * i / segs)) for i in range(segs + 1)], r, m) for _ in range(n)]
def note8(m, k=1, parent=None):
    """8分音符"""
    r = empty((0, 0, 0), parent); ball(.16 * k, (0, 0, 0), m, r, (1.2, .6, .9)); box((.05 * k, .05 * k, .6 * k), (.15 * k, 0, .3 * k), m, r, .01)
    box((.24 * k, .05 * k, .12 * k), (.26 * k, 0, .52 * k), m, r, .02).rotation_euler = (0, .5, 0); return r
def beat(t, bar, h=.1):
    """拍に合わせてはねる高さ"""
    return h * abs(math.sin(math.pi * t / (bar / 4)))
