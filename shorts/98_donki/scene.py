"""ドンキ：天井まで積まれた商品がぐらぐら → 倉庫で泣く売れ残りくん → 困るメーカー → 店員がまとめて買い取る → 棚は6対4 → お客さんが宝さがし → 売れ残りくんが主役に → 冒頭へ"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../common"))
from comic_zaiko import *
import comic_market
class NoFace:
    """お客さんの後ろに隠れるので、店の顔は作らない"""
    def __init__(s, *a): pass
    def set(s, *a): pass
CO = ("FF7A7A", "7CC6F7", "9BE07A", "FFB25E", "C79BFF", "FF9BC8")
floor(0, "FFE08A"); P0 = Shock(3)
L0 = [[Cabbage(), Ure("7CC6F7", "激安", 0), Bread(), Gift("FF5A8A"), Ure("9BE07A", "激安", 0)], [Ure("FFB25E", "激安", 0), Beans(), Ure("C79BFF", "激安", 0), Curry("カレー", "FF9A4D", .45), Fish()]]
R0 = [Sign("激安", .7, 1.9, 1.0, c, "D8324A") for c in ("FFD23F", "FFFFFF")]
A1 = 200; floor(A1, "59628C"); N1 = rack(A1, 3, 4, 2.1, 1.85, .2, "6B7394", 2.6); S1 = [Ure(c, l, l != "在庫") for c, l in zip(("C99A62", "B98A5A", "D9A05B", "A87F55", "C99A62", "D9A05B", "B98A5A", "C99A62", "A87F55"), ("在庫", "訳あり", "在庫") * 3)]; U1 = Ure("E8B06A", "売れ残り", size=.36)
A2 = 400; floor(A2, "C9CEE6"); F2 = Factory("7CD9FF", "2F7FD8"); S2 = [Ure(("D9A05B", "C99A62", "E8B06A")[i % 3], "売れ残り", size=.36) for i in range(4)]; O2 = [Ure(("B7A6D9", "9FB3C9", "C7A6B9")[i % 3], "旧型", size=.52) for i in range(4)]
A3 = 600; floor(A3, "FFE3A6"); F3 = Factory("7CD9FF", "2F7FD8"); H3 = Shock(0, "FF7A1A"); K3 = [Ure(c, "訳あり") for c in ("D9A05B", "C99A62", "E8B06A", "B7A6D9", "9FB3C9")]; C3 = [coin(1.1) for _ in range(9)]
A4 = 800; floor(A4, "FFE9B8"); N4 = rack(A4, 2, 5, 2.25, 1.55, .2); S4 = [product(c) for c in CO] + [Ure(c, "訳あり") for c in ("E8B06A", "D9A05B", "E8B06A", "D9A05B")]
A5 = 1000; floor(A5, "FFE08A"); _sf = comic_market.SFace; comic_market.SFace = NoFace; H5 = House("激安の店", "FFF3DC", "FF7A1A", .68); comic_market.SFace = _sf; C5 = [Shock(i) for i in (1, 5, 2)]; U5 = Ure("E8B06A", "訳あり"); E5 = [heart(.3) for _ in range(8)]
A6 = 1200; floor(A6, "FFF0C9"); U6 = Ure("E8B06A", "訳あり"); K6 = crown(U6.b, (.1, 0, 1.95), 1.15); H6 = Shock(0, "FF7A1A"); F6 = Factory("7CD9FF", "2F7FD8"); cyl(1.35, 1.3, (A6, -.3, .65), M("FF5A5F"), None, .08); E6 = [heart(.32) for _ in range(10)]
ALL = [P0, L0, R0, S1, U1, F2, S2, O2, F3, H3, K3, C3, S4, H5, C5, U5, E5, U6, H6, F6, E6]
WHY = tm(0, 1); CRY = tm(1, 1) + .5; OLD = tm(2, 1); KOMA = tm(2, 2); HERO = tm(3, 0); BUY = tm(3, 1); SIX = tm(4, 1); FOUR = tm(4, 2); RUN = tm(5, 0); AGAIN = tm(5, 1); HELP = tm(6, 0); WIN = tm(6, 1); LOOP = END - .3
events(why=WHY, cry=CRY, old=OLD, koma=KOMA, hero=HERO, buy=BUY, six=SIX, four=FOUR, run=RUN, again=AGAIN, help=HELP, win=WIN, loop=LOOP)
def hook(t):
    g = ease(t, WHY - .1, .25); P0.go((0, -2.2, .3 * abs(math.sin(t * 9)) * g), t, "shock", k=1.25, arm=1 if g else .3, sq=bounce(t, WHY, .1))
    for j, L in enumerate(L0):
        q = (-1, 1)[j]; a = (.05 + .13 * g) * math.sin(t * (3 + 5 * g) + j * 2)
        for i, o in enumerate(L): z = i * 1.5; o.put((q * 2.15 + a * (z / 3.2) ** 1.6, .2 - .1 * (i % 2), z), t, "shock" if g and i > 2 else "", k=.78, rot=a * .5 + .04 * (-1) ** i, ph=i, bob=.3, arm=g * (i > 2))
        R0[j].put((q * 1.15, -1.2, 4.15 + .25 * j), .85, .12 * q + .1 * math.sin(t * 7 + j))
    return [shot(0, 14.0 - .6 * ease(t, 0, WHY + .6), 2.75 + shake(t, WHY, .16), 3.9, FULL, ("burst",))]
def update(t):
    gone(*ALL)
    if t < CUT[1] or t >= LOOP: return hook(t if t < CUT[1] else 0)
    if t < CUT[2]:
        for i, o in enumerate(S1): x, y, z = N1[i]; o.put((x, y - .1, z), t, "sad", k=.72, ph=i, bob=.2)
        g = t > CRY; z = ease(t, CUT[1], 2.2); U1.put((A1, -2.0, 0), t, "sad", cry=True, k=1.55 * back(t, CUT[1] + .05, .3), rot=.03 * math.sin(t * 14), sq=.04 * abs(math.sin(t * 6)))
        return [shot(A1, 14.6 - 3.4 * z, 3.2 - 1.0 * z, 4.0, FULL, ("gloom",))]
    if t < CUT[3]:
        g = t > KOMA; F2.put((A2, -1.6, 0), t, "sad" if not g else "shock", k=1.3 * (1 + .03 * g * math.sin(t * 30)), arm=.9 if g else .1, rot=.03 * math.sin(t * 30) * g, sq=bounce(t, KOMA, .12))
        for L, a, q in ((S2, CUT[2] + .15, -1), (O2, OLD + .1, 1)):
            for i, o in enumerate(L):
                b = a + .22 * i; d = cl((t - b) / .2)
                if d > 0: o.put((A2 + q * (2.3 + .1 * (i % 2)), -.2, 1.5 * i + 7 * (1 - d)), t, "sad", k=.8, rot=.05 * (-1) ** i + .02 * math.sin(t * 20 + i) * g, sq=bounce(t, b + .2, .14), bob=.2)
        return [shot(A2, 14.2, 2.9 + shake(t, KOMA, .16), 3.9, FULL, ("dots", "D5D9F2", "A9B2DE") if not g else ("gloom",))]
    if t < CUT[4]:
        u = back(t, CUT[3] + .05, .35); g = t > BUY; H3.go((A3 - 2.0 - 4 * (1 - min(1, u)), -1.5, .25 * abs(math.sin(t * 8)) * g), t, "laugh" if g else "", k=1.35, arm=1); F3.put((A3 + 1.75, -1.2, .2 * abs(math.sin(t * 9)) * g), t, "" if g else "sad", k=1.2, arm=1 if g else .1)
        for i, o in enumerate(K3):
            b = BUY + .16 * i; f = ease(t, b, .45); p0, p1 = (A3 + 1.9 + (i % 2 - .5) * 1.0, .4, 2.6 + 1.2 * (i // 2)), (A3 + (-.55, .05, -.55, .05, -.25)[i] - .2, -.1 - .3 * (i % 2), (0, .0, 1.5, 1.5, 3.0)[i])
            x, y, z = mix(p0, p1, f); o.put((x, y, z + 2.0 * math.sin(math.pi * f)), t, "shock" if 0 < f < 1 else ("" if f else "sad"), k=.78, rot=-6.283 * f * (f < 1), arm=f, sq=bounce(t, b + .45, .12), ph=i, bob=.3)
        for i, c in enumerate(C3):
            v = ease(t, BUY + .2 + .09 * i, .5)
            if 0 < v < 1: put(c, (A3 - 1.6 + 3.3 * v, -2.4, 2.2 + 2.6 * math.sin(math.pi * v)), 1.1, 0, t * 9)
        return [shot(A3, 14.2, 2.85 + shake(t, BUY, .12), 3.9, FULL, ("speed",) if not g else ("burst",))]
    if t < CUT[5]:
        for i, o in enumerate(S4):
            b = (CUT[4] + .25 + .12 * i) if i < 6 else FOUR + .12 * (i - 6); u = back(t, b, .22) if t > b else 0
            if u > 0: x, y, z = N4[i]; o.put((x, y, z), t, "grin" if i > 5 and t > FOUR + .5 else "", k=.66 * u, ph=i, arm=.6 if i > 5 else 0, rot=.06 * math.sin(t * 12 + i) * (i > 5), bob=.4)
        return [shot(A4, 15.8, 3.3 + shake(t, FOUR, .1), 4.2, FULL, ("dots", "D9F5EC", "8FE0C8") if t < FOUR else ("burst",), a=(A4 - 2.3, -.5, N4[2][2] + .7), b=(A4 - 2.3, -.5, N4[7][2] + 1.5))]
    if t < CUT[6]:
        g = t > AGAIN; H5.put((A5, 1.0, 0), t, "" if g else "grin", op=.0, k=1.3, sq=.05 * math.sin(t * 9) * g + bounce(t, CUT[5] + .05, .1))
        for i, p in enumerate(C5): q = ease(t, CUT[5] + .12 * i, .9); p.go((A5 + (i - 1) * 2.1 + 5 * (1 - q) * (1, 1, 1)[i], -2.2 - .2 * (i == 1), .35 * abs(math.sin(t * 9 + i))), t, "laugh" if g else "", k=1.05, arm=1 if g or q < 1 else .3, ph=i)
        d = back(t, tm(5, .45), .3); U5.put((A5, -2.55, 2.75 + .35 * abs(math.sin(t * 9 + 1))), t, "", k=.8 * d if t > tm(5, .45) else .001, arm=1, rot=.08 * math.sin(t * 10))
        if g:
            for i, h in enumerate(E5): u = ((t - AGAIN) * .8 - i / 9); put(h, (A5 + (i % 4 - 1.5) * 1.6, -2.6, 2.6 + 3.6 * (u % 1)), 1.3 * math.sin(math.pi * (u % 1))) if u > 0 else None
        return [shot(A5, 14.2, 2.85 + shake(t, AGAIN, .1), 3.9, FULL, ("dots", "FFF0C4", "FFD88A") if not g else ("burst",))]
    g = t > WIN; U6.put((A6, -.9, 1.3 + .3 * abs(math.sin(t * 8)) * g), t, "", k=1.45, arm=1 if g else .2, rot=.05 * math.sin(t * 9) * g, sq=bounce(t, WIN + .05, .16)); K6.location.z = 1.95 + 6 * (1 - cl((t - WIN + .15) / .2))
    for o, q, m in ((H6, -1, 1), (F6, 1, 0)):
        u = back(t, HELP + .1 + .12 * m, .35); l = (A6 + q * (2.15 + 3 * (1 - min(1, u))), -1.9, .2 * abs(math.sin(t * 9 + m)) * g)
        o.go(l, t, "laugh" if g else "", k=1.15, arm=1) if m else o.put(l, t, "", k=.8, arm=1)
    if g:
        for i, h in enumerate(E6): u = (t - WIN) * .9 - i / 11; put(h, (A6 + (i % 5 - 2) * 1.35, -1.6, 2.6 + 4 * (u % 1)), 1.3 * math.sin(math.pi * (u % 1))) if u > 0 else None
    return [shot(A6, 14.0, 2.85 + shake(t, WIN, .16), 3.9, FULL, ("dots", "FFF0C4", "FFD88A") if not g else ("burst",))]
crisp(); run(update)
