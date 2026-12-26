"""うわさくん（吹き出し）が、電車 → 家 → 美容室と渡るたびに大きく怖くなり、信用金庫に行列ができる"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../common"))
from kit import *

sun((.7, .2, .55), 3.0); paint = sky(); mixc = lambda a, b, k: mix(srgb(a), srgb(b), k)
W_, RED, BLU, YEL = mat("FFFFFF", .4), mat("FF4D5E", .4), mat("3A86FF", .4), mat("FFC93A", .4)
CLO = ["3A86FF", "FF7F11", "2EC4B6", "8338EC", "FF5A7A", "7BC950", "FFB400", "5B7BA8"]; HAIR = ["2B2320", "5B3A29", "3B2A20", "8A8A92"]

def bubble(cols, parent=None, k=1):
    """吹き出しくん。cols の数だけ色ちがいを作り、怖さに応じて切り替える。中心が原点"""
    r = empty(parent=parent); vs = []
    for i, c in enumerate(cols):
        m = mat(c, .35, coat=.4); g = empty(parent=r)
        box((2.1, .7, 1.5), (0, 0, 0), m, g, .3); prism([(-.55, -.6), (.05, -.6), (-.62, -1.2)], .4, (0, 0, 0), m, g, .06)
        if i >= 2:      # 怒ったまゆ・ツノ
            for q in (-1, 1):
                line([(q * .62, -.42, .52), (q * .2, -.42, .3)], .05, EYE, g)
                prism([(-.17, 0), (.17, 0), (q * .16, .5)], .3, (q * .68, 0, .66), m, g, .05)
        f = Face(g, 0, -.36, .06, 1.45, cheeks=i < 2); vs.append((g, f))
    return r, vs
def lvl(b, n, t, on=True):
    for i, (g, f) in enumerate(b[1]):
        for o in g.children_recursive: o.hide_render = not (on and i == n)
        if on and i == n: f.set(t, n >= 2)

def ground(x, col): r = empty((x, 0, 0)); box((200, 200, .4), (0, 50, -.2), mat(col, .9), r, 0); return r
def tree(x, y, k, parent): cyl(.12 * k, .8 * k, (x, y, .4 * k), mat("8A5A3C", .8), parent, v=12); ball(.55 * k, (x, y, 1.2 * k), mat("4DAF5B", .9), parent, (1, 1, 1.1), 16)
def bank(parent, loc, k):
    r = empty(loc, parent); r.scale = (k,) * 3; w, c = mat("FFF1D6", .6), mat("E7C99A", .6)
    box((5.2, 2.6, .3), (0, 0, .15), c, r); box((4.6, 2.2, 2.9), (0, .15, 1.7), w, r)
    for x in (-2, -1.05, 1.05, 2): cyl(.2, 2.3, (x, -1.05, 1.45), W_, r, .03); box((.52, .52, .14), (x, -1.05, 2.6), c, r)
    box((5.2, 2.6, .55), (0, 0, 2.95), mat("2E7D6B", .5), r); prism([(-2.75, 0), (2.75, 0), (0, 1.15)], 2.6, (0, 0, 3.25), mat("3FA38C", .5), r, .06)
    text("信用金庫", .5, (0, -1.33, 2.94), W_, r); cyl(.3, .1, (0, -1.35, 3.66), YEL, r, .02, (math.pi / 2, 0, 0)); text("¥", .36, (0, -1.42, 3.66), mat("8A5A00", .5), r)
    box((1.3, .1, 1.05), (0, -.98, .82), mat("6FB7E8", .3, coat=.5), r); box((.05, .12, 1.05), (0, -1.0, .82), W_, r)
    return r, Face(r, 0, -1.0, 1.95, 1.7)

# ---------- A：信用金庫の前（行列・解決・ループ） ----------
A0 = ground(0, "9BD88B"); BK, BF = bank(A0, (0, 5.5, 0), 1.35)
box((60, 3.6, .04), (0, -5.2, .02), mat("8C93A3", .8), A0, 0); [box((1.2, .16, .02), (i * 2.4 - 14, -5.2, .05), W_, A0, 0) for i in range(13)]
box((3, 7.2, .04), (0, .2, .02), mat("E9DFC8", .8), A0, 0)
for x, y, w, h, c in ((-7, 9, 4, 4, "FFB3A0"), (7, 9.5, 4, 5, "B7CDF2"), (-11, 13, 4, 6.5, "F5DD90"), (11, 13, 4, 7, "D7C2F0"), (-4.2, 17, 4, 7.5, "BFE3D0"), (4.4, 17, 4, 7, "FFD2B0")):
    box((w, 3, h), (x, y, h / 2), mat(c, .7), A0, .08)
    for i in (-1, 0, 1):
        for j in range(int(h / 1.3)): box((.6, .08, .6), (x + i * 1.15, y - 1.52, .9 + j * 1.25), mat("EAF6FF", .3, coat=.4), A0, .02)
for x, y in ((-4.4, 1.6), (4.4, 1.8), (-4.8, -2.4), (4.9, -2.2)): tree(x, y, 1.5, A0)
RUM = bubble(["FFFFFF", "FFD65A", "FF8A3A", "C81E3A"], A0)
FACT = bubble(["6EC1FF"], A0)
# 行列：入口からS字に並ぶ
QP = [(.0, 3.1)] + [(x, 1.7) for x in (0, 1.05, 2.1, 3.1)] + [(3.3, .2)] + [(x, -1.1) for x in (2.6, 1.55, .5, -.55, -1.6, -2.6)] + [(-3.3, -2.3)] + [(x, -3.5) for x in (-2.6, -1.5, -.4, .7, 1.8, 2.9)]
CROWD = [Person(CLO[(i * 3) % 8], HAIR[i % 4], long=i % 3 == 1, parent=A0) for i in range(len(QP))]

# ---------- B：電車の中 ----------
B0 = empty((300, 0, 0)); box((14, 10, .3), (0, 0, -.15), mat("C9B79C", .6), B0, 0); IV = mat("F6EFD9", .6)
box((14, .3, 1.7), (0, 2.6, .85), IV, B0, 0); box((14, .3, 1.5), (0, 2.6, 5.1), IV, B0, 0).visible_shadow = False; box((14, 16, .2), (0, -5, 5.9), W_, B0, 0).visible_shadow = False
for x in (-6.6, -2.2, 2.2, 6.6): box((.7, .34, 3), (x, 2.6, 3), IV, B0, .06)
box((9.6, 1.3, .75), (0, 1.75, .38), mat("2E8B6F", .8), B0, .12); box((9.6, .4, 1.3), (0, 2.3, 1.2), mat("35A583", .8), B0, .15)
line([(-7, .9, 4.9), (7, .9, 4.9)], .05, mat("C8CDD6", .2, 1), B0); SW = []
for i in range(7):
    e = empty((-3.9 + i * 1.3, .9, 4.9), B0); SW.append(e); box((.07, .03, .6), (0, 0, -.3), W_, e, 0)
    line([(.2 * math.cos(a * math.pi / 8), 0, -.78 + .2 * math.sin(a * math.pi / 8)) for a in range(17)], .04, W_, e)
OUTS = empty((0, 0, 0), B0); box((60, .1, 5), (0, 14, .5), mat("8ED07D", .9), B0, 0)
for i in range(16): x = i * 3; (tree(x, 10 + i % 3, 2.0 + i % 2 * .5, OUTS) if i % 4 else box((2.4, 2, 3.4), (x, 11, 1.7), mat(["FFB3A0", "F5DD90", "B7CDF2", "D7C2F0"][i // 4], .7), OUTS))
G1 = Person("26345C", "2B2320", long=True, parent=B0, skirt="1B2544"); G2 = Person("26345C", "5B3A29", long=True, parent=B0, skirt="1B2544")
for g in (G1, G2): prism([(-.2, .1), (.2, .1), (.05, -.02), (.2, -.16), (-.2, -.16), (-.05, -.02)], .1, (0, -.5, .92), RED, g.b, .02)
RB = bubble(["FFFFFF"], B0)
# 想像の中の強盗
TH = empty((0, 0, 0), B0); ball(1, (0, .5, 0), W_, TH, (1.75, .25, 1.35), 32); [ball(r, (x, .4, z), W_, TH) for x, z, r in ((-1.0, -1.45, .2), (-1.3, -1.85, .12))]
ROB = Person("3A3A44", "22222A", parent=TH); box((.92, .5, .26), (0, -.24, 1.45), EYE, ROB.b, .1)
for q in (-1, 1): ball(.12, (q * .21, -.52, 1.45), W_, ROB.b, (1, .4, 1)); ball(.06, (q * .21, -.575, 1.45), EYE, ROB.b, (1, .4, 1))
for e in ROB.f.eyes: e.location = (0, .3, 1.45)
ball(.42, (.8, -.2, .5), mat("D8B26A", .8), ROB.b, (1, .9, 1.1)); text("¥", .45, (.8, -.62, .5), EYE, ROB.b)

# ---------- C：うわさの通り道（電車→家→美容室） ----------
C0 = ground(600, "A9DFA0"); ISL = [(-1.9, -3.2), (2.0, .4), (-1.8, 4.2), (1.2, 8.6)]
line([(x, y, .03) for x, y in ISL], .16, mat("FFF6DC", .8), C0)
tr = empty((*ISL[0], 0), C0); box((3.4, 1.4, 1.5), (-.3, .9, .95), mat("FF8A3A", .4, coat=.4), tr, .2); box((3.42, 1.42, .3), (-.3, .9, .62), W_, tr, 0); [box((.55, .1, .5), (-1.5 + i * .8, .2, 1.25), mat("BFE8FF", .2, coat=.5), tr, .05) for i in range(4)]
[cyl(.2, 1.5, (-1.4 + i * 1.1, .9, .2), EYE, tr, .02, (math.pi / 2, 0, 0), 20) for i in range(3)]
hs = empty((*ISL[1], 0), C0); box((2, 1.6, 1.5), (.3, 1.3, .75), mat("FFF1D6", .7), hs); prism([(-1.35, 0), (1.35, 0), (0, 1.1)], 2, (.3, 1.3, 1.45), mat("E4573D", .6), hs, .05); box((.5, .1, .85), (.3, .46, .45), mat("8A5A3C", .6), hs); [box((.42, .1, .42), (.3 + q * .65, .47, .95), mat("BFE8FF", .2, coat=.5), hs) for q in (-1, 1)]
sl = empty((*ISL[2], 0), C0); box((2.3, 1.6, 1.9), (-.2, 1.3, .95), mat("FFC2D4", .7), sl); box((2.5, 1.8, .2), (-.2, 1.3, 1.95), W_, sl); box((1.9, .12, .5), (-.2, .42, 1.62), mat("FF5A8A", .5), sl); text("美容室", .4, (-.2, .34, 1.62), W_, sl); box((.7, .1, 1.0), (-.6, .46, .5), mat("BFE8FF", .2, coat=.5), sl)
PO = empty((1.2, .5, 0), sl); cyl(.13, 1.3, (0, 0, .85), W_, PO, .02); STR = [box((.275, .275, .1), (0, 0, .35 + i * .33), (RED, BLU)[i % 2], PO, .02) for i in range(4)]
CP = [Person("FFB400", "8A8A92", long=True, parent=C0), Person("FF5A7A", "5B3A29", long=True, parent=C0)]
for x, y, k in ((-4.4, 1, 1.6), (4.3, -2.6, 1.6), (4.6, 5, 1.7), (-4.6, 8, 1.8), (-1.6, 10, 1.6), (4.4, 11, 2)): tree(x, y, k, C0)
for i in range(14): x, y = random.uniform(-9, 9), random.uniform(12, 24); h = random.uniform(1.5, 4); box((1.8, 1.8, h), (x, y, h / 2), mat(["FFB3A0", "F5DD90", "B7CDF2", "D7C2F0"][i % 4], .7), C0, .06)
RC = bubble(["FFFFFF", "FFD65A", "FF8A3A", "C81E3A"], C0)

# ---------- 時間割 ----------
CUT = [S[1] - .16, S[3] - .16, S[5] - .16]; STG = [A0, B0, C0, A0]; now = [None]
Q0 = S[0] + D[0] * .22; CLR = CUT[0]
JOKE = S[2] + .1; ROBT = S[2] + D[2] * .42
H1, H2, H3 = S[3] + D[3] * .22, S[3] + D[3] * .52, S[4] + .1; BIG = S[4] + D[4] * .42
RUN = S[5] + D[5] * .3; RACE = S[6]; SAY = S[6] + D[6] * .52; HOME = S[6] + D[6] * .72
json.dump(dict(q0=Q0, cut=CUT, joke=JOKE, rob=ROBT, hops=[H1, H2, H3], big=BIG, run=RUN, race=RACE, say=SAY, home=HOME, n=len(QP)), open(f"{W}/events.json", "w"))
CA = ((0, 1.6, 2.6), (-1.2, -14.5, 5.2)); CQ = ((0, 1.2, 1.3), (-2.2, -16.5, 13.5)); CR = ((0, 2.4, 2.2), (1.6, -18.5, 8.5))
TINY = (1.7, -2.6, 1.0)

def rum(t):
    """Aでのうわさくん：(位置, 大きさ, 色, 出す)"""
    if t < CUT[0]: g = ease(t, Q0, .5); return (TINY[0], TINY[1], TINY[2] + .16 * abs(math.sin(t * math.pi / .5))), .62 * (1 - g), 0, g < .98
    if t < RACE: return (0, 7.4, 8.0 + .15 * math.sin(t * 5)), 1.75 + .12 * math.sin(t * 9), 3, True
    e = ease(t, RACE - .1, .6); z = ease(t, SAY + .15, .8); h = ease(t, HOME + .1, .7)
    x = -2.0 + 4.2 * ease(t, RACE + .5, D[6] * .34); p = mix((0, 7.4, 8.0), (x, -5.3, 1.35 + .5 * abs(math.sin(t * 9))), e)
    p = mix(p, (TINY[0], TINY[1], TINY[2] + .16 * abs(math.sin((t - END) * math.pi / .5))), z)
    k = 1.75 - .95 * e; k = k + (.62 - k) * z; return p, k, 3 if z < .35 else 1 if z < .75 else 0, True

def update(t):
    n = sum(t >= c for c in CUT); s = STG[n]
    if now[0] is not s:
        for q in (A0, B0, C0): show(q, q is s)
        now[0] = s
    if s is A0:
        look(*(cams(t, CA, [(Q0 - .1, 1.0, CQ)]) if n == 0 else cams(t, CR, [(S[5] + .3, D[5], ((0, 1.6, 2.6), (-1.6, -19, 12))), (RACE - .15, .7, ((0, -1.0, 2.2), (0, -18.5, 7.2))), (SAY - .1, .8, CA)])))
        dark = 0 if n == 0 else 1 - ease(t, SAY, .8); paint(mixc("4DB2F7", "5A2A52", dark), mixc("E2F5FF", "F09A7A", dark))
        p, k, l, on = rum(t); RUM[0].location = p; RUM[0].scale = (k,) * 3; RUM[0].rotation_euler = (-.12, .06 * math.sin(t * 12) * (l > 1), 0); lvl(RUM, l, t, on)
        # 事実くん：ゆっくり追いかけ、最後に大きくなって街を落ち着かせる
        fo = n and t > RACE; e = ease(t, SAY, .5); h = ease(t, HOME + .35, .5)
        x = -2.5 + .7 * cl((t - RACE) / (SAY - RACE)); FACT[0].location = mix((x, -6.4, .95 + .08 * abs(math.sin(t * 5))), (0, 1.2, 6.0 + .1 * math.sin(t * 5)), e) if fo else HIDE
        FACT[0].scale = (max(.01, (.55 + 1.15 * e) * (1 - h) * back(t, RACE + .1, .35)),) * 3; lvl(FACT, 0, t, bool(fo) and h < .99)
        cal = n and t > SAY; sadb = n and not cal
        BK.scale = (1.35 * (1 + .012 * math.sin(t * 40) * bool(sadb)), 1.35, 1.35 * (1 + .03 * abs(math.sin(t * 6)) * bool(cal and t < HOME))); BF.set(t, bool(sadb) or Q0 + .5 < t < CUT[0])
        for i, (c, (x, y)) in enumerate(zip(CROWD, QP)):
            a = Q0 + .12 + i * .075
            if n == 0: g = back(t, a, .25); c.set(t, (x, y, hop(t, a, .3, .5)) if t > a else HIDE, math.pi if i % 4 else .3, .25, i % 3 == 0, max(.01, .82 * g))
            else:
                q = -1 if i % 2 else 1; r0 = RUN - .45 + i * .085; e = ease(t, r0, .95); st = (q * 9.5, y - 3, 0); w = 1 if 0 < e < 1 else .2
                pos = mix(st, (x, y, 0), e); rot = math.atan2(x - st[0], -(y - st[1])) if e < .97 else math.pi if i % 4 else .3; sad = True
                b = SAY + .55 + i * .03; o = ease(t, b, .95)
                if t > SAY + .2: sad = False; rot = .2 * math.sin(i); w = 0
                if o > 0: pos = mix((x, y, 0), (q * 9.5, y, 0), o); rot = q * math.pi / 2; w = 1
                if t < r0 or o >= 1: pos = HIDE
                c.set(t, pos, rot, w, sad, .82, -.18 if w == 1 and sad else 0)
    elif s is B0:
        jig = .03 * abs(math.sin(t * 9)); paint(srgb("6CC4FA"), srgb("DFF4FF")); OUTS.location.x = -24 - (t * 7) % 12
        for i, e in enumerate(SW): e.rotation_euler = (0, .12 * math.sin(t * 3 + i * .15), 0)
        talk = lambda a, b: abs(math.sin(t * 10)) * .1 * (a < t < b)
        G1.set(t, (-1.05, .75, .35 + jig + talk(S[1] + D[1] * .4, S[2] + D[2])), .45, k=1.25); G2.set(t, (1.15, .75, .35 + jig + hop(t, S[2] + D[2] * .3, .35, .25)), -.45, 0, S[2] + D[2] * .1 < t < S[2] + D[2] * .55, 1.25)
        g = back(t, JOKE, .35); on = t > JOKE; RB[0].location = (300 - 300 + .1, -.2, 3.85 + .06 * math.sin(t * 6)); RB[0].scale = (max(.01, .62 * g),) * 3
        e = ease(t, ROBT - .1, .35); RB[0].location.x -= 1.35 * e; RB[0].location.z -= .1 * e; lvl(RB, 0, t, on)
        g = back(t, ROBT, .35) if t > ROBT else 0; TH.location = (1.2, .3, 4.35) if g else HIDE; TH.scale = (max(.01, .95 * g),) * 3
        ROB.set(t, (-.1, -.1, -1.0 + .08 * abs(math.sin(t * 8))), .15 * math.sin(t * 8), 1, k=.95)
        look(*cams(t, ((300, 1, 2.4), (301.6, -11.5, 3.6)), [(S[1] + .2, D[1], ((300, 1, 2.3), (299.6, -9.6, 3.0))), (S[2] - .1, .8, ((300.05, .5, 2.85), (300, -10.6, 3.1)))]))
    else:
        P = [(-1.4, -4.0), (1.3, -.2), (-1.2, 3.5), (.6, 8.6)]; hs_ = [H1, H2, H3]; g = [ease(t, h, .55) for h in hs_]; i = sum(x > 0 for x in g); K = [.6, .95, 1.3, 1.65]
        if i == 0: p, k, l = P[0], K[0], 0
        else: e = g[i - 1]; p = mix(P[i - 1], P[i], e); k = K[i - 1] + (K[i] - K[i - 1]) * e; l = i if e > .5 else i - 1
        arc = sum(2.2 * math.sin(math.pi * x) for x in g if 0 < x < 1); b = back(t, BIG, .5) if t > BIG else 0; k += 1.35 * b
        RC[0].location = (p[0] * (1 - b), p[1], 1.25 * k + arc + .12 * abs(math.sin(t * 7)) + 1.5 * b); RC[0].scale = (k,) * 3; RC[0].rotation_euler = (-.2, .05 * math.sin(t * 14) * (l > 1), 0); lvl(RC, l, t)
        tr.location.z = hop(t, H1, .4, .3); hs.location.z = hop(t, H1 + .5, .4, .4); sl.location.z = hop(t, H2 + .5, .4, .4)
        for q, o in enumerate(STR): o.location.z = .3 + (q * .33 + t * .6) % 1.2
        CP[0].set(t, (2.9, -.35, hop(t, H1 + .55, .4, .4)), -.5, 0, t > H1 + .5); CP[1].set(t, (-3.0, 3.4, hop(t, H2 + .55, .4, .4)), .5, 0, t > H2 + .5)
        d = ease(t, H2, 1.8); paint(mixc("4DB2F7", "5A2A52", d), mixc("E2F5FF", "F09A7A", d))
        look(*cams(t, ((599.6, -2.6, 1.2), (599, -13.5, 6.8)), [(H1, .7, ((600.5, .2, 1.4), (600, -11.8, 7.6))), (H2, .7, ((599.6, 3.6, 1.7), (599.8, -8.8, 8.2))), (H3, .8, ((600, 8.6, 3.6), (600, -6.5, 7.4)))]))

run(update, dict(rum=lambda t: rum(t)[0], fact=lambda t: FACT[0].location[:], bank=(0, 4, 5.9), house=(602.3, 1.5, 3.1), salon=(598, 5.5, 2.7), train=(598, -2.4, 2.4)))
