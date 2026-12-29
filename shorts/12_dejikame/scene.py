"""世界初と言われるデジカメ：フィルムの下じきに → 1975年に完成 → 1枚23秒 → 引き出しへ → フィルムで大もうけ → デジタルの波で城が崩れる → 若い柱を育てる → 冒頭へ"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../common"))
from comic_props import *
BL, BL2, GY, DKG, GD = M("4FA3FF"), M("2C6FC9"), M("C9D2E0"), M("30364A"), M("FFC72E")

class Cam:
    """トースターくらいの、はじめてのデジカメ。横にカセット"""
    def __init__(s):
        s.o = empty(HIDE); o = s.o; box((2.3, 1.1, 1.75), (0, 0, .95), BL, o, .1); box((2.4, 1.16, .3), (0, 0, 1.75), BL2, o, .06); cyl(.34, .5, (-.6, -.7, 1.75), DKG, o, rot=(math.pi / 2, 0, 0)); cyl(.24, .05, (-.6, -.97, 1.75), M("9EE4FF"), o, rot=(math.pi / 2, 0, 0)); cyl(.2, .22, (.7, 0, 2.0), M("FF5A5F"), o)
        box((.5, .95, 1.35), (1.36, 0, .85), GY, o, .05); s.r = []
        for z in (.55, 1.15): e = empty((1.36, -.5, z), o); cyl(.19, .06, (0, 0, 0), DKG, e, rot=(math.pi / 2, 0, 0)); box((.3, .08, .06), (0, -.03, 0), M("FFFFFF"), e, 0); s.r.append(e)
        s.f = Face(o, -.05, -.57, .98, 1.75); [cyl(.13, .22, (x, 0, .06), DKG, o) for x in (-.8, .8)]; hide(o)
    def put(s, loc, t, k=1, rot=0, sad=False, sq=0, spin=0, turn=0):
        s.o.location = loc; s.o.scale = (k * (1 + sq * .5), k * (1 + sq * .5), k * (1 - sq)); s.o.rotation_euler = (0, rot, turn); s.f.set(t, sad); [setattr(e, "rotation_euler", (0, spin * t, 0)) for e in s.r]
class Film:
    """フィルムの筒。king=王冠つき"""
    def __init__(s, col="2FA36B", king=False):
        s.o = empty(HIDE); o = s.o; cyl(.78, 1.9, (0, 0, 1.05), M(col), o, .04); cyl(.88, .16, (0, 0, .12), DKG, o); cyl(.88, .16, (0, 0, 1.98), DKG, o); cyl(.24, .3, (0, 0, 2.16), DKG, o); cyl(.795, .3, (0, 0, .5), M("FFFFFF"), o, 0)
        box((1.2, .07, 1.5), (1.25, 0, 1.05), M("6B4A3A"), o, .01); [box((.13, .1, .13), (.85 + .27 * i, 0, z), M("FFF6E3"), o, 0) for i in range(4) for z in (.45, 1.65)]
        s.f = Face(o, 0, -.76, 1.28, 1.5)
        if king: crown(o, 2.1, 1.35)
        s.h = [ball(.19, HIDE, M(col), None) for _ in (0, 1)]; s.king = king; hide(o, *s.h)
    def put(s, loc, t, k=1, rot=0, sad=False, sq=0, up=0, hands=None):
        s.o.location = loc; s.o.scale = (k * (1 + sq * .5), k * (1 + sq * .5), k * (1 - sq)); s.o.rotation_euler = (0, rot, 0); s.f.set(t, sad)
        if s.king:
            for i, (q, h) in enumerate(zip((-1, 1), s.h)): h.location = hands[i] if hands else (loc[0] + q * 1.1 * k, loc[1] - .5, loc[2] + (.9 + up * (1.0 + .12 * math.sin(t * 20 + q))) * k); h.scale = (k,) * 3
class Mini:
    """今どきの小さなデジカメ"""
    def __init__(s, col):
        s.o = empty(HIDE); o = s.o; box((1.15, .4, .8), (0, 0, .42), M(col), o, .08); cyl(.27, .24, (.24, -.28, .42), DKG, o, rot=(math.pi / 2, 0, 0)); cyl(.17, .04, (.24, -.41, .42), M("9EE4FF"), o, rot=(math.pi / 2, 0, 0)); cyl(.1, .12, (-.32, 0, .86), M("FF5A5F"), o); s.f = Face(o, -.26, -.22, .42, .62); hide(o)
    def put(s, loc, t, k=1, rot=0, ph=0): s.o.location = loc; s.o.scale = (k,) * 3; s.o.rotation_euler = (0, rot, 0); s.f.set(t, False, ph)

C_, C2 = Cam(), Cam(); KING = Film("2FA36B", True); FL = [Film(c) for c in ("FF8A3D", "8E6BE8", "2FA36B", "FF5F8F", "FF8A3D", "8E6BE8", "2FA36B")]; ENG = Person(3); MODEL = Person(0); hide(ENG, MODEL); [setattr(box(sz, l, M("FFFFFF"), ENG.b, .03), "name", "coat") for sz, l in (((.3, .1, .75), (-.33, -.36, .55)), ((.3, .1, .75), (.33, -.36, .55)))]
GL = empty((0, -.6, 1.42), ENG.b); [ring(.2, .035, (q * .235, 0, 0), DKG, GL) for q in (-1, 1)]
SW = drops(6, M("6CC9FF"), .13); SPK = [ball(.13, HIDE, M("FFE03A"), None, (1, .5, 1), 8) for _ in range(10)]; hide(*SPK)
CO = [cyl(.34, .12, HIDE, GD, None, .02, (math.pi / 2, 0, 0), 24) for _ in range(26)]; hide(*CO); MN = [Mini(c) for c in ("4FA3FF", "FF5A5F", "FFC72E", "2EC4B6", "FF7BAC", "8338EC", "FFFFFF") * 3]
floor(0, "FFE9C2"); A1 = 200; floor(A1, "DCE8F5"); box((5.0, 2.0, 1.1), (A1, 0, .55), M("B97C40"), bevel=.06); box((5.3, 2.2, .16), (A1, 0, 1.14), M("DDA468"), bevel=.03)
A2 = 400; floor(A2, "FFF0D0"); A3 = 600; floor(A3, "D8D2E8")
# 引き出し
CAB = [box((4.4, 2.2, .3), (A3, .3, 3.2), M("8A5A34"), bevel=.05), box((.35, 2.2, 3.2), (A3 - 2.05, .3, 1.6), M("8A5A34"), bevel=.04), box((.35, 2.2, 3.2), (A3 + 2.05, .3, 1.6), M("8A5A34"), bevel=.04), box((3.9, .2, 3.1), (A3, 1.3, 1.6), M("4A2E20"), bevel=0), box((3.8, 2.2, .35), (A3, .3, .2), M("8A5A34"), bevel=.03)]
DR = empty((A3, 0, .4)); box((3.7, .2, 1.45), (0, -1.0, .75), M("DDA468"), DR, .05); box((3.7, 1.9, .14), (0, 0, .1), M("B97C40"), DR, 0); [box((.14, 1.9, 1.1), (q * 1.78, 0, .6), M("B97C40"), DR, 0) for q in (-1, 1)]; ball(.2, (0, -1.22, .75), GD, DR); LOCK = empty(HIDE); box((.8, .3, .65), (0, 0, 0), GD, LOCK, .06); ring(.27, .07, (0, 0, .38), GY, LOCK); ball(.09, (0, -.17, 0), DKG, LOCK); hide(LOCK)
A4 = 800; floor(A4, "FFF3C9"); PILE = [cyl(.42, .14, (A4 + x, y, z), GD, None, .02, (.25 * math.sin(x * 9), .2 * math.cos(x * 7), 0), 24) for z, w, n in ((.1, 2.9, 14), (.45, 2.3, 11), (.8, 1.7, 8), (1.1, 1.0, 5)) for x, y in (((-w + 2 * w * i / (n - 1)), -.5 - .5 * (i % 3) * (z < 1)) for i in range(n))]; box((3.2, 1.2, 1.1), (A4, .3, .5), GD, bevel=.3)
A5 = 1000; floor(A5, "CFE6FF"); A6 = 1200; floor(A6, "E2F6E4")
CST = []                                                              # 城の部品（フィルムの筒でできている）
for x, z, h, r in ((-1.5, 0, 2.2, .62), (1.5, 0, 2.2, .62), (0, 0, 2.6, .85), (-.75, 2.2, 1.3, .5), (.75, 2.2, 1.3, .5)):
    e = empty(HIDE); cyl(r, h, (0, 0, h / 2), M("2FA36B"), e, .03); cyl(r + .1, .16, (0, 0, .08), DKG, e); cyl(r + .1, .16, (0, 0, h), DKG, e); bpy.ops.mesh.primitive_cone_add(radius1=r * .95, depth=.9, location=(0, 0, h + .5), vertices=24); fin(bpy.context.object, M("FF8A3D"), e); box((.3, .06, .42), (0, -r, h * .55), M("1E2230"), e, .02); CST.append((e, x, z)); hide(e)
WV = [ball(1.1, HIDE, M("4FB4EE"), None, (1.25, .7, 1), 24) for _ in range(7)]; hide(*WV)
# 柱
PL, PS = empty(HIDE), empty(HIDE); hide(PL, PS)
for p, c, c2 in ((PL, "2FA36B", "FFFFFF"), (PS, "4FA3FF", "FFFFFF")): cyl(.62, 3.6, (0, 0, 1.8), M(c), p, .03); cyl(.8, .28, (0, 0, .14), M(c2), p, .05); cyl(.8, .28, (0, 0, 3.6), M(c2), p, .05)
FP, FS = Face(PL, 0, -.6, 2.3, 1.35), Face(PS, 0, -.6, 2.3, 1.35); CAN = empty(HIDE); cyl(.34, .55, (0, 0, 0), M("FF5A5F"), CAN); line([(-.3, 0, -.1), (-.8, 0, .28)], .07, M("FF5A5F"), CAN); ring(.25, .05, (.38, 0, .02), M("C23A44"), CAN); hide(CAN)

DROP = .62; B1 = at(1, 1, .5) - .05; DONE = at(1, 2, .75); SHOT = CUT[2] + .3; B2 = at(2, 1, 1.0) - .05; IN = at(3, .75, .35); SLAM = at(3, 2, .75); RICH = at(4, 1, .45); WAVE = CUT[5] + .25; FALL = at(5, 2, 1.55); CR1 = at(5, 1, 1.0); GROW = at(6, 1, .1); H6 = at(6, 2, .6); BREAK = END - .34
events(drop=DROP, done=DONE, shot=SHOT, b2=B2, inn=IN, slam=SLAM, rich=RICH, wave=WAVE, fall=FALL, cr1=CR1, grow=GROW, h6=H6, brk=BREAK)
def spark(c, q, k=1):
    for i, s in enumerate(SPK):
        if 0 <= q < .7: a = .628 * i; r = (1.2 + 3.2 * q) * k; s.location = (c[0] + r * math.cos(a), c[1], c[2] + r * math.sin(a)); s.scale = (max(.01, 1.5 - 2 * q),) * 3
def update(t):
    clear(); cut = CUT
    if t < cut[1]:
        q = t - DROP; C_.put((0, -.3, 0), t, 1.5 if q < 0 else 1.42, .03 * math.sin(t * 30) if q > 0 else 0, q > -.2, .28 + damp(q, .25) if q > 0 else 0, 6)
        for i, (f, (x, z, r)) in enumerate(zip(FL, ((-1.45, 2.55, 1.3), (1.35, 2.5, -1.35), (0, 3.0, 1.57), (-2.55, 0, .15), (2.6, 0, -.12)))):
            d = DROP - .16 + .09 * (i % 4); a = cl((t - d + .25) / .25) ** 2; f.put((x, .1 if i not in (3, 4) else -1.0, z + 7 * (1 - a)), t, .95, r, sq=damp(t - d, .2))
        KING.put((0, -.1, 3.55 + 7 * (1 - cl((t - DROP - .15) / .25) ** 2)), t, .95, .05 * math.sin(t * 6), up=1, sq=damp(t - DROP - .4, .25)); 
        if q > .4: sweat(SW, t, (0, -1.6, 1.9), 1.5)
        return [dict(cam=((0, 0, 2.95 + shake(q, .25)), (0, -15.6 + .8 * ease(t, DROP, .8), 4.2)), poly=FULL, bg=("burst",), anc=dict(c=(0, -1, 2.6)))]
    if t < cut[2]:
        x = A1; q = t - DONE; sp = 1.2; w = math.sin(t * 20)
        if q < 0: ENG.put((x - 1.7, -1.5, 0), t, 3, hands=[(-.55, -.2, .8), (.75, -.4, 1.2 + .25 * w)], k=1.25); C_.put((x + .75, -.2, 1.22), t, 1.15, .015 * w, sq=.03 * abs(w)); spark((x - .55, -2.1, 2.6), .12 + (t * 1.8) % .58, .3)
        else: ENG.put((x - 1.7, -1.5, .45 * abs(math.sin(q * 8))), t, 3, arm=1, k=1.25); C_.put((x + .75, -.2, 1.22 + .4 * abs(math.sin(q * 8 + .8))), t, 1.2, spin=6); spark((x + .7, .6, 2.6), q)
        return [dict(cam=((x, 0, 2.3 + shake(q)), (x, -13.8 + .8 * ease(t, DONE, .3), 3.9)), poly=FULL, bg=("dots", "BFE0FF", "7FBCF5") if q < 0 else ("burst",), anc=dict(e=(x - 1.7, -1.5, 3.2), c=(x + .75, -.2, 4.0)))]
    if t < cut[3]:
        e = ease(t, B2, .22); u, d = split(e, 960); x = A2; q = t - SHOT; MODEL.put((x + 1.95, -.3, 0), t, 0, arm=1, k=1.25); C_.put((x - 1.2, -.4, .1 * abs(math.sin(t * 9))), t, 1.2, .05, sq=damp(q, .2), spin=5)
        ps = [dict(cam=((x, 0, 1.6), (x, -13.2, 3.0)), poly=u, bg=("burst", "FFFFFF", "FFF3A8") if 0 < q < .16 else ("dots", "D9DCE6", "AEB4C6"), anc=dict(c=(x - 1.9, -1.2, 3.4), m=(x + 1.95, -.3, 3.2)))]
        if e > .02: y = A2 + 60; C2.put((y - .15, -.3, 0), t, 1.4, .025 * math.sin(t * 28), True, .04 * abs(math.sin(t * 12)), 9); sweat(SW, t, (y - .3, -1.7, 2.6), 1.5, 2.4); ps.append(dict(cam=((y, 0, .8), (y, -12.6, 2.0)), poly=d, bg=("speed", "FFD9A0", "FFFFFF", "FFB765"), anc=dict(c=(y, -1, 3.7))))
        return ps
    if t < cut[4]:
        x = A3; a = ease(t, IN, .35); s = ease(t, SLAM - .16, .16); DR.location = (x, -1.7 + 1.55 * s, .4); q = t - SLAM
        if s < .95: C_.put((x - 1.2 * (1 - a), -1.7 + .1 * a + 1.55 * s, 3.6 - 3.0 * a + .1 * math.sin(t * 6) * (1 - a)), t, 1.0, .05 * math.sin(t * 25) * a, True, damp(t - IN - .33, .2), 0); 
        KING.put((x + .75, .5, 3.35), t, 1.0, .04 * math.sin(t * 6), up=0 if q < 0 else 1, sq=damp(q, .15), hands=[(x - .1, -1.6, 4.6 - 1.0 * a), (x + 1.7, -.9, 4.3)] if a < 1 else None)
        if q > .15: LOCK.location = (x, -1.75, 1.15); LOCK.scale = (1.5 * back(t, SLAM + .15, .22),) * 3
        return [dict(cam=((x, 0, 2.6 + shake(q, .22)), (x, -14.6, 4.6)), poly=FULL, bg=("burst", "D9C8FF", "BFA6FA") if q < 0 else ("gloom",), anc=dict(c=(x, -1.5, 5.2), l=(x, -1.8, 1.1), k=(x, .5, 6.4)))]
    if t < cut[5]:
        x = A4; q = t - RICH; KING.put((x, .1, 1.0 + (.35 * abs(math.sin(q * 8)) if q > 0 else 0)), t, 1.45, .05 * math.sin(t * 6), up=1)
        for i, f in enumerate(FL[:2]): f.put((x + (-2.4, 2.4)[i], -1.2, .3 * abs(math.sin(t * 7 + i))), t, .8, (.1, -.1)[i] * math.sin(t * 7))
        for i, c in enumerate(CO): u = ((t - cut[4]) * .9 + (i * 7 % 26) / 26) % 1; c.location = (x + ((i * 11 % 26) / 12.5 - 1) * 3.4, (.9 if i % 2 else -2.0), 8.2 - 8.4 * u); c.rotation_euler = (math.pi / 2, 0, t * 6 + i)
        return [dict(cam=((x, 0, 2.6), (x, -14.4 + .8 * ease(t, RICH, .3), 4.0)), poly=FULL, bg=("burst", "FFF3A8", "FFE066") if q < 0 else ("burst",), anc=dict(k=(x, 0, 5.9)))]
    if t < cut[6]:
        x = A5; q = t - FALL; w = ease(t, WAVE, max(.6, (CR1 - WAVE) * .8)); 
        for i, (e, a, z) in enumerate(CST):
            g = max(0, t - CR1 - .1 * (i % 3)); f = ease(g, 0, .55); s = (-1, 1, .6, -1, 1)[i]; e.location = (x - 1.2 + a + s * 1.0 * f, .5 - .5 * (i == 2) - 1.0 * f, max(0, z - z * f) + .25 * f + .05 * math.sin(t * 40 + i) * (w > .8) * (1 - f)); e.rotation_euler = (0, s * 1.5 * f, 0)
        KING.put((x - 1.2, -.9, 3.75 - 3.3 * ease(t, CR1 + .1, .4)) if t > CR1 else (x - 1.2, -.3, 3.6), t, .9, -.35 * ease(t, CR1 + .3, .3), w > .3, damp(t - CR1 - .5, .25), up=1 if t < CR1 + .4 else 0)
        for i, b in enumerate(WV): b.location = (x + 5.2 - 3.4 * w + i * .75 - (i % 2) * .6, -.9 - .35 * (i % 3), .3 + (1.0 + .5 * (i % 3)) * min(1, .5 + i * .2) + .2 * math.sin(t * 6 + i)); b.scale = (1.25, .7, 1.0 + .15 * math.sin(t * 5 + i))
        for i, m in enumerate(MN): p = i % 7; r = i // 7; m.put((x + 4.2 - 3.6 * w + p * .85 + .4 * (r % 2) + (.0 if t < CR1 else -.35 * math.sin((t - CR1) * 5) * 0), -2.3 - .3 * r + .8 * (r == 2), (.2 + 1.25 * r + .25 * abs(math.sin(t * 7 + i))) if r < 2 or p > 1 else -9), t, 1.05, .15 * math.sin(t * 7 + i), i)
        if t > CR1 + .5: sweat(SW, t, (x - 1.2, -2.0, 2.6), .9)
        return [dict(cam=((x, 0, 2.5 + shake(t - CR1 - .3, .25)), (x, -14.6, 4.0)), poly=FULL, bg=("speed",) if t < CR1 else ("gloom",), anc=dict(k=(x - 1.2, -.5, 3.4), w=(x + 1.6, -2, 4.0)))]
    if t < BREAK:
        x = A6; q = t - H6; g = .22 + .78 * back(t, GROW, .6) if t > GROW else .22 + .03 * math.sin(t * 9); PL.location = (x - 1.75, .2, 0); PL.scale = (1.0, 1.0, 1.05); FP.set(t); PS.location = (x + 1.5, .2, 0); PS.scale = (.5 + .5 * g, .5 + .5 * g, 1.05 * g if g > .3 else .32); FS.set(t)
        ENG.put((x - .15, -1.6, .4 * abs(math.sin(q * 8)) if q > 0 else 0), t, 3, arm=1 if q > 0 else None, hands=None if q > 0 else [(-.55, -.2, .8), (.72, -.45, 1.35)], k=1.05); C_.put((x + 1.5, .1, 3.76 * PS.scale.z), t, .68, .05 * math.sin(t * 6), spin=5)
        if q <= 0: CAN.location = (x + 1.15, -2.0, 1.75); CAN.rotation_euler = (0, .5 + .1 * math.sin(t * 8), math.pi); [setattr(d, "location", (x + 1.75 + .12 * (i % 3), -2.0, 1.7 - 1.3 * ((t * 2 + i / 6) % 1))) for i, d in enumerate(SW)]
        elif q > 0: spark((x + 1.5, .8, 3.0), q)
        return [dict(cam=((x, 0, 2.35 + shake(q)), (x, -14.0 + .6 * ease(t, H6, .3), 3.9)), poly=FULL, bg=("burst", "B8F2CE", "86E0A8") if q < 0 else ("burst",), anc=dict(s=(x + 1.5, 0, 5.3), l=(x - 1.75, 0, 4.6)))]
    C_.put((0, -.3, 0), t, 1.5, sq=damp(t - BREAK, .2), spin=6); return [dict(cam=((0, 0, 2.95), (0, -15.6, 4.2)), poly=FULL, bg=("burst",), anc=dict(c=(0, -1, 2.6)))]
run(update)
