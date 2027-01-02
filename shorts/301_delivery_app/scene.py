"""配達アプリ：お金は誰に？ → 3つの行き先 → お店の手数料 → 店内とアプリの値段 → 客もサービス料 → 両方から → つながる場所 → 冒頭へ"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../common"))
from comic_pay import *
SH = J("お店", "SHOP"); sz = J(.8, .7); shop = lambda: Shop("FFE9C7", "E0483C", SH, "FFFFFF", "C2261C", sz)
floor(0, "FFF0C9"); B0 = Burger(); N0 = App(); K0 = [coin(1.1) for _ in range(9)]; Q0 = [Sign("?", .9, 1.0, 1.1, c, "D8324A") for c in ("FFFFFF", "FFD23F")]
A1 = 200; floor(A1, "E4F0FF"); S1 = shop(); R1 = rider(); N1 = App(); K1 = [[coin(1.0) for _ in range(4)] for _ in range(3)]; B1 = bill(None, 1.9)
A2 = 400; floor(A2, "FFE9F0"); S2 = shop(); N2 = App(); K2 = [cyl(.62, .3, HIDE, M("FFD23F" if i % 2 else "FFC21A"), None, .05) for i in range(20)]
A3 = 600; floor(A3, "D9F5EC"); B3 = [Burger(), Burger()]; G3 = [Sign(J("1000円", "¥1,000"), .62, 2.4, 1.0, "FFFFFF", "1A1420"), Sign(J("1300円", "¥1,300"), .62, 2.4, 1.0, "FFD23F", "D8324A")]; [cyl(1.35, .5, (A3 + q * 1.62, -.6, .25), M(c), None, .06) for q, c in ((-1, "9DB8EA"), (1, "FF9A8A"))]
A4 = 800; floor(A4, "FFE3A6"); P4 = Shock(3); N4 = App(); G4 = Sign(J("サービス料", "SERVICE FEE"), J(.62, .5), 3.9, 1.05, "FFFFFF", "D8324A"); K4 = [coin(1.1) for _ in range(6)]
A5 = 1000; floor(A5, "FFF0C9"); S5 = shop(); N5 = App(); P5 = Shock(0); K5 = [[coin(1.1) for _ in range(6)] for _ in range(2)]
A6 = 1200; floor(A6, "BFE3A8"); cyl(3.0, .5, (A6, -.6, .25), M("FFFFFF"), None, .08, v=60); cyl(2.6, .56, (A6, -.6, .25), M("FFD23F"), None, .04, v=60); N6 = App(); X6 = crown(N6.b, (0, 0, 3.4), 1.3); P6 = [Shock(i) for i in (0, 2, 5)]; S6 = shop(); R6 = rider(); H6 = [heart(.34) for _ in range(6)]
ALL = [B0, N0, K0, Q0, S1, R1, N1, K1, B1, S2, N2, K2, B3, G3, P4, N4, G4, K4, S5, N5, P5, K5, N6, P6, S6, R6, H6]
WHO = tm(0, 1, .55); T1 = [tm(1, 2, 1), tm(1, 3, 2), tm(1, 4, 3)]; THREE = tm(1, 1, .6); CUTF = tm(2, 1, 1.45); UP = tm(3, 2, .55); TOO = tm(4, 0, 0) + .25; SV = tm(4, 1, 1.35); BOTH = tm(5, 2, .7); HUB = tm(6, 1, .62); LAST = tm(6, 2, .8); LOOP = END - .3
events(who=WHO, three=THREE, s=T1[0], r=T1[1], a=T1[2], cutf=CUTF, up=UP, too=TOO, sv=SV, both=BOTH, hub=HUB, last=LAST, loop=LOOP)
def hook(t):
    B0.put((-1.3, -1.6, .35 * abs(math.sin(t * 7))), t, "shock", 1.36, arm=1, sq=bounce(t, .15, .12)); N0.put((1.75, .2, 0), t, "grin", 1.25, arm=.8, rot=.05 * math.sin(t * 6))
    for i, c in enumerate(K0): a = t * 1.5 + 2 * math.pi * i / 9; put(c, (2.7 * math.cos(a), -1.0 + 1.6 * math.sin(a), 4.6 + .3 * math.sin(t * 5 + i)), 1.0, 0, t * 6 + i)
    return [shot(0, 14.0 - .6 * ease(t, 0, 2.5), 2.75 + shake(t, .15, .12), 3.9, FULL, ("burst",))]
def update(t):
    gone(*ALL)
    if t < CUT[1] or t >= LOOP: return hook(t if t < CUT[1] else 0)
    if t < CUT[2]:
        g = [t > a - .05 for a in T1]; h = [.45 * abs(math.sin((t - a) * 8)) * (a < t < a + .8) for a in T1]; k = [.25 * bounce(t, a, 1) for a in T1]; bk = [back(t, CUT[1] + .1 * i, .3) for i in range(3)]
        S1.put((A1 - 2.1, -.2, h[0]), t, "", .62 * bk[0] * (1 + k[0])); R1.go((A1, -1.0, h[1]), t, "laugh" if g[1] else "", k=1.2 * bk[1] * (1 + k[1]), arm=1 if g[1] else .1); N1.put((A1 + 2.2, -.6, h[2]), t, "grin" if g[2] else "", .92 * bk[2] * (1 + k[2]), arm=1 if g[2] else .1)
        put(B1, (A1, -1.2, 5.3 + .12 * math.sin(t * 6)), back(t, CUT[1] + .1, .3), .08 * math.sin(t * 8))
        for i, a in enumerate(T1): coins(K1[i], t, a - .1, (A1, -1.4, 5.0), (A1 + (-2.1, 0, 2.2)[i], -1.9, 2.0), .5, 1.9, .13, 1.0, True)
        return [shot(A1, 14.2, 2.85, 3.9, FULL, ("dots",) if not g[2] else ("burst", "A5DCFF", "7CC6F7"))]
    if t < CUT[3]:
        g = t > CUTF - .05; S2.put((A2 - 1.75, .5, 0), t, "shock" if g else "", .85, sq=bounce(t, CUTF, .1)); N2.put((A2 + 2.0, -.3, .25 * abs(math.sin(t * 8)) * g), t, "grin" if g else "", 1.05, arm=1 if g else .1)
        for i, c in enumerate(K2):                                   # 20枚のうち7枚（35%）がアプリへ
            a = CUT[2] + .04 * i; z = .17 + .29 * i; z += 5 * (1 - ease(t, a, .3)); u = ease(t, CUTF + .05 * (19 - i), .45) if i >= 13 else 0
            c.location = (A2 + .1 + 1.9 * u, -2.0 - .3 * u, z + 1.2 * math.sin(math.pi * u) + (.17 + .29 * (i - 13) - .17 - .29 * i) * u) if t > a else HIDE
        return [shot(A2, 14.4, 3.0 + shake(t, CUTF, .15), 4.0, FULL, ("dots", "FFD0DD", "FFA3BC") if not g else ("burst",))]
    if t < CUT[4]:
        g = t > UP - .05
        for i, (b, s, q) in enumerate(zip(B3, G3, (-1, 1))): b.put((A3 + q * 1.62, -.6, .5 + (.3 * abs(math.sin(t * 8)) if g and i else 0)), t, ("", "shock")[i] if g else "", 1.05, arm=.8 if g and i else .2, ph=i); s.put((A3 + q * 1.55, -1.5, 4.1 + (.5 * ease(t, UP - .05, .2) if i else 0)), (.95 if not i else .95 + .18 * ease(t, UP - .05, .2)) * back(t, (CUT[3] + .1, UP - .1)[i], .25) * (i == 0 or t > UP - .1), .05 * math.sin(t * 7 + i))
        return [shot(A3, 14.0, 2.75 + shake(t, UP, .15), 3.8, FULL, ("dots", "D5FAEF", "8FE0C8") if not g else ("burst",))]
    if t < CUT[5]:
        g = t > SV - .05; P4.go((A4 - 1.5, -1.2, 0), t, "shock", k=1.55, arm=.3, sq=.14 * g + bounce(t, SV, .12)); N4.put((A4 + 1.85, -.4, .25 * abs(math.sin(t * 8))), t, "grin", 1.2, arm=1)
        if g: G4.put((A4 - .85, -1.9, 4.6 + 5 * (1 - cl((t - SV + .05) / .12))), .9, .06 * math.sin(t * 9))
        coins(K4, t, TOO, (A4 - 1.3, -2.2, 1.6), (A4 + 1.7, -1.8, 2.2), 1.6, 1.3, .15, 1.1, True)
        return [shot(A4, 14.0, 2.75 + shake(t, SV, .18), 3.8, FULL, ("dots", "FFF0C4", "FFD88A") if not g else ("gloom",))]
    if t < CUT[6]:
        g = t > BOTH - .05; N5.put((A5, -1.1, .3 * abs(math.sin(t * 8)) * g), t, "grin", 1.14 + .1 * ease(t, BOTH - .05, .2), arm=1, sq=bounce(t, BOTH, .1)); S5.put((A5 - 2.3, .6, 0), t, "sad" if g else "", .68); P5.go((A5 + 2.35, -.4, 0), t, "shock" if g else "", k=1.15, arm=.2)
        for i, q in enumerate((-1, 1)): coins(K5[i], t, (S[5] + .2, BOTH - .35)[i] if t < BOTH - .35 else S[5] + .2, (A5 + q * 2.3, -1.8, 1.8), (A5 + q * .5, -2.0, 2.6), 1.9, 1.35, .13, 1.15, True)
        return [shot(A5, 14.0, 2.75 + shake(t, BOTH, .15), 3.8, FULL, ("dots", "FFF0C4", "FFD88A") if not g else ("burst",))]
    g = t > HUB - .05; N6.put((A6, .2, .5 + .25 * abs(math.sin(t * 7)) * g), t, "grin" if g else "", 1.2 * back(t, CUT[6], .3), arm=1 if g else .3); S6.put((A6 - 2.55, .9, .4), t, "", .6); R6.go((A6 + 2.5, .3, .4), t, "laugh" if g else "", k=1.0, arm=1 if g else .2)
    for i, p in enumerate(P6): u = ease(t, HUB - .3 + .1 * i, .4); p.go((A6 + (i - 1) * 1.75 + (i - 1) * 3.5 * (1 - u), -2.3 - .3 * (i == 1) - 1.2 * (1 - u), .45 * u + .3 * abs(math.sin(t * 8 + i)) * g), t, "laugh" if g else "", k=.95, arm=1, ph=i, turn=0)
    if g: [put(h, (A6 + (-2.5, 2.5, -1.8, 1.8, -2.9, 2.9)[i], -1.6, 2.8 + 3.0 * (((t - HUB) * .8 + i / 6) % 1)), 1.3 * math.sin(math.pi * (((t - HUB) * .8 + i / 6) % 1))) for i, h in enumerate(H6)]
    return [shot(A6, 14.2, 2.5 + shake(t, LAST, .12), 3.9, FULL, ("dots",) if not g else ("burst",))]
run(update)
