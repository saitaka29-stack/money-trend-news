"""石のお金：海の底へ → まだ使える!? → 巨大な石 → 船からドボン → 「まだある」とみんなが認める → 名前だけ変わる → 銀行の残高も記録 → 信用"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../common"))
from comic_tale import *
SEA = ("dots", "6FC3F2", "2F86D6"); SKY = ("dots", "D6F3FF", "8AD4F7"); SAND = "F7D79A"
# 0 海の底 / 島の店
U0 = Under(0); ST0 = Stone(); B0 = 60; floor(B0, SAND); I0 = [Islander(2), Islander(4, "FFD23F")]; PM0 = [palm(B0 - 3.1, 1.0, .9), palm(B0 + 3.2, 1.0, .9)]; FS = empty(); [ball(r, p, M(c), FS, s, 18) for r, p, c, s in ((.45, (0, 0, 0), "FF8A3D", (1.5, .6, .8)), (.25, (.75, 0, 0), "FF8A3D", (.7, .4, 1.3)), (.07, (-.4, -.22, .1), "14110F", (1, 1, 1)))]
# 1 島
A1 = 200; floor(A1, SAND); [house(A1 - 2.4, 2.2, .95), palm(A1 + 2.9, 1.6, 1.1)]; C1 = [coin(1.6) for _ in range(1)]; I1 = Islander(2); ST1 = Stone()
# 2 船
A2 = 400; SE2 = Sea(A2); CN = Canoe(); ST2 = Stone(); I2 = Islander(4, "FFD23F"); SP2 = splash(14); CL2 = [cloud() for _ in range(3)]
# 3 みんなが認める / 海の底
A3 = 600; floor(A3, SAND); PM3 = [palm(A3 - 3.0, 1.2, .9), palm(A3 + 3.0, 1.2, .9)]; I3 = [Islander(2), Islander(4, "FFD23F"), Islander(7, "3A86FF")]; B3 = 660; U3 = Under(B3); ST3 = Stone()
# 4 名前だけ変わる
A4 = 800; floor(A4, SAND); I4 = [Islander(2), Islander(4, "FFD23F"), Islander(7, "3A86FF")]; PM4 = [palm(A4 - 3.1, 1.3, .9), palm(A4 + 3.1, 1.3, .9)]; B4 = 860; U4 = Under(B4); ST4 = Stone(); NM = [Sign(n, .78, 3.2, 1.15, c, "1A1420") for n, c in (("Aさんの石", "FFD23F"), ("Bさんの石", "9BE7FF"), ("Cさんの石", "FFB3CF"))]
# 5 銀行
A5 = 1000; floor(A5, "DDE6F7"); PH5 = Phone(); I5 = Shock(1); BK = Tower(2.6, 4.2, "B9C9EE", "FFFFFF", 1, 2.0)
# 6 信用
A6 = 1200; floor(A6, SAND); ST6 = Stone(); CW6 = Crowd(16); I6 = [Islander(2), Islander(4, "FFD23F")]; PM6 = [palm(A6 - 3.1, 1.6, 1.0), palm(A6 + 3.1, 1.6, 1.0)]; PD6 = cyl(1.9, .8, (A6, .9, .4), M("E3A857"), bevel=.1); HT = []
for i in range(8): e = empty(); [ball(.2, (q * .15, 0, .1), M("FF5A7F"), e, (1, .6, 1), 14) for q in (-1, 1)]; prism([(-.33, .08), (0, -.36), (.33, .08)], .22, (0, 0, 0), M("FF5A7F"), e, .04); HT.append(e)
CR6 = crown(ST6.b, (0, 0, 3.15), 1.5)
def off(): gone(ST0, I0, FS, C1, I1, ST1, CN, ST2, I2, SP2, CL2, I3, ST3, I4, ST4, NM, PH5, I5, BK, ST6, I6, HT); CW6.put([], 0)
DROP = .42; USE = tm(0, 1); BIG = tm(1, 1.1); CAR = tm(2, 1); PLOP = tm(2, 2.55); STILL = tm(3, 1); AGREE = tm(3, 2); N1 = tm(4, .45); N2 = tm(4, 1.1); REC = tm(5, 1); TRUST = tm(6, 1.3); LOOP = END - .3
events(drop=DROP, use=USE, big=BIG, plop=PLOP, still=STILL, agree=AGREE, n1=N1, n2=N2, rec=REC, trust=TRUST, loop=LOOP)
def stone_fall(t):
    U0.put(t, True, DROP); l = cl((t + .25) / (DROP + .25)); ST0.put((0, -.6, 2.9 * (1 - l * l) + .1), t, "shock" if t < DROP + .55 else "", 1.25, arm=1 if t < DROP + .5 else .2, sq=bounce(t, DROP, .22), rot=.22 * math.sin(t * 9) * (1 - l))
def hook(t):
    stone_fall(t); full = shot(0, 14.0 - .8 * ease(t, 0, USE), 2.9 + shake(t, DROP, .2), 3.7, FULL, SEA, s=(0, -1, 3.2))
    e = ease(t, USE - .12, .22)
    if e <= 0: return [full]
    u, d = split(e, 1010); h = abs(math.sin(t * 8)); I0[0].go((B0 - 1.55, -.6, .2 * h), t, "", arm=.4, k=1.25); I0[1].go((B0 + 1.55, -.6, .2 * (1 - h)), t, "laugh" if t > USE + .6 else "", arm=.8, k=1.25); g = ease(t, USE + .5, .4); setp(FS, (B0 + .9 - 1.5 * g, -1.3, 1.0 + .5 * math.sin(math.pi * g)), 1.1, .1 * math.sin(t * 9))
    ST0.put((0, -.6, .1), t, "", .95, arm=.5 + .5 * math.sin(t * 7))
    return [dict(cam=((B0, 0, 2.35), (B0, -14.0, 3.3)), poly=u, bg=SKY, anc=dict(a=(B0 - 1.55, -.7, 3.3), b=(B0 + 1.55, -.7, 3.3))), dict(cam=((0, 0, .75), (0, -13.6, 1.7)), poly=d, bg=SEA, anc=dict(s=(0, -1, 3.1)))]
def update(t):
    off()
    if t < CUT[1] or t >= LOOP: return hook(t if t < CUT[1] else 0)
    if t < CUT[2]:
        b = t > BIG - .2; l = ease(t, BIG - .2, .2)
        if not b: C1[0].location = (A1, -1.5, 2.3 + .2 * math.sin(t * 5)); C1[0].scale = (2.6,) * 3; C1[0].rotation_euler = (0, 0, t * 4); I1.go((A1 - 1.9, -2.0, 0), t, "", arm=.2, k=1.2)
        else: ST1.put((A1 + .45, .2, 7 * (1 - l)), t, "grin" if 0 else "", 1.72, arm=.3, sq=bounce(t, BIG, .15)); I1.go((A1 - 1.95, -2.6, hop(t, BIG, .5, .8)), t, "shock", arm=1, k=.85)
        return [shot(A1, 14.0, 2.9 + shake(t, BIG, .25), 3.7, FULL, SKY if not b else ("burst",), s=(A1 + .45, -.4, 5.9), i=(A1 - 1.95, -2.7, 2.0))]
    if t < CUT[3]:
        q = ease(t, PLOP - .42, .4); tl = .1 * math.sin(t * 5) + .45 * ease(t, PLOP - .65, .35) - .45 * ease(t, PLOP, .5); SE2.put(t, 2.4, 1.5); z = .55 + .12 * math.sin(t * 4); CN.put((A2 - .5, .35, z), t, tl, 1.15); I2.go((A2 - 2.1, .1, z + .7 - .6 * tl), t, "shock" if t > PLOP - .6 else "", arm=1 if t > PLOP - .6 else .3, k=1.05)
        p = (A2 + .55 + 1.55 * q, .1 - 1.1 * q, z + 1.05 + 1.5 * math.sin(math.pi * q) - 5.2 * q * q); ST2.put(p if t < PLOP + .1 else HIDE, t, "shock" if t > PLOP - .6 else "", .98, arm=1 if q > 0 else .1, rot=tl * .6 + 1.0 * q)
        dosplash(SP2, t, PLOP - .06, (A2 + 2.0, -1.6, .6), 1.25)
        for i, c in enumerate(CL2): c.location = (A2 + (-2.2, .5, 2.7)[i] - .2 * (t - CUT[2]), 3.5, (7.6, 8.4, 7.3)[i])
        return [shot(A2, 14.2 - .7 * ease(t, PLOP - .6, .6), 2.9 + shake(t, PLOP, .2), 3.9, FULL, SKY, s=(A2 + 2, -1.2, 2))]
    if t < CUT[4]:
        e = ease(t, STILL - .12, .22); u, d = split(e, 1000); a = t > AGREE
        for i, p in enumerate(I3): h = abs(math.sin(t * 8 + i * 1.5)); p.go((A3 + (-1.95, 0, 1.95)[i], (-.9, -.3, -.9)[i], (.35 * h if a else 0)), t, "" if e > .3 else "sad" and "", arm=1 if a else .1, k=1.2, sad=e < .3, ph=i, rot=0)
        r = [dict(cam=((A3, 0, 2.7 - .35 * e), (A3, -13.8, 3.6)), poly=u if e > 0 else FULL, bg=SKY if not a else ("burst", "BFE9FF", "7CCBF7"), anc=dict(a=(A3 - 1.95, -1, 3.2), b=(A3, -.4, 3.2), c=(A3 + 1.95, -1, 3.2)))]
        if e > 0: U3.put(t, False); ST3.put((B3, -.6, .1), t, "", .95, arm=.5 + .5 * math.sin(t * 9) if a else .1); r.append(dict(cam=((B3, 0, .75), (B3, -13.6, 1.7)), poly=d, bg=SEA, anc=dict(s=(B3, -1, 3.1))))
        return r
    if t < CUT[5]:
        n = (t > N1) + (t > N2); u, d = split(1, 900); U4.put(t, False); ST4.put((B4, -.3, .1), t, "", .95, arm=.1); sw = (N1, N2)[n - 1] if n else -9
        for i, s in enumerate(NM): s.put((B4, -1.3, 2.3) if i == n else HIDE, .2 + .7 * back(t, sw, .22) if n else .9, .05 * math.sin(t * 6))
        for i, p in enumerate(I4): h = abs(math.sin(t * 9)); p.go((A4 + (-2.0, 0, 2.0)[i], -.6, .35 * h if i == n else 0), t, "laugh" if i == n else "", arm=1 if i == n else .1, k=1.2, ph=i)
        x = keyed(t, [(N1 - .2, (-2.0, 0, 0)), (N1 + .15, (0, 0, 0)), (N2 - .2, (0, 0, 0)), (N2 + .15, (2.0, 0, 0))])[0]
        return [dict(cam=((A4, 0, 2.5), (A4, -13.8, 3.3)), poly=u, bg=SKY, anc=dict(a=(A4 + .9 * x, -1.2, 3.75 + .4 * abs(math.sin(math.pi * x / 2))))), dict(cam=((B4, 0, .95), (B4, -13.6, 1.9)), poly=d, bg=SEA, anc=dict(s=(B4, -1, 3.5)))]
    if t < CUT[6]:
        r = t > REC; BK.put((A5 - 1.9, 2.0, 0), t, "shock" if r else "", 1.05, sq=bounce(t, CUT[5] + .1, .1)); PH5.put((A5 + .7, -.8, .2 + 3 * (1 - back(t, CUT[5] - .05, .3)) * -1), 1.0, .03 * math.sin(t * 5)); I5.go((A5 - 1.7, -3.2, 0), t, "shock" if r else "", arm=1 if r else .1, k=1.15, rot=.06 * math.sin(t * 32) if r else 0)
        return [shot(A5, 13.8 - .9 * ease(t, REC, .8), 2.7 + shake(t, REC, .12), 3.6, FULL, ("dots", "E4EAFB", "B4C4F2") if not r else ("burst", "BFE9FF", "7CCBF7"), p=(A5 + .7, -1, 3.1), i=(A5 - 2.1, -3, 2.9))]
    g = back(t, TRUST - .1, .28) if t > TRUST - .1 else 0; ST6.put((A6, .9, .8), t, "", 1.3, arm=.2 + .8 * g, sq=.04 * abs(math.sin(t * 7))); CR6.scale = (max(.001, 1.5 * g),) * 3
    for i, p in enumerate(I6): p.go((A6 + (-2.25, 2.25)[i], -1.0, .4 * abs(math.sin(t * 8 + i)) * (g > 0)), t, "laugh" if g else "", arm=1 if g else .2, k=1.15, ph=i)
    CW6.put([(A6 + (i % 6 - 2.5) * 1.1 + .45 * (i // 6 % 2), -2.6 - (i // 6) * 1.1) for i in range(12)], t, .95, .12 + .3 * (g > 0), 9)
    for i, h in enumerate(HT): u = ((t - TRUST) * .9 + i * .37) % 1; setp(h, (A6 + (-2.8, 2.7, -1.9, 2.0, -2.5, 2.9, -1.2, 1.3)[i], .2, 3.0 + 4.2 * u) if g else HIDE, 1.3 * math.sin(math.pi * min(1, u * 1.1)), .2 * math.sin(t * 5 + i))
    return [shot(A6, 14.2 - .6 * ease(t, CUT[6], 2), 2.9 + shake(t, TRUST, .15), 4.0, FULL, SKY if not g else ("burst",), s=(A6, 0, 5.3))]
run(update)
