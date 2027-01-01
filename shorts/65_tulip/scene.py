"""チューリップの球根：ガブッ → 超高級品!? → チューリップ → 作り話でも値段は本当 → 職人の年収10年分 → もっと高く売れる → 誰もいない → 急落 → 次に買う人が支える"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../common"))
from comic_tale import *
SKY = ("dots", "D6F3FF", "8AD4F7"); WARM = ("dots", "FFE3A6", "FFC861"); GRS = "A8DB8A"
# 0 かじる
floor(0, "E9C79A"); SA0 = Shock(0); sailor(SA0); BU0 = Bulb(); ME0 = Shock(3); dutch(ME0); CR0 = [ball(.1, HIDE, M("FFF6E0" if i % 2 else "D9924A"), seg=10) for i in range(8)]
# 1 花が咲く
A1 = 200; floor(A1, GRS); POT = cone(.95, 1.25, 1.3, (A1, 0, .65), M("D8683C"), v=36); cyl(1.32, .26, (A1, 0, 1.3), M("C2542C")); cyl(1.1, .06, (A1, 0, 1.43), M("6B4226"), bevel=0); BU1 = Bulb(); TU1 = Tulip(); PT = [ball(.16, HIDE, M(c), None, (1, .4, 1.5), 12) for c in ("E8304A", "FFFFFF") * 7]
# 2 値段タワー
A2 = 400; floor(A2, GRS); BU2 = Bulb(); TW = [cyl(1.05, .6, HIDE, M(c), bevel=.06) for c in ("FFD23F", "FFB400") * 8]; SA2 = Shock(0); sailor(SA2); ME2 = Shock(3); dutch(ME2); BK2 = empty(); [box((1.9, .2, 2.5), (q * .96, 0, 0), M("FFF8E6"), BK2, .03) for q in (-1, 1)]; box((4.1, .12, 2.7), (0, .14, 0), M("B5402F"), BK2, .05); box((.1, .24, 2.5), (0, -.02, 0), M("D9B777"), BK2, 0)
# 3 天びん
A3 = 600; floor(A3, GRS); WM = windmill(A3 - 1.9, 3.2, 1.25); BA3 = Balance(); BU3 = Bulb(); SK3 = [sack() for _ in range(10)]; SM3 = Shock(1); [box((.62, .1, .6), (0, -.4, .6), M("8A5A33"), SM3.b, .05)]
# 4 リレー
A4 = 800; floor(A4, "F4DDB8"); P4 = [Shock(0), Shock(4), Shock(2)]; [dutch(p, c) for p, c in zip(P4, ("2A2438", "7A1F33", "1F4E5F"))]; BU4 = Bulb(); CW4 = Crowd(12)
# 5 誰もいない / 急落
A5 = 1000; floor(A5, "F4DDB8"); P5 = Shock(2); dutch(P5, "1F4E5F"); BU5 = Bulb(); CW5 = Crowd(14); PF5 = [puff("FFFFFF") for _ in range(8)]
B5 = 1060; floor(B5, "B9B4D6"); BU6 = Bulb(); SL = prism([(-3.2, 6.2), (-3.2, 5.8), (-1.5, 5.9), (-.6, 4.0), (.4, 4.4), (1.9, 1.05), (1.45, .85), (2.75, .15), (2.95, 1.75), (2.42, 1.35), (.65, 5.0), (-.35, 4.6), (-1.25, 6.35)], .5, (B5, .9, 0), M("FF4D4D"), None, .05); P6 = Shock(2); dutch(P6, "1F4E5F")
# 6 支える
A6 = 1200; floor(A6, GRS); BU7 = Bulb(); CR7 = crown(BU7.b, (0, 0, 2.5), 1.1); PL = cyl(1.75, .28, HIDE, M("FFD23F"), bevel=.06); P7 = [Shock(0), Shock(4), Shock(1), Shock(3)]; [dutch(p, c) for p, c in zip(P7, ("2A2438", "7A1F33", "1F4E5F", "4A2E6B"))]; RA7 = Rain(12)
def off(): gone(SA0, BU0, ME0, CR0, BU1, TU1, PT, BU2, TW, SA2, ME2, BK2, BA3, BU3, SK3, SM3, P4, BU4, P5, BU5, PF5, BU6, P6, BU7, PL, P7, RA7); [c.put([], 0) for c in (CW4, CW5)]
BITE = .5; LUX = tm(0, 1.05); BLOOM = tm(1, 1.1); REAL = tm(2, 1.15); TEN = tm(3, 1.2); OVER = tm(3, 2); HIGH = tm(4, 1); BUY = tm(4, 2); GONE_ = tm(5, 1.25); FALL = tm(5, 2); FLOOR = tm(5, 3.35); NEXT = tm(6, 1); LOOP = END - .3
events(bite=BITE, lux=LUX, bloom=BLOOM, real=REAL, ten=TEN, over=OVER, high=HIGH, buy=BUY, gone=GONE_, fall=FALL, floor=FLOOR, next=NEXT, loop=LOOP)
def hook(t):
    l = t > LUX; b = ease(t, BITE - .2, .2) - .45 * ease(t, BITE + .08, .2); SA0.go((-.95 - .25 * ease(t, LUX, .2), -1.0, 0), t, "shock" if l else "" if t < BITE - .2 else "laugh" if t < BITE + .02 else "hold", arm=.5 if not l else 1, k=1.95, hands=[(-.66, -.2, .8), (.62 - .1 * b, -.55, 1.0)] if not l else None, rot=.05 * math.sin(t * 34) if l else -.05 * b)
    BU0.bite(t > BITE).put((1.0 - .45 * b - .25 * ease(t, LUX, .2), -2.5, (1.0 + .5 * b) * (1 - ease(t, LUX, .2))), t, "shock" if t > BITE - .15 else "", .92, arm=1 if t > BITE else .2, rot=-.3 * b + .06 * math.sin(t * 30) * (t > BITE))
    for i, c in enumerate(CR0): p, r = fly(t, BITE, (.3, -3, 2.6), ((i - 3.5) * 1.0, -1, 4 + i % 3)); c.location = p if t > BITE and p[2] > 0 else HIDE
    if l: g = ease(t, LUX - .02, .25); ME0.go((3.9 - 2.15 * g, .6, .3 * abs(math.sin(t * 9))), t, "shock", arm=1, k=1.8, ph=1)
    return [shot(0, 13.8 - .8 * ease(t, 0, CUT[1]), 2.8 + shake(t, BITE, .14) + shake(t, LUX, .2), 3.6, FULL, WARM if t < BITE else ("burst",), b=(.8, -2.7, 3.0), m=(1.75, 0, 4.0))]
def update(t):
    off()
    if t < CUT[1] or t >= LOOP: return hook(t if t < CUT[1] else 0)
    if t < CUT[2]:
        g = back(t, BLOOM - .05, .4) if t > BLOOM - .05 else 0
        if g < .05: BU1.put((A1, -.1, 1.25 + .05 * math.sin(t * 30)), t, "", 1.2, arm=.2, sq=.08 * math.sin(t * 22) * ease(t, BLOOM - .5, .4))
        else: TU1.put((A1, 0, 1.4), t, "", g, 1.55, .06 * math.sin(t * 5), 1.35)
        for i, p in enumerate(PT): q = fly(t, BLOOM, (A1, -1, 3.5), ((i - 6.5) * .6, -.6, 5 + (i * 7 % 5)), 9)[0]; p.location = q if t > BLOOM and q[2] > 0 else HIDE; p.rotation_euler = (0, t * 5 + i, 0)
        return [shot(A1, 13.8, 2.9 + shake(t, BLOOM, .14), 3.7, FULL, SKY if not g else ("burst", "FFC2D4", "FF8FB0"), f=(A1, -.5, 4.5))]
    if t < CUT[3]:
        if t < REAL - .1: setp(BK2, (A2, .2, 3.1), 1.45, .03 * math.sin(t * 4)); SA2.go((A2 - 1.35, -.35, 1.9), t, "", arm=.1, k=.95); BU2.put((A2 + 1.35, -.5, 1.95), t, "sad", .9, arm=.1); return [shot(A2, 13.8, 2.9, 3.6, FULL, ("dots", "E3DAF7", "B9A5E8"), b=(A2, 0, 5.0))]
        n = ease(t, REAL - .1, .9) * 7.2; z = 0
        for i, c in enumerate(TW): h = cl(n - i); c.location = (A2 + .05 * math.sin(i * 2.3), .2, .3 + .6 * i - .6 * (1 - h)) if h > .02 else HIDE; z = max(z, .6 * (i + h)) if h > .02 else z
        BU2.put((A2, .1, z), t, "", 1.0, arm=1, sq=.05 * math.sin(t * 20)); SA2.go((A2 - 2.0, -1.4, .3 * abs(math.sin(t * 9))), t, "shock", arm=1, k=1.15); ME2.go((A2 + 2.0, -1.4, .3 * abs(math.cos(t * 9))), t, "shock", arm=1, k=1.15)
        return [shot(A2, 14.4, 3.1 + shake(t, REAL, .15), 3.8, FULL, ("burst",), b=(A2, 0, z + 2.6))]
    if t < CUT[4]:
        WM.rotation_euler = (0, t * 1.6, 0); w = t > TEN - .35; nb = min(10, int((t - TEN + .35) / .11) + 1) if w else 0; o = ease(t, OVER - .05, .3); a = (-.34 * min(1, nb / 5) + .34 * cl((nb - 5) / 5) - 0 + .3 * o + .03 * math.sin(t * 7)) if w else .32
        p = BA3.put((A3, -.6, 0), a if w else .32, 1.12); BU3.put(p[0], t, "" if not w or nb < 6 else "", .82, arm=.3 + .7 * o)
        for i, s in enumerate(SK3[:nb]): x = (-.62, 0, .62, -.34, .34, 0, -.62, .62, -.3, .3)[i]; r = (0, 0, 0, 1, 1, 2, 1.2, 1.2, 2.2, 2.2)[i]; u = ease(t, TEN - .35 + .11 * i, .15); s.location = (p[1][0] + x, p[1][1] - .25 * (i % 2), p[1][2] + .55 * r + 3 * (1 - u)); s.scale = (.62,) * 3
        SM3.go((A3 + 1.45, -3.4, 0), t, "shock" if o > .3 else "", arm=1 if o > .3 else .1, k=.95)
        return [shot(A3, 14.4, 2.9 + shake(t, OVER, .14), 3.8, FULL, SKY if o < .3 else ("burst",), b=(p[0][0], p[0][1], p[0][2] + 2.2), s=(p[1][0], p[1][1], p[1][2] + 2.3), m=(A3 + 1.45, -3.5, 2.4))]
    if t < CUT[5]:
        k = [HIGH, HIGH + .5, BUY + .1]; X = (-2.0, 0, 2.0); n = (t > k[1]) + (t > k[2]); x = keyed(t, [(k[1] - .25, (-2.0, 0, 0)), (k[1] + .05, (0, 0, 0)), (k[2] - .25, (0, 0, 0)), (k[2] + .05, (2.0, 0, 0))])[0]
        for i, p in enumerate(P4): h = abs(math.sin(t * 9 + i)); p.go((A4 + X[i], -.6, .35 * h if i == n else 0), t, "laugh" if i == n else "", arm=1 if i == n else .25, k=1.25, ph=i)
        BU4.put((A4 + .82 * x, -1.0, 3.45 + .7 * abs(math.sin(math.pi * x / 2))), t, "", .78 + .13 * n, arm=1, rot=.1 * math.sin(t * 9)); CW4.put([(A4 + (i % 6 - 2.5) * 1.15, 2.0 + 1.1 * (i // 6)) for i in range(12)], t, 1.1, .3, 9)
        return [shot(A4, 14.2, 2.9 + shake(t, k[1], .08) + shake(t, k[2], .1), 3.8, FULL, WARM if n < 2 else ("burst",), b=(A4 + .82 * x, -1, 5.95), **{f"p{i}": (A4 + X[i], -1, 0) for i in range(3)})]
    if t < FALL - .1:
        g = t > GONE_; P5.go((A5 - .5, -1.6, 0), t, "shock" if g else "", arm=.2 if not g else 1, k=1.5, rot=.04 * math.sin(t * 34) if g else 0, turn=0); BU5.put((A5 + 1.4, -2.6, 0), t, "shock" if g else "", .9, arm=.2)
        pos = [(A5 + (i % 5 - 2) * 1.3, 1.0 + 1.2 * (i // 5)) for i in range(14)]; CW5.put(pos if not g else [], t, 1.2, .25, 8)
        for i, p in enumerate(PF5): v = t - GONE_; p.location = (A5 + (i % 4 - 1.5) * 1.6, .8 + (i // 4), 1.0 + .9 * (i // 4) + 1.2 * v) if 0 < v < .7 else HIDE; p.scale = (max(.01, 1.7 * (1 - v / .7)),) * 3
        return [shot(A5, 14.0 - .8 * ease(t, GONE_, .8), 2.8 + shake(t, GONE_, .1), 3.7, FULL, WARM if not g else ("gloom",), p=(A5 - .5, -1.8, 3.9))]
    if t < CUT[6]:
        u = ease(t, FALL - .05, max(.3, FLOOR - FALL)); q = along([(-2.5, 6.25), (-1.3, 6.4), (-.35, 4.65), (.6, 5.0), (2.0, 2.0), (1.0, 0)], u * length([(-2.5, 6.25), (-1.3, 6.4), (-.35, 4.65), (.6, 5.0), (2.0, 2.0), (1.0, 0)])); BU6.put((B5 + q[0], -.4 - 1.4 * u, q[1]), t, "shock" if u < 1 else "sad", .9, arm=1 if u < 1 else 0, rot=.9 * math.sin(t * 13) * (u < 1), sq=bounce(t, FLOOR, .3)); P6.go((B5 - 1.7, -2.3, 0), t, "shock", arm=1, k=1.2)
        return [shot(B5, 14.0, 3.1 + shake(t, FALL, .12) + shake(t, FLOOR, .22), 3.8, FULL, ("gloom", "A7A2D6", "4B4588"), b=(B5 + q[0], -1, q[1] + 2.5), p=(B5 - 1.7, -2.4, 3.1))]
    n = t > NEXT; g = ease(t, NEXT - .2, .35); z = .2 + 2.3 * g + .1 * abs(math.sin(t * 8)) * g; PL.location = (A6, -.4, z); BU7.put((A6, -.4, z + .15), t, "" if g > .5 else "sad", 1.15, arm=g, sq=.03 * math.sin(t * 9)); CR7.scale = (max(.001, 1.1 * back(t, NEXT + .1, .25) if t > NEXT + .1 else 0),) * 3
    for i, p in enumerate(P7): x = (-1.15, 1.15, -2.1, 2.1)[i]; s = ease(t, NEXT - .45 + .05 * i, .3); p.go((A6 + x + (x * 2.2) * (1 - s), (-1.5, -1.5, -.3, -.3)[i], .08 * abs(math.sin(t * 8))), t, "laugh" if n and i % 2 else "", arm=1, k=1.15, ph=i)
    RA7.fall(A6, t, NEXT - .1, 9) if n else None
    return [shot(A6, 14.2 - .5 * ease(t, CUT[6], 2), 2.9 + shake(t, NEXT + .1, .14), 3.8, FULL, ("gloom", "C9B8E8", "9A85C8") if not n else ("burst",), b=(A6, -1, z + 2.8))]
run(update)
