import os, sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "common"))
from toon import *
CU, CD = ink("F0935A", "B4531F"), flat("7A3410"); sin = math.sin; F = (1080, 1920)
hero = Coin(CU, CD); coins = [Coin(CU, CD) for _ in range(10)]; stack = [cyl(.62, .2, (0, 0, 0), CU, None, .04) for _ in range(36)]
boss, clerk = Guy(G3, "bald"), Guy(WHT, "bob", skirt=True, extra=CU)
belt = empty(); box((9, 1.5, .4), (0, 0, .5), G2, belt, .06); [cyl(.2, 1.6, (-3 + 1.0 * i, 0, .5), G3, belt, .02, (math.pi / 2, 0, 0)) for i in range(7)]; [box((.25, 1, .5), (q * 2, 0, .1), G3, belt, .02) for q in (-1, 1)]
press = empty(); [box((.5, 1.2, 4.2), (q * 1.55, .5, 2.8), G2, press, .06) for q in (-1, 1)]; box((3.9, 1.5, 1.1), (0, .5, 5.0), G3, press, .08)
with thin(0): text("1¢", .7, (0, -.27, 5.0), CU, press)
ram = empty(); cyl(.35, 2.4, (0, .5, 1.5), G1, ram); box((2.3, 1.3, .55), (0, .4, .28), G3, ram, .06)
def ingot(m):
    def b(p): prism([(-.95, -.45), (.95, -.45), (.7, .45), (-.7, .45)], .8, (0, 0, 0), m, p, .06)
    return Prop(-.42, .0, 1.1, b, .75, .85, .4)
cu, zn = ingot(CU), ingot(G1)
def b_fac(b):
    box((3, 1, 1.5), (0, 0, 0), G1, b, .04); [prism([(0, 0), (1, 0), (1, .6)], 1, (-1.5 + i, 0, .75), G2, b, .02) for i in range(3)]; [cyl(.2, 1.5, (-1.1 + .7 * i, .35, 1.6), G3, b, .03) for i in range(2)]
fac = Prop(-.52, .05, 1.7, b_fac, .8)
smoke = [ball(.3, (0, 0, 0), WHT, None, seg=16) for _ in range(6)]
def b_bag(b):
    ball(1.0, (0, 0, .0), WHT, b, (1.05, .9, .95), 32); ball(.35, (0, 0, 1.0), WHT, b, (1.3, .9, .7)); cyl(.33, .16, (0, 0, .86), CU, b, .04)
    with thin(0): text("$", .55, (0, -.93, .42), CD, b)
bag = Prop(-.93, -.15, 1.5, b_bag, 1.0, .95, .3)
counter = empty(); box((5, 1, 1.0), (0, 0, .5), G1, counter, .04); box((5.2, 1.2, .12), (0, 0, 1.05), G3, counter, .03)
reg = empty(); box((1.1, .8, .5), (0, 0, .25), G2, reg, .04); box((.8, .1, .4), (0, .2, .72), WHT, reg, .03)
lever = empty(); box((1.0, .8, .5), (0, 0, .25), G3, lever, .04); arm = empty((0, 0, .5)); cyl(.07, 1.2, (0, 0, .6), G1, arm, 0); ball(.2, (0, 0, 1.25), CU, arm)
with thin(0): sun = cyl(2.7, .02, (0, 6, 2.6), flat("FF9A5C"), None, 0, (math.pi / 2, 0, 0), 64)
tears = [ball(.05, (0, 0, 0), flat("FFFFFF"), None, (1, .5, 1.4), 12) for _ in range(6)]
cape = prism([(-.5, .5), (.5, .5), (.95, -.75), (.3, -.6), (-.3, -.78), (-.95, -.6)], .06, (0, .2, 1.0), G3, None, .02)
C0 = q4(S[0] + D[0] * (.5 if JA else .45)); M2 = q4(S[2] + D[2] * (.5 if JA else .4)); M3 = q4(S[3] + D[3] * (.76 if JA else .18)); M6 = q4(S[6] + D[6] * (.6 if JA else .66))
def f_press(t):
    d = [abs(t - a) for a in (0, .5)]; h = 2.2 * cl(min(d) / .22) if t < .72 else 2.2; put(press, (0, 0, 0)); put(belt, (0, 0, 0)); put(ram, (0, 0, .75 + h)); k = ease(t, .5, .1); up = hop(t, .6, .5, .7); shk = t >= C0 + .1
    put(hero, (.03 * sin(t * 45) * (shk and t < C0 + .7), -.25, .7 + up), 0, max(.02, k)); hero.pose((-1.05, -.2, .9 + .6 * (up > .1) + .4 * shk), (1.05, -.2, .9 + .6 * (up > .1) + .4 * shk), face="shock" if shk else "happy", tilt=.05 * sin(t * 6)); return (0, 0, 2.2 - .55 * ease(t, .8, .3)), (0, -11.2 + 3.0 * ease(t, .8, .3), 2.4)
def f_loss(t):
    u = t - S[1]
    for i, c in enumerate(coins): a = S[1] + .13 * i; k = cl((t - a) / .2); r = 0 if i < 4 else 1 if i < 7 else 2 if i < 9 else 3; put(c, ((i - (0, 4, 7, 9)[r]) * 1.55 - (2.32, 1.55, .78, 0)[r], .05 * r, 1.3 * r + 7 * (1 - k)), 0, .93); c.pose((-.9, -.3, 1.3), (.9, -.3, 1.3), face=("sad", "shock")[i % 2], tilt=.06 * sin(t * 7 + i))
    return (0, 0, 2.25), (0, -15.6, 2.6)
def f_metal(t):
    for i, (g, x) in enumerate(((cu, -1.15), (zn, 1.15))): s = .75 + .35 * back(t, S[2] + .4 + .25 * i, .25); put(g, (x, 0, 0), 0, s); g.pose((-1.1, -.2, 1.5), (1.1, -.2, 1.5), face="happy" if i else "spark", dz=.08 * abs(sin(t * 6.28 + i)))
    return (0, 0, 1.0), (0, -9.8, 1.4)
def f_fac(t):
    s = .8 + .3 * back(t, M2 + .3, .25); put(fac, (0, 0, 0), 0, s); fac.pose(face="angry", dz=.05 * abs(sin(t * 12)))
    for i, b in enumerate(smoke): k = (t * .8 + i / 6) % 1; b.location = ((-1.1 + .7 * (i % 2)) * s + .5 * k, .3, 3.05 * s + 1.4 * k); b.scale = (.4 + 1.1 * k,) * 3
    return (0, 0, .75), (0, -9.6, 1.2)
def f_stop(t):
    put(press, (0, 0, 0)); put(belt, (0, 0, 0)); put(ram, (0, 0, 2.95)); put(hero, (-2.6 + 2.6 * ease(t, S[3] + .2, .7), -.25, .7), 0, .9); hero.pose(face="calm" if t < S[3] + 1 else "sad", tilt=6.28 * ease(t, S[3] + .2, .7)); return (0, 0, 1.9), (0, -10.4 + .8 * ease(t, S[3], 3), 2.2)
def f_last(t):
    put(hero, (0, 0, 0)); hero.pose((-.95, -.2, .7), (.7, -.35, 1.75), face="sad", tilt=.03 * sin(t * 3))
    for i, q in enumerate(tears): k = (t * 1.1 + i / 6) % 1; q.location = ((-1) ** i * (.25 + .2 * k), -.25, .92 - .6 * k); q.scale = (1 - .3 * k,) * 3
    return (0, 0, 1.05), (0, -5.6 + .3 * (t - M3) / 2, 1.2)
def f_save(t):
    k = ease(t, S[4] + .2, 1.2); put(bag, (0, 0, 0), 0, .7 + .5 * k); bag.pose((-1.2, -.2, 1.5 + .2 * sin(t * 9)), (1.2, -.2, 1.5 - .2 * sin(t * 9)), face="happy", dz=.07 * abs(sin(t * 6.28)))
    for i, c in enumerate(stack): a = S[4] + .04 * i; e = cl((t - a) / .2); n, r = i % 4, i // 4; c.location = ((-2.2, -1.65, 1.65, 2.2)[n], (.6, -.5, -.5, .6)[n], .1 + .2 * r + 6 * (1 - e))
    return (0, 0, 1.7), (0, -10.6, 2.1)
def f_use(t):
    put(counter, (0, 0, 0)); put(clerk, (-.8, 1.0, .25)); clerk.pose((-.6, -.6, 1.2), (.65, -.6, 1.2), face="happy", dz=.05 * abs(sin(t * 7))); put(reg, (1.6, .1, 1.1)); k = back(t, S[5] + .1, .3); put(hero, (.35, -.55, 1.1 + 2 * (1 - k)), 0, .95); hero.pose((-1.0, -.2, .7), (.75, -.3, 2.05), face="spark", dz=.05 * abs(sin(t * 6))); cape.location = (.35, -.35, 2.05 + 2 * (1 - k)); cape.rotation_euler = (0, .1 * sin(t * 8), 0); return (0, 0, 1.95), (0, -8.8, 2.2)
def f_lever(t):
    k = ease(t, S[6] + .55, .2); put(lever, (.95, -.3, .55)); a = .1 - 1.0 * k; arm.location = (.95, -.3, 1.0); arm.rotation_euler = (0, a, 0); put(boss, (-.55, .2, 0)); boss.pose((-.6, -.1, .8), (1.5 + 1.2 * sin(a), -.45, 1.0 + 1.2 * math.cos(a)), face="calm" if k < .5 else "spark"); return (.1, 0, 1.6), (.1, -8.6, 1.8)
def f_sun(t):
    u = t - M6; w = t * 9 if u < .9 else 0
    put(hero, (0, -.4 , 0)); hero.pose((-1.0, -.2, .7), (.85, -.3, 1.8 + .15 * sin(t * 10)), face="happy", tilt=.06 * sin(t * 5), dz=.05 * abs(sin(t * 6.28)))
    for i, c in enumerate(coins[:4]): q = (-1, 1)[i % 2]; put(c, (q * (1.75 + .75 * (i // 2)), .9 + .8 * (i // 2), .1 * (i // 2)), 0, .75); c.pose((-1, -.2, 1.5 + .2 * sin(t * 9 + i)), (1, -.2, 1.5 - .2 * sin(t * 9 + i)), face="happy", dz=.08 * abs(sin(t * 6.28 + i)))
    return (0, 0, 1.75), (0, -9.4, 1.6)
run({"press": dict(t=(0, S[1]), wh=F, use=[press, belt, ram, hero], f=f_press), "loss": dict(t=(S[1], S[2]), wh=F, use=coins, f=f_loss), "metal": dict(t=(S[2], S[3]), wh=(1080, 980), use=[cu, zn], f=f_metal), "fac": dict(t=(M2, S[3]), wh=(1080, 1020), use=[fac] + smoke, f=f_fac),
    "stop": dict(t=(S[3], M3), wh=F, use=[press, belt, ram, hero], f=f_stop), "last": dict(t=(M3, S[4]), wh=F, use=[hero] + tears, f=f_last), "save": dict(t=(S[4], S[5]), wh=F, use=[bag] + stack, f=f_save), "use": dict(t=(S[5], S[6]), wh=F, use=[counter, clerk, reg, hero, cape], f=f_use),
    "lever": dict(t=(S[6], M6), wh=F, use=[boss, lever, arm], f=f_lever), "sun": dict(t=(M6, END), wh=F, use=[hero, sun] + coins[:4], f=f_sun)})
