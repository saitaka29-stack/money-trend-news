"""出口の看板：わくわくの扉の先は外 → 大人気の博物館 → 満員で入れない → 館長の看板 → 珍しい動物？ → そこは外 → 次の客が入る → ぐるぐる回る客と売上 → 冒頭へ"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../common"))
from comic_biz import *
OW = boss(3, "B3202E", "2A1B3D", True, "FFD23F"); GS = [Emo(i) for i in (0, 1, 2, 4, 5)]; G2 = [Emo(i) for i in (2, 5, 0)]; HERO = Emo(0); OUT = Emo(0)
SG = Sign("イーグレスは\nこちら!" if JA else "THIS WAY TO\nTHE EGRESS", .74 if JA else .66, 5.0, 2.3, "FFF3D6", "B3202E", "FFB400")
class Door:
    """両開きの豪華な扉。a=0 閉 1 開"""
    def __init__(s, x, y=0, k=1, glow="FFF6C9"):
        o = s.o = empty((x, y, 0)); o.scale = (k,) * 3; g = M("FFC93C"); [box((.35, .5, 4.4), (q * 1.55, 0, 2.2), g, o, .08) for q in (-1, 1)]; box((3.9, .6, .45), (0, 0, 4.5), g, o, .08); s.gl = box((2.8, .1, 4.3), (0, .15, 2.15), M(glow), o, 0); s.d = []
        for q in (-1, 1):
            h = empty((q * 1.38, -.05, 0), o); box((1.36, .16, 4.2), (-q * .68, 0, 2.15), M("A8283A"), h, .05); [box((.9, .2, 1.4), (-q * .68, 0, z), M("C93A4E"), h, .06) for z in (1.15, 3.1)]; ball(.13, (-q * 1.18, -.2, 2.15), g, h); s.d.append((q, h))
    def put(s, a):
        for q, h in s.d: h.rotation_euler = (0, 0, q * 1.75 * a)
def city(x, y=2.6):
    """外の街並み（背景）"""
    for i, (w, h, c) in enumerate(((2.0, 4.2, "F2A65A"), (1.7, 5.6, "7FB7E6"), (2.1, 3.7, "E88B9C"), (1.8, 5.0, "9CCB86"))):
        u = x - 3.0 + 2.0 * i; box((w, 1.2, h), (u, y, h / 2), M(c), bevel=.04); [box((.36, .1, .5), (u + a, y - .62, z), M("FFF6C9"), bevel=0) for a in (-.4, .4) for z in (1.2, 2.3, 3.3) if z < h - .4]
def museum(x, y, k=1, open_=True):
    e = empty((x, y, 0)); e.scale = (k,) * 3; box((6.0, 2.0, 3.4), (0, .6, 1.9), M("F7E7C8"), e, .05); box((6.8, 2.6, .3), (0, .4, .15), M("CFC3AE"), e, .05); prism([(-3.5, 0), (3.5, 0), (0, 1.6)], 2.3, (0, .5, 3.7), M("E0503F"), e, .06); box((6.9, 2.4, .32), (0, .45, 3.65), M("FFFFFF"), e, .05)
    [cyl(.26, 3.2, (u, -.55, 1.95), M("FFFFFF"), e, .04) for u in (-2.75, -1.35, 1.35, 2.75)]; box((1.7, .2, 2.5), (0, -.42, 1.5), M("5A2B1C"), e, .05); [(line([(u, 0, 4.4), (u, 0, 6.1)], .04, M("6B6478"), e), prism([(0, 0), (.9, .28), (0, .56)], .06, (u + .02, 0, 5.5), M(c), e, .01)) for u, c in ((-2.6, "3A86FF"), (2.6, "2FB344"))]; cyl(.42, .2, (0, -.72, 4.3), M("FFD23F"), e, .04, (math.pi / 2, 0, 0)); return e
class Beast:
    """想像上の珍しい動物イーグレス"""
    def __init__(s):
        o = s.o = empty(); m, n = M("A66BFF"), M("FFD23F"); ball(1.15, (0, 0, 1.45), m, o, (1.15, .9, .95), 36); [ball(.2, (u, -.75 + .3 * abs(u), z), M("7FE3D0"), o, (1, .5, 1), 14) for u, z in ((-.85, 2.0), (.9, 1.9), (.75, .8), (-.8, .85))]; s.f = Face(o, 0, -1.0, 1.55, 1.9)
        for q in (-1, 1): cone(.16, .02, .75, (q * .45, 0, 2.75), n, o, 16, 0); ball(.55, (q * 1.45, .25, 1.75), M("FF8FB3"), o, (1.1, .2, .75), 20).rotation_euler = (0, -q * .5, 0); ball(.24, (q * .55, -.1, .28), n, o, (1, 1.4, .9))
        line([(1.1, .5, 1.0), (1.7, .5, .9), (2.0, .5, 1.4), (1.75, .5, 1.75)], .11, m, o)
    def put(s, loc, t, k=1): s.o.location = loc; s.o.scale = (k,) * 3; s.o.rotation_euler = (0, .07 * math.sin(t * 6), 0); s.f.set(t)
BE = Beast(); PUF = [ball(r, HIDE, M("FFFFFF"), seg=28) for r in (1.75, 1.35, 1.35, 1.2, 1.2, .3, .2)]; CO = [coin(1.05) for _ in range(9)]
floor(0, "FFE7C2"); D0 = Door(0, .6, 1.12)
floor(100, "D9D3E8"); city(100)
floor(200, "D8E8C8"); museum(200, 1.4, 1.0)
floor(400, "F0DCC0"); PD = empty((400, .9, 0)); cyl(.75, 1.7, (0, 0, .85), M("FFFFFF"), PD, .05); cyl(.95, .2, (0, 0, 1.75), M("FFC93C"), PD, .04); ball(.75, (0, 0, 2.75), M("8B94A8"), PD, (1.1, .9, 1), 28); FP = Face(PD, 0, -.7, 2.8, 1.4); [ball(.42, (q * .85, 0, 2.95), M("8B94A8"), PD, (.8, .3, 1.1), 20) for q in (-1, 1)]; line([(0, -.7, 2.6), (0, -1.0, 2.3), (0, -1.05, 1.95)], .13, M("8B94A8"), PD)
floor(500, "CFC3AE"); box((9, .5, 7), (500, 1.3, 3.5), M("F7E7C8"), bevel=0); D5 = Door(501.4, .9, .72)
floor(600, "FFE3C2"); D6 = Door(601.9, 1.6, .62)
floor(700, "FFF0C4"); D7 = Door(701.7, .7, 1.0)
floor(800, "D9D3E8"); city(800); D8 = Door(798.5, 1.0, .95)
floor(1000, "D8E8C8"); museum(1000, .6, .92)
floor(1200, "FFF0C4"); TB = empty((1200, 0, 0)); cyl(2.75, .35, (0, 0, .18), M("FFB400"), TB, .08, v=64); cyl(2.45, .1, (0, 0, .4), M("FFF6E3"), TB, .02, v=64); [box((.5, .3, .06), (2.6 * math.cos(a), 2.6 * math.sin(a), .38), M("FFFFFF"), TB, 0) for a in (math.pi * i / 6 for i in range(12))]; MU = museum(1200, .0, .5)

TR = tm(0, 1.05, 1.0); JAM = tm(2, 2.0, 1.0); PUT = tm(3, 1.05, 2.05); SOTO = tm(4, 1.05, 1.0); IMI = tm(4, 3.55, 3.1); NEXT = tm(5, .42, .45); ROT = tm(6, 2.0, 1.2); DROP = END - .34
events(tr=TR, jam=JAM, put=PUT, soto=SOTO, imi=IMI, next=NEXT, rot=ROT, drop=DROP)
def fly(p, t, t0, x):
    """外へ飛び出して、きょとんとする"""
    f = ease(t, t0, .35); p.go((x, -1.0, 1.3 * math.sin(math.pi * f)), t, "" if f < 1 else "flat", k=1.35, up=0, rot=-.5 * math.sin(math.pi * f), hands=[(-.6, -.2, .75), (.6, -.2, .75)] if f >= 1 else [(-.7, -.2, 1.7), (.7, -.2, 1.7)], sq=bounce(t, t0 + .35, .2))
def update(t):
    hideall(OW, *GS, *G2, HERO, OUT, SG, BE, *PUF, *CO)
    if t < CUT[1] or t >= DROP:
        tt = t if t < CUT[1] else t - DROP; a = .12 + .06 * math.sin(tt * 16) if tt < TR - .3 else .18 + .82 * ease(tt, TR - .3, .25); D0.put(a); e = ease(tt, TR - .02, .2) if t < CUT[1] else 0; u, d = split(e, 900); D0.gl.hide_render = False
        run = ease(tt, TR - .25, .25); HERO.go((-1.25 + 1.25 * run, -1.7 + 1.6 * run, .3 * abs(math.sin(tt * 9))), t, "", k=1.15, arm=1, turn=.5)
        r = [shot(0, 13.4 - .9 * ease(tt, 0, TR), 2.95, 3.7, u, ("burst",), g=(0, 0, 5.2))]
        if e > .02: fly(OUT, tt, TR, 100); r.append(shot(100, 12.6, 1.0 + shake(tt, TR + .35, .12), 3.0, d, ("dots", "BFE9FF", "6CC3F5"), o=(100, -1, 3.4)))
        return r
    if t < CUT[2]:
        for i, g in enumerate(GS): x = (-2.4, -1.2, .1, 1.35, 2.5)[i]; f = ease(t, CUT[1] + .15 + .12 * i, .5); g.go((200 + x * f + (5 if x > 0 else -5) * (1 - f), -1.9 - .5 * (i % 2), .35 * abs(math.sin(t * 8 + i))), t, "", k=.95, arm=1 if i % 2 else None, ph=i)
        OW.go((200, .3, .3), t, "laugh", k=.95, hands=[(-.8, -.3, 1.6 + .15 * math.sin(t * 13)), (.8, -.3, 1.6 - .15 * math.sin(t * 13))])
        return [shot(200, 15.2 - 1.4 * ease(t, CUT[1], 2.4), 3.0, 3.9, bg=("burst", "A5DCFF", "7CC6F7"))]
    if t < CUT[3]:
        e = ease(t, JAM - .05, .22); u, d = split(e, 960); FP.set(t)
        for i, g in enumerate(GS): x = (-2.2, -1.15, 0, 1.15, 2.2)[i]; g.go((400 + x + .06 * math.sin(t * 9 + i), -1.2 - .8 * (i % 2), .08 * abs(math.sin(t * 9 + i * 2))), t, "laugh" if i in (1, 3) else "", k=1.12, ph=i)
        r = [shot(400, 12.8, 2.5 - .3 * e, 3.7, u, ("dots", "FFE3A6", "FFC861"), b=(400, 0, 4.0))]
        if e > .02:
            D5.put(.02 * (1 + math.sin(t * 40)))
            for i, g in enumerate(G2): g.go((497.9 + 1.45 * i, -.8, .12 * abs(math.sin(t * 13 + i))), t, "angry", k=1.12, turn=.35, hands=[(-.55, -.4, 1.0), (.5, -.62, 1.5 + .25 * math.sin(t * 26 + i))], ph=i)
            r.append(shot(500, 12.6, .75, 3.0, d, ("dots",), o=(499.3, -1, 3.0)))
        return r
    if t < CUT[4]:
        f = ease(t, PUT - .2, .2); p = t > PUT; OW.go((598.2 if p or True else 0, -.9, .2 * abs(math.sin((t - PUT) * 8)) if p else 0), t, "laugh" if t > PUT + .6 else "", k=1.25, turn=.2, hands=[(-.55, -.2, .85), (.72, -.45, 1.6)] if p else [(-.18, -.66, 1.15), (.18, -.66, 1.15)]); D6.put(.0)
        SG.put((600.45, 0, 5.0 + 8 * (1 - f)), .98, .07 * math.sin((t - PUT) * 22) * math.exp(-max(0, t - PUT) * 4))
        return [shot(600, 13.4 - .5 * ease(t, PUT, .3), 2.95 + shake(t, PUT, .16), 3.6, bg=("dots", "E7D3FF", "C4A3F2") if not p else ("burst",), o=(598.2, -1, 3.5))]
    if t < CUT[5]:
        if t < SOTO - .12:
            D7.put(.1 + .05 * math.sin(t * 14)); HERO.go((698.5 + .8 * ease(t, CUT[4], SOTO - CUT[4]), -1.2, .2 * abs(math.sin(t * 9))), t, "", k=1.2, turn=.4, hands=[(-.6, -.2, .9), (.55, -.5, 1.0)]); s = back(t, CUT[4] + .2, .35); c = (700.0, -.4, 5.9)
            for o, (x, z) in zip(PUF, ((0, 0), (-1.45, -.15), (1.45, -.1), (-.7, .75), (.8, .7), (-1.0, -1.9), (-1.2, -2.45))): o.location = (c[0] + x * s, 1.2, c[2] + z * s); o.scale = (max(.001, s), .3, max(.001, s))
            BE.put((c[0], -.3, c[2] - 1.35 * s), t, max(.001, .92 * s)); return [shot(700, 13.6, 3.2, 3.8, bg=("dots", "FFE3A6", "FFC861"), g=(700, -1, 7.6))]
        D8.put(1 - ease(t, SOTO + .45, .15)); fly(OUT, t, SOTO, 800.6); return [shot(800, 13.2 - .7 * ease(t, IMI - .1, .3), 2.8 + shake(t, SOTO + .6, .12) + shake(t, IMI, .1), 3.7, bg=("dots", "BFE9FF", "6CC3F5") if t < IMI else ("burst", "FFB3A8", "FF8A7A"), o=(800.6, -1, 3.5))]
    if t < CUT[6]:
        n = t > NEXT; OW.go((1000, -.6, .28), t, "laugh" if n else "", k=.9, hands=[(-.85, -.3, 1.3 + .25 * math.sin(t * 14)), (.85, -.3, 1.3 + .25 * math.sin(t * 14 + 1))])
        for i, g in enumerate(GS + [G2[0]]):                       # 左から入り、右へ出ていく
            u = ((t - CUT[5]) * (.42 if n else .3) + i / 6) % 1; x = -4.6 + 9.2 * u; inside = abs(x) < .55; g.go((1000 + x, -1.9 - .4 * (i % 2), .25 * abs(math.sin(t * 11 + i))), t, "flat" if x > .55 else "", k=.98, turn=.7, ph=i)
        for i, o in enumerate(CO[:5]): u = (t - NEXT) * 1.2 - i * .2; u = u % 1 if u > 0 else 0; o.location = (998.2 + .5 * i * .6, -1.4, 3.0 + 2.6 * u) if u > 0 else HIDE; o.scale = (max(.01, 1.2 * math.sin(math.pi * u)),) * 3
        return [shot(1000, 13.6 - .6 * ease(t, NEXT, .3), 2.9, 3.7, bg=("speed",), l=(998.2, -2, 3.4), r=(1001.9, -2, 3.4))]
    r_ = t > ROT; TB.rotation_euler = (0, 0, t * 1.0 + (max(0, t - ROT) * 2.6)); k = .5 + (.12 * ease(t, CUT[6] + .15, .3) if not r_ else 0); MU.scale = (k * 1.05 if not r_ else .55, k, .55); MU.location = (1200, 0, .4)
    for i, g in enumerate(GS + G2[:1]): a = t * 1.0 + max(0, t - ROT) * 2.6 + math.pi * i / 3; g.go((1200 + 2.45 * math.cos(a), 2.2 * math.sin(a), .42 + (.15 * abs(math.sin(t * 11 + i)) if r_ else 0)), t, "laugh" if r_ and i % 2 else "", k=.78, arm=1 if r_ else 0, ph=i)
    if r_:
        for i, o in enumerate(CO): u = ((t - ROT) * 1.1 + i / 9) % 1; o.location = (1200 + (i * 4 % 9 / 4 - 1) * 2.2, -.5, 3.0 + 3.4 * u); o.scale = (max(.01, 1.3 * math.sin(math.pi * u)),) * 3; o.rotation_euler = (0, 0, t * 5 + i)
    return [shot(1200, 13.0 - .5 * ease(t, ROT, .3), 2.5 + shake(t, ROT, .12), 4.6, bg=("dots", "FFE3A6", "FFC861") if not r_ else ("burst",), g=(1200, 0, 4))]
run(update)
