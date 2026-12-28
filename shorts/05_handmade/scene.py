"""板が飛んできて箱になる。同じ箱でも、組み立てた人にだけ輝いて見える漫画"""
import os, sys
_d = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.join(_d, "../common"), _d]
from manga import *
from pages import make
pages, K = make(T); json.dump(K, open(f"{W}/events.json", "w"))
WOOD, WOOD2 = toon("FFB02E", "D9720F"), toon("FFD07A", "E0912B"); G1, G2, G3 = toon("FFFFFF", "8F8C9A"), toon("C9C7D2", "77748A"), toon("6B6878", "2A2734")
RED, SHD = toon("FF4F6D", "B8204A"), toon("8D8A99", flat=True); YEL = toon("FFD91F", "E89A00")

class Box:
    """箱のキャラ。asm=[各板の 0(バラバラ)〜1(完成)]"""
    DIR = [((0, 0, -1.2), (.6, 0, 0)), ((.4, 2.0, 2.2), (-1.6, .4, .3)), ((-2.6, -.4, 1.0), (.5, -1.8, .4)), ((2.6, -.4, 1.6), (-.4, 1.9, -.5)), ((-.7, -2.4, .6), (1.8, .3, .5)), ((.6, -.3, 3.0), (.6, 1.4, .7))]
    def __init__(s):
        s.r = empty(HIDE); s.b = empty((0, 0, 0), s.r); HIDEALL.append(s.r); s.p = []
        for size, loc, m in (((1.7, 1.4, .12), (0, 0, .06), WOOD2), ((1.7, .12, 1.3), (0, .64, .77), WOOD), ((.12, 1.16, 1.3), (-.79, 0, .77), WOOD), ((.12, 1.16, 1.3), (.79, 0, .77), WOOD), ((1.7, .12, 1.3), (0, -.64, .77), WOOD), ((1.84, 1.54, .16), (0, 0, 1.5), WOOD2)):
            e = empty(loc, s.b); box(size, (0, 0, 0), m, e, .03); s.p.append((e, loc))
        f = s.p[4][0]
        for x in (-.74, .74):
            for z in (-.54, .54): noline(ball, .045, (x, -.07, z), INK, f, (1, .5, 1), 12)
        for z in (-.36, .44): noline(box, (.5, .01, .025), (-.35 if z < 0 else .4, -.062, z), toon("D9720F", flat=True), f, 0)
        s.f = MFace(f, 0, -.08, .06, 1.05); s.l = empty((0, 0, 0), s.b)
        s.foot = [ball(.15, (q * .45, -.1, -.08), INK, s.l, (1, 1.4, .7)) for q in (-1, 1)]; s.arm = [limb(.05, G1, s.l) for _ in (0, 1)]; s.hand = [ball(.12, (0, 0, 0), G1, s.l) for _ in (0, 1)]
        s.sh = noline(cyl, 1.0, .01, (0, 0, .005), SHD, s.r, 0)
    def pose(s, t, loc, mood="smile", asm=None, act="idle", rz=0, k=1, ph=0, up=0, tilt=0):
        asm = asm or [1] * 6; s.r.location = loc; s.r.scale = (k,) * 3; s.r.rotation_euler = (0, 0, rz); s.f.set(t, mood, ph); w = t * 2 * math.pi / .5 + ph; done = min(asm) >= .999
        z = 0 if not done else .05 * abs(math.sin(w / 2)) if act != "cheer" else .26 * abs(math.sin(w / 2))
        s.sh.location.z = .005; s.b.location = (0, 0, .16 + z + up); s.b.rotation_euler = (0, tilt + (.04 * math.sin(w / 2) if done else 0), 0)
        for (e, l), (d, r), a in zip(s.p, s.DIR, asm): q = 1 - a; e.location = tuple(p + v * q for p, v in zip(l, d)); e.rotation_euler = tuple(v * q for v in r)
        s.l.scale = (1,) * 3 if done else (.001,) * 3
        for i, q in enumerate((-1, 1)):
            h = {"cheer": (q * 1.25, -.2, 1.75 + .1 * math.sin(w)), "idle": (q * 1.12, -.3, .55 + .04 * math.sin(w / 2)), "hips": (q * .98, -.6, .6)}[act]; put(s.arm[i], (q * .86, 0, .95), h); s.hand[i].location = h
BA, BB = Box(), Box()

class Man:
    def __init__(s, body, hair, i, band=None, glasses=False, coat=False):
        s.root = empty(HIDE); s.b = empty((0, 0, 0), s.root); b = s.b; HIDEALL.append(s.root); s.ph = i * 1.3
        lathe([(.38, .22), (.44, .5), (.39, .85), (.2, 1.05)], (0, 0, 0), body, b, n=32); ball(.46, (0, 0, 1.44), G1, b, (1, .95, .95), 32)
        if hair and i % 2: ball(.49, (0, .1, 1.54), hair, b, (1.02, .95, .92), 32); [ball(.2, (q * .5, .1, 1.32), hair, b, (.8, .8, 1.3)) for q in (-1, 1)]
        elif hair: ball(.48, (0, .09, 1.58), hair, b, (1.02, .97, .85), 32); [ball(.14, ((j - 1) * .24, -.22, 1.83), hair, b, (1.2, 1, .8)) for j in range(3)]
        if band: cyl(.475, .11, (0, .03, 1.70), band, b, .02); [ball(.12, (.42 + j * .1, .28, 1.72 - j * .13), band, b, (1.2, .5, .8)) for j in (0, 1)]
        s.f = MFace(b, 0, -.44, 1.38, .85)
        if glasses: [line([(q * .2 + math.cos(a) * .15, -.52, 1.38 + math.sin(a) * .15) for a in [math.pi * j / 10 for j in range(21)]], .02, INK, b) for q in (-1, 1)]; line([(-.05, -.53, 1.38), (.05, -.53, 1.38)], .02, INK, b)
        if coat: noline(box, (.05, .02, .6), (0, -.44, .62), INK, b, 0); box((.16, .05, .2), (.2, -.42, .78), RED, b, .02)
        s.arm = [limb(.08, body, b) for _ in (0, 1)]; s.hand = [ball(.11, (0, 0, 0), G1, b) for _ in (0, 1)]; s.foot = [ball(.15, (0, 0, 0), INK, b, (.9, 1.4, .7)) for _ in (0, 1)]; s.sh = noline(cyl, .48, .01, (0, 0, .004), SHD, s.root, 0)
    def pose(s, t, loc, mood="smile", act="idle", rz=0, k=1, up=0, grab=None, lean=0):
        s.root.location = loc; s.root.scale = (k,) * 3; s.root.rotation_euler = (0, 0, rz); s.f.set(t, mood, s.ph); w = t * 2 * math.pi / .46 + s.ph; z = .02 * abs(math.sin(w / 2)); H = [(q * .55, -.15, .62) for q in (-1, 1)]
        if act == "cheer": z = .3 * abs(math.sin(w / 2)); H = [(q * .55, -.1, 1.9) for q in (-1, 1)]
        if act == "hug": H = [(q * .45, -.75, 1.0) for q in (-1, 1)]; z = .06 * abs(math.sin(w / 2))
        if act == "think": H = [(-.3, -.5, .8), (.12, -.52, 1.12)]
        if act == "point": H = [(-.75, -.45, 1.25), (.75, -.45, 1.25)]
        if act == "one": H = [(-.5, -.3, .7), (.6, -.4, 1.75 + .06 * math.sin(w))]
        if act == "lift": H = [(q * .62, -.05, 2.12) for q in (-1, 1)]
        if grab:                                                          # 世界座標の点をつかむ
            for i, g in enumerate(grab):
                if g is None: continue
                d = [(a - b) / k for a, b in zip(g, loc)]; c, n = math.cos(-rz), math.sin(-rz); H[i] = (d[0] * c - d[1] * n, d[0] * n + d[1] * c, d[2] - z - up)
        s.b.location = (0, 0, z + up); s.b.rotation_euler = (lean, .04 * math.sin(w / 2), 0)
        for i, q in enumerate((-1, 1)): put(s.arm[i], (q * .32, 0, .92), H[i]); s.hand[i].location = H[i]; s.foot[i].location = (q * .17, 0, .1)
MAKER = Man(RED, INK, 0, band=YEL); LOOKER = Man(G2, G3, 1); DOC = Man(G1, toon("E9E6EE", "8F8C9A"), 2, glasses=True, coat=True); CROWD = [Man((G2, G1, G3)[i % 3], (INK, G3, G2)[(i + 1) % 3], i + 3) for i in range(5)]

HAM = empty(HIDE); HIDEALL.append(HAM); cyl(.05, .95, (0, 0, .38), WOOD2, HAM, .01, v=16); box((.52, .24, .24), (0, 0, .86), G3, HAM, .04)
def hammer(t, hit, grip, first=0):
    """hit: 打つ時刻の一覧。打つ瞬間に頭が真横まで倒れる"""
    a = -.35
    for h in hit:
        if h - .16 <= t < h: a = -.35 - 1.25 * ((t - h + .16) / .16) ** 2
        elif h <= t < h + .18: a = -1.6 + 1.25 * ease(t, h, .18)
    HAM.location = grip; HAM.rotation_euler = (0, a, 0)
class Tag:
    def __init__(s, front, back, hot=False):
        s.r = empty(HIDE); HIDEALL.append(s.r); prism([(-.62, .12), (.62, .12), (.62, .72), (.44, .92), (-.44, .92), (-.62, .72)], .1, (0, 0, 0), YEL if hot else G1, s.r, .03); noline(ball, .05, (0, -.06, .82), INK, s.r, (1, .4, 1), 12)
        text(front, .48, (0, -.065, .42), toon("E0103A", flat=True) if hot else INK, s.r); text(back, .62, (0, .065, .42), INK, s.r, (math.pi / 2, 0, math.pi))
    def pose(s, loc, k=1, spin=0, tilt=0): s.r.location = loc; s.r.scale = (max(.01, k),) * 3; s.r.rotation_euler = (0, tilt, spin)
TA, TB = Tag("48¢", "?"), Tag("78¢", "?", True)
COLA, COLB = empty(HIDE), empty(HIDE); HIDEALL.extend((COLA, COLB)); CA, CB = box((1.9, 1.6, 1), (0, 0, .5), G1, COLA, 0), box((1.9, 1.6, 1), (0, 0, .5), YEL, COLB, 0)
HALF = empty(HIDE); HIDEALL.append(HALF); noline(box, (.05, .05, 6), (0, 0, 3), INK, HALF, 0)

def seq(t, a, gap, d=.22): return [cl(back(t, a + i * gap, d)) if t < a + i * gap + d else 1 for i in range(6)]
def hook(t):
    if t > END / 2:                                                       # 最後：箱がはじけてバラバラに → 冒頭へ
        q = ease(t, K["loop"] + .08, END - K["loop"] - .08) ** .7; asm = [1 - q] * 6; t0 = 99
    else: asm = [cl(ease(t, .04 + i * .055, .24)) for i in range(6)]; q = 0
    BA.pose(t, (-.35, 0, 0), "happy" if t > .62 and not q else "wow", asm, "cheer" if t > .75 and not q else "idle", k=1.35, up=hop(t, .6, .3, .2))
    hit = [.56, 1.0, 1.4, 1.8] if not q else []; hammer(t, hit, (1.72, -.5, 2.45))
    MAKER.pose(t, (2.0, .55, 0), "go" if t < 1.9 else "happy", "cheer" if q else "idle", -.5, 1.35, grab=(None if q else (1.72, -.5, 2.45), None)); look((.42, 0, 1.95), (.65, -10.6, 3.2))
def love(t):
    v = t - K["c0"]; BA.pose(t, (-.95, 0, 0), "happy", act="cheer"); MAKER.pose(t, (.95, 0, 0), "happy", "cheer", -.35, 1.15); look((-.15, 0, 1.3), (-.15, -8.6 + .25 * v, 1.9))
def meh(t):
    v = t - K["c0"]; BB.pose(t, (-.95, 0, 0), "flat"); LOOKER.pose(t, (.95, 0, 0), "flat", "idle", -.35, 1.15); look((-.15, 0, .62), (-.15, -8.9 + .25 * v, 1.7))
def lab(t):
    v = t - K["p1"]; DOC.pose(t, (0, .7, 0), "happy" if v > .9 else "go", "one" if v > .7 else "think", 0, 1.75, up=hop(t, K["p1"] + .7, .35, .25)); BA.pose(t, (-1.3, -.75, 0), "wow", up=hop(t, K["p1"] + 1.0, .35, .3), k=.95, rz=.15); BB.pose(t, (1.3, -.75, 0), "wow", up=hop(t, K["p1"] + 1.15, .35, .3), k=.95, rz=-.15, ph=0); look((0, 0, 1.75), (.3 - .2 * v, -11.6 + .2 * v, 2.9))
def bt():                                                                # 組み立て場面の釘打ちの時刻
    a, b = K["p2"] + .45, K["p3"] - .35; n = max(4, int((b - a) / .36)); return [a + i * (b - a) / n for i in range(n + 1)]
def build(t):
    h = bt(); asm = [cl(ease(t, h[min(i, len(h) - 2)] - .28, .26)) for i in range(6)] if len(h) > 6 else [cl(ease(t, K["p2"] + .1 + i * .17, .24)) for i in range(6)]
    BA.pose(t, (-.65, 0, 0), "happy" if min(asm) >= 1 else "smile", asm, k=1.1); hammer(t, h, (1.08, -.45, 2.05)); MAKER.pose(t, (1.4, .45, 0), "go", "idle", -.5, 1.15, grab=((1.08, -.45, 2.05), None)); look((.1, 0, 1.5), (.3, -8.7, 2.4))
def look_(t):
    v = t - K["p2b"]; BB.pose(t, (-.9, 0, 0), "flat", rz=.2); LOOKER.pose(t, (1.0 - .2 * ease(t, K["p2b"] + .4, .4), -.1, 0), "smile" if v < .6 else "flat", "think", -.7, 1.15, lean=.12 * ease(t, K["p2b"] + .4, .4)); look((-.1, 0, .58), (-.1, -8.4 + .25 * v, 1.7))
def ask(t):
    v = t - K["p3"]; tremble = .03 * math.sin(t * 60) * (t > K["roll"]); HALF.location = (0, 1, 0)
    for c, m, x in ((COLA, CA, -1.25), (COLB, CB, 1.25)): c.location = (x, 0, 0); m.scale = (1, 1, 1.25); m.location.z = .625
    BB.pose(t, (-1.25, 0, 1.25), "smile", k=.95, up=tremble); BA.pose(t, (1.25, 0, 1.25), "smile", k=.95, ph=1, up=-tremble); LOOKER.pose(t, (-1.3, -1.8, -.35), "flat", "think", .1, .95); MAKER.pose(t, (1.3, -1.8, -.35), "smile" if t < K["roll"] else "go", "think", -.1, .95)
    for tg, x, a in ((TA, -1.25, .5), (TB, 1.25, .7)): tg.pose((x, 0, 3.05 + .06 * math.sin(t * 6 + x)), 1.35 * back(t, K["p3"] + a, .35), math.pi, tremble * 2)
    look((0, 0, 1.95), (0, -11.2 + .25 * v, 3.2))
def hush(t):
    v = t - K["hush"]; TA.pose((-.72, 0, .9), 1.05, math.pi, .05); TB.pose((.72, 0, .9), 1.05, math.pi, -.05); look((0, 0, 1.4), (0, -6.3 + .5 * v, 1.4))
def result(t):
    """柱の高さは 48：78 の比率どおり"""
    a, b = K["p4"], K["win"]; u = .036; e1 = ease(t, a + .1, .5); e2 = .615 * ease(t, a + .1, .5) + .385 * cl(back(t, b - .05, .4)) if t < b + .35 else 1; h1, h2 = max(.02, 48 * u * e1), max(.02, 78 * u * e2)
    COLA.location = (-1.2, 0, 0); COLB.location = (1.2, 0, 0); CA.scale = (1, 1, h1); CB.scale = (1, 1, h2); CA.location.z = h1 / 2; CB.location.z = h2 / 2; w = t > b + .1
    BB.pose(t, (-1.2, 0, h1), "sad" if w else "smile", k=.82); BA.pose(t, (1.2, 0, h2), "happy" if w else "smile", act="cheer" if w else "idle", k=.82, ph=1, up=hop(t, b + .2, .4, .5))
    TA.pose((-1.2, -.95, max(.0, h1 - 1.35)), 1.2, math.pi * (1 - ease(t, a + .45, .3))); TB.pose((1.2, -.95, max(.0, h2 - 1.45)), 1.35, math.pi * (3 if t < b else 3 * (1 - ease(t, b + .1, .45))))
    LOOKER.pose(t, (-1.3, -2.6, -.95), "shock" if w else "flat", "idle", .1, .78); MAKER.pose(t, (1.35, -2.6, -.95), "happy" if w else "go", "cheer" if w else "idle", -.1, .78); look((0, 0, 1.95), (.25, -11.6, 3.3))
def last(t):
    a = K["p5"] + .55; asm = [1] * 5 + [cl(ease(t, a, .28))]; BA.pose(t, (-.6, 0, 0), "wow" if t < a + .28 else "happy", asm, k=1.1, up=hop(t, a + .3, .3, .2)); MAKER.pose(t, (1.4, .3, 0), "go" if t < a + .28 else "happy", "cheer" if t > a + .35 else "point", -.6, 1.15); look((.15, 0, 1.5), (.25, -8.6, 2.3))
def hug(t):
    v = t - K["p5b"]; BA.pose(t, (0, -.25, 0), "happy", k=1.05); MAKER.pose(t, (0, .55, .5), "happy", "hug", 0, 1.35, grab=((-.95, -.45, 1.0), (.95, -.45, 1.0)), lean=.1); look((0, 0, 1.0), (0, -9.0 + .25 * v, 1.7))
def lift(t):
    v = t - K["p6"]; e = cl(back(t, K["p6"] + .25, .45)); MAKER.pose(t, (0, 0, 0), "grit" if e < .9 else "happy", "lift" if e > .5 else "hug", 0, 1.5); BA.pose(t, (0, -.7 * (1 - e), .9 + 2.35 * e), "happy", act="cheer" if e > .9 else "idle", k=1.0); BA.sh.location.z = -60; look((0, 0, 2.35), (.3 * math.sin(v), -11.0 + .3 * v, 2.6))
def shine(t):
    v = t - K["shine"]; COLB.location = (0, 0, 0); CB.scale = (1.25, 1, .8); CB.location.z = .4; BA.pose(t, (0, 0, .8), "happy", act="cheer", k=1.35, up=hop(t, K["shine"], .4, .4)); TB.pose((0, -1.5, -.05), 1.2)
    for i, m in enumerate(CROWD): m.pose(t, ((i - 2) * 1.15, -2.0 - .5 * (i % 2), -.9), "happy", "cheer", math.pi - (i - 2) * .12, .95)
    LOOKER.pose(t, (-1.95, .3, 0), "wow", "cheer", .35, 1.2); MAKER.pose(t, (1.95, .3, 0), "happy", "cheer", -.35, 1.2); look((0, 0, 1.9), (.4 - .25 * v, -13.0 + .3 * v, 3.2))
SHOTS = dict(hook=hook, love=love, meh=meh, lab=lab, build=build, look=look_, ask=ask, hush=hush, result=result, last=last, hug=hug, lift=lift, shine=shine)
if __name__ == "__main__": run_pages(SHOTS, pages)
