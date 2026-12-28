import os, sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "common"))
from toon import *
Y, YD = ink("FFD21F", "E89A00"), flat("B86A00")
hero = Bill(Y, YD); pile = [Bill(Y, YD) for _ in range(13)]; grey = [Bill(G1, flat("6A6574")) for _ in range(3)]
finder, owner, cop = Guy(WHT, "short"), Guy(G2, "bob", skirt=True), Guy(G3, "cap", extra=Y); walkers = [Guy(G3, "short"), Guy(G1, "bob", skirt=True), Guy(G2, "bald")]
gnd = box((30, 14, .1), (0, 4, -.05), WHT, None, 0); stripes = group(*[box((.9, 5, .02), (-6 + 1.8 * i, 1.5, .01), G1, None, 0) for i in range(8)])
town = group(*[house(1.9, h, m, -5 + 2.1 * i, 5) for i, (h, m) in enumerate(((3.6, G1), (5, G2), (3, WHT), (4.4, G1), (5.4, G2), (3.4, G1)))])
sh = [shadow()]
koban = empty((0, 1.6, 0)); box((3.6, 1.6, 2.5), (0, .8, 1.25), WHT, koban); box((4, 1.9, .28), (0, .7, 2.6), G3, koban); box((1.2, .06, 1.8), (.0, -.02, .9), G3, koban, .01); box((.75, .06, .9), (-1.15, -.02, 1.35), G2, koban, .01); box((.75, .06, .9), (1.15, -.02, 1.35), G2, koban, .01)
box((1.7 if JA else 2.1, .12, .55), (0, -.35, 3.05), WHT, koban, .03)
with thin(0): text("交番" if JA else "POLICE", .5 if JA else .46, (0, -.43, 3.05), BLK, koban)
ball(.2, (0, -.2, 3.6), Y, koban)
tower = empty((0, 0, 0)); box((2.6, 1.2, 3.6), (0, .6, 1.8), G1, tower, .04); box((1.1, 1, 1.5), (0, .6, 4.2), G1, tower, .04); box((2.9, 1.4, .25), (0, .6, .12), G3, tower, .04)
with thin(.012): [box((.26, .04, .3), (-.98 + .39 * i, -.01, .7 + .5 * j), WHT, tower, 0) for i in range(6) for j in range(2)]
tf = Mug(tower, -.03, 2.55, 2.1); ta = [Limb(tower, .1, BLK, WHT, .2) for _ in (0, 1)]
gift = empty(); box((.8, .6, .6), (0, 0, .3), WHT, gift, .03)
with thin(0): box((.16, .62, .62), (0, 0, .3), Y, gift, 0); box((.82, .62, .14), (0, 0, .3), Y, gift, 0)
for q in (-1, 1): prism([(0, 0), (.3, .22), (.3, -.02)] if q > 0 else [(0, 0), (-.3, -.02), (-.3, .22)], .1, (0, 0, .62), Y, gift, .01)
tears = [ball(.05, (0, 0, 0), flat("FFFFFF"), None, (1, .5, 1.4), 12) for _ in range(6)]
C0 = q4(S[0] + D[0] * (.5 if JA else .55)); M1 = q4(S[1] + D[1] * .5); M2 = q4(S[2] + D[2] * .42); A4, B4 = q4(S[4] + D[4] * .33), q4(S[4] + D[4] * .68); M6 = q4(S[6] + D[6] * (.52 if JA else .62)); SLIP = END - .75
sin = math.sin
def f_fall(t):
    k = cl(t / 1.0); z = 4.2 - 4.2 * k * k; sq = hop(t, 1.0, .35, .5); put(hero, (0, 0, z + sq), 0, 1, 0, (1 - k) * 7 if t < 1 else 0)
    hero.pose((-1.0, -.1, 1.5 + .15 * sin(t * 30)), (1.0, -.1, 1.5 - .15 * sin(t * 30)), t * 24 if t < 1 else 0, "shock" if t < 1.5 else "sad"); sh[0].scale = (.3 + k, .3 * (.3 + k), .004)
    z0 = 5.6 - 1.1 * ease(t, 1.4, 1.2); return (0, 0, 1.25), (0, -z0, 1.7)
def f_pile(t):
    rows = [(-1.75, 0), (0, 0), (1.75, 0), (-.9, 1), (.9, 1), (0, 2), (-1.75, -.02), (-2.6, 1), (2.6, 1), (-1.75, 2), (1.75, 2), (-.9, 3), (.9, 3)]
    for i, (b, (x, r)) in enumerate(zip(pile, rows)):
        a = C0 + i * .05; k = back(t, a, .25); put(b, (x, r * .5 + (i == 6) * 9, r * 1.02 + 6 * (1 - cl((t - a) / .22)) + .06 * abs(sin(t * 9 + i))), 0, 1, 0, .1 * sin(i * 2.2)); b.pose(face=("sad", "shock", "calm")[i % 3])
    return (0, 1, 2.3), (0, -12.5 + .5 * (t - C0), 2.8)
def f_walk(t):
    u = t - S[1]
    for i, (g, y, v, x) in enumerate(zip(walkers, (1.0, 1.7, 2.3), (1.6, -1.4, 1.2), (-2.6, 2.8, -.6))): put(g, (x + v * u, y, 0), .9 if v > 0 else -.9); g.pose((-.45, -.4 * sin(t * 9 + i), .9), (.45, .4 * sin(t * 9 + i), .9), t * 9 + i, "calm")
    put(hero, (.3, -.8, -.1), 0, .62); hero.pose((-1, -.2, .35), (1, -.2, .35), face="sad", sit=True, tilt=.04 * sin(t * 5)); return (0, 0, 1.15), (0, -9.2, 1.3)
def f_tear(t):
    put(hero, (0, 0, 0)); hero.pose((-.95, -.35, .5), (.95, -.35, .5), face="sad", sit=True, dz=.015 * sin(t * 30), tilt=.03 * sin(t * 4))
    for i, q in enumerate(tears): k = (t * 1.3 + i / 6) % 1; q.location = ((-1) ** i * (.24 + .25 * k), -.2, .62 + .12 * sin(k * 3.1) - .45 * k); q.scale = (1 - .3 * k,) * 3
    return (0, 0, .38), (0, -5.0 + .25 * (t - M1), .7)
def f_pick(t):
    u = cl((t - S[2]) / (M2 - S[2] + .01)); k = ease(t, S[2] + .5, .3); put(finder, (-.75, .3, 0), .25); finder.pose((-.5, -.3, .8), (.75, -.6, .55 + .75 * k), face="calm" if k < .5 else "happy", lean=.25 * (1 - k)); put(hero, (.55, -.4, .75 * k), 0, .72); hero.pose((-1.0, -.1, .5 + .9 * k), (1, -.1, .5 + .9 * k), t * 20 * k, "sad" if k < .5 else "spark"); return (0, 0, 1.15), (0, -7.4, 1.4)
def f_koban(t):
    put(cop, (-1.05, .1, 0), .25); s = ease(t, M2 + .3, .2); cop.pose((-.62, -.1, .75), (.45, -.45, .8 + 1.0 * s) if s > .1 else (.55, -.1, .75), face="happy", dz=.03 * abs(sin(t * 6))); put(finder, (1.2, .1, 0), -.3); finder.pose((-.55, -.5, 1.15), (.55, -.1, .8), face="calm")
    put(hero, (.12, -.6, .3 + .06 * sin(t * 6)), 0, .6); hero.pose((-1.05, -.1, .8), (1.05, -.1, .8), t * 14, "calm"); return (0, 0, .85), (0, -10.4 + .3 * (t - M2), 1.3)
def f_seven(t):
    a = S[3]
    for i in range(10):
        b = pile[i] if i < 7 else grey[i - 7]; r = 0 if i < 3 else 1 if i < 7 else 2; x, z = ((i - (0, 3, 7)[r]) - (1, 1.5, 1)[r]) * 1.95, 1.75 * (2 - r); go = ease(t, a + .55 + .07 * i, .3) if i < 7 else 0
        put(b, (x, 0, z + hop(t, a + .55 + .07 * i, .45, .7)), 0, .95 * back(t, a - .1 + .03 * i, .2)); b.pose((-1.05, -.1, .5 + .9 * go), (1.05, -.1, .5 + .9 * go), 0, "spark" if go > .5 and i % 2 else "happy" if go > .5 else "calm" if i < 7 else "sad", dz=.08 * abs(sin(t * 8 + i)) * go)
    return (0, 0, 2.3), (0, -16.8, 2.7)
def f_wait(t):
    put(hero, (0, 0, 0)); hero.pose((-.6, -.4, 1.1), (1.05, -.1, .5), face="calm" if t < S[4] + 1 else "sad", sit=True, tilt=.06 * sin(t * 3)); return (0, 0, 1.05), (0, -8, 1.2)
def f_get(t):
    k = ease(t, A4 + .1, .2); put(finder, (0, .3, 0)); finder.pose((-.62, -.3, 1.0 + 1.3 * k), (.62, -.3, 1.0 + 1.3 * k), face="spark", dz=.08 * abs(sin(t * 8))); put(hero, (0, -.1, 1.95 + .08 * abs(sin(t * 8))), 0, .8); hero.pose((-1, -.1, 1.4), (1, -.1, 1.4), face="happy"); return (0, 0, 1.45), (0, -6.4, 1.6)
def f_city(t):
    k = ease(t, B4 + .35, .6); tf.set("calm" if k < .9 else "happy"); put(hero, (2.1 * (1 - k), -.6 - .4 * k, 1.0 + 1.0 * k), 0, .7 - .1 * k, 0, 5 * k); hero.pose(face="shock"); ta[0].set((-1.3, .3, 1.9), (-1.9, -.4, 1.2 + .2 * sin(t * 7))); ta[1].set((1.3, .3, 1.9), (2.2 - 1.5 * k, -.6 - .4 * k, 1.4 + .8 * k)); return (0, 0, 1.95), (0, -9.2, 2.1)
def f_gift(t):
    k = ease(t, S[5] + .7, .3); put(owner, (-1.15, .2, 0), .45); owner.pose((-.1, -.6, 1.05), (.45, -.6, 1.05), face="happy", lean=.18 * abs(sin(min(t - S[5], 1.5) * 4))); put(finder, (1.2, .2, 0), -.4); finder.pose((-.5, -.5, 1.0 + .3 * k), (.6, -.2, .8 + 1.0 * k), face="calm" if k < .5 else "spark", dz=.06 * abs(sin(t * 8)) * k)
    put(gift, (-.55 + .8 * k, -.75, .95 + hop(t, S[5] + .7, .35, .5)), 0, .95); put(hero, (-1.15, -1.0, 0), 0, .6); hero.pose((-1, -.1, 1.2), (1, -.1, 1.2), face="happy", dz=.1 * abs(sin(t * 9))); return (0, 0, 1.45), (0, -9.2, 1.7)
def f_trio(t):
    for i, (g, x) in enumerate(((finder, 0), (owner, -1.3), (cop, 1.35))): j = .3 * abs(sin(t * 6.28 + i * .5)); put(g, (x, .3 * (i > 0), j)); g.pose((-.7, -.2, 1.95), (.7, -.2, 1.95), 0, "happy" if i else "spark")
    return (0, 0, 1.6), (0, -10.4, 1.7)
def f_hug(t):
    k = ease(t, M6, .3); s = ease(t, SLIP, .55); put(owner, (0, .45, 0)); owner.pose((-.62, -.75, 1.15 - .1 * k), (.62, -.75, 1.15 - .1 * k), face="happy" if t < SLIP + .1 else "shock", tilt=.05 * sin(t * 5)); put(hero, (0, -.62, .35 + 1.0 * (1 - k) - 3.2 * s * s), 0, .74, 0, 1.3 * s); hero.pose((-1.0, -.1, 1.1 + .5 * s), (1.0, -.1, 1.1 + .5 * s), 0, "happy" if t < SLIP else "shock", tilt=.05 * sin(t * 5)); return (0, 0, 1.45), (0, -6.4 + .3 * cl(t - M6), 1.6)
P = [gnd]; TW = [gnd, stripes, town]
run({"fall": dict(t=(0, C0), wh=(1080, 1920), use=[hero, sh[0]], f=f_fall), "pile": dict(t=(C0, S[1]), wh=(1080, 1920), use=pile, f=f_pile),
    "walk": dict(t=(S[1], S[2]), wh=(1080, 980), use=TW + walkers + [hero], f=f_walk), "tear": dict(t=(M1, S[2]), wh=(1080, 1060), use=[hero] + tears, f=f_tear),
    "pick": dict(t=(S[2], S[3]), wh=(1080, 900), use=TW + [finder, hero], f=f_pick), "koban": dict(t=(M2, S[3]), wh=(1080, 1120), use=P + [koban, cop, finder, hero], f=f_koban),
    "seven": dict(t=(S[3], S[4]), wh=(1080, 1920), use=pile[:7] + grey, f=f_seven),
    "wait": dict(t=(S[4], S[5]), wh=(1080, 640), use=[hero], f=f_wait), "get": dict(t=(A4, S[5]), wh=(560, 1330), use=[finder, hero], f=f_get), "city": dict(t=(B4, S[5]), wh=(560, 1330), use=[tower, hero], f=f_city),
    "gift": dict(t=(S[5], S[6]), wh=(1080, 1920), use=[owner, finder, gift, hero], f=f_gift), "trio": dict(t=(S[6], M6), wh=(1080, 1920), use=[finder, owner, cop], f=f_trio), "hug": dict(t=(M6, END), wh=(1080, 1920), use=[owner, hero], f=f_hug)})
