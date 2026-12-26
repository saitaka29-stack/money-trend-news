"""鉄道会社の役員になった猫。会議室 → さびれたローカル線 → 猫が駅長に → 人が押し寄せる → 椅子がロケットで会議室へ"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../common"))
from kit import *

WOOD, DARK, GOLD, NAVY = mat("C98B52", .5, coat=.2), mat("6B3F26", .6), mat("FFC21F", .28, .55, .12), mat("1F3A8A", .45)
RED, STEEL, CREAM = mat("E4433B", .35, coat=.5), mat("C9CED6", .3, .8), mat("FFF1D6", .6)

# ---------- 猫（オリジナル：クリーム色のしま模様） ----------
FUR, STR, BELLY = mat("FFD9A0", .6), mat("F2A65A", .6), mat("FFF8EC", .6)
CAT = empty(); CB = empty(parent=CAT)
ball(.52, (0, .05, .55), FUR, CB, (1, .85, 1.1), 28); ball(.38, (0, -.2, .5), BELLY, CB, (1, .8, 1.1))
HD = empty((0, 0, 1.38), CB); ball(.58, (0, 0, 0), FUR, HD, (1.12, .92, .92), 32); ball(.26, (0, -.42, -.17), BELLY, HD, (1.25, .6, .8))
for s in (-1, 1):
    prism([(-.2, 0), (.2, 0), (.04 * s, .36)], .16, (s * .4, .02, .36), FUR, HD, .05).rotation_euler = (0, s * .3, 0)
    prism([(-.11, 0), (.11, 0), (.03 * s, .22)], .05, (s * .4, -.09, .38), PINK, HD, .02).rotation_euler = (0, s * .3, 0)
    for k in (-1, 1): line([(s * .3, -.52, -.14 + k * .03), (s * .78, -.48, -.12 + k * .1)], .012, DARK, HD)
    for k in (0, 1): ball(.1, (s * .6, -.02, .1 - k * .18), STR, HD, (.45, 1.6, .45))
CF = Face(HD, 0, -.51, .02, 1.25, my=.09); ball(.05, (0, -.6, -.06), mat("FF7F8F", .4), HD, (1.3, .7, .8))
PAW = [ball(.15, (s * .3, -.42, .5), BELLY, CB, (1, 1, 1.1)) for s in (-1, 1)]
for s in (-1, 1): ball(.17, (s * .3, -.4, .1), BELLY, CB, (1, 1.4, .7))
TAIL = empty((.38, .35, .3), CB)
for i in range(9): a = i * .32; ball(.11, (.1 + .42 * math.sin(a * .8), 0, i * .115), STR if i % 3 == 2 or i > 7 else FUR, TAIL)
CAP = empty(parent=HD)      # 駅長の帽子
cyl(.45, .2, (0, -.02, .52), NAVY, CAP, .04); cyl(.56, .12, (0, -.02, .68), NAVY, CAP, .05); cyl(.46, .06, (0, -.02, .46), GOLD, CAP, .01)
box((.62, .34, .05), (0, -.42, .44), EYE, CAP, .02).rotation_euler = (.25, 0, 0); ball(.1, (0, -.5, .6), GOLD, CAP, (1, .4, 1))
SASH = empty(parent=CB); cyl(.44, .1, (0, 0, .92), RED, SASH, .03); ball(.1, (0, -.42, .85), GOLD, SASH)
def cat(t, loc, k=1, mood=False, eye=1, paw=0, shake=0, up=0):
    CAT.location = loc; CAT.scale = (k,) * 3; CB.location.z = up; HD.rotation_euler = (0, .06 * math.sin(t * 2 * math.pi / 2), shake); CF.set(t, mood, 0, eye)
    TAIL.rotation_euler = (0, .35 * math.sin(t * 2 * math.pi), 0)
    PAW[1].location = mix((.3, -.42, .5), (.42, -.72, .95 + .06 * math.sin(t * 14)), paw)

# ---------- 会議室（x=0） ----------
box((14, 14, .3), (0, 0, -.15), mat("8C5A4A", .8), bevel=0); box((14, .2, 11), (0, 3.6, 5.5), mat("3E5C76", .9), bevel=0)
for x in (-2.0, 2.0):
    box((1.9, .1, 3.6), (x, 3.46, 4.6), mat("BEE3F8", .6, emit=.5)); [box((.1, .16, 3.7), (x + d, 3.42, 4.6), CREAM) for d in (-.95, 0, .95)]; [box((2.0, .16, .1), (x, 3.42, z), CREAM) for z in (2.8, 4.6, 6.4)]
    for i, h in enumerate((1.6, .9, 1.3)): box((.45, .04, h), (x - .55 + i * .55, 3.4, 2.85 + h / 2), mat("7FA8C9", .8))
box((2.5, 6.4, .2), (0, -1.6, 1.15), WOOD, bevel=.08); box((1.9, 5.4, 1.0), (0, -1.6, .55), DARK)
CH = empty(); box((1.7, .35, 2.5), (0, .55, 1.75), mat("B3262E", .5, coat=.3), CH, .2); box((1.7, 1.3, .3), (0, 0, .95), mat("B3262E", .5, coat=.3), CH, .12)
for s in (-1, 1): box((.22, 1.2, .55), (s * .88, 0, 1.25), GOLD, CH, .08); ball(.2, (s * .8, .55, 3.05), GOLD, CH)
ball(.26, (0, .55, 3.1), GOLD, CH); box((.6, .6, .7), (0, 0, .5), STEEL, CH)
FLAME = empty(parent=CH)
for r, z, c in ((.42, 0, "FF7A1A"), (.28, -.05, "FFD23F"), (.15, -.1, "FFFFFF")): ball(r, (0, -.05 - (.42 - r), z), mat(c, .5, emit=1.4), FLAME, (1, 1, 2.0))
MEN = [Person("33415C", style="short", hair=("3A2A22", "9AA0A8", "4B3A2F", "6B6B72")[i], k=.95) for i in range(4)]
for m in MEN: box((.12, .05, .4), (0, -.43, .75), RED, m.b, .02)
PLATE = empty((0, -1.2, 1.25)); box((1.5, .16, .42), (0, 0, .21), GOLD, PLATE, .04); text("役 員", .3, (0, -.09, .21), EYE, PLATE)
def can():
    r = empty(); cyl(.3, .34, (0, 0, .17), mat("3FB6E8", .3, coat=.6), r, .03); cyl(.31, .05, (0, 0, .34), STEEL, r, .01); prism([(-.13, 0), (.02, .08), (.13, 0), (.2, .07), (.2, -.07), (.13, 0), (.02, -.08)], .03, (-.02, -.3, .17), WHITE, r, 0); return r
CAN = [can() for _ in range(7)]

# ---------- ローカル線（x=X） ----------
X = 60
box((160, .2, 60), (X, 30, 12), mat("9ADCF5", .9, emit=.3), bevel=0); box((160, 60, .4), (X, 8, -.4), mat("7DBB52", .9), bevel=0)
for i in range(26): ball(.11, (X - 3.6 + (i * 1.37) % 7.2, -2.0 - (i * .83) % 4.5, -.1), mat(("FFFFFF", "FFD23F", "FF8FAB")[i % 3], .7), None, (1, 1, .8), 10)
for i in range(11): ball(3.4 + (i * 1.7) % 1.8, (X - 22 + i * 4.4, 17 + (i % 3) * 2, -.8), mat(("7CC255", "69B34A", "8FD068")[i % 3], .9), None, (1.3, 1, .95), 28)
for i, (x, z) in enumerate(((-3.4, 11), (3.2, 12.6), (.2, 14.8), (9, 11), (-10, 12.5))):
    for d, r in ((-.9, .6), (0, .9), (.95, .65)): ball(r * 1.2, (X + x + d, 24, z), mat("FFFFFF", .9, emit=.4), None, (1.2, .5, .8))
for i in range(12):
    if abs(-20 + i * 3.7) < 4: continue
    x = X - 20 + i * 3.7; cyl(.16, 1.4, (x, 8.5, .6), DARK); ball(.85, (x, 8.5, 1.9), mat("4FA84A", .8), None, (1, 1, 1.2))
box((160, 2.6, .16), (X, 0, -.12), mat("B9A48C", .95), bevel=0)
for i in range(66): box((.3, 2.1, .1), (X - 24 + i * .75, 0, .0), DARK, bevel=.02)
for y in (-.65, .65): box((160, .12, .14), (X, y, .12), STEEL, bevel=0)
# 駅
box((9.4, 3.0, .75), (X, 3.3, .2), mat("D8D2C6", .8), bevel=.05); box((9.4, .22, .05), (X, 1.98, .6), mat("FFD23F", .6), bevel=0)
STX = X + 0; box((5.2, .2, 2.7), (STX, 4.7, 1.9), CREAM)
for x in (-2.4, 2.4): box((.2, .2, 2.8), (STX + x, 2.9, 1.95), DARK)
for s in (-1, 1): box((3.3, 3.4, .18), (STX + s * 1.5, 3.8, 3.85), mat("C8553D", .6), bevel=.05).rotation_euler = (0, s * .36, 0)
box((1.3, .1, 1.7), (STX - 1.3, 4.58, 1.45), WOOD); box((1.2, .1, .9), (STX + 1.3, 4.58, 1.9), mat("BEE3F8", .5, emit=.3))
box((1.5, .12, .5), (STX, 2.75, 3.75), WHITE, bevel=.05); text("えき", .4, (STX, 2.67, 3.75), NAVY)
BEN = empty((STX, 2.9, .58)); box((1.7, .8, .5), (0, 0, .25), WOOD, BEN, .06); box((1.3, .7, .12), (0, 0, .54), RED, BEN, .05)

# 電車（横腹に顔）
TR = empty(); box((5.6, 1.9, 2.2), (0, 0, 1.55), CREAM, TR, .22); box((5.64, 1.94, .55), (0, 0, .85), RED, TR, .1); box((5.3, 1.7, .22), (0, 0, 2.72), STEEL, TR, .1)
for x in (-2.0, 2.0): box((1.1, .1, .85), (x, -.95, 1.95), mat("23395B", .3), TR, .08)
for x in (-2.0, -1.2, 1.2, 2.0): cyl(.3, .2, (x, -.75, .38), mat("33343A", .5), TR, .03, (math.pi / 2, 0, 0))
box((.7, .2, .15), (0, 0, 2.92), STEEL, TR); line([(-.5, 0, 2.95), (.1, 0, 3.35), (-.3, 0, 3.7)], .05, mat("33343A", .5), TR); TF = Face(TR, 0, -1.0, 1.85, 2.4, my=.02)
WIN = []
for i, x in enumerate((-2.0, 2.0)):
    e = empty((x, -.9, 1.9), TR); ball(.29, (0, 0, 0), mat("FFCF9E", .5), e); ball(.31, (0, .05, .07), mat(("7A4B2B", "22222A")[i], .6), e, (1, .97, .92)); WIN.append((e, Face(e, 0, -.27, -.02, .62)))
NO = empty(); box((1.9, .12, .95), (0, 0, 0), WHITE, NO, .08); text("廃止?", .56, (0, -.08, 0), RED, NO); box((.12, .1, 1.3), (0, .06, -1.0), DARK, NO)
LEAF = [ball(.1, HIDE, mat("C08A3E", .7), None, (1, .3, .6), 8) for _ in range(9)]
COLS = ("FF7F9F", "5B8DEF", "4CB07A", "F4A259", "B089E8", "3BA7A0", "FFD166", "E76F51")
PPL = [Person(COLS[i % 8], style=("short", "bun", "short", "bun")[i % 4], hair=("3A2A22", "7A4B2B", "22222A")[i % 3], k=.8) for i in range(14)]
COIN = [koban() for _ in range(40)]
CLOUD = [ball(1, HIDE, mat("FFFFFF", .9, emit=.2)) for _ in range(9)]

area((-4, -8, 10), (0, 0, 1.5), 4, 900, (1, .94, .85)); area((5, -7, 6), (0, 0, 2), 5, 420, (.85, .92, 1))
for dx in (0,): area((X - 6, -10, 14), (X, 2, 1), 5, 2100, (1, .95, .87)); area((X + 7, -10, 7), (X, 2, 1), 6, 950, (.88, .94, 1))

B0 = ((0, .2, 2.55), (0, -10.4, 5.0)); L1 = ((X, 1.5, 1.9), (X, -14.0, 4.4)); L2 = ((X, 2.9, 1.95), (X, -6.0, 3.0)); L3 = ((X, 2.2, 2.0), (X, -13.0, 5.6)); L4 = ((X, 2.5, 3.1), (X, -13.4, 4.6)); L5 = ((X, 0, 2.0), (X, -13.2, 4.0))
CUT = S[1] - .12; HAT = q(2, .74); BACKT = q(6, .6); LIFT = q(6, .28); ROOF = q(5, .4)
json.dump(dict(cut=CUT, hat=HAT, lift=LIFT, back=BACKT, roof=ROOF, no=q(1, .62), food=q(0, .5)), open(f"{W}/events.json", "w"))
MOVES = [(S[2] - .15, .7, L2), (S[3] - .15, .8, L3), (S[4] - .1, .7, L4), (S[5] - .15, .6, L5), (S[6] - .2, .5, L2)]

def update(t):
    room = t < CUT or t >= BACKT
    if room: look(*B0)
    else:
        a, b = cams(t, L1, MOVES); r = .94 * 14 * ease(t, LIFT, BACKT - LIFT) ** 1.5; look((a[0], a[1], a[2] + r), (b[0], b[1], b[2] + r))
    # 会議室
    tt = t if t < CUT else t - END
    for i, m in enumerate(MEN):
        s = -1 if i % 2 == 0 else 1; y = .2 - 1.7 * (i // 2)
        clap = t < 1.8 or tt < 0 and tt > -1.0
        m.put(t, (s * (2.0 - .12 * (i // 2)), y, .45), -s * .6, up=.1 * abs(math.sin(2 * math.pi * tt + i)), arms=.3 + .1 * math.sin(t * 9 + i), lean=.0); m.f.set(t, False, i)
    food = q(0, .5)
    for i, c in enumerate(CAN):
        x, z = ((-1.1, 0), (-.4, 0), (.4, 0), (1.1, 0), (-.72, .37), (.72, .37), (0, .37))[i]; e = ease(t, food + i * .05, .3) * (1 - ease(t, food + 1.2, .4))
        c.location = (x * 1.0 + 5 * (1 - ease(t, food + i * .05, .3)) - 0 + 5.5 * ease(t, food + 1.2, .4), -2.2, 1.26 + z) if e > 0 and t < CUT else HIDE
    PLATE.location = (0, -1.25, 1.25)
    # 猫
    if t < CUT:
        no = ease(t, food + .4, .25) * (1 - ease(t, food + 1.7, .3)); SC = (0, 1.5, 0)
        CH.location = SC; cat(t, (0, 1.45, 1.1), 1.25, eye=.2 if no > .5 else 1, paw=no, shake=.4 * math.sin(t * 13) * no)
    elif t >= BACKT:
        d = 5.5 * (1 - ease(t, BACKT, .55)); CH.location = (0, 1.5, d); cat(t, (0, 1.45, 1.1 + d), 1.25, up=hop(t, BACKT + .55, .3, .2))
    else:
        k = 1.0; L = (STX, 2.75, 1.2); up = 0
        if S[2] < t < HAT: up = 0
        up = hop(t, HAT + .1, .4, .3) + (.12 * abs(math.sin(t * 6)) if S[3] < t < S[5] - .2 else 0)
        if S[5] - .2 < t < S[6] - .2: 
            e = ease(t, ROOF, .5); L = mix(L, (X + .0, -.1, 2.82), e); L = (L[0], L[1], L[2] + 1.5 * math.sin(math.pi * e)); k = 1.0 + .15 * e
        ch = back(t, S[6] - .1, .35) if t > S[6] - .1 else 0
        lift = 14 * ease(t, LIFT, BACKT - LIFT) ** 1.5 + 4.5 * ease(t, BACKT - .3, .3) ** 2; CH.location = (STX, 2.95, .3 + lift - 3 * (1 - ch)) if ch else HIDE; CH.location.y = 2.95 - 2.0 * ease(t, LIFT - .1, .35)
        if ch: L = (STX, CH.location.y - .1, 1.4 + lift); k = 1.0
        cat(t, L, k, eye=1 if t > HAT or t < HAT - .3 else 1.4, up=up)
    BEN.location = (STX, 2.9, .58) if t < S[6] - .1 else HIDE
    on = LIFT - .15 < t < BACKT + .5; FLAME.location = (0, 0, 0) if on else (0, 0, -80); FLAME.scale = (1, 1, 1 + .3 * math.sin(t * 40))
    # 帽子がふってくる
    hat = room or t > HAT; CAP.location = (0, 0, 0)
    if not hat:                                         # 新しい会社の人が帽子を持ってくる
        px = 4.6 - 3.15 * ease(t, S[2] + .15, 1.1); h = ease(t, HAT - .55, .55)
        CAP.location = mix((px, .05, -.42), (0, 0, 0), h); CAP.location.z += 1.0 * math.sin(math.pi * h)
        if t < S[2] - .1: CAP.location = (0, 0, -80)
    SASH.location = (0, 0, 0) if hat else (0, 0, -80)
    if room: return
    if S[2] - .1 < t < S[3] + .2: px = 4.6 - 3.15 * ease(t, S[2] + .15, 1.1); w = S[2] + .15 < t < S[2] + 1.1; MEN[0].put(t, (STX + px + 4 * ease(t, S[3] - .3, .5), 2.75, .58), -1.0 if w else -.35, w, up=hop(t, HAT + .1, .4, .3), arms=1); MEN[0].f.set(t, False, 1)
    else: MEN[0].put(t, HIDE)
    # 電車
    sad = t < S[3]; x = keyed(t, [(CUT, (-7.5,)), (S[1] + 1.2, (0,)), (S[2] - .1, (0,)), (S[2] + .55, (9,)), (S[2] + .6, (-12,)), (S[3] - .1, (-12,)), (S[3] + .5, (-9,))])[0]
    if t >= S[3] - .1: x = 40
    if S[5] - .2 < t < S[6] - .15: x = 0 if t > S[5] + .35 else -8 * (1 - ease(t, S[5] - .2, .55))
    go = S[5] + .35 < t < S[6] - .15; TR.location = (X + x, 0, .05 + .05 * abs(math.sin(t * 9)) * (1 if go or not sad else .3)); TR.rotation_euler = (0, 0, 0)
    happy = t > ROOF; TF.set(t, not happy, 0, 1 if not sad or t > S[5] else .6)
    for i, (e, f) in enumerate(WIN): e.location.z = 1.86 + .1 * abs(math.sin(t * 8 + i)) * happy if S[5] - .3 < t < S[6] else -60; f.set(t, False, i)
    NO.location = (X + 2.2, -1.6, 1.65 + 5 * (1 - back(t, q(1, .62), .3))) if q(1, .62) < t < S[2] + .1 else HIDE; NO.rotation_euler = (0, .06 * math.sin(t * 6), 0)
    for i, l in enumerate(LEAF):
        u = (t * .35 + i * .37) % 1; l.location = (X - 4 + 8 * u, -1.8 - (i % 3) * .3, .3 + (i * .7) % 3 + .4 * math.sin(t * 3 + i)) if t < S[2] else HIDE; l.rotation_euler = (t * 3 + i, t * 2, 0)
    # 人が押し寄せる
    for i, p in enumerate(PPL):
        s = -1 if i % 2 == 0 else 1; j = i // 2; a = S[3] - .1 + j * .3
        tx, ty = s * (1.15 + (j % 3) * .72), 3.6 - (j // 3) * .95 - .25 * (j % 3); e = ease(t, a, .8); 
        if j >= 6: tx = s * 2.2; ty = 3.9
        if S[3] - .1 < t < S[5] - .1: p.put(t, (X + tx + s * 6 * (1 - e), ty, .58), s * -(1.4 * (1 - e) + .45), 1 - e, up=.22 * abs(math.sin(t * 8 + i)) * (e >= 1), arms=.8 if e >= 1 else 0)
        elif S[5] + .1 < t < S[6] - .15 and i < 10: e = ease(t, ROOF - .1 + .04 * i, .4); p.put(t, (X + (-2.35 + (i // 2) * 1.15 + .5 * (i % 2)), -2.6 - .8 * (i % 2) - 4 * (1 - e), -.2), math.pi, 1 - e, up=.3 * abs(math.sin(t * 8 + i)) * e, arms=1)
        elif t > S[6] - .15 and i < 10: p.put(t, (X + s * (1.35 + (j % 3) * .72), 3.5 - .25 * (j % 3) - .9 * (j // 3), .58), -s * .4, up=.2 * abs(math.sin(t * 8 + i)), arms=1)
        else: p.put(t, HIDE)
        p.f.set(t, False, i, 1)
    # 小判の噴水（試算のイメージ）
    for i, c in enumerate(COIN):
        a = S[4] + .1 + i * .035; u = (t - a) % 1.4; v = (i * .618) % 1 * 2 - 1; v = math.copysign(.4 + .6 * abs(v), v)
        c.location = (X + v * 2.4 + v * .9 * u, 1.9 - .6 * u, .8 + 8.6 * u - 5.6 * u * u) if a < t < S[5] - .1 else HIDE; c.rotation_euler = (t * 5 + i, 0, t * 6 + i)
    # 雲で場面転換
    for i, c in enumerate(CLOUD):
        c.location = (X - 3.4 + (i % 3) * 3.4 + .8 * (i // 3 % 2), 7 + (i % 2), 7.5 + (i // 3) * 4 + .7 * (i % 2)) if t > LIFT else HIDE; c.scale = (1.3, .8, .7)

run(update, dict(cat=(0, 1.4, 3.6), st=(X, 2.7, 3.4)))
