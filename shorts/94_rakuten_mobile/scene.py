"""楽天モバイル：安い値札のスマホ → 隠し扉 → 4つの店 → スマホが商店街の門 → 荷物の差 → 大きな貯金箱 → 門の奥へ"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../common"))
from comic_props import *
P = json.load(open(f"{W}/phrases.json")); at = lambda i, j, k=0: S[i] + P[i][j][0] + k
W_ = M("FFFFFF"); PH = Phone(); HT = Hearts(); PP = [Person(i) for i in range(6)]; CS = coins(40)
SH = [Shop(*a) for a in (("bag", "FF5A5F", "FFE3D6"), ("card", "3A86FF", "DCEBFF"), ("bank", "2FB36A", "DDF7E4"), ("trip", "8A4DEB", "EBDDFF"))]
TG = empty(HIDE); box((1.5, .14, .95), (0, 0, -.75), M("FFE03A"), TG, .1); text("安い!", .6, (0, -.1, -.76), M("E0202F"), TG); line([(0, 0, .15), (0, 0, -.3)], .035, M("3A2A18"), TG)
floor(0, "E3F7F4"); A1 = 200; floor(A1, "FFF0CC")
# 隠し扉
A1B = 260; floor(A1B, "5B4B8A"); box((9, .3, 7), (A1B, 1.6, 3.5), M("7A68B8"), bevel=0); box((3.3, .34, 4.3), (A1B, 1.5, 2.15), M("3A2D66"), bevel=.04); box((2.9, .36, 4.0), (A1B, 1.46, 2.0), M("FFF6B0"), bevel=0)
DR = empty((A1B - 1.45, 1.2, 0)); box((2.9, .2, 4.0), (1.45, 0, 2.0), M("C9793A"), DR, .05); [box((2.1, .06, 1.35), (1.45, -.12, z), M("E59B58"), DR, .04) for z in (1.05, 2.95)]; ball(.15, (2.6, -.2, 2.0), M("FFD23F"), DR)
A2 = 400; floor(A2, "FFF6DF"); A4 = 800; floor(A4, "FFEBD0"); A5 = 1000; floor(A5, "FFF0CC"); A5B = 1060; floor(A5B, "FFE3EA")
# 商店街の門（大きなスマホ）
A3 = 600; floor(A3, "E6F7D9"); GT = empty((A3, 0, 0)); TE = M("22B8A6")
for x in (-1.75, 1.75): box((.5, .6, 5.0), (x, 0, 2.5), TE, GT, .12)
box((4.0, .6, 1.5), (0, 0, 5.35), TE, GT, .14); GF = Face(GT, 0, -.36, 5.4, 2.0); box((3.0, .1, .1), (0, -.3, 4.62), M("E9FBFF"), GT, .01); box((2.0, 9, .06), (A3, 3.5, .02), M("F4D9A8"), bevel=0)
DL = [empty((A3 + q * 1.5, 0, 0)) for q in (-1, 1)]; [box((1.5, .14, 4.55), (-q * .75, 0, 2.28), M("E9FBFF"), d, .04) for q, d in zip((-1, 1), DL)]
# 荷物
BX = []
for i in range(10): b = box((1.35, 1.1, .74), HIDE, M("D9A066"), bevel=.05); box((.26, 1.12, .76), (0, 0, 0), M("FF5A5F"), b, .02); BX.append(b)
# 貯金箱
PG = empty(HIDE); ball(1.25, (0, 0, 1.35), M("FF8FB3"), PG, (1.1, 1, .95), 40); cyl(.36, .3, (0, -1.25, 1.3), M("FF6F9C"), PG, .05, (math.pi / 2, 0, 0)); [ball(.07, (q * .13, -1.42, 1.3), M("8A2A4A"), PG) for q in (-1, 1)]
[ball(.13, (q * .55, -1.08, 1.65), EYE, PG, (1, .5, 1.3)) for q in (-1, 1)]; [ball(.3, (q * .75, -.2, 2.35), M("FF6F9C"), PG, (.8, .5, 1.2)) for q in (-1, 1)]; [cyl(.24, .5, (q * .65, -.4, .2), M("FF6F9C"), PG) for q in (-1, 1)]; box((.8, .16, .05), (0, 0, 2.55), M("8A2A4A"), PG, 0)

CUT = [s - .12 for s in S]; B1 = at(1, 1, D[1] * .42); POPS = [at(2, j, -.05) for j in range(1, 5)]; G3 = at(3, 1, .1); R4 = at(4, 2, .35); B5 = at(5, 1, -.05); H6 = at(6, 1, -.05); BREAK = END - .4
json.dump(dict(cut=CUT, b1=B1, pops=POPS, g3=G3, r4=R4, b5=B5, h6=H6, brk=BREAK), open(f"{W}/events.json", "w"))
def hook(t):
    q = t + .05; sq = squash(q, .2); PH.put((-1.0, -.6, .25 * abs(math.sin(t * 7))), t, 1.35, .05 * math.sin(t * 7), hands=[(-1.05, -.2, 1.3), (1.2, -.4, 2.95)], sq=sq)
    TG.location = (1.45, -1.15, 4.05 + .25 * abs(math.sin(t * 7))); TG.scale = (1.6,) * 3; TG.rotation_euler = (0, .22 * math.sin(t * 9), 0); PP[2].put((1.75, -2.2, .25 * abs(math.sin(t * 8))), t, 2, arm=1, k=.85)
    return [dict(cam=((0, 0, 2.1), (0, -13.6 + .8 * ease(t, 0, 2), 4.0)), poly=FULL, bg=("burst",), anc=dict(p=(2.05, -2.6, 2.4)))]
def street(x0, y, t, j=0):
    for i, (s, (x, dy)) in enumerate(zip(SH, ((-2.0, 0), (2.0, 0), (-2.0, 3.0), (2.0, 3.0)))): s.put((x0 + x, y + dy, j * .4 * abs(math.sin(t * 8 + i))), t, 1, turn=.35 if x < 0 else -.35)
def update(t):
    for p in PP + SH + [PH, HT]: p.off()
    for o in CS + BX + [TG, PG]: o.location = HIDE
    if t >= BREAK: return hook(t - END)
    if t < CUT[1]: return hook(t)
    if t < CUT[2]:
        e = ease(t, B1 - .05, .22); u, d = split(e, 930); PH.put((A1 - 1.0, -.6, 0), t, 1.0, .04 * math.sin(t * 6))
        for i, c in enumerate(CS[:5]): q = t - CUT[1] - .15 - i * .16; z = .1 + .17 * i; c.location = (A1 + 1.5, -.9, z + max(0, 5 - 16 * q * q)) if q > 0 else HIDE; c.scale = (1.9,) * 3; c.rotation_euler = (0, 0, 0)
        r = [dict(cam=((A1, 0, 1.6), (A1, -11.6, 3.0)), poly=u, bg=("dots", "FFE3A6", "FFC861"), anc=dict(ph=(A1 - 1, -.6, 3.4), co=(A1 + 1.5, -.9, 1.3)))]
        if e > .02:
            g = ease(t, B1 + .2, .7); DR.rotation_euler = (0, 0, -1.9 * g); PP[0].put((A1B + 1.75, -1.6, .3 * abs(math.sin(t * 8)) * g), t, 0, arm=1 if g > .5 else 0, k=1.15)
            r.append(dict(cam=((A1B, 0, 1.55), (A1B, -12.0, 2.9)), poly=d, bg=("burst",), anc=dict(dr=(A1B, 1, 3.2))))
        return r
    if t < CUT[3]:
        q = t - POPS[0]; PH.put((A2, -.8, .25 * abs(math.sin(t * 9)) + (14 * q if q > 0 else 0)), t, 1.25, arm=1) if q < .6 else None
        for i, (s, t0) in enumerate(zip(SH, POPS)):
            g = back(t, t0, .3); x, y, z = ((-1.55, .8, 3.6), (1.55, .8, 3.6), (-1.55, -.8, 0), (1.55, -.8, 0))[i]
            if t > t0: s.put((A2 + x, y, z), t, 1.0 * g, squash(t - t0 - .25))
        return [dict(cam=((A2, 0, 3.05), (A2, -14.2, 4.2)), poly=FULL, bg=("burst", "A5DCFF", "7CC6F7"), anc={f"s{i}": (A2 + x, y - .9, z + .25) for i, (x, y, z) in enumerate(((-1.55, .8, 3.6), (1.55, .8, 3.6), (-1.55, -.8, 0), (1.55, -.8, 0)))})]
    if t < CUT[4] or t >= CUT[6]:
        end = t >= CUT[6]; g = ease(t, G3 if not end else CUT[6] - .3, .5); DL[0].rotation_euler = (0, 0, 2.0 * g); DL[1].rotation_euler = (0, 0, -2.0 * g); street(A3, 4.6, t, end); GF.set(t); HT.put(t, H6, (A3, 3, 3.0), 2.2, 2.6) if end else None
        k = ease(t, H6 - .15, 1.0) if end else 0; t1 = G3 if not end else CUT[6] - 1.3
        for i in range(5):
            q = (t - t1 - .2 - i * .38) * 2.6; y = min(-3.6 + max(0, q), 9 if not end else 1.2 + .5 * i); hm = end and y >= 1.2 + .5 * i; PP[i].put((A3 + (-.7 if i % 2 else .7) * (1 - .35 * cl(q / 3)) + (0 if q > 0 else (-1.7 if i % 2 else 1.7) * (i // 2 + .1)), y - (0 if q > 0 else .25 * i), .18 * abs(math.sin(t * 11 + i))), t, i, k=.95, arm=1 if q > 0 else 0, turn=0 if hm else math.pi * .8 * cl(q * 2) * (1 if i % 2 else -1)) if y < 4 else None
        return [dict(cam=(mix((A3, 0, 2.75), (A3, 4, 2.3), k), mix((A3, -15.2, 4.2), (A3, -6.6, 3.9), k)), poly=FULL, bg=("dots",) if not end else ("burst",), anc=dict(top=(A3, -.4, 6.3)))]
    if t < CUT[5]:
        n = (4, 6)
        for c in (0, 1):
            x = A4 + (-1.5, 1.5)[c]; t0 = at(4, 1 - c)      # 右=契約している人が先
            for i in range(n[c]):
                b = BX[c * 4 + i]; a = (t0 + .25 + .1 * i) if i < 4 else R4 + (i - 4) * .14; q = t - a
                if q > 0: b.location = (x + .05 * (-1) ** i, 0, .37 + .75 * i + max(0, 6 - 22 * q * q)); b.rotation_euler = (0, 0, .08 * (-1) ** i)
            if t > t0 - .1: PP[3 * c + 0 if c else 1].put((x + (.0), -1.9, .35 * abs(math.sin(t * 8)) if c and t > R4 + .2 else 0), t, c, k=1.0, arm=1 if c and t > R4 else 0, sad=not c and t > R4 + .2)
        return [dict(cam=((A4, 0, 2.35), (A4, -13.8 + .5 * ease(t, CUT[4], 2), 4.0)), poly=FULL, bg=("dots", "FFE3A6", "FFC861") if t < R4 else ("burst",), anc=dict(a=(A4 - 1.5, -1.9, 0), b=(A4 + 1.5, -1.9, 0)))]
    e = ease(t, B5 - .05, .22); u, d = split(e, 760); PH.put((A5 - 1.0, -.6, 0), t, 1.0, .04 * math.sin(t * 6)); c = CS[0]; c.location = (A5 + 1.4, -.9, .75 + .2 * abs(math.sin(t * 6))); c.scale = (2.0,) * 3; c.rotation_euler = (math.pi / 2, 0, t * 2)
    r = [dict(cam=((A5, 0, 1.7 + .1 * e), (A5, -11.4, 2.9)), poly=u, bg=("dots",), anc=dict(co=(A5 + 1.4, -.9, 1.8)))]
    if e > .02:
        sq = .06 * abs(math.sin(t * 10)); PG.location = (A5B, -1.6, 0); PG.scale = (.88 * (1 + sq), .88, .88 * (1 - sq)); pos = ((-2.15, 1.1, 2.3), (2.15, 1.1, 2.3), (-2.3, 0, 0), (2.3, 0, 0))
        for i, (s, p) in enumerate(zip(SH, pos)): s.put((A5B + p[0], p[1], p[2]), t, .82, turn=.3 if p[0] < 0 else -.3)
        for i, c in enumerate(CS[1:21]):
            v = (t - B5 - .15) * 1.5 - i * .1
            if v < 0: continue
            v %= 2
            if v < 1: p = pos[i % 4]; a = Vector((A5B + p[0], p[1] - .9, p[2] + 1.5)); b = Vector((A5B, -1.6, 2.4)); c.location = a.lerp(b, v) + Vector((0, 0, 1.5 * math.sin(math.pi * v))); c.scale = (1.1,) * 3; c.rotation_euler = (t * 7 + i, t * 5, 0)
        r.append(dict(cam=((A5B, 0, 1.35), (A5B, -13.6, 3.4)), poly=d, bg=("burst",), anc=dict(pg=(A5B, -1.6, 2.6))))
    return r
run(update)
