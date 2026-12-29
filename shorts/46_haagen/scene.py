"""アイスの中の空気：同じ大きさのアイスを押すと片方だけしぼむ → 空気くん登場 → 混ぜてふくらむ → 軽い/重い → 空気お断り → 天びん → 断面で種明かし → また冒頭へ"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../common"))
from comic_shock import *
class Cup(Thing):
    """カップアイス。s.i がアイスの山（たてに縮められる）"""
    def __init__(s, c, rim, ice):
        s.base(.95, M(c), hz=.7); cone(.72, 1.0, 1.35, (0, 0, .72), M(c), s.b); cyl(1.07, .16, (0, 0, 1.42), M(rim), s.b, .04); s.i = empty((0, 0, 1.46), s.b)
        for r, z in ((.93, .1), (.7, .62), (.4, 1.02)): ball(r, (0, 0, z), M(ice), s.i, (1, 1, .72))
        s.f = SFace(s.b, 0, -.88, .84, 1.5)
    def ice(s, h, w=1): s.i.scale = (w, w, max(.02, h)); return s
class Air(Thing):
    def __init__(s, r=.55): s.base(r, M("DDF6FF"), hz=.55, r=.13); [setattr(f, "scale", (.001,) * 3) for f in s.l.ft]; ball(r, (0, 0, .55), M("BDEBFF"), s.b); ball(r * .22, (-r * .45, -r * .72, .55 + r * .5), M("FFFFFF"), s.b); s.f = SFace(s.b, 0, -r * .98, .55, r * 1.9)
def glove():
    e = empty(); ball(.72, (0, 0, 0), M("FFD2A6"), e, (1.1, 1, .85)); [ball(.22, (-.5 + .33 * i, -.55, -.12), M("FFD2A6"), e) for i in range(4)]; cyl(.5, .4, (0, 0, .75), M("FFFFFF"), e, .06); cyl(.42, 5, (0, 0, 3.4), M("3A86FF"), e); return e
class Slice:
    """カップの断面。穴＝空気"""
    def __init__(s, c, ice, holes):
        s.o = empty(); prism([(-.95, 0), (.95, 0), (1.32, 2.6), (-1.32, 2.6)], .5, (0, .1, 0), M(c), s.o); prism([(-.8, .16), (.8, .16), (1.14, 2.5), (-1.14, 2.5)], .5, (0, -.02, 0), M(ice), s.o, .02)
        for x, z, r in holes: cyl(r, .5, (x, -.06, z), M("9ADFFF"), s.o, 0, (math.pi / 2, 0, 0), 28)
        s.f = SFace(s.o, 0, -.36, 1.25, 1.7)
F, R_ = Cup("36B3E6", "FFFFFF", "FFF3C9"), Cup("B3223F", "FFD23F", "FFE9A8"); GL, GR_ = glove(), glove(); PF = [puff("FFFFFF") for _ in range(6)]
AR = [Air() for _ in range(8)]; BIG_ = Air(1.15); ME = Shock(0); ME2 = Shock(3); CL_ = [cloud() for _ in range(3)]
for i, x in enumerate((0, 200, 400, 600, 800, 1000, 1200, 1400)): floor(x, ("FFC94A", "BFE9FF", "FFD9DE", "CFF3FF", "C9A7E8", "FFE08A", "BFE9FF", "FFC94A")[i])
# まぜる機械
BO = empty((400, 0, 0)); cone(1.3, 2.1, 1.8, (0, 0, 1.0), M("C9D3E6"), BO, 48); cyl(2.2, .18, (0, 0, 1.95), M("FFFFFF"), BO, .05); BF = Face(BO, 0, -1.82, 1.15, 2.6); MX = empty((400, 0, 1.9)); [ball(r, (0, 0, z), M("FFF3C9"), MX, (1, 1, .7)) for r, z in ((1.95, 0), (1.5, .85), (.9, 1.55))]
WH_ = empty(); cyl(.1, 5, (0, 0, 3.2), M("6B7590"), WH_)
for i in range(3): q = math.pi * i / 3; line([(.75 * math.sin(math.pi * j / 10) * math.cos(q), .75 * math.sin(math.pi * j / 10) * math.sin(q), .8 - .0 - 1.0 * math.cos(math.pi * j / 10) * -1 - .4) for j in range(11)], .05, M("6B7590"), WH_)
# 天びん
BA = empty((1000, .3, 0)); cone(1.1, .22, 2.5, (0, 0, 1.2), M("6C5AA8"), BA); BM = empty((0, 0, 2.6), BA); box((5.0, .4, .22), (0, 0, 0), M("8E7BD0"), BM); ball(.3, (0, -.1, 0), M("FFD23F"), BM)
r_ = random.Random(3); many = [(x, z, .1 + .05 * r_.random() + (.05 if (i + j) % 2 else 0)) for j, z in enumerate((.42, .8, 1.2, 1.6, 2.0, 2.3)) for i, x in enumerate((-.78, -.42, 0, .42, .78)) if not (.95 < z < 1.7 and abs(x) < .7) and abs(x) < .7 + .16 * z]
S1, S2 = Slice("36B3E6", "FFF3C9", many), Slice("B3223F", "FFE9A8", [(-.62, .5, .09), (.55, 2.15, .1), (-.5, 2.05, .08), (.6, .7, .07)]); LD = [box((3.0, .16, 3.0), HIDE, M(c), None, .12) for c in ("36B3E6", "B3223F")]
HIT = .42; AIR = tm(1, 2.0); PUF = tm(2, 2.0); HEV = tm(3, 2.0); DON = tm(3, 3.0); REJ = tm(4, 1.0); TIP = tm(5, 1.0); OPN = tm(6, 1.0); DROP = END - .3
events(hit=HIT, air=AIR, puf=PUF, hev=HEV, don=DON, rej=REJ, tip=TIP, opn=OPN, drop=DROP)
ALL = [F, R_, GL, GR_, PF, AR, BIG_, ME, ME2, CL_, WH_, S1, S2, LD]
def hook(t):
    u = 0 if t >= DROP else t; e = ease(u, HIT, .22); d = ease(u, HIT - .18, .18); b = u > HIT
    F.ice(1 - .86 * e, 1 + .1 * e).put((-1.45, 0, 0), t, "shock" if b else "", 1.25, sq=bounce(u, HIT, .2) if b else 0); R_.ice(1).put((1.45, 0, 0), t, "grin" if b else "", 1.25, arm=ease(u, HIT + .7, .2), sq=bounce(u, HIT, .1) if b else 0)
    up = 1.6 * ease(u, HIT + .55, .3); GL.location = (-1.45, 0, 7.4 - 3.0 * d - 1.35 * e + up * 2.6); GR_.location = (1.45 + shake(u, HIT, .25), 0, 7.4 - 3.0 * d + .5 * abs(math.sin((u - HIT) * 9)) * math.exp(-(u - HIT) * 3) * b + up * 1.7)
    if b:
        for i, p in enumerate(PF): w = (u - HIT) * 1.5; q = (-1 if i % 2 else 1); p.location = (-1.45 + q * (.9 + w * (1.4 + .3 * i)), -.9, 2.2 + .5 * (i // 2) + w); p.scale = (max(.001, .75 * (1 - w)),) * 3
    return [shot(0, 13.0 - .6 * ease(u, HIT + .7, .4), 2.7 + shake(u, HIT, .22), 3.6, bg=("burst",), l=(-1.45, -1, 3.0), r=(1.45, -1, 4.2))]
def update(t):
    gone(*ALL)
    if t < CUT[1] or t >= DROP: return hook(t)
    if t < CUT[2]:
        F.ice(1.0 + .05 * math.sin(t * 12)).put((200, .6, 0), t, "shock" if t > AIR else "", 1.45, rot=.04 * math.sin(t * 18)); z = ease(t, tm(1, 1.0), .8)
        for i, a in enumerate(AR):
            w = back(t, tm(1, 1.0) + .1 * i, .35); q = -1 if i % 2 else 1; a.put((200 + q * (1.0 + .45 * (i // 2)) * w, .2 - .5 * w, 1.9 + (1.0 + .85 * (i // 2)) * w * .95 + .15 * math.sin(t * 5 + i)), t, "", .85 * max(.001, w), arm=1, ph=i)
        if t > AIR: BIG_.put((200, -2.2, 1.5 + .12 * math.sin(t * 6)), t, "", 1.05 * back(t, AIR, .28), arm=1)
        return [shot(200, 13.4 - 2.0 * z + .5 * ease(t, AIR, .2), 3.0 + shake(t, AIR, .15), 4.0, bg=("dots",) if t < AIR else ("burst", "A8E6FF", "6CC3F5"), c=(200, -2.2, 3.9))]
    if t < CUT[3]:
        g = back(t, PUF, .45) if t > PUF else 0; m = ease(t, CUT[2], 1.5); MX.scale = (1, 1, .35 + .3 * m + .85 * g); MX.location.z = 1.9 + 1.05 * g; BO.rotation_euler = (0, .05 * math.sin(t * 24), 0); BF.set(t)
        WH_.location = (400 + .5 * math.cos(t * 14), .5 * math.sin(t * 14), 2.4 + 4.5 * ease(t, PUF - .1, .25)); WH_.rotation_euler = (0, 0, t * 25)
        for i, a in enumerate(AR):
            u = (t - tm(2, 1.0) + .35 - i * .13) / .55
            if 0 < u < 1: q = -1 if i % 2 else 1; a.put((400 + q * 2.9 * (1 - u), -.5, 3.2 + 2.6 * math.sin(math.pi * u) * .8 - .6 * u), t, "", .8, arm=1)
        return [shot(400, 14.2 + .8 * ease(t, PUF, .25), 3.0 + shake(t, PUF, .16), 4.0, bg=("speed", "FFE0E6", "FFFFFF", "FFB3C4") if t < PUF else ("burst", "FFD0DC", "FF9DB6"), c=(400, -1, 5.6), l=(398.1, -1, 4.4))]
    if t < CUT[4]:
        e = ease(t, HEV - .12, .25); u, d = split(e, 900); fl = .55 + .25 * math.sin(t * 3); F.ice(1.15, 1.05).put((600, 0, fl), t, "", 1.15, arm=1, rot=.08 * math.sin(t * 4)); [setattr(c, "location", (600 + 2.0 * math.cos(i * 2.1 + t * .5), 1.8, 1.0 + 1.7 * i)) for i, c in enumerate(CL_)]
        for i in range(4): AR[i].put((600 + (-2.1, 2.1, -1.7, 1.8)[i], -.3, (1.1, 1.7, 3.1, 3.4)[i] + .2 * math.sin(t * 4 + i)), t, "", .7, arm=1, ph=i)
        o = [shot(600, 13.4 + 2.8 * e, 2.3 + .1 * e, 3.4, poly=u if e > 0 else FULL, bg=("dots",), c=(600, -1, 4.2))]
        if e > 0:
            f = cl((t - DON + .22) / .22) ** 2; R_.ice(.95).put((800, 0, 6.5 * (1 - f)), t, "grin" if t > DON else "", 1.12, sq=bounce(t, DON, .2)); ME.go((797.6, .2, 0), t, "shock" if t > DON else "", k=1.05, up=hop(t, DON, .4, .8), arm=1 if t > DON else 0); ME2.go((802.4, .2, 0), t, "shock" if t > DON else "", k=1.05, up=hop(t, DON, .45, .9), arm=1 if t > DON else 0)
            o.append(shot(800, 14.5, .95 + shake(t, DON, .3), 2.4, poly=d, bg=("gloom", "B9A8E0", "6C5AA8") if t < DON else ("burst",), dd=(800, -1, 3.4)))
        return o
    if t < CUT[5]:
        b = t > REJ; R_.ice(1).put((801.2, 0, 0), t, "grin" if b else "", 1.5, arm=1 if b else .2, sq=bounce(t, REJ, .15))
        for i, a in enumerate(AR):
            if i < 2: a.put((801.2 + (-.45, .5)[i], -1.0, 3.05 + (.2, .5)[i]), t, "", .55, arm=0, ph=i); continue
            w = max(0, t - REJ - .06 * (i - 2)); x = 799.4 - .62 * (i - 2) * .9 + .25 * math.sin(t * 12 + i) * (0 if w else 1); a.put((x - 6.5 * w, -.6 - .25 * (i % 2), .15 + .9 * (i % 3) + 7 * w - 7 * w * w), t, "shock" if w else "", .85, arm=1 if w else .3, run=0 if w else 1, rot=-9 * w, ph=i)
        return [shot(800, 13.6 - .8 * ease(t, REJ, .2), 2.5 + shake(t, REJ, .2), 3.6, bg=("dots", "E6D6FA", "C3A4EE") if not b else ("burst",), c=(801.2, -1, 4.4), l=(798.6, -1, 3.2))]
    if t < CUT[6]:
        k = back(t, TIP, .35) if t > TIP else 0; a = .05 * math.sin(t * 8) * (1 - cl(k)) + .3 * k; BM.rotation_euler = (0, a, 0); dx, dz = 2.0 * math.cos(a), 2.0 * math.sin(a); fly = max(0, t - TIP) if t > TIP else 0
        F.ice(1).put((1000 - dx, .2, 2.6 + dz + hop(t, TIP, .5, 1.3)), t, "shock" if fly else "", 1.0, rot=a, arm=1 if fly else 0); R_.ice(1).put((1000 + dx, .2, 2.6 - dz), t, "grin" if fly else "", 1.0, rot=a, sq=bounce(t, TIP, .18), arm=0)
        return [shot(1000, 14.6 - .3 * ease(t, TIP, .2), 3.2 + shake(t, TIP + .1, .22), 4.0, bg=("dots", "FFF0B8", "FFD75E") if not fly else ("burst",), l=(1000 - dx, -1, 5.6 + dz), r=(1000 + dx, -1, 5.3 - dz))]
    o = t > OPN; w = max(0, t - OPN)
    for s, l, q in ((S1, LD[0], -1), (S2, LD[1], 1)): s.o.location = (1200 + q * 1.45, 0, .1); s.o.scale = (1.05 + .1 * bounce(t, OPN, 1),) * 3; s.f.set(t, "" if q < 0 else "grin" if o else ""); l.location = (1200 + q * (1.45 + 5 * w), -.75 - 2 * w, 1.6 + 6 * w - 5 * w * w); l.rotation_euler = (0, q * 7 * w, 0)
    gone(LD)
    if not o: gone(S1, S2); F.ice(1).put((1198.55, 0, 0), t, "", 1.22); R_.ice(1).put((1201.45, 0, 0), t, "", 1.22, ph=1)
    return [shot(1200, 12.2, 1.9 + shake(t, OPN, .16), 3.2, bg=("dots",) if not o else ("burst",), l=(1198.55, -1, 3.2), r=(1201.45, -1, 3.2))]
if __name__ == "__main__": run(update)
