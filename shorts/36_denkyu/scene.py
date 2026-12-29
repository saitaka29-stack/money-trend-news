"""長持ちすると罰金の電球：光る電球に罰金 → 社長たちの密約 → 看板で背の高さをそろえられる → 耐久テストで警報 → 言い訳 → お客は選べない → 盾の電球 → 冒頭へ"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../common"))
from comic_biz import *
BL = [Bulb() for _ in range(4)]; B1, B2, B3, B4 = BL; X1, X2, X3 = boss(0, tie="E0263C"), boss(1, "4A2B52", tie="FFD23F"), boss(4, "23403A", tie="3A86FF"); CU, CU2 = Emo(5), Emo(2); IN = Emo(3, "C2263C")
SG = Sign("1000時間" if JA else "1,000 HOURS", 1.15 if JA else .82, 5.6, 1.5, "E0263C", "FFFFFF", "FFFFFF"); BI = [bill(None, .8) for _ in range(6)]
floor(0, "FFF0C4")
floor(200, "4A4470"); cyl(1.75, .22, (200, -.6, 1.15), M("8E5528"), bevel=.05); cyl(.5, 1.1, (200, -.6, .55), M("6B3F1E")); LM = cone(1.1, .3, .7, (200, .2, 6.2), M("2FA36B"), None, 40, 0); line([(200, .2, 6.4), (200, .2, 12)], .05, M("1A1420")); ball(.36, (200, .2, 5.8), M("FFE55C"))
floor(400, "FFE3C2"); floor(600, "DCE8F7"); box((6.6, 1.9, .9), (600, 0, .45), M("7C8BA8"), bevel=.08); box((6.9, 2.1, .2), (600, 0, .95), M("F1F5FC"), bevel=.05)
SR = empty((600, .9, 6.6)); SR.scale = (1.3,) * 3; cyl(.55, .25, (0, 0, 0), M("3A3542"), SR); SRd = dome(.45, .7, (0, 0, .1), M("FF2E3E"), SR)
floor(700, "FFDCD2"); floor(800, "FFF3D0"); floor(1000, "E6E0F2"); box((5.4, 1.4, .25), (1000.6, .5, 2.0), M("B5713A"), bevel=.05); [box((.25, 1.2, 2.0), (1000.6 + q * 2.4, .5, 1.0), M("8E5528"), bevel=.04) for q in (-1, 1)]
floor(1100, "77709C"); CG = empty((1100, -.2, 0)); [box((3.3, 2.6, .2), (0, 0, z), M("2A2438"), CG, .05) for z in (.1, 4.3)]; [cyl(.075, 4.2, (-1.5 + .75 * i, -1.2, 2.2), M("C9CEDB"), CG, 0, v=12) for i in range(5)]
floor(1200, "D8F5E0"); SHD = prism([(-1, 1.0), (0, 1.25), (1, 1.0), (.95, -.1), (.55, -.85), (0, -1.3), (-.55, -.85), (-.95, -.1)], .25, (0, 0, 0), M("3A86FF"), None, .06); prism([(.15, .75), (-.45, -.1), (-.05, -.1), (-.18, -.75), (.45, .2), (.05, .2)][::-1], .3, (0, -.05, 0), M("FFE03A"), SHD, .02)

FINE = tm(0, 1.72, 1.02); HAND = tm(1, 2.05, 1.3); SLAM = tm(2, 1.1, .3); LONG = tm(3, 1.0, 1.0); PAY = tm(3, 2.0, 2.0); BRI = tm(4, 1.0, 1.0); SAME = tm(5, 1.0, .1); NOC = tm(5, 2.0, 1.0); PRO = tm(6, 1.0, .35); DROP = END - .3
events(fine=FINE, hand=HAND, slam=SLAM, long=LONG, pay=PAY, bri=BRI, same=SAME, noc=NOC, pro=PRO, drop=DROP)
def hook(t):
    on = FINE <= t < CUT[1]; q = bounce(t, FINE, .3) if on else 0
    B1.put((0, -.3, 0 if on else .35 * abs(math.sin(t * 7))), t, 1.45, True, on, q, .04 * math.sin(t * (30 if on else 5)), 0 if on else 1, .55 if on else 1.0)
    return [shot(0, 13.4 - .8 * (ease(t, 0, 1.4) if t < DROP else 0), 2.75 + (shake(t, FINE, .16) if on else 0), 3.6, bg=("burst", "FF9B8A", "FF6B5E") if on else ("burst",), b=(0, -1.6, 3.4))]
def update(t):
    hideall(*BL, X1, X2, X3, CU, CU2, IN, SG, *BI, SHD)
    if t < CUT[1] or t >= DROP: return hook(t)
    if t < CUT[2]:
        g = ease(t, HAND - .1, .25); sw = .12 * math.sin((t - HAND) * 16) * g
        X1.go((198.35 + .2 * g, -.5, 0), t, "", k=1.3, turn=.35, hands=[(-.6, -.2, .8), (.62 + .35 * g, -.62, 1.15 + sw)]); X2.go((201.65 - .2 * g, -.5, 0), t, "", k=1.3, turn=-.35, hands=[(-.62 - .35 * g, -.62, 1.15 + sw), (.6, -.2, .8)])
        X3.go((200, 1.3, .55), t, "laugh" if t > HAND + .25 else "", k=1.3); LM.rotation_euler = (0, .06 * math.sin(t * 3), 0)
        return [shot(200, 14.2 - 1.6 * ease(t, CUT[1], HAND - CUT[1]) - 1.0 * g, 2.7, 3.7, bg=("gloom", "5B568C", "332F5C") if t < HAND else ("burst", "B9A7FF", "8E78E8"), hn=(200, -1.2, 1.9), x3=(200, 1.2, 4.1))]
    if t < CUT[3]:
        z0 = (1.35, 1.0, .72); f = ease(t, SLAM - .16, .16); q = bounce(t, SLAM, .22); hs = [k + (.72 - k) * (1 if t >= SLAM else 0) for k in z0]
        for b, x, k in zip(BL, (-2.0, 0, 2.0), hs): b.put((400 + x, 0, 0), t, .78, True, t > SLAM, 0, 0, 0, .0 if t > SLAM else .75); b.o.scale = (.78 * (1 + q), .78 * (1 + q), .78 * k * (1 - q) * 1.25)
        z = 9.5 - (9.5 - 3.65) * f; SG.put((400, -.5, z + (.25 * abs(math.sin((t - SLAM) * 14)) * math.exp(-(t - SLAM) * 6) if t > SLAM else 0)), 1.0, .03 * math.sin(t * 40) * math.exp(-max(0, t - SLAM) * 5))
        return [shot(400, 13.6 - .6 * ease(t, SLAM, .3), 2.6 + shake(t, SLAM, .2), 3.6, bg=("dots", "FFE3A6", "FFC861") if t < SLAM else ("burst", "FFB3A8", "FF8A7A"), s=(400, -.6, 3.65))]
    if t < CUT[4]:
        if t < PAY - .08:
            al = t > LONG; q = .05 * math.sin(t * 34) if al else 0
            for i, (b, x) in enumerate(zip(BL, (-2.05, 0, 2.05))): off = i != 1 and t > LONG - .3 + .12 * i; b.put((600 + x, 0, 1.05 + (.3 * abs(math.sin(t * 8)) if i == 1 and not al else 0)), t, (.72, .9, .72)[i], not off, off or (i == 1 and al), 0, q if i == 1 else 0, 0, .8)
            SR.location.z = 5.75 if al else 60; SRd.scale = (1 + .15 * math.sin(t * 30),) * 3
            return [shot(600, 13.6 - 1.4 * ease(t, LONG, .5), 2.95 + (.04 * math.sin(t * 50) if al else 0), 3.8, bg=("burst", "FF7A7A", "E83A4A") if al and int(t * 6) % 2 else ("dots", "CFE0F5", "9DBDE6"), m=(600, -1, 4.4))]
        X1.go((698.35, -.4, 0), t, "", k=1.35, sad=True, turn=.25, hands=[(-.55, -.45, 1.05), (.6, -.6, 1.1)]); IN.go((701.75, -.4, 0), t, "angry", k=1.35, turn=-.25, hands=[(-.7, -.6, 1.05), (.6, -.1, 1.5 + .2 * math.sin(t * 16))]); B2.put((700.0, 1.6, 0), t, .95, True, True, 0, 0, 0, .7)
        for i, b in enumerate(BI): u = ((t - PAY) * 1.5 - i * .17); u = u % 1 if u > 0 else 0; b.location = (699.25 + 1.7 * u, -1.3 - .05 * i, 1.55 + 1.3 * math.sin(math.pi * u)) if u > 0 else HIDE; b.rotation_euler = (0, u * 5 + i, 0)
        return [shot(700, 13.0 - .6 * ease(t, PAY, .3), 2.6 + shake(t, PAY, .14), 3.6, bg=("burst", "FFB3A8", "FF8A7A"), bs=(698.35, -1, 3.45), i=(701.75, -1, 3.2))]
    if t < CUT[5]:
        g = back(t, BRI, .35); X1.go((798.3, -.6, 0), t, "", k=1.45, turn=.2, hands=[(-.6, -.1, .8), (.72, -.45, 1.25 + .1 * math.sin(t * 14))])
        B1.put((801.45, -.2, 0), t, .72 + .5 * g, True, False, 0, 0, g, .75 + .35 * g)
        return [shot(800, 13.4 - .5 * g, 2.7, 3.6, bg=("dots", "FFE9B0", "FFCF6B") if t < BRI else ("burst",), bs=(798.3, -1, 3.75), b=(801.45, -1, 5.0))]
    if t < CUT[6]:
        e = ease(t, NOC - .05, .22); u, d = split(e, 1000); CU.go((998.6, -.9, 0), t, "flat" if t > SAME + .5 else "", k=1.25, turn=.3, hands=[(-.45, -.5, .9), (.3, -.62, 1.15)] if t > SAME else None)
        for i, b in enumerate((B1, B2, B3)): b.put((999.2 + 1.55 * i, .4, 2.13), t, .5, True, False, 0, .05 * math.sin(t * 9 + i), 0, .0)
        r = [shot(1000, 12.8, 2.6 + .1 * e, 3.6, u, ("dots", "D5D0F0", "A9A0DC"), s=(1000.75, 0, 4.2), c=(998.6, -1, 3.0))]
        if e > .02:
            B4.put((1100, 0, .2), t, 1.0, True, True, 0, .03 * math.sin(t * 20), 0, .5, hands=[(-.75, -1.25, 1.5), (.75, -1.25, 1.5)]); r.append(shot(1100, 12.4, .9, 3.0, d, ("gloom", "8E9BC9", "4B5488")))
        return r
    p = t > PRO; q = bounce(t, PRO, .18) if p else 0; B1.put((1199.5, -.7, 0 if not p else .2 * abs(math.sin(t * 7))), t, 1.2, True, False, q, 0, .0, 1.0, hands=[(-1.2, -.3, 1.9 + (.5 if p else 0)), (.55, -1.25, 1.3)]); SHD.location = (1200.35, -2.3, 1.65 + (.2 * abs(math.sin(t * 7)) if p else 0)); SHD.scale = (1.0 + .2 * q,) * 3
    CU.go((1201.95, .5, 0), t, "", k=1.05, arm=1 if p else 0); CU2.go((1197.7, .6, 0), t, "", k=1.05, arm=1 if p else 0, ph=1)
    return [shot(1199.8, 13.2 - .7 * ease(t, PRO, .3), 2.7 + shake(t, PRO, .1), 3.6, bg=("burst", "B5F2C8", "7FE0A0"), b=(1199.5, -1, 5.0))]
run(update)
