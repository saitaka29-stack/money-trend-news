"""切符がトイレットペーパーになるまで。場面を右へ並べ、カメラが右へ進み続ける（最後の改札＝最初の改札でループ）"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../common"))
from kit import *

G = 12                                                  # 場面の間隔。0改札 1裏面 2工場 3山積み 4循環 5トイレ 6改札
WH2, STEEL, DARK = mat("FFFFFF", .4), mat("C9CED6", .25, 1), mat("2A3350", .5)
BODY, TEAL, ORG = mat("E8ECF4", .3, coat=.4), mat("1FB6A6", .35, coat=.4), mat("FF8A1F", .35, coat=.4)
TK, TK2, BACK = mat("FFC98F", .55), mat("F58A3C", .5), mat("2B2430", .5)
DUST, PULP, CORE = mat("443A52", .6), mat("FFFDF4", .7), mat("B98A5E", .7)
WATER, GLOW = mat("5CC8F5", .25, emit=.25, coat=1), mat("BFEFFF", .5, emit=.4)
box((140, 90, .3), (36, 10, -.15), mat("F3E3CF", .7), bevel=0)
for i, c in enumerate(("FFC94D", "FF8FA3", "8FD3F4", "FFB35C", "9BE08A", "A9C8FF", "FFC94D")):
    box((G, .3, 30), (i * G, 6.5, 12), mat(c, .9), bevel=0); box((G, .2, .5), (i * G, 6.3, .25), WH2, bevel=.03)
for s in (-1, 1): box((G, .3, 30), (36 + s * 48, 6.5, 12), mat("FFC94D", .9), bevel=0)

# ---------- キャラ ----------
def ticket(parent=None, face=True, back=False):
    r = empty((0, 0, 0), parent)
    box((1.3, .05, .86), (0, -.02, 0), TK, r, .05); box((1.3, .05, .86), (0, .035, 0), BACK, r, .05)
    box((1.12, .02, .07), (0, -.05, .33), TK2, r, .01); box((1.12, .02, .07), (0, -.05, -.34), TK2, r, .01)
    f = [Face(r, 0, -.05, .06, 1.05)] if face else []
    if back: e = empty((0, .07, 0), r); e.rotation_euler = (0, 0, math.pi); f.append(Face(e, 0, 0, .06, 1.05, WHITE))
    return r, f
def roll(parent=None, k=1):
    r = empty((0, 0, 0), parent); r.scale = (k,) * 3
    cyl(.55, .85, (0, 0, 0), PULP, r, .05, v=36); cyl(.2, .87, (0, 0, 0), CORE, r, .01, v=20); cyl(.15, .88, (0, 0, 0), DARK, r, .0, v=16)
    e = box((.42, .03, .62), (.42, -.36, -.18), PULP, r, .01); e.rotation_euler = (0, 0, .75)
    return r, Face(r, -.06, -.53, .06, 1.1)
def blob(m, k, ink=None):
    r = empty(); ball(.2 * k, (0, 0, 0), m, r, seg=12)
    for q in range(5): ball(.11 * k, (math.cos(q * 1.257) * .15 * k, .02, math.sin(q * 1.257) * .15 * k), m, r, seg=8)
    return r, Face(r, 0, -.19 * k, .03 * k, .62 * k, ink, False) if ink else None

# 改札（同じ物を2台）
def gate(x):
    r = empty((x, 0, 0)); [box((.3, 2.6, 4.5), (s * 1.75, .6, 2.25), BODY, r, .1) for s in (-1, 1)]
    box((3.6, .2, 4.5), (0, 1.8, 2.25), mat("33456B", .7), r); box((3.6, 2.6, .25), (0, .6, .12), BODY, r)
    for s in (-1, 1): box((1.5, 2.6, .35), (s * 1.05, .6, 4.45), TEAL, r, .08)
    box((.75, 2.6, .3), (0, .6, 4.32), DARK, r, .03)
    p = empty((0, 0, 0), r); box((3.3, .2, 4.05), (0, -.68, 2.25), BODY, p, .08); box((3.3, .06, .5), (0, -.79, .75), TEAL, p, .04)
    box((1.9, .08, .16), (0, -.8, 3.9), ORG, p, .04); f = Face(p, 0, -.82, 2.7, 2.4)
    for s in (-1, 1): box((1.0, .16, 1.15), (s * 2.42, .5, 2.0), ORG, r, .1)
    box((1.25, .16, 1.25), (-2.3, 1.5, 6.1), mat("2F6BE0", .4), r, .12); text("駅", .85, (-2.3, 1.38, 6.1), WHITE, r)
    for s in (-1, 1): box((.08, .08, 5), (-2.3 + s * .4, 1.5, 9.2), STEEL, r)
    return p, f
GP, GF = zip(gate(0), gate(6 * G))
SL = [((-1.45, 3.55), (.75, 2.95)), ((1.45, 2.65), (-.75, 2.05))]
for a, b in SL:
    for y in (0,): o = box((math.dist(a, b), 1.5, .1), ((a[0] + b[0]) / 2, .5, (a[1] + b[1]) / 2), ORG, bevel=.03); o.rotation_euler = (0, math.atan2(a[1] - b[1], b[0] - a[0]), 0)
box((3.0, .1, .5), (0, -.4, .5), TEAL, bevel=.04)
HERO, HF = ticket(); H2, H2F = ticket()                  # 最初の切符と、最後の改札の切符
TPM, TPF = roll(k=1.35)                                 # 一瞬だけ変身した姿
FALL = [ticket() for _ in range(9)]

# 裏面
BIG, BF = ticket(back=True); BIG.scale = (3.1,) * 3
DS = []
for i in range(16):
    a = i * 2.4; rad = .2 + .021 * i
    b, f = blob(DUST, 1 + .3 * (i % 3), WHITE if i % 3 == 0 else None)
    q = 1 if i % 2 else -1; DS.append((b, f, (q * (1.22 + .62 * ((i * .37) % 1)), -1.15 + 2.3 * (i // 2) / 7)))

# 工場：水そうで分ける
X2 = 2 * G
box((4.6, .15, 3.2), (X2, 1.3, 4.3), WATER); box((4.9, 1.8, .22), (X2, .5, 2.62), STEEL, bevel=.05)
for s in (-1, 1):
    box((.22, 1.8, 3.6), (X2 + s * 2.4, .5, 4.4), STEEL, bevel=.05)
    o = box((1.0, 1.0, .12), (X2 + s * 1.75, .3, 2.3), STEEL); o.rotation_euler = (0, s * .3, 0)
    m = DARK if s < 0 else WH2
    box((1.9, 1.5, .12), (X2 + s * 1.45, .1, .1), m); [box((.12, 1.5, 1.1), (X2 + s * 1.45 + q * .9, .1, .55), m) for q in (-1, 1)]; box((1.9, .12, .7), (X2 + s * 1.45, -.6, .4), m)
PROP = empty((X2, .5, 3.0)); cyl(.16, .6, (0, 0, -.1), DARK, PROP); [setattr(box((1.7, .28, .08), (0, 0, .1), ORG, PROP, .03), "rotation_euler", (0, .15, q * math.pi / 2)) for q in (0, 1)]
MF = Face(None, X2, -.45, 2.05, 1.5); box((1.7, .3, 1.0), (X2, -.2, 2.0), TEAL, bevel=.12)
IN5 = [ticket() for _ in range(5)]
DD = [blob(DUST, 1.25, WHITE if i % 3 == 0 else None) for i in range(12)]
PP = [blob(PULP, 1.4, EYE if i % 3 == 0 else None) for i in range(14)]

# 山積み
X3 = 3 * G
box((5.9, 1.9, .3), (X3, .2, 1.15), TEAL, bevel=.1); box((3.0, 1.2, .95), (X3, .2, .5), BODY, bevel=.1)
box((2.1, .1, .66), (X3, -.42, .52), DARK, bevel=.05); T47 = text("47トン", .5, (X3, -.5, .52), mat("8CFF9E", .4, emit=1.2))
PILE = []
for lv, n in enumerate((5, 4, 3, 2, 1)):
    for j in range(n): r, f = roll(k=.98); PILE.append((r, f, (X3 + (j - (n - 1) / 2) * 1.13, .1 + .05 * (j % 2), 1.73 + lv * .85)))

# 循環
X4 = 4 * G; CY = empty((X4, .3, 3.5)); GRN = mat("18A558", .4, coat=.4)
for q in range(3):
    a0 = q * 2 * math.pi / 3 + .42; pts = [(math.cos(a0 + k * .06) * 2.05, 0, math.sin(a0 + k * .06) * 2.05) for k in range(19)]
    line([(-x, y, z) for x, y, z in pts], .13, GRN, CY)
    x, _, z = pts[-1]; a = a0 + 18 * .06
    h = prism([(-.38, 0), (.38, 0), (0, .55)], .3, (-x, 0, z), GRN, CY, .04); h.rotation_euler = (0, -(a - 0) , 0)
C1_, C1F = ticket(); C2_, C2F = blob(PULP, 2.6, EYE); C3_, C3F = roll(k=1.05)
BIN = empty((X4, .2, 3.35)); cyl(.62, 1.25, (0, 0, 0), mat("7D8AA5", .4, coat=.3), BIN, .06); cyl(.7, .16, (0, 0, .7), mat("5D6A86", .4), BIN, .05); BNF = Face(BIN, 0, -.62, .05, 1.35)

# 駅のトイレ
X5 = 5 * G
for i in range(-6, 7): box((.03, .02, 12), (X5 + i, 6.33, 5), WH2, bevel=0)
for j in range(11): box((12, .02, .03), (X5, 6.33, j + .6), WH2, bevel=0)
box((2.3, .8, 2.0), (X5 - 1.3, 2.0, 2.9), WH2, bevel=.2); ball(1.15, (X5 - 1.3, .5, 1.5), WH2, scale=(1, 1.15, .75)); cyl(.62, 1.3, (X5 - 1.3, .8, .65), WH2, bevel=.1)
o = cyl(1.12, .16, (X5 - 1.3, .45, 2.12), mat("D9F1FF", .3, coat=.6), bevel=.06); o.scale = (1, 1.12, 1); WC = Face(None, X5 - 1.3, 1.55, 3.05, 2.0)
SHELF = box((2.0, 1.2, .16), (X5 + 1.65, .5, 2.6), mat("C98B5A", .5)); 
for s in (-1, 1): box((.12, .8, .5), (X5 + 1.65 + s * .7, .7, 2.3), mat("A9713F", .5))
LAST, LF = roll(k=1.75); SHEET = box((.7, .03, 1), (0, 0, -.5), PULP, empty((X5 + 2.25, -.32, 2.75)), .01)

RIG = empty(); n0 = set(sc.collection.objects)
area((-5, -8, 13), (0, 1, 2), 5, 860, (1, .95, .87)); area((6, -9, 6), (0, 1, 3), 5, 430, (.86, .93, 1)); area((0, -4, 3), (0, 1.5, 2), 4, 45, (1, .95, .9))
for o in set(sc.collection.objects) - n0: o.parent = RIG

# ---------- 進行 ----------
c = lambda i, z=3.5, d=12.8, up=1.0, dx=0: ((i * G + dx, 0, z), (i * G + dx, -d, z + up))
MORPH, UNM = S[0] + D[0] * .5, S[0] + D[0] * .83; DROP = S[1] + .1; OPEN = S[1] + .15
TURN = S[2] + D[2] * .12; SPLIT = S[3] + D[3] * .4; TAKE = S[3] + D[3] * .7; PAST = END - 1.05
MOVES = [(S[1] - .1, .6, c(0, 2.6, 11.2)), (S[2] - .45, .7, c(1, 3.5, 11.5)), (S[3] - .4, .7, c(2, 3.2, 12.2, 1.4)), (S[4] - .4, .7, c(3, 2.8, 13.0)), (S[5] - .4, .7, c(4, 3.4, 12.6)),
         (S[6] - .4, .7, c(5, 3.1, 12.4, 1.2, .22)), (PAST, .9, c(6))]
FT = [S[1] + .75 + i * .2 for i in range(9)]; LANDT = [S[4] + .02 + i * .19 for i in range(15)]; FULL = LANDT[-1] + .3
json.dump(dict(morph=MORPH, unm=UNM, drop=DROP, fall=FT, turn=TURN, split=SPLIT, take=TAKE, land=LANDT, full=FULL, past=PAST), open(f"{W}/events.json", "w"))
SLIDE = [(0, 4.5), (-.6, 3.75), (.9, 3.3), (1.0, 2.85), (-.95, 2.3), (-.9, 1.6)]
rnd = [(random.random(), random.random(), random.random()) for _ in range(40)]
def slide(o, u, i):
    """改札の中をすべり落ちて、箱にたまる"""
    x, z = along(SLIDE, u); L = length(SLIDE); rot = .28 if .9 < u < 2.6 else -.28 if u > 3.1 else 0; y = .0
    if u > L:
        k = ease(u, L, 1.3); col, row = i % 3, i // 3; tx, tz = -.85 + col * .85 + .1 * row, .78 + row * .36; x += (tx - x) * k; z += (tz - z) * k; y = .55 - .24 * (2 - row) * 0 - .22 * row; rot = -.28 + (.28 + (rnd[i][0] - .5) * .5) * k
    o.location = (x, y, z); o.rotation_euler = (0, rot, 0); o.scale = (.8,) * 3

def update(t):
    look(*cams(t, c(0), MOVES)); RIG.location.x = cam.location.x; le = t - END; p = t if t < END / 2 else le
    for f in GF: f.set(t if t < END / 2 else le + 26, ph=1)
    GP[0].location.z = -4.8 * ease(t, OPEN, .45)
    # 主役の切符
    base = lambda q: (0, -.1, 5.55 + .12 * math.sin(q * 6))
    m1, m2 = ease(t, MORPH - .25, .3), ease(t, UNM - .1, .3); tp = MORPH <= t < UNM
    if t < DROP:
        HERO.location = base(t) if not tp else HIDE; HERO.scale = (1.85,) * 3; HERO.rotation_euler = (0, .08 * math.sin(t * 5), 2 * math.pi * m1 + (2 * math.pi * m2 if m2 else 0))
    else:
        HERO.scale = (1.0,) * 3; e = (t - DROP) / .28
        if e < 1: HERO.location = (0, -.05, 5.45 + .5 * math.sin(math.pi * e) - .95 * e * e); HERO.scale = (1.85 - 1.05 * e,) * 3; HERO.rotation_euler = (0, 0, 0)
        else: slide(HERO, (t - DROP - .28) * 4.6, 0)
    TPM.location = (0, -.1, 5.75 + .1 * abs(math.sin(t * 9))) if tp else HIDE; TPM.scale = (1.65 * back(t, MORPH, .25),) * 3; TPM.rotation_euler = (0, 0, 5 * (1 - ease(t, MORPH, .35))); TPF.set(t)
    H2.location = tuple(a + b for a, b in zip((6 * G, 0, 0), base(le))); H2.scale = (1.85,) * 3; H2.rotation_euler = (0, .08 * math.sin(le * 5), 0)
    for f in HF + H2F: f.set(t if t < END / 2 else le + 26)
    for i, (r, f) in enumerate(FALL):
        if t > FT[i]: slide(r, (t - FT[i]) * 4.6, i + 1 if i < 8 else 8); f[0].set(t, ph=i)
        else: r.location = HIDE
    if t > FT[8]: FALL[8][0].location.y -= .2; FALL[8][0].location.x += .3
    # 裏面
    q = ease(t, TURN, .55); no = S[2] + D[2] * .52; sh = math.sin(t * 40) * .05 if no < t < no + .45 else 0
    BIG.location = (G + sh, 0, 3.6 + .1 * math.sin(t * 4)); BIG.rotation_euler = (0, .05 * math.sin(t * 3), math.pi * q); BF[0].set(t); BF[1].set(t, True)
    for i, (b, f, (x, z)) in enumerate(DS):
        a = back(t, TURN + .4 + i * .035, .25) if t > TURN + .4 + i * .035 else .01
        b.scale = (max(.01, a) * .95,) * 3; b.location = (G + x + sh, -.35, 3.6 + z + .06 * math.sin(t * 9 + i)) if a > .02 else HIDE
        if f: f.set(t, ph=i)
    # 工場
    PROP.rotation_euler = (0, 0, t * 9); MF.set(t, ph=1)
    def swirl(i, sp=2.6): a = t * sp + i * 2.4; r = .5 + 1.35 * rnd[i][0]; return Vector((X2 + r * math.cos(a), .2 + .45 * math.sin(a), 3.35 + 1.9 * rnd[i][1] + .15 * math.sin(t * 5 + i)))
    for i, (r, f) in enumerate(IN5):
        a = S[3] - .15 + i * .14; e = cl((t - a) / .45); g = ease(t, SPLIT - .15 + i * .03, .3)
        r.location = Vector((X2 + (i - 2) * .55, .2, 8.6)).lerp(swirl(i), e * e) if t > a and g < 1 else HIDE
        r.scale = (max(.01, .85 * (1 - g)),) * 3; r.rotation_euler = (0, t * 2 + i, .3 * math.sin(t * 4 + i)); f[0].set(t, ph=i)
    for grp, s, t1 in ((DD, -1, SPLIT + .35), (PP, 1, TAKE)):
        for i, (r, f) in enumerate(grp):
            k = i + (0 if s < 0 else 14); a = t1 + i * .06; A_ = swirl(k)
            B_ = Vector((X2 + s * 2.0, .0, 2.75)); C_ = Vector((X2 + s * (1.0 + .3 * (i % 4)), -.25 + .2 * (i % 2), .42 + .32 * (i // 4)))
            if t < a: v = A_
            elif t < a + .3: v = A_.lerp(B_, ease(t, a, .3))
            else: e = cl((t - a - .3) / .3); v = B_.lerp(C_, e) + Vector((0, 0, .3 * math.sin(math.pi * e)))
            r.location = v if t > SPLIT else HIDE; r.scale = (max(.01, ease(t, SPLIT, .3)),) * 3
            if f: f.set(t, s < 0, i)
    # 山積み
    for i, (r, f, v) in enumerate(PILE):
        e = cl((t - LANDT[i]) / .3); z = v[2] + 7 * (1 - e * e); sq = dip(t, LANDT[i] + .3)
        r.location = (v[0], v[1], z + (hop(t, FULL + .15 + (i % 5) * .05, .35, .18) if t > FULL else 0)) if t > LANDT[i] else HIDE; r.scale = (.98 * (1 + .15 * sq), .98, .98 * (1 - .2 * sq)); f.set(t, ph=i * .4)
    T47.scale = (max(.01, back(t, FULL, .3) if t > FULL else .01),) * 3
    # 循環
    w = t * 1.5; CY.rotation_euler = (0, w, 0)
    for j, r in enumerate((C1_, C3_, C2_)):
        a = w - j * 2 * math.pi / 3 + 1.9; r.location = (X4 + 2.05 * math.cos(-a), -.25, 3.5 + 2.05 * math.sin(-a))
        r.rotation_euler = (0, .1 * math.sin(t * 5 + j), 0)
    C1F[0].set(t); C2F.set(t, ph=1); C3F.set(t, ph=2); bad = t < S[5] + D[5] * .5; BNF.set(t, False); BIN.location.z = 3.35 + hop(t, S[5] + D[5] * .5, .4, .25); BIN.rotation_euler = (0, .05 * math.sin(t * 6), 0)
    # トイレ
    d = S[6] - .05; e = cl((t - d) / .35); LAST.location = (X5 + 1.65, .3, 3.42 + 6 * (1 - e * e) + hop(t, d + .35, .35, .35) + hop(t, d + 1.4, .35, .25) + hop(t, d + 2.6, .35, .25)) if t > d else HIDE
    LAST.rotation_euler = (0, .06 * math.sin(t * 6), 0); LF.set(t, ph=1); WC.set(t, ph=2); SHEET.parent.scale = (1, 1, max(.01, 1.5 * ease(t, d + .5, .6)))
def dip(t, a): return max(0, math.sin(math.pi * cl((t - a) / .22)))

run(update, dict(dbin=(X2 - 1.45, -.6, .4), pbin=(X2 + 1.45, -.6, .4), box=(0, -.4, 1.3), roll=(X5 + 1.65, 0, 4.4)))
