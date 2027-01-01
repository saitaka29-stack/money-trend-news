"""月旅行の予約：行き先は月、大行列 → 受付の航空会社 → 月に立つ、2000年への期待 → 0円の会員カード → 話題と経営難 → 破産、飛ばない → 話題と儲けは別物"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../common"))
from comic_story import *
STAR = joined([ball(.15, (0, 0, 0), M("FFF3B8"), seg=8)])
def sky(x, n=26, y=6):
    r = random.Random(x + 1)
    for _ in range(n): o = inst(STAR); at3(o, (x + r.uniform(-5, 5), y, r.uniform(0, 11)), r.uniform(.7, 1.7))
N1, N2 = "3C4A9E", "27306E"
# 0
floor(0, "8E9AD0"); sky(0); M0 = Moon(); C0 = Crowd(26); BD0 = Sign("行き先  月", .8, 4.9, 1.2, "1E2140", "FFD23F", "FFFFFF")
# 1
A1 = 200; floor(A1, "FFE3B5"); S1 = Shop("FFFFFF", "3A86FF", "航空会社", "3A86FF", "FFFFFF", .72); P1 = Shock(2, True); C1 = Crowd(8); PL1, PF1 = plane()
# 2
A2 = 400; sky(A2); gm = ball(5, (A2, 1.5, -3.3), M("FFE58A"), seg=64); [ball(r, (A2 + x, -2.2, z), M("F2C250"), None, (1, .5, .5), 20) for r, x, z in ((.5, -1.9, .6), (.35, 1.7, .9), (.3, .2, .1))]; AS2 = Astro(); FG2 = empty(); cyl(.05, 2.4, (0, 0, 1.2), M("DDE4F0"), FG2, 0); box((1.3, .08, .8), (.68, 0, 2.0), M("FF5A5F"), FG2, .02)
B2 = 460; sky(B2); M2 = Moon(); PL2, PF2 = plane()
# 3
A3 = 600; floor(A3, "D3F0E2"); CD3 = empty(); box((5.0, .18, 3.1), (0, 0, 0), M("2F55C8"), CD3, .16); box((4.7, .22, 2.8), (0, 0, 0), M("F7FAFF"), CD3, .12); box((4.7, .25, .75), (0, 0, 1.02), M("3A86FF"), CD3, .08); text("月旅行 会員カード", .46, (0, -.16, 1.02), M("FFFFFF"), CD3); text("No. 012345", .62, (.45, -.15, -.85), M("1A1420"), CD3); cm = ball(.62, (-1.5, -.1, .05), M("FFD95A"), CD3, (1, .3, 1), 32); SFace(CD3, -1.5, -.3, .05, .9); [box((1.9, .25, .12), (.95, 0, .25 - .32 * i), M("B9C6DA"), CD3, 0) for i in range(2)]; P3 = [Shock(0), Shock(5)]; Z3 = Flip("予約料", "0円!!", 1.0, 3.6, 1.5, "FFFFFF", "FF3B3B", "1A1420", "FFFFFF")
# 4
A4 = 800; floor(A4, "FFE9A8"); GL4 = Globe(1.7); C4 = Crowd(14); B4 = 860; floor(B4, "9AA3CC"); PL4, PF4 = plane("8C93AE"); SF4 = [drop(1.8) for _ in range(2)]; BL4 = [bill() for _ in range(4)]
# 5
A5 = 1000; floor(A5, "59629C"); sky(A5); M5 = Moon(); PL5, PF5 = plane("8C93AE"); SG5 = Sign("破産", 1.0, 2.6, 1.35, "FFFFFF", "D8324A")
# 6
A6 = 1200; floor(A6, "FFD9E2"); BA6 = Balloon(); CO6 = Coiny(); P6 = Shock(1)
def off(): gone(M0, BD0, S1, P1, PL1, AS2, FG2, M2, PL2, CD3, P3, Z3, GL4, PL4, SF4, BL4, M5, PL5, SG5, BA6, CO6, P6); C0.put([], 0); C1.put([], 0); C4.put([], 0)
DROP = .22; BOOK = tm(0, 1); MAN = tm(0, 2); AIR = tm(1, 1); LAND = tm(2, .5); Y2K = tm(2, 1); FREE = tm(3, .35); CARD = tm(3, 1.3); TALK = tm(4, .4); HARD = tm(4, 1); BANK = tm(5, .6); NEVER = tm(5, 2); BIG = tm(6, .2); SMALL = tm(6, .62); DIFF = tm(6, 1); LOOP = END - .25
events(drop=DROP, book=BOOK, man=MAN, air=AIR, land=LAND, y2k=Y2K, free=FREE, card=CARD, talk=TALK, hard=HARD, bank=BANK, never=NEVER, big=BIG, small=SMALL, diff=DIFF, loop=LOOP)
night = ("dots", N1, N2)
def hook(t):
    m = t > MAN - .05; M0.put((0, 2.8, 5.3 + .1 * math.sin(t * 3)), t, "shock" if m else "", 1.0 + .22 * (back(t, MAN - .05, .3) if m else 0)); BD0.put((0, -.6, 2.05 + .25 * abs(math.sin(t * 9)) * (t < DROP * 2)), 1.05, .03 * math.sin(t * 7))
    n = int(8 + 18 * ease(t, .3, 1.8)); C0.put([(-2.9 + 1.0 * (i % 7) + .35 * (i // 7 % 2), -1.6 - 1.05 * (i // 7)) for i in range(n)], t, 1.0, .4 if m else .18, 9)
    return [shot(0, 14.0 - .9 * ease(t, BOOK, 1.5), 3.3 + shake(t, DROP, .14) + shake(t, MAN, .2), 4.6, FULL, night, m=(0, 0, 6))]
def update(t):
    off()
    if t < CUT[1] or t >= LOOP: return hook(t if t < CUT[1] else 0)
    if t < CUT[2]:
        a = t > AIR - .05; S1.put((A1 - .4, .8, 0), t, "", 1.25, sq=.05 * abs(math.sin(t * 8))); P1.go((A1 + 1.9, -1.8, 0), t, "", arm=1, k=1.2)
        C1.put([(A1 - 2.7 + 1.1 * (i % 4), -2.6 - .9 * (i // 4)) for i in range(8)], t, .85, .3)
        if a: u = (t - AIR) / 1.7; at3(PL1, (A1 + 4.5 - 8 * u, 1.5, 6.5 + .3 * math.sin(t * 3)), .62, .12, -.6); PF1.set(t)
        return [shot(A1, 14.4, 3.2 + shake(t, AIR, .1), 4.0, FULL, ("dots",) if not a else ("burst", "BFE9FF", "86CDF8"), s=(A1 - .4, 0, 5.4))]
    if t < CUT[3]:
        e = ease(t, Y2K - .1, .22); u, d = split(e, 930); q = bounce(t, LAND, .3); h = 2.6 * (1 - cl((t - CUT[2]) / (LAND - CUT[2]))) ** 1.5
        AS2.put((A2 - .5, -1.0 - .0, 1.62 + h), t, "", 1.25, arm=1, sq=q); at3(FG2, (A2 + 1.0, -.6, 1.4) if t > LAND else HIDE, 1.1, .06 * math.sin(t * 5))
        r = [shot(A2, 14.0, 3.3 - .2 * e + shake(t, LAND, .12), 3.9, u, night, a=(A2, -1, 5))]
        if e > .02: v = ease(t, Y2K, 2.2); M2.put((B2 + 1.7, 2, 3.0), t, "", .62); at3(PL2, (B2 - 2.3 + 2.0 * v, -1, .9 + 1.2 * v), .55 - .12 * v, -.25, .75); PF2.set(t); r.append(shot(B2, 13.4, 1.7, 2.4, d, night, p=(B2 - 1, -1, 3)))
        return r
    if t < CUT[4]:
        c = t > tm(3, 1) - .08; k = back(t, tm(3, 1) - .08, .35) if c else 0
        if not c: Z3.put((A3, -.5, 4.3), ease(t, FREE - .1, .28), 1.35, .04 * math.sin(t * 7))
        else: at3(CD3, (A3, -.6, 4.1 + .1 * math.sin(t * 5)), 1.18 * k, .05 * math.sin(t * 4), 2 * math.pi * (1 - ease(t, tm(3, 1) - .08, .5)))
        for i, p in enumerate(P3): p.go((A3 + (-1, 1)[i] * 1.6, -2.2, .45 * abs(math.sin(t * 8 + i)) * (t > FREE)), t, "laugh" if c else "shock" if t > FREE else "", arm=1, k=.95)
        return [shot(A3, 13.6, 3.1 + shake(t, FREE, .14) + shake(t, CARD, .08), 3.7, FULL, ("dots", "D0F5E6", "8FE0C0") if t < FREE else ("burst",), c=(A3, -1, 5))]
    if t < CUT[5]:
        e = ease(t, HARD - .1, .22); u, d = split(e, 900); g = t > TALK; GL4.put((A4, .6, 4.0), t, "shock" if g else "", 1.15 + .12 * abs(math.sin(t * 8)) * g, .1 * math.sin(t * 5)); C4.put([(A4 - 3.0 + 1.0 * (i % 7), -1.8 - 1.0 * (i // 7)) for i in range(14)], t, .9, .55, 9)
        r = [shot(A4, 14.0, 3.2 + .2 * e + shake(t, TALK, .1), 4.2, u, ("burst",), g=(A4, 0, 6))]
        if e > .02:
            at3(PL4, (B4, .6, 1.35 + .05 * math.sin(t * 20)), .85, .1 * math.sin(t * 4)); PF4.set(t, True); [at3(x, (B4 + (-1, 1)[i] * (1.0 + .5 * ((t * 1.3 + i * .5) % 1)), -2.4, 2.1 - 1.4 * ((t * 1.3 + i * .5) % 1)), 1.8) for i, x in enumerate(SF4)]
            for i, b in enumerate(BL4): v = (t * .7 + i * .25) % 1; at3(b, (B4 - 2.4 + 1.6 * i, -1 + .2 * i, 1.6 + 3.5 * v), .8, t * 3 + i)
            r.append(shot(B4, 13.6, 1.2, 2.9, d, ("gloom",), p=(B4, -2, 3)))
        return r
    if t < CUT[6]:
        b = t > BANK - .05; n = t > NEVER - .05; z = back(t, NEVER - .05, .35) if n else 0; M5.put((A5, 2.6, 6.0 - .5 * z), t, "sad", .9 + .25 * z, cry=n); q = ease(t, BANK - .1, .25)
        at3(PL5, (A5, -.2, 1.35 - .25 * q), .92, .28 * q + .03 * math.sin(t * 25) * b); PF5.set(t, True); SG5.put((A5 + 1.75, -3.3, 1.55), .78 * back(t, BANK - .05, .3) if b else .001, -.1)
        return [shot(A5, 14.2, 3.3 + shake(t, BANK, .2) + shake(t, NEVER, .1), 3.8, FULL, ("dots", "4A5290", "333A70"), m=(A5, 1, 6.5))]
    s = ease(t, BIG - .1, .6); dd = t > DIFF - .05; BA6.put((A6 - .85, .4, 4.6 + .15 * math.sin(t * 3)), t, "" if not dd else "shock", .5 + .75 * s, .06 * math.sin(t * 4)); CO6.put((A6 + 1.75, -2.2, 0), t, "sad", .8 if t > SMALL - .1 else .001); P6.go((A6 - 1.6, -2.4, 0), t, "shock" if dd else "", arm=.8 * dd, k=.95)
    return [shot(A6, 13.8, 3.1 + shake(t, DIFF, .18), 3.7, FULL, ("dots", "FFE0EA", "FFB3C9") if not dd else ("burst",), b=(A6 - .85, 0, 6.6), c=(A6 + 1.75, -2.4, 2.1))]
run(update)
