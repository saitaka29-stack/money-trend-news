"""値上げの駆け込みレース。4月の減税の門が閉まる前に、食品が走り込む。漫画風"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../common"))
from manga import *
u = lambda i, k: S[i] + D[i] * k
def gate(r, z0=0):
    g = empty((0, 0, z0), r); [box((.5, .5, 3.6), (q * 2.45, 0, 1.8), WH, g, .05) for q in (-1, 1)]; b = box((5.9, .6, 1.15), (0, 0, 4.0), RED, g, .06); label("4月 消費税ダウン", .62, (0, -.31, 4.0), WH, b, g)
    dr = []
    for q in (-1, 1):
        e = empty((0, .1, 0), g); box((2.2, .16, 3.35), (0, 0, 1.7), G1, e, .03); [box((.07, .2, 3.3), (x, -.02, 1.7), BK, e, 0) for x in (-.8, -.4, 0, .4, .8)]; dr.append(e)
    def doors(o):
        for q, e in zip((-1, 1), dr): e.location.x = q * (1.1 + 2.3 * o); e.location.y = .5
    return g, doors
def team(r, up=True):
    G = [bread(r), cheese(r), pack(r, "冷凍", WH, YEL), pack(r, "カレー", RED, WH), pack(r, "チップス", YEL, WH)]
    for g, k in zip(G, (1.5, 1.35, 1.75, 1.75, 1.75)):
        if up: sign(g[0], "値上げ", 1.15, .5, .33, WH, RED, stick=.5, loc=(0, .3, k + .3))
    return G

@shot("1G", 0, S[1], 1040, 640)
def f(r):
    g, dr = gate(r)
    def up(t): dr(.75 - .3 * ease(t, 0, 4.5) + .01 * math.sin(t * 50)); return view(0, 2.75, 7.6 - .5 * ease(t, 0, 4), -.6)
    return up
@shot("1R", 0, S[1], 1040, 1225)
def f(r):
    G = team(r); X_ = [(-1.55, -1.2), (1.45, -1.0), (0, -2.2), (-.75, .9), (1.9, 1.3)]
    def up(t):
        for i, (g, fc, B) in enumerate(G):
            x, y = X_[i]; at(g, x + .06 * math.sin(t * 7 + i), y + .35 * math.sin(t * 2.2 + i * 2) , .55 + .22 * abs(math.sin(t * 15 + i)) + (y > 0) * .75); g.rotation_euler = (.1, .07 * math.sin(t * 15 + i), 0); B.run(t + i * .13, 15, 1.1); fc.set(t, ("x a grit sweat", "n a open", "n a grit sweat", "x a open", "w a open")[i])
        return view(0, .75, 5.6, 1.6)
    return up
@shot("2C", S[1], S[2], 1040, 1880)
def f(r):
    G = []; rn = random.Random(2)
    for j in range(11):
        for i in range(5):
            k = (i * 2 + j) % 4; g = (bread, cheese, lambda p: pack(p, "冷凍", WH, YEL), lambda p: pack(p, "カレー"))[k](r); G.append((g, (i - 2) * 1.75 + (j % 2) * .8 - .4, j * 1.9 - 3.8, rn.random() * 6))
    def up(t):
        for (g, fc, B), x, y, ph in G: at(g, x, y - 1.2 * ease(t, S[1], 6), .55 + .2 * abs(math.sin(t * 8 + ph))); B.run(t + ph, 12, .8); fc.set(t, ("n a open", "n a grit", "h open", "x a grit")[int(ph) % 4], ph)
        e = ease(t, S[1] + .1, 5); return (0, 3.0 + 1.5 * e, .2), (0, -7.5 - 2 * e, 6.5 + 3.2 * e)
    return up
@shot("3T", S[2], S[3], 1040, 1880)
def f(r):
    K = []
    for x, n, c in ((-1.4, 2, WH), (1.4, 5, RED)):
        for i in range(n): b = empty(parent=r); box((1.7, 1.0, .82), (0, 0, .41), c, b, .06); K.append((b, x, i, n, MFace(b, 0, -.53, .5, .75)))
    box((6.5, 1.6, .2), (0, 0, -.1), BK, r)
    def up(t):
        for b, x, i, n, fc in K: a = S[2] + .05 + (i * .12 if n == 2 else .3 + i * .16); at(b, x + .015 * math.sin(t * 30 + i) * (n == 5), 0, i * .84 + 7 * (1 - ease(t, a, .2))); fc.set(t, "n s frown" if n == 2 else "n a open" if i == 4 else "x a grit", i)
        return view(0, 1.7, 5.6, 1.2)
    return up
@shot("4A", S[3], S[4], 1040, 900)
def f(r):
    g, fc, B = bread(r); k = weight(r, "原材料", 1.35); sg, _ = sign(r, "値上げ", 1.5, .65, .45, WH, RED, stick=.9, loc=(0, 0, 0))
    def up(t):
        q = cl((t - S[3] - .35) / .15); at(g, .02 * math.sin(t * 40), 0, .3, (1.08, 1, .86) if q == 1 else 1); at(k, 0, 0, 5 - 3.65 * q); fc.set(t, "x s grit sweat"); B.pose((0, 2.6), (0, -2.6)); at(sg, 2.0, .2, -1.5 + 2.6 * ease(t, u(3, .28), .3)); return view(.35, 1.1, 5.4, .3)
    return up
@shot("4B", S[3], S[4], 1040, 940)
def f(r):
    b = empty(parent=r); box((2.3, .3, 2.1), (0, 0, 1.05), WH, b, .06); h = box((2.32, .32, .62), (0, 0, 2.0), RED, b, .05); label("4月", .52, (0, -.17, 2.0), WH, h, b); [cyl(.06, .4, (x, -.05, 2.35), BK, b, 0) for x in (-.7, .7)]; fc = MFace(b, 0, -.19, .98, 1.15)
    def up(t): at(b, 0, 0, .05 * math.sin(t * 4)); b.rotation_euler = (0, .06 * math.sin(t * 3), .25 * math.sin(t * 1.7)); fc.set(t, "n a smile"); return view(0, .05, 5.7 - .4 * ease(t, u(3, .4), 2.5), .2)
    return up
@shot("5J", S[4], S[5], 1040, 1880)
def f(r):
    g, fc, B = bread(r); sg, _ = sign(g, "値上げ", 1.3, .6, .4, RED, WH, stick=.6, loc=(0, .3, 1.75)); O = [cheese(r), pack(r, "冷凍", WH, YEL), pack(r, "カレー", G2, WH), pack(r, "チップス", YEL, WH)]
    for (o, *_), k in zip(O, (1.25, 1.65, 1.65, 1.65)): sign(o, "↓安い", .95, .42, .28, YEL, BK, stick=.4, loc=(0, .3, k + .2))
    X_ = [(-1.75, -.7, .1), (1.75, -.7, .1), (-1.45, 1.3, 1.75), (1.45, 1.3, 1.75)]; H = u(4, .62)
    def up(t):
        at(g, .02 * math.sin(t * 45) * (t > H), .2, .55); fc.set(t, "h open" if t < H else "w s wave sweat"); B.pose((0, .9), (0, -.9))
        for i, (o, fo, Bo) in enumerate(O): x, y, z = X_[i]; at(o, x, y, z + (.1 * abs(math.sin(t * 7 + i)) if t < H else 0), .85); o.rotation_euler = (0, 0, (.75 if x < 0 else -.75) * ease(t, H - .1, .15)); fo.set(t, "h smile blush" if t < H else "w a frown", i); Bo.pose((0, .4), (0, -.4))
        return view(0, .95, 5.4 - .6 * ease(t, H, .3), .6)
    return up
@shot("6S", S[5], S[6], 1040, 1880)
def f(r):
    g, dr = gate(r); G = team(r, False); C_ = u(5, .72)
    def up(t):
        dr(.95 * (1 - ease(t, C_ - .5, .5)))
        for i, (o, fc, B) in enumerate(G):
            a = S[5] - .5 + i * .32; y = 6 - 9.5 * cl((t - a) / .9); x = (-1.5, 1.5, 0, -.8, .9)[i]; y = max(y, (-2.3, -2.2, -3.0, -1.2, -1.1)[i]); mv = t < a + .85; at(o, x * (1 if y < 0 else .6), y, .55 + (.2 * abs(math.sin(t * 15 + i)) if mv else hop(t, C_ + .1 + i * .06, .4, .4)))
            (B.run(t + i * .1, 15, 1.1) if mv else B.pose((0, 2.6), (0, -2.6))); fc.set(t, "x a grit sweat" if mv else "h open blush")
        return view(0, 1.9, 7.2, 1.0)
    return up
@shot("7A", S[6], u(6, .5), 1040, 1880)
def f(r):
    b = empty(parent=r); o = prism([(-1.2, 0), (1.2, 0), (1.2, 1.5), (0, 2.3), (-1.2, 1.5)], .25, (0, 0, 0), WH, b, .08); disc(.14, .14, (0, -.15, 1.85), BK, b); label("¥", .6, (0, -.14, 1.4), RED, o, b); fc = MFace(b, 0, -.16, .75, 1.2); B = Body(b, 1.15, .8)
    def up(t): at(b, 0, 0, .3 + .12 * abs(math.sin(t * 6))); b.rotation_euler = (0, .06 * math.sin(t * 6), 0); fc.set(t, "n s wave"); B.pose((0, .8), (0, -.8)); return view(0, 1.0, 4.6, .3)
    return up
@shot("7B", u(6, .48), END, 1040, 1880)
def f(r):
    b = empty(parent=r); cyl(1.2, .35, (0, 0, 1.2), YEL, b, .05, (math.pi / 2, 0, 0), 64); cyl(1.0, .1, (0, -.17, 1.2), WH, b, .01, (math.pi / 2, 0, 0), 64); [ball(.3, (q * .72, 0, 2.38), RED, b) for q in (-1, 1)]
    for i in range(12): a = i * math.pi / 6; box((.06, .03, .14), (.87 * math.sin(a), -.23, 1.2 + .87 * math.cos(a)), BK, b, 0).rotation_euler = (0, a, 0)
    m = empty((0, -.27, 1.2), b); box((.07, .03, .72), (0, 0, .36), RED, m, 0); fc = MFace(b, 0, -.3, 1.08, 1.05); B = Body(b, 1.1, 1.0)
    def up(t):
        a = u(6, .5); at(b, .03 * math.sin(t * 50) * (t < a + .7), 0, .25 + hop(t, a, .4, .5)); m.rotation_euler = (0, t * 5, 0); fc.set(t, "n a open" if t < u(6, 1) else "n a smile"); B.pose((0, 2.3), (0, -2.3)); return view(0, 1.0, 4.9 - .5 * ease(t, a, 2), .2)
    return up
go()
