"""遊園地の値上げ：チケットくんの値札が跳ね上がる → 12,400円 → 客が減る → 売上の塔は伸びる → 1人の買い物が増えた → 面積=売上 → 数だけが成長じゃない
（実在の城・キャラクター・ロゴは再現しない）"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../common"))
from comic_road import *
def park(x, y=3.4):
    for q, c in ((-1, "FF5A5F"), (1, "3A86FF")): tent(c, 1.15).location = (x + q * 3.0, y, 0)
# 0
floor(0, "BFE3A8"); W0 = Wheel(2.3); T0 = Ticket(); N0 = Flip("いくら?", "12,400円", .66, 3.3, 1.15, "FFFFFF", "FF3D4D", "1A1420", "FFFFFF"); P0 = [Shock(i) for i in (1, 3)]; park(0)
# 1
A1 = 200; floor(A1, "FFE9B8"); T1 = Ticket(); N1 = Sign("12,400円", .86, 4.3, 1.45, "FF3D4D", "FFFFFF"); P1 = Shock(2); B1 = [bill(None, .9) for _ in range(6)]
# 2
A2 = 400; box((26, 34, .3), (A2, 8, -.15), M("BFE3A8"), None, 0); W2 = Wheel(1.9, "8338EC"); C2 = Crowd(39); [setattr(tent(c, 1.3), "location", (A2 + q * 3.3, 7, 0)) for q, c in ((-1, "FF5A5F"), (1, "3A86FF"))]
# 3
A3 = 600; floor(A3, "FFF0C9"); M3 = Tower(2.5, 4.6, "FFC93C", "FFF3B8", 2, 2.1); R3 = Rain(16); K3 = [cyl(.62, .2, HIDE, M("FFD23F" if i % 2 else "FFB400"), None, .04) for i in range(24)]
# 4
A4 = 800; floor(A4, "FFE3EA"); P4 = Emo(0)
def popcorn():
    e = empty(); cone(.42, .6, 1.1, (0, 0, .55), M("FF4D4D"), e, 24, .02); [ball(.24, (.34 * math.cos(a), .34 * math.sin(a), 1.2), M("FFF3C4"), e, seg=12) for a in [i * 1.25 for i in range(5)]]; ball(.3, (0, 0, 1.35), M("FFF3C4"), e, seg=12); return e
def plush():
    e = empty(); m = M("9B6BFF"); ball(.5, (0, 0, .5), m, e, (1, .8, 1)); ball(.46, (0, -.05, 1.25), m, e); [ball(.16, (q * .36, 0, 1.68), m, e, seg=12) for q in (-1, 1)]; [ball(.06, (q * .15, -.47, 1.32), EYE, e, seg=8) for q in (-1, 1)]; ball(.1, (0, -.47, 1.18), M("FFD9E6"), e, seg=10); return e
def bagb():
    e = empty(); box((1.1, .6, 1.2), (0, 0, .6), M("2EC4B6"), e, .05); torus(.26, .05, (0, 0, 1.25), M("FFFFFF"), e); cyl(.25, .08, (0, -.3, .6), M("FFD23F"), e, 0, (math.pi / 2, 0, 0)); return e
def burger(): e = empty(); ball(.55, (0, 0, .62), M("E8A04A"), e, (1, 1, .7)); cyl(.58, .14, (0, 0, .52), M("5FBF4A"), e); cyl(.55, .2, (0, 0, .36), M("7A3B1E"), e); cyl(.54, .22, (0, 0, .14), M("E8A04A"), e, .08); return e
TK4 = Ticket(); G4 = [popcorn(), plush(), bagb(), burger()]; V4 = [coin(1.25) for _ in range(18)]
# 5
A5 = 1000; floor(A5, "D5E0FF"); BX = empty(); BB = box((1, 1, 1), (0, 0, .5), M("2EC4B6"), BX, 0); FX = empty(); F5 = SFace(FX, 0, 0, 0, 2.3); AX = [arrow("3A86FF", .5), arrow("FF3D4D", .5, False)]; P5 = [Emo(i) for i in range(5)]; V5 = [coin(.9) for _ in range(9)]
# 6
A6 = 1200; floor(A6, "D5DAF0"); C6 = Crowd(26); B6 = 1260; floor(B6, "BFE3A8"); W6 = Wheel(1.7, "FF5A8A"); P6 = [Emo(i) for i in (0, 2, 4)]; T6 = Ticket(); R6 = Rain(12)
def off(): gone(W0, T0, N0, P0, T1, N1, P1, B1, W2, M3, R3, K3, P4, TK4, G4, V4, BX, FX, AX, P5, V5, W6, P6, T6, R6); C2.put([], 0); C6.put([], 0)
JUMP = tm(0, 1); PRICE = tm(1, 1.25); DROP = tm(2, 1); RISE = tm(3, 1); MORE = tm(4, 1); AVG = tm(4, 2); MAN = tm(4, 3); KAKE = tm(5, 1); PER = tm(5, 2); ONLY = CUT[6]; GROW = tm(6, 1); LOOP = END - .3
events(jump=JUMP, price=PRICE, drop=DROP, rise=RISE, more=MORE, avg=AVG, man=MAN, kake=KAKE, per=PER, grow=GROW, loop=LOOP)
def hook(t):
    n = t > JUMP; W0.put((0, 2.6, 1.55), t, "shock" if n else "", 1.0); T0.put((0, -1.2, .25 * abs(math.sin(t * 7)) + .5 * ease(t, JUMP, .15) * (1 - ease(t, JUMP + .15, .25))), t, "grin" if n else "", .92, arm=1); N0.put((0, -1.5, 2.85 + .25 * abs(math.sin(t * 7))), ease(t, JUMP - .05, .28), 1 + .12 * bounce(t, JUMP + .2, 1))
    for i, p in enumerate(P0): p.go(((-2.45, 2.45)[i], -2.2, 0), t, "shock" if n else "", k=.85, arm=1, ph=i)
    return [shot(0, 14.4 - .7 * ease(t, 0, CUT[1]), 2.6 + shake(t, JUMP + .2, .12), 3.7, FULL, ("burst",) if not n else ("burst", "FFB3C7", "FF8FAE"))]
def update(t):
    off()
    if t < CUT[1] or t >= LOOP: return hook(t if t < CUT[1] else 0)
    if t < CUT[2]:
        n = t > PRICE; T1.put((A1 + .7, .2, 0), t, "grin" if n else "", 1.45, arm=1 if n else 0); u = back(t, PRICE - .05, .22) if t > PRICE - .05 else 0; N1.put((A1, -.9, 5.15), u, .03 * math.sin(t * 9)); P1.go((A1 - 2.15, -1.9, 0), t, "shock" if n else "", k=1.0, arm=1 if n else 0)
        if n:
            for i, b in enumerate(B1): p, r = fly(t, PRICE + .07 * i, (A1 - 2.0, 1.6, 2.0), (-.5 + .9 * i, 0, 7.5 + .4 * (i % 3)), 8, 3); b.location = p; b.rotation_euler = (r, r * .7, 0)
        return [shot(A1, 14.2, 2.75 + shake(t, PRICE, .14), 3.6, FULL, ("dots", "DDF5FF", "9FD8F5") if not n else ("burst",))]
    if t < CUT[3]:
        pos = []
        for i in range(39):
            r_, c = divmod(i, 6); x, y = A2 - 3.0 + 1.2 * c + .6 * (r_ % 2), 3.6 - 1.15 * r_; j = {5: 0, 12: 1, 20: 2, 27: 3, 33: 4, 16: 5}.get(i); pos.append((x + (9 * ease(t, DROP + .15 * j, .9) if j is not None and t > DROP else 0), y))
        W2.put((A2, 7.5, .2), t, "sad" if t > DROP else "", 1.25); C2.put(pos, t, 1.25, .15 if t > DROP else .35, 7)
        return [dict(cam=((A2, 0, 2.55), (A2, -13.4, 7.4)), poly=FULL, bg=("dots", "DDF5FF", "9FD8F5") if t < DROP else ("gloom",), anc={})]
    if t < CUT[4]:
        g = .45 + .75 * (back(t, RISE - .05, .5) if t > RISE - .05 else 0); n = t > RISE; M3.put((A3, .2, 0), t, "grin" if n else "", 1.0, g=g, sq=.03 * abs(math.sin(t * 9)))
        for i, k in enumerate(K3): q, j = divmod(i, 6); h = back(t, CUT[3] + .03 * i, .15) if t > CUT[3] + .03 * i else 0; k.location = (A3 + (-2.75, -2.2, 2.2, 2.75)[q], (-.6, -1.6, -1.6, -.6)[q], .12 + .22 * j * (1 + .6 * (g - .45))) if h else HIDE
        if n: R3.fall(A3, t + 3, 0, 9)
        return [shot(A3, 14.4, 2.95 + shake(t, RISE, .14), 3.7, FULL, ("dots", "FFF2C2", "FFD36B") if not n else ("burst",))]
    if t < CUT[5]:
        m = t > MAN; P4.go((A4, -.6, 0), t, "laugh" if t > MORE else "", k=1.35, arm=1 if t > MORE else 0); TK4.put((A4 - 2.2, .6, 3.9), t, "", .52 * (back(t, MORE, .2) if t > MORE else 0) + .001)
        for i, (o, p) in enumerate(zip(G4, ((1.5, .4, 3.7), (2.1, -1.2, .1), (-2.2, -1.2, .1), (2.25, .2, 2.0)))): a = MORE + .28 * (i + 1); put(o, (A4 + p[0], p[1], p[2] + .12 * abs(math.sin(t * 7 + i))), 1.05 * (back(t, a, .2) if t > a else 0), .1 * math.sin(t * 5 + i))
        for i, v in enumerate(V4): a = AVG + .05 * i; u = ease(t, a, .25); v.location = (A4 - 2.55 + 1.02 * (i % 6), -2.6 - .25 * (i // 6), .35 + .42 * (i // 6) + 6 * (1 - u)) if t > a else HIDE
        return [shot(A4, 14.3, 2.75 + shake(t, MAN, .12), 3.5, FULL, ("dots", "FFF2C2", "FFD36B") if not m else ("burst",))]
    if t < CUT[6]:
        g = ease(t, PER + .35, .7); w, h = 4.6 - .7 * g, 2.45 + 1.4 * g; u = back(t, CUT[5] + .05, .25) if t > CUT[5] + .05 else .01; BX.location = (A5 + .35, 0, .02); BX.scale = (w * u, 1.2, h * u); FX.location = (A5 + .35, -.66, h * .7); FX.scale = (max(.01, u),) * 3; F5.set(t, "grin" if g > .8 else ""); n = 5 if g < .5 else 4
        if t > KAKE - .55:
            for i in range(n): P5[i].go((A5 + .35 + (i - (n - 1) / 2) * w / n, -1.6, 0), t, "", k=.56, ph=i)
        if t > PER - .1:
            k = int(3 + 5 * g)
            for i in range(k): V5[i].location = (A5 + .35 - w / 2 - .4, -.6, .3 + i * h / k); V5[i].scale = (.8,) * 3
        return [shot(A5, 14.2, 2.35, 3.4, FULL, ("dots", "D5E6FF", "9CC3F7") if g < .8 else ("burst", "A5F0E0", "5AD6C0"), b=(A5 + .35, -.7, h + .1))]
    e = ease(t, GROW - .1, .22); u, d = split(e, 940); C6.put([(A6 - 2.75 + .92 * (i % 7) + .4 * (i // 7 % 2), 1.6 - 1.15 * (i // 7)) for i in range(26)], t, 1.25, .12, 9); r = [shot(A6, 14.2, 2.7 - .1 * e, 5.2, u, ("gloom",))]
    if e > .02:
        W6.put((B6, 2.2, .1), t, "", .95); R6.fall(B6, t + 3, 0, 6)
        for i, p in enumerate(P6): p.go((B6 - 2.0 + 2.0 * i, -1.3, .3 * abs(math.sin(t * 8 + i))), t, "laugh", k=.92, arm=1, ph=i)
        r.append(shot(B6, 14.4, 1.6, 3.4, d, ("burst",)))
    return r
run(update)
