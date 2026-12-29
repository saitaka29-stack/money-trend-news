"""落ちないりんご：10個のうち9個が落ちる → 台風の前 → 壊滅 → ひらめき → ハチマキのりんご → 神社で完売 → 意味を届けた → また木へ"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../common"))
from comic import *
from comic_cast import *
P = json.load(open(f"{W}/phrases.json")); JA = len(P[0]) > 1
at = lambda i, j, k=0: S[i] + P[i][j][0] + k
RED, RED2, GRN, GRN2, BRK, WHT = M("F23A3A"), M("D92B4B"), M("3FAE4B"), M("2E8F4A"), M("8A5A3A"), M("FFFFFF")

# ---------- 部品 ----------
def floor(x, c, w=18): box((w, 16, .3), (x, -2, -.15), M(c), bevel=0)
def lathe(prof, m, parent, n=28):
    vs = [(r * math.cos(2 * math.pi * i / n), r * math.sin(2 * math.pi * i / n), z) for r, z in prof for i in range(n)]
    fs = [(j * n + i, j * n + (i + 1) % n, (j + 1) * n + (i + 1) % n, (j + 1) * n + i) for j in range(len(prof) - 1) for i in range(n)]
    me = bpy.data.meshes.new("l"); me.from_pydata(vs, [], fs); me.update(); o = bpy.data.objects.new("l", me); sc.collection.objects.link(o); return fin(o, m, parent)
PROF = [(.02, -.40), (.22, -.47), (.40, -.40), (.53, -.16), (.57, .08), (.50, .32), (.32, .45), (.16, .43), (.02, .32)]
class Apple:
    """原点=中心、半径およそ0.57。band=合格ハチマキ、hands=手"""
    def __init__(s, face=True, band=False, hands=False, m=RED):
        s.o = empty(HIDE); lathe(PROF, m, s.o); cyl(.045, .36, (0, 0, .5), BRK, s.o, v=10); l = ball(.2, (.2, 0, .6), GRN, s.o, (1.1, .5, .35), 14); l.rotation_euler = (0, -.5, 0)
        s.f = Face(s.o, 0, -.57, .02, 1.05) if face else None; s.h = []; s.bd = []
        if band:
            b = lathe([(.565, .15), (.53, .28), (.43, .43)], WHT, s.o); b.scale = (1.03, 1.03, 1); s.bd.append(b)
            for q in (-.35, .35): k = box((.12, .05, .5), (.55 + q * .3, .22, .12), WHT, s.o, .02); k.rotation_euler = (0, -.5 + q, 0); s.bd.append(k)
            s.bd.append(text("合格", .29, (0, -.60, .285), M("E8202E"), s.o, (math.pi / 2 - .25, 0, 0)))
        if hands: s.h = [ball(.13, HIDE, M("FF8A7A"), s.o) for _ in (0, 1)]
    def put(s, loc, t, k=1, rot=0, sad=False, sq=0, hands=None, ph=0, turn=0):
        s.o.location = loc; s.o.scale = (k * (1 + sq * .5), k * (1 + sq * .5), k * (1 - sq)); s.o.rotation_euler = (0, rot, turn)
        if s.f: s.f.set(t, sad, ph)
        for h, p in zip(s.h, hands or ((-.62, -.2, -.05), (.62, -.2, -.05))): h.location = p
    def off(s): s.o.location = HIDE
def tree(x, y, k=1, fruit=0, lean=0):
    e = empty((x, y, 0)); e.scale = (k,) * 3; e.rotation_euler = (0, lean, 0); cyl(.32, 2.6, (0, 0, 1.2), BRK, e)
    for a, b, c, r in ((0, 0, 3.4, 1.45), (-1.1, .1, 2.8, 1.05), (1.1, .1, 2.8, 1.05), (0, .2, 4.3, 1.0)): ball(r, (a, b, c), GRN, e, seg=20)
    rr = random.Random(int(x * 7))
    for i in range(fruit): q = rr.uniform(-1, 1); z = rr.uniform(2.3, 4.3); ball(.24, (q * 1.35, -1.32 + .35 * abs(q), z), RED, e, seg=14)
    return e
class Farmer(Person):
    def __init__(s):
        super().__init__(3); Y = M("F4D06F"); c = lathe([(.98, 1.80), (.62, 1.93), (.52, 2.2), (.02, 2.3)], Y, s.b); lathe([(.555, 1.93), (.545, 2.06)], M("C0392B"), s.b)
        cyl(.42, .16, (0, 0, 1.02), WHT, s.b); c.visible_shadow = False
class Typhoon:
    """渦を巻く台風"""
    def __init__(s):
        s.o = empty(HIDE); s.r = empty((0, .35, 0), s.o); ball(1.15, (0, 0, 0), M("6E7BB8"), s.o, (1, .5, 1), 32)
        for j in range(3):
            for i in range(9): q = 2 * math.pi * j / 3 + i * .27; r = 1.05 + i * .17; ball(.5 - i * .045, (r * math.cos(q), 0, r * math.sin(q)), M("8E9BD6" if i % 2 else "6E7BB8"), s.r, (1, .6, 1), 14)
        s.f = Face(s.o, 0, -.6, .05, 2.2); s.bw = [box((.62, .1, .13), (q * .48, -.66, .5), EYE, s.o, .02) for q in (-1, 1)]
        for q, b in zip((-1, 1), s.bw): b.rotation_euler = (0, -q * .45, 0)
    def put(s, loc, t, k=1): s.o.location = loc; s.o.scale = (k,) * 3; s.r.rotation_euler = (0, -t * 5, 0); s.f.set(t)
    def off(s): s.o.location = HIDE

AP = [Apple() for _ in range(9)]; HE = Apple(band=True, hands=True); FM = Farmer(); TY = Typhoon(); ST = [Person(i) for i in (1, 4, 2, 0)]
PL = Apple(m=RED2)                                                         # ふつうのりんご
BD = [Apple(face=i < 4, band=True) for i in range(8)]                      # 売り場のりんご
# 0 大きな木（冒頭・最後）
floor(0, "7DB36A"); cyl(.75, 9, (0, 3.4, 3), BRK)
for x, z, r in ((0, 8.3, 2.7), (-2.7, 7.4, 2.2), (2.7, 7.4, 2.2), (-1.4, 6.6, 1.5), (1.5, 6.6, 1.5)): ball(r, (x, 2.9, z), GRN, seg=28)
line([(-3.7, .3, 6.3), (-1.6, .2, 5.95), (0, .1, 6.0), (1.8, .2, 5.9), (3.7, .3, 6.35)], .17, BRK)
line([(-3.2, .5, 4.75), (0, 1.8, 4.6), (3.2, .5, 4.75)], .11, BRK)
HM_ = [(-2.35, -.2, 5.25), (-1.3, -.35, 5.0), (1.3, -.35, 4.95), (2.35, -.2, 5.25), (-2.3, 0, 3.85), (-1.2, -.1, 3.6), (1.2, -.1, 3.6), (2.3, 0, 3.85), (0, 0, 3.15)]; HERO = (0, -.75, 4.75)
# 1 台風の前
A1 = 200; floor(A1, "9BD27A"); [tree(A1 + x, y, k, 9) for x, y, k in ((-2.0, 2.2, 1.0), (1.9, 2.4, 1.05), (-4.2, 5, .9), (4.3, 5, .9))]
BK = empty((A1 + 1.25, -.6, 0)); cyl(.72, .7, (0, 0, .35), M("E0A458"), BK); [ball(.27, (.36 * math.cos(q), .36 * math.sin(q), .78), RED, BK, seg=14) for q in (0, 1.3, 2.5, 3.8, 5)]; ball(.27, (0, 0, .95), RED, BK, seg=14)
# 2 壊滅
A2 = 400; floor(A2, "8C8A6E"); tree(A2 - 1.9, 2.4, 1.0, 0, -.55); tree(A2 + 2.1, 2.6, .95, 0, .75)
rr = random.Random(8); [ball(.25, (A2 + rr.uniform(-3.4, 3.4), rr.uniform(-2.6, 2.4), .24), RED2, seg=14) for _ in range(34)]
A2b = 500; floor(A2b, "77759A")
# 3 ひらめき
A3 = 600; floor(A3, "7DB36A"); line([(A3 - 3.5, .4, 5.3), (A3 + .3, .1, 5.1), (A3 + 3.5, .5, 5.5)], .17, BRK); [ball(.42, (A3 + x, .5, z), GRN, None, (1.3, .5, .6), 14) for x, z in ((-2.6, 5.6), (-1.4, 5.35), (2.3, 5.6), (3.1, 5.2))]
BL = empty(HIDE); ball(.42, (0, 0, .2), M("FFE94A"), BL); cyl(.2, .26, (0, 0, -.28), M("9AA3B5"), BL)
# 4 学生の机
A4 = 800; floor(A4, "D8C6F2"); box((3.6, 1.5, .16), (A4, -.75, .95), M("C98B4E")); [box((.16, .16, .9), (A4 + q * 1.6, -.9, .45), M("9A6535")) for q in (-1, 1)]
[box((.9, .62, .15), (A4 + 1.15, -.7, 1.1 + .16 * i), M(c), None, .03) for i, c in enumerate(("3A86FF", "FFB400", "2EC4B6"))]; TP = empty((A4 - .35, -1.05, 1.06)); box((1.0, .66, .04), (0, 0, 0), WHT, TP, 0)
# 5 神社
A5 = 1000; floor(A5, "E9E2CF"); V_ = M("E8432E")
for q in (-1, 1): cyl(.2, 5.3, (A5 + q * 2.2, 1.8, 2.6), V_)
box((5.7, .34, .34), (A5, 1.8, 4.35), V_); box((6.5, .5, .32), (A5, 1.8, 5.2), V_); box((6.9, .62, .2), (A5, 1.8, 5.46), M("2A2438"))
box((4.4, 1.2, 1.0), (A5, -.5, .5), WHT); box((4.6, 1.35, .14), (A5, -.5, 1.05), M("E8432E"));
SO = empty(HIDE); box((2.7, .12, .95), (0, 0, 0), M("FFE03A"), SO, .05); text("完売" if JA else "SOLD OUT", .72 if JA else .5, (0, -.08, 0), M("E8202E"), SO)
# 6 味と意味
A6 = 1200; floor(A6, "FFF0C9"); C1 = cyl(.85, 1, (A6 - 1.45, 0, .5), M("AEB9CC")); C2 = cyl(.95, 1, (A6 + 1.3, 0, .5), M("FFB400"))

# ---------- 時間割 ----------
CUT = [s - .12 for s in S]
DROP = at(0, 1, .25) if JA else S[0] + D[0] * .33
B1 = at(1, 1, .9) if JA else S[1] + D[1] * .55                             # 台風が顔を出す
B2 = at(2, 1, -.06)
IDEA = S[3] + D[3] * .62
MID = at(4, 2, -.08) if JA else at(4, 1, -.08)                             # 5文目の場面替え
OUT = at(5, 1, .1) if JA else S[5] + D[5] * .72
MEAN = at(6, 1, .02); BREAK = END - .36
json.dump(dict(cut=CUT, drop=DROP, b1=B1, b2=B2, idea=IDEA, mid=MID, out=OUT, mean=MEAN, brk=BREAK), open(f"{W}/events.json", "w"))
ORD = [4, 7, 0, 3, 8, 5, 2, 6, 1]
def orchard(t, dr):
    """dr=落ち始めからの秒。負なら全部ついている"""
    for n, i in enumerate(ORD):
        a, h = AP[i], HM_[i]; u = dr - n * .075; w = .22 * math.sin(t * 13 + i)
        if u < 0: a.put((h[0] + w * .4, h[1], h[2]), t, .95, w, True, ph=i); continue
        z = h[2] - 11 * u * u; g = .5
        if z > g: a.put((h[0] + u * .5, h[1] - u * 1.6, z), t, .95, w + u * 5, True, ph=i)
        else:
            tl = math.sqrt((h[2] - g) / 11); v = u - tl; b = .7 * abs(math.sin(v * 8)) * math.exp(-v * 4); a.put((h[0] * 1.08 + tl * .5, h[1] - tl * 1.6 - .5 * (i % 3), g + b), t, .95, w * .2 + (i % 3 - 1) * .5, True, .15 * math.exp(-v * 7), ph=i)
def clear():
    for p in AP + BD + ST + [HE, FM, TY, PL]: p.off()
    for o in (BL, SO): o.location = HIDE
def bandon(v):
    for b in HE.bd: b.hide_render = not v
def hang(x, t, amp=.16, sad=False, k=1.35):
    r = amp * math.sin(t * 15); HE.put((x[0] + r * .8, x[1], x[2]), t, k, r, sad, hands=((-.2, -.12, .72), (.2, -.12, .72)))
def hero(t, k=2.0):
    """ハチマキ姿の決めポーズ"""
    bandon(True); q = abs(math.sin(t * 7)); HE.put((A4 + 60, 0, 1.75 + .25 * q), t, k, .06 * math.sin(t * 5), sq=.06 * (1 - q), hands=((-.66, -.25, .42 + .08 * q), (.66, -.25, .42 + .08 * q)))
    return dict(cam=((A4 + 60, 0, 1.75), (A4 + 60, -10.2, 2.4)), bg=("burst",), anc=dict(hero=(A4 + 60, -.6, 3.2)))
floor(A4 + 60, "FFD23F")
def study(t, give):
    """机の受験生。give=りんごが届いてからの秒"""
    s = ST[0]; g = give > 0; e = ease(give, 0, .3)
    s.put((A4 + .15, .35, .12 + (.25 * abs(math.sin(give * 9)) if g else 0)), t, 1, sad=not g, arm=1 if give > .3 else None, hands=None if give > .3 else [(-.52, -.35, 1.62), (.52, -.35, 1.62)], k=1.25, rot=0 if g else .05 * math.sin(t * 4))
    if g: BD[0].put((A4 - 1.25, -1.2, 1.65 + 3.4 * (1 - e)), t, .95, 0, sq=.25 * math.exp(-(give - .3) * 8) if give > .3 else 0)
    TP.rotation_euler = (0, 0, .15); return dict(cam=((A4, 0, 1.45), (A4, -10.6, 3.0)), bg=("dots", "FFE3A6", "FFC861") if g else ("gloom",), anc=dict(st=(A4 + .15, 0, 3.0), ap=(A4 - 1.25, -1.4, 2.3)))
def update(t):
    clear(); bandon(False)
    if t < CUT[1] or t >= BREAK:
        lp = t >= BREAK; dr = -1 if lp else t - DROP; orchard(t, dr); hang(HERO, t, .13, True); z = 0 if lp else ease(t, DROP + .45, .5)
        k = .16 * math.exp(-max(0, dr - .5) * 4) * math.sin(t * 60) if dr > .5 else 0
        return [dict(cam=((0, 0, 3.1 + k), (0, -14.2 + 1.2 * z, 3.6)), poly=FULL, bg=("speed", "5B6BA8", "AEB9E6", "42508C"), anc=dict(hero=(0, -1.2, 4.75), gr=(0, -1.5, .5)))]
    if t < CUT[2]:
        e = ease(t, B1, .35); up = max(0, t - B1); FM.put((A1 - 1.0, -.6, 0), t, 3, sad=up > .35, arm=0 if up else None, hands=None if up else [(-.6, -.2, .8), (.5, -.5, 1.0)], k=1.2, turn=.0)
        TY.put((A1 + .3 * math.sin(t * 3), 4.2, 2.5 + 5.0 * e), t, 1.45 * max(.05, e)) if e > 0 else None
        return [dict(cam=((A1, 0, 2.7 + .9 * e), (A1, -13.6 + .8 * ease(t, CUT[1], 2.5), 3.3)), poly=FULL, bg=("dots",) if t < B1 else ("gloom",), anc=dict(fm=(A1 - 1.0, -.7, 3.2), ty=(A1, 3, 7.8)))]
    if t < CUT[3]:
        e = ease(t, B2, .22); u, d = split(e, 900)
        for i in range(5): AP[i].put((A2 + (-1.9, 1.7, -.2, 2.2, -2.3)[i], (-1.2, -1.5, -2.2, .4, .6)[i], .5), t, 1.0, (.5, -.4, .15, -.7, .6)[i] + .05 * math.sin(t * 9 + i), True, ph=i)
        r = [dict(cam=((A2, 0, 1.6 - .1 * e), (A2, -12.0 + 1.2 * e, 4.2)), poly=u, bg=("gloom",), anc=dict(top=(A2, 0, 4)))]
        if e > .02:
            q = math.sin(t * 24) * .03; FM.put((A2b + q, 0, -.05), t, 3, sad=True, hands=[(-.55, -.42, 1.62), (.55, -.42, 1.62)], k=1.75, rot=.04 * math.sin(t * 5))
            r.append(dict(cam=((A2b, 0, 1.75), (A2b, -9.6, 2.6)), poly=d, bg=("gloom", "7A86BD", "3B4377"), anc=dict(fm=(A2b, 0, 3.4))))
        return r
    if t < CUT[4]:
        i = t - IDEA; e = ease(t, IDEA - .1, .25); hang((A3 + .6, -.5, 3.95), t, .07, k=1.3)
        FM.put((A3 - 1.15, -.6, .35 * abs(math.sin(i * 8)) if i > 0 else 0), t, 3, arm=1 if i > 0 else None, hands=None if i > 0 else [(-.6, -.1, .75), (.62, -.3, 1.5)], k=1.15, rot=0 if i > 0 else .16)
        if i > 0: BL.location = (A3 - 1.15, -.6, 3.75 + .06 * math.sin(t * 9)); BL.scale = (1.1 * back(t, IDEA, .25),) * 3
        return [dict(cam=((A3, 0, 2.95), (A3, -13.0 + .9 * e, 2.7)), poly=FULL, bg=("dots",) if i < 0 else ("burst",), anc=dict(ap=(A3 + .6, -1.2, 3.95), bl=(A3 - 1.15, -.7, 4.4)))]
    if t < CUT[5]:
        first = t < MID
        if first == JA: r = hero(t)
        else: r = study(t, t - MID - .12 if JA else -1)
        return [dict(r, poly=FULL)]
    if t < CUT[6]:
        q = t - OUT; FM.put((A5, .75, .15 + (.4 * abs(math.sin(q * 8)) if q > 0 else 0)), t, 3, arm=1 if q > 0 else 0, k=1.15)
        for i, b in enumerate(BD):
            tk = OUT - .1 - (7 - i) * (OUT - CUT[5] - .5) / 8; e = ease(t, tk - .3, .3); h = (A5 - 1.65 + .47 * i, -.75, 1.55)
            if t < tk: b.put((h[0], h[1] - 1.2 * e, h[2] + .9 * math.sin(math.pi * e)), t, .62, .08 * math.sin(t * 6 + i), ph=i)
        for i, s in enumerate(ST):
            x = (-2.25, -.8, .85, 2.3)[i]; got = q > -.2 or t > CUT[5] + .6 + i * .3; s.put((A5 + x, -2.6 - .25 * (i % 2), .3 * abs(math.sin(t * 9 + i)) if got else 0), t, i, arm=1 if got else 0, k=.95)
            if got: BD[i].put((A5 + x, -2.9 - .25 * (i % 2), 2.65 + .3 * abs(math.sin(t * 9 + i))), t, .6, ph=i)
        if q > 0: SO.location = (A5, .9, 4.75); SO.scale = (max(.05, 1.45 * back(t, OUT, .25)),) * 3; SO.rotation_euler = (0, -.07, 0)
        return [dict(cam=((A5, 0, 2.55), (A5, -14.6 + .8 * ease(t, CUT[5], 2), 4.4)), poly=FULL, bg=("dots",) if q < 0 else ("burst",), anc=dict(so=(A5, .8, 5.6), fm=(A5, .7, 3.4)))]
    m = t - MEAN; g = back(t, MEAN, .35) if m > 0 else 0; h1, h2 = 1.0, 1.0 + 1.5 * g
    for c, h in ((C1, h1), (C2, h2)): c.scale.z = h; c.location.z = h / 2
    PL.put((A6 - 1.45, 0, h1 + .62), t, 1.3, 0, m > .2); bandon(m > 0)
    HE.put((A6 + 1.3, 0, h2 + .8 + (.3 * abs(math.sin((m - .4) * 7)) if m > .4 else 0)), t, 1.6, .05 * math.sin(t * 6), hands=((-.66, -.25, .45), (.66, -.25, .45)) if m > 0 else None)
    return [dict(cam=((A6, 0, 2.35), (A6, -13.4 + .6 * ease(t, CUT[6], 1.4), 3.4)), poly=FULL, bg=("burst", "A5DCFF", "7CC6F7") if m < 0 else ("burst",), anc=dict(b1=(A6 - 1.45, -.9, .5), b2=(A6 + 1.3, -.9, .5), hero=(A6 + 1.3, -.7, h2 + 1.9)))]
run(update)
