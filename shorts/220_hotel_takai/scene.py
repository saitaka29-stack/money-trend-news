"""ホテル：値札に驚く客と暗い空き部屋 → 空いてるよ！／満室です → 部屋は余り、掃除の人が1人 → 散らかった部屋は販売中止 → 旅行客が殺到、鍵の取り合い → 満室にせず値段を上げる → 売った数 vs 残った利益 → 冒頭へ"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../common"))
from comic_price import *
BC = ("3A86FF", "FF7BAC", "2EC4B6", "FFB400", "8338EC", "FF8A3D")
floor(0, "FFE3C2"); R0 = Rooms(2); B0 = [Bed(c) for c in BC]; P0 = Shock(3); G0 = Sign("1泊\n1.8万円", .56, 2.3, 1.6, "FFD23F", "D8324A"); S0 = suitcase()
A1 = 200; floor(A1, "D9D2F2"); box((9, .2, 16), (A1, 2.2, 7), M("4A4478")); box((1.5, .1, 1.7), (A1 + 2.1, 2.0, 4.4), M("8FA6E8"), None, .03); ball(.35, (A1 + 2.1, 1.9, 4.6), M("FFF3B8"), None, (1, .2, 1)); B1 = Bed("FF7BAC")
C1 = 260; floor(C1, "FFE3C2"); N1 = Shock(0, "26356B"); P1 = Shock(3); F1 = Flip("空室", "満室", .75, 2.2, 1.15, "FFFFFF", "D8324A", "2F9E5B", "FFFFFF"); box((3.0, 1.0, 1.2), (C1 - 1.4, -.9, .6), M("9A6236"), None, .08); S1 = suitcase("FF8A3D")
A2 = 400; floor(A2, "DDF3EE"); B2 = [Bed(c) for c in BC]; X2 = mark(False); N2 = Shock(2, "2FA36B"); K2 = broom(.95); D2 = [drop(1.3) for _ in range(6)]
A3 = 600; floor(A3, "D5D8EE"); B3 = Bed("FF7BAC", True); G3 = Sign("販売中止", .82, 3.9, 1.35, "D8324A", "FFFFFF"); U3 = [puff("B9AFC9") for _ in range(5)]
A4 = 800; floor(A4, "FFF0C9"); CR = Crowd(26); K4 = key(1.0); P4 = [Shock(0), Shock(5)]
A5 = 1000; floor(A5, "FFE9C7"); H5 = Hotel(); T5 = [Sign(s, .68, 2.5, 1.1, "FFD23F", "D8324A") for s in ("1万円", "1.5万円", "2万円")]; C5 = [coin(1.3) for _ in range(12)]; AR = arrow("FF3B3B", .8, False)
A6 = 1200; floor(A6, "E4F0FF"); W6 = Seesaw(w=5.5); B6 = [Bed(c) for c in BC[:3]]; Q6 = [Stack(8, .5), Stack(8, .5), Stack(8, .5)]; H6 = Hotel()
ALL = [R0, B0, P0, G0, S0, B1, N1, P1, F1, S1, B2, X2, N2, K2, D2, B3, G3, U3, K4, P4, H5, T5, C5, AR, W6, B6, [q.o for q in Q6], H6]
WHY = tm(0, 1); EMPTY = tm(1, 1); FULL_ = tm(1, 2); NOT = tm(2, .6); MAN = tm(2, 1); STOP = tm(3, 1); RUSH = tm(4, 0); TUG = tm(4, 1); EASY = tm(5, 1); UP = tm(5, 2); GAIN = tm(5, 2.6); NUM = tm(6, 1); LEFT = tm(6, 2); LOOP = END - .3
events(why=WHY, empty=EMPTY, full=FULL_, non=NOT, man=MAN, stop=STOP, tug=TUG, easy=EASY, up=UP, gain=GAIN, num=NUM, left=LEFT, loop=LOOP)
def hook(t):
    g = t > WHY - .05; R0.put((0, 1.2, 0), 1.02)
    for i, (b, c) in enumerate(zip(B0, R0.c)): b.put((c[0] * 1.02, .9, c[2] * 1.02), t, "sad" if i % 2 else "", .58, arm=.9, ph=i, rot=.05 * math.sin(t * 8 + i))
    G0.put((1.4, -1.9, 1.05), 1.05, .05 * math.sin(t * 8)); P0.go((-.95, -2.3, .2 * abs(math.sin(t * 8)) * g), t, "shock", k=1.25, arm=1 if g else .2, sq=bounce(t, WHY, .1)); put(S0, (-2.3, -2.0, 0), .8)
    return [shot(0, 14.0 - .7 * ease(t, 0, WHY + .5), 2.75 + shake(t, WHY, .15), 3.9, FULL, ("burst",))]
def update(t):
    gone(*ALL); CR.put([], t)
    if t < CUT[1] or t >= LOOP: return hook(t if t < CUT[1] else 0)
    if t < CUT[2]:
        a = FULL_ - .12; e = ease(t, a, .22); u, d = split(e, 860); g = t > EMPTY - .05
        B1.put((A1 - .2, -.8, .25 * e + .3 * abs(math.sin(t * 9)) * g), t, "" if g else "sad", 1.55 - .5 * e, arm=1 if g else .1, rot=.05 * math.sin(t * 10) * g); r = [shot(A1, 13.8, 2.6, 3.7, u, ("dots",), b=(A1 - .2, -1, 3.2))]
        if e > .02:
            N1.go((C1 - 1.4, -.2, .55), t, "", k=1.1, arm=.1); F1.put((C1 - 1.4, -1.6, 1.0), ease(t, a + .2, .3), .95); P1.go((C1 + 1.75, -1.2, 0), t, "shock" if t > a + .45 else "", k=1.2, arm=.9); put(S1, (C1 + .55, -1.8, 0), .8); r.append(shot(C1, 13.4, 1.0, 2.6, d, ("burst",)))
        return r
    if t < CUT[3]:
        m = t > MAN - .1
        for i, b in enumerate(B2): x, y, z = ((i % 3 - 1) * 2.15, .9 - 1.3 * (i // 3), 0); a = CUT[2] + .05 * i; b.put((A2 + x, y + .8, (2.55 if i < 3 else 0) + 3 * (1 - min(1, back(t, a, .22)))), t, "shock" if m else "", .78, ph=i, arm=.7 if m else .2)
        if t > NOT - .05 and not m: put(X2.o, (A2, -2.2, 3.1), 1.7 * back(t, NOT - .05, .2), .05 * math.sin(t * 9))
        if m:
            x = A2 + 1.9 * math.sin((t - MAN) * 5.2); N2.go((x, -2.7, .15 * abs(math.sin(t * 18))), t, "hold", k=1.45, arm=.6, rot=.12 * math.cos((t - MAN) * 5.2)); put(K2, (x + .95, -3.0, .1), 1.0, .5 * math.sin(t * 16))
            for i, d in enumerate(D2): v = (t * 2.2 + i / 6) % 1; put(d, (x + (-1, 1)[i % 2] * (.6 + 1.0 * v), -3.0, 3.0 + .9 * v - 1.6 * v * v + .2 * (i // 2)), 1.25 * (1 - v * .6))
        return [shot(A2, 14.2, 2.85 + shake(t, MAN, .12), 3.9, FULL, ("dots", "D5FAEF", "8FE0C8") if not m else ("speed",))]
    if t < CUT[4]:
        g = t > STOP; d = cl((t - STOP + .12) / .12); B3.put((A3, -.8, 0), t, "shock" if g else "sad", 1.75, arm=.2 + .7 * g, sq=bounce(t, STOP, .12))
        for i, p in enumerate(U3): v = (t * .7 + i * .2) % 1; put(p, (A3 + (i - 2) * 1.3, -.2, 3.3 + 1.8 * v), .8 * math.sin(math.pi * v))
        if d > 0: G3.put((A3, -3.0, 3.4 + 3 * (1 - d)), 1.15 + .9 * (1 - d), -.14)
        return [shot(A3, 14.0, 2.75 + shake(t, STOP, .2), 3.8, FULL, ("gloom",) if g else ("dots", "E6E0F5", "BDB2DE"))]
    if t < CUT[5]:
        g = t > TUG - .08; v = ease(t, CUT[4], 1.1); CR.put([(A4 + ((i * .618) % 1 - .5) * 7.2 + (1 - v) * (-7 if i % 2 else 7), 2.6 - 2.6 * (i / 26) + 1.0) for i in range(26)], t, 1.05, .35, 11)
        x = A4 + .35 * math.sin(t * 7) * g; w = .05 * math.sin(t * 20)
        put(K4, (x, -2.4, 2.25 + w if g else 4.3 + .1 * math.sin(t * 5)), 1.05, .12 * math.sin(t * 9))
        for q, p in zip((-1, 1), P4): xx = A4 + q * (1.8 if g else 4.4 - 2.6 * ease(t, TUG - .5, .4)) + (x - A4); p.go((xx, -1.9, 0), t, "angry" if g else "", k=1.35, rot=q * .22 * g, hands=((-q * .55 - .1, -.75, 1.0), (-q * .55 + .1, -.75, 1.25)) if g else None, arm=.5)
        return [shot(A4, 14.2, 2.8 + shake(t, TUG, .15), 3.9, FULL, ("dots", "FFF0C4", "FFD88A") if not g else ("burst",))]
    if t < CUT[6]:
        g = t > UP - .05; n = 0 if not g else 1 if t < UP + .55 else 2; x = A5 - 1.3; H5.put((x, -.6, .2 * abs(math.sin(t * 8)) * (t > GAIN)), t, "grin" if g else "", 1.2, arm=1 if g else .2, sq=bounce(t, UP, .08)); z = (2.2, 3.1, 4.0)[n]; td = CUT[5] + .1 if n == 0 else UP - .05 if n == 1 else UP + .55
        T5[n].put((A5 + 1.62, -1.5, z), .88 * back(t, td, .22), .05 * math.sin(t * 9))
        if g:
            put(AR, (A5 + 1.62, -.6, 1.3 + .15 * math.sin(t * 9)), .9)
            for i, c in enumerate(C5):
                v = (t - GAIN) * 1.1 - i * .09
                if v > 0: v %= 1.1; put(c, (x + ((i * .618) % 1 - .5) * 3.6, -2.2, 7 - 6.4 * min(1, v)), 1.15, 0, t * 9 + i)
        return [shot(A5, 14.0, 2.8 + shake(t, UP, .12) + shake(t, UP + .55, .14), 3.8, FULL, ("dots", "FFF0C4", "FFD88A") if not g else ("burst",))]
    g = ease(t, LEFT - .05, .25); ov = .05 * math.sin((t - LEFT) * 16) * math.exp(-(t - LEFT) * 4) if t > LEFT else 0; a = -.2 * ease(t, NUM - .05, .25) * (1 - g) + .22 * g + ov; W6.put((A6, -1.0, 0), a); l = W6.end(-1); r = W6.end(1)
    if t > NUM - .1:
        for i, b in enumerate(B6): b.put((l[0] + (i % 2 - .5) * 1.15 * (i < 2), -1.0, l[2] + (1.3 if i == 2 else 0)), t, "shock" if t > LEFT else "", .46, rot=a, ph=i, bob=0)
    if g > 0:
        for i, q in enumerate(Q6): q.put((r[0] + (i - 1) * .85, -1.0 - .2 * (i == 1), r[2] - .05 - (i - 1) * .85 * math.sin(a) + 3 * (1 - g)), 5 + 2 * (i == 1))
    H6.put((A6, .9, 0), t, "grin" if g else "", 1.1, arm=1 if g else .2); return [shot(A6, 14.2, 2.7 + shake(t, LEFT, .15), 3.7, FULL, ("dots",) if not g else ("burst",), l=(l[0], -1, l[2] - .75), r=(r[0], -1, r[2] - .75))]
run(update)
