"""3分の1バーガー：リングで激突して大きいほうが負ける → 4分の1の王者に挑戦 → 味は大好評 → でも客が来ない → 3より4が大きい？ → 切って比べる → 伝え方を変えたら行列 → 冒頭へ"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../common"))
from comic_props import *

class Burger:
    """r=肉の太さ（見た目の量）。flag=旗の文字"""
    def __init__(s, flag, col, king=False, thick=.5):
        s.o = empty(HIDE); o = s.o; bn = M("E9A24A"); z = 0
        cyl(1.0, .42, (0, 0, .24), bn, o, .16); cyl(1.1, thick, (0, 0, .47 + thick / 2), M("7A4226"), o, .14); z = .47 + thick
        prism([(-1.12, 0), (-.5, -.34), (.12, 0), (.55, -.3), (1.12, 0), (1.12, .07), (-1.12, .07)], 1.5, (0, -.3, z), M("FFC72E"), o, .02); cyl(1.14, .1, (0, 0, z + .1), M("5CC24A"), o, .04)
        for i in range(12): q = i * .5236; ball(.2, (1.05 * math.cos(q), 1.05 * math.sin(q), z + .09), M("5CC24A"), o, (1, 1, .45), 12)
        ball(1.06, (0, 0, z + .2), bn, o, (1, 1, .92), 36); s.f = Face(o, 0, -.98, z + .58, 1.7); s.top = z + 1.18
        for x, h in ((-.5, .84), (-.15, .95), (.3, .9), (.62, .74), (.05, .82)): ball(.07, (x, -.72 + .3 * (h - .74), z + h), M("FFF2D0"), o, (1.3, .8, .7), 10)
        cyl(.045, 1.1, (0, 0, s.top + .4), M("B97C40"), o, v=10); s.fl = empty((0, 0, s.top + 1.05), o); box((1.45, .1, .8), (0, 0, 0), M(col), s.fl, .05); text(flag, .62, (0, -.08, 0), M("FFFFFF"), s.fl)
        if king: crown(o, s.top - .02, 1.15); s.fl.location = (0, 0, s.top + 1.35)
        s.h = [ball(.2, HIDE, M(col), None) for _ in (0, 1)]; hide(s.o, *s.h)
    def put(s, loc, t, k=1, rot=0, sad=False, sq=0, up=0):
        s.o.location = loc; s.o.scale = (k * (1 + sq * .5), k * (1 + sq * .5), k * (1 - sq)); s.o.rotation_euler = (0, rot, 0); s.f.set(t, sad); s.fl.rotation_euler = (0, .06 * math.sin(t * 7), .25 * math.sin(t * 4))
        for q, h in zip((-1, 1), s.h): h.location = (loc[0] + q * 1.32 * k * math.cos(rot) + math.sin(rot) * k, loc[1] - .4, loc[2] + (.8 + 1.1 * up + .1 * up * math.sin(t * 20 + q)) * k - q * math.sin(rot) * 1.2 * k); h.scale = (k,) * 3
def sector(R_, a0, a1, d, m, par): return prism([(0, 0)] + [(R_ * math.cos(a0 + (a1 - a0) * i / 24), R_ * math.sin(a0 + (a1 - a0) * i / 24)) for i in range(25)], d, (0, 0, 0), m, par, .03)
class Patty:
    """n等分した肉。1切れだけ前に出る"""
    def __init__(s, n, col):
        s.o = empty(HIDE); a = 2 * math.pi / n; s.a = a; s.sl = []
        for i in range(n):
            e = empty((0, 0, 0), s.o); q = math.pi / 2 - a / 2 + i * a; sector(1.42, q + .02, q + a - .02, .34, M("9A5630" if i else col), e); s.sl.append((e, q + a / 2))
        s.f = Face(s.sl[0][0], 0, -.22, .88, 1.15); hide(s.o)
    def put(s, loc, t, e, k=1):
        s.o.location = loc; s.o.scale = (k,) * 3; s.f.set(t)
        for i, (o, q) in enumerate(s.sl): o.location = (.06 * math.cos(q), 0, .06 * math.sin(q)) if i else (0, -.35 * e, .06 + .75 * e)

BIG, SML = Burger("1/3", "FF4D4D", thick=.62), Burger("1/4", "3A6FD8", True, .4); PP = [Person(i) for i in range(5)]; hide(*PP); SW = drops(6, M("6CC9FF"), .13); STAR = [ball(.16, HIDE, M("FFE03A"), None, (1, .5, 1), 8) for _ in range(6)]; hide(*STAR)
HR_ = []
for _ in range(9):
    e = empty(HIDE); [ball(.2, (x, 0, .1), M("FF4D6D"), e, (1, .7, 1), 14) for x in (-.14, .14)]; bpy.ops.mesh.primitive_cone_add(radius1=.3, depth=.42, location=(0, 0, -.13), rotation=(math.pi, 0, 0), vertices=18); fin(bpy.context.object, M("FF4D6D"), e).scale = (1, .6, 1); HR_.append(e)
hide(*HR_)
# リング
def arena(x):
    floor(x, "F3F6FF"); box((7.0, 5.2, .5), (x, 0, -.02), M("3A6FD8"), bevel=.05); box((6.7, 5.0, .06), (x, 0, .25), M("FFFFFF"), bevel=0)
    for a, c in ((-3.1, "FF4D4D"), (3.1, "3A6FD8")): cyl(.13, 2.6, (x + a, 2.2, 1.4), M(c))
    for z, c in ((1.0, "FF4D4D"), (1.7, "FFFFFF"), (2.4, "3A6FD8")): line([(x - 3.1, 2.2, z), (x + 3.1, 2.2, z)], .05, M(c))
arena(0); A1 = 200; floor(A1, "E1E9FF"); box((3.0, 2.2, 1.2), (A1, 0, .6), M("FFD23F"), bevel=.1); box((3.6, 2.6, .5), (A1, 0, .25), M("F2A900"), bevel=.08); floor(A1 + 60, "FFD9D9")
A2 = 400; floor(A2, "FFF0D0"); box((6.2, 1.5, 1.0), (A2, -.9, .5), M("FF8F5A"), bevel=.08); box((6.4, 1.7, .14), (A2, -.9, 1.05), M("FFFFFF"), bevel=.03)
A3 = 600; floor(A3, "D5DAEC"); box((3.4, 1.6, 1.3), (A3, .2, .65), M("8E5F9A"), bevel=.06)
AW = [box((.62, 1.5, .16), (A3 - 1.86 + .62 * i, .1, 4.65), M("FF5A5F" if i % 2 else "FFFFFF"), bevel=.02) for i in range(7)]; [setattr(a, "rotation_euler", (.45, 0, 0)) for a in AW]; [cyl(.08, 4.6, (A3 + q * 2.0, .3, 2.3), M("C9D2E0")) for q in (-1, 1)]
A4 = 800; floor(A4, "E9E1FF"); N3, N4 = empty(HIDE), empty(HIDE); hide(N3, N4)
for e, s_, c in ((N3, "3", "FF4D4D"), (N4, "4", "3A6FD8")): o = text(s_, 2.6, (0, 0, 1.0), M(c), e); o.data.extrude = .25; o.data.bevel_depth = .05
F3, F4 = Face(N3, 0, -.42, 1.0, 1.1), Face(N4, -.05, -.42, .72, 1.1); floor(A4 + 60, "FFF0D0")
A5 = 1000; floor(A5, "D9F0FF"); P3, P4 = Patty(3, "FF8A5B"), Patty(4, "7FB2FF"); floor(A5 + 60, "DDE0F0")
A6 = 1200; floor(A6, "FFF3C9"); SG = empty(HIDE); box((4.0, .16, 1.25), (0, 0, 0), M("FFFFFF"), SG, .06); box((4.2, .1, 1.45), (0, .06, 0), M("FF4D4D"), SG, .06); text("こっちが大!" if JA else "I'M BIGGER!", .68 if JA else .56, (0, -.12, 0), M("E8303A"), SG); hide(SG)

HIT = .5; KO = at(0, 2, 1.0) - .1; B1 = at(1, 1.95, .52) - .05; YUM = at(2, 1, .5); LONE = at(3, 1, .4); BIG4 = at(4, .45, .35); B4 = at(4, 1, 1.0) - .05; SHR = at(4, 1.5, 1.4); CUTT = CUT[5] + .3; B5 = at(5, 1, 1.0) - .05; H6 = at(6, 2, .55); BREAK = END - .34
events(hit=HIT, ko=KO, b1=B1, yum=YUM, lone=LONE, big4=BIG4, b4=B4, shr=SHR, cutt=CUTT, b5=B5, h6=H6, brk=BREAK)
def hearts(t, t0, c, w=2.4, up=2.4):
    for i, h in enumerate(HR_):
        v = (t - t0) * .8 - i / 9
        if v > 0: u = v % 1; h.location = (c[0] + ((i * 4 % 9) / 4 - 1) * w, c[1], c[2] + up * u); h.scale = (max(.01, 1.2 * math.sin(math.pi * u)),) * 3
def fight(t):
    """突進 → 激突 → 押し合い → 大きいほうが倒れる"""
    q = t - HIT; a = ease(t, 0, HIT) ** 2; w = .07 * math.sin(t * 30) if q > 0 else 0; k = t - KO
    if k < 0:
        BIG.put((-2.2 + .65 * a + w, -.3, .28), t, 1.22, .1 * a, sq=damp(q, .15)); SML.put((2.35 - .7 * a + w, -.3, .28), t, .82, -.1 * a, sq=damp(q, .15))
    else:
        f = ease(k, 0, .4); BIG.put((-1.55 + 1.75 * f, -1.0, .28 + 1.25 * f), t, 1.12, -1.3 * f, True, damp(k - .38, .15)); SML.put((1.65 + .35 * f, -.3, .28 + .5 * abs(math.sin(k * 8))), t, 1.0, up=1)
        for i, s in enumerate(STAR): p = t * 4 + i * 1.047; s.location = (-1.9 + 1.0 * math.cos(p), -1.2 + .4 * math.sin(p), 3.3 + .15 * math.sin(p * 2)) if f > .9 else HIDE
def update(t):
    clear(); cut = CUT
    if t < cut[1]:
        fight(t); return [dict(cam=((0, 0, 2.1 + shake(t - HIT, .2) + shake(t - KO - .38, .25)), (0, -14.8 + .8 * ease(t, HIT, .4), 4.0)), poly=FULL, bg=("burst",), anc=dict(b=(-1.6, -.5, 3.6), s=(1.5, -.5, 3.6)))]
    if t < cut[2]:
        e = ease(t, B1, .22); u, d = split(e, 960); x = A1; SML.put((x, -.2, 1.2), t, 1.15, .04 * math.sin(t * 5), up=ease(t, cut[1], .3)); [p.put((x + q * 2.45, -.8, .35 * abs(math.sin(t * 7 + q))), t, i, arm=1, k=.95) for i, (p, q) in enumerate(((PP[0], -1), (PP[1], 1)))]
        ps = [dict(cam=((x, 0, 2.55), (x, -14.4 + .8 * ease(t, cut[1], 1), 4.0)), poly=u, bg=("burst", "B9D2FF", "8FB4FF"), anc=dict(k=(x, -.5, 5.6)))]
        if e > .02: y = A1 + 60; m = back(t, B1 + .05, .45); BIG.put((y + .4 - 5 * (1 - m), -.4, .12 * abs(math.sin(t * 9))), t, .92, .06 * math.sin(t * 9), up=.6); ps.append(dict(cam=((y, 0, .75 + shake(t - B1 - .3)), (y, -13.0, 1.9)), poly=d, bg=("burst", "FFB0A6", "FF8A7E"), anc=dict(b=(y + .4, -.5, 4.2))))
        return ps
    if t < cut[3]:
        x = A2; q = t - YUM
        for i, p in enumerate(PP[:3]): p.put((x + (i - 1) * 2.05, .1, .35 + (.45 * abs(math.sin(q * 8 + i)) if q > 0 else 0)), t, i, arm=1 if q > 0 else None, hands=None if q > 0 else [(-.3, -.62, 1.15 + .12 * math.sin(t * 16 + i)), (.3, -.62, 1.15 + .12 * math.sin(t * 16 + i))], k=1.15)
        BIG.put((x, -1.9, 1.1), t, .78, sq=damp(q, .15)); 
        if q > 0: hearts(t, YUM, (x, -.6, 2.4))
        return [dict(cam=((x, 0, 2.1), (x, -13.6 + .7 * ease(t, YUM, .3), 3.8)), poly=FULL, bg=("dots", "FFE3A6", "FFC861") if q < 0 else ("burst", "FFC2D1", "FF9DB5"), anc=dict(b=(x, -1.5, 3.6)))]
    if t < cut[4]:
        x = A3; q = t > LONE; BIG.put((x, -.5, 1.3), t, 1.05, .04 * math.sin(t * 3), q)
        for i, p in enumerate((PP[0], PP[2])): p.put((x - 5.0 + 3.4 * (t - cut[3]) + (-1.9 * i), -2.2 - .5 * i, 0), t, i, arm=0, k=.95, turn=.7)
        if q: sweat(SW, t, (x, -1.7, 3.5), 1.7, 1.0)
        return [dict(cam=((x, 0, 2.3), (x, -14.0, 3.8)), poly=FULL, bg=("gloom",) if q else ("dots", "C9D9F5", "9DB9EA"), anc=dict(b=(x, -.5, 4.1)))]
    if t < cut[5]:
        e = ease(t, B4, .22); u, d = split(e, 960); x = A4; g = back(t, BIG4, .4); PP[1].put((x, -1.6, 0), t, 1, hands=[(-.6, -.1, .75), (.3, -.56, 1.12)], k=1.15, rot=.07 * math.sin(t * 3))
        N3.location = (x - 1.45, 0, 2.7 + .1 * math.sin(t * 5)); N3.scale = (1 - .38 * g,) * 3; N4.location = (x + 1.35, 0, 2.55 + .1 * math.sin(t * 5 + 1)); N4.scale = (1 + .42 * g,) * 3; F3.set(t, g > .5); F4.set(t)
        ps = [dict(cam=((x, 0, 2.35), (x, -13.8, 3.6)), poly=u, bg=("burst", "D9C8FF", "BFA6FA"), anc=dict(n3=(x - 1.45, -.4, 2.6), n4=(x + 1.35, -.4, 5.6), p=(x, -1.6, 2.6)))]
        if e > .02:
            y = A4 + 60; v = ease(t, SHR, .5); PP[3].put((y - 1.75, -.6, 0), t, 3, hands=[(-.6, -.1, .75), (.75, -.45, 1.2)], k=1.25); BIG.put((y + 1.0, -.4, 0), t, 1.0 - .62 * v, .05 * math.sin(t * 14) * v, v > .3); ps.append(dict(cam=((y, 0, .75), (y, -12.8, 1.9)), poly=d, bg=("dots", "FFE3A6", "FFC861"), anc=dict(b=(y + 1.0, -.4, 1.15 + 2.9 * (1 - .6 * v)), p=(y - 1.75, -.6, 3.0))))
        return ps
    if t < cut[6]:
        e = ease(t, B5, .22); u, d = split(e, 1010); x = A5; g = back(t, CUTT, .4); P4.put((x - 1.62, -.3, 1.75), t, g, 1.0); P3.put((x + 1.62, -.3, 1.75), t, g, 1.0)
        ps = [dict(cam=((x, 0, 2.05 + shake(t - CUTT, .12)), (x, -14.2, 2.5)), poly=u, bg=("burst", "A5DCFF", "7CC6F7"), anc=dict(p4=(x - 1.62, -.8, .1), p3=(x + 1.62, -.8, .1), top=(x + 1.62, -.8, 4.2)))]
        if e > .02: y = A5 + 60; BIG.put((y + 1.15, -.2, 0), t, .95, .03 * math.sin(t * 30), True); PP[0].put((y - 1.8, -.6, 0), t, 0, sad=True, hands=[(-.55, -.3, 1.0), (.55, -.3, 1.0)], k=1.0); sweat(SW, t, (y + 1.15, -1.4, 2.0), 1.4); ps.append(dict(cam=((y, 0, .7), (y, -12.8, 1.9)), poly=d, bg=("gloom",), anc=dict(b=(y + 1.15, -.4, 3.8), p=(y - 1.8, -.6, 2.8))))
        return ps
    if t < BREAK:
        x = A6; q = t - H6; g = back(t, at(6, 1, .3), .3) if t > at(6, 1, .3) else 0; BIG.put((x, .1, 0 + (.3 * abs(math.sin(q * 8)) if q > 0 else 0)), t, 1.35, up=1 if g > 0 else 0, sad=g <= 0)
        if g > 0: SG.location = (x, -1.9, .85); SG.scale = (g,) * 3; SG.rotation_euler = (0, .05 * math.sin(t * 7), 0)
        for i, (p, a) in enumerate(zip(PP, (-2.3, 2.3, -2.75, 2.75, 0))):
            if i < 4: v = ease(t, at(6, 1, .3) + .12 * i, .5); s = 1 if a > 0 else -1; p.put((x + a + s * 5 * (1 - v), -.5 if i < 2 else -2.7, .4 * abs(math.sin(t * 8 + i)) if q > 0 else 0), t, i, arm=1, k=1.0)
        if q > 0: hearts(t, H6, (x, -.9, 2.6), 2.6, 3.0)
        return [dict(cam=((x, 0, 2.3), (x, -14.2 + .6 * ease(t, H6, .3), 3.9)), poly=FULL, bg=("gloom", "C9D2F0", "93A0CF") if g <= 0 else ("burst",), anc=dict(b=(x, -.4, 5.0)))]
    BIG.put((-2.2, -.3, .28), t, 1.22); SML.put((2.35, -.3, .28), t, .82); return [dict(cam=((0, 0, 2.1), (0, -14.8, 4.0)), poly=FULL, bg=("burst",), anc=dict(b=(-1.6, -.5, 3.6)))]
run(update)
