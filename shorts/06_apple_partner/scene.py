"""アップル3人目の創業者：1割を手放す → 契約書が金の山に → ガレージの3人 → 円グラフの1割 → 12日で逃げる → 借金の怪物 → 狙われるのは1人だけ → 虫めがねで契約書 → 冒頭へ
本人の似顔絵や会社のロゴは使わない"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../common"))
from comic import *
from comic_cast import *
P = json.load(open(f"{W}/phrases.json")); JA = len(P[0]) == 4
def at(i, q, k=0):
    """i文目の q句目（小数は句の途中）の時刻"""
    j = int(q); p = P[i]; return S[i] + k + (p[-1][1] if j >= len(p) else p[j][0] + (p[j][1] - p[j][0]) * (q - j))
GO, GO2, DKP, WHT = M("FFC928"), M("FFE58A"), M("4A2F6B"), M("FFFFFF")

def floor(x, c): box((18, 15, .3), (x, -2.5, -.15), M(c), bevel=0)
class Paper:
    """契約書のキャラ"""
    def __init__(s):
        s.o = empty(HIDE); box((1.7, .14, 2.3), (0, 0, 1.15), M("FFFDF4"), s.o, .05); box((1.1, .05, .16), (0, -.08, 2.0), M("3A4A78"), s.o, .01)
        [box((w, .05, .07), (x, -.08, z), M("A9B4CC"), s.o, .01) for w, x, z in ((1.25, 0, 1.76), (1.25, 0, .62), (.7, -.27, .42))]
        cyl(.2, .05, (.5, -.09, .36), M("FF3B3B"), s.o, rot=(math.pi / 2, 0, 0), v=24); s.f = Face(s.o, 0, -.12, 1.24, 1.35)
    def put(s, loc, t, k=1, rot=0, sad=False): s.o.location = loc; s.o.scale = (k,) * 3; s.o.rotation_euler = (0, rot, 0); s.f.set(t, sad)
class Man(Person):
    """主人公：ネクタイの年上の人"""
    def __init__(s):
        super().__init__(3); box((.17, .08, .5), (0, -.43, .72), M("FF3B5F"), s.b, .02); box((.2, .1, .13), (0, -.42, 1.0), M("D81E46"), s.b, .02)
        s.sw = [ball(.09, HIDE, M("8FE0FF"), None, (.8, .8, 1.3), 12) for _ in range(4)]
    def sweat(s, t, loc, on):
        for i, d in enumerate(s.sw):
            u = (t * 1.7 + i / 4) % 1; q = (-1, 1)[i % 2]; d.location = (loc[0] + q * (.6 + .5 * u), loc[1] - .3, loc[2] + 1.9 + .6 * math.sin(math.pi * u * .8)) if on else HIDE
class Debt:
    """借金の怪物"""
    def __init__(s):
        s.o = empty(HIDE); ball(1.5, (0, 0, 1.6), DKP, s.o, (1.1, .8, 1.1), 40)
        for q in (-1, 1):
            c = [(q * .75, -.1, 2.9), (q * 1.05, -.1, 3.35), (q * 1.0, -.1, 3.75)]
            for a, r in zip(c, (.26, .18, .1)): ball(r, a, M("FFB400"), s.o, (1, 1, 1.4), 16)
            ball(.36, (q * .52, -1.02, 2.1), WHT, s.o, (1, .5, 1)); ball(.15, (q * .45, -1.22, 2.05), M("FF2222"), s.o); b = box((.75, .16, .16), (q * .52, -1.15, 2.5), M("1E1233"), s.o, .03); b.rotation_euler = (0, q * -.42, 0)
        ball(.72, (0, -.92, 1.25), M("1E1233"), s.o, (1.1, .5, .55))
        for i in range(5): prism([(-.13, .14), (.13, .14), (0, -.16)], .1, (-.52 + i * .26, -1.28, 1.5 - .03 * abs(i - 2)), WHT, s.o, .01)
        s.h = [empty((0, 0, 0), s.o) for _ in (0, 1)]
        for h in s.h: ball(.42, (0, 0, 0), M("5F3F88"), h); [ball(.17, (x, -.2, .32), M("5F3F88"), h, (1, 1, 1.5), 14) for x in (-.27, 0, .27)]
    def put(s, loc, t, k=1, reach=0):
        s.o.location = loc; s.o.scale = (k, k, k * (1 + .03 * math.sin(t * 6)))
        for q, h in zip((-1, 1), s.h): h.location = (q * (1.85 + .15 * math.sin(t * 5 + q) - .3 * reach), -.7 - 1.0 * reach, 1.9 + .3 * math.sin(t * 7 + q) + .3 * reach); h.rotation_euler = (.5 * reach, 0, 0)
class House:
    def __init__(s): s.o = empty(HIDE); box((1.5, 1.2, 1.15), (0, 0, .58), M("FFF1D0"), s.o, .04); prism([(-1.0, 0), (1.0, 0), (0, .85)], 1.45, (0, 0, 1.13), M("FF5A5F"), s.o, .04); box((.3, .3, .6), (.5, .1, 1.75), M("C47F3A"), s.o, .02); s.f = Face(s.o, 0, -.62, .68, 1.2)
class Pig:
    def __init__(s):
        s.o = empty(HIDE); ball(.5, (0, 0, .55), M("FF9FB8"), s.o, (1.2, 1, .95), 32); cyl(.17, .14, (0, -.52, .5), M("FF7B9C"), s.o, rot=(math.pi / 2, 0, 0), v=24); [ball(.09, (x, -.1, .1), M("FF7B9C"), s.o, (1, 1, 1.5), 12) for x in (-.3, .3)]
        [prism([(-.13, 0), (.13, 0), (0, .24)], .1, (x, -.1, .95), M("FF7B9C"), s.o, .02) for x in (-.28, .28)]; box((.3, .1, .05), (0, -.05, 1.03), M("8D3A55"), s.o, .01); s.f = Face(s.o, 0, -.5, .72, .95, cheeks=False)
def coin(r=.27): e = empty(HIDE); cyl(r, .1, (0, 0, 0), GO, e, rot=(math.pi / 2, 0, 0), v=28); cyl(r * .68, .13, (0, 0, 0), GO2, e, rot=(math.pi / 2, 0, 0), v=28); return e
def wedge(a0, a1, r, d, m, par): return prism([(0, 0)] + [(r * math.cos(q), r * math.sin(q)) for q in (a0 + (a1 - a0) * i / 28 for i in range(29))], d, (0, 0, 0), m, par, .04)
class Lens:
    def __init__(s):
        s.o = empty(HIDE); bpy.ops.mesh.primitive_torus_add(major_radius=.95, minor_radius=.1, location=(0, 0, 0), rotation=(math.pi / 2, 0, 0), major_segments=48); fin(bpy.context.object, M("FF7A00"), s.o); h = cyl(.13, 1.2, (.0, 0, -1.55), M("8D5A3B"), s.o)

WAY, JO, OZ = Man(), Person(1), Person(2); WAY2, JO2, OZ2 = Man(), Person(1), Person(2); PA = Paper(); DB = Debt(); DB2 = Debt(); HO, HO2 = House(), House(); PG, PG2 = Pig(), Pig(); LN = Lens(); CO = [coin() for _ in range(26)]
floor(0, "FFF0C9"); MT = empty((0, 2.2, 0)); _r = random.Random(3)      # 金の山
for lv in range(9):
    w = 3.3 - lv * .36
    for i in range(max(1, int(w * 2.5))): x = -w + 2 * w * (i + .5) / max(1, int(w * 2.5)); e = coin(.42); e.parent = MT; e.location = (x + _r.uniform(-.1, .1), _r.uniform(-.5, .1) - .25 * (8 - lv) * .3, .3 + lv * .62); e.rotation_euler = (_r.uniform(-.3, .3), _r.uniform(-.4, .4), _r.uniform(-.4, .4))
A1 = 200; floor(A1, "A8DB7A"); box((5.4, 2.4, 3.2), (A1, 2.0, 1.6), M("FFE6B8"), bevel=.04); prism([(-3.1, 0), (3.1, 0), (0, 1.7)], 2.9, (A1, 2.0, 3.15), M("C8553D")); box((3.8, .1, 2.6), (A1, .78, 1.3), M("5B4636"), bevel=.02); [box((3.7, .08, .09), (A1, .72, z), M("8D6E55"), bevel=0) for z in (2.15, 2.45)]
box((1.9, .8, .14), (A1, -.1, 1.0), M("C47F3A")); [box((.14, .6, .95), (A1 + x, -.1, .48), M("8D5A3B")) for x in (-.8, .8)]; CP = empty((A1, -.1, 1.07)); box((1.1, .6, .7), (0, 0, .36), M("E8A95B"), CP, .05); box((.78, .06, .42), (0, -.31, .42), M("22304F"), CP, .02)
A2 = 400; floor(A2, "D9ECFF"); PIE = empty((A2 - .35, .4, 3.25)); a0 = -math.radians(66); a1 = -math.radians(30); mid_ = (a0 + a1) / 2; R_ = 1.95
wedge(a1, a1 + math.radians(162), R_, .5, M("4FA3FF"), PIE); wedge(a1 + math.radians(162), a0 + 2 * math.pi, R_, .5, M("2EC4B6"), PIE); SL = empty((0, 0, 0), PIE); wedge(a0, a1, R_, .56, M("FFD23F"), SL); SLF = Face(SL, 1.38 * math.cos(mid_), -.3, 1.38 * math.sin(mid_), .85)
A3 = 600; floor(A3, "E6E0FF"); CAL = empty((A3 + .75, .2, 0)); box((2.7, .35, 2.9), (0, 0, 2.3), WHT, CAL, .08); box((2.72, .4, .62), (0, -.01, 3.5), M("FF4D4D"), CAL, .06); [cyl(.09, .5, (x, -.1, 3.85), M("5B6275"), CAL, v=14) for x in (-.8, .8)]; [box((.16, .3, .9), (x, .1, .42), M("8D5A3B"), CAL) for x in (-.9, .9)]
A3B = 800; floor(A3B, "9BE08A")
A4 = 1000; floor(A4, "8D84B8")
A5 = 1200; floor(A5, "FFEDB8"); A5B = 1400; floor(A5B, "8D84B8")
A6 = 1600; floor(A6, "FFF0C9")

# ---------- 時間割 ----------
CUT = [s - .12 for s in S]
BIG = at(0, 2, -.05) if JA else at(0, 1, -.05); MAX = at(0, 3, .05) if JA else at(0, 1.45)
JN = (S[1] + .05, S[1] + .4, S[1] + .75) if JA else (S[1] + .05, S[1] + .55, S[1] + 1.05); TEN = at(2, 2, .05) if JA else at(2, 1, .02); RUN = at(3, 2, -.05) if JA else at(3, 1, .1)
GRB = at(4, 1, .15) if JA else at(4, 1, .3); ONLY = at(5, 2, -.05) if JA else at(5, 1, -.05); LOSS = at(6, 1, 0) if JA else at(6, 1, 0); KEY = at(6, 2, -.05) if JA else at(6, 1.62); BACK = END - .42
json.dump(dict(cut=CUT, big=BIG, max=MAX, jn=JN, ten=TEN, run=RUN, grb=GRB, only=ONLY, loss=LOSS, key=KEY, back=BACK), open(f"{W}/events.json", "w"))
HC = ((0, 0, 2.2), (0, -13.0, 3.6))
def hero(t):
    """冒頭と最後の画：うれしそうに小銭をかかげる人と、契約書"""
    WAY.put((-1.45, -1.2, .18 * abs(math.sin(t * 7))), t, 3, arm=1, k=1.3); PA.put((1.35, -.6, .25 + .12 * math.sin(t * 5)), t, 1.15, .07 * math.sin(t * 4)); MT.location = (0, 2.2, -8)
    for i in range(3): CO[i].location = (-1.45 + (i - 1) * .62, -1.5, 3.35 + .16 * math.sin(t * 9 + i * 1.3) + (.18 if i == 1 else 0)); CO[i].rotation_euler = (0, 0, t * 5 + i)
def update(t):
    for p in (WAY, JO, OZ, WAY2, JO2, OZ2): p.off()
    for m in (WAY, WAY2): m.sweat(t, (0, 0, 0), False)
    for o in CO + [q.o for q in (PA, DB, DB2, HO, HO2, PG, PG2, LN)]: o.location = HIDE
    if t < CUT[1]:
        hero(t)
        if t < BIG: z = .9 * ease(t, 0, .6); return [dict(cam=(HC[0], (0, HC[1][1] + z, 3.6)), poly=FULL, bg=("burst", "A5DCFF", "7CC6F7"), anc=dict(co=(-1.45, -1.5, 3.9), pa=(1.35, -.6, 3.2)))]
        g = back(t, BIG, .7); h = max(0, t - MAX); sh = .13 * math.exp(-(t - BIG) * 3) * math.sin(t * 60); MT.location = (0, 2.2, -7 + 7 * ease(t, BIG, .8)); [setattr(c, "location", HIDE) for c in CO[:3]]
        PA.put((0, .2, .9 + 1.7 * g + .1 * math.sin(t * 6)), t, 1.15 + .45 * g, .06 * math.sin(t * 5)); w = (-1.6, -2.4, 0); WAY.put(w, t, 3, sad=True, hands=[(-.42, -.5, 1.2), (.42, -.5, 1.2)], k=1.05); WAY.sweat(t, w, True)
        for i, c in enumerate(CO): u = (t * .8 + i * .618) % 1; c.location = ((i * 7 % 26 / 12.5 - 1) * 3.4, -.6 - (i % 3) * .5, 7.6 - 8.2 * u); c.rotation_euler = (t * 6 + i, 0, t * 5 + i)
        return [dict(cam=((0, 0, 2.7 + sh), (0, -13.4, 3.7)), poly=FULL, bg=("burst",), anc=dict(way=(-1.6, -2.4, 2.5)))]
    if t < CUT[2]:
        for p, x, j, i in zip((JO, OZ, WAY), (-1.95, 1.95, .0), JN, (1, 2, 3)):
            q = ease(t, j - .3, .35); y = -1.0 if p is not WAY else -2.0; p.put((A1 + x, y, 5.5 * (1 - q) + hop(t, j + .05, .35, .3)), t, i, k=1.12, arm=1 if t > JN[2] + .5 else None, sq=.2 * math.exp(-max(0, t - j - .05) * 8) if t > j + .05 else 0)
        return [dict(cam=((A1, 0, 2.3), (A1, -13.4 + .7 * ease(t, CUT[1], 1.5), 3.9)), poly=FULL, bg=("dots",), anc=dict(pc=(A1, -.4, 2.0), top=(A1, .5, 4.9), jo=(A1 - 1.95, -1, 2.6)))]
    if t < CUT[3]:
        g = back(t, TEN - .05, .35) if t > TEN - .05 else 0; PIE.rotation_euler = (0, 0, .12 * math.sin(t * 3)); s = .75 * g; SL.location = (.55 * g, -1.3 * g, .15 * g); SL.scale = (1 + .1 * g,) * 3; SLF.set(t)
        JO.put((A2 - 2.15, -1.2, 0), t, 1, k=.95); OZ.put((A2 - .75, -1.5, 0), t, 2, k=.95); WAY.put((A2 + 1.95, -1.3, .3 * abs(math.sin((t - TEN) * 8)) if t > TEN else 0), t, 3, arm=1 if t > TEN else None, k=1.1)
        c = PIE.location; f = lambda a, r: (c[0] + r * math.cos(a), -.1, c[2] + r * math.sin(a)); return [dict(cam=((A2, 0, 2.6), (A2, -13.2 + .7 * ease(t, TEN, .3), 3.7)), poly=FULL, bg=("burst", "A5DCFF", "7CC6F7") if t < TEN else ("burst",), anc=dict(a=f(a1 + math.radians(81), 1.15), b=f(a1 + math.radians(243), 1.15), c=(A2 + 1.35, -1.4, 3.05)))]
    if t < CUT[4]:
        e = ease(t, RUN - .05, .22); u, d = split(e, 900); WAY.put((A3 - 1.75, -1.2, 0), t, 3, sad=True, hands=[(-.35, -.5, 1.45), (.35, -.5, 1.45)], k=1.2); WAY.sweat(t, (A3 - 1.75, -1.2, .3), True)
        r = [dict(cam=((A3, 0, 2.2 + .2 * e), (A3, -12.4, 3.5)), poly=u, bg=("gloom", "C9C2F0", "9A90D0"), anc=dict(cal=(A3 + .75, 0, 2.05), w=(A3 - 1.75, -1.2, 2.7)))]
        if e > .02:
            q = t - RUN; x = A3B - 1.0 + 1.6 * q; WAY2.put((x, -.8, .28 * abs(math.sin(t * 15))), t, 3, sad=True, hands=[(-.5, -.45 * math.sin(t * 15), 1.0), (.5, .45 * math.sin(t * 15), 1.0)], rot=.22, k=1.35, turn=.9); WAY2.sweat(t, (x - .4, -.8, .2), True)
            r.append(dict(cam=((A3B, 0, 1.0), (A3B, -11.6, 2.2)), poly=d, bg=("speed",), anc=dict(rn=(x, -.8, 3.0))))
        return r
    if t < CUT[5]:
        q = ease(t, CUT[4], .7); g = ease(t, GRB - .1, .4); DB.put((A4, 1.9, -3.2 * (1 - q)), t, 1.35 + .12 * g, g); l = 1.0 * g; w = .1 * math.sin(t * 30) * g
        HO.o.location = (A4 - 1.75 + w + .25 * g, -.8, 1.1 * g); HO.o.rotation_euler = (0, .12 * math.sin(t * 13) * g, 0); HO.f.set(t, True); PG.o.location = (A4 + 1.8 - w - .25 * g, -.9, 1.25 * g); PG.o.scale = (1.2,) * 3; PG.o.rotation_euler = (0, -.15 * math.sin(t * 12) * g, 0); PG.f.set(t, True)
        WAY.put((A4, -2.3, 0), t, 3, sad=True, arm=1 if g > .5 else None, hands=None if g > .5 else [(-.36, -.5, 1.45), (.36, -.5, 1.45)], k=1.1); WAY.sweat(t, (A4, -2.3, 0), True)
        return [dict(cam=((A4, 0, 2.6), (A4, -13.4 + .8 * g, 3.5)), poly=FULL, bg=("gloom", "7A6BB0", "3B2C66"), anc=dict(db=(A4, .6, 5.5), ho=(HO.o.location[0], -1.4, HO.o.location[2] - .05), pg=(PG.o.location[0], -1.4, PG.o.location[2] - .05)))]
    if t < CUT[6]:
        e = ease(t, ONLY - .05, .22); u, d = split(e, 900)
        for p, x, i in ((JO, -1.25, 1), (OZ, 1.25, 2)): p.put((A5 + x, -.8, .12 * abs(math.sin(t * 6 + i))), t, i, hands=[(-.95, -.25, 1.15), (.95, -.25, 1.15)], k=1.35, rot=.06 * math.sin(t * 5 + i))
        r = [dict(cam=((A5, 0, 1.7 + .4 * e), (A5, -11.8 + .6 * e, 3.3)), poly=u, bg=("dots", "FFE3A6", "FFC861"), anc=dict(jo=(A5 - 1.25, -.8, 3.2), oz=(A5 + 1.25, -.8, 3.2)))]
        if e > .02:
            DB2.put((A5B + .1, 2.0, -.2), t, 1.15, .2 + .2 * math.sin(t * 8)); HO2.o.location = (A5B - 1.95, -.7, 0); HO2.f.set(t, True); PG2.o.location = (A5B + 1.95, -.9, 0); PG2.o.scale = (1.15,) * 3; PG2.f.set(t, True); WAY2.put((A5B, -1.7, 0), t, 3, sad=True, hands=[(-1.0, -.1, 1.0), (1.0, -.1, 1.0)], k=1.0); WAY2.sweat(t, (A5B, -1.7, 0), True)
            r.append(dict(cam=((A5B, 0, .55), (A5B, -13.2, 2.4)), poly=d, bg=("gloom", "7A6BB0", "3B2C66"), anc=dict(me=(A5B, -1.7, 2.3))))
        return r
    if t < BACK:
        g = ease(t, LOSS - .05, .4); PA.put((A6, 0, .75), t, 1.55, .03 * math.sin(t * 4), sad=False); DB.put((A6 + 2.1, .9, .15 - 3.4 * (1 - g)), t, .68, 0)
        for i in range(12): CO[i].location = (A6 - 2.35 + (i % 4 - 1.5) * .42 + .1 * (i // 4), -.5, .3 + (i // 4) * .48 + .06 * abs(math.sin(t * 8 + i))); CO[i].rotation_euler = (0, 0, .3 * math.sin(t * 3 + i))
        k = ease(t, KEY, .35); p = mix(mix((A6 - 2.0, -2.2, 2.0), (A6 + 1.6, -2.2, 2.35), g), (A6, -2.4, 3.0), 0); LN.o.location = (p[0], p[1], p[2] + .06 * math.sin(t * 7)); LN.o.rotation_euler = (0, -.45, 0); LN.o.scale = (1.0 + .1 * k,) * 3
        hx = LN.o.location[0] + .98; WAY.put((A6 - .6 + 1.0 * g * .6, -2.9, .2 * abs(math.sin((t - KEY) * 8)) if t > KEY else 0), t, 3, arm=1 if t > KEY else None, k=1.0)
        return [dict(cam=((A6, 0, 2.2), (A6, -13.6 + .6 * g, 3.6)), poly=FULL, bg=("burst", "A5F0E0", "5AD6C0") if t < KEY else ("burst",), anc=dict(co=(A6 - 2.2, -.5, 1.9), db=(A6 + 1.9, .5, 3.1), pa=(A6, -.2, 4.4)))]
    hero(t); return [dict(cam=HC, poly=FULL, bg=("burst", "A5DCFF", "7CC6F7"), anc=dict(co=(-1.45, -1.5, 3.9)))]
run(update)
