"""ジーンズの金具：何のため？ → 破れないズボンの注文 → 金具で固定 → 大人気だがお金がない → 手紙 → 相手の正体 → 組めばいい"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../common"))
from comic_daily import *
def tailor():
    p = Shock(3, False); box((.62, .12, .62), (0, -.47, .62), M("F4F0FA"), p.b, .05); line([(-.5, -.36, 1.02), (-.25, -.5, .7), (-.2, -.52, .45)], .05, M("FFE03A"), p.b); return p
def levi():
    p = Shock(0); cyl(.72, .08, (0, .05, 1.95), M("3A2A22"), p.b); cyl(.45, .5, (0, .05, 2.2), M("3A2A22"), p.b, .08); box((.2, .1, .14), (0, -.46, .98), M("26356B"), p.b); return p
# 0
R0 = Rivet(); J0 = Jeans()
# 1
A1 = 200; floor(A1, "F0D9B5"); TL = tailor(); CU = Shock(5); J1 = Jeans("8C7A5A", True, False); CL1 = empty((A1 + 1.1, 2.0, 5.0)); cyl(1.0, .15, (0, 0, 0), M("8A4B2A"), CL1, .03, (math.pi / 2, 0, 0)); cyl(.85, .2, (0, -.02, 0), M("FFFFFF"), CL1, .02, (math.pi / 2, 0, 0)); H1 = empty((0, -.16, 0), CL1); box((.09, .05, .6), (0, 0, .28), M("1A1420"), H1, 0); H2 = empty((0, -.2, 0), CL1); box((.07, .05, .42), (0, 0, .2), M("D8324A"), H2, 0)
# 2
PK = Pocket(); PL = [Shock(2), Shock(1)]
# 3
A3 = 600; floor(A3, "FFE9C7"); J3 = Jeans(); CW = Crowd(18); T3 = tailor(); P3 = Paper(); PD = cyl(1.3, 1.0, (A3, 1.0, .5), M("E08A4A"), bevel=.1); WA = [coin(.9) for _ in range(3)]
# 4
A4 = 800; floor(A4, "F0D9B5"); T4 = tailor(); box((2.6, 1.0, 1.1), (A4 + .9, -.5, .55), M("A8703C"), bevel=.06); box((1.3, .8, .05), (A4 + .8, -.6, 1.13), M("FFFFFF"), bevel=.01); PN = empty(); cyl(.06, 1.0, (0, 0, .5), M("3A86FF"), PN, .01); cone(.01, .06, .18, (0, 0, -.07), M("1A1420"), PN, 12, 0)
A4B = 900; floor(A4B, "DCEBF5"); L4 = levi(); [cyl(.42, 2.2, (A4B + 2.0 + .35 * i, 1.2 - .3 * i, 1.1), M(c)) for i, c in enumerate((DN, "FF7BAC", "2EC4B6"))]; ML = Mail(); Q4 = Sign("?", 1.3, 1.5, 1.6, "1A1420", "FFE03A", "FFE03A")
# 5
A5 = 1000; floor(A5, "D8D2EA"); L5 = levi(); Q5 = Sign("?", 1.9, 2.3, 2.5, "1A1420", "FFE03A", "FFE03A"); J5 = [Jeans(c) for c in (DN, "2C4F8C")]; cyl(1.7, .5, (A5, 0, .25), M("8338EC"), bevel=.08)
# 6
A6 = 1200; floor(A6, "FFE9C7"); T6 = tailor(); L6 = levi(); BL = bulb(); MB = Bag_(); J6 = Jeans(); crown(J6.b, (0, 0, 3.05), 1.5)
def off(): gone(R0, J0, TL, CU, J1, PK, PL, J3, T3, P3, PD, WA, T4, PN, L4, ML, Q4, L5, Q5, J5, T6, L6, BL, MB, J6); CW.put([], 0)
NOT = tm(0, 1.0); ASK = tm(1, 2); RIP = tm(2, 1.1); PIN = tm(2, 2.05); PULL = tm(2, 3.1); HIT = CUT[3] + .05; BUT = tm(3, 2) - .02; POOR = tm(3, 3)
WR = CUT[4] + .05; SEND = tm(4, 1); ASK2 = tm(4, 2); WHO = CUT[5] + .05; REV = tm(5, 1); LACK = CUT[6] + .05; TEAM = tm(6, 1.05); BEST = tm(6, 1.5); LOOP = END - .28
events(not_=NOT, ask=ASK, rip=RIP, pin=PIN, pull=PULL, hit=HIT, but=BUT, poor=POOR, wr=WR, send=SEND, ask2=ASK2, who=WHO, rev=REV, lack=LACK, team=TEAM, best=BEST, loop=LOOP)
def hook(t):
    n = t > NOT; m = "grin" if t > NOT + .55 else "shock" if t > .5 else ""; z = ease(t, 0, .45)
    J0.put((0, 1.2, -.2), t, "shock" if t > .5 and not n else "", 2.25, arm=.3, rot=.02 * math.sin(t * 5)); R0.put((0, -1.6, .35 + .4 * abs(math.sin(t * 9)) * n), t, m, 1.15 + .2 * z, arm=1 if t > .5 else .2, rot=.06 * math.sin(t * (28 if .5 < t < NOT else 6)), sq=bounce(t, .5, .15))
    return [shot(0, 14.4 - .9 * ease(t, 0, CUT[1]), 2.95 + shake(t, NOT, .2), 3.4, FULL, ("burst",))]
def update(t):
    off()
    if t < CUT[1] or t >= LOOP: return hook(t if t < CUT[1] else 0)
    if t < CUT[2]:
        a = t > ASK; u = min(t, ASK) - CUT[1]; H1.rotation_euler = (0, -u * 14, 0); H2.rotation_euler = (0, -u * 3, 0)
        TL.go((A1 - 1.75, -1.0, .35 * hop(t, tm(1, 1), .4, 1)), t, "shock" if a and t < ASK + .7 else "", arm=1 if a else .1, k=1.5)
        g = ease(t, ASK - .1, .25); CU.go((A1 + 1.9 + 5 * (1 - g), -1.4, 0), t, "angry" if g > .9 else "", arm=0, k=1.25); J1.put((A1 + .35 + 5 * (1 - g), -2.3, .2), t, "sad", .78, rot=.06 * math.sin(t * 15), arm=0)
        v = ease(t, ASK - .2, .3); return [shot(A1 - .9 * (1 - v), 11.6 + 2.4 * v, 2.45 + .4 * v + shake(t, ASK + .12, .1), 3.5, FULL, ("dots", "FFE3A6", "FFC861") if not a else ("burst", "FFD9A0", "FFB870"), t=(A1 - 1.75, -1.1, 4.0), c=(A1 + 1.7, -1.4, 3.1))]
    if t < CUT[3]:
        r = ease(t, RIP, .16) * (1 - ease(t, PIN - .2, .2)); f = (ease(t, PIN, .16), ease(t, PIN + .22, .16))
        PK.put((0, .5, 0), t, "shock" if r > .3 else "grin" if f[1] > .9 else "", r, f)
        if t > PULL:
            for i, p in enumerate(PL): s = (-1, 1)[i]; p.go((s * (1.95 + .1 * math.sin(t * 26)), -2.0, 0), t, "angry", arm=1, k=1.2, rot=s * .28, ph=i)
        return [shot(0, 14.0 - .9 * ease(t, PIN, .4), 2.8 + shake(t, RIP, .2) + shake(t, PIN + .14, .2) + shake(t, PIN + .36, .2), 3.0, FULL, ("dots",))]
    if t < CUT[4]:
        if t < BUT:
            PD.location = (A3, 1.0, .5); J3.put((A3, 1.0, 1.0), t, "", 1.15, arm=1, sq=bounce(t, HIT, .2)); CW.put([(A3 + (i % 6 - 2.5) * 1.1 + .5 * (i // 6 % 2) + (7 if i % 6 > 2 else -7) * (1 - ease(t, HIT - .1 + .015 * i, .3)), -1.3 - (i // 6) * 1.1) for i in range(18)], t, 1.05, .45, 10)
            return [shot(A3, 14.4, 2.9 + shake(t, HIT, .15), 4.4, FULL, ("burst",))]
        n = t > POOR; g = ease(t, POOR, .9); T3.go((A3 - .9, -1.4, 0), t, "", sad=n, arm=0, k=1.55, rot=.08 * n); P3.put((A3 + 1.45 + .6 * g, .2, 3.3 + .9 * g), 1.0, .12 * math.sin(t * 6) + .3 * g)
        for i, c in enumerate(WA): c.location = (A3 - 1.9 + .95 * i, -2.6, max(.3, 2.6 - 8 * max(0, t - POOR - .12 * i) ** 2)) if n else HIDE; c.rotation_euler = (0, 0, t * 6 + i)
        return [shot(A3, 14.0 - .8 * ease(t, BUT, 1.6), 2.8, 3.4, FULL, ("gloom",))]
    if t < CUT[5]:
        e = ease(t, SEND + .55, .25); w = t < SEND + .6; T4.go((A4 - 1.3, -.2, 0), t, "", arm=0 if w else 1, k=1.5, rot=.06); PN.location = (A4 + .75 + .35 * math.sin(t * 16), -.8, 1.25 + .05 * math.sin(t * 31)); PN.rotation_euler = (0, .35, 0)
        P = split(e, 940) if e > .01 else [FULL]; L = [dict(cam=((A4 + .15, 0, 2.3 + .55 * (1 - e)), (A4 + .15, -14 + 1.5 * e, 3.4)), poly=P[0], bg=("burst" if t > ASK2 else "dots", "FFE3A6", "FFC861"), anc=dict(t=(A4 - 1.3, -.3, 4.1)))]
        if e > .01:
            u = ease(t, SEND + .9, .35); ML.put((A4B - 4.4 + 3.4 * u, -1.6, 3.6 - 1.7 * u), .95, .4 * (1 - u))
            L4.go((A4B + .75, -.9, 0), t, "", arm=1 if t > ASK2 else .1, k=1.35); Q4.put((A4B + .75, -2.1, 2.25), 1.05, .05 * math.sin(t * 9))
            L.append(dict(cam=((A4B, 0, 1.15), (A4B, -13.5, 2.4)), poly=P[1], bg=("dots",), anc={}))
        return L
    if t < CUT[6]:
        r = t > REV; u = max(0, t - REV); L5.go((A5, -.1, .5 + .25 * abs(math.sin(t * 9)) * r), t, "", arm=1 if r else 0, k=1.75)
        Q5.put((A5 + 5 * u, -1.5 - 2 * u, 3.0 + 5 * u - 6 * u * u) if u < 1.2 else HIDE, 1.0, 5 * u + .06 * math.sin(t * 11) * (not r))
        for i, j in enumerate(J5): g = ease(t, REV + .15 + .12 * i, .25); j.put((A5 + (-2.45, 2.45)[i], -.6, -5 * (1 - g)), t, "", .82, arm=1, ph=i)
        return [shot(A5, 13.8 - .7 * ease(t, WHO, 1), 2.85 + shake(t, REV, .16), 3.3, FULL, ("burst",) if r else ("gloom", "9A8CC9", "544880"))]
    g = ease(t, TEAM, .25); b = back(t, BEST, .35) if t > BEST else 0; h = .25 * abs(math.sin(t * 10)) * (b > 0); x = 2.1 - .55 * g * (b == 0)
    T6.go((A6 - x, -1.5, h), t, "", arm=.9 if b else .2, k=1.35, rot=.1 * g); L6.go((A6 + x, -1.5, h), t, "", arm=.9 if b else .2, k=1.35, rot=-.1 * g)
    if not b: BL.location = (A6 - 2.1 + .6 * g, -1.5, 4.5 + .12 * math.sin(t * 7)); BL.scale = (1.05,) * 3; MB.put((A6 + 2.0 - .6 * g, -1.5, 4.25 + .12 * math.sin(t * 7 + 1)), t, "", .72)
    else: J6.put((A6, .3, 2.0 * b), t, "", 1.1 * b, arm=1)
    return [shot(A6, 14.0, 2.85 + shake(t, TEAM + .15, .12) + shake(t, BEST, .14), 3.3, FULL, ("burst",) if b else ("dots", "FFE3A6", "FFC861"), a=(A6 - 2.1 + .6 * g, -1.5, 5.6), b=(A6 + 2.0 - .6 * g, -1.5, 6.0))]
run(update)
