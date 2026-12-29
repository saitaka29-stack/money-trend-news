"""おまけに負けた商品：台の上の粉缶をガムがはじき飛ばす → 石けん売り → おまけのふくらし粉 → 主役交代 → おまけのガムに大行列 → ガムが世界へ → 客の指さす先 → 冒頭へ"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../common"))
from comic_biz import *
def limbs(o, x, z, y=-.1): return [ball(.19, (q * x, y - .1, z), M("FFFFFF"), o) for q in (-1, 1)], [ball(.2, (q * .4, y, .14), M("2A2438"), o, (1, 1.4, .75)) for q in (-1, 1)]
class Item:
    """目と手足のある商品。kind: soap / can / gum"""
    def __init__(s, kind):
        o = s.o = empty()
        if kind == "soap": box((2.5, 1.1, 1.6), (0, 0, 1.1), M("FF9CC2"), o, .42); box((1.9, .1, 1.05), (0, -.53, 1.12), M("FFC4DB"), o, .05); s.f = Face(o, 0, -.6, 1.2, 1.7); s.h, s.ft = limbs(o, 1.45, .95); s.x = 1.45; s.z = .95
        if kind == "can":
            cyl(.95, 2.1, (0, 0, 1.3), M("3A6FD8"), o, .06); cyl(1.0, .22, (0, 0, 2.42), M("D5DBE6"), o, .06); cyl(1.0, .16, (0, 0, .3), M("D5DBE6"), o, .05); cyl(.97, 1.25, (0, 0, 1.38), M("FFF6E3"), o, .02); s.f = Face(o, 0, -.98, 1.45, 1.6); s.h, s.ft = limbs(o, 1.2, 1.1); s.x = 1.2; s.z = 1.1
        if kind == "gum":
            for i, x in enumerate((-.62, -.2, .24, .66)): box((.36, .3, 1.5), (x, .05, 2.35 + .12 * (i % 2)), M("E9EDF5"), o, .04); box((.38, .26, .5), (x, .05, 1.9), M("FFB7C9"), o, .03)
            box((2.0, .75, 1.9), (0, 0, 1.2), M("2FB344"), o, .1); box((2.04, .79, .3), (0, 0, .55), M("FFE03A"), o, .06); s.f = Face(o, 0, -.4, 1.4, 1.7); s.h, s.ft = limbs(o, 1.28, 1.05); s.x = 1.28; s.z = 1.05
    def put(s, loc, t, k=1, sad=False, sq=0, rot=0, up=0, ph=0):
        s.o.location = loc; s.o.scale = (k * (1 + sq * .5), k * (1 + sq * .5), k * (1 - sq)); s.o.rotation_euler = (0, rot, 0); s.f.set(t, sad, ph)
        for q, h in zip((-1, 1), s.h): h.location = (q * (s.x + .12 * up), -.25, s.z + 1.1 * up + .12 * up * math.sin(t * 20 + q))
SO, CA, GU, GU2, GU3 = Item("soap"), Item("can"), Item("gum"), Item("gum"), Item("gum"); MN = Emo(3); GS = [Emo(i) for i in (0, 2, 4, 5)]
cyl(.42, .3, (0, .05, 2.05), M("8E5528"), MN.b, .06); cyl(.68, .08, (0, .05, 1.9), M("8E5528"), MN.b, .02); [ball(.14, (q * .14, -.52, 1.27), M("3A2A22"), MN.b, (1.4, .5, .5), 14) for q in (-1, 1)]; box((.7, .14, .8), (0, -.4, .55), M("FFF6E3"), MN.b, .1)
def heart(r, d, m):
    pts = [(r * math.sin(q) ** 3, r / 16 * (13 * math.cos(q) - 5 * math.cos(2 * q) - 2 * math.cos(3 * q) - math.cos(4 * q))) for q in (2 * math.pi * i / 36 for i in range(36))]; return prism(pts[::-1], d, HIDE, m, None, .06)
HS = [heart(.34, .16, M("FF4D6D")) for _ in range(8)]; BB = [ball(.22 + .06 * (i % 3), HIDE, M(("D6F1FF", "FFFFFF", "FFE0EE")[i % 3]), seg=18) for i in range(9)]; SM = Smoke(); CR = crown(None, HIDE, 1.5); BI = [coin(.95) for _ in range(5)]
floor(0, "FFF0C4"); podium(0, 0)
floor(200, "E8DFC8"); st = empty((200.9, .2, 0)); box((3.6, 1.6, 1.0), (0, 0, .5), M("B5713A"), st, .08); box((3.9, 1.9, .2), (0, 0, 1.05), M("F6E3B4"), st, .05); [box((.16, .16, 4.6), (q * 1.75, .7, 2.6), M("8E5528"), st, .02) for q in (-1, 1)]
for i in range(6): e = box((.68, 1.7, .16), (-1.7 + .68 * i, .1, 5.0), M("FF8FB3" if i % 2 else "FFFFFF"), st, 0); e.rotation_euler = (.45, 0, 0); cyl(.34, .12, (-1.7 + .68 * i, -.68, 4.58), M("FF8FB3" if i % 2 else "FFFFFF"), st, 0, (math.pi / 2, 0, 0), 20)
floor(400, "FFE3EC"); floor(600, "DCE8F7"); podium(600, 0); floor(800, "E2F7DF"); podium(800, 0, 0, "3A86FF", 5.6, 1.0)
GL = empty((1000, 2.0, 2.4)); ball(2.35, (0, 0, 0), M("5CC3F5"), GL, seg=48); [ball(r, Vector((math.cos(a) * math.cos(b), math.sin(a) * math.cos(b), math.sin(b))) * 1.95, M("6BD07A"), GL, (1, 1, .8), 24) for r, a, b in ((.75, -1.6, .5), (.6, -2.5, -.2), (.62, -.7, -.35), (.7, .4, .5), (.6, 1.4, -.3), (.7, 2.4, .5), (.5, -1.7, -.75))]; floor(1000, "CDEBFF")
floor(1200, "FFF3D0"); podium(1201.35, .2)

KICK = tm(0, 1.08, .52); NEW = tm(2, 2.0, 1.0); SWAP = tm(3, 1.05, .35); TWO = tm(4, 1.55, .42); LOVE = tm(4, 2.0, .68); MAIN = tm(5, 1.3, .55); WORLD = tm(5, 2.0, 1.1); TELL = tm(6, 1.0, .45); DROP = END - .34
events(kick=KICK, new=NEW, swap=SWAP, two=TWO, love=LOVE, main=MAIN, world=WORLD, tell=TELL, drop=DROP)
def hearts(t, t0, c, r=2.2, up=2.6):
    for i, h in enumerate(HS):
        v = (t - t0) * .8 - i / 8; u = v % 1; h.location = (c[0] + (i * 3 % 8 / 3.5 - 1) * r + .2 * math.sin(t * 4 + i), c[1] - .3 * (i % 2), c[2] + up * u) if v > 0 else HIDE; h.scale = (max(.01, math.sin(math.pi * u) * 1.25),) * 3; h.rotation_euler = (0, .3 * math.sin(t * 5 + i), 0)
def oust(loser, winner, t, t0, x, k, z=1.2, side=-1):
    """winner が右上から飛び込み、loser が左へ吹っ飛ぶ"""
    f = ease(t, t0 - .22, .22); a = cl((t - t0) / .75); hit = t >= t0
    winner.put((x + 4.6 * (1 - f), -.2, z + 3.4 * (1 - f) + (.3 * abs(math.sin((t - t0) * 7)) * ease(t, t0 + .3, .2) if hit else 0)), t, k, False, bounce(t, t0, .25), .6 * (1 - f), 1 if hit else .5) if t > t0 - .22 else None
    if not hit: loser.put((x, -.1, z + .22 * abs(math.sin(t * 7))), t, k, False, up=.8)
    elif a < 1: loser.put((x + side * 6.5 * a, -1.0, z + 2.6 * math.sin(math.pi * min(1, a * 1.1)) - 1.0 * a), t, k, True, 0, side * 7 * a, 1)
    SM.put((x, -1.5, z + 1.2), t, t0)
def update(t):
    hideall(SO, CA, GU, GU2, GU3, MN, *GS, *HS, *BB, CR, *BI); SM.off()
    if t < CUT[1] or t >= DROP:
        tt = t if t < CUT[1] else -9 + (t - DROP); oust(CA, GU, tt, KICK, 0, 1.25)
        if CUT[1] > t > KICK + .3: hearts(t, KICK + .2, (0, -.9, 3.0), 2.4, 3)
        return [shot(0, 13.6 - .5 * ease(tt, 0, 1), 2.85 + shake(tt, KICK, .2) if tt > 0 else 2.85, 3.6, bg=("burst",) if t < KICK or t >= DROP else ("burst", "B5F2C8", "7FE0A0"), g=(0, -1, 4.6))]
    if t < CUT[2]:
        MN.go((198.2, -.7, 0), t, "", k=1.3, turn=.15, hands=[(-.75, -.2, 1.7 + .15 * math.sin(t * 13)), (.7, -.35, 1.1)]); SO.put((200.95, -.1, 1.17 + .25 * abs(math.sin(t * 6))), t, 1.05, up=.6)
        for i, b in enumerate(BB): u = (t * .35 + i / 9) % 1; b.location = (200 + (i * 4 % 9 / 4 - 1) * 2.8 + .25 * math.sin(t * 3 + i), 1.6, 1.2 + 7 * u); b.scale = (max(.01, math.sin(math.pi * u) * 1.2),) * 3
        return [shot(200, 14.2 - 1.2 * ease(t, CUT[1], 2.2), 2.9, 3.7, bg=("dots", "BFE9FF", "6CC3F5"), m=(198.2, -1, 3.4))]
    if t < CUT[3]:
        f = ease(t, NEW - .2, .2); n = t > NEW; SO.put((398.6 if JA or n else 398.6, -.3, .2 * abs(math.sin(t * 6))), t, 1.05); CA.put((401.45, -.5, 12 * (1 - f) + (.25 * abs(math.sin((t - NEW) * 7)) if n else 0)), t, 1.15, False, bounce(t, NEW, .28), 0, 1 if n else 0); SM.put((401.45, -1.2, 1.0), t, NEW, 2.2)
        return [shot(400, 13.4 - .6 * ease(t, NEW, .3), 2.7 + shake(t, NEW, .16), 3.6, bg=("dots", "FFD0DD", "FFA3BC") if not n else ("burst", "A5DCFF", "7CC6F7"), c=(401.45, -1, 3.4), s=(398.6, -1, 2.4))]
    if t < CUT[4]:
        oust(SO, CA, t, SWAP, 600, 1.2)
        return [shot(600, 13.6 - .8 * ease(t, SWAP, .3), 2.85 + shake(t, SWAP, .2), 3.6, bg=("dots", "FFD0DD", "FFA3BC") if t < SWAP else ("burst", "A5DCFF", "7CC6F7"), c=(600, -1, 4.6))]
    if t < CUT[5]:
        l = t > LOVE; CA.put((800, .1, 1.1), t, 1.05, l, up=0 if l else .6)
        for i, (g, x) in enumerate(((GU2, -1.95), (GU3, 1.95))): t0 = TWO + .22 * i; f = ease(t, t0 - .2, .2); g.put((800 + x, -.3, 1.1 + 12 * (1 - f) + (.35 * abs(math.sin((t - t0) * 7 + i)) if t > t0 else 0)), t, .85, False, bounce(t, t0, .25), 0, 1 if t > t0 else 0, ph=i)
        if l:
            e = ease(t, LOVE, .35); hearts(t, LOVE, (800, -1.4, 2.8), 2.7, 3.2)
            for i, g in enumerate(GS): x = (-2.35, -.95, 1.0, 2.4)[i]; g.go((800 + x + (4 if x > 0 else -4) * (1 - e), -2.5 + .2 * (i % 2), .3 * abs(math.sin(t * 8 + i))), t, "", k=.82, arm=1, turn=.25 * (1 if x < 0 else -1))
        return [shot(800, 14.0 - .5 * ease(t, TWO, .3), 2.7 + shake(t, TWO, .1) + shake(t, TWO + .22, .1), 3.8, bg=("dots", "CFF5DA", "8FE3AE") if t < LOVE else ("burst", "FFC2D1", "FF9DB5"), c=(800, -1, 4.3))]
    if t < CUT[6]:
        w = t > WORLD; g = t > MAIN; GL.scale = (1 if w else .001,) * 3; GL.scale = (max(.001, back(t, WORLD - .1, .4)) if t > WORLD - .1 else .001,) * 3; GL.rotation_euler = (0, .15, t * 1.1)
        GU.put((1000, -1.6 if not w else -2.0, .3 * abs(math.sin(t * 7)) if g else 0), t, 1.35 if not w else 1.12, False, bounce(t, MAIN, .25), 0, 1 if g else .3); f = ease(t, MAIN - .22, .22); k = 1.35 if not w else 1.12; CR.location = (1000, -1.75 if not w else -2.0, GU.o.location.z + 3.05 * k + 9 * (1 - f)); CR.scale = (1.6,) * 3
        MN.go((998.0, -1.0, 0), t, "laugh" if g else "", k=1.1, arm=1 if g else 0) if not w else None
        if w:
            for i, (o, s_) in enumerate(((GU2, 0), (GU3, math.pi))): a = t * 2.2 + s_; o.put((1000 + 2.75 * math.cos(a), 1.6 + 2.9 * math.sin(a), 4.6 + .5 * math.sin(a + 1)), t, .5, up=1)
        return [shot(1000, 13.6 - .8 * ease(t, MAIN, .3) + .9 * ease(t, WORLD - .1, .3), 2.8 + shake(t, MAIN, .16) + shake(t, WORLD, .12), 3.6, bg=("burst",) if g and not w else ("dots", "CFF5DA", "8FE3AE") if not g else ("speed",), g=(1000, -1.6, 5.4))]
    p = t > TELL; GU.put((1201.35, 0, 1.2 + .28 * abs(math.sin(t * 7))), t, .95, False, 0, 0, 1 if p else .2)
    for i, g in enumerate((GS[0], GS[1], GS[3])): g.go((1198.0 + 1.0 * i, (-1.6, -2.3, -1.7)[i] + .3, .22 * abs(math.sin(t * 8 + i)) if p else 0), t, "", k=.98, turn=.3, hands=[(-.6, -.1, .8), (.78, -.3, 1.5 + .1 * math.sin(t * 14 + i))] if p else None, ph=i)
    if p: hearts(t, TELL - .1, (1200.6, -1.2, 2.8), 2.2, 3.0)
    return [shot(1200, 13.4 - .6 * ease(t, TELL, .3), 2.7 + shake(t, TELL, .08), 3.6, bg=("dots", "FFE3A6", "FFC861") if not p else ("burst", "FFC2D1", "FF9DB5"), c=(1199, -1.6, 2.5), g=(1201.35, -1, 4.2))]
run(update)
