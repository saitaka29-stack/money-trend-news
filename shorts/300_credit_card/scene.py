"""クレジットカード：硬貨が逃げる → 1000円が973円に → 覆面の手数料 → 立てかえと手数料 → 現金がない客 → 客が増える → 無料の看板の裏 → 冒頭へ"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../common"))
from comic_pay import *
SH = J("お店", "SHOP"); F_ = J("手数料", "FEE"); sz = J(.8, .7)
floor(0, "FFF0C9"); C0 = Card(); S0 = Shop("FFE9C7", "FF7A1A", SH, "FFD23F", "C2261C", sz); Y0 = [Yen() for _ in range(3)]; K0 = [coin(1.0) for _ in range(7)]
A1 = 200; floor(A1, "E4F0FF"); S1 = Shop("FFE9C7", "FF7A1A", SH, "FFD23F", "C2261C", sz); G1 = Flip(J("1000円", "¥1,000"), J("973円", "¥973"), .85, 3.3, 1.35, "D6F5DE", "FFD9D6", "1A1420", "D8324A"); Y1 = [Yen() for _ in range(3)]
A2 = 400; floor(A2, "8F96C8"); E2 = Fee(F_); S2 = Shop("FFE9C7", "FF7A1A", SH, "FFD23F", "C2261C", sz); K2 = [coin(1.0) for _ in range(6)]
A3 = 600; floor(A3, "D9F5EC"); W3 = Company("7CC6F7", "3A6FD8", "3A6FD8"); C3 = Card(); S3 = Shop("FFE9C7", "FF7A1A", SH, "FFD23F", "C2261C", sz); B3 = [bill(None, 1.3) for _ in range(4)]; K3 = [coin(1.1) for _ in range(5)]
A4 = 800; floor(A4, "FFE3A6"); S4 = Shop("FFE9C7", "FF7A1A", SH, "FFD23F", "C2261C", sz); P4 = Shock(2); C4 = Card(); G4 = parcel(1.25); H4 = [heart(.34) for _ in range(6)]
A5 = 1000; floor(A5, "FFE9F0"); S5 = Shop("FFE9C7", "FF7A1A", SH, "FFD23F", "C2261C", sz); P5 = [Shock(i) for i in (0, 1, 2, 3, 5, 4)]; G5 = Flip(F_, J("集客の費用", "MARKETING"), J(.62, .56), 3.7, 1.15, "FFFFFF", "FFD23F", "D8324A", "1A1420")
A6 = 1200; floor(A6, "FFF0C9"); P6 = Shock(5); G6 = Sign(J("無料!", "FREE!"), 1.25, 4.6, 2.5, "FFD23F", "D8324A"); S6 = Shop("FFE9C7", "FF7A1A", SH, "FFFFFF", "C2261C", sz); K6 = [coin(1.0) for _ in range(8)]
ALL = [C0, S0, Y0, K0, S1, G1, Y1, E2, S2, K2, W3, C3, S3, B3, K3, S4, P4, C4, G4, H4, S5, P5, G5, P6, G6, S6, K6]
RUN = tm(0, 1); GONE = tm(1, 1.3, 1.2); ZAP = tm(1, 2, 1.55); FEE = tm(2, 1); PAY = tm(2, 2, 1.45); ADV = tm(3, 1, .55); TAKE = tm(3, 2, 1); NOC = tm(4, 1, 1.1); BUY = tm(4, 2, 1.6); MORE = tm(5, 0); AD = tm(5, 2, 1.3); WHO = tm(6, 2, 1); LOOP = END - .3
events(run=RUN, gone=GONE, zap=ZAP, fee=FEE, pay=PAY, adv=ADV, take=TAKE, noc=NOC, buy=BUY, ad=AD, who=WHO, loop=LOOP)
def hook(t):
    g = t > .55; C0.put((-1.42, -.6, 1.85 + .12 * math.sin(t * 6)), t, "grin", 1.0, arm=1, rot=.05 * math.sin(t * 8)); S0.put((1.45, .3, 0), t, "shock" if g else "", .88, sq=bounce(t, .55, .1))
    for i, y in enumerate(Y0):
        u = t * .62 + i * .36; u %= 1.15; x = .9 - 4.4 * u; y.put((x, -2.6 - .2 * i, .45 * abs(math.sin(t * 9 + i * 2)) - .2), t, "", .72, arm=1, run=1, rot=-.15, ph=i)
    coins(K0, t + .5, 0, (-1.0, -1.4, 3.6), (1.5, -1.2, 3.6), 1.6, 1.2, .16, .9, True)
    return [shot(0, 14.0 - .6 * ease(t, 0, 2.5), 2.75 + shake(t, .55, .12), 3.9, FULL, ("burst",))]
def update(t):
    gone(*ALL)
    if t < CUT[1] or t >= LOOP: return hook(t if t < CUT[1] else 0)
    if t < CUT[2]:
        f = ease(t, ZAP - .25, .35); g = t > GONE; S1.put((A1 + 1.2, .6, 0), t, "shock" if t > ZAP else "", .98, sq=bounce(t, ZAP, .1))
        G1.put((A1 - 1.3 + .8 * ease(t, CUT[1], 1.4), -1.7, 5.05 + .12 * math.sin(t * 6)), f, back(t, CUT[1] + .05, .3) * 1.02, .05 * math.sin(t * 7))
        for i, y in enumerate(Y1):
            a = GONE + .22 * i; u = t - a
            if u > 0: y.put((A1 - .2 - 3.0 * u, -2.6, .2 + 1.0 * abs(math.sin(u * 8))), t, "", .95, arm=1, run=1, rot=-.15, ph=i)
        return [shot(A1, 14.0, 2.75 + shake(t, ZAP, .12), 3.8, FULL, ("dots",) if not g else ("speed",))]
    if t < CUT[3]:
        g = t > FEE - .05; p = ease(t, PAY - .1, .3); x = A2 - 1.55 * p; E2.put((x, -1.4, -3.6 * (1 - min(1, back(t, CUT[2] + .05, .35)))), t, "grin", 1.45 - .3 * p + bounce(t, FEE, .1), arm=1 if g else .1, rot=.06 * math.sin(t * 8), sq=bounce(t, FEE, .12))
        if p > 0: S2.put((A2 + 1.55 + 4 * (1 - p), .2, 0), t, "sad", .88); coins(K2, t, PAY + .25, (A2 + 1.2, -1.6, 1.6), (A2 - 1.4, -2.0, 1.9), 1.5, 1.3, .15, 1.0, True)
        return [shot(A2, 13.6, 2.6 + shake(t, FEE, .2), 3.7, FULL, ("gloom",) if not g else ("burst", "C9B3FF", "A98BF0"))]
    if t < CUT[4]:
        a, k = t > ADV - .05, t > TAKE - .05; W3.put((A3 - 1.95, -.6, 0), t, "grin" if k else "", 1.1, arm=.9 if a else .2); C3.put((A3 - 1.95, -.5, 3.7 + .08 * math.sin(t * 6)), t, "", .55, arm=1); S3.put((A3 + 1.55, .2, 0), t, "", .88)
        for i, b in enumerate(B3):
            u = (t - ADV - .13 * i) * 1.5
            if u > 0: u = min(1, u); put(b, (A3 - 1.5 + 3.75 * u, -1.9 - .05 * i, 1.7 + 2.0 * math.sin(math.pi * u) - (.9 - .28 * i) * u), 1, .3 * math.sin(math.pi * u))
        if k: coins(K3, t, TAKE, (A3 + 1.3, -2.1, 1.8), (A3 - 1.8, -1.9, 2.2), 1.9, 1.3, .14, 1.0, True)
        return [shot(A3, 14.0, 2.75 + shake(t, ADV, .1), 3.8, FULL, ("dots", "D5FAEF", "8FE0C8") if not k else ("burst", "A5F0E0", "5AD6C0"))]
    if t < CUT[5]:
        g = t > BUY - .05; n = t > NOC; S4.put((A4 + 1.5, .4, 0), t, "", .84, sq=bounce(t, BUY, .1)); P4.go((A4 - 1.6, -1.3, .3 * abs(math.sin(t * 8)) * g), t, "laugh" if g else "shock" if n else "", k=1.45, arm=1 if g else .1)
        if n: q = back(t, BUY - .3, .25) if t > BUY - .3 else 0; C4.put((A4 + .1, -2.4, 2.9 + .1 * math.sin(t * 7)), t, "grin", .72 * max(.001, q), arm=1)
        if g: u = min(1, (t - BUY) * 2.2); put(G4, (A4 + 1.3 - 2.9 * u, -2.5, 1.6 + 1.4 * math.sin(math.pi * u) - .7 * u), 1.0, .5 * math.sin(math.pi * u)); [put(h, (A4 - 1.6 + (i % 3 - 1) * 1.1, -1.5, 3.2 + 2.4 * (((t - BUY) * .8 + i / 6) % 1)), 1.2 * math.sin(math.pi * (((t - BUY) * .8 + i / 6) % 1))) for i, h in enumerate(H4)]
        return [shot(A4, 14.0, 2.75 + shake(t, BUY, .1), 3.8, FULL, ("dots", "FFF0C4", "FFD88A") if not n else ("gloom",) if not g else ("burst",))]
    if t < CUT[6]:
        g = t > AD - .05; S5.put((A5, .9, 0), t, "", 1.05, sq=.05 * abs(math.sin(t * 9))); G5.put((A5, -1.3, 5.65), ease(t, AD - .2, .3), .95 * back(t, CUT[5] + .1, .25), .05 * math.sin(t * 7))
        for i, p in enumerate(P5):
            s_ = (-1, 1)[i % 2]; u = ease(t, CUT[5] + .18 * i, .6); p.go((A5 + s_ * (1.0 + .95 * (i // 2) + 4 * (1 - u)), -1.2 - .55 * (i // 2), .3 * abs(math.sin(t * 9 + i * 1.3))), t, "laugh" if g else "", k=.95, arm=1, ph=i)
        return [shot(A5, 14.2, 2.85 + shake(t, AD, .12), 3.9, FULL, ("dots", "FFD0DD", "FFA3BC") if not g else ("burst",))]
    g = t > WHO - .05; u = ease(t, WHO - .15, .35); S6.put((A6, .2, 0), t, "sad", 1.12, sq=bounce(t, WHO, .08)); G6.put((A6 + .3 + 5.5 * u, -2.5, 2.2 + 2.2 * u), 1.0, .9 * u + .03 * math.sin(t * 8) * (1 - u)); P6.go((A6 - 2.1, -3.4, .35 * abs(math.sin(t * 8)) * (not g)), t, "shock" if g else "laugh", k=.95, arm=1)
    if g: coins(K6, t, WHO + .1, (A6 + .2, -1.6, 2.0), (A6 + 2.8, -2.0, 5.2), 1.0, 1.1, .14, 1.1, True)
    return [shot(A6, 14.0, 2.75 + shake(t, WHO, .15), 3.8, FULL, ("burst",) if not g else ("burst", "A5DCFF", "7CC6F7"))]
run(update)
