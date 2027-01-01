"""ドバイ：金のビル街と石油 → 100枚のうち1枚 → 昔は半分、でも少ない → 砂漠に港 → 特別な区域 → 物・人・お金が集まる → 次を作る"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../common"))
from comic_world import *
SAND = "F7D79A"
def city(x, front=True): return [(Tower(1.2, 3.6, "FF9F6B", top=1), x - 2.3, 1.2), (Tower(1.5, 5.2, "FFC93C"), x, 1.6), (Tower(1.2, 3.2, "6CC3F5", "FFFFFF", 2), x + 2.3, 1.0)]
# 0
floor(0, SAND); C0 = city(0); BA0 = Barrel(); PA = [palm(-3.3, -.9, .8), palm(3.3, -.9, .8)]; RA0 = Rain(12)
# 1 100枚のコイン
A1 = 200; floor(A1, "FFE9C7"); G1 = [empty() for _ in range(99)]
for i, e in enumerate(G1): cyl(.26, .14, (0, 0, 0), M("FFD23F"), e, .02, (math.pi / 2, 0, 0), 20); cyl(.16, .17, (0, 0, 0), M("FFB400"), e, 0, (math.pi / 2, 0, 0), 16)
BA1 = Barrel()
# 2
A2 = 400; floor(A2, SAND); BA2 = Barrel(); BLK_ = [box((1.5, 1.2, .62), HIDE, M("2F2A3D" if i < 5 else "FFD23F"), bevel=.06) for i in range(10)]; DR = [drop(1.6, "2F2A3D") for _ in range(3)]
# 3
A3 = 600; floor(A3, SAND); box((18, 5, .16), (A3, -5.4, .06), M("58B8F0"), bevel=0); BA3 = Barrel(); CR3 = Crane(); SH3 = Ship(); PM3 = palm(A3 + 2.2, 1.0, 1.0); BOXS = [box((1.15, .9, .68), HIDE, M(c), bevel=.04) for c in ("FF5A5F", "FFD23F", "3A86FF", "FF7BAC", "2EC4B6", "FF8A3D")]; RA3 = Rain(8)
# 4
A4 = 800; floor(A4, "EAD9B0"); GT = empty((A4, .6, 0)); [box((.7, .8, 4.2), (q * 2.6, 0, 2.1), M("2EC4B6"), GT, .1) for q in (-1, 1)]; box((6.2, .9, 1.1), (0, 0, 4.5), M("2EC4B6"), GT, .1); text("特別な区域", .78, (0, -.5, 4.5), M("FFFFFF"), GT)
OF = [Tower(1.15, 2.5, c, "FFFFFF", i % 3, 1.15) for i, c in enumerate(("FF7BAC", "6CC3F5", "FFC93C", "B78BFF"))]; SF4 = Shock(1, True)
# 5
A5 = 1000; floor(A5, SAND); C5 = city(A5); CW5 = Crowd(14); RA5 = Rain(14); PL5, PF5 = plane(); SH5 = Ship("D8324A"); B5 = 1060; CLD = [cloud() for _ in range(5)]
# 6
A6 = 1200; floor(A6, SAND); BA6 = Barrel(); SH6 = Ship(); T6 = Tower(1.5, 5.0, "FFC93C"); T7 = Tower(1.2, 3.4, "FF9F6B", top=1); ST = [box((2.0, 2.0, h), (A6 + x, .3, h / 2), M(c), bevel=.08) for x, h, c in ((-2.2, .5, "C98A5B"), (0, 1.2, "E3A857"), (2.2, 2.0, "FFC93C"))]; RA6 = Rain(12); SM6 = [Crane()]
def off(): gone([c[0] for c in C0 + C5], BA0, RA0, G1, BA1, BA2, BLK_, DR, BA3, CR3, SH3, BOXS, RA3, OF, SF4, RA5, PL5, SH5, CLD, BA6, SH6, T6, T7, RA6, SM6); CW5.put([], 0)
DROP = .3; NOT = tm(0, 2); ONE = tm(1, 2); FEW = tm(2, 1); PORT = tm(3, 1.1); ZONE = tm(4, 1.45); GATH = tm(5, 1); NEXT = tm(6, .62); WHY = tm(6, 2); LOOP = END - .3
events(drop=DROP, no=NOT, oil=tm(0, 1), one=ONE, few=FEW, port=PORT, zone=ZONE, gath=GATH, next=NEXT, why=WHY, loop=LOOP)
def hook(t):
    n = t > NOT
    for i, (b, x, y) in enumerate(C0): b.put((x, y, 0), t, "shock" if n else "", 1.0, g=back(t, -.25 + i * .05, .35), sq=bounce(t, DROP, .15), ph=i)
    u = ease(t, tm(0, 1) - .1, .3); BA0.put((-2.1 + 2.1 * u - 6 * (1 - ease(t, tm(0, 1) - .15, .35)), -2.4, .15 * abs(math.sin(t * 8))), t, "shock" if n else "", 1.0, arm=0 if n else 1, rot=.09 * math.sin(t * 34) if n else 0)
    RA0.fall(0, t, -2, 9)
    return [shot(0, 14.6 - .9 * ease(t, 0, CUT[1]), 3.1 + shake(t, DROP, .16) + shake(t, NOT, .12), 3.8, FULL, ("burst",), b=(BA0.o.location.x, -2.6, 2.9))]
def update(t):
    off()
    if t < CUT[1] or t >= LOOP: return hook(t if t < CUT[1] else 0)
    if t < CUT[2]:
        z = ease(t, ONE - .15, .35)
        for i, e in enumerate(G1): j = i + (i >= 44); e.location = (A1 + (j % 10 - 4.5) * .6, 0, .75 + (j // 10) * .6 + 5 * (1 - ease(t, CUT[1] + .015 * (j // 10) + .006 * j, .3))); e.rotation_euler = (0, 0, .5 * math.sin(t * 3 + i * .4) * (1 - z))
        k = .22 + .45 * z; BA1.put((A1 - .3, -.2 - 2.4 * z, 3.05 - 1.35 * z), t, "sad" if z > .5 else "", k)
        return [shot(A1, 14.4, 2.75, 3.6, FULL, ("dots", "FFE3A6", "FFC861") if z < .5 else ("gloom", "C9B8E8", "9A85C8"), b=(A1 - .3, -2.6, 3.7))]
    if t < CUT[3]:
        few = ease(t, FEW + .1, .35)
        for i, b in enumerate(BLK_): b.location = (A2 + 1.75, .2, .32 + i * .63 + 6 * (1 - ease(t, CUT[2] + .03 * i, .22)))
        BA2.put((A2 - 1.45, -1.2, 0), t, "grin" if few < .3 else "sad", 1.7 - .85 * few, arm=1 - few, sq=.1 * few * abs(math.sin(t * 9)))
        for i, d in enumerate(DR): u = (t * 1.3 + i / 3) % 1; d.location = (A2 - 1.45 + (.9 if i % 2 else -.9), -1.9, 1.6 - 1.6 * u) if few > .5 else HIDE
        return [shot(A2, 14.4, 2.6 + shake(t, FEW + .1, .1), 3.7, FULL, ("dots", "FFE3A6", "FFC861") if few < .5 else ("gloom",), k=(A2 + 1.75, -.4, 6.5), b=(A2 - 1.45, -1.4, 4.1 - 1.9 * few), o=(A2 + 1.75, -.4, 1.6))]
    if t < CUT[4]:
        g = back(t, PORT - .1, .4) if t > PORT - .1 else 0; BA3.put((A3 - 1.9 + 4.0 * ease(t, PORT - .2, .3), -.7, 0), t, "", 1.05 - .25 * g, arm=1); RA3.fall(A3, t, CUT[3] - .6, 8) if not g else RA3.off()
        if g:
            CR3.put((A3 + .5, 1.0, 0), t, "", .98, 2.2 + 1.0 * math.sin(t * 3.4), g); SH3.put((A3 + 5.5 - 5.6 * ease(t, PORT, .55), -3.7, .1), t, "", .98)
            for i, b in enumerate(BOXS): b.location = (A3 - 2.7 + 1.2 * (i % 3), .9 - .1 * (i // 3), .35 + .7 * (i // 3) + 7 * (1 - ease(t, PORT + .1 + .06 * i, .25)))
        PM3.location.z = -60 if g else 0
        return [shot(A3, 14.6, 2.0 + shake(t, PORT + .1, .16), 4.3, FULL, ("dots", "BFE9FF", "6CC3F5") if not g else ("burst", "BFE9FF", "7CCBF7"), b=(A3 - 1.9, -.8, 3.1))]
    if t < CUT[5]:
        SF4.go((A4 - 1.7, -2.2, 0), t, "", arm=.5 + .5 * math.sin(t * 6), k=1.0)
        for i, b in enumerate(OF): a = CUT[4] + .35 + .42 * i; u = ease(t, a, .55); b.put((A4 + (6 if i % 2 else -6) * (1 - u) + (-1.75 + 1.18 * i) * u, -.9 + .3 * (i % 2), .7 * abs(math.sin((t - a) * 9)) * (1 - .6 * u)), t, "", .98, g=1 if t > a else 0, ph=i)
        return [shot(A4, 14.6 - .8 * ease(t, CUT[4], 2.5), 2.6, 3.8, FULL, ("dots", "D3F7E9", "8FE3C4"), s=(A4 - 1.7, -2.3, 2.5))]
    if t < CUT[6]:
        e = ease(t, GATH - .05, .22); u, d = split(e, 860); x = 3.4 - 4.6 * ease(t, CUT[5] - .3, .9) - .25 * (t - CUT[5]); PL5.location = (B5 + x + 2.2, 0, 1.2 + .15 * math.sin(t * 6)); PL5.rotation_euler = (-.12, .1 * math.sin(t * 3), -.75); PF5.set(t)
        for i, c in enumerate(CLD): cx = 7 - (t * 5 + i * 2.9) % 14; c.location = (B5 + cx, 3 + i % 2, (-2.6, 3.0, -.9, 4.3, .4)[i]); c.scale = (.8,) * 3
        r = [shot(B5, 14.5, 1.0 + .55 * e, 1.6, u, ("speed",), p=(B5 + x + 2.2, -1, 2.9))]
        if e > .02:
            for i, (b, bx, y) in enumerate(C5): b.put((bx, y, 0), t, "", 1.0, ph=i, sq=.05 * abs(math.sin(t * 7 + i)))
            CW5.put([(A5 + (-3.2 + 1.05 * (i % 7)) * (1 + 1.6 * (1 - ease(t, GATH, .6))), -1.5 - 1.1 * (i // 7)) for i in range(14)], t, .95); RA5.fall(A5, t, GATH, 8, 1.2); r.append(shot(A5, 15.6, .85, 3.6, d, ("burst",)))
        return r
    w = t > WHY - .1; j = lambda a: hop(t, a, .45, 1.0)
    for i, (o, a, x, h) in enumerate(((BA6, CUT[6], -2.2, .5), (SH6, NEXT - .1, 0, 1.2), (T6, NEXT + .28, 2.2, 2.0))):
        g = back(t, a, .32) if t > a else 0
        if not g: continue
        if o is T6: o.put((A6 + x, .3, h), t, "", .66, g=g, sq=.05 * abs(math.sin(t * 7)))
        elif o is SH6: o.put((A6 + x, -.5, h), t, "", .46 * g)
        else: o.put((A6 + x, -.3, h + j(NEXT - .1)), t, "", .78 * g, arm=1)
    RA6.fall(A6, t, WHY - .1, 9, 1.1) if w else None
    return [shot(A6, 14.6 - .8 * ease(t, CUT[6], 2), 2.7 + shake(t, WHY, .12), 3.9, FULL, ("dots", "FFE3A6", "FFC861") if not w else ("burst",), a=(A6 - 2.2, -.8, 2.8), b=(A6, -.8, 2.9), c=(A6 + 2.2, -.4, 6.3))]
run(update)
