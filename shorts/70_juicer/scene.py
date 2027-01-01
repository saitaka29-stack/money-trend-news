"""ジュース機：機械 対 素手 → 機械がしぼる → 札束の山 → 記者が手で → ほぼ同じ！ → 販売終了 → 困りごとを聞く → また対決へ"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../common"))
from comic_props import *
P = json.load(open(f"{W}/phrases.json")); at = lambda i, j, k=0: S[i] + P[i][j][0] + k
JU, GN = "FF9A1F", "4CBB3A"

class Press:
    """高級ジュース機"""
    def __init__(s):
        s.o = empty(); s.b = empty((0, 0, 0), s.o); b = s.b
        box((2.2, 1.9, .34), (0, -.1, .17), M("C7D0DE"), b, .12); box((2.0, 1.1, 1.3), (0, .35, .95), M("E6EBF3"), b, .1); box((2.2, 1.7, 2.1), (0, 0, 2.45), W_, b, .32)
        box((1.3, .1, .1), (0, -.86, 1.62), M("3A4560"), b, .03); cyl(.17, .36, (0, -.6, 1.32), M("3A4560"), b); cyl(.13, .09, (.78, -.84, 3.15), M("2EC4B6"), b, rot=(math.pi / 2, 0, 0))
        box((1.1, .55, .12), (0, 0, 3.52), M("3A4560"), b, .03); s.f = Face(b, 0, -.9, 2.5, 1.7)
        s.cr = empty((0, -.1, 3.5), b); cyl(.55, .3, (0, 0, .15), M("FFC400"), s.cr, 0); [ball(.13, (.48 * math.cos(q), .48 * math.sin(q), .42), M("FF4D4D" if i % 2 else "FFC400"), s.cr, (1, 1, 1.5), 14) for i, q in enumerate(math.pi * 2 * i / 7 for i in range(7))]
        s.sw = [ball(.09, HIDE, M("6FD0FF"), b, (1, .6, 1.5)) for _ in range(5)]
    def put(s, loc, t, k=1, sad=False, rot=0, sq=0, crown=False, sweat=False, jit=0):
        s.o.location = (loc[0] + jit * math.sin(t * 70), loc[1], loc[2]); s.o.rotation_euler = (0, rot, 0); s.o.scale = (k * (1 + sq * .5), k, k * (1 - sq)); s.f.set(t, sad); s.cr.location = (0, -.1, 3.5) if crown else HIDE
        for i, b in enumerate(s.sw):
            u = (t * 1.2 + i * .37) % 1; x = (-1, 1)[i % 2] * (.95 + .12 * (i % 3)); b.location = (x, -.9, 3.2 - 1.6 * u) if sweat else HIDE
    def off(s): s.o.location = HIDE
class Pack:
    def __init__(s):
        s.o = empty(); box((1.5, .55, 1.9), (0, 0, 0), M(JU), s.o, .2); box((1.3, .4, .3), (0, 0, 1.0), M(GN), s.o, .08); cyl(.13, .3, (0, 0, -1.05), W_, s.o)
        for q in (-.5, .5): ball(.2, (q * .5, -.1, 1.3), M(GN), s.o, (.7, .5, 1.5), 16).rotation_euler = (0, q, 0)
        s.f = Face(s.o, 0, -.3, .42, 1.15)
    def put(s, loc, t, k=1, sq=0, rot=0, sad=False): s.o.location = loc; s.o.scale = (k * (1 - .42 * sq), k * (1 + .5 * sq), k * (1 + .1 * sq)); s.o.rotation_euler = (0, rot, 0); s.f.set(t, sad)
    def off(s): s.o.location = HIDE
class Glass:
    def __init__(s, c="DCEFFF"):
        s.o = empty(); cyl(.52, .1, (0, 0, .05), M(c), s.o, .03); cyl(.55, 1.1, (0, .12, .6), M(c), s.o, .03); s.j = cyl(.46, 1, (0, -.14, .5), M(JU), s.o, 0); s.f = Face(s.o, 0, -.63, .5, .8)
    def put(s, loc, t, a, k=1): s.o.location = loc; s.o.scale = (k,) * 3; h = max(.02, a) * .98; s.j.scale = (1, 1, h); s.j.location.z = .1 + h / 2; s.f.set(t)
    def off(s): s.o.location = HIDE
ST = [cyl(.1, 1, HIDE, M(JU), bevel=0, v=14) for _ in range(2)]
def stream(i, x, y, z1, z0, k=1): o = ST[i]; h = max(.01, z1 - z0); o.location = (x, y, (z1 + z0) / 2); o.scale = (k, k, h)

PR = Press(); PK = Pack(); PK2 = Pack(); HL, HR_ = Hand(-1), Hand(1); G1, G2 = Glass(), Glass(); SP = Splash(46, JU, .15); SP2 = Splash(26, JU, .1, 5); BL = Bills(64)
RE = Person(3); cyl(.56, .2, (0, .03, 2.0), M("8A5A34"), RE.b); cyl(.78, .06, (0, -.05, 1.9), M("8A5A34"), RE.b); box((.3, .04, .2), (.3, -.5, 2.05), W_, RE.b, .01)
BOSS = Person(1); CU = Person(5); IV = [Person(i) for i in (0, 2, 4)]
floor(0, "FFF3DC"); floor(200, "E4F0FF"); floor(400, "FFF0C9"); floor(600, "DDE3F6"); floor(800, "FFF3DC"); floor(1000, "B9C2DE"); floor(1200, "D9F5EC")
# 負けた機械の看板
SG = empty((1000, -1.6, 0)); box((3.6, .2, 1.3), (0, 0, 1.0), W_, SG, .08); label("販売終了", .78, (0, -.13, 1.0), "E0262B", SG)
[box((.16, .16, .7), (q * 1.3, .05, .25), M("8A5A34"), SG) for q in (-1, 1)]
TB = box((5.6, 1.7, 1.0), (800, -.3, .5), M("E8A95B"), bevel=.1)
BULB = empty(); ball(.42, (0, 0, .5), M("FFE03A"), BULB); cyl(.2, .3, (0, 0, .02), M("8E99AB"), BULB); BF = Face(BULB, 0, -.4, .5, .7)

CUT = [s - .12 for s in S]; SQ0 = .3; LOSE = at(0, 1); IN = S[1] + .55; GO = at(1, 1, .05); YEN = at(2, 2, -.03); HND = at(3, 2); PRS = at(3, 3); BOOM = S[4] - .02; SAME = at(4, 1); STOP = at(5, 1); ASK = at(6, 1); BREAK = END - .34
SAME2 = SAME + .22
json.dump(dict(same2=SAME2, cut=CUT, sq=SQ0, lose=LOSE, drop=IN, go=GO, yen=YEN, hnd=HND, prs=PRS, boom=BOOM, same=SAME, stop=STOP, ask=ASK, brk=BREAK), open(f"{W}/events.json", "w"))

def squeeze(x, y, z, t, e, k=1.15, sad=False):
    """e: 0=にぎる前 1=全力"""
    j = .03 * math.sin(t * 50) * e; PK.put((x + j, y, z), t, k, e, 0, sad); d = k * (1.0 - .36 * e); HL.put((x - d - .55 * k * (1 - min(1, e * 4)), y - .05, z - .35 * k), k * 1.02); HR_.put((x + d + .55 * k * (1 - min(1, e * 4)), y - .05, z - .35 * k), k * 1.02)
def grip1(x, y, z, t, e, q):
    """片手で一気ににぎる"""
    j = .03 * math.sin(t * 50) * e; PK.put((x + j, y, z), t, 1.0, e * 1.15, 0, q > .1); HR_.put((x + .62 + 1.1 * (1 - ease(q, -.2, .25)), y - .1, z - .4), 1.32)
def vs(t, q, lose):
    """対決の画。q=にぎり始めてからの秒"""
    e = ease(q, 0, .16) * (.86 + .14 * math.sin(q * 11)); grip1(1.3, -.6, 3.05, t, e, q); d = q > .1
    fall = back(t, lose, .35) if t > lose else 0
    PR.put((-1.7, .2, 0), t, 1.0, sad=q > .25, rot=-.2 * fall, sq=punch(t, lose, .2), crown=q < .1, sweat=q > .25)
    G2.put((1.35, -.75, 0), t, cl(q * 1.1), 1.0)
    if d: stream(0, 1.35, -.75, 1.95, .2, 1.5); SP.put(t, t - q + .1, (1.35, -1.0, 2.1), 4.2, 7.5)
def update(t):
    for p in [PR, PK, PK2, HL, HR_, G1, G2, SP, SP2, BL, RE, BOSS, CU] + IV: p.off()
    for o in ST + [BULB]: o.location = HIDE
    if t < CUT[1]:
        vs(t, t - SQ0, LOSE); z = .8 * ease(t, SQ0 - .1, .25) + .5 * ease(t, LOSE, .3)
        return [dict(cam=((-.12, 0, 2.05 + shake(t, SQ0 + .05) + shake(t, LOSE)), (-.12, -14.2 + z, 3.8)), poly=FULL, bg=("burst",), anc=dict(pk=(1.35, -1, 3.1), pr=(-1.75, -1, 4.2)))]
    if t < CUT[2]:
        x = 200; e = ease(t, GO - .05, .22); u, d = split(e, 1000); g = ease(t, IN - .3, .35); run_ = t > GO
        PK2.put((x, -.05, 6.3 - 2.4 * g - 1.9 * ease(t, IN + .08, .25)), t, .68); PK2.o.scale.y = .5
        PR.put((x, 0, 0), t, 1.2, sq=punch(t, IN + .2, .1), jit=.03 if run_ else 0)
        r = [dict(cam=((x, 0, 2.7 - .1 * e), (x, -12.8 + 1.2 * e, 4.2)), poly=u, bg=("dots",), anc=dict(top=(x, 0, 4.8), pk=(x + .8, 0, 5.6 - 2.4 * g)))]
        if e > .02:
            a = cl((t - GO - .1) / 1.5); G1.put((x, -.95, .42), t, a, .88); stream(0, x, -.95, 1.5, .55, 1.3) if t > GO + .1 else None
            r.append(dict(cam=((x, 0, .45), (x, -8.4, 1.6)), poly=d, bg=("burst", "FFE9A8", "FFD15C"), anc=dict(gl=(x, -1, 1.4))))
        return r
    if t < CUT[3]:
        x = 400; n = ease(t, CUT[2], YEN - CUT[2]) * .45 + .55 * ease(t, YEN - .1, .3); PR.put((x, .3, .2 + 1.1 * n), t, 1.05, crown=True, sq=punch(t, YEN + .1, .12))
        for i, (b, r) in enumerate(BL.o):
            k = back(n, i / 64 * .8, .2) if n > i / 64 * .8 else 0; row = [0, 0, 0, 0, 1, 1, 1, 2][i % 8]; w = 2.9 - row * .35; a = i * 2.4
            tgt = Vector((x + w * (r[0] * 2 - 1), -1.15 - .6 * r[1] + row * .35, .15 + row * .32 + (i // 8) * .1)); b.location = tgt + Vector((0, 0, 7 * (1 - cl(k)))) if k > 0 else HIDE; b.rotation_euler = (0, 0, (r[2] - .5) * 1.2)
        for i, p in enumerate(IV): p.put((x + (-2.35, 2.35, -2.9)[i], (.2, .2, 1.6)[i], .1), t, i, arm=1 if t > YEN else None, k=.95) if i < 2 else None
        return [dict(cam=((x, 0, 2.15 + shake(t, YEN)), (x, -14.0 + .9 * ease(t, YEN, .2), 4.0)), poly=FULL, bg=("burst",) if t > YEN else ("dots", "FFF0B8", "FFD766"), anc=dict(pr=(x, -.5, 5.4)))]
    if t < CUT[4]:
        x = 600; e = .18 * ease(t, HND - .1, .2) + .3 * ease(t, PRS, CUT[4] - PRS); z = ease(t, PRS - .1, CUT[4] - PRS)
        up = ease(t, at(3, 1, -.1), .3); RE.put((x - .1, .6, 0), t, 3, arm=0, k=1.75, hands=[(-.62, -.5, .55), (.62, -.5, .55)])
        if t < HND - .1: PK.put((x, -1.0, -1.6 + 2.8 * up), t, .95); RE.put((x - .1, .6, 0), t, 3, k=1.75)
        else: squeeze(x, -1.0, 1.2, t, e, .95, True)
        PR.put((x + 2.3, 3.0, 0), t, .95, sad=True, sweat=True)
        return [dict(cam=((x, 0, 2.3 - .25 * z), (x, -13.4 + 3.4 * z, 3.7)), poly=FULL, bg=("gloom", "B7C3EE", "6A78BC"), anc=dict(re=(x - .1, -.3, 4.1), pk=(x, -1, 1.6)))]
    if t < CUT[5]:
        x = 800; 
        if t < SAME2:
            squeeze(x, -1.0, 2.9, t, 1, 1.35); G2.put((x, -1.1, 0), t, cl((t - BOOM) * 2), 1.15); stream(0, x, -1.1, 1.5, .2, 2); SP.put(t, BOOM, (x, -1.3, 2.4), 6.5, 9, rep=False)
            return [dict(cam=((x, 0, 2.2 + shake(t, BOOM, .2)), (x, -12.5, 3.6)), poly=FULL, bg=("burst", "FFB03A", "FFE03A"), anc=dict(pk=(x, -1, 3)))]
        f = ease(t, SAME2, .55); G1.put((x - 1.45, -.5, 1.0), t, .9 * f, 1.5); G2.put((x + 1.45, -.5, 1.0), t, .87 * f, 1.5)
        stream(0, x - 1.45, -.6, 7, 1.3, 1.6) if f < .98 else None; stream(1, x + 1.45, -.6, 7, 1.3, 1.6) if f < .98 else None
        SP2.put(t, SAME2 + .45, (x, -1, 2.6), 5, 7, rep=False)
        return [dict(cam=((x, 0, 2.0 + shake(t, SAME2 + .5)), (x, -13 + .8 * ease(t, SAME2 + .45, .2), 3.7)), poly=FULL, bg=("burst", "BFE9FF", "8FD3FA"), anc=dict(a=(x - 1.45, -1.2, 1.0), b=(x + 1.45, -1.2, 1.0), t=(x, -1, 3.2)))]
    if t < CUT[6]:
        x = 1000; s = back(t, STOP, .25) if t > STOP else 0; PR.put((x, .6, 0), t, 1.3, sad=True, rot=.05 * math.sin(t * 3), sweat=True); SG.location.z = 10 * (1 - min(1, s * 1.0)) + (0 if t < STOP else 0) if s < 1 else 0
        for i, (b, r) in enumerate(BL.o[:22]):
            u = (t - CUT[5]) * .55 + r[3] * .9 - .3
            b.location = (x + (r[0] * 2 - 1) * (1.2 + 2.5 * u) + .3 * math.sin(t * 4 + i), -.5 + r[1], 2 + 6.5 * u) if 0 < u < 1 else HIDE; b.rotation_euler = (t * 2 + i, t * 3 * r[2], i)
        return [dict(cam=((x, 0, 2.1 + shake(t, STOP + .1)), (x, -13.2 + .8 * ease(t, STOP, .2), 3.7)), poly=FULL, bg=("gloom",), anc=dict(pr=(x, -.5, 5.0)))]
    if t < BREAK:
        x = 1200; g = ease(t, ASK, .25); CU.put((x + 1.5, -.4, 0), t, 5, sad=t < ASK + .7, k=1.55, turn=-.25); BOSS.put((x - 1.45, -.4, 0), t, 1, k=1.55, turn=.25, arm=1 if t > ASK + .8 else None, hands=[(-.5, -.3, .8), (.5, -.25, 1.5)] if t < ASK + .8 else None)
        if t > ASK + .7: k = back(t, ASK + .7, .25); BULB.location = (x - 1.45, -.6, 4.0 + .08 * math.sin(t * 8)); BULB.scale = (max(.01, k) * 1.2,) * 3; BF.set(t)
        return [dict(cam=((x, 0, 2.0), (x, -13.6 + .8 * ease(t, CUT[6], 2), 3.6)), poly=FULL, bg=("burst", "A5F0E0", "5AD6C0"), anc=dict(cu=(x + 1.5, -.5, 3.3), bo=(x - 1.45, -.5, 3.3)))]
    vs(t - BREAK, t - END, 99); return [dict(cam=((-.12, 0, 2.05), (-.12, -14.2, 3.8)), poly=FULL, bg=("burst",), anc=dict(pk=(1.35, -1, 3.1)))]
run(update)
