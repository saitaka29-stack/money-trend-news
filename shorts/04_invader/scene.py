"""敵が減ると速くなるゲーム（漫画風）。敵はオリジナルのデザイン"""
import os, sys
H = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.join(H, "../common"), H]
from people import *
from board import board, alive
PAGES, C = board(T, "en" if "--en" in sys.argv else "ja")
ROWS = [".##.....##.", "..##...##..", ".#########.", "###########", "###########", "###########", ".#########.", ".##.###.##.", "##...#...##"]
COLS = ["FF4F7B", "FFC21A", "3DDC84", "35B8FF", "B06BFF"]
def alien(col, simple=False):
    r = rig(empty()); pixel(ROWS, mat(col), r)
    if simple:
        for q in (-1, 1): flat([(-.09, -.12), (.09, -.12), (.09, .12), (-.09, .12)], q * .2, -.17, .48, BLK, r, 0, .02)
        return r, None
    return r, Face(r, 0, -.19, .5, .92, True)
BIG = alien("FF4F7B"); CREW = [alien(c) for c in COLS[1:]]; GRID = [alien(COLS[i // 11], True)[0] for i in range(55)]
def cape(r): return flat([(-.55, .75), (.55, .75), (.85, -.35), (.45, -.18), (0, -.42), (-.45, -.18), (-.85, -.35)], 0, .28, 0, mat("E8352E"), r, .02, .06)
CAPE = one(cape)

# ---------- コンピューターくん ----------
def chip():
    r = rig(empty()); b = empty((0, 0, 0), r); g, s = mat("2F9E77"), mat("D9DEE6", .015)
    box((1.25, .5, 1.05), (0, 0, .95), g, b, .06); box((1.0, .06, .8), (0, -.26, .95), mat("FFF3DC"), b, .03)
    for q in (-1, 1):
        for i in range(4): box((.2, .16, .1), (q * .7, 0, .6 + i * .23), s, b, 0)
    box((1.3, .55, .15), (0, 0, 1.4), WHT, b, .02); flat(ell(.08, .08), 0, -.3, 1.4, mat("E8352E", flat=True), b)
    for q in (-1, 1): e = prism([(0, 0), (.42, .12), (.36, -.08)], .06, (.62, .2, 1.4 + q * .06), WHT, b, 0); e.rotation_euler = (0, q * .3, 0)
    f = Face(b, 0, -.31, 1.0, .85, True); pose = limbs(b, (.62, -.1, .85), s, WHT, .06, .15)
    feet = [ball(.17, (q * .3, -.05, .12), mat("E8352E"), r, (1, 1.4, .7), 18) for q in (-1, 1)]; legs = [cyl(.06, .4, (q * .3, 0, .32), s, b, 0, v=12) for q in (-1, 1)]
    return dict(r=r, b=b, f=f, pose=pose, feet=feet, h=b)
CPU = chip()
DROP = [one(lambda r: lathe([(0, .3), (.05, .16), (.1, .02), (.07, -.07), (0, -.1)], mat("7FD8FF", .02), r, n=16)) for _ in range(6)]
def sweat(t, o, k=1):
    for i, d in enumerate(DROP):
        u = (t * 1.5 + i / 6) % 1; q = -1 if i % 2 else 1; d.location = (o[0] + q * (.55 + u * .7) * k, o[1] - .5, o[2] + (.3 + 1.1 * u - 1.6 * u * u + .1 * (i % 3)) * k); d.scale = (k * (1.1 - .5 * u),) * 3; d.rotation_euler = (0, -q * .7, 0)

# ---------- 人・機械 ----------
BOY = person("2F7BFF", "2B2130"); MAK = person("F2F2EC", "3B2F33", "side", glasses=True, collar="E8352E")
def cabinet(r):
    red, wood = mat("E8452E"), mat("B9793F"); pr = [(-.9, 0), (.9, 0), (.9, 3.9), (.2, 4.1), (-.75, 4.0), (-.75, 3.4), (-.25, 3.2), (-.45, 1.95), (-1.0, 1.7), (-1.0, 1.35), (-.8, 1.25)]
    for q in (-1, 1): o = prism(pr, .14, (q * 1.2, 0, 0), wood, r, .02); o.rotation_euler = (0, 0, pi / 2)
    box((2.3, 1.2, 1.4), (0, .1, .7), red, r, .02); box((2.3, .14, 1.35), (0, -.28, 2.6), mat("8FE8C6"), r, .02).rotation_euler = (-.16, 0, 0)
    e = box((2.26, .7, .12), (0, -.72, 1.6), mat("FFE9B8"), r, .02); e.rotation_euler = (.3, 0, 0); box((2.26, .4, .5), (0, -.5, 3.72), mat("FFD23F"), r, .03); box((2.3, 1.3, .1), (0, .1, 4.02), wood, r, 0)
    cyl(.035, .35, (-.6, -.85, 1.75), mat("C9CFD8", .02), r, 0); ball(.12, (-.6, -.87, 1.95), mat("E8352E", .02), r)
    for i, c in enumerate(("35B8FF", "FFD23F")): cyl(.12, .1, (.25 + i * .4, -.88, 1.66), mat(c, .02), r, .01, (.3, 0, 0), 20)
    box((.5, .06, .5), (0, -.52, .8), mat("8E9AA8"), r, .02); box((.05, .04, .24), (0, -.57, .84), BLK, r, 0)
    kit.text("GAME", .44, (0, -.72, 3.72), BLK, r)
CAB = one(cabinet); CABF = Face(CAB, 0, -.52, 2.62, 1.35, True)
MINI = [one(lambda r, c=c: pixel(ROWS, mat(c, flat=True), r, .035, .05)) for c in COLS[:3]]
PUFF = [one(lambda r: ball(.3, (0, 0, 0), mat("E9E4DA"), r, seg=20)) for _ in range(9)]
PCB = one(lambda r: (box((16, 20, .3), (0, -4.5, -.15), mat("1F7A5C"), r, 0), [box((.08, 19, .02), (-5 + i * .9, -4.5, .01), mat("FFD23F", flat=True), r, 0, ) for i in range(12)], [cyl(.3, .9, (x, 3, .45), mat("35B8FF", .012), r, .03, v=24) for x in (-2.6, -1.7, 2.0, 2.9)]))
FLOOR = one(lambda r: box((24, 22, .3), (0, -7.5, -.15), mat("C98A5A"), r, 0))
HEART = one(lambda r: flat([(16 * sin(a) ** 3 * .05, (13 * cos(a) - 5 * cos(2 * a) - 2 * cos(3 * a) - cos(4 * a)) * .05) for a in [2 * pi * i / 40 for i in range(40)]], 0, 0, 0, mat("FF3D5F", .02), r, .03, .3))
WREN = one(lambda r: (box((.13, .1, .75), (0, 0, 0), mat("C9CFD8", .02), r, .02), lathe([(.1, -.05), (.24, -.05), (.24, .05), (.1, .05)], mat("C9CFD8"), r, (0, 0, .5), 20).__setattr__("rotation_euler", (pi / 2, 0, 0))))
def smoke(t, o):
    for i, p in enumerate(PUFF): u = (t * .7 + i / 9) % 1; p.location = (o[0] + (.9 if i % 2 else -.9) + .3 * sin(i * 3 + u * 4), o[1], o[2] + u * 1.7); p.scale = ((.4 + 1.1 * u) * (1 if u < .8 else (1 - u) * 5),) * 3

# ---------- コマ ----------
def zig(t, w): return (abs((t * w) % 2 - 1) - .5) * 2
def rush(t):
    look((0, 0, 1.0), (0, -7.5, 1.3), jolt(t, C["hit"], .05)); h = C["hit"]; r, f = BIG
    if t < h:
        u = t / h; r.location = (zig(t + .28, 7) * 1.5 * (1 - u), 3.6 - 6.4 * u ** 2.2, .3 + .3 * sin(u * 9)); r.scale = (1.35,) * 3; f.set("smg", "grt", -1); r.rotation_euler = (0, .35 * sin(t * 28), 0)
    else:
        v = t - h; r.location = (.05 * sin(t * 31), -2.7 - .12 * v, .42 + .035 * sin(t * 37)); r.scale = (1.72 * (1 + squash(t, h) * .4), 1.5, 1.72 * (1 - squash(t, h) * .4)); f.set("sho" if v < .3 else "smg", "grt", -1); r.rotation_euler = (0, .05 * sin(t * 9), 0)
def loop(t): rush(max(0, t - END) * 0)
def boy(t):
    look((0, 0, 1.75), (0, -6.6, 2.1), .05); put(BOY, (0, .2, .1), 1.3); CPU  # レバーをにぎって大あわて
    BOY["f"].set("sho", "wav", -1); BOY["h"].rotation_euler = (0, .13 * sin(t * 22), .16 * sin(t * 13)); BOY["pose"]((-.5 + .12 * sin(t * 26), -.75, .72), (.5 + .03 * sin(t * 40), -.75, .68 - .08 * abs(sin(t * 24)))); sweat(t, (0, 0, 2.3), .9)
def cab(t):
    k = t > C["limit"]; look((0, 0, 2.25), (1.1, -10.6 + .25 * (t - S[1]), 3.0), jolt(t, C["limit"], .04), -20); FLOOR.location = (0, 0, 0)
    CAB.location = (-.35 + (.035 * sin(t * 50) if k else 0), .3, 0); CAB.rotation_euler = (0, .02 * sin(t * 43) if k else 0, -.12); CABF.set("x" if k else "n", "wav" if k else "smi", 1 if k else 0, t)
    put(BOY, (1.45, -.9, 0), .82, -.5); BOY["f"].set("sho" if k else "n", "o" if k else "smi", 1); BOY["pose"]((-.5, -.5, .75), (.55, -.2, .5)) if not k else BOY["pose"]((-.6, -.3, 1.4), (.6, -.3, 1.4))
    if k: smoke(t, (-.35, .1, 3.9))
    return dict(top=(-.35, -.8, 4.2))
NX = 4; STEPT = .46
def oneb(t):
    a = PAGES[2]["start"]; u = max(0, (t - a - .15) / STEPT); i = int(u); f = u - i; look((0, 0, 1.35), (.0, -10.2, 3.3), 0, 40); PCB.location = (0, 0, 0)
    def xo(j, n): return (n // NX + (1 if j < n % NX else 0)) * .34
    ord_ = [3, 2, 1, 0]; act = ord_[i % NX]; e = ease(f, .25, .5)
    for j, (r, fa) in enumerate(CREW):
        done = i // NX + (1 if ord_.index(j) < i % NX else 0); x = -1.72 + j * 1.0 + done * .17; up = 0
        if j == act: x += .17 * e; up = .55 * sin(pi * cl(f / .9)); ax, az = x, up
        r.location = (x, -.7, .02 + up); r.scale = (.86,) * 3; r.rotation_euler = (0, .12 * sin(f * 12) if up > .1 else 0, 0); fa.set("sho" if j == act else "n", "o" if j == act else "smi", 0, t + j * .7)
    p = CPU; put(p, (ax, .35, .55), 1.15); p["f"].set("x" if .2 < f < .75 else "n", "grt", -1); p["b"].location.z = .1 * sin(pi * cl(f / .9)); p["pose"]((-.42, -.85, .35 + az * .7), (.42, -.85, .35 + az * .7)); sweat(t, (ax, .1, 2.0), .8)
    return dict(al=(ax, -.9, 1.1 + az), cpu=(ax, 0, 2.6))
def grid(t, n, off, bob, sc_=.355, z0=2.35, act=-1):
    k = 0
    for i in range(55):
        g = GRID[(i * 34) % 55]                       # 消える順番をばらばらに
        q = (i * 34) % 55; x, y = q % 11, q // 11
        if i >= n: continue
        s = sc_ * (1.35 if q == act else 1); g.location = (off + (x - 5) * .43, 0, z0 - y * .5 + bob * ((x + y) % 2) + (.12 if q == act else 0)); g.scale = (s,) * 3
def many(t):
    look((0, 0, 1.0), (0, -10.8, 1.0), 0, 400); q = int((t - S[3] + .2) * 14) % 55; grid(t, 55, -.1, 0, act=q); return dict(act=((q % 11 - 5) * .43, -.3, 2.35 - q // 11 * .5 + .35))
def tired(t):
    look((0, 0, .95), (0, -7.0, 2.0), .04); PCB.location = (0, 0, 0); p = CPU; b = .05 * sin(t * 9); put(p, (0, 0, .0), 1.35); p["r"].rotation_euler = (.0, .24 + b, 0); p["b"].scale = (1 + b * .5, 1, 1 - b * .6)
    p["f"].set("x", "wav", 1); p["pose"]((-.85, -.35, .12), (.95, -.3, .3)); sweat(t, (.2, 0, 1.7), 1.0)
def fph(t):
    """倒すほど速くなる左右の動き：速さを足し合わせた位相"""
    a = PAGES[4]["start"]; s = 0; x = a
    while x < t: s += .02 * (1.0 + 26 / (3 + alive(x, T, C)) ** .9); x += .02
    return s
def few(t):
    n = alive(t, T, C); u = fph(t); look((0, 0, 1.0), (0, -10.8, 1.0), 0, 400)
    if n > 1: grid(t, n, .42 * zig(u, 1), .07 * (int(u * 4) % 2))
    else: BIG[0].location = (1.5 * zig(u, 1), 0, 1.5); BIG[0].scale = (.8,) * 3; BIG[1].set("smg", "grt", -1); BIG[0].rotation_euler = (0, .3 * sin(t * 30), 0)
def run_(t):
    look((0, 0, 1.05), (0, -7.0, 1.7), -.05); p = CPU; w = 34; go = ease(t, C['ran'], C['run'] - C['ran'] + .1); t0 = t; t = C['ran'] + (t - C['ran']) * (.3 + .7 * go); put(p, (.25 * sin(t * 17) * go, 0, .15), 1.35, 0); p["r"].rotation_euler = (0, .16, -.35); p["f"].set("smg" if go > .6 else "hap", "big" if go > .6 else "opn", -1 if go > .6 else 0); p["b"].location.z = .08 * abs(sin(t * w))
    for i, f in enumerate(p["feet"]): f.location = ((-.3 if i == 0 else .3) + .28 * sin(t * w + i * pi), -.05, .1 + .3 * max(0, cos(t * w + i * pi)))
    p["pose"]((-.85 - .1 * sin(t * w), -.55 + .4 * sin(t * w), .95), (.85, -.55 - .4 * sin(t * w), .95))
def solo(t): look((0, 0, 1.0), (0, -10.8, 1.0), 0, 0); r, f = BIG; r.location = (0, 0, .7); r.scale = (.7,) * 3; f.set("n", "o")
def maker(t):
    k = t > C["keep"]; u = t - C["keep"]; look((0, 0, 1.75), (-.2, -8.6, 2.3), jolt(t, C["keep"], .03), 260); FLOOR.location = (0, 0, 0); CAB.location = (1.25, 1.2, 0); CAB.rotation_euler = (0, 0, -.35); CAB.scale = (.95,) * 3
    CABF.set("hap" if k else "sho", "opn" if k else "wav", 0 if k else 1); p = MAK; put(p, (-.75, -.4, 0), 1.25, .15)
    p["f"].set("hap" if k else "n", "big" if k else "o", .5); p["b"].location.z = beat(t, .06) if k else 0; p["h"].rotation_euler = (0, 0 if k else .16 * sin(t * 3 + 1), 0)
    p["pose"]((-.62, -.45, 1.35 + .15 * (back(t, C["keep"], .25) if k else 0)), (.62, -.55, 1.55 if k else .95))
    if not k: WREN.location = (.05, -1.15, 1.5); WREN.rotation_euler = (0, .5 + .15 * sin(t * 8), 0); WREN.scale = (1.2,) * 3
    else: v = u; WREN.location = (.1 + v * 3, -1.2, 1.5 + 3 * v - 6 * v * v); WREN.rotation_euler = (0, v * 14, 0); WREN.scale = (1.2,) * 3
def thrill(t):
    look((0, 0, 1.65), (0, -6.9, 2.0), -.04, 110); put(BOY, (0, .2, .1), 1.3); p = BOY; b = abs(sin(t * pi / .3)); p["f"].set("sho", "big", .6); p["b"].location.z = .05 * b; p["pose"]((-.3, -.6, .95), (.3, -.6, .95))
    HEART.location = (0, -1.0, 1.02); HEART.scale = (.42 + .2 * b,) * 3
def weak(t):
    k = t > C["flip"]; u = t - C["flip"]; look((0, 0, 1.15), (0, -8.2, 1.5), jolt(t, C["flip"], .05), 60); r, f = BIG
    if not k: r.location = (0, 0, 0); r.scale = (1.35 + .03 * sin(t * 9), 1.2, 1.28); f.set("n", "wav", 1); sweat(t, (0, 0, 1.2), .8)
    else:
        s = 1 + 1.0 * back(t, C["flip"], .3); r.location = (0, 0, .35 + .1 * sin(t * 5)); r.scale = (s,) * 3; f.set("smg", "smi", -1); CAPE.location = (0, .1, .75 + .1 * sin(t * 5)); CAPE.scale = (2.15 * s / 2 * (1 + .05 * sin(t * 9)), 1.5, 2.0 * s / 2); CAPE.rotation_euler = (0, .06 * sin(t * 7), 0)
def last(t):
    u = (t - C["last"]) / (C["loop"] - C["last"]); look((0, 0, 1.0), (0, -7.5, 1.3), .02 * sin(t * 30) * u); r, f = BIG; d = u * u
    r.location = (zig((t - C["last"]) * (1 + 2.2 * u), 3.2) * (1.9 - .9 * d), 6 - 7.5 * d, .35 + .15 * sin(t * 19)); r.scale = (1.3,) * 3; r.rotation_euler = (0, .25 * sin(t * 24), 0); f.set("smg", "grt", -1)
run(PAGES, dict(rush=rush, boy=boy, cab=cab, one=oneb, many=many, tired=tired, few=few, run=run_, solo=solo, maker=maker, thrill=thrill, weak=weak, last=last, loop=loop))
