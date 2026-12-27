"""富士山のてっぺんは神社の土地。雲海に浮かぶ富士山と、手前に浮かぶ古文書・天秤。"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../common"))
import cine; from cine import *
FOG.col = "D79AA2"; FOG.k = .0036
LZ = 8.15          # 八合目の高さ
rg = np.random.default_rng(3)
def prof(r): return -3 + 13 * np.exp(-np.maximum(r - 1.5, 0) / 16)
# ---------- 山 ----------
def fuji(q):
    p = pos(q); s = sep(q, p); z = s[2]; n = q.noise(q.scale(p, (1, 1, .35)), 1.1, 4, rough=.65); f = q.noise(p, 5, 3)
    zz = q.m("ADD", z, q.m("MULTIPLY", q.m("SUBTRACT", n, .5), 5.5)); snow = q.ramp(q.m("DIVIDE", zz, 12), [(.5, 0.), (.6, 1.)])
    c = q.mix(snow, q.mix(f, "3A2C3A", "6B4A4C"), "F4E6E6")
    m = q.m("GREATER_THAN", z, LZ); c = q.mix(q.m("MULTIPLY", m, val(q, "grey")), c, "56657A")
    c = q.mix(q.m("MULTIPLY", q.m("MULTIPLY", m, val(q, "gold")), .75), c, "FFC24A")
    an = q.m("DIVIDE", q.m("ABSOLUTE", q.m("ARCTAN2", s[0], q.m("MULTIPLY", s[1], -1))), math.pi)
    ln = q.m("MULTIPLY", q.m("LESS_THAN", q.m("ABSOLUTE", q.m("SUBTRACT", z, LZ)), .045), q.m("LESS_THAN", an, val(q, "line")))
    es = q.m("ADD", q.m("MULTIPLY", q.m("MULTIPLY", m, val(q, "gold")), .3), q.m("MULTIPLY", ln, 2.6))
    return pbr(q, c, .85, bump=q.m("ADD", f, q.m("MULTIPLY", n, 2)), bs=.7, bd=.12, emit="FFB743", es=es, spec=.2)
FUJI = new("fuji", fuji)
na, nr = 480, 190; A_ = np.linspace(0, 2 * np.pi, na, endpoint=False); R_ = np.r_[np.linspace(0, 1.5, 14), 1.5 + np.linspace(0, 1, nr - 14)[1:] ** 1.6 * 46, 48.5]
AA, RR = np.meshgrid(A_, R_); Z_ = prof(RR); gul = np.zeros_like(Z_)
for k in range(60):      # 山ひだ：角度方向の波を重ねる
    f = int(rg.integers(5, 95)); gul += np.sin(f * AA + rg.uniform(0, 6.28) + .25 * np.sin(RR * rg.uniform(.2, .8) + k)) / (f ** .75) * np.sin(RR * rg.uniform(.05, .3) + rg.uniform(0, 6)) 
Z_ += gul * .42 * np.clip((RR - 1.2) / 6, 0, 1) * np.clip((44 - RR) / 20, 0, 1) - 1.0 * np.clip(1 - RR / 1.35, 0, 1) ** .6
rim = .13 * np.sin(3 * AA + 1) + .1 * np.sin(5 * AA + 2) + .05 * np.sin(11 * AA); Z_ += rim * np.exp(-((RR - 1.6) / .8) ** 2) * (1 - np.exp(-(np.minimum(np.abs(AA - 1.5 * np.pi), 9) / .3) ** 2))
v = np.stack([RR * np.cos(AA), RR * np.sin(AA), Z_], -1).reshape(-1, 3)
mesh("fuji", v, [(j * na + i, j * na + (i + 1) % na, (j + 1) * na + (i + 1) % na, (j + 1) * na + i) for j in range(len(R_) - 1) for i in range(na)], FUJI)
# ---------- 雲海：なめらかな乱数の山を2枚重ねて流す ----------
def tile(n, lo, hi, seed):
    r = np.random.default_rng(seed); F = np.fft.fft2(r.standard_normal((n, n))); k = np.hypot(*np.meshgrid(np.fft.fftfreq(n) * n, np.fft.fftfreq(n) * n))
    x = np.fft.ifft2(F * (k > lo) * (k < hi) / np.maximum(k, 1) ** 1.35).real; return x / x.std()
T1, T2 = tile(512, 3, 26, 1), tile(512, 12, 90, 2)
def samp(T_, x, y):
    n = T_.shape[0]; x, y = x % n, y % n; i, j = x.astype(int), y.astype(int); a, b = x - i, y - j; i2, j2 = (i + 1) % n, (j + 1) % n
    return (T_[j, i] * (1 - a) + T_[j, i2] * a) * (1 - b) + (T_[j2, i] * (1 - a) + T_[j2, i2] * a) * b
u = np.linspace(-1, 1, 261); cx = np.sign(u) * (np.abs(u) ** 2.4 * 300 + np.abs(u) * 42); CX, CY = np.meshgrid(cx, cx); CY = CY - 18
def clouds(t):
    s = 512 / 150; k = 512 / 90; dx = 1.1 * math.sin(2 * math.pi * t / END)          # ループするように、ゆっくり行って戻る
    a = np.abs(samp(T1, (CX + dx * 1.5 + 17) * s, CY * s)); b = np.abs(samp(T2, (CX + dx * 2.2) * k + 40, (CY + dx) * k)); far = np.clip(1 - np.hypot(CX, CY) / 330, .15, 1)
    return 1.0 + (1.05 * a + .34 * b) * far - .9 * np.exp(-((CY + 48) / 14) ** 2) * np.exp(-(CX / 26) ** 2)
def cloudm(q):
    p = pos(q); z = sep(q, p)[2]; n = q.noise(p, .9, 4, rough=.6); f = q.ramp(q.m("DIVIDE", z, 4.5), [(.18, "8F7C9E"), (.42, "DDB9BC"), (.75, "FFF4EA")])
    b = pbr(q, f, 1, bump=n, bs=.35, bd=.4, emit=f, es=.38, spec=0); a = q.ramp(q.m("DIVIDE", q.m("ADD", z, q.m("MULTIPLY", n, 1.2)), 4), [(.38, 0.), (.62, 1.)])
    m = q.n("MixShader"); q.put(m.inputs[0], a); q.t.links.new(q.n("BsdfTransparent").outputs[0], m.inputs[1]); q.t.links.new(b, m.inputs[2]); return m.outputs[0]
cl_o = mesh("clouds", np.zeros((CX.size, 3)), grid(len(cx), len(cx)), new("cloud", cloudm))
# ---------- 山頂の鳥居・国有地の札 ----------
TORII = wood("torii", "7E1206", "B5260E", (4, 4, .6), .5); CAP_ = plain("cap", "1D1614", .5)
SM = Z_[13:18, int(na * .75)].max() - .05; tor = empty((0, -1.6, float(SM))); tor.scale = (.27,) * 3
for q_ in (-1, 1): cyl(.17, 3.6, (q_ * 1.35, 0, 1.5), TORII, tor, .02, (0, -q_ * .035, 0)); cyl(.25, .5, (q_ * 1.41, 0, .1), plain("ft%d" % q_, "4A4440"), tor)
beam(4.4, -.17, .17, 3.25, 3.6, TORII, tor, .12); beam(4.7, -.24, .24, 3.62, 3.78, CAP_, tor, .16); box((3.4, .16, .26), (0, 0, 2.55), TORII, tor); box((.34, .12, .5), (0, -.04, 2.98), CAP_, tor)
PAPER = new("paper", lambda q: pbr(q, q.mix(q.noise(q.scale(pos(q), (1, 1, 1)), 5, 4), "D8BE8C", "F1E0B8"), .9, emit="E8D2A0", es=.22), fog=False); INK = new("ink", lambda q: pbr(q, "17110E", .8), fog=False)
IWOOD = new("iwood", lambda q: pbr(q, q.mix(q.noise(q.scale(pos(q), (6, 6, 1)), 3), "6B4526", "A87440"), .6), fog=False); IRON = new("iron", lambda q: pbr(q, "3E4650", .45, .5), fog=False)
sign = empty((0, -2.3, 9.3)); box((.16, .1, 2.6), (0, .06, .7), IWOOD, sign, .02); box((.95, .12, 2.1), (0, 0, 1.75), plain("board", "E9E2D2", .7), sign, .03); kanji("国有地", .62, (0, -.075, 2.37), INK, sign)
# ---------- 古文書（手前に固定） ----------
scr = empty((0, 0, 0), stand); PW, PH = 3.7, 3.1
nx = 60; pv = [(0, 0, 0)] * (2 * nx); paper = mesh("paper", pv, grid(nx, 2), PAPER, scr); rods = []
for i in range(2):
    e = empty((0, 0, 0), scr); cyl(.13, PH + .12, (0, 0, 0), PAPER, e, .01); [cyl(.075, .16, (0, 0, s * (PH / 2 + .13)), plain("knob%d%d" % (i, s), "5A1A12", .3), e) for s in (-1, 1)]; rods.append(e)
glyph = []
for x, y, z, s in ((1.45, 1.02, .4, "富士山"), (.88, 1.02, .4, "八合目"), (.42, 1.02, .4, "より上は"), (-.12, 1.02, .4, "神社のもの"), (-.85, .62, .3, "安永八年")): glyph += [(o, x) for o in kanji(s, z, (x, -.05, y), INK, scr, BRUSH, .002)]
box((.5, .02, .5), (-1.4, -.04, -.98), new("seal", lambda q: pbr(q, "B3231A", .8), fog=False), scr, .03); seal = scr.children[-1]; kanji("裁許", .22, (-1.4, -.06, -.87), PAPER, scr, BRUSH, .002); glyph += [(seal, -1.4)] + [(o, -1.4) for o in scr.children[-2:]]
def scroll(p):
    """p=0〜1で右から左へ開く"""
    w = PW * p; x = PW / 2 - np.linspace(0, 1, nx) * w; y = .05 * np.sin(np.linspace(0, 5, nx)) * p
    setv(paper, np.r_[x, x], np.r_[y, y], np.r_[np.full(nx, -PH / 2), np.full(nx, PH / 2)]); rods[0].location = (PW / 2 + .06, 0, 0); rods[1].location = (PW / 2 - w - .06, 0, 0)
    for o, gx in glyph: o.hide_render = gx - .26 < PW / 2 - w
# ---------- 天秤 ----------
GOLDM = new("goldm", lambda q: pbr(q, "D9A441", .28, 1, emit="D9A441", es=.12), fog=False); bal = empty((0, 0, 0), stand)
cyl(.75, .14, (0, 0, -2.0), GOLDM, bal, .04); cyl(.5, .14, (0, 0, -1.88), GOLDM, bal, .04); cyl(.07, 3.3, (0, 0, -.25), GOLDM, bal); ball(.15, (0, 0, 1.45), GOLDM, bal)
arm = empty((0, 0, 1.3), bal); box((3.1, .09, .11), (0, 0, 0), GOLDM, arm, .03); pans = []
for q_ in (-1, 1):
    ball(.08, (q_ * 1.5, 0, 0), GOLDM, arm); e = empty((q_ * 1.5, 0, 1.3), bal); pans.append(e)
    for k in range(3): a = math.pi / 2 + k * 2.094; line([(0, 0, 0), (.6 * math.cos(a), .6 * math.sin(a), -1.45)], .012, GOLDM, e)
    cyl(.68, .06, (0, 0, -1.48), GOLDM, e, .02)
box((.62, .5, .62), (0, 0, -1.13), IRON, pans[0], .05); kanji("国", .46, (0, -.27, -1.13), GOLDM, pans[0])
mt = empty((0, 0, -1.44), pans[1]); mt.scale = (.24,) * 3
for q_ in (-1, 1): cyl(.17, 3.4, (q_ * 1.2, 0, 1.6), TORII, mt, .02)
beam(4.0, -.17, .17, 3.2, 3.6, TORII, mt, .12); beam(4.3, -.24, .24, 3.62, 3.8, CAP_, mt, .16); box((3.1, .16, .26), (0, 0, 2.5), TORII, mt)
# ---------- 空と光 ----------
sky([(0, "D98F94"), (.05, "F0A583"), (.13, "F8C98A"), (.26, "F0D9B4"), (.45, "BFC6D2"), (.75, "8498BC"), (1, "5E74A4")], puff="F09A92", sun=((.03, 1, .085), "FFD9A0"))
su = sunlamp((.78, .55, -.38), 3.0, (1, .74, .56)); area((-4, -3, 3), (0, 0, 0), 3, 0, (1, 1, 1))
kl = bpy.data.lights.new("k", "AREA"); kl.size = 5; kl.energy = 260; kl.color = (1, .9, .78); ko = bpy.data.objects.new("k", kl); sc.collection.objects.link(ko); ko.parent = stand; ko.location = (-3.5, -5, 3.5); ko.rotation_euler = Vector((3.5, 5, -3.5)).to_track_quat("-Z", "Y").to_euler()
# ---------- 動き ----------
HOME = ((0, 0, 5.6), (0, -50, 7.4)); s, d = S, D
EV = dict(line=s[1] + .1, scroll=s[2] + .15, stamp=s[3] + d[3] * .5, bal=s[4] - .1, tip=s[4] + d[4] * .62, scroll2=s[5] + .1, gold=s[5] + d[5] * .45, torii=s[6] - .1, home=s[6] + d[6] * .47)
json.dump(EV, open(f"{W}/events.json", "w"))
SHOTS = [(0, [(0, *HOME), (s[0] + d[0] * .5, (0, 0, 6.2), (0, -43, 7.8)), (s[1] + .3, (0, 0, 8.7), (5.5, -19, 12.2)), (s[2] - .1, (0, 0, 8.7), (-1.5, -19.5, 11.8)), (s[2] + 1.2, (0, 0, 6.6), (-1.0, -38, 8.2)), (s[3] - .3, (0, 0, 6.8), (0, -35, 8.2)), (s[3] + 1.2, (0, 0, 9.4), (-4.6, -17, 11.6)), (s[4] - .35, (0, 0, 9.4), (-2.2, -17.5, 11.4)),
    (s[4] + .9, (0, 0, 6.4), (0, -40, 8)), (s[5] - .2, (0, 0, 6.6), (0, -37, 8.2)), (s[5] + 1.6, (0, 0, 8.0), (.6, -26, 10)), (s[6] - .7, (0, 0, 8.2), (.8, -24, 10.2)), (s[6] + .8, (0, -1.6, SM + .75), (.9, -6.4, SM + .55)), (EV["home"], (0, -1.6, SM + .75), (.6, -6.0, SM + .5)), (END, *HOME)], 50)]
def update(t):
    settime(t); shot(t, SHOTS); setv(cl_o, CX, CY, clouds(t))
    E = lambda a, u=.6: ease(t, a, u)
    out = 1 - ease(t, s[6] - .6, .9)
    gold = max(.0, .9 * E(EV["line"] + 1.1, .9) * (1 - E(EV["stamp"], .35)), .9 * E(EV["tip"] + .3, .7)) * out
    gold = max(gold, .35 * (E(s[0] + d[0] * .5, .8) * (1 - E(s[1] - .3, .4))))
    setval(skyw=.15 * math.sin(2 * math.pi * t / END), gold=gold, grey=E(EV["stamp"], .35) * (1 - E(EV["tip"] + .3, .7)), line=1.02 * E(EV["line"], 1.6) * (out > .02) * (1 - .999 * E(s[6] - .3, .3)) if t > EV["line"] else -1, sunglow=1.0 * ease(t, s[6] - .5, 1.2) * (1 - ease(t, EV["home"] + .1, 2.0)))
    k = E(EV["stamp"] - .22, .24); up = t >= EV["stamp"] - .22 and t < s[4] + .8; sign.location = (0, -2.3, 9.25 + 5 * (1 - k)); hide(tree_objs(sign), not up)
    so = max(back(t, EV["scroll"], .5) * (1 - E(s[3] - .15, .35)), back(t, EV["scroll2"], .5) * (1 - E(s[6] - .75, .4))); hide(tree_objs(scr), so < .02)
    if so >= .02:
        second = t > EV["scroll2"]; scr.scale = (.94,) * 3; scr.location = (0, 0, -1.75 - 6 * (1 - so)); scr.rotation_euler = (.0, .015 * math.sin(t * 1.3), .1 * math.sin(t * .8))
        scroll(max(.02, ease(t, (EV["scroll2"] if second else EV["scroll"]) + .3, 1.2)))
    b = back(t, EV["bal"], .6) * (1 - E(s[5] - .25, .35)); hide(tree_objs(bal), b < .02)
    if b >= .02:
        bal.location = (0, 0, -1.5 - 7 * (1 - b)); x = cl((t - EV["tip"]) / 1.6); a = .16 * math.sin(t * 2.2) * (1 - E(EV["tip"], .3)) * .5 + (.26 * (1 - math.exp(-4 * x) * math.cos(9 * x)) if x > 0 else 0)
        arm.rotation_euler = (0, a, 0)
        for q_, e in zip((-1, 1), pans): e.location = (q_ * 1.5 * math.cos(a), 0, 1.3 - q_ * 1.5 * math.sin(a))
    kl.energy = 260 if so > .02 or b > .02 else 0
run(update, {}, samples=int(os.environ.get("SPP", 6)), bounces=2, transparent=4)
