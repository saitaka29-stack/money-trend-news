"""王様だったお米の転落。倉庫にあふれる仲間。漫画風"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../common"))
from manga import *
u = lambda i, k: S[i] + D[i] * k
FALL, LAND = 1.0, 1.9
def ped(r, x=0, z=0):
    e = empty((x, 0, z), r); box((2.0, 1.4, 1.2), (0, 0, -.6), WH, e, .04); box((2.3, 1.6, .22), (0, 0, -.05), YEL, e, .04); box((2.3, 1.6, .25), (0, 0, -1.25), WH, e, .04); return e
@shot("1K", 0, S[1], 1040, 1320)
def f(r):
    k, fc, B, c = kome(r, True); e = ped(r); box((12, 5, .2), (0, 1, -1.5), WH, r, 0)
    def up(t):
        q = cl((t - FALL) / (LAND - FALL)); x = 1.55 * q; z = .55 + 1.2 * math.sin(math.pi * min(1, q * 1.1)) * (q < .9) - 1.4 * q * q; at(k, x, -1.0 * q, z if t >= FALL else .55 + .02 * math.sin(t * 5)); s = 1 - .3 * math.sin(math.pi * cl((t - LAND) / .3))
        k.scale = (1 / s, 1 / s, s); k.rotation_euler = (0, 2 * math.pi * q if q < 1 else .12, 0); c.location = (0, 0, 1.7) if t < FALL else (-.1 - .5 * q, 0, 1.7 + .9 * math.sin(math.pi * q) - .02); c.rotation_euler = (0, -.7 * q, 0)
        fc.set(t, "n a smile" if t < FALL - .1 else "w s gape sweat" if t < LAND else "x s wave tear"); B.pose((0, 1.0), (0, -1.0)) if t < FALL else B.pose((0, 2.6), (0, -2.6)) if t < LAND else B.pose((0, .7), (0, -.7)); return view(.1 + .4 * q, .75, 5.3 - .4 * ease(t, 0, 1), .5)
    return up
@shot("2A", S[1], S[2], 540, 1290)
def f(r):
    k, fc, B, c = kome(r, True); e = ped(r)
    def up(t): at(k, 0, 0, .55 + .05 * math.sin(t * 5)); fc.set(t, "n a smile blush"); B.pose((0, 1.0), (0, -1.0)); return view(0, .5, 3.0, -.5)
    return up
@shot("2B", S[1], S[2], 540, 1290)
def f(r):
    k, fc, B, c = kome(r); c = kome(r, True)[3]; c.parent = r; at(c, .5, -.7, -.25); c.rotation_euler = (.3, 1.2, 0)
    for o in r.children:
        if o not in (k, c): [setattr(q, "hide_render", True) for q in o.children_recursive]
    def up(t): at(k, -.15, 0, .45, (1, 1, .9)); k.rotation_euler = (0, -.1, 0); fc.set(t, "x s wave tear"); B.pose((0, .3), (0, -.3)); return view(0, .85, 3.0, .5)
    return up
def bags(r, n, w, dx=1.4, dz=1.62, rnd=1):
    out = []; rn = random.Random(rnd)
    for j in range(n):
        for i in range(w - j % 2):
            o = kome(r); [setattr(q, "hide_render", True) for l in o[2].A + o[2].L for q in l.e.children]; at(o[0], (i - (w - 1 - j % 2) / 2) * dx, rn.uniform(-.1, .1), j * dz * .93); o[0].rotation_euler = (0, rn.uniform(-.05, .05), 0); out.append((*o, rn.random() * 6))
    return out
@shot("3W", S[2], S[3], 1040, 1880)
def f(r):
    G = bags(r, 4, 4); box((8.4, .3, 1.5), (0, -1.0, 7.0), RED, r); w = box((3.6, .1, .9), (0, -1.2, 6.95), WH, r); label("米ぐら", .62, (0, -1.26, 6.95), BK, w, r); [box((1.4, .5, 6.5), (q * 3.6, -1, 3.1), WH, r) for q in (-1, 1)]; box((16, 30, .2), (0, -9, -.12), G1, r, 0); A = u(2, .33); dr = []
    for q in (-1, 1):
        e = empty((0, -.85, 0), r); box((3.0, .15, 6.4), (0, 0, 3.1), G2, e, .02); [box((2.9, .18, .08), (0, 0, z), BK, e, 0) for z in (.9, 2.4, 3.9, 5.4)]; box((.14, .2, .8), (-q * 1.15, -.1, 3.0), BK, e); dr.append((q, e))
    def up(t):
        o = ease(t, A, .35); [setattr(e.location, "x", q * (1.5 + 2.75 * o) + .03 * math.sin(t * 50) * (t < A)) for q, e in dr]
        for k, fc, B, c, ph in G: fc.set(t, ("n s wave sweat", "x s grit", "w s gape", "n smile")[int(ph) % 4], ph); k.scale = (1 + .02 * math.sin(t * 20 + ph),) * 3
        return view(0, 3.2, 8.2 - 1.6 * ease(t, A + .1, 1.5), 1.0)
    return up
@shot("4M", S[3], S[4], 1040, 1880)
def f(r):
    G = bags(r, 12, 8, rnd=4); [setattr(g[0].location, 'z', g[0].location.z - 4.5) for g in G]
    def up(t):
        for i, (k, fc, B, c, ph) in enumerate(G): fc.set(t, ("n s wave sweat", "x s grit", "w s gape sweat", "x a grit", "n s frown")[int(ph) % 5], ph); k.rotation_euler = (0, .06 * math.sin(t * 9 + ph), 0)
        e = ease(t, S[3], 2.6); return view(0, 3.2 + 1.9 * e, 3.6 + 5.9 * e, 1.5)
    return up
@shot("5A", S[4], S[5], 1040, 660)
def f(r):
    k, fc, B, c = kome(r, old=True); W_ = [line([(q * .9 + a * math.cos(b) , .3, 2.0 - a * math.sin(b)) for a, b in [(0, 0), (.9, .3)]], .012, BK, r) for q in ()]
    def up(t): at(k, -.9, 0, .1, (1, 1, .95)); k.rotation_euler = (0, .08 * math.sin(t * 2), 0); fc.set(t, "x s wave sweat"); B.pose((0, .25), (0, -.25)); return view(0, .85, 4.7, .3)
    return up
@shot("5B", S[4], S[5], 1040, 660)
def f(r):
    k, fc, B, c = kome(r); Co = []
    for i in range(9): e = empty(parent=r); o = cyl(.26, .09, (0, 0, 0), YEL, e, .015, (math.pi / 2, 0, 0)); label("円", .28, (0, -.05, 0), BK, o, e); Co.append(e)
    def up(t):
        at(k, 1.1, 0, .1); fc.set(t, "w s gape sweat"); B.pose((0, 2.4), (0, -2.4))
        for i, e in enumerate(Co): q = (t * .9 + i / 9) % 1; at(e, .5 - 3.4 * q, -.6, .9 + 1.5 * math.sin(math.pi * q * .8) - .3 * (i % 3)); e.rotation_euler = (0, 0, t * 9 + i)
        return view(0, .85, 4.7, .3)
    return up
@shot("6S", S[5], S[6], 1040, 1880)
def f(r):
    k, fc, B, c = kome(r); sg, _ = sign(k, "特売", 1.7, .85, .65, RED, WH, stick=.7, loc=(0, .4, 2.45)); O = bags(r, 1, 4, 1.45)
    def up(t):
        at(k, 0, -1.2, .55 + .3 * abs(math.sin(t * 9))); k.rotation_euler = (0, .08 * math.sin(t * 9), 0); fc.set(t, "x a open sweat" if int(t * 5) % 3 else "x a grit sweat"); B.pose((0, 2.5 + .3 * math.sin(t * 18)), (0, -2.5 + .3 * math.sin(t * 18)))
        for i, (o, f2, *_, ph) in enumerate(O): at(o, (i - 1.5) * 1.5, .9, 1.0 + .2 * abs(math.sin(t * 9 + 1 + i)), .8); f2.set(t, "n s open")
        return view(0, 1.35, 4.8 - .3 * ease(t, S[5], 1.5), .7)
    return up
@shot("7A", S[6], u(6, .52), 1040, 640)
def f(r):
    k, fc, B, c = kome(r, True); H = [person(r, hair=h, cloth=w) for h, w in ((BK, YEL), (G3, WH))]
    def up(t):
        at(k, -.1, 0, 1.0 + .5 * ease(t, S[6], .8), .9); fc.set(t, "n a smile blush"); B.pose((0, 1), (0, -1))
        for q, (p, f2, b2, *_) in zip((-1, 1), H): at(p, q * 2.0, .3, .15 + .15 * abs(math.sin(t * 10 + q))); p.rotation_euler = (0, 0, -q * .8); f2.set(t, "w s open"); b2.pose((0, 2.5), (0, -2.5))
        return view(0, 1.75, 6.4, .3)
    return up
@shot("7B", S[6], u(6, .52), 1040, 700)
def f(r):
    G = bags(r, 2, 5, 1.35)
    def up(t):
        d = .5 * ease(t, u(6, .28), .5)
        for k, fc, B, c, ph in G: fc.set(t, ("x s wave sweat", "n s frown", "x s grit")[int(ph) % 3], ph); k.rotation_euler = (0, .05 * math.sin(t * 9 + ph), 0)
        return view(0, 1.55 + d, 6.4, .3)
    return up
@shot("7C", u(6, .5), END, 1040, 1880)
def f(r):
    G = bags(r, 3, 3, 1.4); k, fc, B, c = kome(r, True)
    def up(t):
        a = u(6, .52)
        for o, f2, _, _, ph in G: f2.set(t, "n smile" if int(ph) % 2 else "h smile", ph); o.rotation_euler = (0, .04 * math.sin(t * 7 + ph), 0); o.location.y = 1.2
        at(k, 0, -1.6, .4 + hop(t, a, .4, .6), 1.05); fc.set(t, "n a open" if t < u(6, 1) else "n a smile"); B.pose((0, 2.4), (0, -.9)); return view(0, 1.6, 5.6 - .5 * ease(t, a, 2), .9)
    return up
go()
