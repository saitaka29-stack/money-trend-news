"""戦闘機：ジュースの横に戦闘機が着陸 → テレビCM → 700万の壁 → ひらめき → 小切手と「だめ！」 → 判決 → 注意書き → 冒頭へ"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../common"))
from comic_props import *
from mathutils import Matrix

class Can:
    """ジュース缶"""
    def __init__(s, col="FF7A1A"):
        s.o = empty(); cyl(.62, 1.75, (0, 0, .98), M(col), s.o, .06); cyl(.55, .1, (0, 0, 1.88), M("D5DBE6"), s.o); cyl(.55, .1, (0, 0, .08), M("D5DBE6"), s.o); cyl(.635, .34, (0, 0, .42), M("FFFFFF"), s.o, 0)
        box((.26, .12, .04), (0, -.1, 1.96), M("8E99AB"), s.o, .01); s.f = Face(s.o, 0, -.62, 1.22, 1.35); s.h = [ball(.13, (q * .74, -.12, .9), M(col), s.o) for q in (-1, 1)]
        s.t = tears(s.o, 1, -.7, 1.1, .29)
    def put(s, loc, t, k=1, sq=0, rot=0, sad=False, up=0, tear=False):
        s.o.location = loc; s.o.scale = (k * (1 + sq * .6), k * (1 + sq * .6), k * (1 - sq)); s.o.rotation_euler = (0, rot, 0); s.f.set(t, sad); cry(s.t, t, 1.1, tear)
        for q, h in zip((-1, 1), s.h): h.location = (q * (.74 + .06 * up), -.12, .9 + .75 * up + .08 * up * math.sin(t * 20 + q))
class Jet:
    """丸っこい戦闘機（機首は-y、少し横向きに置く）"""
    def __init__(s):
        s.o = empty(); g, g2 = M("8FA3B8"), M("6B7F96"); ball(1, (0, .5, 0), g, s.o, (.72, 2.5, .72), 32); ball(.52, (0, -.75, .5), M("7FE0FF"), s.o, (.8, 1.25, .75), 24)
        wing = lambda pts, h, z, mt: [s._w([(q * x, y) for x, y in pts], h, z, mt) for q in (-1, 1)]
        wing([(.4, -.2), (2.9, 1.3), (2.9, 1.9), (.4, 1.7)], .14, -.05, g2); wing([(.3, 2.2), (1.45, 2.9), (1.45, 3.3), (.3, 3.0)], .12, .1, g2)
        prism([(1.9, .4), (3.2, .4), (3.4, 1.75), (2.8, 1.75)], .14, (0, 0, 0), g2, s.o, .03).rotation_euler = (0, 0, math.pi / 2)
        for q in (-1, 1): cyl(.3, 1.0, (q * .72, .55, -.2), g2, s.o, .03, (math.pi / 2, 0, 0)); cyl(.2, .04, (q * .72, .03, -.2), K0, s.o, 0, (math.pi / 2, 0, 0)); [cyl(.12, .7, (q * 2.2, 1.3, -.2), M("FF5A5F"), s.o, .03, (math.pi / 2, 0, 0))]
        s.f = Face(s.o, 0, -1.93, -.02, 1.35); s.fl = [cone(.3, .02, 1.0, (q * .72, .75, -1.0), M("FFB400"), s.o, (math.pi, 0, 0)) for q in (-1, 1)]
        s.gear = [cyl(.05, .7, (x, y, -.75), K0, s.o, v=10) for x, y in ((0, -.9), (-.7, 1.0), (.7, 1.0))] + [cyl(.17, .14, (x, y, -1.08), K0, s.o, .03, (0, math.pi / 2, 0)) for x, y in ((0, -.9), (-.7, 1.0), (.7, 1.0))]
    def _w(s, pts, h, z, mt):
        n = len(pts); a = sum(x * v - u * y for (x, y), (u, v) in zip(pts, pts[1:] + pts[:1])); pts = pts if a > 0 else pts[::-1]
        vs = [(x, y, z - h / 2) for x, y in pts] + [(x, y, z + h / 2) for x, y in pts]; fs = [tuple(range(n))[::-1], tuple(range(n, 2 * n))] + [(i, (i + 1) % n, n + (i + 1) % n, n + i) for i in range(n)]
        me = bpy.data.meshes.new("w"); me.from_pydata(vs, [], fs); me.update(); o = bpy.data.objects.new("w", me); sc.collection.objects.link(o); return fin(o, mt, s.o, .04)
    def put(s, loc, t, k=1, turn=.55, tilt=0, roll=0, fire=False, sad=False, sq=0):
        s.o.location = loc; s.o.scale = (k * (1 + sq * .4), k, k * (1 - sq)); s.o.rotation_euler = (tilt, roll, turn); s.f.set(t, sad)
        for i, f in enumerate(s.fl): f.hide_render = not fire; f.scale.z = 1 + .35 * math.sin(t * 60 + i * 2)
class Coin:
    def __init__(s, star):
        s.o = empty(); cyl(.8, .2, (0, 0, 0), M("3A86FF" if star else "D9A066"), s.o, .04, (math.pi / 2, 0, 0)); cyl(.62, .22, (0, 0, 0), M("8CC0FF" if star else "F3C48F"), s.o, 0, (math.pi / 2, 0, 0))
        if star: prism([(math.sin(math.pi * i / 5) * (.44 if i % 2 == 0 else .19), math.cos(math.pi * i / 5) * (.44 if i % 2 == 0 else .19)) for i in range(10)][::-1], .1, (0, -.12, 0), M("FFFFFF"), s.o, 0)
        else: text("10¢", .62, (0, -.13, -.02), K0, s.o)
JT, CN, CN2 = Jet(), Can(), Can(); ST = Person(3); JG = Person(4); CO = Person(1, True); BO = Person(5)
OB = empty(); [cyl(.55 - .02, .8, (0, 0, .62), M("26222E"), JG.b, .1)]; JG.g2 = box((.34, .1, .34), (0, -.5, .92), M("FFFFFF"), JG.b, .04)     # 裁判官の服
floor(0, "FFF3DC"); [box((.5, 2.2, .02), (x, .5, .01), M("FFFFFF"), bevel=0) for x in (-4.4, 4.4)]
A1 = 200; floor(A1, "E4F0FF"); box((4.9, .5, 3.6), (A1, .6, 2.6), M("4A2E20"), bevel=.15); SCR = box((4.2, .1, 2.8), (A1, .3, 2.7), M("9BE3FF"), bevel=.04); [cyl(.07, 1.3, (A1 + q * .5, .6, 4.9), K0, rot=(0, q * .5, 0), v=12) for q in (-1, 1)]; box((3.4, 1.2, .8), (A1, .6, .4), M("C47F3A"), bevel=.08)
box((4.2, .08, .55), (A1, .26, 1.57), M("6DD36B"), bevel=0); SCH = empty((A1 + 1.25, .2, 1.8)); box((1.1, .12, .8), (0, 0, .4), M("FF8FA0"), SCH, .02); prism([(-.7, 0), (.7, 0), (0, .45)], .14, (0, 0, .8), M("E0392B"), SCH, 0); box((.24, .06, .4), (0, -.08, .2), K0, SCH, 0)
A2 = 400; floor(A2, "FFE9F0")
CANS = copies(join([cyl(.42, 1.05, (0, 0, .53), M("FF7A1A"), None, .04), cyl(.37, .08, (0, 0, 1.06), M("D5DBE6")), cyl(.43, .22, (0, 0, .3), M("FFFFFF"), None, 0)] + [ball(.06, (q * .14, -.42, .7), K0, None, (1, .5, 1.3), 12) for q in (-1, 1)]), 49)
A3 = 600; floor(A3, "FFF0C9"); BU = empty(); ball(.55, (0, 0, .75), M("FFE94D"), BU); cyl(.27, .4, (0, 0, .15), M("9AA5B5"), BU, .04)
RAY = [box((.1, .1, .4), (1.05 * math.sin(a), 0, .75 + 1.05 * math.cos(a)), M("FFB400"), BU, .02) for a in (-1.7, -1.05, -.5, 0, .5, 1.05, 1.7)]
for r, a in zip(RAY, (-1.7, -1.05, -.5, 0, .5, 1.05, 1.7)): r.rotation_euler = (0, a, 0)
A4 = 800; floor(A4, "D6EDFF"); PT, DM = Coin(True), Coin(False)
A5 = 1000; floor(A5, "FFE9F0"); CK = empty(); box((3.3, .08, 1.6), (0, 0, 0), M("D8F5DC"), CK, .03); box((3.3, .1, .3), (0, 0, .65), M("1FBF5B"), CK, .02); text("$700,008.50", .5, (0, -.06, .1), K0, CK); box((1.2, .1, .05), (.8, 0, -.5), K0, CK, 0)
A6 = 1200; floor(A6, "E8ECF5"); box((3.4, 2, 5), (A6 + 1.3, 2.2, 2.5), M("FF7A1A"), bevel=.08); [box((.55, .1, .55), (A6 + 1.3 + x, 1.18, z), M("BFE9FF"), bevel=.02) for x in (-1, 0, 1) for z in (3.1, 4.1)]; box((1.0, .1, 1.5), (A6 + 1.3, 1.18, .75), M("7A3A10"), bevel=.02)
A7 = 1400; floor(A7, "EADFCB"); box((4.2, 1.3, 1.7), (A7, 0, .85), M("8A5530"), bevel=.08); box((4.5, 1.6, .2), (A7, 0, 1.75), M("A86B3E"), bevel=.05); [cyl(.28, 6, (A7 + x, 2.6, 3), M("FFFFFF")) for x in (-2.8, 2.8)]; cyl(.42, .16, (A7 + 1.15, -.35, 1.93), M("6B3F20"), bevel=.03)
GV = empty(); cyl(.07, 1.3, (-.65, 0, 0), M("C47F3A"), GV, rot=(0, math.pi / 2, 0), v=14); cyl(.27, .8, (0, 0, 0), M("8A5530"), GV, .06)
A8 = 1600; floor(A8, "D6EDFF")
A9 = 1800; floor(A9, "DDF3E4"); BD = empty((A9, .5, 0)); [cyl(.12, 1.6, (q * 1.9, .1, .6), M("7C879B"), BD) for q in (-1, 1)]; box((5.6, .2, 3.7), (0, 0, 3.0), M("FFFFFF"), BD, .05); box((5.2, .1, 3.3), (0, -.1, 3.0), M("9BE3FF"), BD, .02)
NT = empty((A9, .22, 2.2)); box((4.9, .1, .95), (0, 0, 0), M("FFE03A"), NT, .03); text("※冗談です" if JA else "*JUST A JOKE", .74 if JA else .62, (0, -.08, 0), K0, NT)

LAND = .3; B1 = m(1, 1, .5); B2 = m(2, 1, .28); N2 = m(2, 2, .62); IDEA = m(3, 1, .3); B3 = m(3, 2, .52); FLY = CUT[4] + .22; B4 = m(4, 2, .60)
GAV = S[5] + (P[5][1][0] if JA else D[5] * .2); LOSE = m(5, 3, .78); B6 = m(6, 1, .42); B0 = m(0, 1, .55); GAV2 = m(5, 2, .5)
save(cut=CUT, land=LAND, b0=B0, b1=B1, b2=B2, n2=N2, idea=IDEA, b3=B3, fly=FLY, b4=B4, gav=GAV, gav2=GAV2, lose=LOSE, b6=B6, brk=BREAK)
def gavel(t):
    a = 1.0
    for g in (GAV, GAV2): a = min(a, 1 - ease(t, g - .12, .1) * (1 - ease(t, g + .3, .25)))
    return a
def stage(t, land, lift, t0=0):
    """缶と戦闘機。land=着陸の時刻, lift=飛び立つ時刻"""
    q = t - land; h = 2.7 * (1 - cl(t / land) ** 2) if q < 0 else 0; up = max(0, t - lift); h += 26 * up * up; fire = q < .1 or up > 0
    JT.put((.75, .9, 1.75 + h + (.04 * math.sin(t * 9) if q > 0 else 0)), t, 1.08, .42, sq=squash(t, land, .2), fire=fire, roll=.05 * math.sin(t * 5))
    CN.put((-1.95, -1.3, .9 * abs(math.sin(q * 7)) * math.exp(-q * .8) if q > 0 else 0), t, 1.15, rot=-.12 if q < 0 else .06 * math.sin(t * 9), up=1 if q > 0 else 0)
def update(t):
    for p in (ST, JG, CO, BO): p.off(); p.o.rotation_euler = (0, 0, 0)
    for o in CANS + [JT.o, CN.o, CN2.o, BU, PT.o, DM.o, CK, GV]: o.location = HIDE
    if t < CUT[1]:
        stage(t, LAND, 99); z = .9 * ease(t, LAND, CUT[1] - LAND); e = back(t, B0, .3) if t > B0 else 0; ST.put((-.5, -2.2, 0) if t > B0 else HIDE, t, 0, arm=1, k=.72 * max(.01, e), up=.25 * abs(math.sin(t * 9)))
        return [dict(cam=((0, 0, 1.9 + shake(t, LAND, .22)), (0, -13.4 + z, 3.9)), poly=FULL, bg=("burst",), anc=dict(jt=(.75, -1.2, 3.2), st=(-.4, -2.2, 1.7)))]
    if t < CUT[2]:
        e = ease(t, B1 - .1, .6); fx = A1 + 2.4 - 3.1 * ease(t, CUT[1] + .1, .7 + (B1 - CUT[1]))
        JT.put((fx - .1, .05, 3.35 + .08 * math.sin(t * 8)), t, .36, .3, fire=True, roll=.1 * math.sin(t * 6)); g = t > B1 + .3
        BO.put((A1 - 1.6, -1.9, 0), t, 1, k=.95, turn=.4 if not g else 0, arm=1 if g else 0, up=.2 * abs(math.sin(t * 9)) if g else 0); CN.put((A1 + 1.7, -1.9, 0), t, .85, up=1 if g else 0, rot=.05 * math.sin(t * 9))
        return [dict(cam=((A1, 0, 2.3), (A1, -13.8 + 1.0 * e, 3.6)), poly=FULL, bg=("dots", "FFE3A6", "FFC861"), anc=dict(tv=(A1, .2, 4.5), bo=(A1 - 1.6, -2, 2.1), jt=(fx, -.4, 3.4)))]
    if t < CUT[3]:
        # 缶の山が崩れ落ちるように積み上がる
        for i, o in enumerate(CANS):
            r, c = divmod(i, 7); u = (t - CUT[2] - .1 - i * .022) / .26
            o.location = (A2 + (c - 3) * .93 + .2 * (r % 2), 1.6, r * 1.12 + 6 * max(0, 1 - u) ** 1.5) if u > 0 else HIDE
        s = t > N2; ST.put((A2 - .1, -1.4, 0), t * (.4 if s else 1), 1, sad=s or t > B2, k=1.15, sq=.12 * ease(t, N2, .25), arm=0 if s else None)
        return [dict(cam=((A2, 0, 2.7 - .5 * ease(t, B2 - .1, .4) + shake(t, B2)), (A2, -14 + 2 * ease(t, B2 - .1, .4), 4.2)), poly=FULL, bg=("gloom",) if s else ("burst", "A5DCFF", "7CC6F7"), anc=dict(st=(A2 - .1, -1.4, 2.7)))]
    if t < CUT[4]:
        e = ease(t, B3 - .05, .22); u, d = split(e, 960); g = back(t, IDEA, .3) if t > IDEA else 0; ST.put((A3, -.3, .35 * abs(math.sin((t - IDEA) * 8)) * math.exp(-(t - IDEA)) if g else 0), t, 1, arm=1 if g else 0, k=1.15, turn=0 if g else .5 * math.sin(t * 3))
        BU.location = (A3, 0, 2.75 + .06 * math.sin(t * 8)) if g else HIDE; BU.scale = (max(.01, g * .92),) * 3
        r = [dict(cam=((A3, 0, 1.9 + .85 * e + shake(t, IDEA)), (A3, -12.4 - 1.2 * e, 3.4 + .85 * e)), poly=u, bg=("burst",) if g else ("dots", "D9DDE8", "B4BCCD"), anc=dict(st=(A3, -.5, 2.6)))]
        if e > .02:
            f = back(t, B3 + .05, .3); k = max(.01, f) * 1.12; PT.o.location = (A4 - 1.45, -.5, 1.15 + .08 * math.sin(t * 7)); DM.o.location = (A4 + 1.45, -.5, 1.15 + .08 * math.sin(t * 7 + 1)); PT.o.scale = DM.o.scale = (k,) * 3; PT.o.rotation_euler = DM.o.rotation_euler = (0, 0, .35 * math.sin(t * 5))
            r.append(dict(cam=((A4, 0, .25), (A4, -11.6, 1.5)), poly=d, bg=("burst", "A5F0E0", "5AD6C0"), anc=dict(pt=(A4 - 1.45, -.5, .1), dm=(A4 + 1.45, -.5, .1))))
        return r
    if t < CUT[5]:
        if t < B4:
            g = ease(t, FLY - .1, .25); fl = ease(t, B4 - .4, .42); ST.put((A5, -.2, 0), t, 1, arm=1, k=1.15, up=.15 * abs(math.sin(t * 8))); CK.location = (A5 + 7 * fl, -1.3 - fl, 1.35 + .05 * math.sin(t * 7) + 3.5 * fl + (1 - g) * -4); CK.rotation_euler = (0, -.06 - .7 * fl + .03 * math.sin(t * 9), 0); CK.scale = (1.15,) * 3
            return [dict(cam=((A5, 0, 1.75), (A5, -12.4 + .7 * ease(t, FLY, 1.2), 3.3)), poly=FULL, bg=("dots", "BFE0FF", "7FBCF5"), anc=dict(ck=(A5, -1.3, 2.5), st=(A5, -.4, 2.6)))]
        q = t - B4; ST.put((A6 - 1.35 - .4 * ease(t, B4 + .25, .2), -.6, .5 * math.sin(math.pi * cl((q - .2) / .3))), t, 1, sad=True, k=1.1, rot=-.22 * ease(t, B4 + .2, .2)); CO.put((A6 + 1.1, -.4, 0), t, 2, hands=[(-.95, -.55, 1.25), (.6, -.1, .75)], k=1.15)
        CK.location = keyed(t, [(B4, (A6 + .6, -1.2, 1.5)), (B4 + .4, (A6 - 2.0, -1.6, .35))]); CK.scale = (.5,) * 3; CK.rotation_euler = (0, 5 * ease(t, B4, .4) + .1, 0)
        return [dict(cam=((A6, 0, 2.1 + shake(t, B4)), (A6, -13.0, 3.6)), poly=FULL, bg=("burst", "FFB3A6", "FF8F7D"), anc=dict(co=(A6 + 1.1, -.6, 2.9), st=(A6 - 1.9, -.6, 2.3)))]
    if t < CUT[6]:
        e = ease(t, LOSE - .05, .22); u, d = split(e, 960); a = gavel(t); JG.put((A7, .75, 1.0), t, 0, k=1.25, hands=[(-.6, -.55, .95), (.78, -.75, .95 + .7 * a)]); GV.location = (A7 + 1.12, -.35, 2.18 + 1.0 * a); GV.rotation_euler = (0, .15 + .9 * a, 0); GV.scale = (1.1,) * 3
        r = [dict(cam=((A7, 0, 2.2 + 1.1 * e + shake(t, GAV, .16) + shake(t, GAV2, .16)), (A7, -13 + .8 * ease(t, CUT[5], 1.5), 3.8 + 1.1 * e)), poly=u, bg=("dots", "FFE3A6", "FFC861") if t < GAV else ("burst",), anc=dict(jg=(A7, .5, 4.2), gv=(A7 + 1.15, -.4, 2.0)))]
        if e > .02:
            f = max(0, t - LOSE); ST.put((A8 - 1.3, -.3, 0), t * .4, 1, sad=True, arm=0, k=1.15, sq=.1); JT.put((A8 + 1.0 + 1.9 * f, 1.5, 1.7 + 1.1 * f), t, .62, .5 - 1.6, fire=False, sad=False, tilt=-.15)
            r.append(dict(cam=((A8, 0, .25), (A8, -12.2, 1.7)), poly=d, bg=("gloom",), anc=dict(st=(A8 - 1.3, -.4, 2.4))))
        return r
    if t < BREAK:
        g = cl((t - B6) / .2); NT.location = (A9, .22 - 5 * (1 - g), 2.2 + 1.0 * (1 - g)) if g > 0 else HIDE; NT.scale = (1 + .8 * (1 - g),) * 3; NT.rotation_euler = (0, -.05, 0)
        JT.put((A9 + .75, .1, 3.7 + .05 * math.sin(t * 7)), t, .52, .42, roll=.05 * math.sin(t * 6)); CN.put((A9 - 1.4, .05, 2.75), t, .75, up=0 if t < B6 else 1); x = t > B6 + .2
        ST.put((A9 - 2.1, -1.5, 0), t, 1, k=.82, arm=1 if x else 0, up=.2 * abs(math.sin(t * 8)) if x else 0, sad=not x); CN2.put((A9 + 2.1, -1.6, 0), t, .78, up=1 if x else 0, sad=not x)
        return [dict(cam=((A9, 0, 2.3 + shake(t, B6 + .2)), (A9, -14.2 + .9 * ease(t, B6, 1.5), 3.8)), poly=FULL, bg=("dots", "D9DDE8", "B4BCCD") if not x else ("burst",), anc=dict(top=(A9, .3, 5.0), cn=(A9 + 1.7, -1.6, 2.1)))]
    # 冒頭の直前の画（缶だけが空を見上げる）
    JT.put((.75, .9, 1.75 + 2.7 + 1.5 * (1 - cl((t - BREAK) / .3))), t, 1.08, .42, fire=True); CN.put((-1.95, -1.3, 0), t, 1.15, rot=-.12)
    return [dict(cam=((0, 0, 1.9), (0, -13.4, 3.9)), poly=FULL, bg=("burst",), anc=dict(jt=(.75, -1.2, 3.2)))]
run(update)
