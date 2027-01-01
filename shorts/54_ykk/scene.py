"""チャックのYKK：巨大チャック → 3文字は日本の会社 → 昔の社名 → 2.5倍の大勝負 → 機械を超える → 材料から自分たちで → 世界で戦う"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../common"))
from comic_daily import *
Z0 = Zipper(); T0 = Tab()
A1 = 200; floor(A1, "FFE9C7"); BK = [Block(c, k) for c, k in (("Y", "FF5A5F"), ("K", "3A86FF"), ("K", "2EC4B6"))]; SUN = cyl(3.0, .2, HIDE, M("FF3B3B"), rot=(math.pi / 2, 0, 0), v=64); CW = Crowd(10)
A2 = 400; floor(A2, "E9DDF7"); FL = [Flip(a, b, s, 4.6, 1.5, ca, "FFF6DC", "FFFFFF") for a, b, s, ca in (("Y", "吉田", 1.15, "FF5A5F"), ("K", "工業", 1.15, "3A86FF"), ("K", "株式会社", 1.05, "2EC4B6"))]; T2 = Tab()
A3 = 600; floor(A3, "DCEBF5"); F3 = Filler("D8324A", True); B3 = Shock(3)
S1 = [box((1.9, 1.2, .36), HIDE, M("6FCB8A" if i % 2 else "D6F5DE"), bevel=.04) for i in range(4)]; S2 = [box((1.9, 1.2, .36), HIDE, M("FFD23F" if i % 2 else "FFF0A8"), bevel=.04) for i in range(10)]
A4 = 800; floor(A4, "E8F0DA"); F4 = Filler("D8324A"); N4 = Filler("3E7BD6", True); B4 = Shock(3); LN = empty(); torus(.62, .09, (0, 0, 0), M("2A2438"), LN); cyl(.1, .9, (.72, 0, -.72), M("7A4A2A"), LN, rot=(0, -math.pi / 4, 0))
A5 = 1000; floor(A5, "FFE3EA"); J5 = Jelly("9AA6BD", "D5DCE8"); M5 = Filler("3E7BD6"); T5 = Tab(); AR = [prism([(-.5, -.18), (.15, -.18), (.15, -.45), (.7, 0), (.15, .45), (.15, .18), (-.5, .18)][::-1], .2, HIDE, M("FF9A00")) for _ in (0, 1)]; W5 = [Shock(i, False) for i in (0, 1, 2)]
A6 = 1200; floor(A6, "FFE9C7"); GL = empty(); ball(2.3, (0, 0, 0), M("5BB8F5"), GL, seg=48); [ball(r, p, M("5CC46B"), GL, (1, .5, .8), 24) for r, p in ((1.0, (-.9, -1.75, .7)), (.8, (1.1, -1.75, -.1)), (.7, (-.4, -1.95, -1.0)), (.6, (.7, -1.6, 1.3)))]; T6 = Tab(); cr = crown(T6.b, (0, 0, 3.4), 1.3); CW6 = Crowd(14); Z6 = Zipper(30)
def off(): gone(T0, SUN, BK, FL, T2, F3, B3, S1, S2, F4, N4, B4, LN, J5, M5, T5, AR, W5, GL, T6); Z0.off(); Z6.off(); CW.put([], 0); CW6.put([], 0)
ZIP = tm(0, 1.05); JP = tm(1, 1.25); FLP = [tm(2, v) for v in (.2, 1.1, 1.65)]; HEAD = tm(2, 2.1); BUY = tm(3, 1.1); USE = tm(4, 1); STUDY = tm(4, 2); NEW = tm(4, 3.1)
MAT = CUT[5] - .15; SELF = tm(5, 1); QUAL = tm(5, 2.05); GRIP = tm(6, 1); WORLD = tm(6, 2.05); CLOSE = END - .75; LOOP = END - .25
events(zip=ZIP, jp=JP, f0=FLP[0], f1=FLP[1], f2=FLP[2], head=HEAD, buy=BUY, use=USE, study=STUDY, new=NEW, mat=MAT, self=SELF, qual=QUAL, grip=GRIP, world=WORLD, close=CLOSE, loop=LOOP)
def hook(t):
    d = ease(t, ZIP, .22) if t > ZIP else 0; u = ease(t, ZIP + .95, .3); zs = 3.4 - 2.9 * d + 1.3 * u; Z0.put(0, .4, zs + 1.0, .5 + .12 * math.sin(t * 20) * (d > 0) * (1 - u)); n = d > 0 and u < .5
    T0.put((0, -.35, zs - 1.9), t, "shock" if n else "", 1.25, arm=.9 if n else .4, rot=.07 * math.sin(t * (30 if n else 5)), sq=bounce(t, ZIP + .2, .2))
    return [shot(0, 14.0 - .8 * ease(t, 0, CUT[1]), 2.6 + shake(t, ZIP + .2, .2), 2.9, FULL, ("burst",), t=(0, -.6, zs + 1.5))]
def update(t):
    off()
    if t < CUT[1] or t >= LOOP: return hook(t if t < CUT[1] else 0)
    if t < CUT[2]:
        g = back(t, JP, .3) if t > JP else 0
        for i, b in enumerate(BK): a = CUT[1] + .05 + .16 * i; b.put((A1 + (i - 1) * 2.1, -.6, 6 * (1 - ease(t, a, .18)) + .5 * abs(math.sin(t * 8 + i)) * (g > 0)), t, "", 1.0, arm=min(1, g), sq=bounce(t, a + .18), ph=i)
        if g: SUN.location = (A1, 2.2, 3.1); SUN.scale = (g, g, 1)
        CW.put([(A1 + (i % 5 - 2) * 1.3 + .5 * (i // 5) + (8 if i % 5 > 1 else -8) * (1 - ease(t, JP + .1 + .03 * i, .35)), -2.6 - 1.0 * (i // 5)) for i in range(10)], t, 1.0, .35, 9)
        return [shot(A1, 14.2, 2.75 + shake(t, JP, .1), 3.8, FULL, ("dots", "FFFFFF", "FFD9DC") if g else ("dots",), m=(A1, -.6, 5))]
    if t < CUT[3]:
        for i, f in enumerate(FL): f.put((A2, .3, 5.6 - 1.85 * i), ease(t, FLP[i], .3), 1 + .12 * math.exp(-8 * max(0, t - FLP[i] - .3)) * (t > FLP[i] + .3))
        h = t > HEAD; T2.put((A2 + 2.3, -2.6, 0), t, "" if h else "shock" if t > FLP[0] else "", .72, arm=1 if h else .2, rot=-.08)
        return [shot(A2, 14.2, 2.95, 3.6, FULL, ("burst",) if h else ("dots", "E3DAF7", "B9A5E8"), **{f"r{i}": (A2, .1, 5.6 - 1.85 * i) for i in range(3)})]
    if t < CUT[4]:
        if t < BUY - .1:
            g = ease(t, CUT[3] + .3, .35); F3.put((A3 + .3, 1.6, 6.5 * (1 - g)), t, "grin", 1.22, abs(math.sin(t * 7)), bounce(t, CUT[3] + .65)); B3.go((A3 - 1.5, -2.6, .5 * hop(t, CUT[3] + .65)), t, "shock" if g > .9 else "", arm=1 if g > .9 else 0, k=1.1, rot=-.1 * (g > .9))
            return [shot(A3, 14.4, 3.0 + shake(t, CUT[3] + .65, .18), 3.4, FULL, ("burst", "FF9B8A", "FF6B5E") if g > .9 else ("dots",), b=(A3 - 1.5, -2.6, 2.9), m=(A3 + .3, .5, 7))]
        for i, o in enumerate(S1): a = BUY + .04 * i; o.location = (A3 - 1.9, 0, .2 + .38 * i + 7 * (1 - ease(t, a, .15)))
        for i, o in enumerate(S2): a = BUY + .25 + .075 * i; o.location = (A3 + 1.75, 0, .2 + .38 * i + 8 * (1 - ease(t, a, .15)))
        n = t > BUY + 1.0; B3.go((A3 - .1, -2.0, .15 * abs(math.sin(t * 12)) * n), t, "shock" if n else "", arm=1 if n else 0, k=1.15)
        return [shot(A3, 14.2, 2.75 + shake(t, BUY + 1.0, .15), 3.6, FULL, ("burst",) if n else ("dots", "FFE3A6", "FFC861"), a=(A3 - 1.9, 0, 1.75), c=(A3 + 1.75, 0, 4.1))]
    if t < CUT[5]:
        if t < NEW:
            s = t > STUDY; F4.put((A4 + .7, 1.0, 0), t, "shock" if s else "", 1.02, 0 if s else abs(math.sin(t * 9)), .03 * abs(math.sin(t * 9))); B4.go((A4 - 1.75, -1.7, 0), t, "angry" if s else "", arm=0, k=1.3)
            LN.location = (A4 + .2 + .7 * math.sin(t * 5), -1.6, 3.9 + .35 * math.cos(t * 6)) if s else HIDE; LN.scale = (1.5,) * 3
            return [shot(A4, 14.0 - 1.4 * ease(t, STUDY, .5), 2.85, 3.6, FULL, ("speed", "D9C9FF", "FFFFFF", "A78BEA") if s else ("dots", "E4F7C9", "B5E08A"), m=(A4 + .7, 0, 6))]
        g = back(t, NEW, .35); N4.put((A4 - .5, 1.3, -6 * (1 - g)), t, "grin", 1.25, abs(math.sin(t * 12)), .05 * abs(math.sin(t * 12))); F4.put((A4 + 2.35, -1.6, 0), t, "shock", .5, 0, 0, .08 * math.sin(t * 30)); B4.go((A4 - 2.1, -2.6, .4 * abs(math.sin(t * 9))), t, "", arm=1, k=1.05)
        return [shot(A4, 14.6, 3.05 + shake(t, NEW + .2, .18), 3.4, FULL, ("burst", "A5F0E0", "5AD6C0"), m=(A4 - .5, 0, 7.2))]
    if t < CUT[6]:
        p = [back(t, MAT + .3 * i, .28) if t > MAT + .3 * i else 0 for i in range(3)]; q = t > QUAL; h = .3 * abs(math.sin(t * 9)) * q
        if p[0]: J5.put((A5 - 2.25, .2, 3.3 + h), t, "", .95 * p[0], arm=q)
        if p[1]: M5.put((A5, .6, 3.15), t, "", .46 * p[1], abs(math.sin(t * 9)))
        if p[2]: T5.put((A5 + 2.25, .2, 3.3 + h), t, "", .72 * p[2], arm=q)
        for i, a in enumerate(AR): a.location = (A5 + (-1.1, 1.15)[i] + .08 * math.sin(t * 9), -.3, 4.3) if p[i + 1] else HIDE; a.scale = (.55,) * 3
        for i, w in enumerate(W5): a = SELF + .08 * i; w.go((A5 + (i - 1) * 2.1, -.9, -4 * (1 - ease(t, a, .2)) + .12 * abs(math.sin(t * 8 + i))), t, "", arm=1, k=1.1) if t > a else None
        return [shot(A5, 14.0, 2.9, 3.5, FULL, ("burst",) if q else ("dots", "FFE3A6", "FFC861"), a=(A5 - 2.25, 0, 5.6), b=(A5, 0, 6.1), c=(A5 + 2.25, 0, 5.7))]
    w = t > WORLD; g = ease(t, GRIP, .5); GL.location = (A6, .8, 1.5 - 5 * (1 - ease(t, WORLD - .15, .3))); GL.rotation_euler = (0, 0, .25 * math.sin(t * 2)); k = .32 + .5 * g + (.16 * back(t, WORLD, .3) if w else 0)
    T6.put((A6, .3 if not w else .8, 3.65 * ease(t, WORLD - .15, .3)), t, "grin" if t > GRIP and not w else "", k, arm=1 if w else .5 * g, sq=bounce(t, WORLD + .15)); cr.location.z = 3.4 if w else -60
    CW6.put([(A6 + (i % 7 - 3) * .95 + (8 if i % 7 > 2 else -8) * (1 - ease(t, WORLD + .02 * i, .3)), -2.4 - .9 * (i // 7)) for i in range(14) if w], t, 1.0, .4, 10)
    if t > CLOSE: u = (t - CLOSE) / .45; Z6.put(A6, -9.3, .4 + 5.6 * min(1, u), 1.3, .42, .2)
    r = ease(t, GRIP + .3, WORLD - GRIP - .3); return [shot(A6, 7.4 + 6.8 * r, 1.15 + 1.6 * r + shake(t, WORLD + .1, .14), 3.2, FULL, ("burst",) if w else ("dots", "D6F0FF", "9CD8FF"), t=(A6, 0, 3.9 * k))]
run(update)
