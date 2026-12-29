"""組み立て家具：バラバラの部品が合体 → ガタガタの棚 → 実験 → 値段の差 → ハートが育つ → 仕上げだけ客が参加 → またバラバラへ"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../common"))
from comic import *
from comic_cast import *
P = json.load(open(f"{W}/phrases.json")); JA = len(P[0]) > 1
at = lambda i, j, k=0: S[i] + P[i][j][0] + k
WD, WD2, W_ = M("E8A95B"), M("C47F3A"), M("FFFFFF")

# ---------- 部品 ----------
def floor(x, c): box((16, 13, .3), (x, -2.5, -.15), M(c), bevel=0)
class Shelf:
    """部品が飛んできて合体する、ちょっとゆがんだ棚。a=0 バラバラ, 1 完成"""
    def __init__(s):
        s.o = empty(); s.p = []
        def part(o, loc, rot, far, spin): s.p.append((o, loc, rot, far, spin))
        part(box((.22, 1.0, 3.0), (0, 0, 0), WD2, s.o, .05), (-1.12, 0, 1.62), .07, (-2.1, -.4, 2.1), 1.6)
        part(box((.22, 1.0, 3.0), (0, 0, 0), WD2, s.o, .05), (1.12, 0, 1.55), -.05, (2.0, -.3, 3.9), -1.2)
        for z, r, f, q in ((.3, .02, (-.7, -.9, .75), 2.4), (1.75, -.06, (.4, -.6, 5.1), -2.2), (3.1, .09, (-1.6, -.2, 4.7), 1.3)):
            part(box((2.75 if z > 3 else 2.2, 1.12, .2), (0, 0, 0), WD, s.o, .05), (0, 0, z), r, f, q)
        d = empty((0, 0, 0), s.o); box((1.98, .95, 1.12), (0, 0, 0), M("FF8F5A"), d, .08); s.f = Face(d, 0, -.5, .1, 1.35); part(d, (0, -.1, 1.0), .03, (.2, -1.6, 2.9), .5)
        s.sc = []
        for i in range(4):
            e = empty((0, 0, 0), s.o); cyl(.1, .5, (0, 0, -.2), M("B9C2CF"), e, v=14); cyl(.2, .1, (0, 0, .08), M("8E99AB"), e, v=20); s.sc.append(e)
        s.pt = empty((0, 0, 0), s.o); cyl(.24, .36, (0, 0, .18), M("FF5A5F"), s.pt); [ball(.2, (x, 0, z), M("2FB344"), s.pt, (1, .7, 1.3)) for x, z in ((0, .62), (-.2, .5), (.2, .5))]
    def put(s, loc, t, a=1, wob=0, k=1, sad=False, sq=0):
        s.o.location = loc; s.o.rotation_euler = (0, wob, 0); s.o.scale = (k * (1 + sq * .5), k, k * (1 - sq)); s.f.set(t, sad)
        for i, (o, l, r, f, q) in enumerate(s.p):
            e = cl(a * 1.9 - i * .16); e = e * e * (3 - 2 * e); fl = (f[0], f[1], f[2] + .12 * math.sin(t * 5 + i) * (1 - e)); o.location = mix(fl, l, e); o.rotation_euler = (0, r + (q + .15 * math.sin(t * 4 + i)) * (1 - e), 0)
        for i, o in enumerate(s.sc):
            e = cl(a * 2 - 1); x = (-1, 1)[i % 2]; o.location = mix((-1.45 if i == 0 else x * (2.5 - .5 * (i // 2)), -1.2, (3.3 if i == 0 else 1.4 + 1.45 * (i % 3)) + .15 * math.sin(t * 6 + i)), (x * 1.12, -.15, 3.3) if i < 2 else (x * 1.32, -.3, .55), e)
            o.rotation_euler = (0, (1 - e) * (1.2 * x + t * 5) + (0 if i < 2 else x * math.pi / 2) * e, 0)
        s.pt.location = (.55 + 4 * math.sin(wob), -.1, 3.2) if a > .95 else HIDE; s.pt.rotation_euler = (0, -wob * 1.5, 0)
class Hammer:
    def __init__(s): s.o = empty(); cyl(.08, 1.0, (0, 0, .4), WD2, s.o, v=16); cyl(.2, .62, (0, 0, .95), M("7C879B"), s.o, rot=(0, math.pi / 2, 0), v=24)
HW = 3.6                                                           # 1秒に打つ回数
def swing(t, t0): u = ((t - t0) * HW) % 1; return ease(u, .15, .5) * (1 - ease(u, .72, .28))     # 0=当たった瞬間 1=振りかぶり
def pbox(loc, k=1, tilt=0, own=False):
    """実験の箱。own=自分で組み立てた（ばんそうこう付き）"""
    e = empty(loc); e.scale = (k,) * 3; box((1.5, 1.2, 1.05), (0, 0, .55), M("4FA3FF"), e, .08); box((1.66, 1.36, .26), (0, 0, 1.2), M("2C6FC9"), e, .07).rotation_euler = (0, tilt, 0)
    f = Face(e, 0, -.62, .62, 1.05)
    if own:
        for r in (.6, -.6): box((.36, .05, .1), (.5, -.62, .92), M("FFD9A8"), e, .02).rotation_euler = (0, r, 0)
    return e, f
def heart(r, d, loc, m):
    pts = [(r / 16 * 16 * math.sin(q) ** 3, r / 16 * (13 * math.cos(q) - 5 * math.cos(2 * q) - 2 * math.cos(3 * q) - math.cos(4 * q))) for q in (2 * math.pi * i / 36 for i in range(36))]
    return prism(pts[::-1], d, loc, m, None, .06)

SH = Shelf(); SH2 = Shelf(); ME = Person(3); FR = Person(0); GV = Person(1, True); BUY = Person(2); HM = Hammer(); HS = [heart(.3, .16, HIDE, M("FF4D6D")) for _ in range(8)]
floor(0, "FFF3DC")
A1 = 200; floor(A1, "E4F0FF"); BX1, BF1 = pbox((A1 + .75, -.5, 0), 1.1, .07, True)
A2 = 400; floor(A2, "FFE9F0"); BX2, BF2 = pbox((A2, -1, 0), 1.0)
A3 = 600; floor(A3, "FFF0C9"); C1 = box((1.75, 1.5, 1), (A3 - 1.35, 0, .5), M("AEB9CC"), bevel=.03); C2 = box((1.75, 1.5, 1), (A3 + 1.35, 0, .5), M("FF5A5F"), bevel=.03); R1, RF1 = pbox((A3 - 1.35, 0, 0), .95); R2, RF2 = pbox((A3 + 1.35, 0, 0), .95, .07, True)
A4 = 800; floor(A4, "FFE3EA"); BX4, BF4 = pbox((A4 + 1.05, -.6, 0), 1.1, .07, True); BH = heart(1, .5, (0, 0, 0), M("FF3B5F")); BHF = Face(BH, 0, -.32, .12, 1.0)
A5 = 1000; floor(A5, "D9F5EC"); box((4.6, 1.7, 1.1), (A5, -.9, .55), M("3AB8A0"), bevel=.12); box((4.9, 1.95, .18), (A5, -.9, 1.18), W_, bevel=.06)
CK = empty((A5, -1.0, 1.27)); cyl(.95, .12, (0, 0, .06), M("C9D6E8"), CK); cyl(.82, .95, (0, 0, .58), M("FFF6E3"), CK, .1); cyl(.85, .24, (0, 0, 1.0), M("FF9FB8"), CK, .09)
for i in range(9): q = 2 * math.pi * i / 9; ball(.15, (.78 * math.cos(q), .78 * math.sin(q), .9), M("FF9FB8"), CK, (1, 1, 1.4), 14)
CKF = Face(CK, 0, -.84, .5, .95); BR = empty(); ball(.32, (0, 0, .3), M("FF2E4C"), BR, (1, 1, 1.15)); [ball(.13, (.14 * math.cos(q), .14 * math.sin(q), .64), M("2FB344"), BR, (1.3, 1.3, .4), 12) for q in (0, 1.6, 3.1, 4.7)]

# ---------- 時間割 ----------
CUT = [s - .12 for s in S]; ASM = .62
B1 = S[1] + D[1] * (.5 if JA else .52)
B2 = at(2, 2, -.05) if JA else at(2, 1, -.05)
G3 = S[3] + (P[3][0][1] if JA else .3); R63 = at(3, 2, .15) if JA else S[3] + D[3] * .66
B5 = S[5] + D[5] * (.42 if JA else .5); H6 = at(6, 1) if JA else S[6] + D[6] * .5
BREAK = END - .36; HAM2, HAM4 = CUT[2] + .15, CUT[4] + .1
json.dump(dict(cut=CUT, asm=ASM, b1=B1, b2=B2, g3=G3, r63=R63, b5=B5, h6=H6, brk=BREAK, ham2=HAM2, ham4=HAM4, hw=HW), open(f"{W}/events.json", "w"))
def hearts(t, t0, c, r=2.2, up=2.6):
    for i, h in enumerate(HS):
        v = (t - t0) * .7 - i / 8
        if v < 0: h.location = HIDE; continue
        u = v % 1; h.location = (c[0] + (i * 3 % 8 / 3.5 - 1) * r * .75 + .2 * math.sin(t * 4 + i), c[1] - .3 * (i % 2), c[2] + up * u); h.scale = (max(.01, math.sin(math.pi * u) * 1.25),) * 3; h.rotation_euler = (0, .3 * math.sin(t * 5 + i), 0)
def build(t, x0, bx, t0):
    """x0=人, bx=箱。金づちで打つ"""
    s = swing(t, t0); n = max(0, (t - t0) * HW); hit = max(0, .9 - (n % 1) * 3) if n > 0 else 0; bx.scale = (1.1 * (1 + .06 * hit), 1.1, 1.1 * (1 - .1 * hit)); hz = 1.0 + .75 * s
    ME.put((x0, -.65, 0), t, 3, hands=[(-.6, -.3, .75), (.66, -.5, hz)], k=1.1); HM.o.location = (x0 + .73, -1.25, hz * 1.1); HM.o.rotation_euler = (0, 1.15 - 1.3 * s, 0); HM.o.scale = (1.15,) * 3
    return n, hit
def update(t):
    for p in (ME, FR, GV, BUY): p.off()
    for o in HS + [HM.o, BR, SH2.o]: o.location = HIDE
    if t < CUT[1]:
        q = t - ASM; a = cl(t / ASM); sq = .16 * math.exp(-q * 6) * abs(math.cos(q * 15)) if q > 0 else 0; w = .05 * math.sin(t * 9) if q > 0 else 0
        SH.put((.55, 0, 0), t, a, w, 1.12, sq=sq); ME.put((-2.0, -1.1, .6 * abs(math.sin(q * 7)) if q > 0 else 0), t, 3, arm=1, k=1.05)
        if q > .3: hearts(t, ASM + .3, (.4, -.9, 3.2))
        sh = .1 * math.exp(-q * 5) * math.sin(q * 60) if q > 0 else 0; z = .9 * ease(t, ASM, CUT[1] - ASM)
        return [dict(cam=((0, 0, 1.95 + sh), (0, -13.8 + z, 4.1)), poly=FULL, bg=("burst",), anc=dict(top=(.55, -.5, 4.5), me=(-2.0, -1.1, 2.4)))]
    if t < CUT[2]:
        e = ease(t, B1 - .05, .22); u, d = split(e, 930); w = .11 * math.sin(t * 17) * (.6 + .4 * math.sin(t * 5)); SH.put((0, 0, .06 * abs(math.sin(t * 17))), t, 1, w, 1.1)
        r = [dict(cam=((0, 0, 1.7 + .5 * e), (0, -11.6, 3.4 + .4 * e)), poly=u, bg=("dots", "FFE3A6", "FFC861"), anc=dict(top=(0, -.5, 4.3)))]
        if e > .02:
            hg = math.sin(t * 6) * .05; ME.put((A4 - .3 + hg, -1.0, 0), t, 3, hands=[(.64, -.62, 1.15), (.72, -.5, .42)], k=1.2); BX4.location = HIDE; SH2.put((A4 + 1.35 + hg, 0, 0), t, 1, hg * .6, .82); BH.location = HIDE; hearts(t, B1 + .1, (A4 + .1, .2, 1.6), 2.6, 2.6)
            r.append(dict(cam=((A4 + .35, 0, .8), (A4 + .35, -10.4, 2.0)), poly=d, bg=("burst", "FFB3C7", "FF8FAB"), anc=dict(hug=(A4 - .2, -1, 2.9))))
        return r
    if t < CUT[3]:
        e = ease(t, B2 - .05, .22); u, d = split(e, 960); build(t, A1 - 1.05, BX1, HAM2); BF1.set(t)
        r = [dict(cam=((A1, 0, 1.5 - .1 * e), (A1, -11.8 + .6 * e, 3.0)), poly=u, bg=("dots", "BFE0FF", "7FBCF5"), anc=dict(hit=(A1 + .75, -1, 2.0), me=(A1 - 1.05, -.6, 2.7)))]
        if e > .02:
            g = ease(t, B2 + .15, .4); FR.put((A2 - 1.35, -.4, 0), t, 0, hands=[(-.5, -.35, .8), (.62, -.45, .95)] if g > .9 else None); GV.put((A2 + 1.6, -.4, 0), t, 1, hands=[(-.62, -.45, .95), (.5, -.35, .8)] if g < .5 else None); BX2.location = (A2 + .9 - 1.0 * g, -1.1, .15 + .8 * math.sin(math.pi * g)); BF2.set(t)
            r.append(dict(cam=((A2, 0, .75), (A2, -11.8, 2.1)), poly=d, bg=("dots", "FFD0DD", "FFA3BC"), anc=dict(bx=(A2 - .1, -1.1, 2.0), fr=(A2 - 1.35, -.4, 2.4))))
        return r
    if t < CUT[4]:
        h1 = .3 + 1.5 * ease(t, G3, .5); g = back(t, R63 - .05, .4) if t > R63 - .05 else 0; h2 = h1 + 1.8 * .63 * g      # 棒の高さの比は 1 : 1.63
        for c, h in ((C1, h1), (C2, h2)): c.scale.z = h; c.location.z = h / 2
        R1.location.z = h1; R2.location.z = h2 + (.35 * abs(math.sin((t - R63 - .4) * 7)) if t > R63 + .4 else 0); RF1.set(t, t > R63 + .1); RF2.set(t)
        return [dict(cam=((A3, 0, 1.75), (A3, -13.2 + .7 * ease(t, CUT[3], 1.5), 3.4)), poly=FULL, bg=("burst", "A5DCFF", "7CC6F7") if t < R63 else ("burst",), anc=dict(r2=(A3 + 1.35, 0, h2 + 1.6), b1=(A3 - 1.35, -.8, .5), b2=(A3 + 1.35, -.8, .5)))]
    if t < CUT[5]:
        n, hit = build(t, A4 - .8, BX4, HAM4); g = min(1, (math.floor(n) + 1 if n > 0 else 0) / (D[4] * HW * .75)); BX4.location = (A4 + 1.05, -.6, 0); BF4.set(t)
        k = .35 + 1.15 * g + .14 * hit; BH.location = (A4 + .15, .5, 3.45 + .7 * g + .05 * math.sin(t * 6)); BH.scale = (k,) * 3; BH.rotation_euler = (0, .06 * math.sin(t * 7), 0); BHF.set(t)
        return [dict(cam=((A4 + .1, 0, 1.9), (A4 + .1, -12.6, 3.4)), poly=FULL, bg=("burst", "FFC2D1", "FF9DB5"), anc=dict(hit=(A4 + 1.0, -1, 2.0), me=(A4 - .8, -.7, 2.6)))]
    if t < CUT[6]:
        g = ease(t, B5, .45); up = t > B5 + .45; GV.put((A5 - 1.85, .4, .35), t, 1, arm=0, k=1.05); j = .35 * abs(math.sin((t - B5 - .45) * 8)) if up else 0
        BUY.put((A5 + 1.9, .4, .35 + j), t, 2, arm=1 if up else None, hands=None if up else [(-.66, -.9, 1.0 + .5 * g), (.56, -.1, .75)], k=1.05); a = Vector((A5 + 1.2, -1.45, 1.5 + .08 * math.sin(t * 7))); b = Vector((A5, -1.0, 2.45))
        BR.location = a.lerp(b, g) + Vector((0, 0, .9 * math.sin(math.pi * g))); BR.scale = (1.15,) * 3; sq = .2 * math.exp(-(t - B5 - .45) * 7) * abs(math.cos((t - B5 - .45) * 16)) if up else 0; CK.scale = (1.1 * (1 + sq * .5), 1.1 * (1 + sq * .5), 1.1 * (1 - sq)); CKF.set(t)
        return [dict(cam=((A5, 0, 1.75), (A5, -12.0 + .8 * ease(t, CUT[5], 1.6), 3.5)), poly=FULL, bg=("burst", "A5F0E0", "5AD6C0"), anc=dict(ck=(A5, -1, 3.2), buy=(A5 + 1.9, .4, 2.9), gv=(A5 - 1.75, .4, 3.0)))]
    # 棚と大よろこび → バラバラ → 冒頭へ
    a = 1 - ease(t, BREAK, .34); q = max(0, t - H6); SH.put((.55, 0, 0), t, a, .05 * math.sin(t * 9) * a, 1.12, sq=.1 * math.exp(-q * 6) * abs(math.cos(q * 15)) if t > H6 and a > .9 else 0)
    ME.put((-2.0 + .5 * ease(t, CUT[6], .4) * a, -1.1, .45 * abs(math.sin(q * 7)) * a), t, 3, arm=1, k=1.05)
    if a > .5: hearts(t, CUT[6], (.2, -.9, 2.4), 3.4, 3.0)
    return [dict(cam=((0, 0, 1.95), (0, -13.8, 4.1)), poly=FULL, bg=("burst",) if a < .5 else ("burst", "FFC2D1", "FF9DB5"), anc=dict(top=(.55, -.5, 4.5)))]
run(update)
