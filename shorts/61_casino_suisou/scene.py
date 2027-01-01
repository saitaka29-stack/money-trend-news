"""カジノの水槽：警備の真ん中の水槽が入口 → 実話 → 管理の機械 → ネットにつながる → 侵入とデータ持ち出し → 水槽だけ変 → 鎖の一番弱い輪が切れる"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../common"))
from comic_story import *
def slot(x, y=1.5, c="D8324A", k=1):
    """スロットマシン"""
    e = empty((x, y, 0)); e.scale = (k,) * 3; box((1.5, 1.1, 2.7), (0, 0, 1.35), M(c), e, .15); box((1.2, .1, .75), (0, -.55, 1.75), M("FFFFFF"), e, .04); [ball(.14, (q * .36, -.62, 1.75), M(h), e, (1, .4, 1), 14) for q, h in ((-1, "FF5A5F"), (0, "FFC93C"), (1, "35C07A"))]; ball(.45, (0, 0, 2.8), M("FFC93C"), e, seg=20); cyl(.05, .8, (.9, 0, 1.8), M("DDE4F0"), e, 0); ball(.14, (.9, 0, 2.25), M("FF3B3B"), e, seg=12); return e
# 0
floor(0, "B5304A"); scenery(0, "5B2A6E"); [slot(x, 2.9, c, 1.15) for x, c in ((-2.9, "FFB400"), (2.9, "3A86FF"))]; T0 = Tank(3.6, 2.7); F0 = Fish(); G0 = [Shock(2, True), Shock(4, True)]; X0 = Thief(); SW0 = [drop(1.6) for _ in range(4)]
# 1
A1 = 200; floor(A1, "39407A"); W1 = Tower(3.6, 5.2, "D8324A", "FFE98A", 2, 2.6); SG1 = Sign("カジノ", .95, 3.5, 1.3, "FFC93C", "B5202F"); G1 = [Shock(0, True), Shock(3, True)]; BU1 = [ball(.13, HIDE, M("FFF3B8"), seg=10) for _ in range(12)]
# 2
A2 = 400; floor(A2, "CDEFF5"); T2 = Tank(4.6, 3.3); F2 = Fish(); M2 = Gauge(); FD2 = [ball(.1, HIDE, M("C9743A"), seg=8) for _ in range(9)]
# 3
A3 = 600; floor(A3, "DDE3FF"); M3 = Gauge(); GL3 = Globe(1.55); PU3 = [ball(.17, HIDE, M("FFC93C"), seg=12) for _ in range(7)]
pts3 = [(A3 - 1.7, -.3, 2.2), (A3 - 1.0, -.3, 1.0), (A3 + .1, -.3, 2.9), (A3 + .9, -.3, 4.2)]; line(pts3, .08, M("2A2240"))
# 4
A4 = 800; floor(A4, "8A7FC0"); M4 = Gauge(); X4 = Thief(); FO4 = [folder(c) for c in ("FFD23F", "FF8A3D", "6CC3F5", "8BE0AA", "FF9EC4", "FFD23F", "FF8A3D", "6CC3F5")]; HOLE = cyl(1.25, .2, HIDE, M("2A2240"), None, 0, (math.pi / 2, 0, 0), 48); HR = torus(1.25, .16, HIDE, M("FFC93C"))
# 5
A5 = 1000; floor(A5, "C7D0E6"); scenery(A5, "6C7BA8"); [slot(A5 + x, 1.8, c, .95) for x, c in ((-2.5, "3A86FF"), (2.5, "FFB400"))]; T5 = Tank(3.3, 2.4); F5 = Fish(); P5 = Shock(1, True); L5 = ball(.5, (A5, 0, 4.2), M("FF3B3B"), seg=24); LB5 = cyl(.6, .2, (A5, 0, 3.85), M("2A2240"))
# 6
A6 = 1200; K6 = []
for i in range(6):
    e = empty(); weak = i == 3; o = torus(.62, .1 if weak else .2, (0, 0, 0), M("F2A0B0" if weak else "AEB9CC"), e, (math.pi / 2, 0, 0) if i % 2 else (math.pi / 2, 0, math.pi / 2), (1, 1.35, 1)); K6.append(e)
SF6 = SFace(K6[3], 0, -1.0, .0, 1.5); WG6 = Weight(); floor(A6, "FFE3B0"); F6 = Fish()
def off(): gone(T0, F0, G0, X0, SW0, W1, SG1, G1, BU1, T2, F2, M2, FD2, M3, GL3, PU3, M4, X4, FO4, HOLE, HR, T5, F5, P5, K6, WG6, F6)
DROP = .25; ENT = tm(0, 1); FISH = tm(0, 2); REAL = tm(1, 1); MACH = tm(2, 1.55); FEED = tm(2, 1.2); NET = tm(3, 1); IN = tm(4, .45); DATA = tm(4, 1); SEND = tm(4, 2); ONLY = tm(5, 1); ODD = tm(5, 2); WEAK = tm(6, 1); SNAP = tm(6, 1.55); LOOP = END - .25
events(drop=DROP, ent=ENT, fish=FISH, real=REAL, mach=MACH, feed=FEED, net=NET, into=IN, data=DATA, send=SEND, only=ONLY, odd=ODD, weak=WEAK, snap=SNAP, loop=LOOP)
def hook(t):
    f = t > FISH - .05; T0.put((0, .2, 0), t, 1.15); F0.put((0, -.3, 2.55), t, "shock" if t > ENT - .1 else "sad", 1.25 + .5 * (back(t, FISH - .05, .3) if f else 0), rot=.05 * math.sin(t * 36) if f else 0)
    for i, p in enumerate(G0): p.go(((-1, 1)[i] * 2.35, -2.0, 0), t, "shock" if f else "angry", arm=.9 if f else 0, k=1.15, rot=0)
    for i, d in enumerate(SW0): u = (t * 1.3 + i * .27) % 1; at3(d, ((-1 if i % 2 else 1) * (1.1 + .5 * u), -1.4, 3.3 + .8 * math.sin(math.pi * u) - .8 * u), 1.6)
    p = ease(t, .15, .5) * (1 - ease(t, FISH - .15, .2)); X0.put((.0, 1.5, 1.5 + 1.75 * p), t, "grin", 1.0) if p > .02 else None
    return [shot(0, 14.0 - 1.6 * ease(t, ENT, .6), 2.9 + shake(t, DROP, .14) + shake(t, FISH, .2), 3.6, FULL, ("burst",), f=(0, -1, 4.9), xx=(0, 1.5, 5.4))]
def update(t):
    off()
    if t < CUT[1] or t >= LOOP: return hook(t if t < CUT[1] else 0)
    if t < CUT[2]:
        r = t > REAL - .05; W1.put((A1, .8, 0), t, "shock" if r else "grin", 1, sq=.03 * math.sin(t * 9)); SG1.put((A1, -1.0, 5.9), 1.0, .03 * math.sin(t * 5))
        for i, p in enumerate(G1): p.go((A1 + (-1, 1)[i] * 2.3, -2.2, 0), t, "shock" if r else "angry", k=1.05, arm=.8 * r)
        for i, b in enumerate(BU1): at3(b, (A1 - 1.9 + .345 * i, -1.3, 6.8), 1.0 + .5 * ((i + int(t * 8)) % 2))
        return [shot(A1, 15.0 - 1.0 * ease(t, CUT[1], 2), 3.9 + shake(t, REAL, .14), 3.2, FULL, ("dots", "B9A8F0", "7A62C9") if not r else ("burst",), w=(A1, -1, 4))]
    if t < CUT[3]:
        T2.put((A2, .4, 0), t, 1.1); m = back(t, MACH - .1, .3) if t > MACH - .1 else 0; F2.put((A2 - .9 + .4 * math.sin(t * 2), -.2, 2.3), t, "", 1.1)
        M2.put((A2 + 1.35, -1.2, 4.0 - .2 * m), t, "", .95 + .6 * m)
        for i, b in enumerate(FD2): u = (t * .8 + i * .13) % 1; at3(b, (A2 - 1.2 + .2 * (i % 5), -.3, 4.3 - 1.6 * u) if t > FEED else HIDE, 1)
        return [shot(A2, 13.6 - .9 * m, 2.9 + shake(t, MACH, .1), 3.5, FULL, ("dots",), m=(A2 + 1.35, -1.5, 5.3), f=(A2 - 1, -1, 3.5))]
    if t < CUT[4]:
        n = t > NET - .05; M3.put((A3 - 1.7, -.4, 2.6), t, "shock" if n else "", 1.45); GL3.put((A3 + 1.5, 0, 5.0), t, "grin" if n else "", .6 + .5 * (back(t, NET - .05, .3) if n else 0), .1 * math.sin(t * 4))
        L_ = length(pts3)
        for i, b in enumerate(PU3): at3(b, (lambda q: (q[0], q[1] - .1, q[2]))(along(pts3, L_ * ((t * 1.1 + i / 7) % 1))) if n else HIDE, 1.3)
        return [shot(A3, 14.0, 3.0 + shake(t, NET, .14), 3.5, FULL, ("dots", "DCE4FF", "A9B8F5") if not n else ("burst", "BFE9FF", "86CDF8"), g=(A3 + 1.5, 0, 6.9), m=(A3 - 1.7, -.6, 4.9))]
    if t < CUT[5]:
        d = t > DATA - .08
        if not d:
            e = back(t, IN - .15, .35) if t > IN - .15 else .25 * abs(math.sin(t * 8)); M4.put((A4, .9, 5.3), t, "shock", 1.5, .07 * math.sin(t * 30)); HOLE.location = (A4, .6, 2.3); HR.location = (A4, .5, 2.3); X4.put((A4, .2 - 2.6 * max(0, e), 1.0 - .9 * cl(e)), t, "grin", .55 + .85 * max(0, e), arm=cl(e))
            return [shot(A4, 13.4, 3.1 + shake(t, IN, .16), 3.5, FULL, ("gloom",) if t < IN - .15 else ("burst", "C9B6FF", "9C80EC"), xx=(A4, -2, 3.8))]
        X4.put((A4 + .6 + .25 * math.sin(t * 9), -1.6, 0), t, "grin", 1.35, arm=1, run=1, rot=.12)
        for i, f in enumerate(FO4): u = (t - DATA) * .9 - i * .1; at3(f, (A4 - 2.2 + 6.5 * (u % 1), -2.9 + .2 * i, 1.0 + .62 * i + .5 * math.sin(t * 7 + i)) if u > 0 else HIDE, 1.15, .25 * math.sin(t * 8 + i))
        return [shot(A4, 13.4, 3.0 + shake(t, DATA, .1), 3.5, FULL, ("speed", "B8A4FF", "FFFFFF", "7E63DD"), xx=(A4, -2, 4.6))]
    if t < CUT[6]:
        o = t > ODD - .05; z = t > ONLY - .05; T5.put((A5, .2, 0), t, 1.0 + .08 * abs(math.sin(t * 8)) * z); F5.put((A5, -.4, 2.1), t, "shock" if z else "sad", 1.1, rot=.06 * math.sin(t * 33) if z else 0); P5.go((A5 - 1.9 if not o else A5 - 1.5, -2.8, 0), t, "shock" if z else "flat", arm=.9 if o else 0, k=1.05)
        L5.scale = ((1 + .25 * abs(math.sin(t * 10))) if z else 1,) * 3
        return [shot(A5, 14.0 - 1.7 * ease(t, ONLY, .4), 2.8 + shake(t, ONLY, .14), 3.6, FULL, ("dots",), l=(A5, -.5, 5.1), f=(A5, -1, 3.4))]
    w = t > WEAK - .05; s = t > SNAP; u = .6 * max(0, t - SNAP); wob = .05 * math.sin(t * 5) * (not s)
    for i, e in enumerate(K6):
        z = 8.3 - i * 1.12 - .14 * ease(t, WEAK, .5) * (i >= 3)
        if s and i >= 3: e.location = (A6 + (1.4 * u if i == 3 else .1 * i * u), -1.0 * u * (i == 3), z + (3.0 * u if i == 3 else 0) - 9 * u * u); e.rotation_euler = (0, 5 * u if i == 3 else .6 * u, 0)
        else: e.location = (A6 + wob * i, 0, z); e.rotation_euler = (0, wob * 2, 0)
        e.scale = (1.15 + (.25 * back(t, WEAK, .3) if i == 3 and w else 0),) * 3
    SF6.set(t, "shock" if w else "sad"); WG6.put((A6 + wob * 7, 0, max(0, .25 - 9 * u * u)), t, "grin" if not s else "shock", .95, sq=bounce(t, SNAP + .15, .25) if s else 0)
    return [shot(A6, 15.2 - 2.0 * ease(t, WEAK - .1, .4), 4.3 + shake(t, SNAP, .2), 4.0, FULL, ("dots", "FFE9A8", "FFCF5A") if not w else ("burst",), w=(A6, -.3, 8.3 - 3.5))]
run(update)
