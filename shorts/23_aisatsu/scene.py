"""頼み方で値段が変わるコーヒー：同じ2杯 → フランスのカフェ → 「コーヒー」→「お願いします」→「こんにちは」で値札が下がる → 払った人は0人 → みんな礼儀正しく → 値札がしゃべる → また冒頭へ"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../common"))
from comic_fun import *
class Cup:
    def __init__(s):
        s.o = empty(); w = M("FFFFFF"); cyl(1.05, .12, (0, 0, .06), M("DCE6F5"), s.o, .04); cone(.55, .82, 1.15, (0, 0, .7), w, s.o, 40, .06); cyl(.7, .04, (0, 0, 1.28), M("7A4226"), s.o, 0)
        bpy.ops.mesh.primitive_torus_add(major_radius=.3, minor_radius=.09, location=(.88, 0, .75), rotation=(math.pi / 2, 0, 0)); fin(bpy.context.object, w, s.o); s.f = Face(s.o, 0, -.74, .78, 1.15); s.st = [ball(.13, (0, 0, 0), M("FFFFFF"), s.o, (1, .6, 1.2), 12) for _ in range(4)]
    def put(s, loc, t, k=1, sad=False, sq=0, rot=0):
        s.o.location = loc; s.o.scale = (k * (1 + sq * .5), k * (1 + sq * .5), k * (1 - sq)); s.o.rotation_euler = (0, rot, 0); s.f.set(t, sad)
        for i, b in enumerate(s.st): u = (t * .8 + i / 4) % 1; b.location = (.22 * math.sin(u * 7 + i), 0, 1.45 + 1.0 * u); b.scale = (max(.01, 1.2 * math.sin(math.pi * u)),) * 3
def barista():
    """ベレー帽とひげ、緑のエプロン"""
    p = Emo(3, ""); ball(.6, (0, .05, 1.93), M("26356B"), p.b, (1.08, 1, .38)); ball(.09, (0, .05, 2.2), M("26356B"), p.b); box((.7, .14, .72), (0, -.4, .55), M("2FA36B"), p.b, .1)
    for q in (-1, 1): ball(.13, (q * .13, -.52, 1.29), M("4A2E20"), p.b, (1.3, .5, .5), 14)
    return p
def awning(o, w, z, y, n=8):
    for i in range(n): e = box((w / n, 1.3, .14), (-w / 2 + w / n * (i + .5), y, z), M("FF4D5E" if i % 2 else "FFFFFF"), o, 0); e.rotation_euler = (.5, 0, 0); cyl(w / n / 2, .1, (-w / 2 + w / n * (i + .5), y - .62, z - .36), M("FF4D5E" if i % 2 else "FFFFFF"), o, 0, (math.pi / 2, 0, 0), 20)
C1, C2, C3 = Cup(), Cup(), Cup(); BA = barista(); G1 = Emo(1); GS = [Emo(i) for i in (0, 2, 4)]
PX = [Sign(a, .78 if JA else 1.2, 3.7, 1.35, c, "FFFFFF", "FFFFFF") for a, c in ((L_, k) for L_, k in zip(("約1000円", "約600円", "約200円") if JA else ("$10", "$6", "$2"), ("E0263C", "FF8A00", "1FA855")))]
BD = Sign("", .4, 4.3, 2.3, "23403A", "FFFFFF", "9C5A2E")
def rows(x, y, z, k): return {f"{n}{i}": (x + q * 1.9 * k, y - .15, z + (.68 - .68 * i) * k) for i in range(3) for n, q in (("l", -1), ("r", 1))}
WEB = empty(); [line([(0, 0, 0), (1.5 * math.cos(a), 0, -1.5 * math.sin(a))], .02, M("FFFFFF"), WEB) for a in (0, .4, .8, 1.2, 1.57)]; [line([(r * math.cos(a), 0, -r * math.sin(a)) for a in (0, .4, .8, 1.2, 1.57)], .018, M("FFFFFF"), WEB) for r in (.5, .9, 1.3)]
SP = empty(); ball(.17, (0, 0, 0), M("2A2438"), SP, seg=16); [line([(q * .1, 0, .02), (q * .28, 0, .12 - .12 * j), (q * .36, 0, -.1 - .1 * j)], .02, M("2A2438"), SP) for q in (-1, 1) for j in range(3)]; line([(0, 0, .1), (0, 0, 4)], .012, M("FFFFFF"), SP)
TG = empty(); prism([(-1.5, -1.15), (1.5, -1.15), (1.5, .75), (.75, 1.6), (-.75, 1.6), (-1.5, .75)], .4, (0, 0, 0), M("FFD23F"), TG, .1); cyl(.2, .5, (0, 0, 1.15), M("8A5A34"), TG, 0, (math.pi / 2, 0, 0)); TF = Face(TG, 0, -.24, .1, 2.2); TH_ = [ball(.27, (q * 1.75, -.1, -.1), M("FFD23F"), TG) for q in (-1, 1)]; [ball(.26, (q * .6, -.1, -1.45), M("2A2438"), TG, (1, 1.4, .7)) for q in (-1, 1)]
floor(0, "FFE7C2"); box((9, 2.2, 1.0), (0, -.2, .5), M("B5713A"), bevel=.08); box((9.3, 2.5, .2), (0, -.2, 1.05), M("F6E3B4"), bevel=.06)
floor(200, "D9D3E8"); hs = empty((200, 2.2, 0)); box((7.2, .5, 7.2), (0, .3, 3.6), M("FFF3D6"), hs, .05); awning(hs, 6.6, 4.5, -.5); box((1.6, .3, 3.0), (-1.9, 0, 1.5), M("3A6FD8"), hs, .05); box((1.1, .34, 1.4), (-1.9, -.02, 2.0), M("BFE9FF"), hs, .03); box((2.7, .3, 1.9), (1.2, 0, 2.3), M("BFE9FF"), hs, .04); box((4.6, .3, .95), (0, -.05, 5.8), M("26356B"), hs, .08); text("CAFÉ", .85, (0, -.24, 5.8), M("FFFFFF"), hs)
[box((.12, .2, 1.4), (200 + q * 1.5, -1.2, .6), M("9C5A2E")) for q in (-1, 1)]
def bar(x, c):
    floor(x, c); box((3.6, 1.7, 1.35), (x + 1.75, .1, .67), M("B5713A"), bevel=.08); box((3.9, 1.95, .2), (x + 1.75, .1, 1.42), M("F6E3B4"), bevel=.06); [box((.1, .1, .9), (x + .5 + i * .62, -.78, .65), M("8E5528"), bevel=0) for i in range(5)]
bar(400, "FFE0C4"); floor(600, "5B5C86"); box((4.6, 1.5, 1.2), (600, .4, .6), M("8E5528"), bevel=.08); floor(800, "FFE3EC"); floor(1000, "DFF5D8"); floor(1200, "FFE9B8")

FIVE = tm(0, 2.0, 1.1); P1 = tm(2, 1.0, 1.1); P2 = tm(3, 1.0, 1.2); P3 = tm(4, 2.0, 1.3); NAN = tm(4, 1.0, 1.0); ZERO = tm(5, 2.0, 1.0); NICE = tm(6, 1.0, 1.0); MSG = tm(6, 2.0, 2.0); DROP = END - .3
events(five=FIVE, p1=P1, p2=P2, p3=P3, nan=NAN, zero=ZERO, nice=NICE, msg=MSG, drop=DROP)
def bow(p, a, turn=0): p.o.rotation_euler = (a, 0, turn)
def hook(t):
    on = FIVE <= t < CUT[1]; e = bounce(t, FIVE, .2) if on else 0; C1.put((-1.68, -.4, 1.15 + .05 * abs(math.sin(t * 8))), t, 1.3, True, e, .05 * math.sin(t * 24)); C2.put((1.3, -.4, 1.15 + .3 * abs(math.sin(t * 7))), t, 1.3, False, e)
    return [shot(0, 13.0 - .9 * (ease(t, 0, 1.6) if t < DROP else 0), 2.75 + (shake(t, FIVE, .12) if on else 0), 3.6, bg=("burst", "FFB3A8", "FF8A7A") if on else ("burst",), a=(-1.68, -.5, 4.0), b=(1.3, -.5, 4.0))]
def price(i, t, t0, z0, z1, k):
    """i番目の値札が z0 から z1 へガタンと落ちる"""
    if i and t < t0: PX[i - 1].put((400.1, .9, z0), k * 1.06, .03 * math.sin(t * 5)); return
    if t < t0 - .15: return
    e = ease(t, t0 - .15, .15) if i == 0 else back(t, t0, .28); PX[i].put((400.1, .9, z0 + (z1 - z0) * e), k, .10 * math.sin((t - t0) * 20) * math.exp(-max(0, t - t0) * 4))
def order(t, i, t0, cut):
    """3回の注文。前半は客の顔のアップ、後半は値札"""
    wide = t >= t0 - .16; mode = ("angry", "", "")[i]; j = .4 if i < 2 else .15
    G1.go((398.55, -.9, 0), t, mode, k=1.5, turn=.45 if wide else .2, hands=((-.42, -.5, .85), (.42, -.5, .95)) if i == 0 else ((-.1, -.66, .95), (.1, -.66, .95)) if i == 1 else None, up=0)
    if i == 2:
        a = .75 * ease(t, NAN - .25, .3) * (1 - .55 * ease(t, P3 + .05, .3)); bow(G1, a, .3)
    BA.go((402.0, .95, .75), t, ("flat", "", "laugh")[i] if t > t0 else "", k=1.2, hands=None if i < 2 else [(-.75, -.2, 1.8), (.75, -.2, 1.8)]); BA.o.rotation_euler.z = -.3; C3.put((401.2, -.45, 1.52 + (.25 * abs(math.sin(t * 9)) if i == 2 and t > t0 else 0)), t, .72, i == 0)
    price(i, t, t0, (10, 6.3, 5.75)[i], (6.3, 5.75, 5.1)[i], (1.35, 1.2, 1.1)[i])
    B1 = (("dots", "FFC9BE", "FF9B8A"), ("dots", "FFE3A6", "FFC861"), ("dots", "CFF5DA", "8FE3AE"))[i]; B2 = (("burst", "FF9B8A", "FF6B5E"), ("burst", "FFD98A", "FFB93D"), ("burst", "9BF0C8", "52D9A0"))[i]
    if not wide:
        for p in PX: p.o.location = HIDE
        return [shot(398.6, 9.6 - .5 * ease(t, cut, .8), 2.0, 3.0, bg=B1, me=(398.55, -1.4, 3.5))]
    return [shot(400.1, 13.4 - .6 * ease(t, t0, .25), 3.15 + shake(t, t0, .16 if i == 0 else .1), 3.6, bg=B2, me=(398.55, -1.2, 3.5), px=(400.1, .8, (6.3, 5.75, 5.1)[i]))]
def update(t):
    hideall(C1, C2, C3, BA, G1, *GS, *PX, BD, WEB, SP, TG)
    if t < CUT[1] or t >= DROP: return hook(t)
    if t < CUT[2]:
        e = back(t, CUT[1] + .05, .35); BD.put((200, -1.35, 2.05 - 4 * (1 - e)), 1.18); BA.go((198.6, -.4, 2.75 + .12 * abs(math.sin(t * 7))), t, "", k=1.15, hands=[(-.6, -.1, 1.9 + .15 * math.sin(t * 15)), (.6, -.4, .8)])
        return [shot(200, 14.2 - 1.3 * ease(t, CUT[1] + .4, 1.6), 3.35, 3.9, bg=("dots", "BFE9FF", "6CC3F5"), **rows(200, -1.35, 2.05 - 4 * (1 - e), 1.18))]
    if t < CUT[3]: return order(t, 0, P1, CUT[2])
    if t < CUT[4]: return order(t, 1, P2, CUT[3])
    if t < CUT[5]: return order(t, 2, P3, CUT[4])
    if t < CUT[6]:
        g = t > ZERO; PX[0].put((600, .3, 4.35), 1.25, .06 * math.sin(t * 2.2)); WEB.location = (597.6, .12, 5.25); WEB.scale = (1.0,) * 3; SP.location = (602.3, -.6, 4.3 + .5 * math.sin(t * 2.5)); SP.scale = (1.7,) * 3
        BA.go((600.0, -1.7, .25 * abs(math.sin(t * 9)) if g else 0), t, "laugh" if g else "", k=1.25, hands=[(-.8, -.3, 1.35), (.8, -.3, 1.35)] if g else [(-.6, -.1, .8), (.2, -.66, 1.2)])
        return [shot(600, 12.8 - .7 * ease(t, ZERO, .2), 2.55 + shake(t, ZERO, .1), 3.4, bg=("burst",) if g else ("dots", "B9BCE8", "8488C9"), me=(600, -1.7, 2.9))]
    if t < MSG - .1:
        e = ease(t, NICE - .08, .22); u, d = split(e, 940); BA.go((798.45, -1.0, 0), t, "laugh", k=1.12, rot=.06 * math.sin(t * 14), hands=BEL); BD.put((801.15, .4, 2.0 + .4 * e), .74)
        r = [shot(800, 12.6, 1.9 + .75 * e, 3.2, u, ("dots", "FFD0DD", "FFA3BC"), me=(798.9, -1, 3.0), **rows(801.15, .4, 2.0 + .4 * e, .74))]
        if e > .02:
            for i, p in enumerate(GS): a = .7 * max(0, math.sin((t - NICE) * 6 - i * .5)); p.go((998.1 + 1.9 * i, -.8, 0), t, "", k=1.12, arm=0); bow(p, a)
            r.append(shot(1000, 12.0, .5, 3.0, d, ("burst", "C5F3CC", "93E3A4")))
        return r
    TG.location = (1200, 0, 1.75 + .2 * abs(math.sin(t * 7))); q = bounce(t, MSG, .2); TG.scale = (1.3 * (1 + q * .5), 1.3, 1.3 * (1 - q)); TG.rotation_euler = (0, .05 * math.sin(t * 6), 0); TF.set(t)
    for q, h in zip((-1, 1), TH_): h.location = (q * 1.8, -.1, -.1 + .9 * (.5 + .5 * math.sin(t * 9 + q)))
    return [shot(1200, 12.8 - .7 * ease(t, MSG, .3), 2.5 + shake(t, MSG, .1), 3.4, bg=("burst",), tg=(1200, 0, 3.9))]
BEL = [(-.42, -.5, .7), (.42, -.5, .7)]
run(update)
