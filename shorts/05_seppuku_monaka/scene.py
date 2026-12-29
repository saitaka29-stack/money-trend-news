"""切腹最中：118人が反対 → 名前の発表 → 忠臣蔵 → 縁起が悪い → おわびの手土産 → 7000個 → 名前が看板 → また反対の札へ"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../common"))
from comic import *
from comic_parts import *
P = json.load(open(f"{W}/phrases.json")); JA = any("ぁ" <= c <= "ん" for c in json.load(open(f"{W}/lines.json"))[0])
def F(i, x): return S[i] + D[i] * x                                         # 文の途中の時刻
def at(i, j, x, k=0): return S[i] + P[i][j][0] + k if j < len(P[i]) else F(i, x)
WHT, TAN, TAN2, AN, AN2, BLK_, RD = M("FFFFFF"), M("F0B968"), M("D9963F"), M("5B2A3C"), M("7A3B50"), M("221A1A"), M("E8202E")

# ---------- 部品 ----------
class Monaka:
    """丸い最中のさむらい。op=0 とじている, 1 あんこがあふれる。原点=足もと、高さ約2"""
    def __init__(s, small=False):
        s.o = empty(HIDE); n = 20 if small else 32
        s.sh = cyl(.95, .62, (0, 0, 1.0), TAN, s.o, .14, (math.pi / 2, 0, 0), n)
        if not small:
            for q in range(12): a = 2 * math.pi * q / 12; ball(.13, (.93 * math.cos(a), 0, 1 + .93 * math.sin(a)), TAN2, s.o, (1, 2, 1), 12)
        s.an = empty((0, -.3, .62), s.o); ball(.5, (0, 0, 0), AN, s.an, (1.35, .5, .52), 20); [ball(.17, (x, -.2, z), AN2, s.an, seg=12) for x, z in ((-.42, .05), (-.1, .12), (.28, .08), (.5, -.04), (.08, -.12), (-.3, -.12))]; ball(.17, (.0, -.27, .0), WHT, s.an, (1.5, .7, .8), 14)
        s.f = Face(s.o, 0, -.34, 1.3, 1.25); s.h = []
        if not small:
            band = box((1.72, .08, .2), (0, -.31, 1.68), WHT, s.o, .02); ball(.1, (0, -.37, 1.68), RD, s.o, (1, .4, 1), 14)
            ball(.24, (0, 0, 2.0), BLK_, s.o, (1.5, 1, .5), 16); k = ball(.12, (0, -.05, 2.17), BLK_, s.o, (1, 2.2, 1), 14)
            s.h = [ball(.17, HIDE, TAN, s.o) for _ in (0, 1)]; s.ft = [ball(.2, (q * .4, -.15, .06), TAN2, s.o, (1.2, 1.3, .7)) for q in (-1, 1)]
    def put(s, loc, t, k=1, op=1, rot=0, sad=False, sq=0, arm=0, ph=0, turn=0, hands=None):
        s.o.location = loc; s.o.scale = (k * (1 + sq * .5), k * (1 + sq * .5), k * (1 - sq)); s.o.rotation_euler = (0, rot, turn); s.an.scale = (max(.001, op),) * 3; s.f.set(t, sad, ph)
        for i, (q, h) in enumerate(zip((-1, 1), s.h)): h.location = hands[i] if hands else (q * (1.08 + .1 * arm), -.2, .75 + .95 * arm + arm * .08 * math.sin(t * 20 + q))
    def off(s): s.o.location = HIDE
def signboard(txt, w, h, size, bgc="FFF6E3", col=RD, fr="7A3B22"):
    e = empty(HIDE); box((w, .16, h), (0, 0, 0), M(fr), e, .05); box((w - .22, .18, h - .22), (0, -.02, 0), M(bgc), e, .02); text(txt, size, (0, -.13, -.02), col, e); return e
def placard(ok=False):
    e = empty(HIDE); cyl(.05, .9, (0, .06, -.65), TAN2, e, v=8); box((.82, .08, .82), (0, 0, 0), WHT, e, .03)
    if ok:
        bpy.ops.mesh.primitive_torus_add(major_radius=.24, minor_radius=.06, location=(0, -.06, 0), rotation=(math.pi / 2, 0, 0)); fin(bpy.context.object, M("2FB344"), e)
    else: [setattr(box((.66, .06, .13), (0, -.06, 0), RD, e, 0), "rotation_euler", (0, q * math.pi / 4, 0)) for q in (-1, 1)]
    return e
class Mob:
    """遠くの人：頭と体だけ"""
    def __init__(s, i): s.o = empty(HIDE); ball(.42, (0, 0, .45), M(CL[i % 6]), s.o, (1, .8, 1.1), 14); ball(.42, (0, 0, 1.15), M(SKIN[i % 5]), s.o, seg=16); ball(.44, (0, .1, 1.24), M(HR[(i * 5 + 1) % 6]), s.o, (1, .95, .9), 16); s.f = Face(s.o, 0, -.38, 1.12, .9, cheeks=False)
    def put(s, loc, t, i, sad=True): s.o.location = loc; s.f.set(t, sad, i)
    def off(s): s.o.location = HIDE

MK = Monaka(); MB = [Mob(i) for i in range(26)]; PL = [placard() for _ in range(26)]; OKP = placard(True); YES = Person(5)
SHOP = Person(3); cyl(.44, .5, (0, .06, 2.1), WHT, SHOP.b, .08); box((.62, .1, .6), (0, -.42, .55), WHT, SHOP.b, .04)      # 菓子職人
FAM = [Person(i) for i in (0, 1, 2, 4)]; WK = Suit(4); CL_ = Suit(1, "5B4636", "FFB400", True); LORD = Person(1)
KM = M("3E5C9A"); ball(.53, (0, 0, .62), KM, LORD.b, (1, .87, 1.08), 32); [setattr(prism([(0, .16), (q * .78, .3), (q * .62, -.2), (0, -.3)][::q], .2, (q * .12, -.1, .98), KM, LORD.b, .02), "name", "k") for q in (-1, 1)]; ball(.12, (0, -.1, 2.2), BLK_, LORD.b, (1, 2.2, 1), 14)
SM = [Monaka(True) for _ in range(28)]
# 0 会場
floor(0, "E7D8F5"); [box((9, 1.5, .6 + .75 * r), (0, 2.2 + 1.5 * r, .3 + .375 * r), M(("C9B2E3", "B79BD8", "A586CC")[r]), bevel=0) for r in range(3)]; cyl(1.35, .5, (0, -1.6, .25), M("FFD23F"))
# 1 発表
A1 = 200; floor(A1, "FFD23F"); SG = signboard("切腹最中" if JA else "SEPPUKU MONAKA", 4.7, 1.25, .95 if JA else .5)
# 2 忠臣蔵
A2 = 400; floor(A2, "4A4F7D"); [box((1.5, .1, 3.6), (A2 - 2.4 + 1.6 * i, 1.6, 1.8), WHT, None, .02) for i in range(4)]; box((7, .16, .25), (A2, 1.5, 3.6), M("7A3B22")); box((2.9, 2.2, .18), (A2, -.4, .09), M("F4F1E4")); cyl(.3, 7, (A2 + 3.0, 1.0, 3.2), M("6B4226")); [ball(r, (A2 + x, .9, z), M("FFB7D0"), seg=18) for x, z, r in ((2.9, 6.3, 1.3), (1.5, 6.7, 1.0), (.4, 6.3, .7), (3.4, 5.2, .9))]
PT = [ball(.14, HIDE, M("FF9DBF"), None, (1.3, .5, .9), 12) for _ in range(18)]
# 3 反対
A3 = 600; floor(A3, "8D93BE")
# 4 おわび
A4 = 800; floor(A4, "F2DDC2"); BX = empty(HIDE); box((1.15, .85, .34), (0, 0, 0), M("8A2436"), BX, .03); box((1.2, .9, .1), (0, 0, .2), M("B8324A"), BX, .03); box((.2, .92, .46), (0, 0, .02), M("FFD23F"), BX, 0)
# 5 たくさん
A5 = 1000; floor(A5, "FFF0C9"); box((6.0, 2.2, .7), (A5, -.2, .35), M("B87941"))
# 6 看板
A6 = 1200; floor(A6, "3C3F73"); [box((1.5, 1.4, h), (A6 + x, 4.4, h / 2), M(c), bevel=0) for x, h, c in ((-3.4, 6.2, "5A5FA0"), (-1.7, 4.4, "4C5190"), (0, 5.2, "5A5FA0"), (1.8, 4.0, "4C5190"), (3.5, 6.6, "5A5FA0"))]
[box((.24, .24, .24), (A6 + x, 3.66, z), M("FFE94A"), bevel=0) for x in (-3.7, -3.1, 3.2, 3.8) for z in (1.6, 2.6, 3.6, 4.6, 5.6)]; [cyl(.12, 3.4, (A6 + q * 1.9, .9, 1.6), M("8E93B8")) for q in (-1, 1)]; BB = signboard("切腹最中" if JA else "SEPPUKU MONAKA", 5.3, 1.5, 1.08 if JA else .56, "FFE03A", RD, "E8202E")
BU = [ball(.12, HIDE, M("FFFBE0"), seg=10) for _ in range(18)]

# ---------- 時間割 ----------
CUT = [s - .12 for s in S]; UP = .30
REV = at(1, 1, .3, -.05); OPEN = REV + .55
BAD = at(3, 1, .3); NOO = at(3, 2, .6)
GIV = at(4, 1, .35, .1); LAF = F(4, .72)
CNT = at(5, 1, .35); AD = at(6, 1, .5, .02); BREAK = END - .36
json.dump(dict(cut=CUT, up=UP, rev=REV, open=OPEN, bad=BAD, noo=NOO, giv=GIV, laf=LAF, cnt=CNT, ad=AD, brk=BREAK), open(f"{W}/events.json", "w"))
def hall(t, g):
    """g=札の上がり具合"""
    n = 0
    for r, m in enumerate((8, 9, 9)):
        for i in range(m):
            x = (i - (m - 1) / 2) * .88 + .2 * (r % 2) - .1; e = back(g, .02 * ((i * 5 + r * 3) % 9), .22) if g > 0 else 0; j = .08 * abs(math.sin(t * 9 + i + r)); z = .6 + .75 * r
            MB[n].put((x, 2.0 + 1.5 * r, z + j), t, n); PL[n].location = (x + .1, 1.62 + 1.5 * r, z + .7 + 1.38 * e + j); PL[n].scale = (max(.01, e * .95),) * 3; PL[n].rotation_euler = (0, .16 * math.sin(t * 8 + n), 0); n += 1
def update(t):
    hide_all([MK, YES, SHOP, WK, CL_, LORD] + MB + FAM + SM, PL + PT + BU + [OKP, SG, BX, BB])
    if t < CUT[1] or t >= BREAK:
        lp = t >= BREAK; g = 0 if lp else t - UP; hall(t, g); u = max(0, g); MK.put((0, -1.6, .5), t, 1.15, 0, .05 * math.sin(t * (24 if g > 0 else 7)), g > .1, .1 * math.exp(-u * 6) if g > 0 else 0, hands=((-.62, -.5, 1.05), (.62, -.5, 1.05)) if g > .1 else None)
        if not lp: q = ease(t, F(0, .62), .25); YES.put((1.8, -2.3, -2.6 + 2.6 * q), t, 5, arm=0, hands=[(-.6, -.1, .75), (.62, -.35, 1.5)], k=.9); OKP.location = (2.25, -2.75, -2.6 + 4.5 * q); OKP.scale = (.9,) * 3
        k = .14 * math.exp(-u * 5) * math.sin(t * 60) if g > 0 else 0
        return [dict(cam=((0, 0, 2.75 + k), (0, -14.0 + (0 if lp else .9 * ease(t, UP, 2)), 3.9)), poly=FULL, bg=("gloom", "C9C3E8", "9E94CF") if g <= 0 else ("burst", "FFB3A8", "FF8478"), anc=dict(mk=(0, -2, 2.9), yes=(2.0, -2.5, 2.1)))]
    if t < CUT[2]:
        v = t - REV; b = back(t, REV, .28) if v > 0 else 0; o = back(t, OPEN, .3) if t > OPEN else 0
        MK.put((A1, 0, .1 + .22 * abs(math.sin(t * 7))), t, 1.75, o, .05 * math.sin(t * 6), arm=1 if v > 0 else 0, sq=.2 * math.exp(-(t - OPEN) * 7) if t > OPEN else 0)
        if v > 0: SG.location = (A1, -.6, 5.35); SG.scale = (max(.02, 1.15 * b),) * 3; SG.rotation_euler = (0, .03 * math.sin(t * 9), 0)
        return [dict(cam=((A1, 0, 2.75), (A1, -13.4 + .7 * ease(t, REV, .3), 3.3)), poly=FULL, bg=("dots", "FFE3A6", "FFC861") if v < 0 else ("burst",), anc=dict(be=(A1, -.8, 1.4), mk=(A1, -.5, 3.6)))]
    if t < CUT[3]:
        LORD.put((A2, -.4, .16), t, 1, sit=True, k=1.45, hands=[(-.3, -.55, .5), (.3, -.55, .5)])
        for i, p in enumerate(PT): u = (t * .32 + i * .173) % 1; p.location = (A2 + 3.2 - (i * 1.7 % 6.4) - 1.2 * u + .3 * math.sin(t * 3 + i), -1.2 - .5 * (i % 3), 7.2 - 7.2 * u); p.rotation_euler = (0, .7 * math.sin(t * 2 + i), 0)
        return [dict(cam=((A2, 0, 2.75), (A2, -13.2 + 1.1 * ease(t, CUT[2], 3.2), 3.3)), poly=FULL, bg=("dots", "8E93D8", "6A6FBC"), anc=dict(ld=(A2, -.6, 3.4)))]
    if t < CUT[4]:
        n = t > NOO; SHOP.put((A3, .3, 0), t, 3, sad=True, k=1.2, hands=[(-.5, -.4, 1.75), (.5, -.4, 1.75)] if n else [(-.42, -.55, .95), (.42, -.55, .95)], rot=.03 * math.sin(t * 25) if n else 0)
        if not n: MK.put((A3, -.62, 1.0), t, .42, 1)
        else: MK.put((A3, -1.9, 0), t, .75, 1, .04 * math.sin(t * 20), True)
        for i, p in enumerate(FAM):
            x, y = ((-2.3, -.9), (2.3, -.9), (-1.75, 2.0), (1.75, 2.0))[i]; e = ease(t, CUT[3] + .1 + .1 * i, .25); d = -1 if x > 0 else 1; p.put((A3 + x * (1.9 - .9 * e), y, (.15 if y < 0 else .9) + .25 * abs(math.sin(t * 10 + i))), t, i, True, k=1.0 if y < 0 else 1.05, turn=d * .75, hands=[(-.4, -.75, 1.0 + .1 * math.sin(t * 18)), (.4, -.75, 1.2 + .1 * math.cos(t * 18))])
        return [dict(cam=((A3, 0, 2.35), (A3, -13.4 + .8 * ease(t, NOO, .3), 3.7)), poly=FULL, bg=("gloom",) if not n else ("burst", "FFB3A8", "FF8478"), anc=dict(a=(A3 - 2.3, -.9, 2.4), b=(A3 + 2.3, -.9, 2.4), sh=(A3, 0, 3.2)))]
    if t < CUT[5]:
        l = t > LAF; e = ease(t, GIV, .3); bow = .0 if l else .55 * ease(t, CUT[4], .3); CL_.mad(not l)
        WK.put((A4 - 1.5, -.4, .0 + (.3 * abs(math.sin((t - LAF) * 9)) if l else 0)), t, 4, sad=not l, k=1.25, rot=bow, arm=1 if l else None, turn=0 if l else .75, hands=None if l else [(.35 + .35 * e, -.7, .8), (.75 + .2 * e, -.45, .8)])
        CL_.put((A4 + 1.55, -.2, .06 * abs(math.sin(t * 20)) if not l else .3 * abs(math.sin((t - LAF) * 9))), t, 1, sad=not l, k=1.35, turn=0 if l else -.35, rot=0 if not l else .08 * math.sin(t * 14), hands=[(-.5, -.45, .8), (.5, -.45, .8)])
        if not l: BX.location = (A4 - 1.5 + 1.35 * e, -1.7, 1.0 + .15 * e); BX.scale = (max(.02, min(1, e * 1.5)),) * 3; BX.rotation_euler = (.25, 0, .1)
        else: MK.put((A4 + .05, -1.9, .0 + .2 * abs(math.sin(t * 9))), t, .85, back(t, LAF, .3), arm=1)
        puff((A4 + .05, -1.8, 1.2), t - LAF, .8)
        return [dict(cam=((A4, 0, 2.15), (A4, -12.8 + .6 * ease(t, LAF, .3), 3.3)), poly=FULL, bg=("gloom", "C9C3E8", "9E94CF") if not l else ("burst",), anc=dict(wk=(A4 - 1.5, -.5, 3.0), cl=(A4 + 1.55, -.4, 3.2)))]
    if t < CUT[6]:
        n = cl((t - CUT[5] - .1) / max(.5, CNT + .9 - CUT[5])) * 28; i = 0
        for r, m in enumerate((7, 6, 5, 4, 3, 2, 1)):
            for c in range(m):
                if i < n: u = cl((n - i) / 2.5); SM[i].put((A5 + (c - (m - 1) / 2) * .86, -.35, .72 + r * .74 + 3.5 * (1 - u) ** 2), t, .44, 1, .06 * math.sin(t * 9 + i), ph=i)
                i += 1
        h = .3 * abs(math.sin(t * 8)); SHOP.put((A5 - 2.25, -2.2, h), t, 3, arm=1, k=.95); WK.put((A5 + 2.25, -2.2, .3 * abs(math.sin(t * 8 + 1))), t, 4, arm=1, k=.95)
        return [dict(cam=((A5, 0, 2.95), (A5, -14.0 + .7 * ease(t, CNT, .4), 4.0)), poly=FULL, bg=("burst", "FFE3A6", "FFC861") if t < CNT else ("burst",), anc=dict(top=(A5, -.5, 6.4)))]
    v = t - AD; b = back(t, CUT[6] + .05, .3); BB.location = (A6, .7, 4.35); BB.scale = (max(.02, b * (1 + .03 * math.sin(t * 9) * (v > 0))),) * 3
    if v > 0:
        for i, o in enumerate(BU): q = i / 18 * 2 * math.pi; o.location = (A6 + max(-2.75, min(2.75, 3.9 * math.cos(q))), .5, 4.35 + max(-.86, min(.86, 1.4 * math.sin(q)))); o.scale = (1.4 if (i + int(t * 8)) % 2 else .7,) * 3
    MK.put((A6, -.9, .1 + (.3 * abs(math.sin(t * 8)) if v > 0 else 0)), t, 1.0, 1, .05 * math.sin(t * 6), arm=1 if v > 0 else 0)
    for i, p in enumerate((FAM[0], FAM[1], FAM[2], CL_)): x = (-2.35, -1.45, 1.45, 2.35)[i]; p.put((A6 + x, -1.7 - .6 * (i in (0, 3)), .3 * abs(math.sin(t * 9 + i)) if v > 0 else 0), t, i, arm=1 if v > 0 else 0, k=.95)
    CL_.mad(False)
    return [dict(cam=((A6, 0, 2.7), (A6, -13.8 + .7 * ease(t, AD, .4), 3.2)), poly=FULL, bg=("dots", "6A6FBC", "4A4F96") if v < 0 else ("burst",), anc=dict(bb=(A6, 0, 5.4)))]
run(update)
