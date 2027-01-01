"""海賊の補償：右腕がポン！→銀貨600枚 → 左腕500・目100の契約書 → 奪った宝 → まずケガ人の分 → 嵐の船にも仲間が来る → 安心の約束"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../common"))
from comic_tale import *
# 0 甲板
planks(0); rail(0); P0 = Pirate(0, beard=True, patch=True); BL = ball(.42, HIDE, M("2A2438"), seg=20); ball(.1, (-.15, -.38, .15), M("FFFFFF"), BL, seg=10); HD = ball(.2, HIDE, M(SKIN[0]), seg=16); PF0 = [puff("FFFFFF") for _ in range(5)]; cm = coin_mesh(); SC = copies(cm, 26)
# 1 銀貨の山
A1 = 200; planks(A1); rail(A1); PL1 = Pile(); P1 = Pirate(0, beard=True, patch=True); FC = copies(cm, 20)
# 2 値段表 / 契約書
A2 = 400; planks(A2); rail(A2); P2 = Pirate(3, band="3A86FF"); S5 = Sign("500枚", .72, 2.1, 1.1, "FFD23F"); S1 = Sign("100枚", .62, 1.8, .95, "9BE7FF")
B2 = 460; planks(B2); rail(B2); SCR = Scroll(5); CP2 = Pirate(1, cap=True, beard=True)
# 3 宝
A3 = 600; planks(A3); rail(A3); CH3 = Chest(); G3 = Rain(18); P3 = [Pirate(0, beard=True, patch=True), Pirate(3, band="3A86FF"), Pirate(4, band="2EC4B6")]
# 4 先に分ける
A4 = 800; planks(A4); rail(A4); CH4 = Chest(); CP4 = Pirate(1, cap=True, beard=True); H4 = Pirate(0, beard=True, patch=True); P4 = [Pirate(3, band="3A86FF"), Pirate(4, band="2EC4B6")]; SK = sack()
# 5 嵐の船 / 仲間
A5 = 1000; SE5 = Sea(A5); SH5 = PShip(); BT = [bolt(), bolt("FFF3B0")]; CL5 = [cloud() for _ in range(3)]; SP5 = splash()
for c in CL5: [o.data.materials.clear() or o.data.materials.append(M("5B6494")) for o in c.children]
B5 = 1060; planks(B5); rail(B5); N5 = [Pirate(i, band=b) for i, b in ((3, "3A86FF"), (4, "2EC4B6"), (2, "FF8A3D"), (0, "8338EC"))]; CP5 = Pirate(1, cap=True, beard=True)
# 6 約束
A6 = 1200; planks(A6); rail(A6); CP6 = Pirate(1, cap=True, beard=True); SC6 = Scroll(1, 3.9, 2.5); BX = cyl(1.2, .9, (A6, .4, .45), M(WOOD), bevel=.08); H6 = Pirate(0, beard=True, patch=True); P6 = [Pirate(3, band="3A86FF"), Pirate(4, band="2EC4B6"), Pirate(2, band="FF8A3D")]; SR6 = copies(cm, 22)
def off(): gone(P0, BL, HD, PF0, SC, P1, FC, P2, S5, S1, SCR, CP2, CH3, P3, CH4, CP4, H4, P4, SK, SH5, BT, CL5, SP5, N5, CP5, CP6, SC6, H6, P6, SR6, G3); PL1.put(HIDE, 0)
DROP = tm(0, .55); PAY = tm(0, 1.45); SIX = tm(1, 1.05); LEFT = tm(2, .1); EYE_ = tm(2, 1); CONT = tm(2, 2); OPEN = tm(3, 1); WAIT = tm(4, 1); GIVE = tm(4, 1.45); STORM = tm(5, 0); JOIN = tm(5, 2); PROM = tm(6, 1.3); LOOP = END - .3
events(drop=DROP, pay=PAY, six=SIX, left=LEFT, eye=EYE_, cont=CONT, open=OPEN, wait=WAIT, give=GIVE, join=JOIN, prom=PROM, loop=LOOP)
def drop_coins(L, x, t, t0, top=8.5, w=3.1, y0=-1.5):
    rnd = random.Random(3)
    for o in L:
        dx, y, p, v = rnd.uniform(-w, w), rnd.uniform(y0, 1.2), rnd.random(), rnd.uniform(.8, 1.25); u = (t - t0) * v * 1.1 - p * .9
        o.location = (x + dx, y, top - (u % 1) * (top + 1)) if u > 0 else HIDE; o.rotation_euler = (t * 7 + p * 9, t * 3 + p * 5, 0); o.scale = (1.1,) * 3
def hook(t):
    h = t > DROP; y = t > PAY; u = (t - (DROP - .28)) / .28
    P0.go((.15, -1.2, 0), t, "shock" if (.18 < t and not y) else "laugh" if y else "", hook=h, arm=.55 if not y else 1, k=2.1, rot=.07 * math.sin(t * 36) * math.exp(-3 * (t - DROP)) if h else 0)
    BL.location = (4.6 - 0 * u, -3, 2.8) if u < 0 else (mix((-5.2, -2.2, 3.6), (-1.35, -1.6, 2.5), u) if u < 1 else fly(t, DROP, (-1.35, -1.9, 2.5), (-3, -2, 7))[0])
    if h: p, r = fly(t, DROP, (-1.4, -2.0, 2.6), (-1.1, -1, 9.5)); HD.location = p; HD.scale = (1.9,) * 3
    for i, f in enumerate(PF0):
        v = t - DROP; q = i * 1.26; f.location = (-1.35 + 1.5 * v * math.cos(q) * 1.6, -2.4, 2.5 + 1.5 * v * math.sin(q) * 1.6) if 0 < v < .5 else HIDE; f.scale = (max(.01, 1.5 * (1 - v / .5)),) * 3
    if y: drop_coins(SC, 0, t, PAY - .35)
    return [shot(0, 13.8 - .8 * ease(t, 0, CUT[1]), 2.7 + shake(t, DROP, .22), 3.6, FULL, ("burst",) if not y else ("burst", "9BE7FF", "5AC8F5"), a=(-1.5, -1.6, 2.6), m=(.15, -1.9, 2.3))]
def update(t):
    off()
    if t < CUT[1] or t >= LOOP: return hook(t if t < CUT[1] else 0)
    if t < CUT[2]:
        g = ease(t, CUT[1] + .1, SIX - CUT[1]) * .55 + .45 * back(t, SIX - .1, .3) * (t > SIX - .1); PL1.put((A1, .3, 0), g); P1.go((A1, .1 - .2 * g, 3.0 * g - .75), t, "laugh" if t > SIX else "shock", hook=True, arm=1, k=1.55)
        drop_coins(FC, A1, t, CUT[1] - 1.2)
        return [shot(A1, 14.2 - .8 * ease(t, SIX, .8), 2.9 + shake(t, SIX, .18), 4.0, FULL, ("dots", "BFE9FF", "6CC3F5") if t < SIX else ("burst",), p=(A1, -1, 3.0 * g + 2.0))]
    if t < CONT - .1:
        e = t > EYE_ - .05; P2.go((A2 - .75, -1.0, 0), t, "shock" if e else "", hook=False, arm=.3, k=1.95, hands=[(-.62, -.15, .8), (.78, -.35, 1.05)]); k5 = back(t, LEFT, .25) if t > LEFT else 0; k1 = back(t, EYE_, .22) if e and t > EYE_ else 0
        S5.put((A2 + 1.4, -2.2, 1.15), k5, -.08 + .04 * math.sin(t * 7)); S1.put((A2 + 1.35, -2.4, 4.9), k1, .08 + .04 * math.sin(t * 8))
        return [shot(A2, 13.2, 2.7 + shake(t, EYE_, .1), 3.5, FULL, ("dots", "FFE3A6", "FFC861"), hh=(A2 + .75, -1.7, 2.1), e=(A2 - .3, -2.0, 2.85), s5=(A2 + 1.4, -2.3, 1.15), s1=(A2 + 1.35, -2.5, 4.9))]
    if t < CUT[3]:
        g = back(t, CONT - .1, .3); SCR.put((B2, .2, 4.1 + 5 * (1 - g)), 1.1); CP2.go((B2 - 1.35, -4.4, 0), t, "grin" if 0 else "", hook=False, arm=0, k=1.0, hands=[(-.6, -.1, .75), (.75, -.25, 1.35 + .15 * math.sin(t * 9))])
        z = ease(t, tm(2, 2.55), .2); SCR.st.scale = (1 + 1.6 * (1 - z),) * 3 if z > 0 else (.001,) * 3
        return [shot(B2, 14.0 - .6 * ease(t, CONT, 1.8), 2.9 + shake(t, tm(2, 2.65), .12), 3.5, FULL, ("dots", "BFE9FF", "6CC3F5"), c=(B2 - 1.35, -4.5, 3.4), **SCR.rows())]
    if t < CUT[4]:
        o = back(t, OPEN, .25) if t > OPEN else 0; l = ease(t, CUT[3], .25); CH3.put((A3, .3, 6 * (1 - l) ** 2), t, "" if o < .1 else "grin", o, 1.15, bounce(t, CUT[3] + .25, .2) + (.04 * math.sin(t * 40) if l == 1 and not o else 0)); G3.fall(A3, t, OPEN - .2, 9, 1.1) if o else None
        for i, p in enumerate(P3[:2]): j = abs(math.sin(t * 8 + i)); p.go((A3 + (-1.75, 1.75)[i], -3.2, .5 * j if o else 0), t, "laugh" if o else "", hook=i == 0, arm=1 if o else .2, k=1.15, ph=i)
        return [shot(A3, 13.6, 2.7 + shake(t, CUT[3] + .25, .15) + shake(t, OPEN, .1), 3.8, FULL, ("dots", "FFE3A6", "FFC861") if not o else ("burst",), c=(A3, -.7, 1.7))]
    if t < CUT[5]:
        w = t > WAIT; g = ease(t, GIVE, .35); CH4.put((A4, 1.1, 0), t, "shock" if w and g < .5 else "", 1, 1.0); CP4.go((A4 + .1, -1.3, 7 * (1 - ease(t, WAIT - .2, .22))) if t > WAIT - .2 else HIDE, t, "angry" if w and g < .6 else "", hook=False, arm=1 if w and g < .6 else .1, k=1.35)
        u = ease(t, CUT[4] - .25, .4); b = ease(t, WAIT, .2)
        for i, p in enumerate(P4): q = (-1, 1)[i]; p.go((A4 + q * (3.5 - 1.75 * u + .1 * b), -2.5 + .7 * i, .12 * abs(math.sin(t * 9))), t, "shock" if w else "laugh", arm=.75, k=1.05, rot=q * (-.15 + .3 * b), ph=i) if i else p.off()
        H4.go((A4 - 1.75, -2.5, .35 * abs(math.sin(t * 9)) * (g > .9)), t, "laugh" if g > .9 else "" if w else "hold" if 0 else "", hook=True, arm=.9 * g, k=1.2)
        p = mix((A4 + .6, -2.4, 2.4), (A4 - .72, -3.4, .95), g); SK.location = (p[0], p[1], p[2] + 1.6 * math.sin(math.pi * g)) if t > GIVE - .05 else HIDE; SK.scale = (.85,) * 3
        return [shot(A4, 13.6 - .8 * ease(t, GIVE, 1), 2.6 + shake(t, WAIT, .16) + shake(t, GIVE + .35, .1), 3.6, FULL, ("dots", "FFE3A6", "FFC861") if not w else ("burst",) if g < .5 else ("dots", "D3F7E9", "8FE3C4"), c=(A4, -1.2, 3.2), hh=(A4 - 1.75, -2.6, 2.9), n=(A4 + 2.3, -2.0, 2.6))]
    if t < JOIN - .1:
        SE5.put(t, 3.2, 1.9); SH5.put((A5 + .25 * math.sin(t * 3), .6, .4), t, "shock", .9, .2)
        for i, c in enumerate(CL5): c.location = (A5 + (-2.4, .2, 2.6)[i] + .2 * math.sin(t * 2 + i), 2.5, 7.6 + .3 * (i % 2)); c.scale = (1.9,) * 3
        for i, b in enumerate(BT): f = int((t - CUT[5]) * 6 + i * 2) % 4; setp(b, (A5 + (-2.1, 2.2)[i], -1.0, 5.6) if f < 2 else HIDE, .95)
        dosplash(SP5, t, CUT[5] + .45, (A5 - .4, -2.4, .5))
        return [shot(A5, 14.4, 2.9 + .12 * math.sin(t * 21), 3.8, FULL, ("gloom", "7C88C4", "3E4680"), s=(A5, -.5, 2))]
    if t < CUT[6]:
        CP5.go((B5 + 1.75, -.3, 0), t, "", hook=False, arm=.9, k=1.35)
        for i, p in enumerate(N5): u = ease(t, JOIN - .1 + .16 * i, .45); p.go((B5 - 6 * (1 - u) + (.35, -.95, -2.0, -1.6)[i], (-1.7, -2.6, -1.6, .2)[i] , .35 * abs(math.sin(t * 9 + i * 1.3))), t, "laugh" if i % 2 == 0 else "", arm=1, k=1.15, ph=i)
        return [shot(B5, 13.8, 2.7, 3.7, FULL, ("dots", "D3F7E9", "8FE3C4"), a=(B5 - 1.9, -1.6, 3.0), b=(B5 + .55, -1.6, 3.0), c=(B5 + 1.95, -.4, 3.5))]
    g = back(t, PROM - .1, .28) if t > PROM - .1 else 0; CP6.go((A6, .2, .9), t, "laugh" if g else "", hook=False, arm=1 if g else .1, k=1.3); SC6.put((A6, -.35, 5.35), 1.05 * g) if g else None
    for i, p in enumerate([H6] + P6): j = abs(math.sin(t * 8 + i * 1.4)); p.go((A6 + (-1.9, 1.9, -1.0, 1.0)[i], (-1.3, -1.3, -4.2, -4.2)[i], .4 * j * (g > 0)), t, "laugh" if g else "", hook=i == 0, arm=1 if g else .2, k=1.15 if i < 2 else .9, ph=i)
    drop_coins(SR6, A6, t, PROM - .3) if g else None
    return [shot(A6, 14.2 - .6 * ease(t, CUT[6], 2), 2.9 + shake(t, PROM, .15), 3.8, FULL, ("dots", "BFE9FF", "6CC3F5") if not g else ("burst",), c=(A6, -.2, 3.9), **(SC6.rows() if g else {}))]
run(update)
