"""45度回しただけ：四角がクルッと回って新発売 → 昔ながらの箱 → だれも見ない → 会議で冗談 → 看板 → 売上1.18倍 → 見せ方 → 四角に戻る"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../common"))
from comic_props import *
W_, C1_, C2_ = M("FFFFFF"), M("E0A24E"), M("B87A2C"); Q = math.pi / 4

class Piece:
    """網目もようの四角いシリアル。a=回した角度。顔はいつもまっすぐ"""
    def __init__(s):
        s.o = empty(HIDE); s.r = empty((0, 0, 0), s.o); box((2.0, .5, 2.0), (0, 0, 0), C1_, s.r, .12)
        for i in range(5):
            for v in (0, 1): p = -.76 + i * .38; box((.13, .1, 1.84) if v else (1.84, .1, .13), (p, -.25, 0) if v else (0, -.25, p), C2_, s.r, .03)
        s.fo = empty((0, 0, 0), s.o); cyl(.68, .12, (0, -.3, 0), M("F3C27A"), s.fo, .03, (math.pi / 2, 0, 0)); s.f = Face(s.fo, 0, -.38, .06, 1.45)
        s.h = [ball(.17, (q * 1.2, -.15, -.1), M("FFE3C2"), s.o) for q in (-1, 1)]; s.ft = [ball(.2, (q * .4, -.1, -1.25), M("2A2438"), s.o, (1, 1.4, .8)) for q in (-1, 1)]
    def put(s, loc, t, a=0, k=1, sad=False, sq=0, up=0, legs=True):
        """loc は足もと。ダイヤ型のときは少し高くなる"""
        e = abs(math.sin(2 * a)); hb = 1.0 + .414 * e; s.o.location = (loc[0], loc[1], loc[2] + (hb + .32) * k * (1 - sq)); s.o.scale = (k * (1 + sq * .5), k, k * (1 - sq)); s.r.rotation_euler = (0, a, 0); s.f.set(t, sad)
        for q, h in zip((-1, 1), s.h): h.location = (q * (1.2 + .3 * e), -.2, -.15 + (.95 * up + .1 * math.sin(t * 22 + q) * up))
        for q, f in zip((-1, 1), s.ft): f.location = (q * (.42 - .12 * e), -.1, -hb - .18)
def cbox(x, y, k=1, col="E8590C", dia=False, name="CEREAL"):
    """シリアルの箱（実在の商品とは別のデザイン）"""
    e = empty((x, y, 0)); e.scale = (k,) * 3; box((2.1, .8, 3.0), (0, 0, 1.5), M(col), e, .05); box((1.8, .06, .62), (0, -.42, 2.45), W_, e, .04); text(name, .4, (0, -.46, 2.45), M("3A3348"), e)
    g = empty((0, -.45, 1.15), e); g.rotation_euler = (0, Q if dia else 0, 0); box((.95, .1, .95), (0, 0, 0), C1_, g, .04); [box((.07, .06, .9) if v else (.9, .06, .07), (p, -.05, 0) if v else (0, -.05, p), C2_, g, .01) for p in (-.27, 0, .27) for v in (0, 1)]; return e

P0 = Piece(); PA = Piece(); PB = Piece(); ME = Person(3); C2 = Person(0); C3 = Person(2); YG = Person(5); B1P = Person(1, True); B2P = Person(3, "2FA36B"); CO = Coins(12); HE = Hearts(); DR = drops(6, M("5CC8FF"))
B1P.g.location = B2P.g.location = (0, 0, -90)
SP = [prism([(.32 * (1 if i % 2 == 0 else .22) * math.sin(i * Q), .32 * (1 if i % 2 == 0 else .22) * math.cos(i * Q)) for i in range(8)][::-1], .1, HIDE, M("FFFBE0"), None, 0) for _ in range(6)]
hide(P0.o, PA.o, PB.o, ME, C2, C3, YG, B1P, B2P, *SP)
def sparkle(t, c, r):
    for i, s_ in enumerate(SP): u = (t * 1.3 + i / 6) % 1; a = i * 1.05 + .5; s_.location = (c[0] + math.cos(a) * r, c[1] - .7, c[2] + math.sin(a) * r); s_.scale = (max(.01, math.sin(math.pi * u) * 1.4),) * 3
floor(0, "FFF0C9")
A1 = 200; floor(A1, "FFE9CF"); CB = cbox(A1 + 1.0, .5, 1.3); BW = empty((A1 - 1.35, -1.0, 0)); bpy.ops.mesh.primitive_cone_add(radius1=.55, radius2=1.15, depth=.85, location=(0, 0, .45), vertices=40); fin(bpy.context.object, M("4FA3FF"), BW); cyl(1.02, .05, (0, 0, .89), W_, BW, 0)
for i in range(7): a = i * 2.4; o = box((.42, .16, .42), (.18 * i ** .7 * math.cos(a), .16 * i ** .7 * math.sin(a), 1.02 + .05 * (i % 3)), C1_, BW, .03); o.rotation_euler = (.9 + .3 * math.sin(i), i, .5 * i)
A2 = 400; floor(A2, "C9D0E8"); box((9, 1.6, .2), (A2, .9, 1.5), M("8E9BC9")); box((9, .2, 5.5), (A2, 1.8, 2.75), M("B5BFE0"), bevel=0)
A3 = 600; floor(A3, "E3ECFF"); box((5.4, 1.6, .22), (A3, -1.0, 1.05), M("8B5A2B")); box((4.8, 1.2, .95), (A3, -.9, .48), M("6B4226"), bevel=0); box((9, .3, 7.5), (A3, 2.6, 3.75), M("F7FAFF"), bevel=0); box((3.6, .1, 1.7), (A3, 2.4, 4.6), M("D5F2E3")); A3b = 640; floor(A3b, "FFF0C9")
A4 = 800; floor(A4, "CFEFFF"); box((5.7, .3, 3.9), (A4, .5, 4.3), M("3A3348")); box((2.65, .1, 3.5), (A4 - 1.37, .32, 4.3), M("AEB9CC"), bevel=.02); box((2.65, .1, 3.5), (A4 + 1.37, .32, 4.3), M("FF4D6D"), bevel=.02); [cyl(.12, 2.5, (A4 + q * 2.1, .6, 1.2), M("3A3348")) for q in (-1, 1)]
A5 = 1000; floor(A5, "FFF3C4"); G1 = box((1.9, 1.5, 1), (A5 - 1.5, 0, .5), M("AEB9CC"), bevel=0); G2 = box((1.9, 1.5, 1), (A5 + 1.5, 0, .5), M("FF4D6D"), bevel=0)
A6 = 1200; floor(A6, "FFF0C9"); cyl(1.9, .5, (A6, 0, .25), M("FF4D6D"), bevel=.06); cyl(2.05, .12, (A6, 0, .5), M("FFD23F"), bevel=.04)

SPIN = .5; TS = at(0, 1.35, .72); B3 = at(3, 3, 3) - .05; H4 = at(4, 1.1, .5); R18 = at(5, 2.05, 1.2); H6 = at(6, 1, 1); BRK = END - .5
events(spin=SPIN, ts=TS, b3=B3, h4=H4, r18=R18, h6=H6, brk=BRK)
def turn(t, t0, d=.32): x = cl((t - t0) / d); return Q * (1 + 2.0 * (x - 1) ** 3 + 1.0 * (x - 1) ** 2) if t > t0 else 0       # 行きすぎてカチッと止まる
def update(t):
    clear()
    if t < CUT[1]:
        q = t - SPIN - .3; dia = q > 0; P0.put((-.0, -.2, .4 * hop(t, SPIN, .34, 1)), t, turn(t, SPIN), 1.4, sq=damp(q, .13), up=1 if dia else 0)
        if dia: sparkle(t, (0, -.3, 2.4), 2.55)
        if t > TS: ME.put((-2.15, -2.0, 0), t, 3, k=.95, sad=True, sq=damp(t - TS, .2))
        return [dict(cam=((0, 0, 2.55 + shake(q)), (0, -13.8 + .9 * ease(t, SPIN, 2), 4.0)), poly=FULL, bg=("burst",) if dia else ("burst", "8FE3FF", "4FC9F5"), anc=dict(top=(0, -.5, 4.6), me=(-2.1, -2.0, 2.2)))]
    if t < CUT[2]:
        q = t - CUT[1]; CB.scale = (1.3 * (1 + .3 * damp(q, .3)), 1.3, 1.3 * (1 - damp(q, .2))); PA.put((A1 - 1.35, -.95, .95 + .1 * abs(math.sin(t * 6))), t, 0, .72, legs=False)
        return [dict(cam=((A1, 0, 2.1), (A1, -13.2 + 1.0 * ease(t, CUT[1], 2.4), 3.7)), poly=FULL, bg=("dots", "FFE3A6", "FFC861"), anc=dict(bx=(A1 + 1.0, 0, 4.2), pc=(A1 - 1.35, -1, 2.9)))]
    if t < CUT[3]:
        q = t - CUT[2]; PA.put((A2, .6, 1.6), t, 0, .8, sad=True); v = q / (CUT[3] - CUT[2])
        for p, x0, dx, f in ((C2, -4.2, 7.0, 0), (C3, 4.2, -7.0, 2)): p.put((A2 + x0 + dx * v, -1.6 - .7 * (f > 0), .1 * abs(math.sin(t * 12 + f))), t, f, k=1.15, turn=1.15 if dx > 0 else -1.15)
        return [dict(cam=((A2, 0, 1.95), (A2, -12.6, 2.9)), poly=FULL, bg=("gloom",), anc=dict(p=(A2, .4, 3.55)))]
    if t < CUT[4]:
        e = ease(t, B3 - .05, .22); u, d = split(e, 860); q = t - CUT[3]; up = ease(t, at(3, 2, 1) - .1, .3)
        B1P.put((A3 - 1.85, .3, .55), t, 1, k=1.05); B2P.put((A3 + 1.85, .3, .55), t, 2, k=1.05); YG.put((A3, .4, .75 + .25 * up), t, 5, k=1.2, hands=[(-.6, -.5, .9), (.55, -.75, .95 + .9 * up)])
        PA.put((A3 + .72, -.95, 1.55 + 1.55 * up), t, turn(t, at(3, 2.1, 1.1) + .1) if t > at(3, 2.1, 1.1) else 0, .42)
        r = [dict(cam=((A3, 0, 2.1), (A3, -12.8 + .6 * ease(t, CUT[3], 2), 3.7)), poly=u, bg=("dots",), anc=dict(y=(A3, 0, 3.7), p=(A3 + .72, -1, 3.9)))]
        if e > .02:
            v = t - B3 - .2; PB.put((A3b, -.4, 0), t, turn(t, B3), 1.35, sq=damp(v, .16), up=1); sparkle(t, (A3b, -.4, 2.2), 2.4); r.append(dict(cam=((A3b, 0, 2.1), (A3b, -12.6, 3.2)), poly=d, bg=("burst",), anc=dict(p=(A3b, -.4, 3.8))))
        return r
    if t < CUT[5]:
        w = t > H4; PA.put((A4 - 1.37, .1, 2.75), t, 0, .82, sad=True); PB.put((A4 + 1.37, .1, 2.7 + (.15 * abs(math.sin((t - H4) * 8)) if w else 0)), t, turn(t, CUT[4] + .15), .82, up=1 if w else 0)
        if w: sparkle(t, (A4 + 1.37, 0, 4.2), 1.35)
        for p, x, y, f in ((ME, -1.9, -1.8, 3), (C2, 0, -2.4, 0), (C3, 1.9, -1.8, 2)): p.put((A4 + x, y, .3 * abs(math.sin(t * 8 + f)) if w else 0), t, f, arm=1 if w else 0, k=.95)
        return [dict(cam=((A4, 0, 3.1), (A4, -14.6 + .8 * ease(t, CUT[4], 2.5), 3.6)), poly=FULL, bg=("burst", "8FE3FF", "4FC9F5"), anc=dict(o=(A4 - 1.37, 0, 5.75), n=(A4 + 1.37, 0, 5.75), top=(A4, 0, 6.3)))]
    if t < CUT[6]:
        h1 = .2 + 2.0 * ease(t, CUT[5], .5); g = back(t, R18 - .05, .4) if t > R18 - .05 else 0; h2 = h1 * (1 + .18 * g)       # 1 : 1.18
        for o, h in ((G1, h1), (G2, h2)): o.scale.z = h; o.location.z = h / 2
        w = t > R18; PA.put((A5 - 1.5, 0, h1), t, 0, .74, sad=w); PB.put((A5 + 1.5, 0, h2 + (.3 * abs(math.sin((t - R18) * 7)) if w else 0)), t, Q, .74, up=1 if w else 0)
        if w: CO.rain(t, R18 - .3, (A5, 1.6, 0), 3.2, 7, 1.0)
        return [dict(cam=((A5, 0, 2.6 + shake(t - R18)), (A5, -14.0 + .7 * ease(t, CUT[5], 2), 3.9)), poly=FULL, bg=("burst", "A5DCFF", "7CC6F7") if not w else ("burst",), anc=dict(a=(A5 - 1.5, -1, .4), b=(A5 + 1.5, -1, .4), mid=(A5, -.5, h1 + 1.0)))]
    if t < BRK:
        w = t > H6; q = t - H6 - .25; P0.put((A6, -.2, .55), t, turn(t, H6), 1.25, sq=damp(q, .15), up=1 if w else 0)
        if w: sparkle(t, (A6, -.3, 2.7), 2.35); HE.put(t, H6, (A6, .6, 2.6), 3.0, 3.0)
        for p, x, f in ((C2, -2.2, 0), (C3, 2.2, 2)): p.put((A6 + x, -1.2, .35 * abs(math.sin(t * 8 + f)) if w else 0), t, f, arm=1 if w else 0, k=1.0)
        return [dict(cam=((A6, 0, 2.6 + (shake(q) if w else 0)), (A6, -13.8, 4.0)), poly=FULL, bg=("burst", "FFC2D1", "FF9DB5") if w else ("burst", "8FE3FF", "4FC9F5"), anc=dict(p=(A6, -.4, 4.6)))]
    P0.put((0, -.2, 0), t, Q * (1 - ease(t, BRK + .04, .28)), 1.4)
    return [dict(cam=((0, 0, 2.55), (0, -13.8, 4.0)), poly=FULL, bg=("burst", "8FE3FF", "4FC9F5"), anc=dict(top=(0, -.5, 4.6)))]
run(update)
