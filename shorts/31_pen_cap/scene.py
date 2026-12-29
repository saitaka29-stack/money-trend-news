"""ペンのキャップの穴：のぞきこむ穴 → インク？ → 空気の通り道 → 穴のない時代 → 穴あけ工場 → 気をつけて！ → クッション"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../common"))
from comic import *
from comic_cast import *
P = json.load(open(f"{W}/phrases.json")); JA = any("ぁ" <= c <= "ん" for c in json.load(open(f"{W}/lines.json"))[0])
def tm(i, q):
    j = int(q); p = P[i]
    return S[i] + (p[-1][1] if j >= len(p) else p[j][0] + (p[j][1] - p[j][0]) * (q - j))
def mouth(f, parent, loc, r=.16): return ball(r, loc, M("7A1020"), parent, (1, .4, 1.1))
class Cap:
    """キャップのキャラ：筒＋クリップ＋てっぺんの穴"""
    def __init__(s, c="2F6BFF", hole=True, hero=False):
        m = M(c); d = M("1D47B8" if c == "2F6BFF" else "8A8FA3"); s.o = empty(); s.b = empty((0, 0, 0), s.o)
        bpy.ops.mesh.primitive_cone_add(radius1=.84, radius2=.5, depth=3.7, location=(0, 0, 2.05), vertices=48); fin(bpy.context.object, m, s.b, .1); cyl(.9, .26, (0, 0, .26), d, s.b, .08); s.ring = cyl(.42, .1, (0, 0, 3.92), d, s.b, .03)
        s.h = cyl(.27, .1, (0, 0, 3.95), M("14110F"), s.b, 0); s.h.hide_render = not hole
        c_ = empty((-.56, .05, 3.72), s.b); c_.rotation_euler = (0, .105, 0); box((.17, .42, 2.75), (-.2, 0, -1.25), M("FFFFFF" if c != "A9AFC2" else "D5D8E4"), c_, .07); box((.5, .42, .2), (0, 0, .06), M("FFFFFF" if c != "A9AFC2" else "D5D8E4"), c_, .06); ball(.17, (-.16, 0, -2.5), M("FFFFFF" if c != "A9AFC2" else "D5D8E4"), c_)
        s.f = Face(s.b, 0, -.74, 1.62, 1.55); s.mo = mouth(s.f, s.b, HIDE); s.hd = [ball(.2, (q * 1.35, -.2, 1.2), m, s.b) for q in (-1, 1)]
        if hero:
            s.cp = prism([(-.6, 2.7), (.6, 2.7), (1.35, .3), (.5, .5), (0, .25), (-.5, .5), (-1.35, .3)], .08, (0, 1.0, 0), M("FF4D4D"), s.b, .02)
    def put(s, loc, t, k=1, sad=False, open_=False, arm=0, j=0, sq=0, tilt=0, turn=0, ph=0):
        s.o.location = loc; s.o.scale = (k * (1 + sq * .6), k * (1 + sq * .6), k * (1 - sq)); s.o.rotation_euler = (tilt, 0, turn); s.b.location.z = j; s.f.set(t, sad, ph)
        if open_: s.f.m[0].hide_render = s.f.m[1].hide_render = True; s.mo.location = (0, -.76, 1.42)
        else: s.mo.location = HIDE
        for q, h in zip((-1, 1), s.hd): h.location = (q * 1.38, -.25, 1.1 + 1.3 * arm + .08 * math.sin(t * (20 if arm else 6) + q))
    def off(s): s.o.location = HIDE
HERO = Cap(hero=True); SAD = [Cap("A9AFC2", False) for _ in range(3)]; CONV = [Cap(c, True) for c in ("2F6BFF", "FF5A5F", "2EC4B6", "FFB400")]
class Ink:
    def __init__(s):
        s.o = empty(); m = M("2C2F8F"); ball(.95, (0, 0, .95), m, s.o, (1, .85, .95), 36); bpy.ops.mesh.primitive_cone_add(radius1=.72, radius2=0, depth=1.35, location=(0, 0, 2.05)); fin(bpy.context.object, m, s.o)
        s.f = Face(s.o, 0, -.83, 1.0, 1.7, WHITE); s.hd = [ball(.2, (q * 1.15, -.2, .9), m, s.o) for q in (-1, 1)]
        for e in s.f.eyes: ball(.045, (0, -.06, 0), EYE, e, seg=12)
    def put(s, loc, t, k=1, sad=False, arm=0, rot=0): s.o.location = loc; s.o.scale = (k,) * 3; s.o.rotation_euler = (0, rot, 0); s.f.set(t, sad); s.hd[1].location.z = .9 + 1.7 * arm + .12 * math.sin(t * 16) * arm
class Wind:
    """風の子"""
    def __init__(s):
        s.o = empty(); m = M("7FDCFF"); ball(.42, (0, 0, 0), m, s.o, (1.05, .8, 1), 28); [ball(r, (x, .1, z), m, s.o, seg=18) for r, x, z in ((.27, -.4, -.08), (.27, .4, -.08), (.2, .12, .42), (.12, .02, .68))]; s.f = Face(s.o, 0, -.36, .04, 1.0)
    def put(s, loc, t, k=1, ph=0): s.o.location = loc; s.o.scale = (k,) * 3; s.o.rotation_euler = (0, .25 * math.sin(t * 9 + ph), 0); s.f.set(t, False, ph)
INK = Ink(); WI = [Wind() for _ in range(6)]; KID = Person(0); MOM = Person(1); PP = [Person(i) for i in (2, 3)]
# ---------- 机 ----------
box((30, 24, .3), (0, 4, -.15), M("FFE3B8"), bevel=0)
BIG = Cap(); PEN = empty((2.0, 3.9, .62)); cyl(.55, 7, (0, 0, 0), M("FFF7E0"), PEN, .05, (math.pi / 2, 0, 0)); bpy.ops.mesh.primitive_cone_add(radius1=.55, radius2=.1, depth=1.1, location=(0, -4.05, 0), rotation=(math.pi / 2, 0, 0)); fin(bpy.context.object, M("FFD23F"), PEN); ball(.13, (0, -4.62, 0), M("2C2F8F"), PEN); PEN.rotation_euler = (0, 0, .08)
# ---------- 断面図：管の中のキャップ ----------
TX = 200; [box((3.2, 1.4, 14), (TX + q * 3.75, .6, 2.5), M("FF9FB2"), None, .1) for q in (-1, 1)]; [ball(.75, (TX + q * 2.45, .3, -3.6 + i * 1.75), M("FF8AA2"), None, (.55, .8, 1), 20) for q in (-1, 1) for i in range(8)]
SEC = empty((TX, 0, 0)); m = M("2F6BFF"); dd = M("1D47B8")
for q in (-1, 1): box((.42, 1.0, 4.6), (q * 1.5, 0, 0), m, SEC, .06); box((.95, 1.0, .5), (q * 1.02, 0, 2.45), m, SEC, .06); box((.6, 1.1, .5), (q * 1.55, 0, -2.2), dd, SEC, .06)
SF = Face(SEC, -1.02, -.53, 2.47, .55)
# ---------- 穴のない時代 ----------
GX = 400; box((30, 24, .3), (GX, 4, -.15), M("7D86AD"), bevel=0); NP = empty((GX, 1.8, 5.9)); box((5.6, .12, 3.4), (0, 0, 0), M("F4EFE2"), NP, .03)
[box((w_, .06, .16), (x, -.09, z), M("8C8798"), NP, 0) for w_, x, z in ((2.2, -1.4, -.35), (2.2, -1.4, -.75), (2.2, -1.4, -1.15))]; box((2.1, .06, 1.5), (1.4, -.09, -.7), M("C9C4D6"), NP, .02); cyl(.3, .06, (1.4, -.13, -.5), M("5B5670"), NP, 0, (math.pi / 2, 0, 0))
# ---------- 穴あけ工場 ----------
FX = 600; box((30, 24, .3), (FX, 4, -.15), M("CFF1E4"), bevel=0); box((16, 2.6, .8), (FX, 0, .5), M("5B5670"), None, .1); DOT = [box((.35, 2.62, .1), (0, 0, 0), M("FFD23F"), None, 0) for _ in range(9)]
PRS = empty(); box((1.9, 1.9, 1.1), (0, 0, 1.5), M("FF7A00"), PRS, .15); cyl(.36, 1.1, (0, 0, .5), M("DDE3EE"), PRS, .02); cyl(.3, 6, (0, 0, 5), M("8A8FA3"), PRS, 0); PF = Face(PRS, 0, -.97, 1.55, 1.5)
# ---------- 庭 ----------
HX = 800; box((40, 24, .3), (HX, 4, -.15), M("BDEB9A"), bevel=0); BAN = empty(); [(lambda o: setattr(o, "rotation_euler", (0, 0, i * 2.094)))(box((.9, .3, .12), (math.cos(i * 2.094) * .4, math.sin(i * 2.094) * .4, .08), M("FFD93B"), BAN, .05)) for i in range(3)]; cyl(.17, .5, (0, 0, .3), M("FFD93B"), BAN, .05)
CUS = empty(); CB = ball(1, (0, 0, .62), M("FF8FC0"), CUS, (2.3, 1.7, .7), 40); CF = Face(CUS, 0, -1.68, .62, 1.6); [ball(.2, (q * 2.25, 0, .62), M("FFD23F"), CUS) for q in (-1, 1)]
TREE = [(cyl(.22, 1.6, (HX + x, 7, .8), M("9C6A3E")), ball(1.3, (HX + x, 7, 2.5), M("5CC46B"), seg=28)) for x in (-5, 4.6)]

# ---------- 時間割 ----------
CUT = [s - .12 for s in S]; NO = tm(1, 1) - .05; PASS = tm(2, 2 if JA else 1) - .15; SADT = tm(3, 1); PUN = tm(4, 1 if JA else .35); STA = tm(4, 2.1 if JA else 1); SLIP = tm(5, 1.15); SAFE = tm(6, .45 if JA else 1); KIND = tm(6, 2); DROP = END - .3
PT = [PUN + i * .62 for i in range(5)]
json.dump(dict(cut=CUT, no=NO, go=PASS, sad=SADT, pun=PUN, pt=PT, sta=STA, slip=SLIP, safe=SAFE, kind=KIND, drop=DROP), open(f"{W}/events.json", "w"))
def hole_shot(t, z):
    BIG.put((-.45, 0, 0), t, 1.32, open_=t > .9 and t < CUT[1], tilt=.42, turn=.06 * math.sin(t * 6), arm=1 if .9 < t < CUT[1] else 0)
    return [dict(cam=((.1, -.9 - .5 * z, 2.7 + .9 * z), (.2, -12.4 + 3.4 * z, 8.2 + .9 * z)), poly=FULL, bg=("burst",), anc=dict(h=(-.45, -3.98 * 1.32 * math.sin(.42), 3.98 * 1.32 * math.cos(.42)), f=(0, -2, 2.3)))]
def update(t):
    for p in [HERO, BIG, KID, MOM] + SAD + CONV + PP: p.off()
    for o in [INK.o, SEC, PRS, BAN, CUS] + [w.o for w in WI] + DOT: o.location = HIDE
    if t < CUT[1]: return hole_shot(t, ease(t, .05, CUT[1]))
    if t < CUT[2]:       # インクのため？ → もっと大事！
        n = t > NO; g = ease(t, NO, .3); INK.put((-1.35 - 1.1 * g, -.4 - .0 * g, .35 * abs(math.sin(t * 6)) if not n else 0), t, 1.0, sad=n, arm=0 if n else 1, rot=-.25 * g)
        HERO.put((1.75 - 1.1 * g, 0, .6 * math.sin(math.pi * cl((t - NO) / .35))), t, .75 + .4 * g, arm=g, open_=n and t < NO + .8)
        return [dict(cam=((0, 0, 2.6), (0, -13.2 + .8 * ease(t, NO, .3), 3.6)), poly=FULL, bg=("burst", "A5F0E0", "5AD6C0") if n else ("dots", "D5D2FF", "A9A4F0"), anc=dict(ink=(-1.35 - 1.1 * g, -.4, 3.2), hero=(1.75 - 1.1 * g, 0, 4.0)))]
    if t < CUT[3]:       # 断面：空気の通り道
        e = t > PASS; SEC.location = (TX, 0, .06 * math.sin(t * 5)); SF.set(t)
        for i, w in enumerate(WI):
            if e: u = ((t - PASS) * .75 + i / 6) % 1; first = (t - PASS) * .75 + i / 6 - 1; z = 8.5 - 14 * u; ok = t - PASS > (1 - i / 6) / .75 * .0 ; x = TX + .16 * math.sin(z * 2.2 + i) * (0 if 1.4 < z < 3.6 else 1); w.put((x, -.15, z), t, .72, i)
            else: u = i / 6; w.put((TX + (-1.1 + .55 * (i % 5)), -.3, 6.0 + .5 * (i % 2) + .15 * math.sin(t * 8 + i)), t, .72, i)
        z = ease(t, CUT[2], 1.0); return [dict(cam=((TX, 0, 1.9), (TX, -17.2 + 1.2 * z, 2.1)), poly=FULL, bg=("speed", "FFD9E2", "FFFFFF", "FFC2D0") if e else ("dots", "FFE4EA", "FFC2D0"), anc=dict(h=(TX, 0, 2.5), top=(TX, 0, 6.2), cap=(TX + 1.5, 0, 0)))]
    if t < CUT[4]:       # 穴のない時代
        for i, c in enumerate(SAD): c.put((GX + (i - 1) * 2.35, (0, -.7, 0)[i], .05 * abs(math.sin(t * 4 + i))), t, .82, sad=True, ph=i, sq=.05 + .03 * math.sin(t * 3 + i))
        k = back(t, SADT - .1, .3); NP.location = (GX, 1.8, 5.9 + 7 * (1 - k)); NP.rotation_euler = (0, .06 * math.sin(t * 3), 0)
        return [dict(cam=((GX, 0, 3.5), (GX, -16 + .8 * ease(t, CUT[3], 3), 4.2)), poly=FULL, bg=("gloom",), anc=dict(np=(GX, 1.7, 6.6), c=(GX, -1.4, 3.4)))]
    if t < CUT[5]:       # 穴あけ：ポン！ポン！
        i0 = 0; adv = sum(ease(t, p + .22, .34) for p in PT)      # 1つずつ流れる
        for i, c in enumerate(CONV * 1):
            pass
        for i in range(4):
            n = i + 4 * round((adv - i) / 4); x = FX + (n - adv) * -2.9 * -1; ok = (n < len(PT) and t > PT[n]) if n >= 0 else True; near = n >= 0 and n < len(PT); b = hop(t, PT[n] + .02, .22, .0) if near else 0; sq = .2 * math.exp(-(t - PT[n]) * 12) if near and t > PT[n] else 0
            CONV[i].put((x, 0, .9), t, .66, sad=not ok, sq=sq, arm=1 if ok else 0, ph=i); CONV[i].h.hide_render = not ok
        for i, d in enumerate(DOT): d.location = (FX - 8 + (i * 1.8 + adv * 2.9) % 16.2, 0, .9)
        d = min((abs(t - p) for p in PT), default=9); PRS.location = (FX, 0, 3.55 + 1.5 * cl(d / .2)); PF.set(t)
        return [dict(cam=((FX, 0, 3.0), (FX - .3, -14.2, 6.8)), poly=FULL, bg=("dots", "FFF0B8", "FFD766"), anc=dict(p=(FX, -1, 3.6), l=(FX - 2.9, 0, 4)))]
    if t < CUT[6]:       # 気をつけて！ → ステーン
        e = ease(t, CUT[5] + .15, SLIP - CUT[5] - .2); s = t - SLIP; X0 = HX + .6; bx = X0 + .3
        MOM.put((HX - 2.5, .8, 0), t, 1, sad=t > SLIP, arm=1, k=1.35)
        if s < 0: KID.put((HX - 1.3 + 1.9 * e, -1.6, .3 * abs(math.sin(t * 13))), t, 0, arm=1, k=.95); BAN.location = (bx + .6, -1.7, 0)
        else:
            u = cl(s / .55); KID.put((X0 + .9 * u, -1.6, .15 + 2.3 * math.sin(math.pi * u) + .1), t, 0, sad=True, arm=1, k=.95, rot=-1.45 * u); BAN.location = (bx + .6 + 3 * u, -1.9 - u, 2.5 * math.sin(math.pi * u * .8)); BAN.rotation_euler = (s * 6 if u < 1 else 0, s * 9 if u < 1 else 0, 0)
        sh = .12 * math.exp(-(s - .5) * 7) * math.sin(s * 60) if s > .5 else 0
        return [dict(cam=((HX, 0, 2.7 + sh), (HX, -14.4, 3.6)), poly=FULL, bg=("burst", "FFB08A", "FF7B4A") if s > 0 else ("dots", "BFE9FF", "6CC3F5"), anc=dict(mom=(HX - 2.5, .5, 3.2), kid=(HX + 1.6, -1.6, 2.6)))]
    if t > DROP: return hole_shot(0, 0)
    # クッションにぽふっ
    f = ease(t, CUT[6], SAFE - CUT[6]) ** 2; s = t - SAFE; b = math.exp(-s * 4) * math.cos(s * 14) if s > 0 else 0; CUS.location = (HX, -.6, 0); CB.scale = (2.3 + .25 * b, 1.7, .7 - .22 * b); CF.set(t)
    KID.put((HX, -.6, 7.2 - 6.0 * f if s < 0 else .98 + .5 * abs(math.sin(s * 5)) * math.exp(-s * .8)), t, 0, sit=s > 0, sad=s < 0, arm=1, k=1.05, rot=.5 * math.sin(t * 8) * (1 - f))
    g = back(t, SAFE + .25, .35); HERO.put((HX + 2.2, .9, .1 + .3 * abs(math.sin(t * 6)) - 5 * (1 - g)), t, .72, arm=1); MOM.put((HX - 2.5, .9, 0), t, 1, sad=s < 0, arm=1 if s > 0 else 0, k=1.25)
    return [dict(cam=((HX, 0, 2.8), (HX, -14.4 + .6 * ease(t, SAFE, 2), 3.8)), poly=FULL, bg=("burst", "FFD0E4", "FFA9CC") if s > 0 else ("dots", "BFE9FF", "6CC3F5"), anc=dict(kid=(HX, -.6, 4.1), hero=(HX + 2.2, .5, 3.4)))]
run(update)
