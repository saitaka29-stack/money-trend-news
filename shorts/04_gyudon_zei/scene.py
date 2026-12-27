"""牛丼2杯の対決：店内(赤)と持ち帰り(黄)。漫画風"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../common"))
from manga import *
u = lambda i, k: S[i] + D[i] * k
END0 = S[1]

def duel(col, side):
    def f(r):
        d, fc = don(r, col)
        def up(t):
            j = .025 * math.sin(t * 38 + side); at(d, j, 0, -.35 + .03 * math.sin(t * 6)); d.rotation_euler = (0, .05 * side, -.38 * side)
            fc.set(t, "n a grit" if t < u(0, .72) else "w a gape sweat"); z = 3.0 - .35 * ease(t, 0, 4)
            return view(0, -.12, z, .9)
        return up
    return f
shot("1L", 0, END0, 570, 1280)(duel(RED, -1)); shot("1R", 0, END0, 555, 1280)(duel(YEL, 1))

@shot("2N", S[1], S[2], 1040, 740)
def f(r):
    p, fc, B, b, h = person(r, hair=BK, cloth=G2); d = box((4.6, .8, 1.0), (0, -.9, .1), WH, r, .05); box((4.7, .1, .16), (0, -1.33, .5), RED, r, .02)
    label("ニュース", .5, (0, -1.31, .08), BK, d, r); q, _ = sign(r, "8%→1%", 1.75, 1.0, .46, YEL, loc=(1.75, .3, 1.35)); prism([(-.08, -.4), (.08, -.4), (.08, 0), (-.08, 0)], .06, (-.65, -1.2, 1.0), BK, r); ball(.14, (-.65, -1.2, 1.08), BK, r)
    def up(t):
        at(p, -.35, .2, .1 + .03 * abs(math.sin(t * 8))); fc.set(t, "n a open" if int(t * 7) % 2 else "n a smile"); B.pose((0, .3), (-.3, -1.9)); h.rotation_euler = (0, .05 * math.sin(t * 5), 0)
        q.scale = (max(.01, back(t, u(1, .55), .25)),) * 3; q.location.y = .3 if t > u(1, .55) else 50; return view(.35, 1.02, 5.1 - .3 * ease(t, S[1], 3), .5)
    return up
@shot("2W", S[1], S[2], 1040, 1080)
def f(r):
    G = [bread(r), cheese(r), pack(r, "冷凍", WH, YEL)]; w8, w1 = weight(r, "8%", 1.45), weight(r, "1%", .62, YEL, BK); H = u(1, .74)
    def up(t):
        on = t < H
        for i, (g, fc, B) in enumerate(G):
            q = 0 if on else abs(math.sin((t - H) * 7 + i * .9)) * .55; at(g, -1.65 + i * 1.65, 0, .55 + q, (1.05, 1, .8 + .02 * math.sin(t * 30 + i)) if on else 1)
            fc.set(t, "x s grit sweat" if on else "h open blush", i); B.pose((0, 2.7), (0, -2.7)) if on or q > .1 else B.pose((0, .8), (0, -.8))
        at(w8, 0, 0, 1.62 if on else 1.62 + 9 * (t - H) ** 1.5); at(w1, 0, -.3, 6 - 3.75 * ease(t, H + .1, .25) + (0 if t < H + .35 else .3 * abs(math.sin((t - H) * 7)))) 
        return view(0, .35, 6.0, .8)
    return up
@shot("3D", S[2], S[3], 1040, 1880)
def f(r):
    d, fc = don(r, RED); w = weight(r, "10%", 1.25); H = u(2, .5)
    def up(t):
        k = cl((t - H) / .12); s = 1 - .22 * math.sin(math.pi * cl((t - H) / .3)) if t > H else 1
        at(d, .02 * math.sin(t * 45) * (t > H), 0, -.3 + (hop(t, S[2] + .1, .4, .3) + hop(t, S[2] + .6, .4, .3) + hop(t, S[2] + 1.1, .4, .3) if t < H else 0), (1 / s, 1 / s, s)); at(w, 0, 0, 6.5 - 5.62 * k - .3 * (1 - s) * (k == 1))
        fc.set(t, "h open blush" if t < H - .1 else "w s gape sweat tear" if t < H + .9 else "x s wave sweat tear"); return view(0, .55, 3.9 - .4 * ease(t, H, .5), .7)
    return up
def calc(col, big, i0):
    def f(r):
        d, fc = don(r, col); w = weight(r, "10%", .95) if big else weight(r, "1%", .5, YEL, BK)
        def up(t):
            q = .02 * math.sin(t * 40) if big else .16 * abs(math.sin(t * 6)); at(d, -1.25 + (q if big else 0), 0, -.25 + (0 if big else q)); at(w, -1.25, 0, 1.17 + (0 if big else q + .05))
            fc.set(t, "x s wave sweat" if big else "h smile blush"); return view(0, .72, 5.2, .6)
        return up
    return f
shot("4A", S[3], S[4], 1040, 660)(calc(RED, True, 0)); shot("4B", S[3], S[4], 1040, 660)(calc(YEL, False, 0))
@shot("5A", S[4], S[5], 1040, 760)
def f(r):
    p, fc, B, b, h = person(r, apron=True, band=True)
    def up(t):
        at(p, .02 * math.sin(t * 50), 0, 0); fc.set(t, "w s gape sweat"); B.pose((0, 2.6), (0, -2.6)); return view(0, 1.55, 3.3 - .5 * ease(t, S[4], 1.5), .1)
    return up
@shot("5B", S[4], S[5], 1040, 1060)
def f(r):
    C = [person(r, hair=h, cloth=c, skirt=k) for h, c, k in ((BK, YEL, False), (G3, WH, True), (BK, G1, False), (G3, RED, True))]
    sg, _ = sign(r, "お弁当・お惣菜", 3.3, .8, .42, YEL, loc=(2.2, .8, 2.6)); [cyl(.06, 2.7, (x, .85, 1.3), BK, r, 0) for x in (.75, 3.65)]; box((3.2, .8, 1.0), (2.2, .8, .5), WH, r)
    for i in range(6): box((.42, .5, .16), (.95 + i * .5, .7, 1.1), RED if i % 2 else G2, r, .03)
    def up(t):
        a = t - u(4, .28)
        for i, (p, fc, B, b, h) in enumerate(C): x = -5.2 - i * 1.25 + 3.3 * max(0, a); at(p, min(x, 1.7 - i * 1.15), -.7, .1 + .12 * abs(math.sin(t * 16 + i))); B.run(t + i * .1, 16, .9); p.rotation_euler = (0, .12, .75); fc.set(t, "h open blush")
        return view(0, .75, 7.2, .8)
    return up
@shot("6A", S[5], u(5, .5), 1040, 1880)
def f(r):
    a, b_ = person(r, apron=True, band=True), person(r, hair=G3, cloth=G2, apron=True); sa, _ = sign(r, "牛丼", 1.5, .7, .5, RED, WH, loc=(-1.15, .7, 2.75)); sb, _ = sign(r, "ラーメン", 1.7, .7, .4, WH, loc=(1.15, .7, 2.75))
    def up(t):
        for q, (p, fc, B, b, h) in ((-1, a), (1, b_)): at(p, q * (1.12 + .02 * math.sin(t * 40)), 0, 0); p.rotation_euler = (0, 0, -q * .65); fc.set(t, "n a grit"); B.pose((0, .7), (0, -.7))
        return view(0, .95, 4.7 - .4 * ease(t, S[5], 1.8), .3)
    return up
@shot("6B", u(5, .48), S[6], 1040, 1880)
def f(r):
    k, fk, Bk = pack(r, "お惣菜", RED, YEL); p, fc, B, b, h = person(r, apron=True, band=True)
    def up(t):
        e = ease(t, u(5, .5), .6); at(k, .1, 2, -1.0 + 1.9 * e, 2.75); fk.set(t, "n a grit"); Bk.pose((0, 1.9), (0, -1.9)); at(p, -1.3, -1.5, -1.35, .75); p.rotation_euler = (0, 0, 0); fc.set(t, "w s gape sweat"); B.pose((0, 2.5), (0, -2.5)); return view(0, 1.0, 5.2, -.6)
    return up
@shot("7A", S[6], u(6, .47), 1040, 1880)
def f(r):
    p, fc, B, b, h = person(r, hair=BK, cloth=WH); d, fd = don(r, RED); k, fk, Bk = pack(r, "お惣菜", YEL, WH)
    def up(t):
        q = math.sin(t * 4); at(p, 0, 0, -.6); h.rotation_euler = (0, .1 * q, .55 * q); fc.set(t, "n s wave"); B.pose((0, 1.45), (0, -1.45))
        at(d, -1.45, -.3, 1.05 + .12 * max(0, q), .8); at(k, 1.45, -.3, 1.3 + .12 * max(0, -q), .78); fd.set(t, "h open blush"); fk.set(t, "h open blush"); Bk.pose((0, .7), (0, -.7)); return view(0, .95, 4.9, .3)
    return up
@shot("7B", u(6, .45), END, 1040, 1880)
def f(r):
    p, fc, B, b, h = person(r, apron=True, band=True); d, fd = don(r, RED)
    def up(t):
        a = u(6, .47); at(p, 0, 0, -.45 + hop(t, a, .4, .5)); fc.set(t, "n a open" if t < u(6, 1) else "n a smile"); B.pose((0, .75), (-2.9, -.1)); at(d, -1.45, -.6, -.35 + .12 * abs(math.sin(t * 6)), .6); fd.set(t, "n a smile"); return view(-.1, 1.0, 4.4 - .5 * ease(t, a, 2.4), -.5)
    return up
go()
