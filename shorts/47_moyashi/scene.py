"""もやしはなぜ安い：30円の札の後ろで工場が次々に消える → 畑じゃなくて屋内 → 嵐でも平気 → 特売 → 豆が天井を突き破る → 55軒の小屋が10軒に → 重たい値札 → また冒頭へ"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../common"))
from comic_shock import *
class Moya(Thing):
    """もやし：黄色い豆の頭と、白い体、ひげ根"""
    def __init__(s):
        s.base(.3, M("FFF9E8"), hz=.75, r=.12, fx=.2); cyl(.27, 1.2, (0, 0, .65), M("FFF9E8"), s.b, .1); ball(.62, (0, 0, 1.6), M("FFE27A"), s.b, (1, .85, .85)); line([(-.0, -.1, 2.1), (.02, -.35, 2.0), (.02, -.5, 1.88)], .04, M("C9A227"), s.b)
        ball(.24, (.42, .05, 2.0), M("B7DB7A"), s.b, (1.5, .6, .6)); s.f = SFace(s.b, 0, -.52, 1.58, 1.35)
class Fac(Thing):
    """もやし工場"""
    def __init__(s, c="8FB8E8"):
        s.base(1.0, M(c), hz=.8); box((2.0, 1.3, 1.5), (0, 0, .75), M(c), s.b, .05); [prism([(-1 + .667 * i, 1.5), (-1 + .667 * i, 2.05), (-.333 + .667 * i, 1.5)], 1.3, (0, 0, 0), M("5B7FB8"), s.b, .02) for i in range(3)]
        cyl(.16, 1.2, (.72, .3, 2.2), M("E86A5A"), s.b); s.f = SFace(s.b, 0, -.68, .85, 1.6)
class Bean(Thing):
    def __init__(s): s.base(.8, M("5FA83C"), hz=.7); ball(.9, (0, 0, .85), M("6FBF45"), s.b, (1.1, .85, .92), 32); box((.12, .1, .45), (.62, -.55, 1.2), M("FFFFFF"), s.b, .03).rotation_euler = (0, .5, 0); s.f = SFace(s.b, 0, -.78, .85, 1.7)
MO = Moya(); MS = [Moya() for _ in range(15)]; FC = [Fac(c) for c in ("8FB8E8", "F2A7B5", "9BD6A8", "FFD07A", "C3A8EE")]; SM = [puff("FFFFFF") for _ in range(8)]; BN = Bean(); FA = [Shock(i, c) for i, c in ((0, "2FA36B"), (3, "2F78A3"), (1, "A3622F"))]; CU = [Shock(i) for i in (1, 2, 3, 5, 8)]; CC = [cloud(), cloud()]; DR = [drop(1.4) for _ in range(26)]
class Tag3:
    """大きな値札（30円）"""
    def __init__(s): s.o = empty(); prism([(-1.7, 0), (1.7, 0), (1.7, 1.5), (0, 2.15), (-1.7, 1.5)], .3, (0, 0, 0), M("E0263C"), s.o); prism([(-1.52, .16), (1.52, .16), (1.52, 1.4), (0, 1.97), (-1.52, 1.4)], .34, (0, -.02, 0), M("FFE03A"), s.o); text("30円", 1.15, (0, -.24, .82), M("E0263C"), s.o); cyl(.12, .4, (0, 0, 1.66), M("1A1420"), s.o, 0, (math.pi / 2, 0, 0))
TG, TG2 = Tag3(), Tag3()
floor(0, "FFC94A"); floor(200, "A8743C"); [box((.75, 10, .3), (194.6 + 1.35 * i, -2, .1), M("8A5A2C"), None, .12) for i in range(9)]; [ball(.16, (194.6 + 1.35 * i + q * .15, -6 + 1.15 * j, .42), M("6FBF45"), None, (1.2, .7, .8), 10).__setattr__("rotation_euler", (0, q * .6, 0)) for i in range(9) for j in range(8) for q in (-1, 1)]
# 屋内：もやしの育つ部屋
def room(x):
    floor(x, "C9D3E6"); box((14, .3, 14), (x, 3.4, 6.9), M("6F7FA8"), bevel=0); [box((.16, .1, 9), (x - 6 + 2.4 * i, 3.2, 6), M("5B6A92"), bevel=0) for i in range(6)]
    for y, z in ((1.7, 1.55), (-.2, 0)): box((6.6, 1.4, 1.1), (x, y, z + .55), M("E9EEF8"), bevel=.08); box((6.3, 1.1, .1), (x, y, z + 1.1), M("7FB4E8"), bevel=0)
room(400)
floor(600, "CFE3F2"); [box((6.6, .3, .35), (600, .6, 5.1), M("5B7FB8"), bevel=.05)]; prism([(-3.7, 5.2), (3.7, 5.2), (0, 7.1)], 2.6, (600, .9, 0), M("E86A5A")); [box((.35, 2.4, 5.1), (600 + q * 3.1, .9, 2.55), M("F7F9FF")) for q in (-1, 1)]; box((6, .2, 5.0), (600, 2.0, 2.5), M("FFF3C9"), bevel=0); box((5.6, 1.5, .9), (600, .6, .45), M("FFFFFF"), bevel=.08); box((5.3, 1.2, .1), (600, .6, .9), M("7FB4E8"), bevel=0)
floor(800, "DCEBF5"); box((14, .3, 14), (800, 3.4, 6.9), M("FFE9B0"), bevel=0); box((5.6, 1.8, 1.3), (800, .8, .65), M("2FA36B"), bevel=.06); [box((.8, .1, 1.3), (795.2 + 1.6 * i, 3.1, 7.4), M("E0263C"), bevel=0) for i in range(7)]
floor(1000, "E6D6FA"); PL = [box((3.05, 3.2, .4), HIDE, M("FFFFFF"), None, .05) for _ in (0, 1)]; CH = [box((.7, .5, .4), HIDE, M("FFFFFF"), None, .08) for _ in range(8)]
# 550軒 → 100軒（小屋1つ＝10軒）
floor(1200, "BFE3A8"); random.seed(9); HS = []
for j in range(11):
    for i in range(5):
        e = empty((1197.75 + 1.125 * i, -3.0 + .9 * j, 0)); box((.62, .6, .5), (0, 0, .25), M(("8FB8E8", "F2A7B5", "FFD07A")[(i + j) % 3]), e, .02); prism([(-.42, .5), (.42, .5), (0, .92)], .74, (0, 0, 0), M("E86A5A"), e, .02); HS.append(e)
od = list(range(55)); random.shuffle(od); RANK = {h: k for k, h in enumerate(od)}
floor(1400, "FFD9DE")
RP = [(random.random(), random.random()) for _ in range(26)]
HIT = tm(0, 1.0) - .55; IN = tm(1, 1.0); D8 = tm(2, 1.0); SALE = tm(3, 2.0); UPB = tm(4, 2.0); DEC = tm(5, 1.0); FALL = tm(6, 1.0); DROP = END - .3
events(hit=HIT, inn=IN, d8=D8, sale=SALE, upb=UPB, dec=DEC, fall=FALL, drop=DROP, hs=[RANK[i] for i in range(55)])
ALL = [MO, MS, FC, SM, BN, FA, CU, CC, DR, TG, TG2, PL, CH]
def smoke(p, x, y, z, t, a, k=1): w = (t - a) / .5; p.location = (x, y, z + .5 * w) if 0 < w < 1 else HIDE; p.scale = (max(.001, k * (.6 + w) * (1 - w * w)),) * 3
def hook(t):
    u = 0 if t >= DROP else t
    for i, (f, x, y, z) in enumerate(zip(FC, (-2.7, 2.7, 0, -1.7, 1.9), (3.4, 3.4, 4.4, 1.7, 1.7), (0, 0, 0, 0, 0))):
        a = HIT + .24 * i; h = (3.0, 3.0, 3.6, .3, .3)[i]
        if u < a: f.put((x, y, h), t, "sad" if u > HIT - .2 else "", 1.12, ph=i)
        smoke(SM[i], x, y - 1.2, h + 1.0, u, a, 1.9)
    MO.put((-1.2, -1.4, 0), t, "shock" if u > HIT + .3 else "", 1.45, arm=.5, sq=bounce(u, .02, .1) if u else 0); TG.o.location = (1.15, -1.7, .1 + .04 * math.sin(t * 9)); TG.o.scale = (.86,) * 3; TG.o.rotation_euler = (0, .06 * math.sin(t * 5), 0)
    return [shot(0, 13.4 - .8 * ease(u, HIT, .9), 2.7 + shake(u, HIT, .1), 4.4, bg=("burst",) if u < HIT + .5 else ("gloom",), c=(-1.2, -1.4, 3.9))]
def update(t):
    gone(*ALL)
    if t < CUT[1] or t >= DROP: return hook(t)
    if t < CUT[2]:
        if t < IN - .12:
            a = FA[0]; a.go((198.7 + .5 * math.sin(t * 3), -.6, .1), t, "shock" if t > CUT[1] + .7 else "", k=1.5, turn=.4 * math.sin(t * 5)); CC[0].location = (201.5, 6, 6.5); CC[0].scale = (1.6,) * 3
            return [shot(200, 13.2, 2.4, 4.6, bg=("dots",), c=(198.7, -.6, 4.0))]
        for i, m in enumerate(MS[:12]): g = back(t, IN + .12 + .05 * i, .4); r = i // 6; m.put((397.4 + 1.04 * (i % 6), (-.2, 1.7)[r], (1.0, 2.55)[r]), t, "", .92 * max(.001, g), arm=1, ph=i)
        return [shot(400, 13.0 - 1.0 * ease(t, IN, 1.5), 2.9, 4.2 + 1.2 * (1 - ease(t, IN - .1, .3)), bg=("dots",), c=(400, 0, 5.2))]
    if t < CUT[3]:
        g = ease(t, D8 - .15, tm(2, 2.0) - D8); st = 1 - .8 * ease(t, D8 - .1, .4)
        for i in range(5): MS[i].put((597.9 + 1.05 * i, .4, .85), t, "grin" if t < D8 and i == 2 else "", .42 + .72 * g, arm=1 if t > D8 + .6 else 0, ph=i)
        for i, c in enumerate(CC): c.location = (600 + (-2.0, 2.1)[i], -1.6, 9.0 + .15 * math.sin(t * 5 + i)); c.scale = (1.5,) * 3
        for i, d in enumerate(DR):
            u = (t * 1.9 + RP[i][0]) % 1; x = -3.4 + 6.8 * (i + RP[i][1]) / 26; top = 5.4 + 1.7 * (1 - abs(x) / 3.7); d.location = (600 + x, -1.3, 8.6 + (top - 8.6) * u) if t < D8 + .5 else HIDE
        return [shot(600, 15.6 - 2.5 * ease(t, D8, .5), 4.4 - 1.5 * ease(t, D8, .5), 4.6, bg=("speed", "7C8CC0", "C9D6FF", "56669C") if t < D8 else ("dots",), c=(600, -1, 4.0))]
    if t < CUT[4]:
        s = t > SALE - .05; k = ease(t, tm(3, 1.0) - .2, .6)
        for i, m in enumerate(MS): r = i // 5; m.put((798.0 + 1.0 * (i % 5), .5 + .4 * r, 1.25 + .62 * r), t, "" if not s else "sad", .82, arm=1 - s, ph=i)
        FA[2].go((800, 2.6, 2.3), t, "laugh" if k > .5 else "", k=1.35, arm=1)
        for i, p in enumerate(CU): q = -1 if i % 2 else 1; p.go((800 + q * (1.1 + .85 * (i // 2)) * 1 + q * 5 * (1 - k), -2.2 - .5 * (i % 3), 0), t, "", k=1.2, arm=1, up=.3 * abs(math.sin(t * 9 + i)), ph=i, turn=-q * .3)
        if s: f = ease(t, SALE - .05, .18); TG.o.location = (800, -1.2, 9 - 5.6 * f); TG.o.scale = (1.25,) * 3; TG.o.rotation_euler = (0, .12 * math.exp(-(t - SALE) * 4) * math.sin(t * 30) - .06, 0)
        return [shot(800, 14.0 - .8 * ease(t, SALE, .2), 2.7 + shake(t, SALE + .12, .22), 4.4, bg=("dots",), c=(800, 1.9, 4.5))]
    if t < CUT[5]:
        w = max(0, t - UPB); r = ease(t, UPB - .02, .5); z = 5.15 * r; big = 1.1 + .5 * r; BN.put((1000.4, 0, z), t, "grin", big, arm=1 if w else .2, sq=.3 * ease(t, UPB - .4, .35) * (1 - ease(t, UPB, .1)), rot=.05 * math.sin(t * 20))
        brk = w > .14
        for q, p in zip((-1, 1), PL): p.location = (1000 + q * (1.53 + .5 * brk), 0, 5.6 + .25 * brk); p.rotation_euler = (0, q * -.35 * brk, 0)
        if brk:
            v = w - .14
            for i, c in enumerate(CH): a = .5 + i * .3; c.location = (1000 + 4.5 * v * math.cos(a), -1.5, 5.8 + 6 * v * math.sin(a) - 7 * v * v); c.rotation_euler = (t * 9, t * 7 + i, 0)
        FA[0].go((998.2, -1.0, 0), t, "shock" if w else "flat", k=1.35, arm=1 if w else 0); MO.put((1002.3, -1.2, 0), t, "shock" if w else "", 1.1)
        return [shot(1000, 14.4 + .8 * r, 3.4 + .8 * r + shake(t, UPB + .14, .3), 4.4, bg=("dots", "E6D6FA", "C3A4EE") if not w else ("burst",), c=(1000.4, -1, z + 2.2), f=(998.2, -1, 3.4))]
    if t < CUT[6]:
        for i, h in enumerate(HS):
            k = RANK[i]; a = DEC - .15 + 1.15 * k / 45; s = 1 if k >= 45 else 1 - ease(t, a, .16); h.scale = (max(.001, s * min(1, 1.0 + .5 * hop(t, CUT[5] + .01 * i, .3, 1))),) * 3
        n = 0
        for k in range(44, -1, -5): a = DEC - .15 + 1.15 * k / 45; p = HS[od[k]].location; smoke(SM[n % 8], p.x, p.y - .5, .8, t, a, .9) if a < t < a + .5 else None; n += 1
        return [dict(cam=((1200, 1.3, .2), (1200, -9.0, 14.5)), poly=FULL, bg=("dots",), anc=dict(c=(1200, 1, 0)))]
    f = cl((t - FALL + .2) / .2) ** 2; hit = t > FALL
    TG2.o.location = (1400, -.6, 9 - 6.55 * f + .12 * abs(math.sin(t * 11)) * hit); TG2.o.scale = (1.75, 1, 1.35); TG2.o.rotation_euler = (0, shake(t, FALL, .1), 0)
    for i, p in enumerate(FA):
        a = FALL + .35 + .3 * i
        if i == 2 or t < a: p.go((1400 + (-1.9, 1.9, 0)[i], -.6, 0), t, "shock" if hit else "", k=1.12, arm=1, sq=.12 * hit + bounce(t, FALL, .25), ph=i)
        if i < 2: smoke(SM[i], 1400 + (-1.9, 1.9)[i], -1.6, 1.4, t, a, 1.8)
    return [shot(1400, 13.4, 2.7 + shake(t, FALL, .3), 3.6, bg=("dots",) if not hit else ("gloom", "B9A8E0", "6C5AA8"), c=(1400, -1, 5.4))]
if __name__ == "__main__": run(update)
