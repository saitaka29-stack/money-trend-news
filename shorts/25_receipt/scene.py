"""レシート宝くじ：ゴミ箱に落ちるレシート → くじの番号 → 売上を隠す店 → 見張りは無理 → 客が押し寄せる → 税収1.75倍 → ごほうび → またゴミ箱へ"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../common"))
from comic_props import *
W_, INK = M("FFFFFF"), M("3A3348")

class Slip:
    """レシートのキャラ（下がギザギザの紙）"""
    def __init__(s, num="AB-28473915"):
        s.o = empty(HIDE); s.b = empty((0, 0, 0), s.o); w = .85; n = 8
        z = [(-w + 2 * w * i / n, .0 if i % 2 else .16) for i in range(n + 1)]
        prism(z + [(w, 2.75), (-w, 2.75)], .14, (0, 0, 0), W_, s.b, .02)
        box((1.2, .06, .12), (0, -.08, 2.5), INK, s.b, 0)
        for i, (l, r) in enumerate(((.62, .3), (.5, .24))): box((l, .05, .07), (-.62 + l / 2, -.08, .98 - i * .16), M("A9A3B8"), s.b, 0); box((r, .05, .07), (.62 - r / 2, -.08, .98 - i * .16), M("A9A3B8"), s.b, 0)
        box((1.5, .06, .36), (0, -.08, .48), M("FFD23F"), s.b, 0); text(num, .235, (0, -.125, .48), INK, s.b)
        s.f = Face(s.b, 0, -.1, 1.72, 1.35); s.h = [ball(.16, (q * 1.02, -.12, 1.3), M("FFE3C2"), s.b) for q in (-1, 1)]
    def put(s, loc, t, k=1, rot=0, sad=False, sq=0, up=0):
        s.o.location = loc; s.o.scale = (k * (1 + sq * .6), k, k * (1 - sq)); s.o.rotation_euler = (0, rot, 0); s.f.set(t, sad)
        for q, h in zip((-1, 1), s.h): h.location = (q * (1.02 + .06 * up), -.14, 1.2 + 1.1 * up + .12 * math.sin(t * 24 + q) * up)
class Bin:
    def __init__(s):
        s.o = empty(HIDE); c, d = M("5B8DEF"), M("3767C4")
        bpy.ops.mesh.primitive_cone_add(radius1=.95, radius2=1.3, depth=2.1, location=(0, 0, 1.05), vertices=40, end_fill_type="NOTHING"); fin(bpy.context.object, c, s.o)
        cyl(.95, .05, (0, 0, .03), d, s.o); ring(1.3, .11, (0, 0, 2.1), d, s.o, (0, 0, 0)); cyl(1.2, .02, (0, 0, 1.5), M("1F2F55"), s.o, 0)
        s.f = Face(s.o, 0, -1.16, 1.2, 1.7)
    def put(s, loc, t, sq=0): s.o.location = loc; s.o.scale = (1 + sq * .5, 1 + sq * .5, 1 - sq); s.f.set(t)
class Shop:
    def __init__(s, x, y=0, z=0, k=1, col="FF5A5F", bld=True):
        s.o = empty((x, y, z)); s.o.scale = (k,) * 3; c = M(col); o = s.o
        if bld: box((4.4, .3, 4.0), (0, 1.2, 2.0), M("FFE7C2"), o, 0)
        box((4.2, 1.0, 1.15), (0, -.35, .58), M("C98A4B"), o, .06); box((4.5, 1.25, .16), (0, -.35, 1.22), M("8B5A2B"), o, .04)
        for i in range(8): box((.56, 1.7, .14), (-1.96 + i * .56, -.1, 3.75), c if i % 2 == 0 else W_, o, 0).rotation_euler = (.42, 0, 0)
        for q in (-1, 1): cyl(.07, 3.6, (q * 2.1, -.6, 1.8), M("8B5A2B"), o, v=12)
class Safe:
    def __init__(s):
        s.o = empty(HIDE); box((2.0, 1.5, 1.9), (0, 0, 1.0), M("7F8CA8"), s.o, .1); box((1.6, .1, 1.5), (0, -.76, 1.0), M("2C3350"), s.o, .04)
        s.d = empty((-.85, -.8, 1.0), s.o); box((1.7, .16, 1.6), (.85, 0, 0), M("AAB6CF"), s.d, .06); ring(.26, .06, (1.35, -.14, -.35), M("FFD23F"), s.d); s.f = Face(s.d, .8, -.1, .15, 1.3)
    def put(s, loc, t, op=0, k=1, sad=False): s.o.location = loc; s.o.scale = (k,) * 3; s.d.rotation_euler = (0, 0, -op); s.f.set(t, sad)

SL = Slip(); SL2 = Slip(); BN = Bin(); SF = Safe(); CO = Coins(14); CO2 = Coins(12); DR = drops(6, M("5CC8FF"))
ME, C2, C3, C4 = Person(3), Person(0), Person(1), Person(2); BOSS = Person(5); GV = Person(1, True)
hide(SL.o, SL2.o, BN.o, SF.o, ME, C2, C3, C4, BOSS, GV)
floor(0, "FFF0C9")
A1 = 200; floor(A1, "DDF3FF"); DRUM = empty((A1 + 30, 0, 0)); floor(A1 + 30, "FFE1EC")
ring(1.65, .14, (0, 0, 2.2), M("FF4D6D"), DRUM); cyl(1.6, .06, (0, .5, 2.2), M("FFF8E8"), DRUM, rot=(math.pi / 2, 0, 0)); [box((.2, .3, 1.5), (q * 1.25, .1, .6), M("C73355"), DRUM).__setattr__("rotation_euler", (0, -q * .5, 0)) for q in (-1, 1)]
BL = [ball(.33, HIDE, M(CL[i % 6]), None, seg=18) for i in range(11)]; hide(*BL)
A2 = 400; floor(A2, "FFE6C9"); Shop(A2)
SACK = empty((A2 - 1.75, -1.9, 0)); ball(.85, (0, 0, .72), M("4B3B63"), SACK, (1, .9, .95), 28); cyl(.36, .4, (0, 0, 1.55), M("4B3B63"), SACK); ring(.36, .08, (0, 0, 1.42), M("FFD23F"), SACK, (0, 0, 0)); SKF = Face(SACK, 0, -.76, .82, 1.5, W_)
A2b = 440; floor(A2b, "C9D3EE")
A3 = 600; floor(A3, "E8E2FF")
for r in range(3):
    if r: box((9, 2.6, .3), (A3, r * 2.6 + .6, r * 2.05 - .15), M("CFC4F5"), bevel=0)
    for i in range(3): Shop(A3 + (i - 1) * 2.35, r * 2.6 + .4, r * 2.05, .48, CL[(r * 3 + i) % 6])
A4 = 800; floor(A4, "FFE3C2"); Shop(A4, .6, 0, 1.12, "FF9F1C"); REG = box((.9, .6, .6), (A4 - .75, .1, 1.75), M("5C677D")); box((.62, .06, .22), (A4 - .75, -.22, 1.85), M("BDF7C8"))
MINI = [prism([(-.26, 0), (-.13, .08), (0, 0), (.13, .08), (.26, 0), (.26, .85), (-.26, .85)], .05, HIDE, W_, None, 0) for _ in range(9)]; [box((.34, .02, .05), (0, -.04, z), M("8A839C"), m, 0) for m in MINI for z in (.3, .45, .6)]; hide(*MINI)
A5 = 1000; floor(A5, "FFF3C4"); B1_ = cyl(.95, 1, (A5 - 1.35, 0, .5), M("AEB9CC"), bevel=0); B2_ = cyl(.95, 1, (A5 + 1.35, 0, .5), M("FFC21F"), bevel=0)
A6 = 1200; floor(A6, "C9D3EE"); CAM = empty((A6 + 1.0, 0, 2.7)); box((1.9, 1.0, 1.0), (0, 0, 0), M("5C677D"), CAM, .1); cyl(.42, .5, (0, -.6, 0), M("2C3350"), CAM, rot=(math.pi / 2, 0, 0)); cyl(.2, .1, (0, -.86, 0), M("FF4D4D"), CAM, rot=(math.pi / 2, 0, 0)); cyl(.1, 2.4, (A6 + 1.0, .2, 1.2), M("3A3348"))
A6b = 1240; floor(A6b, "FFF0C9")

# ---------- 時間割 ----------
HIT = .42; J1 = at(0, 1.5, .62); B1 = at(1, 1.42, .5); H2 = at(2, 1, .3); B2 = at(2, 2, .55); NO = at(3, 1.55, 1.55)
ASK = at(4, 3.1, 1.05); R75 = at(5, 1.15, .72); B6 = at(6, 2, 2) - .05; BRK = END - .42
events(hit=HIT, j1=J1, b1=B1, h2=H2, b2=B2, no=NO, ask=ASK, r75=R75, b6=B6, brk=BRK)
def hook(t, q):
    """q: 着地からの秒。負=落下中"""
    z = 1.35 if q > 0 else 1.35 + 2.0 * min(1, -q / HIT) ** .7
    SL.put((.03 * math.sin(t * 50) * (q > 0), 0, z + (.12 * abs(math.sin(q * 9)) if q > 0 else 0)), t, 1.35, .1 * math.sin(t * 11) if q > 0 else q * .9, q > 0 and t < J1, damp(q, .22), 1 if q > 0 else .5)
    BN.put((0, 0, 0), t, damp(q, .18)); sweat(DR, t, (0, -.7, 4.4), 1.5) if q > .1 else None
def update(t):
    clear()
    if t < CUT[1]:
        q = t - HIT; hook(t, q)
        if t > J1: CO.rain(t, J1 - .5, (0, 2.0, .2), 3, 7, 1.2)
        return [dict(cam=((0, 0, 3.05 + shake(q)), (0, -14.2 + 1.0 * ease(t, HIT, 2.6), 4.7)), poly=FULL, bg=("burst",), anc=dict(top=(0, -.3, 5.2), f=(.5, -.3, 3.8)))]
    if t < CUT[2]:
        e = ease(t, B1 - .05, .22); u, d = split(e, 980); q = t - CUT[1]
        SL.put((A1 + .75, -.2, .1 + .1 * abs(math.sin(t * 7))), t, 1.42, .05 * math.sin(t * 6), sq=damp(q, .14), up=.6); ME.put((A1 - 1.75, -.7, 0), t, 3, arm=1 if q > .8 else 0, k=1.1)
        r = [dict(cam=((A1, 0, 1.95 - .2 * e), (A1, -12.6, 3.2)), poly=u, bg=("dots",), anc=dict(num=(A1 + .75, -.4, .82), top=(A1 + .75, -.2, 4.1)))]
        if e > .02:
            for i, b in enumerate(BL): a = t * 5 + i * 2.4; R_ = 1.05 * abs(math.sin(i * 1.7 + t * 2.3)); b.location = (A1 + 30 + R_ * math.cos(a), -.1 - .1 * (i % 3), 2.2 + R_ * math.sin(a))
            CO.burst(t, B1 + .1, (A1 + 30, -1.2, 2.0), .8)
            r.append(dict(cam=((A1 + 30, 0, 1.9), (A1 + 30, -10.5, 2.6)), poly=d, bg=("burst", "FFC2D1", "FF9DB5"), anc=dict(dr=(A1 + 30, 0, 2.2))))
        return r
    if t < CUT[3]:
        e = ease(t, B2 - .05, .22); u, d = split(e, 1000); h = t > H2
        BOSS.put((A2 + .55, .45, .75), t, 1, hands=[(-.75, -.75, .95 + .15 * math.sin(t * 14)), (.6, -.6, .8)] if h else None, k=1.12); SACK.scale = (1.05 + (.07 * math.sin(t * 12) if h else 0),) * 3; SKF.set(t)
        if h: CO.arc(t, H2, (A2 + .3, -.9, 1.5), (A2 - 1.75, -1.9, 1.7), 1.3, 1.6, 6)
        r = [dict(cam=((A2, 0, 1.9), (A2, -12.4 + .6 * ease(t, CUT[2], 2), 3.3)), poly=u, bg=("dots", "FFD9A0", "FFB75E"), anc=dict(sk=(A2 - 1.75, -1.9, 2.0), bo=(A2 + .55, .3, 3.2)))]
        if e > .02:
            SF.put((A2b + 1.05, 0, 0), t, 1.9, 1.05, True); GV.put((A2b - 1.35, -.5, 0), t, 1, sad=True, k=1.1, arm=.5); sweat(DR, t, (A2b - 1.35, -1.0, 1.9))
            r.append(dict(cam=((A2b, 0, 1.0), (A2b, -11.4, 2.2)), poly=d, bg=("gloom",), anc=dict(gv=(A2b - 1.35, -.5, 2.6), sf=(A2b + 1.05, -.8, 1.1))))
        return r
    if t < CUT[4]:
        q = t - CUT[3]; n = t > NO; x = 1.55 * math.sin(q * 7.5) if not n else 0
        GV.put((A3 + x, -1.9, .25 * abs(math.sin(t * 14)) if not n else 0), t, 1, sad=n, k=1.25, turn=.5 * math.cos(q * 7.5) if not n else 0, arm=0 if not n else 1, sq=damp(t - NO, .25)); sweat(DR, t, (A3 + x, -2.4, 2.4), 1.2, 2.4)
        return [dict(cam=((A3, 0, 2.75 + shake(t - NO)), (A3, -13.6, 6.0)), poly=FULL, bg=("burst", "D9CCFF", "B7A3F7"), anc=dict(gv=(A3 + x, -1.9, 2.9)))]
    if t < CUT[5]:
        q = t - ASK; m = t > ASK; j = lambda p: .35 * abs(math.sin(t * 8 + p)) if m else 0
        BOSS.put((A4 + .75, .95, 1.0), t, 1, sad=m, k=1.12, arm=.8 if m else 0); sweat(DR, t, (A4 + .75, .3, 3.0)) if m else None
        g = 1 - ease(t, ASK - .35, .35)                                         # 客が左右からなだれこむ
        for p, x, y, s_, f in ((ME, -2.05, -1.7, 1.05, 0), (C2, 2.1, -1.8, 1.05, 1.3), (C3, -.9, -3.0, 1, 2.2), (C4, 1.0, -3.1, 1, 3.1)): p.put((A4 + x + (4.5 if x > 0 else -4.5) * g, y, j(f)), t, f, arm=1, k=s_)
        for i, o in enumerate(MINI):
            v = (t - CUT[4] - .5) * 1.3 - i / 9
            if v > 0: v %= 1; o.location = (A4 - .75 + (i % 3 - 1) * 2.0 * v, .1 - 1.6 * v, 2.0 + 3.6 * v - 2.2 * v * v); o.rotation_euler = (0, math.sin(t * 6 + i) * .5, 0)
        return [dict(cam=((A4, 0, 2.05 + shake(q, .08)), (A4, -14.2, 4.2)), poly=FULL, bg=("burst", "FFE9A8", "FFCF5C"), anc=dict(reg=(A4 - .75, -.2, 2.1), bo=(A4 + .75, .4, 3.6), c1=(A4 - 2.05, -1.7, 2.6), c2=(A4 + 2.1, -1.8, 2.6)))]
    if t < CUT[6]:
        h1 = .2 + 1.4 * ease(t, CUT[5], .5); g = back(t, R75 - .05, .45) if t > R75 - .05 else 0; h2 = h1 * (1 + .75 * g)      # 1 : 1.75
        for o, h in ((B1_, h1 * 1.05), (B2_, h2 * 1.05)): o.scale.z = h; o.location.z = h / 2
        SF.put((A5 - 1.35, 0, h1 * 1.05), t, 0, .72); GV.put((A5 + 1.35, 0, h2 * 1.05 + (.3 * abs(math.sin((t - R75) * 7)) if t > R75 else 0)), t, 1, k=1.0, arm=1 if t > R75 else 0)
        if t > R75: CO.rain(t, R75 - .3, (A5, 1.6, 0), 3.2, 7, 1.0)
        return [dict(cam=((A5, 0, 2.35), (A5, -13.6 + .7 * ease(t, CUT[5], 2), 3.8)), poly=FULL, bg=("burst", "A5DCFF", "7CC6F7") if t < R75 else ("burst",), anc=dict(a=(A5 - 1.35, -1, .45), b=(A5 + 1.35, -1, .45), top=(A5 + 1.35, 0, h2 * 1.05 + 2.3)))]
    if t < BRK:
        e = ease(t, B6 - .05, .22); u, d = split(e, 800); CAM.rotation_euler = (.25 + .25 * e, 0, -.5 + .5 * math.sin(t * 3)); ME.put((A6 - 1.5, -.5, 0), t, 3, k=1.15, arm=0, sad=t < B6)
        r = [dict(cam=((A6, 0, 1.9 - .1 * e), (A6, -11.0, 2.7)), poly=u, bg=("gloom", "AEB9DC", "7380B0"), anc=dict(cam=(A6 + 1, 0, 3.4)))]
        if e > .02:
            q = t - B6; SL2.put((A6b, -.3, .3 * abs(math.sin(q * 7))), t, 1.3, .06 * math.sin(t * 8), sq=damp(q, .15), up=1); C2.put((A6b - 2.1, 0, .35 * abs(math.sin(t * 8))), t, 0, arm=1, k=1.05); C4.put((A6b + 2.1, 0, .35 * abs(math.sin(t * 8 + 1))), t, 2, arm=1, k=1.05); CO2.rain(t, B6 - .5, (A6b, 1.2, 0), 3, 5.5, 1.1)
            r.append(dict(cam=((A6b, 0, 1.55), (A6b, -13.6, 3.0)), poly=d, bg=("burst",), anc=dict(sl=(A6b, -.3, 4.0))))
        return r
    hook(t, -HIT); SL.o.location.z += 4 * (1 - ease(t, BRK, END - BRK))              # 冒頭の「落ちる直前」へ戻る
    return [dict(cam=((0, 0, 3.05), (0, -14.2, 4.7)), poly=FULL, bg=("burst",), anc=dict(top=(0, -.3, 5.2)))]
run(update)
