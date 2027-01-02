"""コメダ：看板が裏返る喫茶店 → 10軒中9軒にオーナー → 本部は何を? → 工場とトラック → 店が売れると本部も → 一緒に大きく → 支える側"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../common"))
from comic_market import *
def cafe(sign="喫茶店", size=.8): return Shop("FFF1DA", "9A4B2A", sign, "FFD23F", "5A2E1A", size)
def hq(w=2.2, h=4.0):
    o = Tower(w, h, "F08A4A", "FFF3B8", 2, 2.0); g = Sign("本部", .62, 1.7, .85, "FFFFFF", "1A1420"); g.o.parent = o.b; g.put((0, -w * .45 - .15, h - 2.25)); return o
# 0
floor(0, "FFE9B8"); S0 = cafe(Flip("喫茶店", "実は…?", .78, 3.1, 1.1, "FFD23F", "D8324A", "5A2E1A", "FFFFFF")); C0 = Cup(); B0 = Bread(); R0 = Rain(14)
# 1
A1 = 200; floor(A1, "BFE3A8"); S1 = [cafe(None) for _ in range(10)]; P1 = [Emo(i) for i in range(9)]; G1 = Sign("本部", .7, 1.9, 1.0, "F08A4A", "FFFFFF")
# 2
A2 = 400; floor(A2, "DCEBF5"); H2 = hq(); P2 = Shock(3)
# 3
A3 = 600; floor(A3, "DCEBF5"); F3 = Filler("F08A4A"); belt(A3); L3 = [(Bread, Beans)[i % 2]() for i in range(6)]; B3 = 660; floor(B3, "8E9AB0"); T3 = Truck(); S3 = cafe(None); K3 = [box((1.3, .3, .05), HIDE, M("FFFFFF"), None, 0) for _ in range(4)]
# 4
A4 = 800; floor(A4, "FFF0C9"); S4 = cafe("大人気!", .75); C4 = Crowd(12); B4 = 860; floor(B4, "FFE3A6"); H4 = hq(2.0, 3.4); L4 = [(Bread, Beans)[i % 2]() for i in range(4)]; M4 = [coin(1.3) for _ in range(6)]
# 5
A5 = 1000; floor(A5, "CDEFD9"); H5 = hq(); S5 = [cafe(None) for _ in range(4)]
# 6
A6 = 1200; floor(A6, "FFE3EA"); H6 = hq(2.2, 3.3); PL6 = box((6.4, 2.4, .3), (A6, .1, 0), M("B5713A"), None, .06); S6 = cafe("主役", .9); R6 = Rain(14); HN = [ball(.3, HIDE, M("F08A4A"), None, seg=20) for _ in (0, 1)]; AR = [line([(0, 0, 0), (0, 0, 1)], .13, M("F08A4A")) for _ in (0, 1)]
def off():
    gone(S0, C0, B0, R0, S1, P1, G1, H2, P2, F3, L3, T3, S3, K3, S4, H4, L4, M4, H5, S5, H6, S6, R6, HN, AR); C4.put([], 0)
TURN = tm(0, 1); NINE = CUT[1] + .3; OWN = tm(1, 1); WHAT = tm(2, 1); DELI = tm(3, 1); SELL = tm(4, 0) + .1; ALSO = tm(4, 1); GROW = tm(5, 1); SUP = tm(6, .3); BIG = tm(6, 1); LOOP = END - .3
events(turn=TURN, nine=NINE, own=OWN, what=WHAT, deli=DELI, sell=SELL, also=ALSO, grow=GROW, sup=SUP, big=BIG, loop=LOOP)
def hook(t):
    n = t > TURN; S0.put((0, .2, 0), t, "grin" if n else "", 1.2, sq=.04 * abs(math.sin(t * 7)) + bounce(t, TURN + .2, .12)); S0.s.put((0, -.6, 3.65), ease(t, TURN - .05, .3), 1, .05 * math.sin(t * 6))
    C0.put((-1.75, -2.3, .12 * abs(math.sin(t * 7))), t, "shock" if n else "", .8, arm=1); C0.steam(t); B0.put((1.75, -2.3, .12 * abs(math.cos(t * 7))), t, "shock" if n else "", .78, arm=1); R0.fall(0, t + 6, 0, 8)
    return [shot(0, 14.2 - .7 * ease(t, 0, CUT[1]), 2.75 + shake(t, TURN + .2, .12), 3.8, FULL, ("burst",) if not n else ("burst", "FFB3C7", "FF8FAE"))]
def update(t):
    off()
    if t < CUT[1] or t >= LOOP: return hook(t if t < CUT[1] else 0)
    if t < CUT[2]:
        for i, s in enumerate(S1):
            r, c = divmod(i, 2); x, y, z = A1 - 1.5 + 3.0 * c, 2.6 - 1.2 * r, 5.1 - 1.32 * r; u = back(t, CUT[1] + .05 + .06 * i, .22); s.put((x - .45, y, z), t, "", .42 * max(.01, u)); o = OWN - .1 + .07 * i
            if i < 9 and t > o: P1[i].go((x + .85, y - .6, z + .12 * abs(math.sin(t * 8 + i))), t, "", k=.5 * back(t, o, .2), arm=1)
            if i == 9 and t > OWN + .6: G1.put((x + .72, y - .6, z + .5), .46 * back(t, OWN + .6, .2))
        return [shot(A1, 14.0, 2.7, 3.0, FULL, ("dots", "DDF5FF", "9FD8F5"))]
    if t < CUT[3]:
        w = t > WHAT; H2.put((A2 + 1.0, .6, 0), t, "grin" if w else "", 1.05, sq=.03 * abs(math.sin(t * 8))); P2.go((A2 - 1.8, -1.8, 0), t, "flat" if w else "", k=1.25, rot=.12 * math.sin(t * 4), arm=.5 if w else 0)
        return [shot(A2, 14.0, 2.75, 3.7, FULL, ("dots", "D5E6FF", "9CC3F7"), p=(A2 - 1.8, -1.9, 3.3))]
    if t < CUT[4]:
        e = ease(t, DELI - .1, .22); u, d = split(e, 940); dp = flow(t, A3, L3, CUT[3] - 2, sp=2.2, rate=1.9, k=.66, show=lambda x: x > -.3); F3.put((A3, 0, 0), t, "", 1, dp, .06 * dp)
        r = [shot(A3, 14.4, 2.9 - .2 * e, 3.8, u, ("dots", "FFE9C9", "FFC98A"), f=(A3, -.5, 5.2))]
        if e > .02:
            T3.put((B3 - 3.6 + 2.6 * ease(t, DELI - .1, 1.1), -1.2, 0), t, "", .92); S3.put((B3 + 2.2, .6, 0), t, "", .72, sq=.06 * abs(math.sin(t * 9)))
            for i, k in enumerate(K3): k.location = (B3 + 4 - (t * 6 + i * 2.4) % 9.6, -2.9, .02)
            r.append(shot(B3, 13.4, .8, 2.9, d, ("speed",), s=(B3 + 2.2, 0, 2.6)))
        return r
    if t < CUT[5]:
        e = ease(t, ALSO - .1, .22); u, d = split(e, 920); S4.put((A4 + .2, .2, 0), t, "", 1.15 - .1 * e, sq=.06 * abs(math.sin(t * 9)))
        C4.put([(A4 - 3.0 + 1.05 * (i % 6) + .4 * (i // 6) + 7 * (1 - ease(t, CUT[4] + .1 + .04 * i, .4)), -2.4 - 1.1 * (i // 6)) for i in range(12)], t, 1.0, .35, 9); r = [shot(A4, 14.4, 2.9 - .5 * e, 4.3, u, ("burst",))]
        if e > .02:
            H4.put((B4 - 1.85, .8, 0), t, "", .8, sq=.05 * abs(math.sin(t * 9)))
            for i, p in enumerate(L4): p.put((B4 - .35 + (t * 3.0 + i * 1.5) % 6.0, -1.3, .25 * abs(math.sin(t * 9 + i))), t, "", .68, arm=1, run=1, ph=i)
            for i, c in enumerate(M4): w = (t * .7 + i / 6) % 1; c.location = (B4 + 3.4 - 4.2 * w, -.3, 2.3 + 1.0 * math.sin(math.pi * w)); c.rotation_euler = (0, 0, t * 6 + i)
            r.append(shot(B4, 13.4, .45, 2.9, d, ("dots", "FFF2C2", "FFD36B")))
        return r
    if t < CUT[6]:
        g = ease(t, GROW - .05, .9); H5.put((A5, 1.0, 0), t, "", .8 + .42 * g, sq=.05 * abs(math.sin(t * 9)))
        for i, s in enumerate(S5): x, y = ((-2.1, -.6), (2.1, -.6), (-1.1, -2.4), (1.1, -2.4))[i]; s.put((A5 + x * (1 + .08 * g), y, .12 * abs(math.sin(t * 9 + i))), t, "", .34 + .2 * g)
        return [shot(A5, 14.2, 2.85, 3.8, FULL, ("dots", "D3F7E9", "8FE3C4") if t < GROW else ("burst", "A5F0E0", "5AD6C0"))]
    s = ease(t, SUP - .1, .35); b = t > BIG - .05; z = .15 + 3.0 * s; PL6.location.z = z; S6.put((A6, .1, z + .15), t, "", .78, sq=.05 * abs(math.sin(t * 8)))
    if s > .05:
        H6.put((A6, -.1, 0), t, "grin" if b else "", .85, g=s)
        for q, h, a in zip((-1, 1), HN, AR): p0, p1 = Vector((A6 + q * .9, -.6, 1.3 * s)), Vector((A6 + q * 2.1, -.9, z - .35)); v = p1 - p0; h.location = p1; a.location = p0; a.rotation_euler = v.to_track_quat("Z", "Y").to_euler(); a.scale = (1, 1, v.length)
    if b: R6.fall(A6, t + 3, 0, 8)
    return [shot(A6, 14.0, 2.85 + shake(t, BIG, .1), 3.4, FULL, ("dots", "FFD6E2", "FFA9C2") if not b else ("burst",), hq=(A6, -.8, 1.5))]
run(update)
