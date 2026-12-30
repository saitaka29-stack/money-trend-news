"""腕時計：空のショーケース → 工場から100万本以上 → それでも行列 → もっと作れば？ → 品質が先 → わざと絞る説 → 増やさないから欲しがられる"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../common"))
from comic_world import *
def watches(n): return [Watch(("1E8E8A", "2B5FC4", "3B3450", "B5402F")[i % 4], strap=("7A4A2A", "2A2438", "4E5B78")[i % 3], small=True) for i in range(n)]
# 0
floor(0, "E9DDF7"); K0 = Case_(); B0 = Shock(1); MN = [bill(None, .85) for _ in range(3)]; WB = [cyl(.16, .5, HIDE, M("B79BE0")) for _ in range(1)]
# 1
A1 = 200; floor(A1, "DCEBF5"); F1 = Filler("3E7BD6"); belt(A1); W1 = watches(6)
# 2
A2 = 400; floor(A2, "FFE9C7"); W2 = Watch(); PD2 = cyl(1.3, 1.0, (A2, 1.2, .5), M("8338EC"), bevel=.1); CW = Crowd(40)
# 3
A3 = 600; floor(A3, "FFE3EA"); P3 = [Shock(0), Shock(3)]; F3 = Filler("3E7BD6")
# 4
A4 = 800; floor(A4, "E8F0DA"); ST4 = Shock(4, True); W4 = Watch(); TB4 = box((6.4, 1.5, 1.2), (A4, -.3, .6), M("A8703C"), bevel=.1); LV = empty((A4 + 2.35, -.5, 1.2)); LA = empty((0, 0, 0), LV); cyl(.09, 1.3, (0, 0, .65), M("8E99AB"), LA); ball(.24, (0, 0, 1.35), M("FF3B3B"), LA); box((.95, .7, .3), (0, 0, .1), M("4A4660"), LV, .06)
LN = empty(); torus(.62, .09, (0, 0, 0), M("2A2438"), LN); cyl(.1, .9, (.72, 0, -.72), M("7A4A2A"), LN, rot=(0, -math.pi / 4, 0))
# 5
A5 = 1000; floor(A5, "D8D2EA"); T5 = Tap(); W5 = watches(4); E5 = Shock(2, "5B4A8A"); CP5 = Crowd(6)
# 6
A6 = 1200; floor(A6, "FFE9C7"); PD6 = [cyl(1.9, .7, (A6, .8, .35), M("8338EC"), bevel=.1), cyl(1.4, .7, (A6, .8, 1.05), M("A66BFF"), bevel=.1)]; W6 = Watch(); CW6 = Crowd(18)
def off(): gone(K0, B0, MN, F1, W1, W2, P3, F3, ST4, W4, LN, T5, W5, E5, W6, WB); [c.put([], 0) for c in (CW, CP5, CW6)]
DROP = .25; NO = tm(0, 1.4); MIL = tm(1, 1.35); WANT = tm(2, .42); MORE = tm(3, .3); QUAL = tm(4, 1); STOP = tm(4, 1.6); LESS = tm(5, 1); FEWW = tm(6, .1); WANT6 = tm(6, 1.35); LOOP = END - .3
events(drop=DROP, no=NO, mil=MIL, want=WANT, more=MORE, qual=QUAL, stop=STOP, less=LESS, few=FEWW, want6=WANT6, loop=LOOP)
def hook(t):
    n = t > NO; K0.put((0, -.2, 0), t, "sad" if n else "", 1.1, bounce(t, DROP, .1)); B0.go((1.55 if n else 1.55, -2.6, .3 * abs(math.sin(t * 9)) * (not n)), t, "shock" if n else "", arm=1, k=1.15, rot=.08 * math.sin(t * 34) if n else 0)
    for i, m in enumerate(MN):
        a = t * 3 + i * 2.1; m.location = (1.55 + 1.15 * math.cos(a), -2.6 + .6 * math.sin(a), 3.2 + .2 * math.sin(t * 6 + i)) if not n else (1.55 + (i - 1) * 1.0, -3.3, max(.1, 3.1 - 9 * (t - NO - .1 * i) ** 2)); m.rotation_euler = (0, .4 * math.sin(a), 0) if not n else (0, .5 * i, 0)
    return [shot(0, 14.2 - .9 * ease(t, 0, CUT[1]), 2.95 + shake(t, NO, .14), 3.9, FULL, ("burst",), b=(1.55, -2.7, 2.9), k=(-.6, -.6, 2.6))]
def update(t):
    off()
    if t < CUT[1] or t >= LOOP: return hook(t if t < CUT[1] else 0)
    if t < CUT[2]:
        m = t > MIL; d = flow(t, A1, W1, CUT[1] - 2, sp=2.1, rate=3.2 if m else 1.6, k=.62); F1.put((A1, 0, 0), t, "" if not m else "grin", 1, d, .06 * d)
        return [shot(A1, 14.4, 2.75, 3.8, FULL, ("dots",) if not m else ("speed",), m=(A1, -.5, 5.8))]
    if t < CUT[3]:
        g = ease(t, WANT - .15, .7); W2.put((A2, 1.2, 1.0), t, "" if g < .3 else "shock", .85 , arm=.4 + .3 * g, rot=.05 * math.sin(t * 30) * g)
        pos = [((A2 + (i % 8 - 3.5) * .92 + .4 * (i // 8 % 2)), -.9 - (i // 8) * 1.25 - 9 * (1 - ease(t, WANT - .5 + .03 * (i % 8) + .1 * (i // 8), .4))) for i in range(40)]; CW.put(pos, t, 1.05, .35, 9)
        return [dict(cam=((A2, -1.6, 1.0 + 1.0 * (1 - g)), (A2, -15.5, 6.4 + 1.8 * g)), poly=FULL, bg=("burst", "FF9B8A", "FF6B5E"), anc=dict(w=(A2, 1, 4.2)))]
    if t < CUT[4]:
        h = abs(math.sin(t * 9)); P3[0].go((A3 - 1.5, -1.8, .3 * h), t, "", arm=1, k=1.25); P3[1].go((A3 + 1.5, -1.8, .3 * (1 - h)), t, "", arm=1, k=1.25); F3.put((A3, .8, 0), t, "shock", 1.0, h, .05 * h)
        return [shot(A3, 14.2, 2.75, 3.8, FULL, ("dots", "FFE3A6", "FFC861"), a=(A3 - 1.5, -1.9, 3.3), b=(A3 + 1.5, -1.9, 3.3))]
    if t < CUT[5]:
        q = t > QUAL; s = ease(t, STOP, .25); W4.put((A4 + .35, -.5, 1.2), t, "", .82, arm=.2 + .6 * s, rot=.04 * math.sin(t * 5)); ST4.go((A4 - 1.75, .7, .75), t, "", arm=0, k=1.45)
        LN.location = (A4 + .35 + .25 * math.sin(t * 2.4), -1.6, 2.75 + .2 * math.cos(t * 3)) if q and s < .5 else HIDE; LN.scale = (1.15,) * 3; LA.rotation_euler = (0, .7 * math.sin(t * 11) * (1 - s) * .5 - .9 * s, 0)
        return [shot(A4, 13.8 - .8 * ease(t, QUAL, 1), 2.75 + shake(t, STOP, .1), 3.8, FULL, ("dots", "E4F7C9", "B5E08A") if s < .5 else ("burst", "A5F0E0", "5AD6C0"), w=(A4 + .35, -.6, 4.0), l=(A4 + 2.35, -.6, 3.0), s=(A4 - 1.75, .5, 4.4))]
    if t < CUT[6]:
        l = ease(t, LESS, .4); T5.put((A5 - .5, .3, 3.4), t, "" if l < .5 else "grin", 1.0, -.2 + 2.6 * l)
        for i, w in enumerate(W5):
            u = (t * .75 + i / 4) % 1; w.put((A5 - .5, -.1, 3.0 - 3.0 * min(1, u * 1.6) ** 2), t, "", .52 * min(1, u * 5), bob=0, ph=i) if i == 0 or l < .5 else None
        E5.go((A5 + 1.75, -2.0, 0), t, "angry" if l > .5 else "", arm=0, k=1.25); CP5.put([(A5 - 2.6 + .8 * (i % 3), -1.8 - .9 * (i // 3)) for i in range(6)], t, 1.0, .3 * (1 - l) + .05)
        return [shot(A5, 14.4, 2.85, 3.9, FULL, ("dots", "E3DAF7", "B9A5E8") if l < .5 else ("gloom", "9A8CC9", "544880"), e=(A5 + 1.75, -2.1, 3.2), t=(A5 + .5, 0, 6.3))]
    g = ease(t, WANT6 - .15, .4); W6.put((A6, .8, 1.4), t, "", .98, arm=.3 + .7 * g, sq=.04 * abs(math.sin(t * 7)))
    CW6.put([(A6 + (i % 6 - 2.5) * 1.1 + .4 * (i // 6 % 2), -1.6 - (i // 6) * 1.15 - 8 * (1 - ease(t, FEWW + .5 + .05 * i, .35))) for i in range(18)], t, 1.05, .2 + .35 * g, 9)
    return [shot(A6, 14.4, 2.75 + shake(t, WANT6, .12), 4.6, FULL, ("dots", "FFE3A6", "FFC861") if g < .5 else ("burst",), w=(A6, .6, 4.7))]
run(update)
