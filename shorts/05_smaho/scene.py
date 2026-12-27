"""スマホの値上げ：スマホとAIロボがメモリを取り合う"""
import os, sys
H = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [H, os.path.join(H, "../common")]
from panels import *
from cast import *

def phone():
    o = empty(); b = empty((0, 0, 0), o); box((1.75, .3, 3.1), (0, 0, 1.6), DARK, b); box((1.52, .12, 2.66), (0, -.18, 1.6), PAPER, b); box((.5, .04, .08), (0, -.25, 2.78), FLAT, b)
    return o, b, MFace(b, 0, -.28, 1.85, 1.15, .32), hands(b, .24)
class Robot:
    def __init__(s, dark=False):
        a, c = (DARK, FLAT) if dark else (GRAY, WHT); s.o = empty(); s.b = b = empty((0, 0, 0), s.o)
        box((2.2, 1.3, 1.7), (0, 0, .95), a, b); box((1.2, .08, .7), (0, -.68, 1.1), DARK, b); text("AI", .7, (0, -.76, 1.1), GOLD, b)
        box((2.9, 1.7, 2.0), (0, 0, 2.95), a, b); box((2.45, .1, 1.55), (0, -.88, 2.95), FLAT, b); kit.cyl(.06, .6, (0, 0, 4.25), DARK, b, .01); ball(.2, (0, 0, 4.6), GOLD, b)
        for x in (-1.62, 1.62): kit.cyl(.35, .3, (x, 0, 2.95), DARK, b, .03, (0, math.pi / 2, 0))
        LIT = toon(YEL, 0); s.e = [ball(.3, (x, -.95, 3.2), LIT, b, (1, .3, 1), 28) for x in (-.62, .62)]
        for e in s.e: ball(.09, (-.08, -.28, .1), PAPER, e, seg=12)
        s.m = box((1.3, .06, .3), (0, -.95, 2.5), LIT, b); s.h = [ball(.42, (0, 0, 0), a, b, (1, .9, 1)) for _ in (0, 1)]
    def set(s, t, eye=.75, mouth=.4):
        k = .1 if t % 2.6 < .1 else 1
        for i, e in enumerate(s.e): e.scale = (1, .3, eye * k); e.rotation_euler = (0, (-.25, .25)[i], 0)
        s.m.scale = (1, 1, mouth)
def chip(p=None):
    o = empty((0, 0, 0), p); box((1.05, .2, .95), (0, 0, 0), DARK, o); text("メモリ", .3, (0, -.13, 0), PAPER, o)
    for s in (-1, 1):
        for i in range(4): box((.2, .1, .1), (s * .62, 0, -.33 + i * .22), GOLD, o)
    return o
# 1
A1 = phone(); TG = Tag(["値上げ!"], 2.2, .56); R1 = Robot(True); R1b = Robot()
# 2
A2 = phone(); CH = chip()
# 3
RK = []
for i in range(4):
    r = empty((DC - 2.55 + i * 1.7, 1.2, 0)); box((1.4, 1, 3.7), (0, 0, 1.85), DARK, r); L_ = [box((.18, .06, .1), (-.4 + .27 * (j % 4), -.54, .5 + .42 * (j // 4)), toon(YEL, 0), r) for j in range(28)]; RK.append(L_)
SIGN = empty((DC, 0, 0)); R3 = Robot(); C3 = [chip() for _ in range(10)]
# 4
FC = empty((FA - 1.95, .3, .75)); box((3.2, 1.5, .75), (FA - 1.95, .3, .37), GRAY); FB = empty((0, 0, 0), FC); box((2.9, 1.4, 1.8), (0, 0, .9), WHT, FB)
for i in range(3): prism([(-.48, 0), (.48, 0), (.48, .7)], 1.4, (-.97 + i * .97, 0, 1.8), DARK, FB, .02)
kit.cyl(.2, 1.3, (1.1, .4, 2.5), GRAY, FB, .02); text("メモリ工場", .36, (0, -.78, 1.5), FLAT, FB); FF = MFace(FB, 0, -.77, .95, 1.0)
R4 = Robot(); BELT = box((8, 1.1, .3), (FA, -1.6, -.15), DARK); C4 = [chip() for _ in range(4)]; A4 = phone(); BWL = empty((FA + 21.0, -.3, 0)); box((1.5, .8, .5), (0, 0, .25), WHT, BWL); text("メモリ", .32, (0, -.43, .25), FLAT, BWL)
# 5
BC = []
for i, x in enumerate((-1.55, 1.55)):
    box((1.9, 1, 4.0), (BAR + x, 0, 2.0), WHT); g = empty((BAR + x, -.12, 0)); box((1.94, 1, 1), (0, 0, .5), GOLD, g); BC.append(g)
# 6
CROWD = [phone() for _ in range(3)]; R6 = Robot(); C6 = chip(); T6 = Tag(["値段"], 2.3, .7)
# 7
A7 = phone(); R7 = Robot(); C7 = chip()
json.dump({}, open(f"{W}/events.json", "w"))
SIDE = ((-1.15, -.3, 1.3), (1.15, -.3, 1.3)); RS = ((-1.75, -.5, 1.3), (1.75, -.5, 1.3))
def update(t):
    u = t - LOOP if t >= LOOP else t + .34
    o, b, f, h = A1; put(o, HK, -1.2, 0, .95, 0, .05 * math.sin(u * 7)); squash(b, bounce(u, .6, .2)); f.set(9, "wow"); arms(h, (-1.1, -.4, 2.2), (1.1, -.4, 2.2))
    TG.show(0); put(TG.o, HK + 2.15, -2.2, 2.55 + .25 * abs(math.sin(u * 5)), .8, 0, -.12)
    put(R1.o, HK, 2.5, .3 + .06 * math.sin(u * 3), 1.35); R1.set(9, .8, .35); arms(R1.h, (-2.1, -.8, 1.9 + .1 * math.sin(u * 4)), (2.1, -.8, 1.9 - .1 * math.sin(u * 4)))
    put(R1b.o, HK + 20, 0, 0, 1, 0, .03 * math.sin(t * 8)); R1b.set(9, .6 + .15 * math.sin(t * 9), .5); arms(R1b.h, *RS)
    # 2 体の中からメモリ
    e = back(t, MEM, .45); o, b, f, h = A2; put(o, IN - 1.35 * cl(e), 0, 0, 1.15); squash(b, bounce(t, .7, .14)); f.set(t, "norm" if t < MEM else "happy"); arms(h, SIDE[0], mix(SIDE[1], (1.5, -.5, 2.0), cl(e)))
    put(CH, IN + 1.75 * e, -1.2, 1.7 + .5 * e + .1 * math.sin(t * 5), .2 + 1.5 * e, 0, .1 * math.sin(t * 4)); 
    if t < MEM: CH.location = HIDE
    # 3 施設が大量に使う
    for i, l in enumerate(RK):
        for j, x in enumerate(l): x.scale = (1,) * 3 if math.sin(t * 9 + i * 2 + j * 1.7) > -.3 else (.0001,) * 3
    put(R3.o, DC + 20, .3, -.4, 1.05); squash(R3.b, bounce(t, .4, .12)); R3.set(9, .9, 1.2 + 1.2 * math.sin(t * 16)); arms(R3.h, (-1.8, -1.2, 1.7 + .3 * math.sin(t * 16)), (1.8, -1.2, 1.7 - .3 * math.sin(t * 16)))
    for i, c in enumerate(C3):
        if i < 5: w = (t * .75 + i / 5) % 1; put(c, DC - 4.6 + 9.2 * w, -1.5, .7 + .15 * math.sin(t * 8 + i), .95, 0, .1 * math.sin(t * 6 + i))
        else: w = (t * 1.3 + i / 5) % 1; s = 1 if i % 2 else -1; put(c, DC + 20 + s * 3.4 * (1 - w), -1.9, 2.2 + .3 * math.sin(math.pi * w) - 1.7 * (1 - w), min(1, 5 * (1 - w)) * .85, 0, s * w * 5)
    # 4 AI向けを優先
    squash(FB, bounce(t, .5, .14)); FF.set(t, "happy"); put(R4.o, FA + 1.95, .3, .3, .82, -.25); squash(R4.b, bounce(t + .2, .5, .12)); R4.set(9, .75, 1); arms(R4.h, (-1.8, -1.2, 1.6), RS[1])
    for i, c in enumerate(C4): w = (t * .6 + i / 4) % 1; put(c, FA - 3.0 + 4.9 * w, -1.7, .42, .8 * min(1, 8 * w, 8 * (1 - w)))
    o, b, f, h = A4; put(o, FA + 19.0, 0, -.3, .85, 0, .08); b.scale = (1 + .02 * math.sin(t * 5),) * 3; f.set(t, "sad"); arms(h, (-1.0, -.4, 1.0), (1.0, -.4, 1.0))
    # 5 20%→54%
    for g, v, s in ((BC[0], .20, P5 + .35), (BC[1], .54, HALF)): g.scale = (1, 1, max(.001, 4.0 * v * cl(back(t, s, .6)) + .001))
    # 6
    for i, (o, b, f, h) in enumerate(CROWD): put(o, X3 - 2.35 + i * 1.5, -.4 * i, 0, .72); squash(b, bounce(t + i * .17, .45, .35)); f.set(t, "wow", i); arms(h, (-.9, -.5, 3.3), (.9, -.5, 3.3))
    put(R6.o, X3 + 2.3, .6, 0, .72); squash(R6.b, bounce(t + .1, .45, .3)); R6.set(9, .8, 1.2); arms(R6.h, (-1.8, -.6, 4.2), (1.8, -.6, 4.2))
    put(C6, X3 + 20, 0, .85 + .1 * math.sin(t * 4), 1.35, 0, .12 * math.sin(t * 5)); e = back(t, UPP, .6); T6.show(0); put(T6.o, X3 + 40.1, 0, -1.4 + 1.9 * e + .08 * math.sin(t * 9), 1.1, 0, -.1)
    # 7 綱引き
    p = .35 * math.sin(t * 5.2) + .25 * ease(t, TUG, .5); c = WAR - .35 + p
    o, b, f, h = A7; put(o, WAR - 2.6 + p * .6, 0, 0, 1.0, 0, -.16); f.set(9, "wow"); arms(h, (.98, -.9, 1.5), (1.35, -.9, 1.15)); b.location.z = .04 * abs(math.sin(t * 20))
    put(R7.o, WAR + 2.0 + p * .6, .4, 0, .95, 0, .1); R7.set(9, .65, .8 + .5 * math.sin(t * 12)); arms(R7.h, (-1.75, -1.6, 1.75), (-1.55, -1.6, 1.1)); R7.b.location.z = .04 * abs(math.sin(t * 17))
    put(C7, c, -1.6, 1.5 + .06 * math.sin(t * 30), 1.25, 0, .06 * math.sin(t * 25))
run(update, panels, dict(b0=("bar", (BAR - 1.55, 0, 0)), b1=("bar", (BAR + 1.55, 0, 0)), m0=("bar", (BAR - 1.55, -.7, .4)), m1=("bar", (BAR + 1.55, -.7, 1.08)), top0=("bar", (BAR - 1.55, 0, 4)), top1=("bar", (BAR + 1.55, 0, 4))))
