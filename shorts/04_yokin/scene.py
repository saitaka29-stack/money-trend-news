"""預金の金利：貯金箱のブタと銀行を、漫画のコマで見せる"""
import os, sys
H = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [H, os.path.join(H, "../common")]
from toon import *
box_ = box
from panels import *

def coin(p=None, r=.34):
    o = empty((0, 0, 0), p); THICK[0] = .045; cyl(r, .13, (0, 0, 0), GOLD, o, .025, (math.pi / 2, 0, 0), 28); THICK[0] = .05
    text("円", r * 1.15, (0, -.09, 0), FLAT, o); return o
def bundle(p=None):
    o = empty((0, 0, 0), p); box_((2.3, 1.0, .62), (0, 0, 0), WHT, o, .04)
    for z in (-.16, -.03, .1, .22): line([(-1.12, -.51, z), (1.12, -.51, z)], .008, FLAT, o)
    box_((.95, 1.06, .68), (0, 0, 0), GOLD, o, .02); text("100万", .3, (0, -.56, 0), FLAT, o); return o

def pig():
    o = empty(); b = empty((0, 0, 0), o)
    ball(1.25, (0, 0, 1.45), WHT, b, (1.1, 1.05, .95), 40)
    for x in (-.62, .62):
        cyl(.27, .6, (x, -.35, .32), WHT, b, .06); prism([(-.3, 0), (.3, 0), (0, .55)], .2, (x * 1.15, -.5, 2.38), WHT, b, .06).rotation_euler = (0, x * .5, 0)
    cyl(.42, .34, (0, -1.36, 1.38), GRAY, b, .06, (math.pi / 2, 0, 0))
    for x in (-.15, .15): ball(.085, (x, -1.55, 1.4), FLAT, b, (.8, .4, 1.3), 14)
    box_((.95, .22, .1), (0, -.1, 2.62), FLAT, b, .02)
    f = MFace(b, 0, -1.2, 1.78, 1.25, .42, False); return o, b, f
def bank(name="銀行", k=1, body=WHT):
    """目と口のある銀行。手は浮いた手袋"""
    o = empty(); b = empty((0, 0, 0), o); o.scale = (k,) * 3
    box_((3.1, 1.6, .22), (0, 0, .11), GRAY, b, .03); box_((2.8, 1.4, .2), (0, 0, .32), WHT, b, .03)
    box_((2.0, 1.0, 1.6), (0, .1, 1.2), body, b, .03)
    for x in (-1.12, 1.12): cyl(.17, 1.45, (x, -.68, 1.15), WHT, b, .02); box_((.46, .46, .14), (x, -.68, 1.93), GRAY, b, .02)
    prism([(-1.6, 0), (1.6, 0), (0, .95)], 1.4, (0, 0, 2.02), DARK if name == "日銀" else GRAY, b, .04)
    text(name, .44, (0, -.77, 2.3), PAPER if name == "日銀" else FLAT, b)
    f = MFace(b, 0, -.46, 1.35, 1.25, .3); h = [ball(.27, (0, 0, 0), WHT, b, (1, .9, 1)) for _ in (0, 1)]; return o, b, f, h
def arms(h, a, b): h[0].location, h[1].location = a, b
REST = ((-1.65, -.6, .95), (1.65, -.6, .95)); HIGH = ((-1.75, -.5, 2.1), (1.75, -.5, 2.1))

# 1: ブタの貯金箱
PG, PB, PF = pig(); BN = bundle(); BURST = [coin() for _ in range(16)]
# 2: 日銀が段をのぼる
BJ, BB, BF, BH = bank("日銀"); BJ.location = (BOJ, 0, 0)
STEP_ = box_((3.9, 2.2, 3), (BOJ, 0, 0), GOLD, None, .05); LOW = [box_((3.0, 2.1, 3), (BOJ + x, .1, 0), WHT, None, .05) for x in (-3.4,)]
# 3: 大手3銀行（0番は「?」と34年ぶりのコマでも使う）
TB = [bank(k=(1, .92, 1)[i], body=(WHT, GRAY, WHT)[i]) for i in range(3)]
for i in (0, 1, 2): TB[i][0].location = (TRI + 20 * i, 0, 0)
FLAGS = []
for i in range(3):
    g = empty((TRI + 20 * i, 0, 0)); box_((2.0, .14, .85), (0, -.6, 0), GOLD, g, .05); text("0.6%", .62, (0, -.7, 0), FLAT, g); FLAGS.append(g)
# 4: ブタ→銀行→家・会社
P4_, P4B, P4F = pig(); K4, K4B, K4F, K4H = bank(); C4 = [[coin() for _ in range(5)] for _ in range(3)]
def house():
    o = empty(); b = empty((0, 0, 0), o); box_((2.0, 1.3, 1.35), (0, 0, .68), WHT, b, .03); prism([(-1.35, 0), (1.35, 0), (0, 1.0)], 1.6, (0, 0, 1.35), DARK, b, .04)
    box_((.3, .3, .7), (.75, .1, 2.1), GRAY, b, .02); return o, b, MFace(b, 0, -.7, .85, 1.1)
def company():
    o = empty(); b = empty((0, 0, 0), o); box_((1.9, 1.3, 2.7), (0, 0, 1.35), GRAY, b, .03)
    for x in (-.55, 0, .55): box_((.36, .06, .3), (x, -.67, 2.25), PAPER, b, .01); box_((.36, .06, .3), (x, -.67, 1.8), PAPER, b, .01)
    box_((1.1, .16, .42), (0, -.6, 2.85), WHT, b, .02); text("会社", .32, (0, -.72, 2.85), FLAT, b); return o, b, MFace(b, 0, -.7, 1.05, 1.1)
HS, HB, HF = house(); CO, CB, CF = company()
# 5: コインの塔の差
NA, NB = 13, 6; TA = [cyl(.78, .28, (0, 0, 0), GOLD if i >= NB else WHT, None, .03, v=36) for i in range(NA)]; TBB = [cyl(.78, .28, (0, 0, 0), WHT, None, .03, v=36) for i in range(NB)]
G5, G5B, G5F, G5H = bank(k=.62)
# 6: 銀行がコインを吸い寄せる
M6, M6B, M6F, M6H = bank(k=1.12); C6 = [coin(r=.4) for _ in range(26)]
# 7: ブタと銀行
D1, D1B, D1F = pig(); D2, D2B, D2F, D2H = bank(k=1.0); C7 = coin(r=.6)

rnd = random.Random(5); JIT = [(rnd.uniform(-1, 1), rnd.uniform(0, 1), rnd.uniform(.7, 1.3), rnd.uniform(0, 6.28)) for _ in range(40)]
def squash(b, h):      # 跳ねと着地のつぶれ
    b.location.z = max(0, h); s = max(0, -h); b.scale = (1 + s * .6, 1, 1 - s)
def bounce(t, w=1.0, a=.22): x = (t / w) % 1; return a * math.sin(math.pi * x / .72) if x < .72 else -.09 * math.sin(math.pi * (x - .72) / .28)

json.dump(dict(), open(f"{W}/events.json", "w"))
def update(t):
    # 1 コインが噴き出すブタ（最後はここに戻る）
    u = t - LOOP if t >= LOOP else t + .34; squash(PB, bounce(u, .62, .2)); PF.set(9, "wow"); PG.location = (PIG, 0, 0); PG.rotation_euler = (0, .05 * math.sin(u * 5), 0)
    e = ease(u, .1, .6); BN.location = (PIG, -.1, 4.25 + .1 * math.sin(u * 6)); BN.rotation_euler = (0, .1 * math.sin(u * 4) - .08, .06)
    for i, c in enumerate(BURST):
        a, b, k, p = JIT[i]; w = ((u + i * .083 + b) % 1.25) / 1.25; side = 1 if i % 2 else -1
        c.location = (PIG + side * (.5 + (1.7 + 2.0 * abs(a)) * w), -.5 - .6 * k, 2.6 + (4.2 + 1.6 * b) * w - (6.2) * w * w); c.rotation_euler = (0, p + side * w * 5, a * .6); c.scale = (1.15 * min(1, w * 7),) * 3
    # 2 日銀
    st = [(P2, 1.0), (UP, 1.0)]; e = back(t, UP, .3); top = .45 + 1.05 * e; STEP_.location.z = top - 1.5; LOW[0].location.z = .45 - 1.5
    BJ.location = (BOJ, -.1, top + hop(t, UP - .32, .34, .7)); squash(BB, bounce(t, .8, .1)); BF.set(t, "sly" if t < UP else "happy"); w = ease(t, UP - .3, .3)
    arms(BH, mix(REST[0], HIGH[0], w), mix(REST[1], HIGH[1], w))
    # 3 三つの銀行
    for i, (o, b, f, h) in enumerate(TB):
        old = t >= OLD and i == 0; ask = t < P2; g = back(t, NEW + i * .1, .3)
        squash(b, bounce(t + i * .2, .56 if old else .7, .25 if old else .12)); f.set(t, "wow" if ask else "happy" if g > 0 else "norm", i)
        up = 0 if ask else cl(g); arms(h, mix(REST[0], (-.98, -.95, 3.45), up), mix(REST[1], (.98, -.95, 3.45), up))
        if ask: arms(h, REST[0], (.75, -.95, .75))
        o.rotation_euler = (0, .06 * math.sin(t * 9) if old else (.05 if ask else 0), 0); o.location.z = 0
        FLAGS[i].scale = (max(.001, g),) * 3; FLAGS[i].location = (TRI + 20 * i, -.35, (3.45 * o.scale[0] + b.location.z))
    # 4 お金の流れ
    P4_.location = (FLOW - 1.75, 0, 0); P4_.scale = (.72,) * 3; P4_.rotation_euler = (0, 0, .35); squash(P4B, bounce(t, .7, .15)); P4F.set(t, "happy")
    K4.location = (FLOW + 1.65, 0, 0); K4.scale = (.78,) * 3; K4.rotation_euler = (0, 0, -.25); squash(K4B, bounce(t + .3, .7, .12)); K4F.set(t, "norm"); arms(K4H, (-1.8, -.7, 1.3), REST[1])
    HS.location = (FLOW + 21.3, 0, 0); HS.rotation_euler = (0, 0, -.2); squash(HB, bounce(t, .6, .18)); HF.set(t, "happy")
    CO.location = (FLOW + 41.4, 0, -.45); CO.scale = (.92,) * 3; CO.rotation_euler = (0, 0, -.2); squash(CB, bounce(t, .6, .18)); CF.set(t, "happy", 1)
    for j, (x, a, b) in enumerate(((FLOW, -1.2, 1.3), (FLOW + 20, -3.6, .3), (FLOW + 40, -3.6, .4))):
        for i, c in enumerate(C4[j]):
            w = (t * 1.05 + i / 5) % 1; c.location = (x + a + (b - a) * w, -1.4, 1.35 + (1.0 if j == 0 else .75) * math.sin(math.pi * w) - (.4 if j else 0)); c.rotation_euler = (0, t * 5 + i, 0); c.scale = (1.15 * min(1, 8 * w, 8 * (1 - w)),) * 3
    # 5 差が利ざや
    for i, c in enumerate(TA):
        g = back(t, P5 - .05 + i * .035, .2); pop_ = hop(t, GAP + .03 * (i - NB), .35, .25) if i >= NB else 0
        c.location = (GRAPH - 1.65 + .05 * JIT[i][0], 0, .14 + i * .29 + pop_ + 3 * (1 - cl(g))); c.scale = (1,) * 3 if t > P5 - .05 + i * .035 else (.001,) * 3
    s5 = at(4, .27)
    for i, c in enumerate(TBB): c.location = (GRAPH + 1.65 + .05 * JIT[i + 9][0], 0, .14 + i * .29 + 3 * (1 - cl(back(t, s5 + i * .045, .2)))); c.scale = (1,) * 3 if t > s5 + i * .045 else (.001,) * 3
    G5.location = (GRAPH + 1.65, 0, .29 * NB) if t > GAP else (0, 0, -60); G5.scale = (.62 * max(.001, back(t, GAP, .3)),) * 3; squash(G5B, bounce(t, .5, .2)); G5F.set(t, "sly"); arms(G5H, *REST)
    # 6 集めたい
    M6.location = (MAG, 0, -.1); squash(M6B, bounce(t, .5, .16)); M6F.set(t, "wow" if t > at(5, .3) else "norm"); q_ = .12 * math.sin(t * 14); arms(M6H, (-1.95, -1.0, 1.7 + q_), (1.95, -1.0, 1.7 - q_))
    for i, c in enumerate(C6):
        w = (t * .95 + i / 26) % 1; th = i * 2.4; rr = 4.6 * (1 - w) ** 1.1 + 1.75; c.location = (MAG + rr * math.cos(th) * .8, -1.3 - .8 * (1 - w), 1.5 + rr * math.sin(th) * 1.15); c.rotation_euler = (0, th + t * 6, 0); c.scale = (min(1, 6 * w, 5 * (1 - w)),) * 3
    # 7 仕入れ
    D1.location = (DUO - 2.1, 0, 0); D1.scale = (.95,) * 3; D1.rotation_euler = (0, 0, .4); D2.location = (DUO + 2.1, 0, 0); D2.scale = (1.0,) * 3; D2.rotation_euler = (0, 0, -.35)
    squash(D1B, bounce(t, .6, .2)); squash(D2B, bounce(t + .3, .6, .2)); D1F.set(t, "happy"); D2F.set(t, "happy" if t > EQ else "norm"); arms(D2H, (-1.75, -.9, 1.5), REST[1])
    w = ease(t, S[6] + .1, .8); C7.location = (DUO - 1.6 + 2.0 * w, -1.7, 1.7 + 1.6 * math.sin(math.pi * w)); C7.rotation_euler = (0, 6.28 * w, 0); C7.scale = (1.1 + .25 * hop(t, EQ, .3, 1),) * 3

run(update, panels, dict(ta=("gap", (GRAPH - 1.65, 0, .29 * NA)), tm=("gap", (GRAPH - 1.65, 0, .29 * NB)), tb=("gap", (GRAPH + 1.65, 0, 0)), t0=("gap", (GRAPH - 1.65, 0, 0))))
