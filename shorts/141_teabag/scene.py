"""ティーバッグ：袋くんがカップへ落ちる → 商人が見本を送る → 葉っぱを出すつもり → 2コマで袋ごとドボン → シルクからガーゼへ → 似た道具は前から → 予想外の使い方がヒント → 冒頭へ"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../common"))
from comic_drain import *
TEA, HOT = "C8641E", "BFE9FF"
floor(0, "FFE3A6"); C0 = Cup("FFFFFF", "E0483C", HOT); CT = Cup("FFFFFF", "E0483C", TEA); B0 = TeaBag(cord=6); P0 = Shock(3); S0 = Splash(18); S0T = Splash(18, "D9782E")
A1 = 200; floor(A1, "E4F0FF"); P1 = Shock(0); tophat(P1); box((3.0, 1.2, 1.5), (A1 - 1.6, -.6, .75), M("B5713A"), None, .06); N1 = Sign("お茶", .8, 2.2, 1.1, "3E9B57", "FFFFFF"); B1 = [TeaBag(cord=0) for _ in range(5)]
A2 = 400; floor(A2, "D9F5EC"); T2 = Teapot(); B2 = TeaBag(cord=0); L2 = leaves(14); P2 = Shock(0); tophat(P2); O2 = mark(True)
A3 = 600; floor(A3, "FFE3B0"); P3 = Shock(2); B3 = TeaBag(cord=0)
A4 = 800; floor(A4, "DCEBFF"); B4 = TeaBag(cord=0); G4 = TeaBag(gauze=True, cord=0); P4 = Shock(0); tophat(P4); D4 = [drop(1.5) for _ in range(9)]; E4 = [heart(.26) for _ in range(6)]
A5 = 1000; floor(A5, "E5DDF2"); Q5 = [Shock(1), Shock(4)]; G5 = Paper("特許", "1901年", .95); P5 = Shock(0); tophat(P5); W5 = Sign("諸説あり", .95, 4.4, 1.5, "FFFFFF", "D8324A")
A6 = 1200; floor(A6, "FFF0C9"); P6 = Shock(0); tophat(P6); K6 = [Shock(3), Shock(2)]; C6 = Cup("FFFFFF", "3A86FF", TEA); G6 = TeaBag(gauze=True, cord=2.4); U6 = bulb(); R6 = [line([(1.1 * math.sin(a), 0, 1.1 * math.cos(a)), (1.5 * math.sin(a), 0, 1.5 * math.cos(a))], .06, M("FF9A00")) for a in (-1.2, -.6, 0, .6, 1.2)]
ALL = [C0, CT, B0, P0, S0, S0T, P1, N1, B1, T2, B2, L2, P2, O2, P3, B3, B4, G4, P4, D4, E4, Q5, G5, P5, W5, P6, K6, C6, G6, U6, R6]
DON = .5; MISS = tm(0, 1); WHO = tm(1, 1); SEND = tm(1, 2); USE = tm(2, 1); BAG = tm(3, 1); DUNK = tm(3, 1.35); GAU = tm(4, 1); CHG = tm(4, 1.45); OLD = tm(5, 1); VAR = tm(5, 2); NOT = tm(6, 1); HINT = tm(6, 2); LOOP = END - .3
events(don=DON, miss=MISS, who=WHO, send=SEND, use=USE, bag=BAG, dunk=DUNK, gau=GAU, chg=CHG, old=OLD, var=VAR, **{"not": NOT}, hint=HINT, loop=LOOP)
def hook(t):
    d = cl(t / DON) ** 2; g = t > DON; cup = CT if g else C0; cup.put((0, -.9, 0), t, "shock" if g and t < DON + .9 else "", 1.65, arm=.2 + .8 * g, sq=bounce(t, DON, .12)); cup.steam(t, False); z = 3.05 * (1 - d) + 1.55 * d - .35 * bounce(t, DON, .5)
    B0.put((0, -.7, z), t, "shock" if t < MISS else "", 1.12, arm=1, rot=.1 * math.sin(t * 9) * (1 - .6 * g), bob=0)
    (S0T if g else S0).go(t, DON, (0, -1.2, 2.6), 7.2, 4.2, 0, 1.7)
    for q, o in ((1, P0),): o.go((2.0, 1.5, 1.7 + .2 * abs(math.sin(t * 8)) * g), t, "laugh" if t > MISS else "", k=1.35, arm=1)
    return [shot(0, 14.2 - .4 * ease(t, MISS, 1.5), 3.0 + shake(t, DON, .25), 4.4, FULL, ("burst",))]
def update(t):
    wipe(*ALL)
    if t < CUT[1] or t >= LOOP: return hook(t if t < CUT[1] else 0)
    if t < CUT[2]:
        g = t > SEND - .05; P1.go((A1 + 1.3, -1.2, .2 * abs(math.sin(t * 8)) * g), t, "laugh" if g else "", k=1.45, arm=1 if g else .2); N1.put((A1 - 1.6, -.4, 4.4), back(t, CUT[1] + .05, .25), .03 * math.sin(t * 5))
        for i, b in enumerate(B1):
            if i < 3 and t < SEND + .3 * i: b.put((A1 - 2.55 + .95 * i, -.7, 1.45), t, "", .48 * back(t, CUT[1] + .35 + .12 * i, .25), ph=i)
            elif g:
                u = (t - SEND - .3 * i) * .75; x0 = -2.55 + .95 * (i % 3)
                if 0 < u < 1.3: b.put((A1 + x0 + (-.3 + .25 * i) * u, -1.2 - 4.5 * u, 1.5 + 4.6 * u - 3.4 * u * u), t, "", .5 + .25 * u, arm=1, rot=.4 * math.sin(t * 7 + i))
        return [shot(A1, 14.2, 2.8 + shake(t, SEND, .1), 3.9, FULL, ("dots",) if not g else ("speed",))]
    if t < CUT[3]:
        g = t > USE - .1; T2.put((A2 - .8, -1.0, 0), t, "", 1.15); u = ease(t, CUT[2] + .15, .5); B2.put((A2 + .05 + .5 * (1 - u), -1.2, 5.9 + .1 * math.sin(t * 8)), t, "", .8, arm=.6, rot=2.5 * u, bob=0)
        for i, o in enumerate(L2):
            v = (t - CUT[2] - .6) * 1.5 - i * .11
            if v > 0: v %= 1.3; o.location = (A2 - .8 + .35 * math.sin(i * 2.1), -1.6, 4.25 - 1.5 * v) if v < 1 else HIDE; o.rotation_euler = (v * 5, i + v * 4, i); o.scale = (.75,) * 3
        P2.go((A2 + 2.25, -1.9, 0), t, "", k=1.15, arm=.9 if g else .2)
        if g: O2.put((A2 + 2.3, -1.2, 4.6), .8 * back(t, USE - .1, .25), .06 * math.sin(t * 6))
        return [shot(A2, 14.2, 2.9, 4.0, FULL, ("dots", "D5FAEF", "8FE0C8"))]
    if t < CUT[4]:
        e = ease(t, BAG - .12, .25); a, b = split(e, 760, -55); k = t > BAG - .1; P3.go((A3 - .7, -1.2, 0), t, "", k=1.75, arm=.2, hands=[(-.62, -.1, .75), (.75, -.45, 1.35 + .1 * math.sin(t * 9))])
        B3.put((A3 + 1.2, -2.1, 1.75 + .1 * math.sin(t * 9)), t, "sad" if t < BAG - .3 else "shock", .85, arm=.4, rot=.1 * math.sin(t * 9), bob=0)
        ps = [shot(A3, 14.0 - 2.0 * e, 2.7, 3.8, a, ("dots", "FFE3B0", "F0A95A"))]
        if e > .02: q = t - DUNK + DON; ps.append(low(max(0, q), b))
        return ps
    if t < CUT[5]:
        g = t > CHG; P4.go((A4 + 2.15, -.4, .25 * abs(math.sin(t * 9)) * g), t, "laugh" if g else "hold", k=1.2, arm=1 if g else .2); s = back(t, CHG, .25) if g else 1
        if g: G4.put((A4 - .9, -1.3, 0), t, "", 1.55 * (.6 + .4 * s), arm=1, sq=bounce(t, CHG, .15))
        else: B4.put((A4 - .9, -1.3, 0), t, "sad", 1.55, arm=.1, rot=.05 * math.sin(t * 30) * (t > GAU))
        for i, d in enumerate(D4):                                  # シルクでははじかれ、ガーゼでは通り抜ける
            u = (t * 1.1 + i * .37) % 1; x = A4 - .9 + (-1.25, -.85, 0, .85, 1.25)[i % 5]
            if g: d.location = (x, -2.3, 6.4 - 6.4 * u) if i % 5 != 2 else HIDE
            else: d.location = (x, -1.6, 7.2 - 2.9 * u / .5) if u < .5 else (x + (i % 5 - 2) * 1.1 * (u - .5) * 2, -2.0, 4.3 + 2.2 * (u - .5) - 7 * (u - .5) ** 2)
        if g:
            for i, h in enumerate(E4): u = ((t - CHG) * .9 + i / 6) % 1; put(h, (A4 + (-2.9, 1.0, -2.4, 1.2, -2.8, 2.9)[i], -1.8, 2.3 + 3.2 * u), 1.2 * math.sin(math.pi * u))
        return [shot(A4, 14.2, 2.8 + shake(t, CHG, .2), 3.9, FULL, ("dots",) if not g else ("burst",))]
    if t < CUT[6]:
        o, v = t > OLD - .1, t > VAR - .05; P5.go((A5 + (0 if not o else 2.3), -1.9 if not o else -2.1, 0), t, "shock" if o else "flat", k=1.35 if not o else .95, arm=.2 + .8 * o)
        if o:
            G5.put((A5, .2, 3.2), 1.15 * back(t, OLD - .1, .25), .03 * math.sin(t * 4)); [p.go((A5 + (-2.3, .1)[i] , -1.2 - .2 * i, 0), t, "", k=1.05, arm=.4, ph=i) for i, p in enumerate(Q5)]
        if v: W5.put((A5, -2.9, 3.7), 1.1 * back(t, VAR - .05, .22), -.08 + .03 * math.sin(t * 6))
        return [shot(A5, 14.2, 2.9 + shake(t, VAR, .15), 3.9, FULL, ("dots", "EDE3FF", "C3AEEA"))]
    n, h = t > NOT - .05, t > HINT - .05; C6.put((A6 - .7, -1.3, 0), t, "", 1.3); C6.steam(t, False); G6.put((A6 - .7, -1.15, 1.35 + .35 * math.sin(t * 5)), t, "", .85, arm=1, bob=0)
    K6[0].go((A6 - 2.3, -2.6, .15 * abs(math.sin(t * 8))), t, "laugh", k=.95, arm=1); P6.go((A6 + 1.95, -1.9, .35 * abs(math.sin(t * 9)) * h), t, "shock" if n and not h else "laugh" if h else "flat", k=1.35, arm=1 if h else .2)
    if h:
        put(U6, (A6 + 1.3, -2.0, 5.2), 1.35 * back(t, HINT - .05, .25), .1 * math.sin(t * 6))
    return [shot(A6, 14.2, 2.9 + shake(t, HINT, .15), 3.9, FULL, ("dots", "FFF0C4", "FFD88A") if not h else ("burst",))]
def low(t, poly):
    d = cl(t / DON) ** 2; g = t > DON; cup = CT if g else C0; cup.put((0, -.9, 0), t, "shock" if g else "", 1.5, arm=.2 + .8 * g, sq=bounce(t, DON, .12)); cup.steam(t, False); B0.put((0, -.7, 5.6 * (1 - d) + 1.35 * d), t, "shock", 1.1, arm=1, bob=0); (S0T if g else S0).go(t, DON, (0, -1.2, 2.4), 6.2, 4.0, .8, 1.6)
    return shot(0, 14.0, 1.75 + shake(t, DON, .3), 4.2, poly, ("speed",))
run(update)
