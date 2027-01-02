"""牛タン：仙台名物の看板を持つ牛タン → 空港に外国から到着 → 1頭に1本で行列に足りない → なんで仙台？ → 料理人の塩と炭火 → 生まれたのは食べ方 → 名物の王冠"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../common"))
from comic_trip import *
# 0
floor(0, "FFE3A6"); T0 = Tan(); C0 = Cow(); F0 = Flip("仙台名物", "仙台の牛?", .46, 2.3, .9, "FF3B3B", "4B5488", "FFFFFF", "FFFFFF")
# 1
A1 = 200; floor(A1, "C9D4E8"); J1 = Jet("E0583C"); T1 = [Tan() for _ in range(3)]; K1 = [Case(c) for c in ("3A86FF", "2FA36B", "FFB400")]; S1 = Sign("到着", .75, 2.2, 1.1, "3A86FF", "FFFFFF"); L1 = [cloud() for _ in range(3)]
# 2
A2 = 400; floor(A2, "BFE3A8"); C2 = Cow(); T2 = Tan(); S2 = Sign("1本だけ", .55, 2.5, .9, "FF3B3B", "FFFFFF"); P2 = [Shock(i) for i in range(5)]
# 3
A3 = 600; floor(A3, "E9DCF7"); T3 = Tan(); P3 = Shock(1); S3 = Sign("仙台", .9, 2.6, 1.3, "2FA36B", "FFFFFF")
# 4
A4 = 800; floor(A4, "E8C79A"); H4 = Shock(3); hat(H4); G4 = Grill(False); T4 = Tan(); T4g = Tan(True); R4 = Rain(16, lambda k: ball(.1, HIDE, M("FFFFFF"), None, seg=10)); B4 = Shop("FFE9C7", "C2261C", "牛タン", "FFFFFF", "C2261C", .78); S4 = Sign("1948年\nごろ", .58, 2.5, 1.7, "7C5A3A", "FFFFFF"); M4 = [Flame() for _ in range(3)]
# 5
A5 = 1000; floor(A5, "FFD9A6"); C5 = Cow(); G5 = Grill(); T5 = Tan(True); F5 = Flip("牛", "食べ方", .95, 2.6, 1.4, "5A6BD8", "FFD23F", "FFFFFF"); U5 = steam_(5); I5 = Rice()
# 6
A6 = 1200; floor(A6, "FFE3A6"); G6 = Grill(False); T6 = Tan(True); crown(T6.b, (0, 0, 3.2), 1.0); I6 = Rice(); P6 = [Shock(i) for i in (0, 2, 4)]; R6 = Rain(12); S6 = Sign("名物", .8, 2.2, 1.1, "FF3B3B", "FFFFFF"); H6 = Shock(3); hat(H6)
def off():
    gone(T0, C0, F0, J1, T1, K1, S1, L1, C2, T2, S2, P2, T3, P3, S3, H4, S4, G4, T4, T4g, R4, B4, M4, C5, G5, T5, F5, I5, G6, T6, I6, P6, R6, S6, H6); [setattr(u, "location", HIDE) for u in U5]
REAL = tm(0, 1); FL = tm(0, 2.35); FROM = tm(1, 1); ABR = tm(1, 2); ONE = tm(2, 1); FEW = tm(2, 2); LACK = tm(2, 3); WHY = tm(3, 1); CHEF = tm(4, 1); SALT = tm(4, 2); OPEN = tm(4, 2.62); SAID = tm(4, 3); NOT = tm(5, 1); EAT = tm(5, 2); MAKE = tm(6, 1); LOOP = END - .3
events(real=REAL, fl=FL, frm=FROM, abr=ABR, one=ONE, few=FEW, lack=LACK, why=WHY, chef=CHEF, salt=SALT, open=OPEN, said=SAID, no=NOT, eat=EAT, make=MAKE, loop=LOOP)
def hook(t):
    f = t > FL; n = t > REAL
    T0.put((-1.05, -1.5, 0), t, "shock" if n else "", 1.4, arm=1 if f else .35 + .25 * (math.sin(t * 9) > 0), sq=bounce(t, FL, .2) if f else bounce(t, .1, .1), rot=.05 * math.sin(t * 38) * (n and not f))
    C0.put((2.05, .9, 0), t, "shock" if f else "sad", .95, arm=f, rot=.05 * math.sin(t * 6)); F0.put((1.8, -.6, 4.75 if f else 4.6), ease(t, FL - .12, .26), .92 + .08 * bounce(t, FL, 1), -.05 + .03 * math.sin(t * 5))
    return [shot(0, 13.6 - .5 * ease(t, 0, 2), 2.95 + shake(t, FL, .18), 3.6, FULL, ("burst",) if not f else ("burst", "FF8A7A", "FF5A4D"), t0=(-.95, -2, 3.4), cow=(2.05, 0, 3.0))]
def update(t):
    off()
    if t < CUT[1] or t >= LOOP: return hook(t if t < CUT[1] else 0)
    if t < CUT[2]:
        u = t - CUT[1]; a = FROM - .25
        if t < a:
            k = ease(t, CUT[1] - .1, 1.1); J1.put((A1 - 4.5 + 4.6 * k, 0, 4.6 - 3.3 * k), t, "", 1.15, .12 * (1 - k))
            for i, c in enumerate(L1): put(c, (A1 + 4 - ((u * 5 + i * 3.1) % 9), 3, 3.5 + i * 1.2), 1.2)
            return [shot(A1, 13.8, 2.75 + shake(t, CUT[1] + .95, .15), 3.6, FULL, ("speed",))]
        J1.put((A1 - .4, 3.2, 1.6), t, "", 1.05)
        for i, (x, k) in enumerate(zip(T1, K1)):
            e = ease(t, a + .16 * i, .6); q = (-1.95, .1, 2.15)[i]; r = 1 if e < 1 else 0; yy = (-.9, -2.0, -.9)[i]
            x.put((A1 + q - 5.5 * (1 - e), yy, .25 * abs(math.sin(t * 9 + i)) * (e >= 1)), t, "", 1.05 if i == 1 else .9, arm=1 if t > ABR else .2, run=r, ph=i); k.put((A1 + q - 5.5 * (1 - e) + (-.95 if i == 1 else -.85), yy - .5, 0), .72, .12 * r)
        S1.put((A1, -1.2, 5.35), back(t, a + .1, .25), .04 * math.sin(t * 6))
        return [shot(A1, 13.8, 2.75 + shake(t, ABR, .1), 3.6, FULL, ("dots",) if t < ABR else ("burst",))]
    if t < CUT[4 - 1]:
        if t < FEW - .05:
            o = t > ONE - .05; k = back(t, ONE - .05, .28) if o else 0
            C2.put((A2 - 1.2, 0, 0), t, "shock" if o else "", 1.3, sq=bounce(t, ONE, .12)); 
            if o: T2.put((A2 + 1.75 - 1.6 * (1 - ease(t, ONE - .05, .2)), -1.8, 1.4 * hop(t, ONE - .05, .35, 1)), t, "", 1.05 * k, arm=.6); S2.put((A2 + 1.35, -1.6, 5.2), back(t, ONE + .15, .22), .06)
            return [shot(A2, 13.6, 2.75, 3.6, FULL, ("dots", "E3F7D5", "A7DB88"))]
        l = t > LACK; T2.put((A2, -2.6, 0), t, "shock" if l else "sad", .82, arm=l, rot=.07 * math.sin(t * 36) * l)
        for i, p in enumerate(P2): e = back(t, FEW - .05 + .07 * i, .25); p.go((A2 + (-2.3, 2.3, -1.75, 1.75, 0)[i], (-1.2, -1.2, .9, .9, 1.2)[i], (0, 0, 1.9, 1.9, 2.5)[i]), t, "shock" if l else "", k=max(.01, 1.05 * e), arm=1 if l else .3, ph=i)
        return [shot(A2, 13.6, 2.75 + shake(t, LACK, .14), 3.6, FULL, ("dots", "FFF3C4", "FFD060") if not l else ("burst", "FFC9A8", "FF7A4D"))]
    if t < CUT[4]:
        w = t > WHY - .05; T3.put((A3 - 1.6, -1.2, 0), t, "shock" if w else "", 1.12, arm=w, rot=-.14); P3.go((A3 + 1.55, -1.2, 0), t, "shock" if w else "", k=1.35, arm=w, rot=.12); S3.put((A3, -1.0, 5.2), back(t, CUT[3], .2), .05 * math.sin(t * 9))
        return [shot(A3, 13.6, 2.75 + shake(t, WHY, .12), 3.6, FULL, ("burst", "E7D2FF", "B98AF5"))]
    if t < CUT[5]:
        if t < SALT - .1:
            c = t > CHEF; 
            if not c: T4.put((A4 - 1.0, -1.0, 0), t, "sad", 1.35); S4.put((A4 + 1.75, -.6, 4.6), back(t, CUT[4], .2), .05)
            H4.go((A4, -.9 if c else .2, 0), t, "hold" if c else "", k=1.75 * back(t, CHEF - .05, .25) if c else .01, arm=.8 * c); G4.put((A4 + 2.1, .6, 0), t, k=.85); 
            return [shot(A4, 13.4, 2.75 + shake(t, CHEF, .1), 3.6, FULL, ("gloom", "D9C7A8", "A88F68") if not c else ("burst",))]
        if t < OPEN:
            r = t > SALT + .55; G4.put((A4 + .55, -.9, 0), t, k=1.15, sq=bounce(t, SALT + .55, .08)); H4.go((A4 - 1.95, .9, .1 * abs(math.sin(t * 18))), t, "angry", k=1.35, arm=1)
            (T4g if r else T4).put((A4 + .55, -.95, 1.85), t, "shock" if r else "sad", 1.05, arm=1 if r else 0, rot=.06 * math.sin(t * 34) * r)
            for i, o in enumerate(R4.c): R4.fall(A4 + .55, t + .6, SALT - .1, 6.5, 1.1); o.location.x = A4 + .55 + (o.location.x - A4 - .55) * .45; o.location.y = -2.3
            if r: [f.put((A4 + .55 + q * 1.35, -1.6 + .5 * (q == 0), .9), t, 1.0, ph=i) for i, (f, q) in enumerate(zip(M4, (-1, 1)))]
            return [shot(A4, 13.4, 2.85 + shake(t, SALT + .55, .12), 3.6, FULL, ("dots", "FFF3DC", "FFC98A") if not r else ("burst", "FFB36A", "FF6A2A"))]
        B4.put((A4 + .35, .4, 0), t, "", 1.3 * back(t, OPEN, .3), sq=bounce(t, OPEN + .1, .14)); H4.go((A4 - 2.15, -1.7, .2 * abs(math.sin(t * 8))), t, "", k=1.05, arm=1); T4g.put((A4 + 2.2, -2.0, .2 * abs(math.cos(t * 8))), t, "", .85, arm=1)
        return [shot(A4, 13.8, 2.85 + shake(t, OPEN + .1, .12), 3.6, FULL, ("dots", "FFF3C4", "FFD060"))]
    if t < CUT[6]:
        e = t > EAT - .05; n = t > NOT - .05
        if not e:
            u = max(0, t - NOT - .25); C5.put((A5 + 9 * u, .2, 5 * u - 3 * u * u), t, "shock" if n else "", 1.4, arm=n, rot=5 * u, sq=bounce(t, NOT, .1)); F5.put((A5 - .1, -2.2, 5.3), 0, back(t, CUT[5], .2), .04)
            return [shot(A5, 13.6, 2.75 + shake(t, NOT, .15), 3.6, FULL, ("dots", "E3F7D5", "A7DB88") if not n else ("burst", "C9D4FF", "8E9BE0"))]
        d = cl((t - EAT + .05) / .16) ** 2; G5.put((A5, -.4, 0), t, "", 1.35, sq=bounce(t, EAT + .1, .1)); T5.put((A5, -.9, 2.2 + 5 * (1 - d)), t, "", 1.15, arm=1, sq=bounce(t, EAT + .11, .2), rot=.05 * math.sin(t * 12)); I5.put((A5 + 2.0, -2.4, -.1), t, "", .85 * back(t, EAT + .25, .25), arm=1); puffs(U5[:4], A5, 1.2, 3.0, t, d >= 1, w=7.5)
        return [shot(A5, 13.6, 2.85 + shake(t, EAT + .11, .16), 3.6, FULL, ("burst", "FFC46A", "FF8A2A"))]
    m = t > MAKE - .05; G6.put((A6, -.3, 0), t, "", 1.1); T6.put((A6, -.8, 1.8 + .25 * abs(math.sin(t * 9))), t, "", 1.2 * (back(t, CUT[6], .2) if t < CUT[6] + .2 else 1), arm=1); S6.put((A6, -2.6, .55), .9 * back(t, CUT[6] + .05, .2))
    if m:
        for i, p in enumerate(P6): p.go((A6 + (-2.35, 2.35, -1.5)[i], (-.6, 1.1, 1.8)[i], .3 * abs(math.sin(t * 9 + i)) + (0, .6, 1.4)[i]), t, "", k=.95, arm=1)
        H6.go((A6 + 2.3, -1.6, .2 * abs(math.sin(t * 9))), t, "", k=1.0, arm=1); R6.fall(A6, t + 1.4, MAKE - .2, 8)
    return [shot(A6, 13.6, 2.85 + shake(t, MAKE, .12), 3.6, FULL, ("burst",))]
run(update)
