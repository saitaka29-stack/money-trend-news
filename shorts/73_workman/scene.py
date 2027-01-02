"""ワークマン：値下げシールを拒む作業着 → ハンマーをはね返す値札 → 流行が終わって縮む値段 → 損を積んだ値段の塔 → 風に動じない作業着 → 倉庫で寝て来年売れる → 損の積み木を飛ばす"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../common"))
from comic_wear import *
WK = lambda: Wear("work", "2F5FC4", "FF9A1F")
# 0
floor(0, "FFE3A6"); W0 = WK(); P0 = Shock(1, "35A65A"); S0 = Sign("値下げ", .62, 2.3, 1.0, "FF3B3B", "FFFFFF")
# 1
A1 = 200; floor(A1, "BFE3F5"); N1 = Price(["¥1,900"]); H1 = hammer(); W1 = [WK() for _ in range(2)]
# 2
A2 = 400; floor(A2, "FFD6E2"); D2 = Wear("dress", "FF6FA0", "FFF3B0"); N2 = Price(["¥3,000", "¥1,500", "¥500"]); T2 = Sign("流行中!", .6, 2.7, .95, "FFD23F", "D8324A"); E2 = Sign("流行 終了", .56, 3.0, .95, "4B5488", "FFFFFF")
# 3
A3 = 600; floor(A3, "E9DCF7"); P3 = Shock(3, "8338EC"); B3 = [Block("服の代金", "3A86FF"), Block("お店のもうけ", "35A65A", size=.43)]; L3 = Block("値下げの損", "E0483C", size=.48); N3 = Price(["値段"], size=.6)
# 4
A4 = 800; floor(A4, "C9E8B5"); W4 = WK(); helmet(W4); F4 = [Wear("tee", c, "FFFFFF") for c in ("FF6FA0", "B57BFF", "FFB400")]; G4 = Sign("流行", .7, 1.9, 1.0, "FF6FA0", "FFFFFF")
# 5
A5 = 1000; floor(A5, "D9C7A8"); W5 = WK(); C5 = [Carton() for _ in range(4)]; F5 = Flip("今年", "来年", .8, 2.5, 1.2, "FFFFFF", "FFD23F"); N5 = Price(["¥1,900"]); P5 = Shock(0); Q5 = Shock(2); R5 = Rain(12)
# 6
A6 = 1200; floor(A6, "FFE3A6"); B6 = [Block("服の代金", "3A86FF"), Block("お店のもうけ", "35A65A", size=.43)]; L6 = Block("値下げの損", "E0483C", size=.48); N6 = Price(["値段", "安い!"], size=.6); W6 = WK(); X6 = WK(); crown(X6.b, (0, 0, 2.5), 1.0); Z6 = [Emo(i) for i in (0, 2, 3)]
def off(): gone(W0, P0, S0, N1, H1, W1, D2, N2, T2, E2, P3, B3, L3, N3, W4, F4, G4, W5, C5, F5, N5, P5, Q5, R5, B6, L6, N6, W6, X6, Z6)
NO = tm(0, 1); LEFT = tm(1, 1); HIT = tm(1, 2.35); OVER = tm(2, 1); CUTP = tm(2, 2); LOSS = tm(3, 1.1); UP = tm(3, 2); WIND = tm(4, 1); NEXT = tm(5, 1); SELL = tm(5, 2.45); KICK = tm(6, .45); LOW = tm(6, 1.1); WIN = tm(6, 2); LOOP = END - .3
events(no=NO, left=LEFT, hit=HIT, over=OVER, cutp=CUTP, loss=LOSS, up=UP, wind=WIND, next=NEXT, sell=SELL, kick=KICK, low=LOW, win=WIN, loop=LOOP)
def hook(t):
    n = t > NO; r = ease(t, NO, .2); a = ease(t, .1, NO - .15)
    W0.put((-1.35, -1.2, .25 * back(t, NO, .2) * n), t, "shock" if n else "sad", 1.42 + .1 * r, arm=1 if n else 0, sq=bounce(t, NO, .18), rot=.04 * math.sin(t * 40) * (n and t < NO + .4))
    P0.go((2.0 + .2 * r, .3, 0), t, "shock" if n else "", k=1.15, arm=.5, rot=.14 * r); S0.put((1.95 - .65 * a + .5 * r, -2.1, 2.0 + 1.5 * r), .8, -.1 + .35 * r + .05 * math.sin(t * 9))
    return [shot(0, 13.6 - .5 * ease(t, 0, CUT[1]), 2.75 + shake(t, NO, .16), 3.6, FULL, ("burst", "FFE03A", "FFB400") if not n else ("burst", "FF8A7A", "FF5A4D"), w=(-1.15, -1.2, 4.6))]
def tower(x, parts, t, N, top, mode="", lab=0, k=1):
    N.say(lab); N.put((x, -.6, top), t, mode, k)
def update(t):
    off()
    if t < CUT[1] or t >= LOOP: return hook(t if t < CUT[1] else 0)
    if t < CUT[2]:
        h = t > HIT; u = ease(t, HIT - .28, .28) ** 2; b = cl((t - HIT) / .5)
        N1.put((A1 - .1, -1.2, 0), t, "grin" if h else "sad" if t > LEFT + .6 else "", 1.45, arm=1 if h else 0, sq=bounce(t, HIT, .14))
        for q, w in zip((-1, 1), W1):
            if t > LEFT - .1 and not (t > HIT - .5): w.put((A1 + q * 2.15, .9, 0), t, "sad", 1.1 * back(t, LEFT - .1, .25), ph=q)
        if t > HIT - .5:
            r = -1.0 + 1.25 * u if not h else .25 - 2.2 * b; put(H1, (A1 + 1.7 + 2.6 * b, -1.6, 5.3 - .55 * u + 1.9 * b), 1, r)
        return [shot(A1, 13.4, 2.8 + shake(t, HIT, .2), 3.6, FULL, ("dots",) if not h else ("burst",))]
    if t < CUT[3]:
        o = t > OVER + .35; c = t > CUTP; i = 0 if not c else 1 if t < CUTP + .38 else 2; k = (.98, .8, .6)[i]; a = CUTP if i == 1 else CUTP + .38
        D2.put((A2 - 1.45, -.9, 0), t, "shock" if c else "sad" if o else "", 1.45, arm=0 if o else 1, sq=.1 * (i > 0)); N2.say(i); N2.put((A2 + 1.6, -1.4, 0), t, "shock" if c else "sad" if o else "", k * (1 + .0), sq=bounce(t, a, .35) if c else 0)
        if not o: T2.put((A2, -1.6, 5.3), back(t, CUT[2], .25), .05 * math.sin(t * 8))
        else: E2.put((A2, -1.6, 5.3 - .0), back(t, OVER + .35, .2), -.06)
        return [shot(A2, 13.8, 2.75 + shake(t, a, .14) * c, 3.6, FULL, ("gloom",) if o else ("dots", "FFE3EE", "FF9CC2"))]
    if t < CUT[4]:
        x = A3 + 1.15; f = cl((t - LOSS + .2) / .2) ** 2 if t > LOSS - .2 else 0; u = back(t, LOSS - .02, .3) if t > LOSS else 0
        for j, b in enumerate(B3): b.put((x, 0, 1.0 * j), 1, 0, bounce(t, LOSS, .08))
        N3.say(0); N3.put((x, -.1, 2.0 + 1.0 * u + .25 * abs(math.sin(t * 9)) * (t > UP)), t, "shock" if t > LOSS else "", .95)
        if f: L3.put((x + 5 * (1 - f), -.05, 2.0), 1, 0, bounce(t, LOSS, .12))
        P3.go((A3 - 1.95, -1.2, 0), t, "shock" if t > UP else "flat" if t > LOSS else "", k=1.1, arm=1 if t > UP else .2)
        return [shot(A3, 14.2, 2.95 + shake(t, LOSS, .12), 3.8, FULL, ("dots", "F3E8FF", "CBA8F5") if t < UP else ("burst", "FFC9A8", "FF9C7A"), top=(x, -.5, 5.9), loss=(x, -.8, 2.5))]
    if t < CUT[5]:
        w = t > WIND - .1; W4.put((A4, -1.4, 0), t, "grin" if w else "", 1.6, arm=0 if w else .8, rot=.02 * math.sin(t * 30) * w, sq=bounce(t, CUT[4], .12))
        if w:
            for i, f in enumerate(F4): u = (t - WIND + .1) * 9 - 1.9 * i; f.put((A4 - 5 + u, .9 - .2 * i, 1.2 + (i % 3) * 1.25 + .3 * math.sin(t * 9 + i)), t, "shock", .75, arm=1, rot=t * 7 + i)
            G4.put((A4 - 5 + (t - WIND + .1) * 6.5, 1.2, 5.3), .9, .25)
        return [shot(A4, 13.4, 2.75, 3.5, FULL, ("dots", "E3F7D5", "A7DB88") if not w else ("speed", "FFD0E2", "FFFFFF", "FF9CC2"))]
    if t < CUT[6]:
        n = t > NEXT; s = t > SELL
        if not s:
            for i, c in enumerate(C5): c.put((A5 + (-2.1, 2.1, -2.1, 2.1)[i], .9, (0, 0, 1.3, 1.3)[i]), t, "", .95, ph=i)
            W5.put((A5, -1.1, .15), t, "" if n else "sad", 1.25, rot=0 if n else 1.0 * 0 + .18 * math.sin(t * 3), sq=bounce(t, NEXT, .2) if n else .06 * math.sin(t * 4), bob=n, arm=1 if n else 0)
            if not n: [setattr(e, "scale", (1, .5, .1)) for e in W5.f.f.eyes]
            F5.put((A5, -1.2, 5.3), ease(t, NEXT - .1, .3), back(t, CUT[5], .2))
            if t > NEXT + .55: N5.put((A5 + 1.75, -2.3, 0), t, "", .72 * back(t, NEXT + .55, .25), arm=1)
            return [shot(A5, 13.8, 2.7, 3.6, FULL, ("gloom", "B9AE9C", "7C715F") if not n else ("dots", "FFF3C4", "FFD060"), pr=(A5 + 1.55, -2.3, 2.2))]
        P5.go((A5 - 1.9, -.7, .3 * abs(math.sin(t * 9))), t, "", k=1.05, arm=1); Q5.go((A5 + 1.95, -.7, .3 * abs(math.cos(t * 9))), t, "", k=1.05, arm=1); W5.put((A5, -1.6, .4 + .3 * abs(math.sin(t * 10))), t, "", 1.35 * back(t, SELL, .2), arm=1); R5.fall(A5, t + 1.2, SELL - .2, 8)
        return [shot(A5, 13.6, 2.75, 3.6, FULL, ("burst",))]
    if t < WIN:
        k = t > KICK; u = max(0, t - KICK); d = cl((t - KICK - .12) / .2) ** 2 if k else 0; x = A6 + 1.45
        for j, b in enumerate(B6): b.put((x, 0, 1.0 * j), 1, 0, bounce(t, KICK + .32, .1))
        L6.put((x + 11 * u, -.05, 2.0 + 5 * u - 5 * u * u), 1, 5 * u); N6.say(1 if t > LOW else 0); N6.put((x, -.1, 3.0 - d), t, "", .95 + .12 * (t > LOW) * back(t, LOW, .2), arm=1 if k else 0, sq=bounce(t, KICK + .32, .2))
        W6.put((A6 - 1.6 + 1.0 * ease(t, KICK - .25, .22) - 1.0 * ease(t, KICK + .15, .3), -1.3, 1.5 * hop(t, KICK - .3, .7, 1)), t, "grin" if t < KICK + .5 else "", 1.02, arm=.6 if not k else 1, run=1 if abs(t - KICK) < .35 else 0, rot=.35 * hop(t, KICK - .3, .7, 1))
        return [shot(A6, 14.2, 2.95 + shake(t, KICK, .2), 3.8, FULL, ("dots",) if not k else ("burst", "A5F0E0", "5AD6C0"))]
    X6.put((A6, -1.5, .25 * abs(math.sin(t * 8))), t, "", 1.55 * back(t, WIN, .25), arm=1)
    for i, z in enumerate(Z6): z.go((A6 + (-2.35, 2.35, 0)[i], (.6, .6, 2.2)[i], .3 * abs(math.sin(t * 9 + i)) + 1.6 * (i == 2)), t, "", k=.95, arm=1)
    return [shot(A6, 13.6, 2.85 + shake(t, WIN, .1), 3.6, FULL, ("burst",))]
run(update)
