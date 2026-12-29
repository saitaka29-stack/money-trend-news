"""ジュースの箱：おしゃれに変身した箱を客が素通り → 前は人気者 → 美容室で変身 → 見つからない → 売上の崖 → 元に戻す → 客がかけよる → また変身
箱の絵は架空（実在の商品には似せない）"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../common"))
from comic import *
from comic_cast import *
P = json.load(open(f"{W}/phrases.json")); JA = any("ぁ" <= c <= "ん" for c in json.load(open(f"{W}/lines.json"))[0])
at = lambda i, j, k=0: S[i] + P[i][j][0] + k
WHT, ORG, ORG2, GRN, GRY = M("FFFFFF"), M("FF8A1F"), M("FFB347"), M("3FAE4B"), M("C9D2E0")

# ---------- 部品 ----------
def floor(x, c, w=18): box((w, 16, .3), (x, -2, -.15), M(c), bevel=0)
def carton(col, top):
    """牛乳パック型。底の中心が原点、幅1.3 高さ約2.5"""
    e = empty(HIDE); box((1.3, 1.1, 1.75), (0, 0, .88), M(col), e, .05)
    p = prism([(-.55, 0), (.55, 0), (.09, .5), (-.09, .5)], 1.3, (0, 0, 1.75), M(top), e, .03); p.rotation_euler = (0, 0, math.pi / 2); box((1.3, .13, .26), (0, 0, 2.33), M(top), e, .03); cyl(.17, .2, (.28, -.36, 2.02), M("FFFFFF" if top != "FFFFFF" else "3A3F55"), e, rot=(.75, 0, 0), v=20)
    return e
class Old:
    """前の箱：大きなオレンジの顔（みんなの目印）"""
    def __init__(s, face=True):
        s.o = carton("FFE9A8", "3FAE4B"); cyl(.54, .1, (0, -.55, .92), ORG, s.o, rot=(math.pi / 2, 0, 0)); l = ball(.2, (.2, -.6, 1.5), GRN, s.o, (1.25, .3, .6), 14); l.rotation_euler = (0, -.5, 0)
        s.f = Face(s.o, 0, -.62, .93, 1.1) if face else None
    def put(s, loc, t, k=1, rot=0, sad=False, sq=0, turn=0, ph=0):
        s.o.location = loc; s.o.scale = (k * (1 + sq * .5), k * (1 + sq * .5), k * (1 - sq)); s.o.rotation_euler = (0, rot, turn)
        if s.f: s.f.set(t, sad, ph)
    def off(s): s.o.location = HIDE
class New(Old):
    """新しい箱：白くておしゃれ。サングラスと蝶ネクタイつき（fancy）"""
    def __init__(s, face=True, fancy=False):
        s.o = carton("F7F7FA", "DDE1EA"); box((.86, .03, .1), (0, -.555, .42), M("B9C1D0"), s.o, 0); box((.5, .03, .07), (0, -.555, .26), M("D3D8E3"), s.o, 0)
        s.f = Face(s.o, 0, -.6, 1.05, 1.1) if face else None; s.g = []
        if fancy:
            g = empty((0, 0, 0), s.o); s.g = [g]
            for q in (-1, 1): box((.42, .07, .27), (q * .24, -.7, 1.1), M("23233A"), g, .05)
            box((.2, .06, .06), (0, -.7, 1.16), M("23233A"), g, 0)
            for q in (-1, 1): b = prism([(0, -.04), (q * .26, -.16), (q * .26, .16), (0, .04)][::q], .1, (0, -.62, .62), M("E0355B"), s.o, .02)
def shelf(x, y=.9, w=6.6, rows=(0, 2.95), h=6.4):
    box((w, .2, h), (x, y + .9, h / 2), M("5E7FB8"), bevel=0)
    for z in rows: box((w, 1.7, .22), (x, y, z + .5), M("E6ECF5"), bevel=.03); box((w, .06, .3), (x, y - .88, z + .5), M("FF5A5F"), bevel=0)
def cans(x, y, z, n=6, w=5.6, seed=0):
    c = ("8338EC", "2EC4B6", "3A86FF", "FF7BAC", "7BC74D")
    for i in range(n): q = x - w / 2 + w * (i + .5) / n; a = c[(i + seed) % 5]; cyl(.3, 1.0 + .3 * ((i + seed) % 3), (q, y, z + .5 + .15 * ((i + seed) % 3)), M(a), v=20); cyl(.31, .3, (q, y, z + .55), WHT, v=20)

O1, N1 = Old(), New(fancy=True); OS = [Old(face=i < 2) for i in range(5)]; NS = [New(face=False) for _ in range(6)]
CU = [Person(i) for i in (3, 1, 2, 0)]; BOSS = Person(1, True); HAIR = Person(5)
SMK = [ball(.5, HIDE, WHT, seg=14) for _ in range(9)]
# 0 店の棚（冒頭・最後）
floor(0, "DCE9F7"); shelf(0); cans(0, 1.0, 3.55, 6, 5.8); box((2.3, 1.5, .3), (0, -.35, .95), M("FFD23F")); box((1.9, 1.3, .8), (0, -.35, .4), M("FF8A1F")); [cans(q * 2.35, 1.0, .6, 2, 1.6, 2 + q) for q in (-1, 1)]
AR = empty(HIDE); prism([(-.42, 1.7), (.42, 1.7), (.42, .35), (.95, .35), (0, -.85), (-.95, .35), (-.42, .35)][::-1], .4, (0, 0, 0), M("F2293A"), AR, .06)
# 1 2009年：前の箱は人気者
A1 = 200; floor(A1, "DCE9F7"); shelf(A1)
# 2 中身は同じ／美容室
A2 = 400; floor(A2, "FFE6C7"); GL = empty((A2 + 1.35, -.6, 0)); cyl(.62, 1.5, (0, 0, .78), M("DDF1FF"), GL); JU = cyl(.63, 1.1, (0, -.02, .62), ORG, GL); cyl(.64, .06, (0, 0, 1.5), WHT, GL); GF = Face(GL, 0, -.66, .75, 1.1)
GL2 = empty((A2 - 1.35, -.6, 0)); cyl(.62, 1.5, (0, 0, .78), M("DDF1FF"), GL2); cyl(.63, 1.1, (0, -.02, .62), ORG, GL2); cyl(.64, .06, (0, 0, 1.5), WHT, GL2); GF2 = Face(GL2, 0, -.66, .75, 1.1)
A2b = 500; floor(A2b, "F7D9EC"); box((2.6, .2, 3.4), (A2b, 1.8, 2.9), M("BFE7FF")); box((2.9, .16, 3.7), (A2b, 1.92, 2.9), M("FFB400")); cyl(.95, .35, (A2b, -.1, .85), M("E0355B")); cyl(.16, .8, (A2b, -.1, .4), GRY); cyl(.6, .1, (A2b, -.1, .05), GRY)
SC = empty(HIDE); [setattr(box((.09, .06, .95), (q * .16, 0, .35), GRY, SC, .02), "rotation_euler", (0, q * .35, 0)) for q in (-1, 1)]; [ball(.16, (q * .2, 0, -.2), M("E0355B"), SC, (1, .5, 1), 14) for q in (-1, 1)]
# 3 見つからない
A3 = 600; floor(A3, "DCE9F7"); shelf(A3)
A3b = 700; floor(A3b, "9AA3C8"); LT = []
for i in range(12): e = empty(HIDE); box((1.0, .1, .68), (0, 0, 0), WHT, e, .02); prism([(-.48, .33), (.48, .33), (0, -.06)][::-1], .04, (0, -.07, 0), M("FFD6DC"), e, 0); ball(.1, (0, -.1, -.05), M("F2293A"), e, seg=10); LT.append(e)
# 4 売上の崖
A4 = 800; floor(A4, "C3C9E6"); BAR = [box((1.02, 1.0, 1), (A4 - 2.3 + 1.15 * i, 0, .5), M(c), bevel=.03) for i, c in enumerate(("3AB8A0", "FFD23F", "FFB400", "FF8A1F", "F2293A"))]; BH = (5.0, 4.75, 3.9, 2.6, 1.0)
BILL = []
for i in range(10): e = empty(HIDE); box((.8, .05, .42), (0, 0, 0), M("9BD88F"), e, .02); cyl(.13, .06, (0, -.01, 0), M("4C9A52"), e, rot=(math.pi / 2, 0, 0), v=16); BILL.append(e)
# 5 会議で決定
A5 = 1000; floor(A5, "FFE9B8"); box((5.2, 1.7, .2), (A5, -.6, 1.0), M("B87941")); [box((.25, 1.2, .95), (A5 + q * 2.3, -.6, .47), M("8A5A3A")) for q in (-1, 1)]; [box((.6, .4, .05), (A5 + q * 1.7, -1.0, 1.13), WHT) for q in (-1, 1)]
CF = [box((.2, .04, .2), HIDE, M(c), bevel=0) for c in ("FF5A5F", "3A86FF", "FFD23F", "2EC4B6", "FF7BAC", "8338EC") * 3]

# ---------- 時間割 ----------
CUT = [s - .12 for s in S]; TR = .55                                       # 変身の瞬間
DN = at(0, 1, .55) if len(P[0]) > 1 else S[0] + D[0] * .6
SAL = (at(2, 1) if len(P[2]) > 1 else S[2] + D[2] * .42) - .05; CHG = SAL + (S[2] + D[2] - SAL) * .55
CMP = at(3, 2, -.05) if len(P[3]) > 2 else S[3] + D[3] * .55
FAL = at(4, 1, .1) if len(P[4]) > 1 else S[4] + D[4] * .35
BK_ = S[5] + D[5] * .60; FND = S[6] + D[6] * .45; BREAK = END - .36
json.dump(dict(cut=CUT, tr=TR, dn=DN, sal=SAL, chg=CHG, cmp=CMP, fal=FAL, bk=BK_, fnd=FND, brk=BREAK), open(f"{W}/events.json", "w"))
def shades(v): N1.g[0].scale = (1 if v else .001,) * 3
def clear():
    for p in [O1, N1, BOSS, HAIR] + OS + NS + CU: p.off()
    for o in SMK + LT + BILL + CF + [AR, SC]: o.location = HIDE
def puff(c, u, k=1):
    """変身のけむり"""
    if not 0 <= u < .5: return
    for i, o in enumerate(SMK): q = i * 2.4; r = (.5 + 1.9 * u ** .6) * k; o.location = (c[0] + r * math.cos(q), c[1] - .7, c[2] + r * math.sin(q)); o.scale = (max(.01, 1.5 * k * (1 - u / .5)),) * 3
def walk(p, x, y, t, i, d=1, **k): p.put((x, y, .1 * abs(math.sin(t * 10 + i))), t, i, turn=d * .9, rot=.05 * math.sin(t * 10 + i), **k)
def confetti(t, t0, c):
    for i, o in enumerate(CF): u = t - t0 - .02 * i; q = i * 2.4; o.location = HIDE if u < 0 else (c[0] + 3.0 * math.cos(q) * min(1, u * 2.4), c[1] - .5, c[2] + (1.2 + (i % 4) * .5) * min(1, u * 3) - 2.0 * u * u); o.rotation_euler = (t * 7 + i, t * 5, i)
def shop(t, hero_old, sad=False, z=0, cam_=True):
    h = (0, -.35, 1.1); a = O1 if hero_old else N1; a.put(h, t, 1.55, .04 * math.sin(t * 6), sad); return h
def update(t):
    clear()
    if t < CUT[1] or t >= BREAK:
        lp = t >= BREAK; u = t - TR
        if lp or u < 0: O1.put((0, -.35, 1.1 + .1 * abs(math.sin(t * 8))), t, 1.55, .05 * math.sin(t * 8))
        else:
            sad = t > DN; N1.put((0, -.35, 1.1), t, 1.55, 0 if sad else .05 * math.sin(t * 7), sad, .3 * math.exp(-u * 6) * math.cos(u * 18) + (.07 if sad else 0)); puff((0, -.6, 2.8), u, 1.3)
            shades(not sad)
            for i, p in enumerate(CU): walk(p, -4.4 + (t - TR - .15 - i * .55) * 4.4, -2.9 - .3 * (i % 2), t, i, 1, k=1.0)
        if t > DN and not lp: e = ease(t, DN, .22); AR.location = (2.0, -1.6, 7.6 - 3.0 * e + .08 * math.sin(t * 16)); AR.scale = (.95,) * 3
        return [dict(cam=((0, 0, 2.75), (0, -14.0 + .9 * ease(t, TR, 1.5) * (not lp), 3.7)), poly=FULL, bg=("dots", "FFF0C2", "FFD977"), anc=dict(hero=(0, -1, 5.0), ar=(2.0, -1.6, 4.6)))]
    if t < CUT[2]:
        q = t - CUT[1]
        for i, b in enumerate(OS):
            tk = .55 + i * .38; x = A1 - 2.4 + 1.2 * i; gone = q > tk
            if not gone: b.put((x, .55, .62), t, .88, 0, ph=i)
            elif i < 4: b.put((A1 + (-2.05, -.7, .75, 2.05)[i], -2.75, 2.55 + .3 * abs(math.sin(t * 9 + i))), t, .62, .1 * math.sin(t * 8), ph=i)
        for i, p in enumerate(CU): g = q > .55 + i * .38; p.put((A1 + (-2.05, -.7, .75, 2.05)[i], -2.5, .3 * abs(math.sin(t * 9 + i)) if g else 0), t, i, arm=1 if g else 0, k=1.0, turn=0 if g else math.pi * .85)
        for i, n in enumerate((-1.7, 0, 1.7)): NS[i].off()
        O1.put((A1, .55, 3.57), t, 1.05, .05 * math.sin(t * 7))
        return [dict(cam=((A1, 0, 2.75), (A1, -13.8 + .7 * ease(t, CUT[1], 2), 3.7)), poly=FULL, bg=("dots", "FFF0C2", "FFD977"), anc=dict(hero=(A1, -.4, 6.0), cu=(A1 + .8, -2.7, 2.2)))]
    if t < CUT[3]:
        e = ease(t, SAL, .22); u, d = split(e, 860); g = .06 * math.sin(t * 9)
        O1.put((A2 - 1.35, .75, 0), t, 1.75, g * .4); N1.put((A2 + 1.35, .75, 0), t, 1.75, -g * .4)
        GL.scale = GL2.scale = (.8,) * 3
        for a in (GF, GF2): a.set(t)
        r = [dict(cam=((A2, 0, 1.7), (A2, -12.0, 3.4)), poly=u, bg=("burst", "FFE3A6", "FFC861"), anc=dict(g1=(A2 - 1.35, -1.2, 1.8), g2=(A2 + 1.35, -1.2, 1.8)))]
        if e > .02:
            v = t - CHG; c = OS[0] if v < 0 else NS[0]; z = 1.05
            if v < 0: OS[0].put((A2b, -.1, z), t, 1.15, .05 * math.sin(t * 22), turn=(t - SAL) * 3)
            else: NW = N2; NW.put((A2b, -.1, z), t, 1.15, .05 * math.sin(t * 7), sq=.25 * math.exp(-v * 6) * math.cos(v * 18))
            puff((A2b, -.5, 2.4), v, 1.1); HAIR.put((A2b - 1.9, -.5, 0), t, 5, k=1.15, hands=[(-.56, -.1, .75), (.75, -.35, 1.45 + .2 * math.sin(t * 20))]); SC.location = (A2b - 1.0, -1.05, 1.95 + .23 * math.sin(t * 20)); SC.rotation_euler = (0, 1.2 + .2 * math.sin(t * 25), 0); SC.scale = (.9,) * 3
            r.append(dict(cam=((A2b, 0, 2.0), (A2b, -11.0, 2.9)), poly=d, bg=("dots", "FFD0EA", "FF9FD0"), anc=dict(hero=(A2b, -.8, 4.0))))
        return r
    if t < CUT[4]:
        if t < CMP:
            for i, n in enumerate(NS): n.put((A3 - 1.9 + 1.9 * (i % 3), .55, .62 + 2.95 * (i // 3)), t, .95)
            for i, p in enumerate(CU[:3]): x = A3 + (-1.9, .1, 2.0)[i]; look_ = math.sin(t * 5 + i * 2); p.put((x + .3 * look_, -2.6 - .2 * (i % 2), 0), t, i, sad=True, k=1.05, turn=.7 * look_, hands=[(-.5, -.35, 1.75), (.56, -.1, .75)])
            return [dict(cam=((A3, 0, 2.75), (A3, -13.6, 3.7)), poly=FULL, bg=("dots",), anc=dict(c1=(A3 - 1.9, -2.6, 2.4), c3=(A3 + 2.0, -2.6, 2.4)))]
        u = t - CMP; N1.put((A3b, 0, 0), t, 1.7, .04 * math.sin(t * 30), True, .06); shades(0)
        for i, l in enumerate(LT):
            v = u - i * .1; q = i * 2.399
            if v < 0: continue
            e = ease(v, 0, .3); a = (A3b + 7 * math.cos(q), -2, 5 + 5 * math.sin(q)); b = (A3b + (-2.4 + .75 * (i % 7)) * 1.0, -1.7 - .5 * (i % 3), .3 + .28 * (i // 4)); l.location = mix(a, b, e); l.rotation_euler = (-.5 * e, q * (1 - e) + .25 * math.sin(q * 5), 0); l.scale = (1.05,) * 3
        return [dict(cam=((A3b, 0, 2.0), (A3b, -12.6 + .6 * ease(t, CMP, 1.2), 3.4)), poly=FULL, bg=("gloom",), anc=dict(hero=(A3b, -1, 4.3)))]
    if t < CUT[5]:
        for i, b in enumerate(BAR): h = BH[i] * max(.02, ease(t, CUT[4] + .05 + .09 * i, .3)); b.scale.z = h; b.location.z = h / 2
        q = cl((t - FAL) / (S[4] + D[4] - FAL - .35)) * 4; i = min(3, int(q)); f = q - i; f = f * f * (3 - 2 * f); x = -2.3 + 1.15 * (i + f); z = BH[i] + (BH[i + 1] - BH[i]) * f + .7 * math.sin(math.pi * f)
        if q >= 4: x, z = 2.3, BH[4]
        N1.put((A4 + x, -.05, z), t, .72, .35 * math.sin(math.pi * f) if q < 4 else .06 * math.sin(t * 25), t > FAL, .15 if q >= 4 else 0); shades(t <= FAL)
        for i, b in enumerate(BILL):
            v = (t - FAL) * 1.0 - i * .13
            if v > 0: v %= 1.3; b.location = (A4 - 1.6 + .42 * i + 1.6 * v + .3 * math.sin(t * 5 + i), -1.6, 3.2 + 4.2 * v); b.rotation_euler = (.4 * math.sin(t * 6 + i), .5 * math.sin(t * 4 + i), 0)
        return [dict(cam=((A4, 0, 2.95), (A4, -14.0 + .8 * ease(t, FAL, 1.5), 3.9)), poly=FULL, bg=("gloom",) if t > FAL else ("dots",), anc=dict(b0=(A4 - 2.3, -.6, .3), b4=(A4 + 2.3, -.6, .3), hero=(A4 + x, -.5, z + 1.9)))]
    if t < CUT[6]:
        v = t - BK_; h = .4 * abs(math.sin(v * 8)) if v > 0 else 0; BOSS.put((A5 - 1.75, .7, .2 + h), t, 1, k=1.15, arm=1 if v > 0 else None, hands=None if v > 0 else [(-.56, -.1, .75), (.7, -.5, 1.55 + .1 * math.sin(t * 20))]); HAIR.put((A5 + 1.85, .7, .2 + h), t, 5, k=1.05, arm=1 if v > 0 else 0)
        if v < 0: N1.put((A5, -.7, 1.1), t, 1.15, .04 * math.sin(t * 25), True); shades(0)
        else: O1.put((A5, -.7, 1.1 + .25 * abs(math.sin(v * 8))), t, 1.3, .06 * math.sin(t * 8), sq=.3 * math.exp(-v * 6) * math.cos(v * 18)); confetti(t, BK_, (A5, -.7, 3.4))
        puff((A5, -1, 2.5), v, 1.25)
        return [dict(cam=((A5, 0, 2.5), (A5, -13.0 + .7 * ease(t, BK_, .4), 3.7)), poly=FULL, bg=("gloom", "C9C3E8", "9E94CF") if v < 0 else ("burst",), anc=dict(boss=(A5 - 1.75, .5, 3.4), hero=(A5, -1, 4.7)))]
    v = t - FND; O1.put((0, -.35, 1.1 + .12 * abs(math.sin(t * 8))), t, 1.55, .05 * math.sin(t * 8))
    for i, p in enumerate(CU):
        x1 = (-2.2, -1.05, 1.05, 2.2)[i]; x0 = -5.5 if i < 2 else 5.5; e = ease(t, CUT[6] + .1 + .13 * i, FND - CUT[6] - .3); x = x0 + (x1 - x0) * e
        if e < 1: walk(p, x, -2.6 - .25 * (i in (1, 2)), t, i, 1 if i < 2 else -1)
        else: p.put((x, -2.6 - .25 * (i in (1, 2)), .32 * abs(math.sin(t * 9 + i))), t, i, arm=1)
    return [dict(cam=((0, 0, 2.75), (0, -14.0, 3.7)), poly=FULL, bg=("burst",), anc=dict(hero=(0, -1, 5.0), c1=(-1.25, -2.8, 2.4)))]
N2 = New(fancy=True)
_clear = clear
def clear(): _clear(); N2.off(); shades(1)
run(update)
