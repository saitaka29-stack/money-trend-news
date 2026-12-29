"""大きいのに負けたバーガー：リングで転ぶ → 1/4が人気者 → 1/3登場 → 素通り → 勘違い → 3と4、本当の大きさ → またリングへ"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../common"))
from comic_props import *
BUN, PAT, W_ = M("F0A94B"), M("7A4226"), M("FFFFFF")
class Burger:
    def __init__(s, ph=.4, glove="FF3B3B", hat=False):
        s.o = empty(); s.b = empty((0, 0, 0), s.o); b = s.b; z = .38
        cyl(1.12, .4, (0, 0, .3), BUN, b, .12); [ball(.24, (q * .5, -.3, .08), M("2A2438"), s.o, (1, 1.4, .6)) for q in (-1, 1)]
        for i in range(14): q = 2 * math.pi * i / 14; ball(.26, (1.02 * math.cos(q), 1.02 * math.sin(q), .54), M("5CC83F"), b, (1, 1, .42), 12)
        cyl(1.18, ph, (0, 0, .58 + ph / 2), PAT, b, .1); z = .6 + ph
        box((1.8, 1.8, .07), (0, 0, z + .03), M("FFD23F"), b, .02).rotation_euler = (0, 0, math.pi / 4); cyl(1.1, .14, (0, 0, z + .13), M("F2493D"), b, .03); z += .2
        dome(1.22, 1.0, (0, 0, z), BUN, b); s.top = z + 1.0
        for x, y, u in ((0, -.35, .93), (.5, -.2, .86), (-.5, -.2, .86), (.25, .3, .92), (-.3, .3, .9)): ball(.07, (x, y, z + u), M("FFF3D0"), b, (1, 1.5, .7), 10)
        s.f = Face(b, 0, -1.17, z + .38, 1.55); s.h = [ball(.36, HIDE, M(glove), b, seg=20) for _ in (0, 1)]; s.c = crown(b, (0, -.05, z + .95), 1.0) if hat else None
    def put(s, loc, t, k=1, sad=False, rot=0, sq=0, arm=0, ph=0, turn=0):
        """arm 0=かまえ 1=ばんざい 2=だらん"""
        s.o.location = loc; s.o.scale = (k * (1 + sq * .6), k * (1 + sq * .6), k * (1 - sq)); s.o.rotation_euler = (0, rot, turn); s.f.set(t, sad, ph); s.b.location.z = .05 * abs(math.sin(t * 7 + ph))
        for q, h in zip((-1, 1), s.h): h.location = ((q * 1.2, -.75, .95 + .12 * math.sin(t * 12 + q)), (q * 1.45, -.3, 2.2 + .15 * math.sin(t * 20 + q)), (q * 1.4, -.35, .45))[arm]
    def off(s): s.o.location = HIDE
def wedge(r, a0, a1, d, m):
    n = max(3, int((a1 - a0) / .12)); return prism([(0, 0)] + [(r * math.cos(a0 + (a1 - a0) * i / n), r * math.sin(a0 + (a1 - a0) * i / n)) for i in range(n + 1)], d, (0, 0, 0), m, None, .03)

BIG, SML = Burger(.72, "FF3B3B"), Burger(.32, "3A86FF", True); PP = [Person(i) for i in range(5)]; ASK = Person(1, True)
# リング
floor(0, "DDEBFA"); box((7.6, 6, .5), (0, .3, -.1), M("FFF3DC"), bevel=.08)
for z, c in ((1.0, "FF5A5F"), (1.8, "FFFFFF"), (2.6, "3A86FF")): line([(-4.6, 2.9, z), (4.6, 2.9, z)], .07, M(c))
for q in (-1, 1): cyl(.17, 3.2, (q * 3.3, 2.9, 1.5), M("FFD23F"))
# 80年代の店
A1 = 200
floor(A1, "FFE9F0")
for i in range(8):
    for j in range(7):
        if (i + j) % 2: box((1.3, 1.3, .04), (A1 - 4.55 + i * 1.3, 3.2 - j * 1.3, .01), M("FF8FA8"), bevel=0)
cyl(1.75, .55, (A1, .6, .27), M("FFD23F"), bevel=.08); cyl(1.5, .3, (A1, .6, .68), W_, bevel=.06)
# 比べる台
A2 = 400; floor(A2, "FFF0C9"); box((3.0, 2.6, .5), (A2 - 1.6, 0, .25), M("FF7A6B"), bevel=.08); box((2.6, 2.4, .5), (A2 + 1.75, 0, .25), M("6BA6FF"), bevel=.08)
# だれも来ない / 走る人
A3 = 600; floor(A3, "C6CCE6"); box((3.2, 2.6, .5), (A3, .3, .25), M("8E99C4"), bevel=.08)
A4 = 800; floor(A4, "FFF0C9")
A5 = 1000; floor(A5, "E4F0FF")
A6 = 1200; floor(A6, "F1E6FF"); A7 = 1400; floor(A7, "FFF3DC")
# 数字のキャラ
def digit(s, c):
    e = empty(); o = text(s, 3.4, (0, 0, 1.3), M(c), e); o.data.extrude = .35; o.data.bevel_depth = .05; return e, Face(e, *((.05, -.46, 1.42, .8) if s == '3' else (.1, -.46, .84, .8)))
D3, F3 = digit("3", "FF5A5F"); D4, F4 = digit("4", "3A86FF")
# 本当の大きさ：同じ丸を3つと4つに切る
AX = 1600
WA = [wedge(1.36, math.pi / 2 - 2 * math.pi / 3 * (i + 1) + 0, math.pi / 2 - 2 * math.pi / 3 * i, .4, M("FF7A4D" if i == 0 else "7A4226")) for i in range(3)]
WB = [wedge(1.36, math.pi / 2 - math.pi / 2 * (i + 1), math.pi / 2 - math.pi / 2 * i, .4, M("6BA6FF" if i == 0 else "7A4226")) for i in range(4)]

LAND = .18; KO = tm(0, 3.05, 2.1); B2 = tm(2, 2.0, .55); SAME = tm(2, 3.0, 1.0); SHUN = tm(3, 1.0, .35); THINK = tm(4, 2.0, 1.55); PIE = tm(5, 1.35, .72); H6 = tm(6, 1.0, 1.0); L6 = tm(6, 2.0, 1.55); UP = END - .34
events(land=LAND, ko=KO, b2=B2, same=SAME, shun=SHUN, think=THINK, pie=PIE, h6=H6, l6=L6, up=UP)
def ring(t, ko, up=0):
    e = back(t, ko, .35) if ko else 1
    BIG.put((-1.35 - .15 * e, 0, .18 + 7 * up), t, 1.22, sad=e > .3, rot=-.95 * e * (1 - min(1, up * 3)), sq=bounce(t, LAND), arm=2 if e > .3 else 0)
    if e > .02: BIG.o.location.x += 1.0 * e * (1 - up); BIG.o.location.z += .85 * e * (1 - min(1, up * 3))
    SML.put((1.75, -.3, .18 + (.5 * abs(math.sin((t - (ko or 0)) * 8)) if e > .5 else 0)), t, .82, arm=1 if e > .5 else 0, ph=1)
def update(t):
    BIG.off(); SML.off(); ASK.off(); D3.location = D4.location = HIDE
    for p in PP: p.off()
    if t < CUT[1]:
        ring(t, KO if t > KO else None) if t > KO else (BIG.put((-1.35, 0, .18 + 6 * (1 - ease(t, -.25, .43))), t, 1.22, sq=bounce(t, LAND), arm=1 if t > .7 else 0), SML.put((1.75, -.3, .18), t, .82, sad=t < KO, ph=1))
        z = .7 * ease(t, 0, CUT[1]); return [dict(cam=((0, 0, 2.2 + shake(t, LAND) + shake(t, KO + .2)), (0, -15.0 + z, 4.2)), poly=FULL, bg=("burst",), anc=dict(b=(-1.35, -1, 4.2), s=(1.75, -.3, 3.1)))]
    if t < CUT[2]:
        SML.put((A1, .6, .83 + .25 * abs(math.sin(t * 6))), t, 1.05, arm=1, turn=.25 * math.sin(t * 3))
        for i, x in enumerate((-2.5, -1.35, 0, 1.35, 2.5)): PP[i].put((A1 + x, -2.4 - .5 * (i % 2), .35 * abs(math.sin(t * 8 + i * 1.3))), t, i, arm=1, k=.85, turn=math.pi if i % 2 == 0 else 0)
        return [dict(cam=((A1, 0, 2.0), (A1, -13.8 + .9 * ease(t, CUT[1], 1.8), 4.6)), poly=FULL, bg=("burst", "FFC2D1", "FF9DB5"), anc=dict(s=(A1, -.3, 4.4)))]
    if t < CUT[3]:
        d = ease(t, B2 - .25, .27); SML.put((A2 + 1.75, 0, .5), t, .85, sad=t > B2, ph=1)
        if d > 0: BIG.put((A2 - 1.45, 0, .5 + 7 * (1 - d)), t, 1.25 * (1 + .06 * math.sin(max(0, t - B2) * 9) * math.exp(-max(0, t - B2))), arm=1, sq=bounce(t, B2))
        return [dict(cam=((A2, 0, 1.95 + shake(t, B2, .14)), (A2, -14.6 + .8 * ease(t, B2, 1.5), 4.0)), poly=FULL, bg=("burst", "A5DCFF", "7CC6F7") if t < B2 else ("burst",), anc=dict(b=(A2 - 1.6, -1, 4.7), s=(A2 + 1.75, -1, 3.6), bb=(A2 - 1.6, -1.3, .25), sb=(A2 + 1.75, -1.3, .25)))]
    if t < CUT[4]:
        e = ease(t, SHUN - .05, .22); u, d = split(e, 940); BIG.put((A3, .3, .5), t, 1.05, sad=True, arm=2, sq=.03 * math.sin(t * 5))
        r = [dict(cam=((A3, 0, 1.75), (A3, -13.2 + 1.2 * e, 3.4)), poly=u, bg=("gloom",), anc=dict(b=(A3, -1, 3.6)))]
        if e > .02:
            SML.put((A4 + 2.1, .3, 0), t, .8, arm=1, ph=1)
            for i in range(5): x = -4.2 + ((t - SHUN) * 5.2 + i * 1.25) % 5.4; PP[i].put((A4 + x, -.9 - .7 * (i % 2), .3 * abs(math.sin(t * 13 + i))), t, i, arm=1, k=.92, rot=.2)
            r.append(dict(cam=((A4 - .1, 0, .55), (A4 - .1, -12.6, 2.6)), poly=d, bg=("speed", "FFE9A8", "FFFFFF", "FFC94D"), anc=dict(s=(A4 + 2.1, 0, 2.7))))
        return r
    if t < CUT[5]:
        e = ease(t, THINK - .05, .22); u, d = split(e, 900); ASK.put((A5 - 1.45, 0, 0), t, 1, k=1.15, hands=[(-.56, -.1, .75), (.75, -.5, 1.05)]); PP[2].put((A5 + 1.45, 0, 0), t, 2, k=1.15, arm=0, rot=.1 * math.sin(t * 5) if t > THINK else 0)
        r = [dict(cam=((A5, 0, 1.75), (A5, -10.6 + .6 * e, 3.2)), poly=u, bg=("dots", "BFE0FF", "7FBCF5"), anc=dict(c=(A5 + 1.45, -.4, 2.6), a=(A5 - 1.45, -.4, 2.9)))]
        if e > .02:
            g = ease(t, THINK + .25, .9); BIG.put((A6 - 1.55, 0, 0), t, 1.1 - .72 * g, sad=True, arm=2, sq=.06 * math.sin(t * 24) * (1 - g)); SML.put((A6 + 1.35, 0, 0), t, .75 + .55 * g, arm=1, ph=1)
            r.append(dict(cam=((A6, 0, .55), (A6, -13.4, 2.5)), poly=d, bg=("dots", "E3D2FF", "B99BEF"), anc=dict(b=(A6 - 1.55, -1, 3.3 - 1.9 * g), s=(A6 + 1.35, -1, 2.6 + 1.6 * g))))
        return r
    if t < CUT[6]:
        e = ease(t, PIE - .05, .22); u, d = split(e, 800); g = back(t, CUT[5] + .25, .5)
        D3.location = (A7 - 1.5, 0, .1); D3.scale = (.72,) * 3; D4.location = (A7 + 1.35, 0, .1 + .3 * abs(math.sin(t * 7))); D4.scale = (.75 + .5 * g,) * 3; F3.set(t, True); F4.set(t)
        r = [dict(cam=((A7, 0, 1.75), (A7, -12.6 + .4 * e, 3.0)), poly=u, bg=("burst", "A5DCFF", "7CC6F7"), anc=dict(t3=(A7 - 1.5, -.5, 2.6), t4=(A7 + 1.35, -.5, 3.6)))]
        if e > .02: r.append(pies(t, PIE + .3, d))
        return r
    if t < H6: return [pies(t, PIE + .3, FULL)]
    up = ease(t, UP, .34); ring(t, None, up)
    return [dict(cam=((0, 0, 2.2), (0, -15.0 + .5 * ease(t, H6, 1.5) * (1 - up), 4.2)), poly=FULL, bg=("gloom",) if t < UP else ("burst",), anc=dict(b=(-1.0, -1, 3.2), s=(1.75, -.3, 3.1)))]
def pies(t, t0, poly):
    g = ease(t, t0, .35)
    for ws, x, k in ((WA, -1.72, 3), (WB, 1.6, 4)):
        for i, w in enumerate(ws):
            m = math.pi / 2 - 2 * math.pi / k * .5; w.location = (AX + x + (.42 * g * math.cos(m) if i == 0 else 0), -.3 * g if i == 0 else 0, (.42 * g * math.sin(m) if i == 0 else 0)); w.scale = (1 + (.06 * math.sin(t * 10) * g if i == 0 else 0),) * 3
    return dict(cam=((AX, 0, 0 if poly is FULL else -.55), (AX, -14.4, .8)), poly=poly, bg=("dots", "FFF0C9", "FFD37A"), anc=dict(a=(AX - 1.65, -.3, 1.6), b=(AX + 1.65, -.3, 1.6), ab=(AX - 1.65, -.3, -1.6), bb=(AX + 1.65, -.3, -1.6)))
run(update)
