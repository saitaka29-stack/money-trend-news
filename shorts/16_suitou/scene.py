"""燃えた車と水筒：炎の車と氷 → 実話 → 再生数の爆発 → 社長がスマホから登場 → 水筒と新しい車 → 丈夫さが世界へ → すばやい返事 → また炎へ"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../common"))
from comic_more import *
class Cup:
    def __init__(s, c="2EC4B6", d="1D9A8E"):
        s.o = empty(); b = s.b = empty((0, 0, 0), s.o); m = M(c); cone(.55, .86, 2.1, (0, 0, 1.15), m, b); cyl(.92, .2, (0, 0, 2.28), M("F4F7FA"), b, .05); cyl(.75, .1, (0, 0, 2.42), M("D5DEE8"), b, .03)
        s.st = cyl(.09, 1.3, (.25, .1, 2.95), M("FF7BAC"), b, 0, (0, .15, 0)); line([(.72, 0, 1.95), (1.25, 0, 1.95), (1.4, 0, 1.75), (1.35, 0, 1.1), (1.2, 0, .9), (.62, 0, .9)], .13, M(d), b)
        s.f = Face(b, 0, -.72, 1.4, 1.5, cheeks=False); [ball(.12, (q * .5, -.53, 1.18), PINK, b, (1, .5, .7)) for q in (-1, 1)]; s.h = [ball(.2, (q * .95, -.1, .9), m, b) for q in (-1, 1)]; s.ft = [ball(.2, (q * .32, -.08, .1), M("2A2438"), s.o, (1, 1.4, .7)) for q in (-1, 1)]
    def put(s, loc, t, k=1, rot=0, sq=0, arm=0, sad=False, turn=0, hands=None):
        s.o.location = loc; s.o.scale = (k * (1 + sq * .5), k * (1 + sq * .5), k * (1 - sq)); s.o.rotation_euler = (0, rot, turn); s.f.set(t, sad); s.b.location.z = .06
        for i, (q, h) in enumerate(zip((-1, 1), s.h)): h.location = hands[i] if hands else (q * (.95 + .25 * arm), -.15, .9 + arm * (1.0 + .1 * math.sin(t * 20 + q)))
def president(i=0):
    p = Person(i); box((.2, .12, .5), (0, -.44, .72), M("FF3B3B"), p.b, .03); box((.7, .1, .2), (0, -.42, 1.02), M("FFFFFF"), p.b, .03); return p
CUP, CUP2, CP3 = Cup(), Cup(), [Cup(c, d) for c, d in (("FF7BAC", "D9558A"), ("FFB400", "D99100"), ("8FA8FF", "6A83DB"), ("2EC4B6", "1D9A8E"), ("B08CFF", "8A62E0"), ("FF7A5A", "D9583A"))]
BC, NC = Car(burnt=True), Car("FF4D5E"); OWN, OWN2 = Person(5), Person(5); PRS, PRS2 = president(1), president(1); FL = [Flame() for _ in range(7)]; SM = [puff() for _ in range(6)]
ICE = [box((.42, .42, .42), HIDE, M(("CDEFFF", "A9DEFF", "E6F8FF")[i % 3]), bevel=.07) for i in range(9)]; PH = Phone(); PH2 = Phone("FFE9B8"); GL = empty(); ball(1.9, (0, 0, 0), M("4FB4EE"), GL, seg=48)
for a, b, r, sx, sz in ((.3, .4, .75, 1.2, .8), (-.8, -.2, .6, .8, 1.3), (1.7, .1, .8, 1.3, 1), (2.9, .5, .7, 1.1, .7), (3.9, -.5, .65, 1, .9), (4.9, .5, .6, 1.2, .8), (.6, -.7, .5, 1, .8)):
    ball(r, Vector((math.cos(a) * math.cos(b), math.sin(a) * math.cos(b), math.sin(b))) * 1.42, M("5CC86A"), GL, (sx, 1, sz), 20)
def heart(c):
    e = empty(); [ball(.2, (q * .13, 0, .1), M(c), e, seg=14) for q in (-1, 1)]; prism([(-.31, .04), (0, -.36), (.31, .04)], .26, (0, 0, 0), M(c), e, .02); return e
HT = [heart(("FF5A7A", "FF8FB0", "FFD23F")[i % 3]) for i in range(16)]; HM = empty(); cyl(.1, 2.4, (0, 0, -.8), M("9C5A2E"), HM); cyl(.42, 1.3, (0, 0, .5), M("8C94A6"), HM, .06, (0, math.pi / 2, 0))
PLAY = empty(); cyl(.75, .2, (0, 0, 0), M("FF3B3B"), PLAY, .05, (math.pi / 2, 0, 0)); prism([(-.25, .38), (.42, 0), (-.25, -.38)], .3, (0, 0, 0), M("FFFFFF"), PLAY, .03)
XS = (0, 200, 400, 600, 800, 1000, 1200, 1400, 1600); [floor(x, c) for x, c in zip((0, 200, 400, 600, 800, 1000, 1400, 1600), ("5A3A3A", "CFEFFF", "FFE9C9", "FFF3DC", "FFF3DC", "E4F0FF", "FFE7C2", "FFF0C9"))]
ICEIN = tm(0, 2.0, 1.0); DING = tm(0, 3.0, 1.55); REAL = tm(1, 1.0, .9); CNT0, CNT1 = tm(2, .5, .6), tm(2, 1.55, 1.6); POPO = tm(3, 1.0, .35); B4 = tm(4, 1.0, 1.0); GIFT = tm(4, 2.0, 1.45); B5 = tm(5, 1.0, 1.0); HIT = tm(5, 1.5, 1.4); H6 = tm(6, 1.0, .5); DROP = END - .3
events(icein=ICEIN, ding=DING, real=REAL, c0=CNT0, c1=CNT1, popo=POPO, b4=B4, gift=GIFT, b5=B5, hit=HIT, h6=H6, drop=DROP)
def burn(t, x=0, fire=1):
    BC.put((x - .1, 1.2, 0), t, 1.15 if fire else 1.35, (.42 if fire else 0) + .012 * math.sin(t * 40), sad=True)
    P_ = ((-1.75, .3, 1.0), (-.8, -1.0, 1.5), (.5, .6, 2.5), (-.6, 1.8, 2.6), (1.5, 1.2, 1.5), (1.9, .6, .3), (-2.2, 1.6, .2))
    if fire: [f.put((x + p[0], p[1], p[2]), t, 1.05 + .3 * (i % 3), i) for i, (f, p) in enumerate(zip(FL, P_))]
    for i, s in enumerate(SM): v = (t * .55 + i / 6) % 1; s.location = (x - .3 + 1.1 * math.sin(i * 2.4) + .5 * v, 2, 3.1 + 4 * v); s.scale = (.6 + 1.3 * v,) * 3
def first(t):
    burn(t); CUP.put((1.0, -2.6, 0), t, 1.0, .06 * math.sin(t * 8), .05 * abs(math.sin(t * 8)), 1)
    return [shot(0, 13.0 - .7 * ease(t, 0, 2) if t < 5 else 13.0, 2.1, 3.4, bg=("burst", "FFB23A", "FF7A2A"), cup=(1.0, -2.6, 2.7), car=(-.6, -1, 2.6))]
def update(t):
    for p in (OWN, OWN2, PRS, PRS2, CUP, CUP2, BC, NC, PH, PH2, *CP3): p.o.location = HIDE
    for f in FL: f.o.location = HIDE
    for o in SM + ICE + HT + [GL, HM, PLAY]: o.location = HIDE
    if t < ICEIN or t >= DROP: return first(t)
    if t < CUT[1]:
        g = t > DING; q = t - DING; CUP.put((200, -.4, 0), t, 1.75, .10 * math.sin(t * 24) * (1 if q < .5 else .25), bounce(t, ICEIN, .12), 1 if g else 0)
        if g:
            for i, o in enumerate(ICE): a = -.1 + i * .42; v = 1.5 + .35 * (i % 3); r = min(q * 5, 1) * v; o.location = (200 + math.cos(a) * r * 1.35, -1.0 - .3 * (i % 2), 4.7 + math.sin(a) * r * .75 + .12 * math.sin(t * 6 + i)); o.rotation_euler = (t * 2 + i, i, t * 1.5)
        return [shot(200, 13.0 - .8 * ease(t, ICEIN, .4), 2.6, 3.4, bg=("burst", "A9E6FF", "63C5F5"), cup=(200, -.8, 4.4))]
    if t < CUT[2]:
        burn(t, 400, 0); OWN.put((401.7, -2.3, .3 * abs(math.sin(t * 8)) if t > REAL else 0), t, 5, k=1.0, hands=[(-.6, -.35, 1.1), (.6, -.3, 1.9 + .08 * math.sin(t * 20))]); CUP.put((398.4, -2.7, 0), t, .72, .06 * math.sin(t * 9), arm=1)
        return [shot(400, 13.2 - .6 * ease(t, CUT[1], 2), 2.1, 3.5, bg=("dots", "BFE9FF", "7CC6F7"), own=(401.7, -2.3, 2.6), cup=(398.1, -2.7, 2.2))]
    if t < CUT[3]:
        g = ease(t, CNT0 - .1, max(.3, CNT1 - CNT0)); PH.put((600, 0, .25 + .06 * math.sin(t * 30) * g), 1.02, .03 * math.sin(t * 24) * g); CUP.put((600, -.5, 1.05), t, .95, .08 * math.sin(t * 9), arm=1); PLAY.location = (600, -.35, 4.55); PLAY.scale = (.7 + .08 * math.sin(t * 16),) * 3
        for i, o in enumerate(HT):
            v = (t * (.5 + .5 * g) + i * .137) % 1; s = (-1) ** i; o.location = (600 + s * (1.75 + .9 * (i % 4) / 3), -.8, -.2 + 6.8 * v) if t > CNT0 - .1 else HIDE; o.scale = (1.2 * min(1, v * 6),) * 3; o.rotation_euler = (0, .3 * math.sin(t * 5 + i), 0)
        return [shot(600, 13.4 - .8 * g, 2.6, 3.4, bg=("burst",) if t > CNT1 else ("speed", "FFD98A", "FFFFFF", "FFB84D"), ph=(600, 0, 5.6))]
    if t < CUT[4]:
        if t < POPO:
            OWN.put((800, -.6, 0), t, 5, k=1.5, hands=[(-.45, -.75, .95), (.45, -.75, .95)]); PH2.put((800, -1.95, .75), .3, 0, math.pi)
            return [shot(800, 11.6, 1.9, 3.2, bg=("dots", "FFE3A6", "FFC861"), own=(800, -.6, 3.7))]
        g = back(t, POPO, .3); PH.put((800, .6, .1), 1.22, .02 * math.sin(t * 20)); PRS.put((800, .3 - 1.7 * g, 1.5 - .4 * g), t, 1, k=.7 + .95 * g, arm=1)
        return [shot(800, 13.2 - .5 * ease(t, POPO, 1.5), 2.6, 3.4, bg=("burst", "A5F0E0", "5AD6C0"), prs=(800, -1.4, 5.0))]
    if t < CUT[5]:
        e = ease(t, B4 - .05, .22); u, d = split(e, 980); PRS.put((999.1, 0, 0), t, 1, k=1.25, hands=[(-.6, -.2, .85), (.95, -.55, 1.1)]); CUP.put((1001.15, -.6, .75 + .1 * math.sin(t * 6)), t, .8, .08 * math.sin(t * 7), arm=1)
        r = [shot(1000, 12.6, 1.9 + .55 * e, 3.2, u, ("dots", "FFE3A6", "FFC861"), prs=(999.1, 0, 3.0), cup=(1001.1, -.6, 3.2))]
        if e > .02:
            z = 7 * (1 - ease(t, GIFT - .22, .22)); NC.put((1400.2, .6, z), t, 1.1, .45, bounce(t, GIFT, .16)); OWN2.put((1398.2, -1.9, .4 * abs(math.sin((t - GIFT) * 9)) if t > GIFT else 0), t, 5, k=.95, arm=1 if t > GIFT else 0)
            r.append(shot(1400, 12.6, .95 + shake(t, GIFT, .12), 3.2, d, ("burst",) if t > GIFT else ("speed",), car=(1400.4, -1, 3.0), own=(1398.2, -1.9, 2.5)))
        return r
    if t < CUT[6]:
        e = ease(t, B5 - .05, .22); u, d = split(e, 980); GL.location = (1200, 0, 0); GL.rotation_euler = (.2, 0, t * 1.4); GL.scale = (1 - .1 * e,) * 3
        for i, c in enumerate(CP3): a = t * 1.5 + i * math.pi / 3; c.put((1200 + 2.55 * math.cos(a), 1.6 * math.sin(a) - .2, .35 * math.sin(a * 2) - .65 - .4 * math.sin(a)), t, .52, .12 * math.sin(t * 8 + i), arm=1)
        r = [shot(1200, 13.2, .1 + .0 * e, 2.4, u, ("burst", "FFC6DA", "FF9BBE"), g=(1200, 0, 2.3))]
        if e > .02:
            q = max(0, t - HIT); sw = 1 - abs(math.cos(q * 5.1)) if t > HIT else 1; near = max(0, 1 - (q % .616) * 9) if t > HIT else 0; a = -1.12 + .9 * sw
            CUP2.put((1599.6, -.2, 0), t, .8, 0, .14 * near, 1); HM.location = (1602.5 + 2.0 * math.sin(a), -.5, 1.25 + 2.0 * math.cos(a)); HM.rotation_euler = (0, a, 0)
            r.append(shot(1600, 12.0, .95, 3.0, d, ("burst", "A9E6FF", "63C5F5"), cup=(1599.6, -.4, 2.5)))
        return r
    g = ease(t, H6 - .05, .3)
    if t < H6:
        PRS.put((599.3 + .4 * math.sin(t * 3), -.4, .28 * abs(math.sin(t * 14))), t, 1, k=1.4, rot=.2, hands=[(-.7, .1, .8 + .3 * math.sin(t * 18)), (.95, -.5, 1.3)]); PH2.put((600.95 + .4 * math.sin(t * 3), -1.1, 1.75 + .28 * abs(math.sin(t * 14))), .3, .15)
        return [shot(600, 12.2, 2.0, 3.0, bg=("speed", "FFE98A", "FFFFFF", "FFC93A"), prs=(599.6, -.4, 3.6))]
    PRS.put((798.7, -.6, .25 * abs(math.sin(t * 8))), t, 1, k=1.2, arm=1); OWN.put((801.35, -.6, .25 * abs(math.sin(t * 8 + 1.2))), t, 5, k=1.2, arm=1); CUP.put((800.05, -2.2, 0), t, .82, .1 * math.sin(t * 9), arm=1); NC.put((800, 2.6, 0), t, 1.1)
    for i, o in enumerate(HT[:12]): v = (t * .5 + i / 12) % 1; o.location = (800 + 3.0 * math.sin(i * 2.1), 1.0, 1.5 + 5.5 * v); o.scale = (1.1 * min(1, v * 6),) * 3
    return [shot(800, 13.4 - .5 * g, 2.3, 3.6, bg=("burst",), cup=(800, -2.2, 2.6))]
run(update)
