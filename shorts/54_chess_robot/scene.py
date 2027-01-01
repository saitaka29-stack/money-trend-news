"""250年前のチェスロボット：盤をたたく → 扉の中は歯車 → ナポレオンが負ける → 大さわぎ → 中に達人 → すべる椅子 → 箱の中を確かめる"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../common"))
from comic_props import *
WD, WD2, GO, W_ = M("B5713F"), M("8A5230"), M("FFC83A"), M("FFFFFF")
# ---------- 箱 ----------
floor(0, "FFE3BF")
box((4.4, 1.7, .14), (0, 0, 2.33), WD2, None, .04); box((4.3, 1.6, .14), (0, 0, .33), WD2, None, .04); box((4.3, .1, 2.0), (0, .8, 1.33), M("E3B98C"), bevel=0)
for q in (-1, 1): box((.14, 1.65, 2.0), (q * 2.13, 0, 1.33), WD, None, .03); [ball(.16, (q * 1.9, y, .14), GO) for y in (-.6, .6)]
class Door:
    def __init__(s, q):
        s.q = q; s.e = empty((q * 2.1, -.82, 1.33)); c = -q * 1.02
        s.p = [box((2.0, .1, 1.84), (c, 0, 0), WD, s.e, .04), box((1.5, .05, 1.34), (c, -.06, 0), M("D08C52"), s.e, .03), ball(.11, (-q * 1.82, -.12, 0), GO, s.e)]
        r = [(c + a * .98, -.02, b * .9) for a, b in ((-1, -1), (1, -1), (1, 1), (-1, 1), (-1, -1))]; s.f = line(r, .05, GO, s.e)
    def put(s, a, xray=False):
        """a: 0=閉 1=全開"""
        s.e.rotation_euler = (0, 0, s.q * a * 2.0)
        for o in s.p: o.hide_render = xray and a < .12
DL, DR = Door(-1), Door(1)
GG = {}
for q in (-1, 1):
    e = empty((q * 1.05, -.2, 1.33)); L_ = []
    for i, (r, n, c, x, z) in enumerate(((.5, 12, "FFC83A", -.35, .3), (.36, 9, "FF7A4D", .5, .42), (.42, 10, "6CC3F5", .3, -.48), (.24, 8, "C9D3DF", -.52, -.55))):
        g = gear(r, n, c, e); g.location = (x, -.05 * i, z); L_.append((g, (1 if i % 2 else -1) * .5 / r))
    GG[q] = (e, L_)
def gears(t, sp=3, side=0):
    """side: 達人がいる側の歯車は奥へ引っこむ（-1..1 の連続値）"""
    for q, (e, L_) in GG.items():
        k = cl(side * q); e.location = (q * 1.05, -.2 + .6 * k, 1.33); e.scale = (max(.01, 1 - k),) * 3
        for g, v in L_: g.rotation_euler = (0, t * sp * v, 0)
# ---------- 盤と駒 ----------
box((3.0, 1.45, .12), (0, -.02, 2.46), WD2, None, .03)
joined([box((.34, .32, .02), (-1.19 + i * .34, -.58 + j * .32 - .08 + .16, 2.53), M("FFF6E3" if (i + j) % 2 else "3A2A4A"), None, 0) for i in range(8) for j in range(4)]); _o = bpy.context.object; _o.location = (0, 0, 0)
def piece(col, king=False, k=1):
    e = empty(); m = M(col); cyl(.15, .1, (0, 0, .05), m, e, v=20); cyl(.09, .36, (0, 0, .25), m, e, v=20); ball(.13, (0, 0, .48), m, e, seg=18)
    if king: cyl(.13, .1, (0, 0, .5), m, e, v=20); box((.06, .06, .26), (0, 0, .72), m, e, .01); box((.2, .06, .06), (0, 0, .74), m, e, .01)
    e.scale = (k,) * 3; return e
PC = [piece("FFF6E3" if i < 4 else "3A2A4A") for i in range(8)]; HOLD = piece("FF4D4D", True, 1.25)
def pieces():
    for i, p in enumerate(PC): p.location = (-1.19 + .34 * (i * 2 % 8 if i < 4 else (i - 4) * 2 + 1), -.5 if i < 4 else .46, 2.52)
# ---------- ロボット ----------
RB = empty((0, 1.5, 0)); BR, SV = M("F2A93B"), M("C9D3DF")
box((1.9, 1.0, 1.5), (0, 0, 3.15), BR, RB, .18); cyl(.25, .4, (0, 0, 4.0), M("7C879B"), RB, v=20); _cg = gear(.36, 10, "FF5A5F", RB); _cg.location = (0, -.56, 3.15)
HD = empty((0, 0, 4.72), RB); box((1.75, 1.15, 1.3), (0, 0, 0), SV, HD, .2); RF = Face(HD, 0, -.6, .05, 1.6); RBR = Brow(HD, -.62, .33, 1.6); RGY = Gyo(HD, -.6, .08, 1.6)
TG = gear(.36, 9, "FFC83A", HD); TG.location = (0, 0, .98); cyl(.07, .3, (0, 0, .75), M("7C879B"), HD, v=12)
for q in (-1, 1): cyl(.24, .2, (q * .95, 0, 0), BR, HD, rot=(0, math.pi / 2, 0), v=24)
RH = [ball(.27, HIDE, M("FF5A5F")) for _ in range(2)]; RA = [Limb(.13, M("7C879B")) for _ in range(2)]
def robot(t, hand=None, hand2=None, brow=False, sp=2, nod=0, gyo=False):
    hs = (hand2 or (-1.35, .55, 2.75), hand or (1.0, .2, 2.85))
    for q, h, o, l in zip((-1, 1), hs, RH, RA): o.location = h; l.put((q * 1.0, 1.4, 3.55), h)
    TG.rotation_euler = (0, t * sp, 0); _cg.rotation_euler = (0, -t * sp, 0); HD.rotation_euler = (nod, .05 * math.sin(t * 5), 0); HD.location.z = 4.72 + .04 * abs(math.sin(t * 7))
    RF.set(t); RBR.on(brow); RGY.on(gyo)
# ---------- ナポレオン ----------
def napoleon():
    p = Person(1); p.b.children[0].data.materials[0] = M("2B4BA8")
    h = empty((0, .0, 2.0), p.b); pts = [(1.0 * math.cos(math.pi * i / 16), .62 * math.sin(math.pi * i / 16) - .05) for i in range(17)]
    prism(pts[::-1], .5, (0, 0, 0), M("2A2438"), h, .06); line([(a, -.27, b) for a, b in pts], .045, GO, h); cyl(.17, .08, (0, -.3, .25), M("FF4D4D"), h, rot=(math.pi / 2, 0, 0), v=24); cyl(.1, .1, (0, -.33, .25), W_, h, rot=(math.pi / 2, 0, 0), v=20)
    for q in (-1, 1): ball(.15, (q * .46, -.05, .98), GO, p.b, (1.2, 1, .5))
    box((.1, .1, .5), (0, -.42, .65), W_, p.b, .02); p.g = Gyo(p.b); p.tr = Tears(p.b); return p
N1, N2 = napoleon(), napoleon(); floor(100, "D9C8F0"); KG = piece("FF4D4D", True, 3.0)
# ---------- 中の達人・見物人 ----------
MA = Person(3); MA.g = Gyo(MA.b); [line([(0, -.56, 1.27), (q * .16, -.56, 1.3), (q * .3, -.5, 1.4)], .045, M("4A2E20"), MA.b) for q in (-1, 1)]; MA.tr = Tears(MA.b, 1.9)
ST = empty(); box((.95, .8, .14), (0, 0, 0), M("FF5A5F"), ST, .05); [cyl(.1, .12, (q * .32, -.3, -.1), M("2A2438"), ST, rot=(math.pi / 2, 0, 0), v=16) for q in (-1, 1)]
CN = empty(); cyl(.09, .32, (0, 0, .16), W_, CN, v=16); FL = ball(.1, (0, 0, .46), M("FF9A1F"), CN, (.8, .8, 1.6), 16)
AU = [Person(i) for i in (2, 0, 4)]; floor(200, "FFF0C9"); CRD = [Person(i) for i in (0, 5, 2, 3, 4, 1)]; CGY = [Gyo(p.b) for p in CRD]
# ---------- いまの「すごい商品」 ----------
PX = 300; floor(PX, "DDF3FF"); GB = empty((PX + .9, 0, 0)); box((2.5, 1.9, 2.0), (0, 0, 1.0), M("4F7BFF"), GB, .1); LD = empty((1.25, 0, 2.05), GB); box((2.7, 2.1, .32), (-1.25, 0, .12), M("2C57C9"), LD, .08)
GF = Face(GB, 0, -.98, .72, 1.9); text("AI", .95, (0, -.97, 1.45), W_, GB); CU = Person(0); CU.g = Gyo(CU.b); M2 = Person(3); M2.g = Gyo(M2.b); [line([(0, -.56, 1.27), (q * .16, -.56, 1.3), (q * .3, -.5, 1.4)], .045, M("4A2E20"), M2.b) for q in (-1, 1)]; M2.tr = Tears(M2.b, 1.9)
MG = empty(); torus(.5, .08, (0, 0, 0), M("2A2438"), MG); cyl(.09, .7, (0, 0, -.85), M("FF5A5F"), MG, v=16)

# ---------- 時間割 ----------
LAND = .2; OPEN = tt(1, 0, 0, .1); LOSE = tt(2, 1, 1, .1); WILD = tt(3, 1, 1, -.05); REV = tt(4, .55, 1.3); MAS = tt(4, 1, 1.72)
POPN = tt(6, 1, 1, .1); MSG = tt(6, 2, 2, -.05); DROP = END - .45; CUT = [s - .12 for s in S]; SL = S[5] - .05; SP = .78
json.dump(dict(cut=CUT, land=LAND, open=OPEN, lose=LOSE, wild=WILD, rev=REV, mas=MAS, popn=POPN, msg=MSG, drop=DROP, sl=SL, sp=SP), open(f"{W}/events.json", "w"))
def slide(t):
    """-1=左にいる 1=右にいる。扉は反対側が開く"""
    u = (t - SL) / SP; n = math.floor(u); f = u - n; a = -1 if n % 2 else 1; return (a if n < 0 else -a + 2 * a * ease(f, 0, .32)), n, f
def hook(t, hit):
    """hit: 駒を置く時刻。その前は手を振り上げている"""
    k = ease(t, hit - .22, .2); z = 5.9 - 3.0 * k; h = (.95, -.1, z); robot(t, h, brow=True, nod=.12 * k); HOLD.location = (.95, -.35, z - .5); q = t - hit
    DL.put(0); DR.put(0); gears(t); pieces()
    for i, p in enumerate(PC): p.location.z += .5 * abs(math.sin(q * 12 + i)) * math.exp(-q * 5) if q > 0 else 0
    sh = q > 0; N1.put((2.55, -1.5, 1.5 * math.sin(math.pi * cl(q / .42)) if sh else 0), t, 1, k=1.2, sad=sh, arm=1 if sh else 0, turn=-.22); N1.g.on(sh); N1.tr.set(t, False)
def update(t):
    for p in [N1, N2, MA, CU, M2] + AU + CRD: p.off()
    for o in (KG, ST, CN, MG, HOLD): o.location = HIDE
    DL.put(0); DR.put(0); gears(t); pieces()
    if t < CUT[1]:
        hook(t, LAND); z = ease(t, 0, 1.2); z2 = ease(t, tt(0, 1, 1, -.1), .35); e = shk(t, LAND, .14)
        return [dict(cam=((.35 - .35 * z2, 0, 2.55 + e + 1.9 * z2), (.35 - .35 * z2, -13.6 + .5 * z + 4.2 * z2, 4.3 + 1.0 * z2)), poly=FULL, bg=("burst",), anc=dict(nap=(2.5, -1.5, 3.6), hit=(.95, -.3, 2.6), rb=(0, 1, 5.9)))]
    if t < CUT[2]:       # 扉の中は歯車だけ
        a = back(t, OPEN, .35); DL.put(a); DR.put(back(t, OPEN + .12, .35)); gears(t, 5); robot(t)
        for i, p in enumerate(AU): p.put((-1.9 + 1.9 * i, -4.6, -.55), t, i, turn=math.pi, up=.25 * abs(math.sin(t * 9 + i)) if t > OPEN + .3 else 0, arm=0)
        z = ease(t, CUT[1], 1.8); return [dict(cam=((0, 0, 2.5), (0, -13.0 + 1.6 * z, 3.7)), poly=FULL, bg=("dots", "FFE9A8", "FFC94D"), anc=dict(gl=(-1.05, -.8, 2.0), gr=(1.05, -.8, 1.4), au=(0, -4.6, 2)))]
    if t < CUT[3]:       # 強い → ナポレオンが負ける
        e = ease(t, LOSE - .1, .22); u, d = split(e); q = (t * 3.2) % 1; n = int(t * 3.2); x = (-.9, .8, .1, 1.1)[n % 4]; h = (x, 0, 2.85 + .9 * math.sin(math.pi * q)); robot(t, h, brow=True, sp=9); HOLD.location = (h[0], -.25, h[2] - .5) if q < .8 else (h[0], -.25, 2.4)
        r = [dict(cam=((0, 0, 3.5 + .55 * e), (0, -10.5 + .2 * e, 4.4 + .5 * e)), poly=u, bg=("speed",), anc=dict(rb=(0, 1, 5.6)))]
        if e > .02:
            f = ease(t, LOSE + .1, .35); KG.location = (99.75, -1.3, .25); KG.rotation_euler = (0, -1.5 * f, 0)
            N2.put((100.95, 0, 0), t, 0, k=1.25, sad=True, arm=0, rot=.06 * math.sin(t * 22)); N2.g.on(True); N2.tr.set(t); r.append(dict(cam=((100, 0, 1.35), (100, -10.6, 2.6)), poly=d, bg=("gloom",), anc=dict(nap=(100.95, 0, 3.6), kg=(98.7, -1, 1))))
        return r
    if t < CUT[4]:       # 大さわぎ
        e = ease(t, WILD, .22); u, d = split(e); robot(t, (1.9, .6, 4.9 + .1 * math.sin(t * 12)), (-1.9, .6, 4.9 + .1 * math.sin(t * 12 + 2)), sp=12)
        r = [dict(cam=((0, 0, 4.1 + .9 * e), (0, -10.5 - .9 * e, 4.3 + .9 * e)), poly=u, bg=("burst", "A5F0E0", "5AD6C0"), anc=dict(rb=(0, 1, 5.9)))]
        if e > .02:
            for i, p in enumerate(CRD): b = i > 2; p.put((200 + (-1.9 + 1.9 * (i % 3) + (.95 if b else 0) - (.4 if b else 0)), 1.5 if b else -.6, (.8 if b else 0) + .7 * abs(math.sin(t * 7.5 + i * 1.3))), t, i, arm=1); CGY[i].on(True)
            r.append(dict(cam=((200, 0, 1.7), (200, -12, 2.9)), poly=d, bg=("burst",), anc=dict(cr=(200, 0, 3.4))))
        return r
    if t < CUT[6]:       # 正体
        slow = t < CUT[5]
        if slow: s, n, f = (1, -1, 0); xr = t > REV
        else: s, n, f = slide(t); xr = True
        if not slow: op = ease(f, .12, .2) * (1 - ease(f, .8, .2)) if n >= 0 else 0; (DR if s < 0 else DL).put(op, True); (DL if s < 0 else DR).put(0, True)
        else: DL.put(0, xr); DR.put(0, xr)
        gears(t, 0 if slow and t < REV else 3, s); robot(t, sp=0 if slow and t < REV else 2, gyo=False)
        x = 1.05 * s; mv = 0 if slow else math.sin(math.pi * cl(f / .32)) * (1 if s > 0 or True else 1); lean = -.35 * mv * (1 if n % 2 == 0 else -1) * (-1)
        if xr or slow:
            j = .12 * math.exp(-(t - REV) * 5) * abs(math.sin((t - REV) * 20)) if slow and xr else 0
            MA.put((x, -.2, .47 + j), t, 0, k=.78, sit=True, sad=True, arm=0, rot=lean * .5); MA.g.on(slow and t < REV + .9 or mv > .1); MA.tr.set(t, xr); ST.location = (x, 0, .58); CN.location = (x + (.62 if x < 0 else -.62), -.55, .42); FL.scale = (.8, .8, 1.5 + .3 * math.sin(t * 30))
        if slow: z = ease(t, CUT[4], REV - CUT[4]); z2 = ease(t, REV, .15); c = ((.55 * z2 + .2 * z, 0, 2.8 - 1.3 * z2), (.55 * z2 + .2 * z, -12.2 + 1.6 * z + 2.7 * z2, 3.7 - 1.3 * z2)); b = ("gloom", "6C78A8", "39406A") if not xr else ("burst", "FFB0A0", "FF6B5E")
        else: c = ((0, 0, 2.35), (0, -12.2, 3.5)); b = ("dots", "CDB9F2", "A98BE0")
        return [dict(cam=c, poly=FULL, bg=b, anc=dict(ma=(x, -.8, 2.2), rb=(0, 1, 5.9), md=(x, -.8, 1.3)))]
    if t < DROP - .2:    # いまの商品も、中を確かめる
        robot(t); o = ease(t, POPN, .15); ok = t > MSG; LD.rotation_euler = (0, 1.9 * back(t, POPN, .25), 0); GF.set(t, sad=t > POPN); GB.rotation_euler = (0, .03 * math.sin(t * 25) if t < POPN else 0, 0)
        up = back(t, POPN + .05, .3); M2.put((PX + .9, 0, -.2 + 1.75 * up), t, 0, k=1.0, sad=True, arm=1); M2.g.on(t < MSG); M2.tr.set(t, t > POPN); M2.o.location = M2.o.location if up > .05 else HIDE
        CU.put((PX - 1.75, -.9, .5 * abs(math.sin((t - MSG) * 8)) if ok and t < MSG + 1 else 0), t, 2, k=1.1, arm=0); CU.g.on(POPN < t < MSG)
        k = ease(t, S[6] + .15, .5); MG.location = (PX - 1.55 + 1.1 * k * (not ok) + (.2 if ok else 0), -1.9, 1.5 + .15 * math.sin(t * 6)); MG.rotation_euler = (0, -.5, 0)
        z = ease(t, CUT[6], 1.5); z2 = ease(t, POPN, .2); return [dict(cam=((PX - .1, 0, 1.9 + .2 * z2 + shk(t, POPN, .12)), (PX - .1, -13.2 + 1.2 * z, 3.3)), poly=FULL, bg=("dots", "FFE9A8", "FFC94D") if t < POPN else ("burst",), anc=dict(m2=(PX + .9, 0, 3.8), cu=(PX - 1.75, -.9, 2.5), bx=(PX + .9, 0, 2.6)))]
    hook(t, END + LAND); return [dict(cam=((.35, 0, 2.55), (.35, -13.6, 4.3)), poly=FULL, bg=("burst",), anc=dict(rb=(0, 1, 5.9)))]
for o in bpy.data.objects:      # 箱の中の人に影が落ちないように
    if o.type == 'MESH' and (o.parent in (RB, HD) or (o.parent is None and abs(o.location.x) < .1 and o.location.z > 2.2)): o.visible_shadow = False
run(update)
