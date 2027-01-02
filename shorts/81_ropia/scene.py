"""ロピア：屋根が開いて小さな社長 → 町のお肉屋さん → 牛を一頭 → 3つの売り場のチーフ → 安い!で走る → 売れ残りの責任 → 王冠を渡す"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../common"))
from comic_market import *
BAND = ("E0483C", "3A86FF", "35A65A")
def chiefs():
    L = [Shock(i) for i in (0, 1, 3)]; [tophat(p, "2A2438", c) for p, c in zip(L, BAND)]; return L
def counter(x, c): e = empty((x, -.9, 0)); box((1.9, 1.0, .95), (0, 0, .48), M(c), e, .08); box((2.0, 1.1, .14), (0, 0, 1.0), M("FFFFFF"), e, .03); return e
# 0
floor(0, "FFE9B8"); H0 = House(); Q0 = chiefs(); M0 = Meat("安!")
# 1
A1 = 200; floor(A1, "E6C79C"); S1 = Shop("FFE9C7", "E0483C", "お肉屋さん", "FFFFFF", "C2261C", .56); P1 = Emo(0, "FFFFFF"); [Tower(1.5, h, c, "FFF3D0", 2, face=False).put((A1 + x, 3.4, 0), 0) for x, h, c in ((-2.9, 3.6, "D9B48A"), (2.9, 4.2, "C9A27A"))]; M1 = Meat()
# 2
A2 = 400; floor(A2, "BFE3A8"); W2 = Cow(); S2 = Sign("まるごと!", .6, 2.9, .95, "FF3B3B", "FFFFFF"); R2 = [Meat("安!") for _ in range(3)]
# 3
A3 = 600; floor(A3, "DCEBF5"); Q3 = chiefs(); [counter(A3 + (i - 1) * 2.15, c) for i, c in enumerate(BAND)]; G3 = [Meat(), Fish(), Cabbage()]; N3 = [Sign("¥ OK!", .42, 1.5, .72, "FFD23F", "1A1420") for _ in Q3]
# 4
A4 = 800; floor(A4, "FFF0C9"); P4 = Shock(1); tophat(P4, "2A2438", BAND[1]); F4 = Fish(); T4 = Sign("今日だけ安い", .46, 2.8, .8, "FF3B3B", "FFFFFF"); B4 = 860; floor(B4, "FFE3A6"); F5 = Fish(); P5 = Shock(1); tophat(P5, "2A2438", BAND[1]); PU = [puff("FFFFFF") for _ in range(3)]
# 5
A5 = 1000; floor(A5, "A9B2CF"); P6 = Shock(3); tophat(P6, "2A2438", BAND[2]); K5 = [Cabbage() for _ in range(6)]; W5 = Weight(); X5 = Sign("責任", .9, 2.3, 1.3, "FFFFFF", "D8324A")
# 6
A6 = 1200; floor(A6, "FFE3EA"); O6 = Emo(2); tophat(O6, "FFB400", "8338EC"); Q6 = chiefs(); K6 = [empty() for _ in range(3)]; [crown(k, (0, 0, 0), 1.5) for k in K6]; B6 = empty(); crown(B6, (0, 0, 0), 2.4)
def off(): gone(H0, Q0, M0, S1, P1, M1, W2, S2, R2, Q3, G3, N3, P4, F4, T4, F5, P5, PU, P6, K5, W5, X5, O6, Q6, K6, B6)
OPEN = tm(0, 1); POP = tm(0, 2); BUT = tm(1, 1); COW = tm(2, 1); CHEAP = tm(2, 2); BUYP = tm(3, 1); CHI = tm(3, 2); FIND = CUT[4] + .25; RUN = tm(4, 1); LEFT = tm(5, 1); RESP = tm(5, 2); GEN = tm(6, 1); HAND = tm(6, 2.2); LOOP = END - .3
events(open=OPEN, pop=POP, but=BUT, cow=COW, cheap=CHEAP, buyp=BUYP, chi=CHI, find=FIND, run=RUN, left=LEFT, resp=RESP, gen=GEN, hand=HAND, loop=LOOP)
def hook(t):
    o = back(t, OPEN, .3) if t > OPEN else 0; H0.put((0, .6, 0), t, "shock" if 0 < t - OPEN < .9 else "", o, 1.08, sq=bounce(t, OPEN, .15))
    for i, p in enumerate(Q0):
        u = back(t, POP - .1 + .12 * i, .3) if t > POP - .1 + .12 * i else 0
        if u: p.go((-1.45 + 1.45 * i, .6, .2 + 2.25 * u + .15 * abs(math.sin(t * 8 + i))), t, "", k=.85, arm=1)
    M0.put((1.35, -2.6, .1 * abs(math.sin(t * 7))), t, "", .85, arm=.6, rot=.05 * math.sin(t * 6))
    return [shot(0, 14.4 - .6 * ease(t, 0, CUT[1]), 2.75 + shake(t, OPEN, .15), 3.9, FULL, ("burst", "FFE03A", "FFB400") if t < POP - .1 else ("burst", "A5F0E0", "5AD6C0"))]
def update(t):
    off()
    if t < CUT[1] or t >= LOOP: return hook(t if t < CUT[1] else 0)
    if t < CUT[2]:
        S1.put((A1 + .5, .4, 0), t, "", 1.15, sq=.04 * abs(math.sin(t * 8))); P1.go((A1 - 1.9, -1.7, 0), t, "", k=1.05, arm=1 if t > BUT else .2)
        if t > BUT - .05: M1.put((A1 + 1.1, -2.6, .15 * abs(math.sin(t * 8))), t, "", .75 * back(t, BUT - .05, .25), arm=1)
        return [shot(A1, 14.0, 2.7, 3.7, FULL, ("dots", "FBE6C4", "E8BE84"))]
    if t < CUT[3]:
        c = t > CHEAP - .1; g = back(t, COW - .15, .3) if t > COW - .15 else .7
        if not c: W2.put((A2, -.3, 0), t, "", 1.35 * g, sq=bounce(t, COW + .05, .15)); S2.put((A2, -1.6, 5.35), back(t, COW + .25, .25) if t > COW + .25 else .001, .05 * math.sin(t * 8))
        else:
            W2.put((A2, 1.0, 1.6), t, "", 1.1, arm=.6)
            for i, m in enumerate(R2): m.put((A2 + (i - 1) * 2.0, -1.9 - .3 * (i == 1), .25 * abs(math.sin(t * 9 + i))), t, "", .66 * max(.01, back(t, CHEAP - .1 + .1 * i, .25)), arm=1)
        return [shot(A2, 14.0, 2.75 + shake(t, COW + .05, .15), 3.7, FULL, ("dots", "DDF5FF", "9FD8F5") if not c else ("burst",))]
    if t < CUT[4]:
        b, c = t > BUYP - .05, t > CHI - .05
        for i, (p, g, n) in enumerate(zip(Q3, G3, N3)):
            x = A3 + (i - 1) * 2.15; p.go((x, .5, 1.6 + .25 * abs(math.sin(t * 9 + i)) * c), t, "", k=.98, arm=1 if c else .1); g.put((x, -1.3, 1.05), t, "", (.56, .66, .66)[i], ph=i)
            if b: n.put((x, -2.4, .62), .78 * max(.001, back(t, BUYP - .05 + .1 * i, .25)), .05 * math.sin(t * 6 + i))
        return [shot(A3, 14.0, 2.65, 3.9, FULL, ("dots",) if not c else ("burst", "A5F0E0", "5AD6C0"), a=(A3 - 2.15, 0, 4.9), b=(A3, 0, 4.9), c=(A3 + 2.15, 0, 4.9))]
    if t < CUT[5]:
        e = ease(t, RUN - .1, .2); u, d = split(e, 900); P4.go((A4 - 1.5, -1, 0), t, "shock" if t > FIND else "", k=1.15 - .15 * e, arm=1 if t > FIND else 0, sq=bounce(t, FIND, .2)); F4.put((A4 + 1.15, -1.2, .2 + .15 * abs(math.sin(t * 7))), t, "", 1.0 - .1 * e, arm=.6); T4.put((A4 + 1.15, -1.6, 3.15 - .2 * e), .95 * back(t, CUT[4], .25), .05 * math.sin(t * 7))
        r = [shot(A4, 13.6, 2.6 - .4 * e, 3.6, u, ("burst",))]
        if e > .02:
            x = B4 - 1.9 + (t - RUN) * 1.0; P5.go((x, -.5, .35 * abs(math.sin(t * 15))), t, "", k=.85, arm=1, rot=.22); F5.put((x + 1.75, -.8, .3 * abs(math.cos(t * 15))), t, "", .78, arm=1, run=1, rot=.1 * math.sin(t * 15))
            for i, q in enumerate(PU): w = (t * 2.4 + i * .33) % 1; put(q, (x - 1.2 - 1.8 * w, -.8, .3 + .5 * w), .8 * (1 - w) + .05)
            r.append(shot(B4, 13.2, .75, 2.9, d, ("speed", "FFE9A8", "FFFFFF", "FFC23D")))
        return r
    if t < CUT[6]:
        l, w = t > LEFT - .1, t > RESP - .05; f = cl((t - RESP + .05) / .22) ** 2 if w else 0
        P6.go((A5, -1.6, 0), t, "shock" if w else "flat" if l else "", k=1.15, arm=1 if w else 0, sq=(.1 * (f >= 1) + bounce(t, RESP + .17, .2)))
        for i, c in enumerate(K5):
            if l: x, z = ((-2.3, 0), (2.3, 0), (-2.5, 1.5), (2.5, 1.5), (-2.2, 3.0), (2.2, 3.0))[i]; q = cl((t - LEFT + .1 - .07 * i) / .25) ** 2; c.put((A5 + x, -.4, z + 6 * (1 - q)), t, "sad", .85, ph=i)
        if w: W5.put((A5, -1.5, 3.25 + 5 * (1 - f)), t, "grin", .9); X5.put((A5, -2.5, 5.55 + 5 * (1 - f)), .7)
        return [shot(A5, 14.2, 2.9 + shake(t, RESP + .17, .22), 3.8, FULL, ("gloom",) if l else ("dots",))]
    h = t > HAND - .05; u = ease(t, HAND - .05, .3)
    O6.go((A6 - 1.95 - .2 * u, -.6, 0), t, "", k=1.25, arm=1 if t > GEN - .1 else .1)
    for i, (p, k) in enumerate(zip(Q6, K6)):
        x = A6 + (.05, 1.0, 1.95)[i]; y = (-1.9, -.2, -1.9)[i]; z = .4 * abs(math.sin(t * 9 + i)) * h + .6 * (i == 1); p.go((x + .15, y, z), t, "", k=.82, arm=1 if h else 0)
        if h: put(k, mix((A6 - 1.9, -1, 4.3), (x + .15, y - .1, z + 2.45), ease(t, HAND - .05 + .07 * i, .3)), .8)
    if not h: put(B6, (A6 - 1.95, -.8, 4.0 + .12 * math.sin(t * 6)), .8, .08 * math.sin(t * 6))
    return [shot(A6, 14.0, 2.75, 3.8, FULL, ("dots", "FFD6E2", "FFA9C2") if not h else ("burst",), b=(A6 - 1.95, -.8, 4.6))]
run(update)
