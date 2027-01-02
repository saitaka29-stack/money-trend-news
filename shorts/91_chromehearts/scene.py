"""クロムハーツ：巨大な値札が直撃 → ネット販売と広告 → 職人が断る → 自社工場 → 自分たちで管理 → 欲しい気持ち → NO! → 冒頭へ。ロゴや実際のデザインは出さない"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../common"))
from comic_food import *
def apron(p): box((.72, .1, .8), (0, -.43, .55), M("6B4226"), p.b, .05); box((.5, .12, .07), (0, -.44, .98), M("3A2318"), p.b, .01); return p
def stand(x, h=1.0, c="8E3B52", y=0): e = empty((x, y, 0)); cyl(1.35, h, (0, 0, h / 2), M(c), e, .06); cyl(1.45, .14, (0, 0, h), M("FFD23F"), e, .03); return e
def S_(ja, en, size, w, h, c="FFFFFF", tc="1A1420", k=.8): return Sign(ja if JA else en, size if JA else size * k, w, h, c, tc)
# 0
floor(0, "E9DDF7"); stand(0, .9); R0 = Ring(); T0 = S_("¥¥¥", "$$$", 1.25, 3.9, 1.7, "FFD23F", "D8324A", 1.1)
# 1
A1 = 200; floor(A1, "DCEBF5"); PH = Phone("DFF4FF"); G1 = [Bag("3A86FF", "1F4E9E", False), Bag("FF9A2E", "B5651D", False)]; B1 = 260; floor(B1, "FFF0C9"); H1 = [S_("広告", "AD", .62, 1.75, 1.05, c, "FFFFFF", 1.1) for c in ("E0483C", "3A86FF", "2EA86B", "8338EC", "FF7A00", "D8327F", "1F9E9E")]
# 2
A2 = 400; floor(A2, "F0E4D2"); P2 = apron(Emo(0)); R2 = Ring(); E2 = [Shock(1), Shock(5)]; G2 = [S_("ネット\n通販", "ONLINE\nSALES", .5, 2.0, 1.5, "3A86FF", "FFFFFF", .86), S_("大きな\n広告", "BIG\nADS", .5, 2.0, 1.5, "FF7A00", "FFFFFF", 1)]
# 3
A3 = 600; floor(A3, "F4D9B8"); H3 = House("自社工場" if JA else "OUR FACTORY", "E6D3C0", "6B4226", .62 if JA else .45); P3 = apron(Emo(0)); R3 = Ring(); AN = empty((A3 + 1.35, -2.0, 0)); box((1.3, .9, .5), (0, 0, .25), M("4A4660"), AN, .08); box((.8, .6, .4), (0, 0, .65), M("4A4660"), AN, .05); box((1.9, 1.0, .35), (0, 0, 1.0), M("6B7890"), AN, .08); HM = hammer(1.5); SP = [empty() for _ in range(6)]; [prism([(0, .3), (.07, .07), (.3, 0), (.07, -.07), (0, -.3), (-.07, -.07), (-.3, 0), (-.07, .07)], .08, (0, 0, 0), M("FFF27A"), e, 0) for e in SP]
# 4
A4 = 800; floor(A4, "D9F5EC"); P4 = Shock(2); R4 = [Ring() for _ in range(3)]; DM = [Bag("FF7BAC", "B53A6B", False)]
# 5
A5 = 1000; floor(A5, "FFE3EA"); stand(A5, 2.6, "C23B6B", .6); R5 = Ring(); C5 = Crowd(13); L5 = [heart(.5) for _ in range(9)]
# 6
A6 = 1200; floor(A6, "FFF0C9"); P6 = apron(Emo(0)); R6 = Ring(); N6 = S_("断る!", "NO!", 1.3, 4.4, 2.0, "E0262F", "FFFFFF", 1.35); CR = empty(); crown(CR, (0, 0, 0), 2.0); J6 = [S_("通販", "SALE", .5, 1.5, .9, "3A86FF", "FFFFFF", .8), S_("広告", "AD", .5, 1.5, .9, "FF7A00", "FFFFFF", 1)]
ALL = [R0, T0, PH, G1, H1, P2, R2, E2, G2, H3, P3, R3, AN, HM, SP, P4, R4, DM, R5, L5, P6, R6, N6, CR, J6]
SLAM = .28; SIL = tm(0, 2, 1); ADS = tm(1, 2, 1); K1 = tm(2, 1.45, .75); K2 = tm(2, 2.45, 1.75); FAC = tm(3, 1, .55); CTRL = tm(4, 1.1, .55); WANT = tm(5, 1, 1); NO = tm(6, 1, 1.45); LOOP = END - .3
events(slam=SLAM, sil=SIL, ads=ADS, k1=K1, k2=K2, fac=FAC, ctrl=CTRL, want=WANT, no=NO, loop=LOOP)
def hook(t):
    f = cl(t / SLAM) ** 2; hit = t > SLAM; up = back(t, SIL - .05, .3) if t > SIL - .05 else 0; sq = (.3 * (1 - up) + bounce(t, SLAM, .25)) if hit else 0
    R0.put((0, -.2, .97), t, "shock" if t < SIL - .05 else "grin", 1.0, arm=1 if up or not hit else .5, sq=max(0, sq)); top = .97 + 2.72 * (1 - max(0, sq)) + .98
    T0.put((.25 * up, -.5, top + 5 * (1 - f) + .12 * up), 1, -.05 + .05 * math.sin(t * 8) + .1 * up)
    return [shot(0, 14.4 - .7 * ease(t, 0, CUT[1]), 2.75 + shake(t, SLAM, .3) + shake(t, SIL, .12), 3.9, FULL, ("burst",) if t < SIL - .05 else ("burst", "C9B8FF", "A48BF0"), r=(0, -.5, 3.3))]
def update(t):
    gone(*ALL); C5.put([], t)
    if t < CUT[1] or t >= LOOP: return hook(t if t < CUT[1] else SLAM + .5)
    if t < CUT[2]:
        e = ease(t, ADS - .1, .22); u, d = split(e, 940); PH.put((A1 - .2, .3, 0), 1.0, -.06 + .03 * math.sin(t * 6)); v = (t - CUT[1]) * 1.1
        for i, g in enumerate(G1): w = cl(v - .75 * i); g.put((A1 + mix((-.2, 0, 0), (2.0, 0, 0), w)[0] - (3.7 * w if i else 0), -1.0 - .8 * w, 2.2 * (1 - w) + 1.2 * math.sin(math.pi * w)), t, "", .25 + .6 * w, arm=1, ph=i)
        r = [shot(A1, 14.6, 2.7 - .1 * e, 3.7, u, ("dots",))]
        if e > .02:
            for i, h in enumerate(H1): a = ADS + .07 * i; h.put((B1 + (-1.9, 0, 1.9, -2.3, -.75, .85, 2.4)[i], -.6 + .15 * i, (2.3, 2.5, 2.2, .7, .9, .75, .8)[i] - .4), 1.05 * back(t, a, .22) if t > a else .001, .09 * math.sin(t * 8 + i * 2))
            r.append(shot(B1, 14.0, .6, 2.6, d, ("burst", "FFE9A8", "FFC23D")))
        return r
    if t < CUT[3]:
        P2.go((A2, -1.0, 0), t, "angry" if t > K1 - .2 else "flat", k=1.25, arm=1 if min(abs(t - K1 - .15), abs(t - K2 - .15)) < .35 else 0); R2.put((A2 + .1, -2.6, 0), t, "", .5, arm=.3)
        for i, (p, g, a, q) in enumerate(zip(E2, G2, (K1, K2), (-1, 1))):
            w = ease(t, CUT[2] + .2 + .5 * i, .6); x = A2 + q * (5.2 - 3.05 * w)
            if t < a: p.go((x, -1.3, .12 * abs(math.sin(t * 12 + i))), t, "", k=.95, arm=1); g.put((x, -1.7, 3.35), .95, .05 * math.sin(t * 8 + i))
            else: o, r = fly(t, a, (x, -1.3, 0), (q * 4.2, -.5, 8), 11, 7 * q); p.go(o, t, "shock", k=.95, arm=1, rot=r); o, r = fly(t, a, (x, -1.7, 3.35), (q * 3.0, -1.5, 7), 11, -5 * q); g.put(o, .95, r)
        return [shot(A2, 16.2, 2.7 + shake(t, K1, .2) + shake(t, K2, .2), 3.8, FULL, ("dots", "FBE6C4", "E8BE84") if t < K1 else ("burst", "FFC9B8", "FF9C86"), m=(A2, -1, 3.1))]
    if t < CUT[4]:
        g = back(t, FAC - .15, .3) if t > FAC - .15 else .85; H3.put((A3, 1.2, 0), t, "", 0, 1.15 * g, sq=bounce(t, FAC, .12)); u = ((t - CUT[3]) * 2.6) % 1; sw = ease(u, .15, .5) * (1 - ease(u, .72, .28)); hit = max(0, 1 - u * 4)
        AN.location = (A3 + 1.3, -2.0, 0); P3.go((A3 - .75, -2.0, 0), t, "", k=1.15, hands=[(-.6, -.3, .75), (.72, -.4, 1.1 + .7 * sw)]); HM.location = (A3 + .15, -2.5, 1.35 + .8 * sw); HM.rotation_euler = (0, 1.2 - 1.3 * sw, 0); R3.put((A3 + 1.45, -2.1, 1.18), t, "", .62, arm=.4, sq=.18 * hit)
        for i, s in enumerate(SP): a = math.pi * (i + .5) / 6; put(s, (A3 + 1.45 + math.cos(a) * 2.6 * u, -2.7, 2.0 + math.sin(a) * 2.4 * u), (1 - u) * 1.1, t * 5)
        return [shot(A3, 14.8, 2.75, 3.9, FULL, ("dots", "FFE3C2", "F5B97A") if t < FAC else ("burst",))]
    if t < CUT[5]:
        c = t > CTRL - .05; P4.go((A4, -.9 - .6 * (back(t, CTRL - .05, .25) if c else 0), 0), t, "", k=1.35 + .15 * (back(t, CTRL - .05, .25) if c else 0), arm=1 if c else .1)
        for i, r in enumerate(R4): a = t * 1.5 + i * 2.094; r.put((A4 + 2.15 * math.cos(a), -1.0 + 1.3 * math.sin(a), .2 * abs(math.sin(t * 8 + i))), t, "", .66, arm=1 if c else .2, ph=i)
        return [shot(A4, 14.6, 2.75 + shake(t, CTRL, .12), 3.8, FULL, ("dots", "D8FFF3", "8FE3CC") if not c else ("burst", "A5F0E0", "5AD6C0"), m=(A4, -1.5, 3.7))]
    if t < CUT[6]:
        w = t > WANT - .05; R5.put((A5, .5, 2.7), t, "" if not w else "grin", 1.0, arm=.3); pos = [((A5 - 2.9 + 1.45 * (i % 5) + .7 * (i // 5)), -1.1 - 1.0 * (i // 5)) for i in range(13)]; pos = [(x, y) for x, y in pos if abs(x - A5) < 3.0]
        C5.put(pos, t, 1.0, .6 if w else .12, 10 if w else 5)
        for i, h in enumerate(L5):
            u = ((t - WANT) * .8 - i * .11); v = u % 1
            if w and u > 0: put(h, (A5 + ((i * .618) % 1 - .5) * 5.4, -1.6, 1.6 + 4.6 * v), 1.5 * math.sin(math.pi * v), .2 * math.sin(t * 6 + i))
        return [shot(A5, 14.6, 2.75, 3.8, FULL, ("dots", "FFD6E2", "FFA9C2") if not w else ("burst", "FFC2D1", "FF9DB5"))]
    n = t > NO - .05; f = cl((t - NO + .05) / .15) ** 2 if n else 0
    R6.put((A6 + 1.45, -1.2, 0), t, "shock" if n and t < NO + .35 else "", 1.0, arm=1 if t > NO + .35 else .2); P6.go((A6 - 1.45, -1.2, 0), t, "angry" if n else "flat", k=1.25, arm=1 if n else 0)
    if n: N6.put((A6, -1.5, 5.0 + 5 * (1 - f)), 1.0, -.05 + .03 * math.sin(t * 20)); put(CR, (A6 + 1.45, -1.2, 2.85 + 3 * (1 - ease(t, NO + .3, .25))) if t > NO + .3 else HIDE, 1)
    for i, j in enumerate(J6):
        q = (-1, 1)[i]
        if not n: w = ease(t, CUT[6] + .1, max(.3, NO - CUT[6] - .2)); j.put((A6 + q * (4.6 - 2.9 * w), -2.0, 4.6 - .5 * i + .15 * math.sin(t * 7 + i)), 1.15, .1 * math.sin(t * 8 + i))
        else: o, r = fly(t, NO, (A6 + q * 2.0, -2.0, 4.4), (q * 6, -1, 5), 11, 8 * q); j.put(o, 1.15, r)
    return [shot(A6, 14.8, 2.75 + shake(t, NO + .1, .3), 3.8, FULL, ("dots", "FFF3C2", "FFD86B") if not n else ("burst",))]
run(update)
