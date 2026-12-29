"""株の誤発注：キーを押したら大損失 → 2005年の証券会社 → 正しい注文 → 1株と61万株が入れかわる → 警告を無視 → 取り消せない → 止まる仕組み → 冒頭へ"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../common"))
from comic import *
from comic_cast import *
P = json.load(open(f"{W}/phrases.json")); JA = any("ぁ" <= c <= "ん" for c in json.load(open(f"{W}/lines.json"))[0])
at = lambda i, j, k=0: S[i] + P[i][j][0] + k
W_, RED, YEL, DKB, GOLD, GRY = M("FFFFFF"), M("FF3B4E"), M("FFD23F"), M("16264A"), M("FFC92E"), M("C9D3E0")
def floor(x, c): box((18, 13, .3), (x, -2.5, -.15), M(c), bevel=0)
def person(i, coat, hair):
    a, b = CL[i % 6], HR[i % 6]; CL[i % 6], HR[i % 6] = coat, hair; p = Person(i); CL[i % 6], HR[i % 6] = a, b; return p
def joined(parts):
    bpy.ops.object.select_all(action="DESELECT")
    for o in parts: o.select_set(True)
    bpy.context.view_layer.objects.active = parts[0]; bpy.ops.object.convert(target="MESH"); bpy.ops.object.join(); o = bpy.context.object; bpy.ops.object.transform_apply(); o.location = HIDE; return o.data
def inst(me, loc=HIDE): o = bpy.data.objects.new("i", me); sc.collection.objects.link(o); o.location = loc; return o

# ---------- 登場人物と小道具 ----------
class Trader:
    """白シャツに赤いネクタイの担当者"""
    def __init__(s):
        s.p = person(3, "F4F7FC", "3A2A20"); b = s.p.b; prism([(-.09, .5), (.09, .5), (.14, .1), (0, -.05), (-.14, .1)], .07, (0, -.45, .46), RED, b, .01); box((.17, .1, .13), (0, -.44, .98), RED, b, .02)
        s.sw = [ball(.075, HIDE, M("6FD3FF"), b, (1, .6, 1.5), 14) for _ in range(4)]; s.ar = [cyl(.1, 1, HIDE, M("F4F7FC"), b, 0, v=16) for _ in "ab"]; s.hb = cyl(.545, .15, HIDE, RED, b, .02)
    def put(s, loc, t, sweat=False, band=False, **k):
        s.p.put(loc, t, 3, **k)
        for q, a, h in zip((-1, 1), s.ar, s.p.h):
            v = Vector((q * .36, -.12, .86)); d = h.location - v
            if d.length > .5: a.location = v + d / 2; a.scale = (1, 1, d.length); a.rotation_euler = d.to_track_quat("Z", "Y").to_euler()
            else: a.location = HIDE
        s.hb.location = (0, .04, 1.72) if band else HIDE
        for i, o in enumerate(s.sw): u = (t * 1.6 + i * .37) % 1; q = -1 if i % 2 else 1; o.location = (q * (.5 + .4 * u), -.35, 1.75 + .45 * math.sin(math.pi * u) - .3 * u) if sweat else HIDE
    def off(s): s.p.off()
class PC:
    """顔のあるパソコン"""
    def __init__(s):
        s.o = empty(); s.b = empty((0, 0, 0), s.o); cyl(.75, .12, (0, 0, .06), GRY, s.o, .03); box((.3, .25, .7), (0, .1, .4), GRY, s.o, .03); box((3.1, .35, 2.15), (0, 0, 1.75), M("E9EEF6"), s.b, .12); box((2.75, .06, 1.8), (0, -.19, 1.75), DKB, s.b, .02)
        s.f = Face(s.b, 0, -.25, 1.72, 1.9, W_, True)
        for e in s.f.eyes:
            for c in e.children: c.scale = (.01,) * 3
    def put(s, loc, t, sad=False, k=1, jig=0, shock=False):
        s.o.location = loc; s.o.scale = (k,) * 3; s.b.location = (jig * math.sin(t * 70), 0, abs(jig) * math.sin(t * 53)); s.b.rotation_euler = (0, jig * .5 * math.sin(t * 61), 0); s.f.set(t, sad)
        if shock: [setattr(e, "scale", (1.35, .5, 1.7)) for e in s.f.eyes]
    def off(s): s.o.location = HIDE
class Key:
    def __init__(s, c, w=1.9): s.o = empty(); box((w + .4, 1.9, .3), (0, 0, .15), M("4A5670"), s.o, .08); s.c = empty((0, 0, 0), s.o); box((w, 1.5, .55), (0, 0, .5), M(c), s.c, .14); s.f = Face(s.c, 0, -.78, .52, 1.0)
    def put(s, loc, t, down=0, k=1, sad=False): s.o.location = loc; s.o.scale = (k,) * 3; s.c.location.z = .22 - .3 * down; s.f.set(t, sad)
    def off(s): s.o.location = HIDE
class Lamp:
    """赤い警告ランプ"""
    def __init__(s):
        s.o = empty(); cyl(.75, .4, (0, 0, .2), M("3A4358"), s.o, .06); cyl(.62, .6, (0, 0, .65), RED, s.o, .02); ball(.62, (0, 0, .95), RED, s.o, seg=32); s.f = Face(s.o, 0, -.6, .82, 1.25)
        s.br = [box((.28, .07, .08), (q * .26, -.62, 1.06), EYE, s.o, .01) for q in (-1, 1)]
        for q, o in zip((-1, 1), s.br): o.rotation_euler = (0, -q * .45, 0)
        s.r = empty((0, 0, .95), s.o); [box((.5, .16, .16), (1.08 * math.cos(q), 0, 1.08 * math.sin(q)), YEL, s.r, .04).__setattr__("rotation_euler", (0, -q, 0)) for q in (math.pi * j / 6 for j in range(7))]; s.t = [ball(.08, HIDE, M("7FE0FF"), s.o, (1, .6, 1.5), 14) for _ in "ab"]
    def put(s, loc, t, on=True, k=1, sad=False, cry=False):
        s.o.location = loc; s.o.scale = (k,) * 3; s.o.rotation_euler = (0, .1 * math.sin(t * 24) if on else 0, 0); s.f.set(t, sad); s.r.scale = (1.0 + .14 * math.sin(t * 26),) * 3 if on else (.01,) * 3
        for q, o in zip((-1, 1), s.br): o.location = (q * .26, -.62, 1.06) if on else HIDE
        for i, o in enumerate(s.t): u = (t * 1.3 + i * .5) % 1; q = 1 if i else -1; o.location = (q * (.32 + .2 * u), -.72, .78 - .5 * u) if cry else HIDE
    def off(s): s.o.location = HIDE
class Share:
    """「株」の証書（文字なしのオリジナル）"""
    def __init__(s): s.o = empty(); box((1.5, .14, 1.9), (0, 0, .95), M("2FAE74"), s.o, .06); box((1.24, .08, 1.62), (0, -.06, .95), M("FFF8E2"), s.o, .02); s.f = Face(s.o, 0, -.13, 1.0, 1.35); [box((w, .04, .06), (0, -.11, z), M("9FD9BD"), s.o, 0) for w, z in ((.8, 1.5), (.9, .42), (.7, .3))]
    def put(s, loc, t, k=1, sad=False, rot=0): s.o.location = loc if k > .05 else HIDE; s.o.scale = (k,) * 3; s.o.rotation_euler = (0, rot, 0); s.f.set(t, sad)
    def off(s): s.o.location = HIDE
class Tag:
    """値札"""
    def __init__(s): s.o = empty(); prism([(-1.15, 0), (1.15, 0), (1.15, 1.35), (.5, 1.95), (-.5, 1.95), (-1.15, 1.35)], .16, (0, 0, 0), YEL, s.o, .05); cyl(.14, .2, (0, 0, 1.62), W_, s.o, 0, (math.pi / 2, 0, 0)); s.f = Face(s.o, 0, -.13, .82, 1.45)
    def put(s, loc, t, k=1, sad=False, rot=0): s.o.location = loc if k > .05 else HIDE; s.o.scale = (k,) * 3; s.o.rotation_euler = (0, rot, 0); s.f.set(t, sad)
    def off(s): s.o.location = HIDE

TR, TR2 = Trader(), Trader(); PC1 = PC(); KY = Key("FFFFFF"); KR = Key("FF5566"); LP = Lamp(); SHR = Share(); TG = Tag(); CO = empty(); cyl(.75, .16, (0, 0, .75), GRY, CO, .04, (math.pi / 2, 0, 0)); cyl(.6, .2, (0, 0, .75), M("DDE5EF"), CO, .02, (math.pi / 2, 0, 0)); COF = Face(CO, 0, -.13, .8, 1.15)
MC = joined([cyl(.27, .09, (0, 0, 0), GOLD, None, .02, (math.pi / 2, 0, 0), 20), cyl(.18, .12, (0, 0, 0), M("FFE58A"), None, .01, (math.pi / 2, 0, 0), 20)])
MB = joined([box((.85, .05, .46), (0, 0, 0), M("63C98B"), None, .02), cyl(.13, .08, (0, 0, 0), M("D9F7E3"), None, .01, (math.pi / 2, 0, 0), 20)])
MS = joined([box((.62, .07, .8), (0, 0, 0), M("2FAE74"), None, .02), box((.5, .06, .67), (0, -.03, 0), M("FFF8E2"), None, .01)] + [ball(.045, (q * .11, -.08, .03), EYE, None, seg=8) for q in (-1, 1)])
CN = [inst(MC) for _ in range(26)]; BL = [inst(MB) for _ in range(20)]; SS = [inst(MS) for _ in range(90)]
# ---------- 舞台 ----------
floor(0, "FFE3D6"); A1 = 200; floor(A1, "DCEBFA"); DESK = box((5.0, 1.9, 1.0), (A1, -.2, .5), M("D79A55"), bevel=.08); box((5.3, 2.1, .16), (A1, -.2, 1.05), M("F0BE7C"), bevel=.05); box((1.9, .1, 1.4), (A1 - 1.3, 3.0, 4.6), W_, bevel=.05); line([(A1 - 2.0, 2.9, 4.4), (A1 - 1.6, 2.9, 4.7), (A1 - 1.2, 2.9, 4.5), (A1 - .6, 2.9, 5.0)], .05, M("2F8CFF"))
A2 = 400; floor(A2, "E6F7DC")
for x, c in ((-1.45, "4FA3FF"), (1.45, "FF9B2F")): cyl(1.2, .55, (A2 + x, 0, .27), M(c), None, .06, v=48)
A3 = 600; floor(A3, "FFD9D0"); KB = box((3.0, 1.0, .22), (A3, -1.75, .95), M("4A5670"), bevel=.06); KS = [box((.24, .2, .12), HIDE, W_, bevel=.03) for _ in range(30)]; A3b = 700; floor(A3b, "C9CFE6"); A4 = 800; floor(A4, "FFE9B0"); A4b = 900; floor(A4b, "E2E8F5"); A5 = 1000; floor(A5, "FFE0E4")
A5b = 1100; floor(A5b, "CBD3E8"); SV = empty((A5b, 0, 0)); box((2.5, 1.5, 3.1), (0, 0, 1.55), M("5B6B95"), SV, .14); box((2.1, .1, 1.35), (0, -.74, 1.95), DKB, SV, .03); SVF = Face(SV, 0, -.82, 1.98, 1.6, W_); [box((1.9, .1, .16), (0, -.76, z), M("8FA0C8"), SV, .02) for z in (.45, .75, 1.05)]; SA = [box((.32, .32, 1.9), HIDE, M("7B8CB8"), SV, .1) for _ in "ab"]
A6 = 1200; floor(A6, "D9F5EC"); GT = empty((A6 - .1, 0, 0)); box((1.0, 1.0, 1.9), (2.2, .1, .95), M("3A6FD8"), GT, .1); GTF = Face(GT, 2.2, -.44, 1.25, 1.0); BAR = empty((1.7, -.35, .8), GT); [box((.62, .22, .36), (-.31 - i * .62, 0, 0), RED if i % 2 == 0 else W_, BAR, .02) for i in range(6)]
A7 = 1300; floor(A7, "FFD3B0")

# ---------- 時間割 ----------
CUT = [s - .12 for s in S]; PRESS = .46
SW = at(3, 1, -.05); SW2 = at(3, 2, -.05); B4 = at(4, 1, -.05); GO = at(4, 2, .25) if JA else at(4, 1, .55); B5 = at(5, 1, -.05); B6 = at(6, 2 if JA else 1, -.05); STOP = B6 + (.42 if JA else .7); X6 = at(6, 1 if JA else 0, .1 if JA else D[6] * .28); BREAK = END - .34
T1, T2 = at(2, 1), at(2, 2)
json.dump(dict(cut=CUT, press=PRESS, sw=SW, sw2=SW2, b4=B4, go=GO, b5=B5, b6=B6, stop=STOP, x6=X6, brk=BREAK, t1=T1, t2=T2), open(f"{W}/events.json", "w"))
def bounce(q, a=.2): return a * math.exp(-q * 6) * abs(math.cos(q * 15)) if q > 0 else 0
def spray(t, t0, c, v=1):
    """お金が飛び散り続ける"""
    for L_, n, sd in ((CN, 26, 1), (BL, 20, 2)):
        for i, o in enumerate(L_):
            r = random.Random(sd * 100 + i); q = t - t0 - (0 if i % 2 else r.uniform(.1, 1.0))
            if q < 0: o.location = HIDE; continue
            q %= 1.25; a = r.uniform(-1, 1); o.location = (c[0] + a * 3.6 * q * v, c[1] + (r.uniform(.2, 1.4) if abs(a) < .75 else -r.uniform(.5, 2.4)) * q, c[2] + (r.uniform(4.6, 7.5) * q - 6.5 * q * q) * v); o.scale = (1.15,) * 3; o.rotation_euler = (q * 5 * a, q * r.uniform(-7, 7), q * 4)
def update(t):
    for p in (TR, TR2, PC1, KY, KR, LP, SHR, TG): p.off()
    for o in CN + BL + SS + [CO]: o.location = HIDE
    if t < CUT[1] or t >= BREAK:
        u = t if t < CUT[1] else -.4 + (t - BREAK) * .5; d = cl((u - PRESS + .12) / .12) if u < PRESS + .3 else 1; h = .85 * (1 - d) + .16 * math.sin(max(0, u) * 9) * (1 - d); q = u - PRESS; on = q > 0
        PC1.put((.2, .9, 1.55), t, sad=on, k=1.22, jig=.07 * math.exp(-q * 1.2) if on else 0, shock=on); box_ = None
        KY.put((1.0, -1.7, 0), t, d, 1.05, sad=on); j = .5 * hop(t, PRESS + .02, .4, 1) if on else 0
        TR.put((-1.55, -1.5, j), t, sweat=on, sad=on, k=1.2, hands=[(-.6, -.2, .7) if not on else (-.55, -.3, 1.45), (1.35, -.35, 1.0 + h)] if u < PRESS + .45 else [(-.52, -.32, 1.5), (.52, -.32, 1.5)])
        if on: spray(t, PRESS, (.3, 1.5, 3.9))
        sh = .13 * math.exp(-q * 4) * math.sin(q * 60) if on else 0; z = 1.0 * ease(t, PRESS, 2.2) if t < CUT[1] else 0
        return [dict(cam=((0, 0, 2.15 + sh), (0, -14.2 + z, 3.9)), poly=FULL, bg=("burst", "FF9B8A", "FF6B5E") if on else ("burst",), anc=dict(pc=(.2, .5, 4.6), tr=(-1.55, -1.5, 2.8)))]
    if t < CUT[2]:
        TR.put((A1 - 1.35, .9, .55 + .05 * abs(math.sin(t * 7))), t, k=1.15, hands=[(-.4, -.75, .85 + .07 * math.sin(t * 26)), (.55, -.75, .85 - .07 * math.sin(t * 26))]); PC1.put((A1 + 1.0, .1, 1.12), t, k=.82)
        g = back(t, at(1, 2 if JA else 1, -.05 if JA else 1.0), .35); SHR.put((A1 + 1.0, -.6, 1.6 + 2.2 * g), t, max(.01, .85 * g), rot=.08 * math.sin(t * 5))
        return [dict(cam=((A1, 0, 2.0), (A1, -13.8 + .8 * ease(t, CUT[1], 2), 3.9)), poly=FULL, bg=("dots",), anc=dict(sh=(A1 + 1.0, -.6, 5.7), tr=(A1 - 1.35, .9, 3.4)))]
    if t < CUT[3]:
        a, b = back(t, T1 - .1, .3), back(t, T2 - .1, .3); SHR.put((A2 - 1.45, 0, .55 + 3 * (1 - cl((t - T1 + .1) / .22))), t, max(.01, 1.2 * a)); TG.put((A2 + 1.45, 0, .55 + 3 * (1 - cl((t - T2 + .1) / .22))), t, max(.01, 1.1 * b))
        return [dict(cam=((A2, 0, 1.7), (A2, -13.2, 3.3)), poly=FULL, bg=("burst", "C9F2B4", "A6E48A"), anc=dict(a=(A2 - 1.45, 0, 3.4), b=(A2 + 1.45, 0, 3.4), a0=(A2 - 1.45, -1.2, 0), b0=(A2 + 1.45, -1.2, 0)))]
    if t < CUT[4]:
        e = ease(t, SW2, .22); u, d = split(e, 1010); q = t - SW
        KB.location = (A3, -1.75, .95) if t < SW else HIDE
        for i, o in enumerate(KS): o.location = (A3 - 1.24 + (i % 10) * .275, -2.03 + (i // 10) * .28, 1.09 - .07 * (math.sin(t * 40 + i * 2.4) > .75)) if t < SW else HIDE
        if t < SW:
            TR.put((A3, -.4, 0), t, k=1.35, hands=[(-.45, -.62, .8 + .14 * abs(math.sin(t * 22))), (.45, -.62, .8 + .14 * abs(math.cos(t * 22)))])
        else:
            TR.put((A3, -.9, 0), t, sweat=True, sad=True, k=1.35, arm=1)
            for i, o in enumerate(SS):
                r = random.Random(i); t0 = SW + i * .011; k = cl((t - t0) / .45); row = i // 13; tx = (i % 13 - 6) * .56 + r.uniform(-.2, .2); ty = 1.6 - r.uniform(0, 1.2); tz = .4 + row * .52 + r.uniform(-.1, .1) - .035 * tx * tx
                if t > t0: o.location = (A3 + tx, ty, tz + 8 * (1 - k * k)); o.rotation_euler = (r.uniform(-.2, .2), (1 - k) * r.uniform(-6, 6) + r.uniform(-.6, .6), 0); o.scale = (1.15,) * 3
        sh = .08 * math.sin(t * 60) * math.exp(-q * 1.5) if q > 0 else 0
        r = [dict(cam=((A3, 0, 2.0 + .1 * e + sh), (A3, -13.4 + .4 * e, 3.6)), poly=u, bg=("burst", "FF9B8A", "FF6B5E") if t > SW else ("dots", "FFE3A6", "FFC861"), anc=dict(tr=(A3, -.9, 3.3)))]
        if e > .02: z = back(t, SW2 + .05, .3); CO.location = (A3b + 1.05, 0, .06 * abs(math.sin(t * 8))); CO.scale = (max(.01, 1.15 * z),) * 3; CO.rotation_euler = (0, .1 * math.sin(t * 6), 0); COF.set(t, True); r.append(dict(cam=((A3b, 0, .45), (A3b, -9.2, 1.6)), poly=d, bg=("gloom",), anc=dict(c=(A3b, 0, 1.8))))
        return r
    if t < CUT[5]:
        e = ease(t, B4, .22); u, d = split(e, 930); LP.put((A4, -.3, .32 * abs(math.sin(t * 13)) * (1 - .6 * e)), t, True, 1.75 - .4 * e, sad=True)
        r = [dict(cam=((A4, 0, 1.75 - .2 * e), (A4, -11.8, 2.9)), poly=u, bg=("burst", "FFE03A", "FFB400"), anc=dict(l=(A4, 0, 3.4)))]
        if e > .02:
            g = cl((t - GO + .1) / .1); KY.put((A4b + .95, -.9, 0), t, g, 1.0); TR.put((A4b - 1.2, -.7, 0), t, k=1.1, hands=[(-.56, -.1, .75), (1.4, -.35, 1.0 + .75 * (1 - g))])
            for y in TR.p.f.eyes: y.scale = (1.3, .5, .14)
            r.append(dict(cam=((A4b, 0, .55), (A4b, -11.4, 2.1)), poly=d, bg=("dots", "D5E0F5", "A9BCE6"), anc=dict(k=(A4b + .95, -.9, 1.4), tr=(A4b - 1.2, -.7, 2.6))))
        return r
    if t < CUT[6]:
        e = ease(t, B5, .22); u, d = split(e, 930); n = (t - CUT[5]) * 6; dn = 1 - abs(math.sin(math.pi * n)); KR.put((A5 + .95, -1.1, 0), t, dn, 1.1, sad=True); TR.put((A5 - 1.3, -.9, .1 * dn), t, sweat=True, sad=True, k=1.2, hands=[(-.5, -.3, 1.45), (1.35, -.35, 1.0 + .7 * (1 - dn))])
        r = [dict(cam=((A5, 0, 1.6), (A5, -12.6 + .6 * e, 3.3)), poly=u, bg=("burst", "FFB3C0", "FF8FA3"), anc=dict(k=(A5 + .95, -1.1, 1.6), tr=(A5 - 1.3, -.9, 2.9)))]
        if e > .02:
            for q, o in zip((-1, 1), SA): o.location = (0, -1.0 - .1 * q, .95); o.rotation_euler = (0, q * .85, 0)
            SV.rotation_euler = (0, 0, .28 * math.sin(t * 9)); SV.scale = (.95,) * 3; SVF.set(t, True); v = ((t - B5) * 1.5) % 1; x = -3.2 + 3.6 * v if v < .5 else -1.4 - 3.4 * (v - .5); SHR.put((A5b + x, -1.4, .3 + (1.6 * math.sin(math.pi * (v - .5) * 2) if v > .5 else 0)), t, .6, True, rot=0 if v < .5 else -7 * (v - .5))
            r.append(dict(cam=((A5b, 0, 1.0), (A5b, -13.4, 2.6)), poly=d, bg=("gloom", "9AA6D6", "5A669C"), anc=dict(s=(A5b, -.8, 3.2))))
        return r
    if t < B6:
        x = ease(t, X6, .3); TR.put((A7, -.8, (.3 * abs(math.sin(t * 9))) * (1 - x)), t, k=1.55, band=True, arm=1 - x, sad=t > X6 + .1, sweat=t > X6 + .1)
        return [dict(cam=((A7, 0, 1.75), (A7, -12.2, 2.9)), poly=FULL, bg=("burst", "FFB067", "FF7F3A") if t < X6 + .1 else ("gloom",), anc=dict(tr=(A7, -.8, 3.6)))]
    q = t - STOP; g = cl((t - STOP + .16) / .16); x = -4.4 + 3.4 * ease(t, B6 - .1, STOP - B6 + .1); BAR.rotation_euler = (0, 1.25 * (1 - g) + (.12 * math.exp(-q * 5) * math.sin(q * 30) if q > 0 else 0), 0); GTF.set(t)
    LP.put((A6 + 2.1, .1, 1.9 + (.3 * abs(math.sin(q * 8)) if q > 0 else 0)), t, False, 1.0); SHR.put((A6 + x * .9, .1, 0), t, 1.25, sad=q > 0, rot=.0 if q < 0 else -.22 * math.exp(-q * 3)); TR.put((A6 - 2.3 if q > .15 else A6 - 9, -1.7, .4 * abs(math.sin(q * 8)) if q > 0 else 0), t, arm=1, k=1.05)
    sh = .08 * math.exp(-q * 5) * math.sin(q * 60) if q > 0 else 0
    return [dict(cam=((A6, 0, 1.9 + sh), (A6, -13.4, 3.6)), poly=FULL, bg=("burst", "A5F0E0", "5AD6C0"), anc=dict(l=(A6 + 2.1, 0, 3.6), s=(A6 - .9, 0, 2.6)))]
run(update)
