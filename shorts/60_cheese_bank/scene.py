"""チーズ銀行：金庫がドーンと開くとチーズ → 預かる銀行 → 寝かせて貫禄 → 支払いに追われる → チーズとお金を交換 → 返せなければ売る → 眠る間にお金"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../common"))
from comic_story import *
mc = [mini_cheese(), mini_cheese("F5C665", "C98235")]; bl = lambda n: [bill(None, 1) for _ in range(n)]
# 0 金庫
V0 = Vault(0); floor(0, "C9D6EA"); IN0 = [inst(mc[i % 2]) for i in range(12)]; FL0 = [inst(mc[i % 2]) for i in range(16)]; C0 = Cheese()
# 1 預かる銀行
A1 = 200; floor(A1, "FFE9C0"); S1 = Shop("F4F7FF", "3A6FD8", "銀行", "3A6FD8", "FFFFFF", .95); W1 = worker(1); C1 = Cheese(); B1 = bl(3)
# 2 寝かせる
A2 = 400; floor(A2, "D9B98C"); scenery(A2, "8A5A3A"); [box((15, 1.6, .22), (A2, 3.4, z), M("5E3A24"), bevel=.03) for z in (1.0, 2.9, 4.8, 6.7)]; SH2 = [inst(mc[i % 2]) for i in range(24)]
C2 = Cheese(); D2 = Cheese(True)
for i, o in enumerate(SH2): at3(o, (A2 - 4.1 + 1.65 * (i % 6), 3.0, 1.12 + 1.9 * (i // 6)), 1.35)
# 3 支払い
A3 = 600; floor(A3, "B8BEDF"); P3 = worker(1); K3 = Pack(); E3 = Shock(4); B3 = bl(6); C3 = Cheese()
# 4 交換
A4 = 800; V4 = Vault(A4, 3.0, "A7D3C4"); floor(A4, "CDEBDD"); C4 = Cheese(); P4 = worker(1); B4 = [box((1.9, .9, .34), HIDE, M("6FCB8A"), None, .05) for _ in range(8)]; BD4 = [box((.5, .94, .36), (0, 0, 0), M("FFF3C0"), b, .02) for b in B4]
IN4 = [inst(mc[i % 2]) for i in range(8)]
# 5 売る
A5 = 1000; floor(A5, "E5D5F2"); S5 = Shop("F4F7FF", "3A6FD8", "銀行", "3A6FD8", "FFFFFF", .95); C5 = Cheese(); P5 = worker(1); SG5 = Sign("売ります", .62, 2.9, .95, "FF3B3B", "FFFFFF"); R5 = Rain(10)
# 6 眠る間に
A6 = 1200; floor(A6, "4B4F8E"); scenery(A6, "2C2F63"); C6 = Cheese(True); R6 = Rain(18); bed = empty((A6, 0, 0)); box((4.4, 2.2, .7), (0, 0, .45), M("7A4A9E"), bed, .15); box((4.4, .4, 2.6), (0, 1.2, 1.3), M("5B3580"), bed, .15); P6 = worker(1)
def off(): gone(IN0, FL0, C0, S1, W1, C1, B1, C2, D2, P3, K3, E3, B3, C3, C4, P4, B4, IN4, S5, C5, P5, SG5, R5, C6, R6, P6)
OPEN = .28; ALL = tm(0, 2); LEND = tm(1, 2); ONE = tm(2, 2); TWO = tm(2, 2.4); PAY = tm(3, 1); WAIT = tm(3, 1.55); DEPO = tm(4, 1); SEV = tm(4, 2); FIRST = tm(4, 2.62); FAIL = tm(5, .3); SELL = tm(5, 1.5); ASSET = tm(6, .2); SLEEP = tm(6, 1); MONEY = tm(6, 2); LOOP = END - .25
events(open=OPEN, all=ALL, lend=LEND, one=ONE, two=TWO, pay=PAY, wait=WAIT, depo=DEPO, sev=SEV, first=FIRST, fail=FAIL, sell=SELL, asset=ASSET, sleep=SLEEP, money=MONEY, loop=LOOP)
def pyramid(L, x, z0, k=1.15, y=1.35):
    """金庫の丸い口の中に積む"""
    rows = (4, 4, 3, 2); i = 0
    for r, n in enumerate(rows):
        for j in range(n):
            if i < len(L): at3(L[i], (x + (j - (n - 1) / 2) * 1.08 * k, y - .1 * (r == 0), z0 + r * .92 * k), k); i += 1
def hook(t):
    a = back(t, OPEN, .4) if t > OPEN else 0; V0.put(t, a, "grin" if t < OPEN else "", 5 * ease(t, -.1, .4))
    if t > OPEN - .05: pyramid(IN0, 0, 1.0)
    for i, o in enumerate(FL0):
        u = t - OPEN - .12 - .09 * i
        if u > 0: q, r = fly(t, OPEN + .12 + .09 * i, (.3 * math.sin(i * 2.1), .9, 3.2), (3.1 * math.sin(i * 2.4), -3.6, 4.6 + 1.5 * math.cos(i * 1.7)), 10, 7); at3(o, q, 1.25, r)
    if t > ALL - .1: z = back(t, ALL - .1, .3); C0.put((.2, -2.6, .1), t, "", 1.45 * z, arm=1, sq=bounce(t, ALL + .1, .2))
    return [shot(0, 13.6 - 1.2 * ease(t, OPEN, .5), 2.9 + shake(t, OPEN, .22) + shake(t, ALL, .12), 3.4, FULL, ("burst",), v=(0, 1, 3))]
def update(t):
    off()
    if t < CUT[1] or t >= LOOP: return hook(t if t < CUT[1] else 0)
    if t < CUT[2]:
        S1.put((A1 + .9, .6, 0), t, "", 1.22, sq=.04 * abs(math.sin(t * 7))); e = ease(t, tm(1, 1), .7); g = ease(t, LEND - .05, .5)
        W1.go((A1 - 1.9, -1.8, 0), t, "laugh" if g > .6 else "", arm=1, k=1.15); C1.put((A1 - 1.9 + 2.6 * e, -1.9, 3.1 - 2.9 * e + 1.3 * math.sin(math.pi * e)), t, "", .78, arm=1)
        for i, b in enumerate(B1): u = cl(g * 1.3 - .12 * i); at3(b, (A1 + 1.6 - (3.9 - .45 * i) * u, -2.6, 1.6 + 1.5 * math.sin(math.pi * u) + (2.2 + .45 * i) * u) if g > 0 else HIDE, 1.15, .2 * math.sin(t * 6 + i))
        return [shot(A1, 14.2, 2.9 + shake(t, LEND, .08), 3.8, FULL, ("dots",) if t < LEND else ("burst", "BFF0D0", "8BE0AA"), s=(A1 + .9, -.5, 5.5))]
    if t < CUT[3]:
        o = t > TWO - .08; x = (A2, -1.8, .05)
        if not o: C2.put(x, t, "", 1.35 + .12 * ease(t, ONE, .3), rot=.04 * math.sin(t * 5))
        else: D2.put(x, t, "", 1.65 * back(t, TWO - .08, .3), rot=.05 * math.sin(t * 4), sq=bounce(t, TWO + .1, .2))
        return [shot(A2, 13.8 - 1.6 * ease(t, CUT[2], CUT[3] - CUT[2]), 3.0 + shake(t, TWO, .16), 3.5, FULL, ("dots",), c=(A2, -2.3, 4.2))]
    if t < CUT[4]:
        w = t > WAIT - .1; z = back(t, PAY - .05, .3) if t > PAY - .05 else 0
        P3.go((A3, -1.2, 0), t, "shock" if z else "flat", arm=z and .8, k=1.3, rot=.05 * math.sin(t * 34) if z else 0)
        if z: n = .25 * w * abs(math.sin(t * 12)); K3.put((A3 - 2.05, -2.6, n), t, "grin", .86 * z, arm=1, rot=.1); E3.go((A3 + 2.05, -2.6, n), t, "angry", arm=1, k=.95 * z, rot=-.1)
        for i, b in enumerate(B3): q, r = fly(t, PAY + .12 * i, (A3, -1.4, 2.6), ((-1 if i % 2 else 1) * (2.0 + .4 * i), .4, 6 + .4 * i), 5, 4); at3(b, q if t > PAY + .12 * i else HIDE, .9, r)
        return [shot(A3, 13.6, 2.9 + shake(t, PAY, .1) + shake(t, WAIT, .12), 3.6, FULL, ("gloom",), l=(A3 - 2.0, -2.6, 2.9), r=(A3 + 2.0, -2.6, 2.9))]
    if t < CUT[5]:
        e = ease(t, DEPO, .8); V4.put(t, 1, ""); pyramid(IN4, A4, 1.0); n = sum(t > SEV + .11 * i for i in range(8)); m = SEV - .1
        if t < m: C4.put((A4 - .6 + .6 * e, -2.4 + 3.2 * e, .1 + 1.9 * e + 1.0 * math.sin(math.pi * e)), t, "", 1.25 - .55 * e, arm=1); P4.go((A4 + 1.9, -2.5, 0), t, "", arm=e, k=1.1)
        else:
            C4.put((A4 - 1.55, -2.2, 0), t, "", 1.12); P4.go((A4 + 1.6, -1.0, .5 * abs(math.sin(t * 8)) * (t > FIRST)), t, "laugh" if t > FIRST else "", arm=1, k=.95)
            for i, b in enumerate(B4):
                if i < n: b.location = (A4 + 1.5, -2.6, .2 + .37 * i + 1.2 * (1 - ease(t, SEV + .11 * i, .14)))
                b.hide_render = BD4[i].hide_render = False
        return [shot(A4, 13.8, 2.9 + shake(t, FIRST, .1), 3.6, FULL, ("dots",), c=(A4 - 1.55, -2.5, 3.2), b=(A4 + 1.5, -2.8, 3.6))]
    if t < CUT[6]:
        s = t > SELL - .1; S5.put((A5 + .7, .8, 0), t, "grin" if s else "", 1.15); P5.go((A5 - 2.1 - 3 * ease(t, SELL - .3, .4), -2, 0), t, "shock", arm=.5, k=1.05)
        C5.put((A5 + .5 - .4 * ease(t, SELL - .1, .3), -2.4, .3 * abs(math.sin(t * 8)) * s), t, "shock" if s else "", 1.15 + .15 * s, arm=1 if s else 0)
        if s: SG5.put((A5 + .1, -3.4, 4.55), 1.25 * back(t, SELL - .1, .28), .06 * math.sin(t * 9)); R5.fall(A5, t, SELL + .1, 9)
        return [shot(A5, 13.8, 2.9 + shake(t, SELL, .16), 3.7, FULL, ("dots", "EBDCFF", "C9AEF0") if not s else ("burst",), p=(A5 - 2.1, -2.4, 3.1))]
    w = t > MONEY - .05; C6.put((A6, -.6, .72), t, "", 1.35 + .1 * back(t, MONEY, .3) * w, bob=.4, rot=.04 * math.sin(t * 2.5))
    if SLEEP - .1 < t:
        for e in C6.f.f.eyes: e.scale = (1.3, .5, .16)
    if w: R6.fall(A6, t, MONEY - .2, 9, 1.35); P6.go((A6 + 2.0, -2.9, .5 * abs(math.sin(t * 9))), t, "laugh", arm=1, k=.9)
    return [shot(A6, 13.2, 2.9 + shake(t, MONEY, .14), 3.6, FULL, ("dots",), c=(A6, -1, 4.4))]
run(update)
