"""チョコを大きくしたバーコード：小さなチョコがドンッと巨大化 → 犯人の影 → 1979年の駄菓子屋 → レジで止められる → はみ出すシール → 3センチ角に変身 → コンビニの棚 → すき間にピタッ → また冒頭へ"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../common"))
from comic_shock import *
def bars(parent, w, h, y, z, dark="1A1420", x=0):
    """しま模様（読み取れない、かざりのバーコード）"""
    W_ = (2, 1, 1, 3, 1, 2, 1, 1, 2, 3, 1, 1, 2, 1, 3, 1, 1, 2, 1); G_ = (1, 2, 1, 1, 2, 1, 1, 2, 1, 1, 2, 1, 1, 2, 1, 1, 1, 1, 0); u = w / (sum(W_) + sum(G_)); p = x - w / 2
    for a, g in zip(W_, G_): box((a * u, .05, h), (p + a * u / 2, y, z), M(dark), parent, 0); p += (a + g) * u
def tile(c, top, b):
    """四角いチョコの体（上がすこし細い台形）。底は z=0、高さ1.5"""
    m = M(c); o = box((1.7, 1.3, 1.5), (0, 0, .75), m, b, .14)
    for v in o.data.vertices:
        if v.co.z > 0: v.co.x *= .84; v.co.y *= .84
    box((1.12, .8, .16), (0, 0, 1.52), M(top), b, .06); return o
class Choco(Thing):
    def __init__(s, c="8A4B2A", top="B56B3C", code=False):
        s.base(.85, M(c), hz=.75); tile(c, top, s.b); s.f = SFace(s.b, 0, -.66, 1.02 if code else .9, 1.25)
        if code: s.c = empty((0, -.71, .36), s.b); box((1.3, .06, .46), (0, 0, 0), M("FFFFFF"), s.c, .02); bars(s.c, 1.1, .32, -.03, 0)
class Bar(Thing):
    """犯人のバーコード。shadow=True で黒い影"""
    def __init__(s, shadow=False):
        w, d = ("1A1420", "1A1420") if shadow else ("FFFFFF", "1A1420"); s.base(1.3, M(w), hz=1.1, r=.2, fx=.6); box((2.6, .4, 2.5), (0, 0, 1.3), M(w), s.b, .1)
        bars(s.b, 2.2, .95, -.2, .68, d); s.f = SFace(s.b, 0, -.24, 1.85, 1.9, M("FFFFFF") if shadow else None)
class Reg(Thing):
    """レジ。画面が顔になっている"""
    def __init__(s):
        s.base(1.0, M("DDE3F0"), hz=.9); box((2.1, 1.3, .9), (0, 0, .5), M("DDE3F0"), s.b, .1); box((.3, .3, .6), (0, .2, 1.1), M("8B94AD"), s.b); s.r = box((1.9, .3, 1.35), (0, 0, 1.85), M("3A4668"), s.b, .1); box((1.65, .34, 1.1), (0, -.01, 1.85), M("BDF3E2"), s.b, .06)
        [box((.22, .1, .14), (-.6 + .3 * i, -.65, .35 + .22 * j), M("5B6480"), s.b, .02) for i in range(5) for j in range(2)]; s.f = SFace(s.b, 0, -.2, 1.92, 1.5)
C1, C2, C3, CB = Choco(), Choco(), Choco(), Choco(code=True); BS, BR = Bar(True), Bar(); RG = Reg(); RG2 = Reg(); CB2 = Choco(code=True); KID = Shock(0); ST = Shock(4, "2FA36B"); PP = [Shock(i) for i in (1, 3, 8)]
floor(0, "FFC94A")
# 1979年の駄菓子屋
floor(200, "C98B4E"); box((14, .3, 14), (200, 3.2, 6.9), M("F0CF9A"), bevel=0); box((6.0, 1.5, 1.5), (200, .9, .75), M("9C5A2E"), bevel=.06)
[box((6.6, .9, .16), (200, 2.7, z), M("8A4B2A"), bevel=.03) for z in (3.4, 5.2)]
for i in range(6): cyl(.42, .95, (197.6 + i * .96, 2.6, 3.98), M(("FF8A8A", "8FD8FF", "FFE08A", "9BE0A8", "D6A8FF", "FFB07A")[i]), None, .08); cyl(.34, .16, (197.6 + i * .96, 2.6, 4.52), M("E0263C"), None, .03)
for i in range(5): box((.85, .5, .95 - .2 * (i % 2)), (197.9 + i * 1.06, 2.6, 5.76 - .1 * (i % 2)), M(("FFB400", "FF6B6B", "5CC8E8", "7BC96F", "C38BFF")[i]), None, .05)
aw = empty((200, 1.2, 7.4)); [box((.82, 1.6, .16), (-3.28 + .82 * i, 0, 0), M(("E0263C", "FFFFFF")[i % 2]), aw, .02) for i in range(9)]; aw.rotation_euler = (.35, 0, 0); CO = coin(1)
# コンビニのレジ
floor(400, "DCEBF5"); box((14, .3, 14), (400, 3.2, 6.9), M("F3FAFF"), bevel=0); [box((14, .1, .34), (400, 3.0, z), M(c), bevel=0) for z, c in ((7.2, "2FA36B"), (7.6, "FF9A3C"))]; box((7.4, 1.9, 1.5), (400, .2, .75), M("FFFFFF"), bevel=.06); box((7.5, 2.0, .16), (400, .2, 1.5), M("2FA36B"), bevel=.04)
LZ = box((3.0, .05, .07), HIDE, M("FF1F3D"), bevel=0)
floor(600, "FFD9DE"); SK = empty(); box((3.5, .1, 1.5), (0, 0, 0), M("FFFFFF"), SK, .04); bars(SK, 3.0, 1.1, -.05, 0)
floor(800, "FFE08A"); floor(1000, "DCEBF5"); box((7.4, 1.9, 1.5), (1000, .2, .75), M("FFFFFF"), bevel=.06); box((7.5, 2.0, .16), (1000, .2, 1.5), M("2FA36B"), bevel=.04); LZ2 = box((3.0, .05, .07), HIDE, M("29E07A"), bevel=0)
# 棚
def shelf(x, zs, w=8): floor(x, "DCEBF5"); [box((w, 1.8, .2), (x, .5, z), M("FFFFFF"), bevel=.04) for z in zs]; box((w, .1, 9), (x, 1.6, 4.4), M("CFE3F2"), bevel=0); [box((w, .08, .24), (x, -.42, z), M("2FA36B"), bevel=.02) for z in zs]
shelf(1200, (.9, 3.2, 5.5)); SH = []
for j, z in enumerate((3.32, 5.62)):
    for i in range(4): c = Choco(*(("8A4B2A", "B56B3C"), ("E98FB0", "FFC2D6"), ("F3E3C2", "FFFFFF"), ("6FAE6A", "A6D89B"))[(i + j) % 4]); SH.append((c, 1197.6 + i * 1.6, z, i + j * 2))
shelf(1400, (.9, 4.4)); GD = []
for x, c in ((-2.35, "FF8A5B"), (2.35, "5CC8E8")): box((1.9, 1.1, 2.6), (1400 + x, .2, 2.3), M(c), None, .12); box((1.3, .1, .9), (1400 + x, -.38, 2.6), M("FFFFFF"), None, .05); Face(None, 1400 + x, -.46, 2.65, 1.3)
[box((1.5, 1.0, 1.5), (1397.6 + i * 1.6, .3, 5.25), M(("FFB400", "C38BFF", "FF6B6B", "7BC96F")[i]), None, .1) for i in range(4)]

BIG = .5; CUL = tm(0, 2.0, .85); REV = tm(0, 3.0, 1.0); YEN = tm(1, 2.0, 2.0); BZ = tm(2, 2.0, 1.15); OVR = tm(3, 1.0, 1.0); GRO = tm(4, 1.0, 1.0); P20 = tm(4, 2.0, 2.0); UP = tm(5, 1.0, 1.0); FIT = tm(6, 1.0, 1.0); PIT = tm(6, 1.7, 1.7); DROP = END - .3
events(big=BIG, cul=CUL, rev=REV, yen=YEN, bz=BZ, ovr=OVR, gro=GRO, p20=P20, up=UP, fit=FIT, pit=PIT, drop=DROP)
ALL = [C1, C2, C3, CB, CB2, BS, BR, RG, RG2, KID, ST, PP, CO, LZ, LZ2, SK] + [s[0] for s in SH]
def hook(t):
    if t >= DROP: C1.put((0, 0, 0), t, "", .75); return [shot(0, 12.6, 2.6, 3.6, bg=("burst",), c=(0, 0, 1.4))]
    g = back(t, BIG, .3) if t > BIG else 0; k = .75 + 1.55 * g; e = ease(t, CUL - .1, .3)
    C1.put((-1.25 * e, 1.2 * e, 0), t, "shock" if t > BIG else "", k * (1 - .32 * e), arm=1 if t > BIG else 0, sq=bounce(t, BIG + .1, .25))
    if t > CUL - .1:
        r = t >= REV; (BR if r else BS).put((1.3 + 5 * (1 - e), -1.0, 0), t, "grin", .88 + .06 * bounce(t, REV, 1), rot=.04 * math.sin(t * 9), sq=bounce(t, REV, .2))
    z = shake(t, BIG + .05, .22) + shake(t, REV, .2)
    return [shot(0, 12.6 - .5 * ease(t, REV, .2), 2.6 + z, 3.6, bg=("burst",) if t > REV or t < CUL else ("gloom", "7C6BB0", "3E3270"), c=(0, 0, 4.6), b=(1.35, -1, 3.0))]
def update(t):
    gone(*ALL)
    if t < CUT[1] or t >= DROP: return hook(t)
    if t < CUT[2]:
        a = ease(t, CUT[1], .4); C1.put((200.9, .3, 1.5), t, "", .72, arm=.4 + .4 * math.sin(t * 6)); KID.go((198.5, -1.4, 0), t, "", k=1.25, turn=.25, hands=[(-.62, -.3, .8), (.72, -.45, 1.55 + .1 * math.sin(t * 9))]); y = ease(t, YEN - .1, .3)
        if t > YEN - .1: CO.location = (199.55, -1.9, 2.05 + .5 * y); CO.scale = (1.5 * y + .01,) * 3; CO.rotation_euler = (0, 0, t * 5)
        return [shot(200, 14.2 - 1.8 * ease(t, CUT[1], 3.5), 3.2, 4.2, bg=("dots",), c=(200.9, -.3, 2.9), y=(199.55, -1.9, 3.0))]
    if t < CUT[3]:
        e = ease(t, CUT[2], .5); b = t > BZ; C2.put((398.6 - 3 * (1 - e), -.1, 1.58 + hop(t, CUT[2], .5, .8)), t, "shock" if b else "", .74, arm=1 if b else 0, rot=.12 * math.sin(t * 40) * math.exp(-(t - BZ) * 3) if b else 0); RG.put((400.9, -.2, 1.42), t, "grin" if b else "", .95, sq=bounce(t, BZ, .12), arm=1 if b else 0); ST.go((400.4, 2.0, 1.2), t, "flat" if b else "", k=1.35)
        if BZ - .5 < t: LZ.location = (398.6, -.9, 1.9 + .8 * abs(math.sin(t * 9)))
        return [shot(400, 12.8 - .9 * ease(t, BZ, .2), 3.1 + shake(t, BZ, .15), 4.2, bg=("dots",), c=(398.6, -.5, 3.2), r=(400.9, -.6, 4.0))]
    if t < CUT[4]:
        f = ease(t, OVR - .3, .25); C3.put((600, 0, 0), t, "shock" if t > OVR else "", 1.15, arm=1 if t < OVR else .3, sq=bounce(t, OVR, .3), rot=.07 * math.sin(t * 14) if t > OVR else 0)
        SK.location = (600, -1.25, 6.6 - 6.12 * f); SK.rotation_euler = (0, (.5 * (1 - f) + .07 * math.sin(t * 14)), 0); SK.scale = (1.05, 1.05, .74)
        return [shot(600, 11.2 - .8 * ease(t, OVR, .2), 1.9 + shake(t, OVR, .15), 3.0, bg=("dots", "FFD0DC", "FF9DB6") if t < OVR else ("gloom", "B9A8E0", "6C5AA8"), s=(600, -1.2, 2.3), l=(598.2, -1.2, .8), r=(601.8, -1.2, .8))]
    if t < CUT[5]:
        k = .8 + .95 * back(t, GRO, .5) if t > GRO else .8 + .04 * math.sin(t * 40) * ease(t, CUT[4], 1); (CB if t > GRO + .12 else C1).put((800, 0, 0), t, "" if t > GRO + .3 else "sad" if t < CUT[4] + .4 else "grin", k, arm=1 if t > GRO else 0, sq=bounce(t, GRO + .3, .15))
        return [shot(800, 8.6 + 4 * ease(t, GRO - .05, .25), 1.6 + .6 * ease(t, GRO - .05, .25) + shake(t, GRO + .1, .2), 3.4, bg=("burst",) if t > GRO - .1 else ("speed", "FFE9B0", "FFFFFF", "FFC94A"), c=(800, -1, 3.2), l=(800 - .85 * k, -.65 * k, 0), r=(800 + .85 * k, -.65 * k, 0))]
    if t < CUT[6]:
        e = ease(t, UP - .1, .25); u, d = split(e, 900); x = 995 + 5.4 * ease(t, CUT[5] - .1, .75); CB2.put((x - 1.9, -.2, 1.58), t, "", .8, arm=1, run=.3); RG2.put((1001.2, -.2, 1.42), t, "", .95, arm=1, sq=bounce(t, CUT[5] + .5, .15)); LZ2.location = (998.5, -1.1, 1.9 + .7 * abs(math.sin(t * 9)))
        o = [shot(1000, 12.6, 2.9, 3.8, poly=u if e > 0 else FULL, bg=("dots", "C9F5DC", "7FDDAA"), r=(1001.2, -.6, 3.9))]
        if e > 0:
            for i, (c, x, z, p) in enumerate(SH): c.put((x, -.1, z + .12 * abs(math.sin(t * 9 + p))), t, "", .74 * max(.01, back(t, UP + .03 * i, .25)), arm=1, ph=p)
            for i, p in enumerate(PP): p.go((1198.1 + 1.9 * i, -2.2, 0), t, "", k=1.25, ph=i, arm=1, turn=0)
            o.append(shot(1200, 13.6, 3.9, 4.6, poly=d, bg=("burst",)))
        return o
    g = ease(t, FIT, .3); p_ = ease(t, PIT - .2, .2); tr = 1 - p_                                  # すき間に入る前は、すこし横に太い
    CB.put((1400, -2.4 * tr + .0, 1.0 * p_ + 1.4 * math.sin(math.pi * min(1, p_)) * .5), t, "" if t > PIT else "sad" if t > FIT and t < PIT - .35 else "", 1.0 + .42 * (1 - g) + .2 * g, arm=1 if t > PIT else 0, sq=bounce(t, PIT, .16) + .25 * math.sin(g * math.pi), rot=.06 * math.sin(t * 12) if t < PIT - .2 else 0)
    return [shot(1400, 12.8 - 1.0 * ease(t, PIT, .25), 2.9 + shake(t, PIT, .14), 3.8, bg=("dots",), c=(1400, -1, 3.0))]
if __name__ == "__main__": run(update)
