"""ピザの小さなイス：誰が座る？ → 天井を支える → 湯気でフタが沈む → ベッタリ → 発明 → 届いた時に崩れたら台無し → 届くまでが商品"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../common"))
from comic_daily import *
# 0
floor(0, "FFE3EA"); Z0 = Pizza(); I0 = Stool(); G0 = [Shock(1), Shock(2)]
# 1
A1 = 200; floor(A1, "DCEBF5"); BB1 = boxbase(A1); Z1 = Pizza(); I1 = Stool(); L1 = Lid(); G1 = Shock(1)
# 2
A2 = 400; floor(A2, "FFE3C2"); boxbase(A2); Z2 = Pizza(); L2 = Lid(); ST2 = steam_(6); DR = [drop(1.5) for _ in range(5)]
# 3
A3 = 600; floor(A3, "D8D2EA"); boxbase(A3); Z3 = Pizza(); L3 = Lid(); CH = [cyl(.13, 1, HIDE, M("FFCF3F"), bevel=0, v=16) for _ in range(9)]; BLB = [ball(.3, HIDE, M("FFCF3F"), scale=(1.5, 1.2, .5), seg=18) for _ in range(9)]
# 4
A4 = 800; floor(A4, "FFE9C7"); W4 = Shock(5); BL = bulb(); I4 = Stool(); P4 = Paper("特許", "1985")
# 5
A5 = 1000; floor(A5, "FFE9C7"); C5 = Shock(0); hat(C5, 1.1); Z5 = Pizza(); ST5 = steam_(4); box((6.2, 2.0, 1.3), (A5, -.6, .65), M("A8703C"), bevel=.08)
A5B = 1100; floor(A5B, "D8D2EA"); boxbase(A5B); Z5B = Pizza(True); L5B = Lid(); G5 = Shock(2)
# 6
A6 = 1200; floor(A6, "FFE9C7"); boxbase(A6, .0); Z6 = Pizza(); I6 = Stool(); L6 = Lid(); G6 = [Shock(2), Shock(1)]; crown(I6.b, (0, 0, 1.95), 1.5)
def off(): gone(Z0, I0, G0, Z1, I1, L1, G1, Z2, L2, ST2, DR, Z3, L3, CH, BLB, W4, BL, I4, P4, C5, Z5, ST5, Z5B, L5B, G5, Z6, I6, L6, G6)
SEAT = tm(0, 1.1); WHOM = tm(0, 2); NO = tm(1, 1.05); HOLD = tm(1, 2); HOT = CUT[2] + .05; SAG = tm(2, 1.3); SINK = tm(2, 2.05); FALL = tm(3, .7); STICK = tm(3, 1.05)
LADY = tm(4, 1); IDEA = tm(4, 2); PAT = tm(4, 3); YUM = CUT[5] + .05; OPEN = tm(5, 1.3); BAD = tm(5, 2); GOODS = CUT[6] + .05; ARR = tm(6, 1.05); DONE = tm(6, 1.55); LOOP = END - .28
events(seat=SEAT, whom=WHOM, no=NO, hold=HOLD, hot=HOT, sag=SAG, sink=SINK, fall=FALL, stick=STICK, lady=LADY, idea=IDEA, pat=PAT, yum=YUM, open=OPEN, bad=BAD, goods=GOODS, arr=ARR, done=DONE, loop=LOOP)
def hook(t):
    n = t > WHOM; Z0.put((0, 0, .1), t, "", 1.3, turn=.05 * math.sin(t * 2)); I0.put((0, .35, .62), t, "shock" if n else "", 1.0, arm=1 if n else .1, rot=.07 * math.sin(t * (26 if n else 4)), sq=bounce(t, WHOM, .15), tilt=.5)
    for i, p in enumerate(G0): s = (-1, 1)[i]; g = ease(t, SEAT + .2 * i, .3); p.go((s * (2.3 + 3 * (1 - g)), 2.6, .3 * abs(math.sin(t * 8 + i)) * g), t, "", arm=.8, k=1.08, rot=-s * .12)
    return [dict(cam=((0, .2, 1.25 + shake(t, WHOM, .15)), (0, -11.2 + .9 * ease(t, 0, CUT[1]), 8.6)), poly=FULL, bg=("burst",), anc=dict(i=(0, .3, 2.9), a=(-2.3, 2.5, 2.6), b=(2.3, 2.5, 2.6)))]
def update(t):
    off()
    if t < CUT[1] or t >= LOOP: return hook(t if t < CUT[1] else 0)
    if t < CUT[2]:
        n = t > NO; g = ease(t, HOLD - .25, .25); Z1.put((A1, 0, .3), t, "", .98); I1.put((A1, -.2, .72), t, "grin" if g > .9 else "shock" if t < NO else "", 1.05, arm=.95 if g > .5 else .2, sq=bounce(t, HOLD, .22) + .06 * (not n), rot=.02 * math.sin(t * 40) * (g > .9)); L1.put((A1, 0, 9.4 - 6.35 * g), t, "grin")
        if g < .5: u = max(0, t - NO); G1.go((A1 + 2.6 * u, -.4, (2.45 + 6 * u - 7 * u * u)), t, "shock" if n else "", arm=1 if n else 0, k=.95, rot=3 * u)
        return [shot(A1, 14.2, 2.7 + shake(t, HOLD, .2), 4.6, FULL, ("dots",) if g < .5 else ("burst",), i=(A1, -.5, 2.9), l=(A1, -2.3, 4.0))]
    if t < CUT[3]:
        s = ease(t, SAG, SINK + .7 - SAG); Z2.put((A2, 0, .3), t, "" if t < SINK else "shock", .98); L2.put((A2, 0, 3.9 - .9 * s), t, "" if t < SAG else "sad", 1.15 * s + .05 * math.sin(t * 12) * s); puffs(ST2, A2, -1.0, 1.0, t, 1, 1.9 - 1.25 * s, 4.6)
        for i, d in enumerate(DR): u = (t * 1.1 + i * .31) % 1; d.location = (A2 + (i - 2) * 1.0, -2.5, 3.9 - .9 * s - 1.0 * s * max(0, math.cos((i - 2) / 6 * math.pi)) - 1.6 * u * u) if s > .1 else HIDE
        return [shot(A2, 14.0 - .9 * s, 2.75, 4.2, FULL, ("dots", "FFD9B0", "FF9E5E"), l=(A2, -2.3, 4.9 - 1.9 * s))]
    if t < CUT[4]:
        f = ease(t, FALL, .14); u = ease(t, STICK + .25, .35); z = 3.3 - 2.2 * f + 2.0 * u; sg = .9 * (1 - u) * (1 - f) + .05; Z3.put((A3, 0, .3), t, "shock", .98); L3.put((A3, .3 * u, z), t, "sad" if u < .1 else "shock", sg, rot=.03 * math.sin(t * 24) * u)
        if u > .03:
            for i, (c, b) in enumerate(zip(CH, BLB)): x = (i - 4) * .46; y = -1.5 + .9 * ((i * 5) % 3) / 2; h = z - .75; c.location = (A3 + x + .06 * math.sin(t * 9 + i), y, .72 + h / 2); w = 1.5 - .5 * u + .35 * (i % 2); c.scale = (w, w, h); b.location = (A3 + x, y, z - .05)
        return [shot(A3, 13.6, 2.6 + shake(t, FALL + .12, .24), 3.8, FULL, ("gloom", "9A8CC9", "544880") if f < .5 else ("burst", "FF9B8A", "FF6B5E"))]
    if t < CUT[5]:
        if t < PAT:
            d = t > IDEA; W4.go((A4 - (.95 if d else 0), -.6, .25 * hop(t, LADY, .4, 1.2)), t, "flat" if t < IDEA else "", arm=.9 if d else 0, k=1.7)
            if d: g = back(t, IDEA, .3); BL.location = (A4 - .95, -.6, 5.1 + .1 * math.sin(t * 8)); BL.scale = (1.1 * g,) * 3; I4.put((A4 + 1.7, -1.6, 0), t, "", 1.1 * max(.01, back(t, IDEA + .5, .3) if t > IDEA + .5 else .01), arm=1)
            return [shot(A4, 14.0 if d else 11.6, (2.9 if d else 2.75) + shake(t, IDEA, .12), 3.4, FULL, ("burst",) if d else ("dots", "FFE3A6", "FFC861"), w=(A4, -.7, 4.6), i=(A4 + 1.7, -1.7, 2.6))]
        g = back(t, PAT + .25, .3) if t > PAT + .25 else 0; P4.put((A4, 1.0, 3.55), 1.28 * max(.01, g) if g else .01, .03 * math.sin(t * 4)); h = .25 * abs(math.sin(t * 8)); W4.go((A4 - 1.85, -1.6, h), t, "", arm=1, k=1.3); I4.put((A4 + 2.0, -1.6, .25 - h * .6), t, "", .92, arm=1)
        return [shot(A4, 14.0, 2.9 + shake(t, PAT + .35, .14), 3.3, FULL, ("burst", "A5F0E0", "5AD6C0"))]
    if t < CUT[6]:
        if t < tm(5, 1) - .05:
            C5.go((A5, 1.2, .5), t, "", arm=1, k=1.6); Z5.put((A5, -.5, 1.3), t, "", .95); puffs(ST5, A5, 2.4, 1.9, t, 1, 1.6, 3.4)
            return [shot(A5, 13.8, 3.0, 5.0, FULL, ("burst",))]
        o = ease(t, OPEN, .2); b = t > BAD; Z5B.put((A5B, 0, .3), t, "sad", .98); L5B.put((A5B, 2.3 * o, 1.35 + 1.1 * o), t, "", 0, tilt=-1.35 * o) if o < .97 else None
        G5.go((A5B, 1.9, .9 + .1 * abs(math.sin(t * 8))), t, "shock" if o > .9 else "", arm=1 if o > .9 else .3, k=1.6, rot=.07 * math.sin(t * 30) * b)
        return [dict(cam=((A5B, .2, 2.3 + shake(t, OPEN + .15, .15)), (A5B, -12.6 + .8 * ease(t, BAD, .4), 7.0)), poly=FULL, bg=("gloom",) if o > .5 else ("dots",), anc=dict(g=(A5B, 1.8, 5.2)))]
    d = t > DONE; g = ease(t, ARR - .15, .25); Z6.put((A6, 0, .3), t, "", .98); I6.put((A6, -.1, .72 + .35 * abs(math.sin(t * 10)) * d), t, "" if g > .5 else "grin", 1.0, arm=1 if d else .9, tilt=.3 * g)
    if g < .99: L6.put((A6, 0, 2.95 + 7 * g), t, "", 0)
    for i, p in enumerate(G6): s = (-1, 1)[i]; p.go((A6 + s * (1.75 + 4 * (1 - g)), 2.9, .5 + .4 * abs(math.sin(t * 9 + i)) * g), t, "", arm=1, k=1.5)
    return [dict(cam=((A6, .2, 2.2 + shake(t, DONE, .14)), (A6, -13.2, 6.4)), poly=FULL, bg=("burst",) if g > .5 else ("dots", "FFE3A6", "FFC861"), anc=dict(i=(A6, -.1, 4.0)))]
run(update)
