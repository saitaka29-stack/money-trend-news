"""車より売れるソーセージ：レースで追い抜く → ドイツの工場 → 車の表彰台 → ソーセージがもっと高く → 部品だなに並ぶ → 1973年の食堂 → 外でも大ヒット → 足元から芽が出る → また冒頭へ"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../common"))
from comic_fun import *
class Saus:
    """手足のはえたソーセージ。ケチャップつき"""
    def __init__(s, c="D2572F"):
        s.o = empty(); b = s.b = empty((0, 0, 0), s.o); m = M(c); P_ = [(.32 - .42 * math.sin(math.pi * i / 16), 0, .75 + 1.75 * i / 16) for i in range(17)]; line(P_, .56, m, b); [ball(.56, p, m, b, seg=32) for p in (P_[0], P_[-1])]; [ball(.13, (P_[k][0], 0, P_[k][2] + q), M("9C3B1C"), b, seg=12) for k, q in ((0, -.58), (-1, .58))]
        s.f = Face(b, -.08, -.55, 1.72, 1.25); line([(-.32 + .075 * i, -.55 - .05 * math.sin(math.pi * i / 8), 2.42 + (.09 if i % 2 else -.05)) for i in range(9)], .07, M("FFC92E"), b)
        for z in (.72, 1.0): e = box((.62, .1, .09), (.02, -.52, z), M("8E3517"), b, .02); e.rotation_euler = (0, .35, 0)
        s.h = [ball(.17, (0, 0, 0), m, b, seg=16) for _ in (0, 1)]; s.ft = [ball(.2, (q * .3 + .1, -.08, .12), M("2A2438"), s.o, (1, 1.4, .75)) for q in (-1, 1)]
    def put(s, loc, t, k=1, arm=0, rot=0, sq=0, run=0, turn=0):
        s.o.location = loc; s.o.scale = (k * (1 + sq * .5), k * (1 + sq * .5), k * (1 - sq)); s.o.rotation_euler = (0, rot, turn); s.b.location.z = .1 + .05 * abs(math.sin(t * 7)); s.f.set(t)
        for i, (q, h, f) in enumerate(zip((-1, 1), s.h, s.ft)): u = math.sin(t * 20 + i * math.pi) * run; h.location = (.02 + q * (.78 + .1 * arm), -.15 - .3 * u, 1.35 + 1.1 * arm + .1 * arm * math.sin(t * 20 + q)); f.location = (q * .3 + .1, -.08 - .4 * u, .12 + .25 * max(0, u))
def car(c):
    v = Car(c); [bpy.data.objects.remove(o) for o in list(v.b.children) if o.location.z >= 2.3]; return v
def helmet(p): ball(.58, (0, .04, 1.66), M("FFD23F"), p.b, (1, 1, .85), 28); cyl(.68, .07, (0, -.04, 1.66), M("FFD23F"), p.b, .02); return p
def cook():
    p = Emo(3); cyl(.4, .4, (0, .05, 2.1), M("FFFFFF"), p.b, .05); ball(.5, (0, .05, 2.42), M("FFFFFF"), p.b, (1.1, 1.05, .6)); box((.72, .14, .8), (0, -.4, .55), M("FFFFFF"), p.b, .1); return p
def plate(parent=None):
    e = empty((0, 0, 0), parent); cyl(.62, .08, (0, 0, .04), M("FFFFFF"), e, .03); line([(-.36 + .06 * i, 0, .2 + .05 * math.sin(math.pi * i / 12)) for i in range(13)], .13, M("D2572F"), e); [ball(.13, (q * .36, 0, .2), M("D2572F"), e, seg=12) for q in (-1, 1)]; line([(-.24 + .06 * i, -.06, .33 + (.02 if i % 2 else 0)) for i in range(9)], .035, M("FFC92E"), e); return e
S1, S2 = Saus(), Saus(); V1 = car("3A86FF"); MINI = [plate() for _ in range(5)]; CK = cook(); WK = [helmet(Emo(i, "")) for i in (0, 2, 4)]; PP = [Emo(i) for i in (1, 8, 3, 10, 5)]; BOSS = Emo(3); box((.18, .12, .5), (0, -.44, .72), M("E0263C"), BOSS.b, .03)
floor(0, "7C8196"); DS = [box((.34, 1.6, .02), HIDE, M("FFFFFF"), bevel=0) for _ in range(6)]
# 工場
floor(200, "BFE0A6"); fa = empty((200, 3.0, 0)); box((8.4, 1.2, 4.0), (0, .4, 2.0), M("E9DCC9"), fa, .05); [prism([(-1.4, 0), (-1.4, 1.5), (1.4, 0)], 1.4, (-2.8 + 2.8 * i, .4, 4.0), M("C9573F"), fa, .03) for i in range(3)]; [cyl(.42, 3.6, (x, 1.4, 6.2), M("B5533C"), fa, .04) for x in (-2.0, -.8)]; [box((1.1, .3, .9), (x, -.2, 2.7), M("8FD0F5"), fa, .04) for x in (-3.0, -1.5, 1.5, 3.0)]; box((2.0, .3, 2.2), (0, -.2, 1.1), M("5B6480"), fa, .05); SM = [puff("FFFFFF") for _ in range(4)]
floor(400, "FFF0C9"); Q1 = box((2.5, 2.3, 1), (398.45, .3, .5), M("8FA3C4"), bevel=.02); Q2 = box((2.3, 2.3, 1), (401.55, .3, .5), M("FF4D4D"), bevel=.02)
# 部品だな
floor(600, "6B7390"); [box((8, 1.8, .22), (600, .5, z), M("B4BDD3"), bevel=.04) for z in (.9, 5.0)]; [box((.2, 1.8, 6.6), (600 + x, .5, 3.2), M("7F8AA8"), bevel=.04) for x in (-3.05, 3.05)]; box((8, .1, 6.6), (600, 1.5, 3.2), M("4B5270"), bevel=0)
tr = empty((598.1, 0, 1.9)); torus_ = bpy.ops.mesh.primitive_torus_add(major_radius=.62, minor_radius=.27, rotation=(math.pi / 2, 0, 0)); fin(bpy.context.object, M("23202B"), tr); cyl(.4, .3, (0, 0, 0), M("D7DEEC"), tr, .03, (math.pi / 2, 0, 0)); [cyl(.07, .36, (.22 * math.cos(a), 0, .22 * math.sin(a)), M("5B6480"), tr, 0, (math.pi / 2, 0, 0), 10) for a in (0, 1.26, 2.5, 3.77, 5.0)]
gr = empty((601.95, 0, 1.85)); cyl(.6, .34, (0, 0, 0), M("FFB400"), gr, .03, (math.pi / 2, 0, 0)); [box((.28, .34, .3), (.68 * math.cos(a), 0, .68 * math.sin(a)), M("FFB400"), gr, .03) for a in ()]
for i in range(8): a = i * math.pi / 4; e = box((.3, .33, .28), (.68 * math.cos(a), 0, .68 * math.sin(a)), M("FFB400"), gr, .03); e.rotation_euler = (0, -a, 0)
cyl(.22, .4, (0, 0, 0), M("4B5270"), gr, 0, (math.pi / 2, 0, 0)); [cyl(.36, .8, (600 + x, 0, 5.55), M(c), None, .05, (0, 0, .3), 6) for x, c in ((-2.0, "8FA3C4"), (0, "FF8A5B"), (2.0, "2EC4B6"))]
floor(800, "FFE3C2"); box((12, .3, 14), (800, 3, 6.9), M("F6C27A"), bevel=0); floor(1000, "D9F0E4"); box((7.4, 1.5, .22), (1000, -1.0, 1.0), M("C98B4E"), bevel=.05); [box((.25, 1.2, .95), (1000 + q * 2.6, -1.0, .48), M("9C5A2E"), bevel=.03) for q in (-1, 1)]
floor(1200, "FFE7C2"); wl = empty((1200, 2.6, 0)); box((12, .5, 14), (0, .3, 6.9), M("E9DCC9"), wl, .04); box((3.0, .6, 3.9), (0, .2, 1.95), M("2A2438"), wl, .05); [box((1.1, .7, .9), (x, .2, 5.4), M("8FD0F5"), wl, .04) for x in (-2.4, 0, 2.4)]
floor(1400, "B9743F"); ball(3.2, (1400 - 2.6, 9, -.8), M("8FCB6B"), None, (1.6, .5, 1), 28); ball(3.2, (1400 + 3.2, 9, -1.3), M("7CBB5C"), None, (1.6, .5, 1), 28)
TL = empty(); cyl(.2, .7, (0, 0, 0), M("5B6480"), TL, .02, (math.pi / 2, 0, 0)); cyl(.28, .6, (0, -.55, 0), M("FFB400"), TL, .02, (math.pi / 2, 0, 0)); cyl(.2, .05, (0, -.86, 0), M("BFE9FF"), TL, 0, (math.pi / 2, 0, 0))
SPR = empty(); line([(0, 0, -.2), (.03, 0, .2), (0, 0, .5)], .06, M("3FA34D"), SPR); [ball(.24, (q * .24, 0, .58), M("5CC86A"), SPR, (1.2, .5, .55), 16) for q in (-1, 1)]; MND = ball(.75, HIDE, M("7A4A28"), None, (1.2, .9, .4), 24)

OV = tm(0, 1.05, .45); N1 = tm(2, 2.0, 1.3); N2 = tm(3, 1.0, 1.0); TAG = tm(4, 2.0, .45); Y73 = tm(5, 1.0, .5); EAT = tm(5, 2.0, 1.0); HIT = tm(6, 1.0, .55); SEED = tm(6, 2.0, 1.0); PO = tm(6, 3.0, 2.15); DROP = END - .3
events(ov=OV, n1=N1, n2=N2, tag=TAG, y73=Y73, eat=EAT, hit=HIT, seed=SEED, pop=PO, drop=DROP)
def hook(t):
    e = ease(t, OV - .35, .45) if t < DROP else 1; q = 1 if t >= DROP else 0
    for i, d in enumerate(DS): d.location = (.05, 4 - ((t * 9 + i * 2.2) % 13.2), .02)
    on = OV <= t < CUT[1]; V1.put((-1.45, .2 + 1.2 * e, .05 * abs(math.sin(t * 25))), t, .93, sad=e > .5 or q); S1.put((1.4 - .1 * e, -.3 - 1.3 * e, .32 * abs(math.sin(t * 10))), t, 1.4 + .04 * e, run=1, arm=e, rot=.06 * math.sin(t * 10))
    return [shot(0, 13.2 - .7 * e, 2.75 + (shake(t, OV, .12) if on else 0), 3.8, bg=("burst",) if on else ("speed", "FFD36B", "FFFFFF", "FFB02E"), car=(-1.45, .3, 2.7), sa=(1.45, -1.5, 4.7))]
def update(t):
    hideall(S1, S2, V1, *MINI, CK, *WK, *PP, BOSS, *DS, *SM, TL, SPR, MND)
    if t < CUT[1] or t >= DROP: return hook(t)
    if t < CUT[2]:
        for i, p in enumerate(SM): u = (t * .5 + i / 4) % 1; p.location = (200 + (-2.0, -.8)[i % 2] + .5 * u, 4.4, 8.0 + 2.2 * u); p.scale = (.5 + 1.0 * u,) * 3
        V1.put((198.5, -.2, .25 * abs(math.sin(t * 6))), t, .85, turn=.2); S1.put((201.6, -1.0, .35 * abs(math.sin(t * 7 + 1))), t, 1.2, arm=.5 + .5 * math.sin(t * 7), turn=-.1)
        return [shot(200, 14.6 - 1.2 * ease(t, CUT[1], 2), 3.5, 3.9, bg=("dots",), sa=(201.6, -1, 4.2))]
    if t < CUT[4]:
        g = ease(t, N1, .7); h = back(t, N2, .55) if t > N2 else 0; h1 = .35 + 2.15 * g; h2 = .35 + (h1 / 520 * 850 - .35) * h if t > N2 else .35         # 高さの比は 520 : 850
        for o, z in ((Q1, h1), (Q2, h2)): o.scale.z = z; o.location.z = z / 2
        V1.put((398.45, .2, h1), t, .72, sad=h > .5); up = t > N2 + .5; S1.put((401.55, .1, h2 + (.35 * abs(math.sin((t - N2) * 9)) if up else 0)), t, 1.05, arm=1 if h > .3 else 0, sq=bounce(t, N2 + .5, .12))
        return [shot(400, 14.6 - .4 * g + .3 * h, 3.0 + .55 * h + shake(t, N2 + .1, .1), 3.8, bg=("dots", "BFE0FF", "7FBCF5") if t < N1 else ("burst", "A5DCFF", "7CC6F7") if t < N2 else ("burst",), a=(398.45, -.8, h1 + 2.1), b=(401.55, -.5, h2 + 3.6), qa=(398.45, -1.0, .75), qb=(401.55, -1.0, .75))]
    if t < CUT[5]:
        z = 6 * (1 - ease(t, CUT[4] + .02, .3)); tr.rotation_euler = (0, t * 2, 0); gr.rotation_euler = (0, -t * 2, 0); S1.put((600, -.2, 1.02 + z), t, 1.08, arm=1 if t > TAG else 0, sq=bounce(t, CUT[4] + .32, .15), rot=.05 * math.sin(t * 8))
        return [shot(600, 13.2 - .9 * ease(t, TAG, .25), 3.0 + shake(t, TAG, .12), 3.6, bg=("dots",), sa=(600, -.5, 4.3), tg=(600, -.6, .95))]
    if t < CUT[6]:
        e = ease(t, EAT - .08, .22); u, d = split(e, 960); CK.go((800, -.2, 0), t, "", k=1.6, hands=[(-.95, -.5, 1.0), (.95, -.5, 1.0)]); 
        for q, p in zip((-1, 1), MINI): p.location = (800 + q * 1.52, -1.0, 1.75 + .05 * math.sin(t * 8)); p.scale = (1.35,) * 3
        r = [shot(800, 12.6, 2.2 + .35 * e, 3.3, u, ("dots",), ck=(800, -.3, 4.6))]
        if e > .02:
            for i, p in enumerate(WK): x = 998.1 + 1.9 * i; p.go((x, .1, .12 * abs(math.sin(t * 10 + i))), t, "laugh" if (t * 2 + i * .4) % 1 > .5 else "", k=1.05, hands=[(-.45, -.62, 1.0), (.45, -.62, 1.0)]); MINI[2 + i].location = (x, -1.0, 1.12); MINI[2 + i].scale = (1.15,) * 3
            r.append(shot(1000, 12.0, .75, 3.2, d, ("burst", "C5F3DC", "93E3BC"), wk=(1000, 0, 2.6)))
        return r
    if t < SEED - .1:
        g = ease(t, HIT - .3, .35); up = t > HIT; S1.put((1200, 1.6 - 2.6 * g, .15 + 1.4 * math.sin(math.pi * g) + (.4 * abs(math.sin((t - HIT) * 9)) if up else 0)), t, 1.1 + .25 * g, arm=1 if g > .3 else .3, sq=bounce(t, HIT + .05, .14))
        for i, p in enumerate(PP[:4]): p.go((1200 + (-2.35, 2.35, -1.55, 1.6)[i], (-1.2, -1.2, -2.7, -2.7)[i], .35 * abs(math.sin(t * 9 + i)) if up else 0), t, "", k=.92, arm=1 if up else 0, turn=math.pi if i > 1 else (.4, -.4)[i])
        return [shot(1200, 13.4 - .7 * g, 2.7 + shake(t, HIT, .1), 3.8, bg=("dots",) if not up else ("burst",), sa=(1200, -1, 4.6))]
    up = t > PO; k = back(t, PO, .3) if up else 0; MND.location = (1401.2, -1.7, .0); far = ease(t, SEED, .2)
    BOSS.go((1398.8, -.4, .3 * abs(math.sin((t - PO) * 10)) if up else 0), t, "", k=1.35, turn=.5 * math.sin(t * 3) if not up else .35, hands=[(-.3, -.72, 1.4), (.3, -.72, 1.4)] if not up else [(-.75, -.2, 1.85), (.75, -.2, 1.85)])
    if not up: a = .5 * math.sin(t * 3); TL.location = (1398.8 + 1.0 * math.sin(a), -.4 - 1.0 * math.cos(a), 2.0 + .07 * abs(math.sin(t * 7))); TL.rotation_euler = (0, 0, a); SPR.location = (1401.2, -1.75, .3); SPR.scale = (1.2 + .25 * math.sin(t * 12),) * 3
    else: S1.put((1401.05, -1.6, .15 + .3 * abs(math.sin((t - PO) * 8))), t, 1.2 * max(.05, k), arm=1, rot=.05 * math.sin(t * 9))
    return [shot(1400, 13.4 - .8 * ease(t, PO, .25), 2.5 + shake(t, PO, .14), 3.6, bg=("dots",) if not up else ("burst",), boss=(1398.9, -.5, 3.4), sp=(1401.2, -1.7, 1.4))]
run(update)
