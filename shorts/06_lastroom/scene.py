"""「残り1室」の裏側。廊下のドア・34室のホテル・当局と6つのサイト・ひとつだけの鍵の4セット"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../common"))
from kit import *
from cast import *

WH, WAL, CAR, WOO, WOD = mat("FFFFFF", .5), mat("F3D9B1", .8), mat("C23B55", .85), mat("8B5E3C", .8), mat("5F3B22", .8)
DC = [mat(c, .6) for c in ("2FA6A0", "FF8A5B", "6C7BFF", "F2B632", "E86FA8", "5DB85B")]
SIGN, LAMP, GREY = mat("FFF7E0", .6), mat("FFE08A", .5, emit=.9), mat("B8C0CC", .6)
class Door:
    """高さ2.4のドア。lidで目を閉じる"""
    def __init__(s, c, parent=None, k=1):
        s.r = empty(HIDE, parent); s.o = o = empty((0, 0, 0), s.r); s.r.scale = (k,) * 3
        box((1.75, .2, 2.62), (0, .08, 1.3), WOD, s.r, .04); box((1.45, .16, 2.4), (0, -.08, 1.22), c, o, .05)
        for z, h in ((.52, .62),): box((1.05, .05, h), (0, -.17, z), c, o, .03)
        ball(.095, (.56, -.24, 1.0), GOLD, o); s.f = Face(o, 0, -.18, 1.62, 1.25)
        s.lid = [line([(q * .262 + math.cos(math.pi * i / 10) * .1, -.2, 1.62 - math.sin(math.pi * i / 10) * .05) for i in range(11)], .02, EYE, o) for q in (-1, 1)]
        s.brow = [line([(q * .13, -.24, 1.74), (q * .4, -.24, 1.9)], .028, EYE, o) for q in (-1, 1)]
    def look(s, t, shut=0, evil=False, sad=False, ph=0):
        s.f.set(t, sad, ph)
        for l in s.lid: l.hide_render = shut < .85
        for b in s.brow: b.hide_render = not evil
        for e in s.f.eyes:
            e.hide_render = shut >= .85
            for c in e.children: c.hide_render = shut >= .85
            if evil: e.scale = (1.1, .5, 1.05)
def sign(k=1):
    """札。文字はあとから重ねる"""
    o = empty(HIDE); box((1.5, .1, .72), (0, 0, 0), SIGN, o, .05); box((1.6, .06, .82), (0, .04, 0), RED, o, .05); o.scale = (k,) * 3; return o

# ---------- 廊下（x=0） ----------
box((14, .3, 12), (0, .6, 5), WAL); box((14, 14, .3), (0, -6, -.15), CAR, bevel=0); box((14, .2, .35), (0, .4, .17), WOO); box((14, .12, .14), (0, .42, 3.6), WOO)
for x in (-1.75, 1.75): cyl(.24, .5, (x, .1, 2.75), LAMP, v=20); box((.12, .3, .12), (x, .3, 2.45), GOLD)
MAIN = Door(RED); SG = sign()
ME = Person(7); CLK = empty(HIDE); cyl(.72, .3, (0, 0, .95), RED, CLK, .05, (math.pi / 2, 0, 0)); cyl(.6, .34, (0, 0, .95), WH, CLK, .02, (math.pi / 2, 0, 0)); CLF = Face(CLK, 0, -.19, .82, .95)
for q in (-1, 1): ball(.2, (q * .45, 0, 1.68), GOLD, CLK); ball(.13, (q * .3, -.05, .12), NAVY, CLK, (1, 1.4, .8))
HANDS = [empty((0, -.2, 1.12), CLK) for _ in range(2)]; box((.06, .04, .36), (0, 0, .18), EYE, HANDS[0], .01); box((.05, .04, .26), (0, 0, .13), RED, HANDS[1], .01)
ONE = empty(HIDE); box((1.5, .16, 1.3), (0, 0, .95), SIGN, ONE, .08); box((1.52, .18, .34), (0, 0, 1.45), RED, ONE, .06); ONF = Face(ONE, 0, -.1, .92, 1.0); [ball(.13, (q * .35, -.05, .15), NAVY, ONE, (1, 1.4, .8)) for q in (-1, 1)]
STAR = [prism([(.2 * (1 if i % 2 == 0 else .3) * math.sin(math.pi * i / 4), .2 * (1 if i % 2 == 0 else .3) * math.cos(math.pi * i / 4)) for i in range(8)], .05, HIDE, GOLD, None, .01) for _ in range(10)]

# ---------- 34室のホテル（x=60） ----------
H = 60; SP = (2.15, 3.15)
box((13, .3, 26), (H, .6, 10.6), mat("5B6BC0", .8)); box((60, 60, .3), (H, 0, -1.2), mat("3C4577", .9), bevel=0); box((90, .3, 80), (H, 14, 25), mat("2C3566", .9, emit=.2), bevel=0)
for j in range(8): box((12.4, .7, .16), (H, .2, j * SP[1] - .16), SIGN, None, .03)
HD = []
for j in range(7):
    for i in range(5):
        d = Door(RED if (i, j) == (2, 3) else DC[(i * 2 + j * 3) % 6]); d.p = (H + (i - 2) * SP[0], .1, j * SP[1]); d.me = (i, j) == (2, 3); HD.append(d)
HD.sort(key=lambda d: math.dist(d.p, (H, .1, 3 * SP[1])))      # 0番が「最後の1室」、残り34室は近い順
FRM = empty(HIDE)
for a, b in (((2.3, .16, .42), (0, 0, 2.95)), ((2.3, .16, .12), (0, 0, -.12))): box(a, b, WH, FRM, .03)
for q in (-1, 1): box((.12, .16, 3.1), (q * 1.09, 0, 1.4), WH, FRM, .03)
for i, c in enumerate((RED, GOLD, DC[5])): cyl(.075, .05, (-.95 + i * .2, -.1, 2.95), c, FRM, .01, (math.pi / 2, 0, 0))

# ---------- 当局と6つのサイト（x=-60） ----------
G = -60
box((60, 40, .3), (G, 5, -.15), mat("D9C6A5", .9), bevel=0); box((60, .3, 40), (G, 9, 15), mat("7A4B4B", .9, emit=.15), bevel=0)
for x in (-4.4, -1.5, 1.5, 4.4): cyl(.42, 9, (G + x, 7, 4.5), SIGN)
box((4.4, 1.0, 2.0), (G, 3.2, 2.9), WOO, None, .08); box((4.8, 1.2, .25), (G, 3.2, 3.95), WOD, None, .06); box((5, 2, 2.0), (G, 4.4, 1.0), WOD, None, .08)
JG = Person(4, True); GAV = empty(HIDE); GH = empty((0, 0, 0), GAV); cyl(.26, .8, (0, 0, .95), WOO, GH, .04, (0, math.pi / 2, 0)); cyl(.07, 1.0, (0, 0, .45), WOD, GH)
def site(c):
    o = empty(HIDE); b = empty((0, 0, 0), o); box((1.5, .22, 1.25), (0, 0, .85), WH, b, .08); box((1.52, .24, .28), (0, 0, 1.36), c, b, .05); [cyl(.05, .04, (-.6 + i * .15, -.13, 1.36), WH, b, .005, (math.pi / 2, 0, 0)) for i in range(3)]
    [ball(.13, (q * .35, -.05, .12), NAVY, o, (1, 1.4, .8)) for q in (-1, 1)]; return o, b, Face(b, 0, -.13, .85, 1.05)
SITES = [site(DC[i]) for i in range(6)]

# ---------- ひとつだけの鍵・貯金箱（x=120） ----------
K = 120
box((60, 40, .3), (K, 5, -.15), mat("FFD0DC", .9), bevel=0); box((60, .3, 40), (K, 9, 15), mat("9BE3D6", .9, emit=.2), bevel=0)
PED = [empty((K + x, 0, 0)) for x in (-1.45, 1.45)]
for e in PED: cyl(.95, .25, (0, 0, .13), WH, e, .04); cyl(.75, 1.5, (0, 0, .9), WH, e, .04); cyl(.95, .2, (0, 0, 1.7), WH, e, .04)
def key(m, k=1):
    o = empty(HIDE); bpy.ops.mesh.primitive_torus_add(major_radius=.26, minor_radius=.085, location=(0, 0, .95), rotation=(math.pi / 2, 0, 0)); fin(bpy.context.object, m, o)
    cyl(.07, .7, (0, 0, .36), m, o); box((.24, .1, .1), (.13, 0, .08), m, o, .02); box((.2, .1, .1), (.12, 0, .28), m, o, .02); o.scale = (k,) * 3; return o
KEYS = [key(GREY, .95) for _ in range(9)]; KEY1 = key(GOLD, 1.5)
PIG = empty(HIDE); PK = mat("FF9FB5", .6); ball(.95, (0, 0, 1.05), PK, PIG, (1.15, 1, .95), 32); cyl(.3, .2, (0, -.98, .98), mat("FF7F9C", .6), PIG, .05, (math.pi / 2, 0, 0)); PGF = Face(PIG, 0, -.88, 1.33, 1.25)
for q in (-1, 1): prism([(-.2, 0), (.2, 0), (q * .08, .36)], .14, (q * .55, -.1, 1.8), PK, PIG, .04); [cyl(.17, .4, (q * .5, y, .2), PK, PIG, .05) for y in (-.4, .4)]; ball(.05, (q * .1, -1.09, .98), EYE, PIG)
box((.5, .12, .04), (0, 0, 1.96), EYE, PIG, .01)
COINS = [cyl(.3, .1, HIDE, GOLD, None, .03, (math.pi / 2, 0, 0)) for _ in range(6)]

for x in (0, H, G, K): area((x - 5, -9, 13), (x, 1, 2.5), 5, 1900, (1, .97, .92)); area((x + 6, -9, 7), (x, 1, 2.5), 5, 420, (.9, .95, 1))
area((H - 6, -16, 22), (H, 1, 11), 9, 5200, (1, .98, .95))

A0 = ((0, 0, 1.75), (0, -7.6, 1.85)); AZ = ((0, 0, 1.75), (0, -5.6, 1.8)); A1 = ((0, 0, 1.75), (0, -10.4, 2.8))
BOOM = 1.3; CUT = S[0] + D[0] * .5; HOME = S[6] + D[6] * .58; WANT = S[1] + D[1] * .5; GAVEL = S[3] + D[3] * .3; BOW = S[3] + D[3] * .62; OPEN = S[4] + D[4] * .34; ALL = OPEN + 1.75; STOP = S[6] + D[6] * .16; HM = 3 * SP[1]
json.dump(dict(boom=BOOM, cut=CUT, home=HOME, want=WANT, gavel=GAVEL, bow=BOW, open=OPEN, all=ALL, stop=STOP), open(f"{W}/events.json", "w"))

def update(t):
    for o in (MAIN.r, SG, ME.r, CLK, ONE, JG.r, GAV, PIG, FRM, KEY1): o.location = HIDE
    for o in STAR + COINS + KEYS: o.location = HIDE
    for o, b, f in SITES: o.location = HIDE; b.rotation_euler = (0, 0, 0)
    ME.hands(); JG.hands(); MAIN.o.rotation_euler = (0, 0, 0); MAIN.r.scale = (1.12,) * 3; SG.rotation_euler = (0, 0, 0); SG.scale = (1,) * 3
    for e, x in zip(PED, (-1.45, 1.45)): e.location = (K + x, 0, 0)
    for d in HD: d.r.location = d.p if S[4] - .2 < t < S[6] else HIDE; d.o.rotation_euler = (0, 0, 0); d.o.location = (0, 0, 0)
    if t < CUT or t >= HOME:                 # 暗い廊下のドア
        u = t if t < CUT else t - END; on = BOOM <= t < CUT
        look(*(A0 if not on else (mix(A0[0], AZ[0], ease(t, BOOM, .12)), mix(A0[1], AZ[1], ease(t, BOOM, .12)))))
        MAIN.r.location = (0, .2, 0); MAIN.look(t, 0 if on else 1, on); MAIN.o.rotation_euler = (0, .03 * math.sin(t * 40) * on, 0)
        SG.location = (0, -.22, .72); SG.rotation_euler = (0, .1 * math.sin(u * 4), 0)
    elif t < S[1] - .1:                      # 客が飛びつく
        look(*A1); MAIN.r.location = (0, .2, 0); MAIN.look(t, 0, True); SG.location = (0, -.22, 3.35 + .08 * math.sin(t * 5))
        e = ease(t, CUT, .7); ME.put((-3.4 + 2.15 * e, -1.6, 0), t, False, 1.1, .6, 1 - e * .5); ME.hands((0, 0, 0), (0, -.1, .75 + .1 * math.sin(t * 18)))
    elif t < S[2] - .1:                      # 時計と札に追い立てられ、急に欲しくなる
        w = t > WANT; look(A1[0], mix(A1[1], (0, -9.0, 2.6), ease(t, WANT, .5))); k = 1.12 + .22 * back(t, WANT, .35); MAIN.r.location = (0, .2, 0); MAIN.r.scale = (k,) * 3; MAIN.look(t, 0, not w)
        sh = .05 * math.sin(t * 34); a = ease(t, S[1], .5); ME.put((sh, -2.0, .12 * abs(math.sin(t * 9))), t, not w, 1.05, 0, .8, 0, 1); ME.hands((0, -.1, .7 * w), (0, -.1, .7 * w))
        CLK.location = (-4 + 2.65 * a + .12 * math.sin(t * 9), -2.1, .1 * abs(math.sin(t * 9))); CLF.set(t, False); ONE.location = (4 - 2.6 * a - .12 * math.sin(t * 9), -2.1, .1 * abs(math.cos(t * 9))); ONF.set(t, False, 1); CLK.scale = ONE.scale = (.92,) * 3
        HANDS[0].rotation_euler = (0, t * 9, 0); HANDS[1].rotation_euler = (0, t * 2, 0)
        for i, s in enumerate(STAR):
            if w: an = i * .628 + t * .5; s.location = (1.75 * math.cos(an), -.3, 2.0 + 2.0 * math.sin(an)); s.scale = (.7 + .5 * abs(math.sin(t * 7 + i)),) * 3
    elif t < S[3] - .1:                      # 希少性：1本だけの鍵が輝く
        look((K, 0, 1.9), (K, -11.2, 3.3)); a, b = PED
        for i, o in enumerate(KEYS): o.location = (K - 1.45 + (i % 3 - 1) * .5, -.35 + (i // 3) * .32, 1.8 + .02 * math.sin(t * 3 + i))
        KEY1.location = (K + 1.45, 0, 2.05 + .12 * math.sin(t * 5)); KEY1.rotation_euler = (0, 0, .5 * math.sin(t * 3)); KEY1.scale = (1.5 + .2 * back(t, S[2] + .5, .3),) * 3
        for i, s in enumerate(STAR): an = i * .628 + t; s.location = (K + 1.45 + 1.15 * math.cos(an), -.2, 2.75 + 1.15 * math.sin(an)); s.scale = (.6 + .5 * abs(math.sin(t * 7 + i)),) * 3
        ME.put((K + .1, -2.0, .15 * abs(math.sin(t * 8))), t, False, .95, .55, .6); ME.hands((0, 0, 0), (.1, -.1, .7))
    elif t < S[4] - .1:                      # 当局が動き、6サイトが改善を約束
        look((G, 1, 2.7), mix((G, -12.4, 4.6), (G, -11.4, 4.3), ease(t, GAVEL, .12))); JG.put((G - .35, 4.0, 3.3), t, t < GAVEL, 1.15); JG.hands((0, 0, 0), (.25, -.4, .35))
        x = t - GAVEL; an = -1.0 + 1.0 * cl((x + .14) / .14) ** 2 if x < 0 else -.7 * math.exp(-((x - .3) / .15) ** 2) * (x < .6); GAV.location = (G + 1.05, 2.85, 4.05); GH.rotation_euler = (0, 0, 0); GAV.rotation_euler = (0, 1.35 * (1 + an) - .1, 0)
        for i, (o, b, f) in enumerate(SITES):
            j, r = i % 3, i // 3; e = ease(t, BOW + i * .05, .3) - .6 * ease(t, BOW + .9 + i * .05, .3); o.location = (G + (j - 1) * 1.85, -.1 - 1.55 * r, hop(t, GAVEL + .02 + i * .03, .35, .5)); o.scale = (1.05,) * 3
            b.rotation_euler = (.75 * e, 0, 0); f.set(t, t < BOW + .9, i)
    elif t < S[5] - .1:                      # 引いていくと、34室も空いている
        e = ease(t, OPEN - .1, 1.7); look(mix((H, 0, HM + 1.4), (H, 0, HM + 2.1), e), mix((H, -8.2, HM + 1.9), (H, -28.5, HM + 4.0), e))
        for i, d in enumerate(HD):
            if i == 0: d.look(t, 0, True); continue
            a = OPEN + .05 + i * .047; up = back(t, a, .25); d.look(t, 0 if t > a else 1, ph=i); d.o.location = (0, -.55 * up + .0, hop(t, a, .35, .35) + hop(t, ALL + .15 + (i % 5) * .05, .35, .35))
            if t > ALL: d.o.rotation_euler = (0, .07 * math.sin(t * 9 + i), 0)
        SG.location = (H, -.75, HM + .62); SG.scale = (.85,) * 3
    elif t < S[6] - .1:                      # 「このサイトでは」1室
        e = ease(t, S[5], 1.4); look((H, 0, HM + 1.5), mix((H, -8.0, HM + 1.8), (H, -13.4, HM + 2.2), e)); FRM.location = (H, -.75, HM); SG.location = (H, -.85, HM + .62); SG.scale = (.85,) * 3
        for i, d in enumerate(HD): d.look(t, 0, i == 0, ph=i); d.o.location = (0, -.4 if i else 0, (.18 * abs(math.sin(t * 6 + i))) * (i > 0)); d.o.rotation_euler = (0, .08 * math.sin(t * 7 + i) * (i > 0), 0)
    else:                                    # 止まって確かめる → 貯金箱
        z = t > STOP + .75; look((K, 0, 1.7), mix((K, -10.4, 3.0), (K, -9.6, 2.8), ease(t, STOP, .15)))
        for o in PED: o.location = HIDE
        e = ease(t, S[6] - .1, STOP - S[6] + .1); ME.put((K - 3.4 + 2.4 * e, -1.6, 0), t, not z, 1.25, .5 * (not z), e < 1); ME.hands((0, 0, 0), (.1, -.2, .8) if not z else (.1, 0, .2))
        q = back(t, STOP + .7, .35); PIG.location = (K + 1.15, -.9, 0) if t > STOP + .7 else HIDE; PIG.scale = (max(.01, q) * 1.05,) * 3; PGF.set(t)
        for i, c in enumerate(COINS):
            a = STOP + 1.05 + i * .2; x = (t - a) / .5
            if 0 < x < 1: c.location = (K + 1.15, -.9, 2.0 + 3.4 * (1 - x)); c.rotation_euler = (math.pi / 2, 0, t * 9)

run(update, dict(sl=(-.75, -.25, .72), sr=(.75, -.25, .72), ul=(-.75, -.25, 3.35), ur=(.75, -.25, 3.35), hl=(H - .64, -.8, HM + .62), hr=(H + .64, -.8, HM + .62), sign=(0, -.25, .72), signup=(0, -.25, 3.35), one=(1.4, -2.2, 1.05), key1=(K + 1.45, 0, 4.0), keys=(K - 1.45, 0, 3.1), hsign=(H, -.8, HM + .62), frame=(H, -.8, HM + 2.95), gav=(G + 1.6, 2.8, 4.4), me=(K - 1.0, -1.6, 2.9)), manga=True)
