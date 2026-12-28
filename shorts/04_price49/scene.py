"""値段だけ違う3着の同じ服（44・49・54ドル）が、売れ行きを競う漫画"""
import os, sys
_d = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.join(_d, "../common"), _d]
from manga import *
import manga
from pages import make
pages, K = make(T)
json.dump({k: v for k, v in K.items()}, open(f"{W}/events.json", "w"))

RED, YEL = toon("FF4F6D", "B8204A"), toon("FFD91F", "E89A00"); G1, G2, G3 = toon("FFFFFF", "8F8C9A"), toon("C9C7D2", "77748A"), toon("6B6878", "2A2734")
SHD = toon("8D8A99", flat=True)

class Tag:
    def __init__(s, txt, back, hot=False, parent=None, k=1):
        s.r = empty((0, 0, 0), parent); s.s = empty((0, 0, 0), s.r); m = YEL if hot else G1
        prism([(-.62, .12), (.62, .12), (.62, .72), (.44, .92), (-.44, .92), (-.62, .72)], .1, (0, 0, 0), m, s.s, .03)
        noline(ball, .05, (0, -.06, .82), INK, s.s, (1, .4, 1), 12)
        z = .56 if len(txt) < 4 else .44
        text(txt, z, (0, -.065, .42), toon("E0103A", flat=True) if hot else INK, s.s)
        text(back, z, (0, .065, .42), INK, s.s, (math.pi / 2, 0, math.pi))

class Dress:
    """服のキャラ。足もとが原点、-y向き"""
    def __init__(s, price, hot=False):
        s.root = empty(HIDE); s.b = empty((0, 0, 0), s.root); b = s.b; HIDEALL.append(s.root)
        lathe([(.80, .52), (.74, .7), (.62, .95), (.50, 1.16), (.49, 1.35), (.52, 1.6), (.47, 1.82), (.33, 1.98), (.16, 2.04)], (0, 0, 0), RED, b, .07)
        noline(lathe, [(.80, .565), (.768, .665)], (0, 0, 0), WHT, b, .07, zr=(.52, 2.04))
        cyl(.545, .11, (0, 0, 1.17), INK, b, .02); ball(.1, (0, -.55, 1.17), YEL, b, (1, .5, 1))
        for q in (-1, 1): ball(.21, (q * .52, 0, 1.78), RED, b, (1, .9, .9)); ball(.15, (q * .13, -.3, 1.98), G1, b, (1.2, .5, .6))
        s.f = MFace(b, 0, -.53, 1.55, 1.0)
        s.arm = [limb(.055, G1, b) for _ in (0, 1)]; s.hand = [ball(.12, (0, 0, 0), G1, b) for _ in (0, 1)]
        s.leg = [limb(.065, G1, b) for _ in (0, 1)]; s.shoe = [ball(.16, (0, 0, 0), INK, b, (.9, 1.45, .7)) for _ in (0, 1)]
        s.hook = empty((0, 0, 2.02), b); line([(0, 0, 0), (0, 0, .14), (.07, 0, .2), (.05, 0, .3), (-.03, 0, .32)], .028, INK, s.hook)
        s.tag = Tag(price, "?", hot, s.hook); s.tag.r.location = (0, 0, .2); s.tag.s.scale = (1.12,) * 3
        s.sh = noline(cyl, .8, .01, (0, 0, .005), SHD, s.root, 0)
    def pose(s, t, loc, mood="smile", act="idle", rz=0, k=1, ph=0, spin=0, tilt=0, shadow=True, up=0):
        s.root.location = loc; s.root.scale = (k,) * 3; s.root.rotation_euler = (0, 0, rz); s.f.set(t, mood, ph)
        w = t * 2 * math.pi / .42 + ph; z = lean = sway = 0; H = [(-.78, -.1, 1.3), (.78, -.1, 1.3)]; F = [(-.22, 0, .1), (.22, 0, .1)]
        if act == "idle": z = .05 * abs(math.sin(w / 2)); sway = .04 * math.sin(w / 2)
        if act == "run":
            z = .16 * abs(math.sin(w)); lean = .2; sway = .06 * math.sin(w)
            F = [(q * .22, -.5 * math.sin(w + i * math.pi), .14 + .42 * max(0, math.cos(w + i * math.pi)) - z) for i, q in enumerate((-1, 1))]
            H = [(q * .72, -.15 + .5 * math.sin(w + i * math.pi), 1.42 + .22 * abs(math.sin(w))) for i, q in enumerate((-1, 1))]
        if act == "cheer": z = .28 * abs(math.sin(w / 2)); H = [(q * (.8 + .06 * math.sin(w)), -.1, 2.35) for q in (-1, 1)]; sway = .07 * math.sin(w / 2)
        if act == "hips": H = [(q * .62, -.3, 1.1) for q in (-1, 1)]; z = .03 * abs(math.sin(w / 2)); sway = .03 * math.sin(w / 4)
        if act == "head": H = [(q * .42, -.5, 1.68) for q in (-1, 1)]; sway = .025 * math.sin(t * 40)
        if act == "point": H = [(-.62, -.3, 1.1), (.95, -.5, 2.2)]; z = .03 * abs(math.sin(w / 2))
        s.b.location = (0, 0, z + up); s.b.rotation_euler = (lean, sway + tilt, 0)
        for i, q in enumerate((-1, 1)):
            put(s.arm[i], (q * .56, -.02, 1.72), H[i]); s.hand[i].location = H[i]
            put(s.leg[i], (q * .2, 0, .75), F[i]); s.shoe[i].location = (F[i][0], F[i][1] - .06, F[i][2])
        s.hook.rotation_euler = (0, .1 * math.sin(w / 2 - .8) * (1.6 if act == "run" else 1), 0); s.tag.r.rotation_euler = (0, 0, spin); s.sh.location.z = .005 if shadow else -60
D44, D49, D54 = Dress("$44"), Dress("$49", True), Dress("$54")

class Man:
    """お客さん"""
    def __init__(s, i):
        rnd = random.Random(i + 3); s.root = empty(HIDE); s.b = empty((0, 0, 0), s.root); b = s.b; HIDEALL.append(s.root); m = (G2, G1, G3)[i % 3]; h = (INK, G3, toon("E9E6EE", "8F8C9A"))[(i + i // 3) % 3]
        lathe([(.36, .22), (.42, .5), (.38, .85), (.2, 1.05)], (0, 0, 0), m, b, n=32)
        ball(.44, (0, 0, 1.42), G1, b, (1, .95, .95), 32)
        if i % 2: ball(.47, (0, .1, 1.52), h, b, (1.02, .95, .92), 32); [ball(.2, (q * .48, .1, 1.3), h, b, (.8, .8, 1.3)) for q in (-1, 1)]
        else: ball(.46, (0, .09, 1.56), h, b, (1.02, .97, .85), 32); [ball(.14, ((j - 1) * .24, -.22, 1.8), h, b, (1.2, 1, .8)) for j in range(3)]
        s.f = MFace(b, 0, -.42, 1.36, .82)
        s.arm = [limb(.075, m, b) for _ in (0, 1)]; s.hand = [ball(.1, (0, 0, 0), G1, b) for _ in (0, 1)]; s.foot = [ball(.15, (0, 0, 0), INK, b, (.9, 1.4, .7)) for _ in (0, 1)]
        s.sh = noline(cyl, .45, .01, (0, 0, .004), SHD, s.root, 0); s.ph = rnd.random() * 6
    def pose(s, t, loc, mood="wow", act="run", rz=0, k=1, up=0):
        s.root.location = loc; s.root.scale = (k,) * 3; s.root.rotation_euler = (0, 0, rz); s.f.set(t, mood, s.ph); w = t * 2 * math.pi / .38 + s.ph; z = 0; F = [(-.17, 0, .1), (.17, 0, .1)]
        H = [(q * .55, -.1, .6) for q in (-1, 1)]
        if act == "run":
            z = .14 * abs(math.sin(w)); F = [(q * .17, -.35 * math.sin(w + i * math.pi), .12 + .25 * max(0, math.cos(w + i * math.pi))) for i, q in enumerate((-1, 1))]; H = [(q * .42, -.65, 1.05 + .12 * math.sin(w + i * 2)) for i, q in enumerate((-1, 1))]
        if act == "cheer": z = .32 * abs(math.sin(w / 2)); H = [(q * .55, -.1, 1.85) for q in (-1, 1)]
        if act == "look": H = [(q * .3, -.55, 1.02) for q in (-1, 1)]; z = .02 * abs(math.sin(w / 3))
        if act == "hug": H = [(q * .55, -.6, 1.1) for q in (-1, 1)]; z = .1 * abs(math.sin(w / 2))
        s.b.location = (0, 0, z + up); s.b.rotation_euler = (.16 if act == "run" else 0, .05 * math.sin(w / 2), 0)
        for i, q in enumerate((-1, 1)): put(s.arm[i], (q * .3, 0, .9), H[i]); s.hand[i].location = H[i]; s.foot[i].location = F[i]
MEN = [Man(i) for i in range(9)]

# カタログ（本）
class Book:
    def __init__(s):
        s.r = empty(HIDE); HIDEALL.append(s.r); box((2.0, 2.7, .14), (1.0, 0, .07), G1, s.r, .02); box((2.06, 2.76, .05), (1.0, 0, -.02), G3, s.r, .01)
        s.c = empty((0, 0, .15), s.r); box((2.06, 2.76, .07), (1.03, 0, .03), G3, s.c, .01)
        text("CATALOG", .42, (1.03, .75, .075), WHT, s.c, (0, 0, 0)); noline(box, (1.3, 1.1, .01), (1.03, -.45, .07), WHT, s.c, 0); text("44?", .6, (1.03, -.45, .08), WHT, s.c, (0, 0, 0))
        noline(box, (1.7, 2.4, .012), (1.03, 0, -.006), WHT, s.c, 0)
        for j in range(5): noline(box, (1.2 - .25 * (j % 2), .07, .01), (1.0, -.8 + j * .4, -.016), G2, s.c, 0)
        s.set(1)
    def set(s, o): s.c.rotation_euler = (0, -math.pi * .96 * o, 0)
BOOKS = [Book() for _ in range(3)]

# トラック・表彰台・レジ・9
TRK = empty(HIDE); HIDEALL.append(TRK); DASH = [noline(box, (.09, .9, .01), (x, 0, 0), INK, TRK, 0) for x in (-1.2, 0, 1.2) for _ in range(12)]
POD = empty(HIDE); HIDEALL.append(POD)
for x, h, m, s_ in ((0, 1.3, YEL, "1"), (-1.75, .7, G1, "2"), (1.75, .7, G1, "2")): box((1.7, 1.5, h), (x, 0, h / 2), m, POD, .05); text(s_, .75 if h > 1 else .55, (x, -.79, h / 2), INK, POD)
TAPE = empty(HIDE); HIDEALL.append(TAPE); TP = [box((1.5, .03, .22), (q * .8, 0, 0), YEL, TAPE, 0) for q in (-1, 1)]
NIN = empty(HIDE); HIDEALL.append(NIN); n9 = text("9", 4.2, (0, 0, 0), RED, NIN); n9.data.extrude = .35; n9.data.bevel_depth = .05; n9b = text("9", 4.2, (0, .25, 0), INK, NIN); n9b.data.extrude = .3; n9b.data.offset = .1
WALL = [("$19", "$20"), ("$9.99", "$10"), ("$49", "$50"), ("$29", "$30"), ("$99", "$100"), ("$5.99", "$6"), ("$39", "$40"), ("$79", "$80"), ("$1.99", "$2"), ("$59", "$60"), ("$199", "$200"), ("$89", "$90"), ("$69", "$70"), ("$3.99", "$4"), ("$149", "$150")]
WT = [Tag(a, b, i in (1, 2, 4, 6, 11, 13)) for i, (a, b) in enumerate(WALL)]; [HIDEALL.append(w.r) for w in WT]

# ---------- 場面 ----------
RING = [(-1.25, -.75), (1.3, -.65), (-.8, -1.55), (.85, -1.6), (-1.55, .35), (1.6, .4), (0, -2.05), (-1.9, -1.35), (1.95, -1.3)]
def crowd(t, u, mood="wow"):
    for i, (m, (x, y)) in enumerate(zip(MEN, RING)):
        e = ease(u, i % 4 * .07, .75); sx = (-1 if x < 0 or i == 6 else 1); a = (sx * (2.9 + .4 * (i % 3)), -4.4 - .55 * (i % 4)); p = mix(a, (x, y), e)
        m.pose(t, (p[0], p[1], 0), "happy" if e > .97 else mood, "run" if e < .97 else "cheer", math.atan2(-p[0], p[1]) + math.pi if False else math.atan2(p[0], -p[1]) * -1 + math.pi if e < .97 else math.atan2(p[0], -p[1]) * .35, .8)
def hook(t):
    u = t + .62 if t < END / 2 else t - K["loop"]; crowd(t, u); g = cl(u / 1.6)
    D49.pose(t, (0, 0, .55), "happy" if u > .9 else "wow", "cheer", k=1.3)
    sh = "shock" if u > .3 else "smile"; D44.pose(t, (-1.95, 2.3, .9), sh, "head" if u > .3 else "idle", .15, 1.1); D54.pose(t, (1.95, 2.3, .9), sh, "head" if u > .3 else "idle", -.15, 1.1, 1)
    look((0, 0, 2.25), (0, -11.2 + .5 * g, 4.5))
def smug(t):
    D49.pose(t, (0, 0, .4), "happy", "cheer", k=1.15); u = 9
    for i, (m, (x, y)) in enumerate(zip(MEN, RING)):
        if i in (2, 3, 6): continue
        m.pose(t, (x * 1.15, y * .9, 0), "happy", "cheer", -x * .3, .85)
    v = t - K["c0"]; look((0, 0, 2.2), (.5 - .2 * v, -10.6 + .35 * v, 2.6))
def gaan(t):
    v = t - K["c0"]; D44.pose(t, (-.95, 0, 0), "shock", "head", .18); D54.pose(t, (.95, .1, 0), "shock", "head", -.18, 1, 1); look((0, 0, 1.95), (0, -6.7 + .3 * v, 2.0))
def book(t):
    v = t - K["p1"]; e = back(t, K["p1"] + .1, .4); b = BOOKS[0]; b.r.location = (-1.0 + 1.0 * ease(t, K["p1"] + .55, .35), 0, 0); b.r.scale = (1.15 * max(.01, e),) * 3; b.set(cl(ease(t, K["p1"] + .55, .35)))
    j = back(t, K["p1"] + .8, .45)
    if j > .01: D49.pose(t, (0, .1, .16), "happy", "cheer" if v < 1.6 else "idle", k=max(.01, .85 * j), spin=math.pi)
    look((0, 0, 1.1 ), (.3 * math.sin(v), -9.0 + .2 * v, 4.6))
def three(t):
    a = K["p1b"]
    for i, d in enumerate((D44, D49, D54)):
        x = (i - 1) * 1.95; BOOKS[i].r.location = (x, 0, 0); BOOKS[i].r.scale = (.48,) * 3; BOOKS[i].set(1)
        s = ease(t, a + .12 + i * .2, .4); d.pose(t, (x, .1, .08), "smile" if s < 1 else "wow", "idle", k=.92, ph=i, spin=math.pi * (3 * (1 - s)), up=hop(t, a + .12 + i * .2, .4, .3))
    BOOKS[0].r.scale = (.48,) * 3; look((0, 0, 1.75), (0, -11.6 + .2 * (t - a), 3.6))
def close(d, i, mood, act, x, rz):
    def f(t):
        v = t - K["p2"][i]; d.pose(t, (0, 0, 0), mood, act, rz, 1, i, up=hop(t, K["p2"][i], .3, .25)); look((x, 0, 2.2), (x + .1, -6.3 + .25 * v + .8 * max(0, .15 - v) / .15, 2.0))
    return f
def track(t, sp=9):
    TRK.location = (0, 0, 0)
    for i, o in enumerate(DASH): o.location.y = -6 + (i % 12 * 2 - t * -sp) % 24 - 3
def front(t):
    v = t - K["p3"]; track(t, -9); lead = .35 * math.sin(v * 5); near = v > (S[3] + D[3] * .55 - K["p3"])
    D44.pose(t, (-.85, lead, 0), "go", "run", .1 if near else 0); D54.pose(t, (.85, -lead, 0), "go", "run", -.1 if near else 0, ph=1.2); look((0, 0, 2.05), (0, -9.4, 1.5))
def side(t):                                                            # 足もとのアップ：歩幅までそろっている
    track(t, -11); D44.pose(t, (-1.0, 0, 0), "grit", "run", .35); D54.pose(t, (1.0, 0, 0), "grit", "run", .35); look((0, 0, .5), (1.5, -5.4, .5))
def eye(t):
    v = t - K["hush"]; D49.pose(t, (0, 0, 0), "grit", "hips"); look((0, 0, 1.78), (0, -3.6 + .5 * v, 1.55))
def dash(t):
    v = t - K["p4"]; track(t, -16); e = ease(t, K["p4"], .45); D49.pose(t, (0, 3.5 - 4.6 * e - .5 * v, 0), "go", "run", up=.1, k=1.08)
    D44.pose(t, (-1.45, .5 + 1.6 * e + 1.2 * v, 0), "shock", "run", .1); D54.pose(t, (1.45, .5 + 1.6 * e + 1.2 * v, 0), "shock", "run", -.1, ph=1); look((0, 0, 1.98), (.0, -8.8, 1.0))
def win(t):
    v = t - K["win"]; POD.location = (0, 0, 0); D49.pose(t, (0, 0, 1.3), "happy", "cheer", up=hop(t, K["win"], .45, .7), spin=2 * math.pi * (1 - ease(t, K["win"], .6)))
    D44.pose(t, (-1.75, 0, .7), "sad", "idle", .1, .86); D54.pose(t, (1.75, 0, .7), "sad", "idle", -.1, .86, 1)
    for i, m in enumerate(MEN): m.pose(t, ((i - 4) * .78, -2.6 - .55 * (i % 2), -1.25), "happy", "cheer", math.pi - (i - 4) * -.1, .85)
    look((0, 0, 2.15), (.5 - .3 * v, -11.8 + 1.4 * (1 - ease(t, K["win"], .35)) * -1 + .2 * v, 3.4))
def gaze(t):
    v = t - K["p5"]; m = MEN[1]; m.pose(t, (-.95, 0, 0), "smile" if v < .55 else "shock" if v < 1.1 else "wow", "look", .5); w = WT[2]; w.r.location = (.85, -.3, 1.05 + .04 * math.sin(t * 5)); w.r.rotation_euler = (0, 0, -.45); w.r.scale = (1.15,) * 3
    look((0, 0, 1.25), (0, -6.3 + .2 * v, 1.5))
def nine(t):
    v = t - K["p5b"]; e = back(t, K["p5b"], .5); NIN.location = (0, 1.5, 2.45 + .08 * math.sin(t * 4)); NIN.scale = (max(.01, 1.12 * e),) * 3; NIN.rotation_euler = (0, 0, 2 * math.pi * (1 - ease(t, K["p5b"], .7)) + .22 * math.sin(t * 2.5))
    for i, x in enumerate((-1.95, -1.5, 1.5, 1.95)): MEN[i + 2].pose(t, (x, -.2 - 1.1 * (i in (1, 2)), 0), "wow" if v > .3 else "shock", "cheer", math.pi + x * .25, .85)
    look((0, 0, 1.95), (0, -9.6 + .2 * v, 1.9))
def pick(t):
    v = t - K["p6"]; D49.pose(t, (0, .3, 0), "happy", "cheer" if v > .9 else "wow" and "hips", k=1.12); D44.pose(t, (-1.75, 1.9, 0), "flat" if v < 1 else "sad", "idle", .25, 1); D54.pose(t, (1.75, 1.9, 0), "flat" if v < 1 else "sad", "idle", -.25, 1, 1)
    for m, sx, a in ((MEN[1], -1, .25), (MEN[3], 1, .5)):
        e = ease(t, K["p6"] + a, .65); m.pose(t, (sx * (2.9 - 1.75 * e), -1.6 + .75 * e, 0), "wow" if e < 1 else "happy", "run" if e < 1 else "hug", -sx * (1.0 - .45 * e) * -1 * -1 if e < 1 else sx * -.5, .92)
    look((0, 0, 1.75), (.25 * math.sin(v), -9.4 + .25 * v, 2.6))
def wall(t):
    v = t - K["wall"]
    for i, w in enumerate(WT):
        c, r = i % 3, i // 3; a = K["wall"] + .12 + (c + r) * .13; e = ease(t, a, .34); w.r.location = ((c - 1) * 1.62, 0, (4 - r) * 1.28 + .06 * math.sin(t * 5 + i)); w.r.scale = (1.12 + .25 * hop(t, a + .1, .35, 1),) * 3
        w.r.rotation_euler = (0, .05 * math.sin(t * 5 + i * 2), math.pi * (1 - e))
    look((0, 0, 2.72), (.5 - .3 * v, -10.9 + .25 * v, 2.9))
SHOTS = dict(hook=hook, smug=smug, gaan=gaan, book=book, three=three, c44=close(D44, 0, "smile", "idle", .75, .25), c49=close(D49, 1, "go", "hips", -.75, -.2), c54=close(D54, 2, "smile", "idle", .75, .25),
             front=front, side=side, eye=eye, dash=dash, win=win, gaze=gaze, nine=nine, pick=pick, wall=wall)
if __name__ == "__main__": run_pages(SHOTS, pages)
