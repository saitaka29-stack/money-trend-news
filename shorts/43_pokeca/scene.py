"""ポケカはなぜ高い：そっくりな2枚で値段がちがう → 札束4倍 → 鑑定士 → カド・キズ・ズレを調べる → 9点と10点の見分けがつかない → 10点に人が殺到 → 安心にお金を払う → また冒頭へ"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../common"))
from comic_money import *
def glass(p): torus(.24, .045, (.24, -.56, 1.47), M("FFB400"), p.b); return p
wall(0, "FFC94A"); [box((2.7, 1.9, 1.5), (q * 1.55, .8, .75), M(c), bevel=.08) for q, c in ((-1, "3A86FF"), (1, "FF5A5F"))]; A1, A2 = Card(9), Card(10); KID = Shock(1)
wall(200, "BFE3A8"); B1, B2 = Card(9), Card(10); ST = []
for q, n in ((-1.55, 1), (1.55, 4)):
    for i in range(n): e = empty((200 + q, .2, .3 + .62 * i)); box((2.3, 1.5, .56), (0, 0, 0), M("6FCB8A"), e, .03); box((.5, 1.56, .6), (0, 0, 0), M("FFF6DC"), e, .02); ST.append((e, q > 0, i))
wall(400, "D9C7FF"); JD = Shock(3, "26356B"); LN = Lens(); C4 = Card()
wall(600, "E9E2FF"); BIG = Card(10); L6 = Lens(); SPK = [prism([(0, .5), (.1, .1), (.5, 0), (.1, -.1), (0, -.5), (-.1, -.1), (-.5, 0), (-.1, .1)], .08, HIDE, M("FFFFFF"), None, 0) for _ in range(4)]
wall(800, "FFE0A8"); D1, D2 = Card(9), Card(10); K2 = Shock(4)
wall(1000, "FFC94A"); cyl(1.7, 2.0, (1000, 1.2, 1.0), M("FF5A5F"), None, .06); cyl(1.9, .3, (1000, 1.2, 2.0), M("FFD23F"), None, .05); W10 = Card(10); CR = crown(W10.b, (0, 0, 4.65), 1.6); W9 = Card(9); FAN = [Shock(i) for i in (0, 1, 2, 4, 5)]
wall(1200, "BFE9FF"); E10 = Card(10); BUY = Shock(5); SHD = empty(); prism([(-1, .9), (0, 1.15), (1, .9), (.95, -.2), (0, -1.25), (-.95, -.2)], .2, (0, 0, 0), M("1FBF5B"), SHD, .05); line([(-.45, -.18, 0), (-.1, -.18, -.4), (.5, -.18, .4)], .11, M("FFFFFF"), SHD); RN = Rain(16)
P1, P2 = .25, tm(0, 1.0, .35); X4 = tm(1, 2.0, .62); SAME = tm(1, 1.0, .3); KAN = tm(2, 1.0, 1.0); K1, K2t, K3, SCO = (tm(3, a, b) for a, b in ((1, .4), (2, 1), (3, 2), (4, 3.4))); LOOK = tm(4, 2.0, .6); PRO = tm(5, 1.0, .45); FNS = tm(5, 1.7, .75); THI = tm(6, 1.0, .25); SAF = tm(6, 2.0, .72); DROP = END - .3
events(p1=P1, p2=P2, x4=X4, same=SAME, kan=KAN, k1=K1, k2=K2t, k3=K3, sco=SCO, look=LOOK, pro=PRO, fns=FNS, thi=THI, saf=SAF, drop=DROP)
ALL = [A1, A2, KID, B1, B2, JD, LN, C4, BIG, L6, SPK, D1, D2, K2, W10, W9, FAN, E10, BUY, SHD, RN]
def hook(t):
    d = t >= DROP; u = t if not d else 9; g = u > P2; A1.case(0).put((-1.55, .6, 1.5), t, "" if not g else "shock", 1.12, sq=0 if d else bounce(t, P1, .15)); A2.case(0).put((1.55, .6, 1.5), t, "", 1.12 + (0 if d else .06 * (g and math.exp(-(t - P2) * 3))), arm=1 if g else 0, sq=0 if d else bounce(t, P2, .2), rot=.04 * math.sin(t * 9) if g else 0)
    KID.go((0, -2.6, 0), t, "shock" if g else "", k=1.1, arm=1 if g else 0); return [shot(0, 14.0, 2.6 + (0 if d else shake(t, P2, .16)), 4.2, bg=("burst",), a=(-1.55, 0, 5.6), b=(1.55, 0, 5.6))]
def update(t):
    gone(*ALL)
    if t < CUT[1] or t >= DROP: return hook(t)
    if t < CUT[2]:
        e = [back(t, X4 + .09 * i, .22) if t > X4 + .09 * i else 0 for i in range(4)]
        for s, r, i in ST: k = 1 if not r or i == 0 else max(.001, e[i]); s.scale = (1, 1, k); s.location.z = .3 + .62 * i if k > .01 else -60
        B1.case(0).put((198.45, .1, .6), t, "sad" if t > X4 else "", .95); B2.case(0).put((201.55, .1, .6 + .62 * sum(min(1.1, x) for x in e[1:])), t, "" if t < X4 else "", .95, arm=1 if t > X4 else 0, rot=.05 * math.sin(t * 11) if t > X4 else 0)
        return [shot(200, 13.8, 3.2 + shake(t, X4, .15), 4.4, bg=("dots",) if t < X4 else ("burst",), a=(198.45, 0, 4.2), b=(201.55, 0, 6.4))]
    if t < CUT[3]:
        g = t > KAN; JD.go((399.2, 0, 0), t, "", k=1.75, hands=[(-.62, -.2, .8), (.75, -.5, 1.05)], rot=.03 * math.sin(t * 6)); e = back(t, KAN - .1, .25) if g else .9; LN.put((400.75, -1.3, 2.75), .95 * e, .1 * math.sin(t * 8)); C4.put((401.9, .6, 0), t, "shock" if g else "", .8, rot=.05 * math.sin(t * 25))
        return [shot(400, 12.4 - .8 * ease(t, KAN - .1, .2), 2.6 + shake(t, KAN, .15), 3.4, bg=("burst", "C9A8FF", "9B6BF0") if g else ("dots", "E9DCFF", "C3A4F5"), j=(399.2, -1, 4.6))]
    if t < CUT[4]:
        s = t > SCO; BIG.case(s).put((600, 0, 0), t, "" if s else "shock", 1.45 - .22 * ease(t, SCO - .1, .2), sq=bounce(t, SCO, .15), arm=1 if s else 0, rot=0 if s else .02 * math.sin(t * 30))
        p = keyed(t, [(CUT[3], (603, -1.4, 5.5)), (K1 + .05, (601.4, -1.4, 4.55)), (K2t - .02, (601.4, -1.4, 4.55)), (K2t + .2, (599.0, -1.4, 3.3)), (K3 - .02, (599.0, -1.4, 3.3)), (K3 + .25, (600.9, -1.4, 1.5)), (SCO - .15, (600.2, -1.4, 1.6)), (SCO, (606, -1.4, 0))]); L6.put(p, .95 + .05 * math.sin(t * 9))
        if s:
            for i, o in enumerate(SPK): q = max(.01, .9 + .5 * math.sin(t * 9 + i * 1.7)); o.location = ((597.6, -.8, 5.8), (602.4, -.8, 5.2), (597.7, -.8, 2.0), (602.3, -.8, 1.7))[i]; o.scale = (q,) * 3
        return [shot(600, 13.4, 3.1 + shake(t, SCO, .18), 3.6, bg=("burst",) if s else ("dots", "E9DCFF", "C3A4F5"), l=p, c=(600, -.5, 5.0))]
    if t < CUT[5]:
        g = t > LOOK; [c.case(1).put((800 + q * 1.62, .8, .1), t, "", 1.02, ph=0) for c, q in ((D1, -1), (D2, 1))]; K2.go((800 + .5 * math.sin(t * 5), -2.4, 0), t, "shock" if g else "", k=1.3, turn=.7 * math.sin(t * 5) if not g else 0, arm=1 if g else 0)
        return [shot(800, 13.8, 2.6, 4.0, bg=("dots", "FFF1C9", "FFD98A"), k=(800, -2.4, 3.2))]
    if t < CUT[6]:
        g = t > PRO; f = ease(t, FNS - .1, .45); W10.case(1).put((1000, .9, 2.1), t, "" if g else "", .98, arm=1 if g else 0, sq=bounce(t, PRO, .18), rot=.05 * math.sin(t * 8)); W9.case(1).put((1003.2 - .6 * f, 1.6, 0), t, "sad", .62)
        for i, p in enumerate(FAN): x = (-2.4, -1.25, 0, 1.25, 2.4)[i]; p.go((1000 + x * (1 + 1.8 * (1 - f)), -2.0 - .5 * (i % 2), .35 * abs(math.sin(t * 9 + i * 1.3)) * f), t, "laugh" if i % 2 else "", k=1.02, arm=1, ph=i)
        return [shot(1000, 14.4 - .5 * ease(t, PRO, .3), 2.95 + shake(t, FNS + .1, .12), 4.6, bg=("burst",) if g else ("dots",), w=(1000, 0, 7.3), n=(1002.6, 1, 3.0))]
    s = t > SAF; E10.case(s).put((1201.35, 0, 0), t, "", 1.05, arm=1 if s else 0); BUY.go((1198.4, -.6, 0), t, "laugh" if s else "", k=1.55, arm=1 if s else .3); e = back(t, SAF - .05, .28) if s else 0
    if s: SHD.location = (1198.6, .6, 5.35); SHD.scale = (1.05 * max(.01, e),) * 3; SHD.rotation_euler = (0, .08 * math.sin(t * 7), 0)
    if t > tm(6, 3.0, .8): RN.fall(1200, t, tm(6, 3.0, .8) - .2)
    return [shot(1200, 13.0 - .5 * ease(t, SAF, .3), 2.8 + shake(t, SAF, .12), 3.8, bg=("burst", "BFFFD6", "7FE3A6") if s else ("dots",), b=(1198.4, -.6, 4.2))]
if __name__ == "__main__": run(update)
