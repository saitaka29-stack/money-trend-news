"""茶色のチョコ：1粒だけつまみ出される → 80年代のバンドと契約書 → わがまま？ → 安全のため → 読んでない証拠 → 舞台を総点検 → 小さな確認が事故を止める"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../common"))
from comic_props import *
COLS = ["FF4D4D", "FFC21A", "2FB344", "3A86FF", "FF8A1F"]; BR = "7A4422"

class Choco:
    """主人公の茶色チョコ。ヘルメットは helmet=True のときだけ"""
    def __init__(s):
        s.o = empty(); s.b = empty((0, 0, 0), s.o); ball(.62, (0, 0, .62), M(BR), s.b, (1.08, .72, .98), 36); s.f = Face(s.b, 0, -.45, .62, 1.35); s.t = tears(s.b, 1.1, -.52, .55, .29)
        s.h = [ball(.12, (q * .74, -.12, .5), M(BR), s.o) for q in (-1, 1)]; s.ft = [ball(.13, (q * .24, -.08, .05), M("4A2712"), s.o, (1, 1.3, .7)) for q in (-1, 1)]
        s.hm = empty((0, 0, 1.0), s.b); ball(.5, (0, 0, 0), M("FFD23F"), s.hm, (1.05, .95, .8)); cyl(.62, .08, (0, -.08, -.05), M("FFD23F"), s.hm, .02); box((.14, .75, .1), (0, 0, .38), M("FFFFFF"), s.hm, .03); cyl(.12, .06, (0, -.5, .16), M("2FB344"), s.hm, 0, (math.pi / 2, 0, 0))
    def put(s, loc, t, k=1, sq=0, rot=0, sad=False, up=0, helmet=0, cryin=False, turn=0):
        s.o.location = loc; s.o.scale = (k * (1 + sq * .6), k * (1 + sq * .6), k * (1 - sq)); s.o.rotation_euler = (0, rot, turn); s.f.set(t, sad); cry(s.t, t, .58, cryin, .4)
        for q, h in zip((-1, 1), s.h): h.location = (q * (.72 + .05 * up), -.15, .5 + .55 * up + .08 * up * math.sin(t * 22 + q))
        s.hm.location = (0, 0, .98 + 4 * (1 - min(1, helmet))) if helmet > 0 else HIDE
def candy(c):
    return join([ball(.42, (0, 0, .4), M(c), None, (1.08, .75, .98), 24)] + [ball(.055, (q * .14, -.31, .45), K0, None, (1, .5, 1.3), 12) for q in (-1, 1)] + [ball(.045, (q * .25, -.27, .36), M("FF8FA0"), None, (1.3, .4, .7), 10) for q in (-1, 1)])
CD = [copies(candy(c), 7) for c in COLS]; CDS = [CD[i % 5][i // 5] for i in range(35)]; BRS = copies(candy(BR), 9)
class Bowl:
    def __init__(s): s.o = empty(); cone(1.25, 2.15, 1.25, (0, 0, .68), M("FFFFFF"), s.o, v=48); torus(2.15, .1, (0, 0, 1.3), M("BFE0FF"), s.o); cyl(1.15, .14, (0, 0, .07), M("BFE0FF"), s.o)
HEAP = []                                                            # 器の上の山
for r, n, z in ((1.6, 11, 1.2), (1.0, 8, 1.62), (.42, 4, 1.98)):
    for i in range(n): a = 2 * math.pi * i / n + r; HEAP.append((r * math.cos(a), r * math.sin(a) * .85, z))
def bowl(x, y, t, k=1, jig=0):
    BW.o.location = (x, y, 0); BW.o.scale = (k,) * 3
    for i, (o, p) in enumerate(zip(CDS, HEAP)): o.location = (x + p[0] * k, y + p[1] * k, (p[2] + jig * abs(math.sin(t * 9 + i * 1.7))) * k); o.scale = (k,) * 3; o.rotation_euler = (-.25, .25 * math.sin(i * 2.1), .3 * math.sin(i * 3.3))
BW, HR0 = Bowl(), Choco(); TG = empty()                               # トング
for q in (-1, 1): e = empty((0, 0, 0), TG); box((.13, .3, 3.6), (q * .55, 0, 1.75), M("AEB9CC"), e, .03).rotation_euler = (0, -q * .16, 0); box((.13, .42, .5), (q * .74, 0, -.1), M("FF5A5F"), e, .04)
class Paper:
    """契約書の束"""
    def __init__(s, n=5, web=False):
        s.o = empty()
        for i in range(n): box((2.9, .07, 3.7), (.05 * i, .1 * i, 0), M("FFFFFF" if i % 2 == 0 else "D9DDE8"), s.o, .01)
        text("契約書" if JA else "CONTRACT", .5 if JA else .46, (0, -.06, 1.45), K0, s.o)
        for i in range(7):
            if web or i not in (3, 4): box((2.3 - .5 * (i % 3 == 2), .03, .09), (-.05 - .25 * (i % 3 == 2), -.05, .95 - i * .37), M("B4BCCD"), s.o, 0)
        s.l = empty((0, -.1, -.35), s.o)
        if not web: box((2.75, .08, .66), (0, 0, 0), M("FFE03A"), s.l, .03); text("茶色は禁止" if JA else "NO BROWN ONES", .47 if JA else .31, (0, -.06, 0), M("D81E2C"), s.l)
        else:
            c = (1.35, -.12, 1.75); [line([c, (c[0] + 1.9 * math.cos(a), c[1], c[2] + 1.9 * math.sin(a))], .022, M("7C879B"), s.o) for a in (3.2, 3.55, 3.95, 4.35, 4.65)]
            [line([(c[0] + r * math.cos(a), c[1], c[2] + r * math.sin(a)) for a in (3.2, 3.55, 3.95, 4.35, 4.65)], .022, M("7C879B"), s.o) for r in (.6, 1.1, 1.6)]; ball(.14, (.55, -.2, .75), K0, s.o)
PP, PP2 = Paper(), Paper(5, True)
SG, GT, DR, S1, S2, S3 = Person(0), Person(5), Person(2), Person(1, True), Person(3, True), Person(2, True)
for o in SG.b.children:                                                # 金髪にする
    if o.type == "MESH" and o.data.materials[0].name == HR[0]: o.data.materials[0] = M("FFD23F")
for i in range(9): a = -1.9 + i * .475; cone(.17, .01, .75, (.55 * math.sin(a), .12, 1.62 + .55 * math.cos(a)), M("FFD23F"), SG.b, (0, a, 0), 14)
MIC = empty((0, 0, 0), SG.b); cyl(.06, .5, (0, 0, -.2), K0, MIC, v=14); ball(.14, (0, 0, .1), M("AEB9CC"), MIC)
SHM = empty((0, 0, 2.0), SG.b); ball(.6, (0, 0, 0), M("FFD23F"), SHM, (1.05, 1, .8)); cyl(.74, .09, (0, -.1, -.05), M("FFD23F"), SHM, .02); box((.16, .95, .12), (0, 0, .46), M("FFFFFF"), SHM, .03)
GU = empty((0, -.55, .85), GT.b); ball(.4, (.2, 0, -.12), M("E0392B"), GU, (1, .3, .85)); ball(.3, (-.15, 0, .08), M("E0392B"), GU, (1, .3, .85)); box((1.2, .09, .12), (-.75, 0, .32), M("7A3A10"), GU, .02).rotation_euler = (0, .35, 0)
def floor2(x, c): box((18, 14, .3), (x, -2.5, -.15), M(c), bevel=0)
def light(x, y, z, c, tilt=0):
    e = empty((x, y, z)); cyl(.38, .8, (0, 0, -.3), M("3B3646"), e, .04); cyl(.33, .1, (0, 0, -.74), M(c), e, .02); e.rotation_euler = (.5, tilt, 0); return e
def rig(x, y, z, n=5):
    for d in (0, .5): cyl(.07, 7.2, (x, y, z + d), M("8E99AB"), rot=(0, math.pi / 2, 0), v=12)
    for i in range(14): line([(x - 3.5 + i * .5, y, z + (.5 if i % 2 else 0)), (x - 3 + i * .5, y, z + (0 if i % 2 else .5))], .04, M("8E99AB"))
    return [light(x + (i - (n - 1) / 2) * 1.35, y - .1, z - .1, COLS[i % 5]) for i in range(n)]
def amp(x, y, h=2):
    for i in range(h): box((1.3, 1, 1.25), (x, y, .63 + i * 1.28), M("3B3646"), bevel=.06); cyl(.45, .06, (x, y - .52, .63 + i * 1.28), M("8E99AB"), None, .02, (math.pi / 2, 0, 0)); cyl(.2, .08, (x, y - .54, .63 + i * 1.28), K0, None, .02, (math.pi / 2, 0, 0))
floor(0, "FFF3DC")
A1 = 200; floor(A1, "E3DBFF"); box((7.4, 3.6, .5), (A1, .8, .25), M("6B3FA0"), bevel=.05); LG1 = rig(A1, 1.6, 5.2); amp(A1 - 2.75, 1.7); amp(A1 + 2.75, 1.7)
A2 = 400; floor(A2, "D6EDFF")
A3 = 600; floor(A3, "FFE9F0"); box((5.2, 1.7, 1.0), (A3, -.4, .5), M("3AB8A0"), bevel=.08)
A4 = 800; floor(A4, "FFF0C9")
A5 = 1000; floor(A5, "FFE3EA"); box((3.6, 2.6, .9), (A5 + .6, .3, .45), M("8338EC"), bevel=.1)
A6 = 1200; floor(A6, "D9DDE8")
A7 = 1400; floor(A7, "E4F0FF"); box((7.4, 3.6, .5), (A7, .8, .25), M("3A6FD8"), bevel=.05); LG7 = rig(A7, 1.6, 5.4); amp(A7 - 2.75, 1.7, 3); amp(A7 + 2.75, 1.7, 3); WR = empty(); box((.14, .1, .8), (0, 0, 0), M("AEB9CC"), WR, .03); torus(.2, .07, (0, 0, .5), M("AEB9CC"), WR, (math.pi / 2, 0, 0))
A8 = 1600; floor(A8, "D9F5EC"); DOM = []
for i in range(4): h = .9 + .42 * i; e = empty((A8 - 3.0 + i * .68, -.3, 0)); box((.3, 1.1, h), (-.15, 0, h / 2), M(COLS[i]), e, .05); DOM.append(e)
BIG = empty((A8 + 2.1, .3, 0)); [box((1.9, 1.4, 1.7), (0, 0, .87 + i * 1.74), M("3B3646"), BIG, .08) for i in range(3)]; [cyl(.62, .08, (0, -.72, .87 + i * 1.74), M("8E99AB"), BIG, .02, (math.pi / 2, 0, 0)) for i in (0, 2)]; BF = Face(BIG, 0, -.76, 2.65, 2.0, M("FFFFFF"))

GRAB = .16; B0 = m(0, 1, .42); B1 = m(1, 1, .40) + (.35 if JA else 0); B3 = m(3, 1, .55); B4 = m(4, 1, .52); FIND = CUT[4] + .45; B5 = m(5, 1, .3); B6 = m(6, 1, .45); HIT = B6 + .34
CHK = [B5 + .25 + i * (S[5] + D[5] - B5 - .6) / 4 for i in range(5)]
save(cut=CUT, grab=GRAB, b0=B0, b1=B1, b3=B3, find=FIND, b4=B4, chk=CHK, b6=B6, hit=HIT, brk=BREAK)
def hook(t, t0):
    """器から茶色だけつまみ出す"""
    e = ease(t, t0, .4); bowl(0, 0, t, 1.05, .05); z = 1.75 + 1.25 * e; sw = .16 * math.sin(t * 8) * e; HR0.put((sw * 2, -1.1 - .3 * e, z), t, 1.25, squash(t, t0, .15), sw, sad=t > t0, up=.0 if t < t0 + .1 else .9, cryin=t > t0 + .25)
    TG.location = (sw * 2 + sw, -1.05 - .3 * e, z + .75 + 1.0 * max(0, 1 - (t - t0 + .16) / .16) * 2); TG.rotation_euler = (0, sw, 0); TG.scale = (1.12,) * 3
def update(t):
    for p in (SG, GT, DR, S1, S2, S3): p.off(); p.o.rotation_euler = (0, 0, 0)
    for o in CDS + BRS + [BW.o, HR0.o, TG, PP.o, PP2.o, WR]: o.location = HIDE
    SHM.location = HIDE; MIC.location = (.42, -.72, 1.25)
    if t < CUT[1]:
        hook(t, GRAB); z = .8 * ease(t, GRAB, CUT[1] - GRAB) + .5 * ease(t, B0, .2)
        return [dict(cam=((0, 0, 2.1 + shake(t, B0, .15)), (0, -12.4 + z, 4.0)), poly=FULL, bg=("burst",) if t > GRAB else ("dots", "FFE3A6", "FFC861"), anc=dict(hr=(0, -1.6, 4.3)))]
    if t < CUT[2]:
        e = ease(t, B1 - .05, .22); u, d = split(e, 960); j = lambda p: .22 * abs(math.sin(t * 9 + p))
        for i, l in enumerate(LG1): l.rotation_euler = (.5, .45 * math.sin(t * 5 + i), 0)
        SG.put((A1, -.3, .5 + j(0)), t, 0, k=1.15, hands=[(-.75, -.2, 1.7), (.46, -.7, 1.1)], rot=.1 * math.sin(t * 9)); GT.put((A1 - 1.75, .3, .5 + j(1)), t, 1, k=1.0, hands=[(-.75, -.75, 1.15), (.25, -.75, .72)], rot=.1 * math.sin(t * 9 + 1)); DR.put((A1 + 1.75, .3, .5 + j(2)), t, 2, k=1.0, arm=1)
        r = [dict(cam=((A1, 0, 2.4 + .1 * e), (A1, -13.6, 3.6)), poly=u, bg=("burst", "FFB3E6", "E08BFF"), anc=dict(sg=(A1, -.4, 3.4)))]
        if e > .02:
            g = back(t, B1 + .3, .25) if t > B1 + .3 else 0; PP.o.location = (A2, 0, 1.15); PP.o.rotation_euler = (0, .03 * math.sin(t * 4), 0); PP.l.scale = (max(.01, g) * (1.1 + .04 * math.sin(t * 12)),) * 3
            r.append(dict(cam=((A2, 0, .55), (A2, -8.4 + .5 * ease(t, B1, 2.5), 1.1)), poly=d, bg=("burst", "A5DCFF", "7CC6F7"), anc=dict(ln=(A2, -.2, .8))))
        return r
    if t < CUT[3]:
        q = t - CUT[2]
        for i, o in enumerate(BRS): o.location = (A3 - 1.75 + (i % 3) * .55 + .27 * (i // 3 % 2), -.75 + .3 * (i % 2), 1.0 + (i // 3) * .5) if q > .1 + i * .14 else HIDE; o.rotation_euler = (0, .3 * math.sin(i), 0); o.scale = (.72,) * 3
        S1.put((A3 - .1, .9, .55), t, 1, sad=True, k=1.35, hands=[(-.95, -.75, .85 + .25 * abs(math.sin(t * 11))), (.85, -.75, .85 + .25 * abs(math.cos(t * 11)))], rot=.05 * math.sin(t * 11)); bowl(A3 + 1.5, -.4, t, .5); BW.o.location.z = 1.0
        for o in CDS[:len(HEAP)]: o.location.z += 1.0
        HR0.put((A3 - 1.35, -1.5, 1.0), t, .62, sad=True, cryin=True)
        return [dict(cam=((A3, 0, 1.9), (A3, -12.6 + .8 * ease(t, CUT[2], 1.8), 3.7)), poly=FULL, bg=("dots", "FFD0DD", "FFA3BC"), anc=dict(st=(A3, .8, 3.5), hr=(A3 - 1.3, -1.6, 1.7)))]
    if t < CUT[4]:
        g = cl((t - B3 + .2) / .2); on = t > B3; SHM.location = (0, 0, 1.98 + 4 * (1 - g)) if g > 0 else HIDE
        SG.put((A4, -.3, 0), t, 0, k=1.55, hands=[(-.62, -.3, .85) if not on else (-.8, -.3, 1.7), (.46, -.7, 1.1)], sq=squash(t, B3, .2)); HR0.put((A4 + 1.75, -1.2, 0), t, .95, squash(t, B3 + .15, .2), helmet=cl((t - B3) / .15) if on else 0, up=1 if on else 0, sad=not on)
        return [dict(cam=((A4 + .1, 0, 2.0 + shake(t, B3)), (A4 + .1, -12.4 + .9 * ease(t, B3 - .1, .3), 3.5)), poly=FULL, bg=("burst", "A5F0E0", "5AD6C0") if on else ("dots", "D9DDE8", "B4BCCD"), anc=dict(sg=(A4, -.8, 3.6), hr=(A4 + 1.75, -1.3, 1.9)))]
    if t < CUT[5]:
        e = ease(t, B4 - .05, .22); u, d = split(e, 960); f = t > FIND; bowl(A5 + .75, .1, t, .72); BW.o.location.z = .9
        for o in CDS[:len(HEAP)]: o.location.z += .9
        g = back(t, FIND - .1, .25) if t > FIND - .1 else 0; HR0.put((A5 + .75, -.95, 1.55 + .75 * g), t, .95, .05 * math.sin(t * 9), up=.9 * g); SG.put((A5 - 1.9, -.6, 0), t, 0, k=1.2, turn=.55, sad=f, hands=[(-.6, -.1, .75), (.8, -.6, 1.25)] if f else None, up=.35 * abs(math.sin((t - FIND) * 9)) * math.exp(-(t - FIND) * 3) if f else 0); MIC.location = HIDE
        r = [dict(cam=((A5, 0, 1.95 + 1.0 * e + shake(t, FIND, .15)), (A5, -12.0 + .8 * ease(t, FIND - .1, .3) - 1.6 * e, 3.6 + 1.0 * e)), poly=u, bg=("burst", "FFB3A6", "FF6B5E") if f else ("dots", "BFE0FF", "7FBCF5"), anc=dict(hr=(A5 + .75, -1.0, 3.4), sg=(A5 - 1.8, -.7, 2.9)))]
        if e > .02: PP2.o.location = (A6, 0, 1.0); PP2.o.rotation_euler = (0, -.05, 0); r.append(dict(cam=((A6, 0, .35), (A6, -9.6 + .5 * ease(t, B4, 2), 1.3)), poly=d, bg=("gloom",), anc=dict(pp=(A6, -.2, 2.6))))
        return r
    if t < CUT[6]:
        for i, l in enumerate(LG7): l.rotation_euler = (.5, (.35 * math.sin(t * 6 + i)) * (1 - ease(t, CHK[i] - .1, .2)), 0)
        w = .5 + .22 * math.sin(t * 14); S1.put((A7 - 1.75, -.4, .5), t, 0, k=1.05, hands=[(-.6, -.2, .75), (.75, -.5, 1.0 + w * .5)], turn=.2); S2.put((A7 + 1.75, -.4, .5), t, 1, k=1.05, hands=[(-.75, -.5, 1.0 + .5 * abs(math.sin(t * 12))), (.6, -.2, .75)], turn=-.2); S3.put((A7, .9, .5), t, 2, k=1.05, arm=1)
        WR.location = (A7 - .92, -1.0, 1.95 + w * .5); WR.rotation_euler = (0, 1.0 - w, 0); HR0.put((A7, -1.9, 0), t, .95, .05 * abs(math.sin(t * 9)), helmet=1, up=.9 if t > B5 + .2 else 0)
        z = ease(t, CUT[5], 1.2)
        return [dict(cam=((A7, 0, 2.75), (A7, -12.4 - 2.0 * z, 4.0)), poly=FULL, bg=("burst", "A5DCFF", "7CC6F7"), anc={f"c{i}": (A7 + (i - 2) * 1.35, 1.4, 4.75) for i in range(5)} | dict(hr=(A7, -2, 1.6)))]
    if t < BREAK:
        for i, d_ in enumerate(DOM): d_.rotation_euler = (0, 1.0 * ease(t, B6 - .05 + i * .1, .2) - (.26 if i == 3 else 0) * ease(t, HIT, .1), 0)
        k = .75 + .55 * ease(t, B6 - .1, .3); BF.set(t, t < HIT + .25); BIG.rotation_euler = (0, shake(t, HIT, .05), 0); ok = t > HIT + .3
        HR0.put((A8 + .55, -.9, 0), t, k, squash(t, HIT, .2), rot=-.1 * ease(t, HIT, .1) if not ok else .06 * math.sin(t * 9), helmet=1, up=.75 if t > B6 - .1 else .9, turn=0)
        return [dict(cam=((A8, 0, 2.0 + shake(t, HIT, .15)), (A8, -13.6 + .8 * ease(t, HIT, .3), 3.7)), poly=FULL, bg=("burst",) if t > HIT else ("dots", "BFE0FF", "7FBCF5"), anc=dict(hr=(A8 + .55, -1, 2.0), big=(A8 + 2.1, -.5, 5.3)))]
    hook(GRAB - .18 + .1 * cl((t - BREAK) / .3), GRAB); return [dict(cam=((0, 0, 2.1), (0, -12.4, 4.0)), poly=FULL, bg=("dots", "FFE3A6", "FFC861"), anc=dict(hr=(0, -1.6, 4.3)))]
run(update)
