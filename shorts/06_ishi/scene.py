"""ただの石：箱から石が登場 → 1975年の売り場 → 「ペットです！」 → 箱と説明書 → しつけ → みんなで笑う → 商品になる → 箱へ戻る"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../common"))
from comic_props import *
from mathutils import noise as nz
GY, CT, CT2 = M("AEB4BF"), M("F0B56B"), M("D9934A")

class Rock:
    """ドヤ顔の石"""
    def __init__(s):
        s.o = empty(); b = ball(1, (0, 0, .78), GY, s.o, seg=48)
        for v in b.data.vertices:
            p = v.co.copy(); n = nz.noise(p * 1.1 + Vector((3, 1, 7))) * .42 * (.35 if p.y < -.6 else 1); v.co = p * (1 + n); v.co.x *= 1.22; v.co.y *= .95; v.co.z = max(-.78, v.co.z * .86)
        for x, z, r in ((-.82, 1.2, .1), (.88, .45, .13), (-.75, .35, .07)): ball(r, (x, -.62, z), M("8D94A3"), s.o, (1.2, .5, .8), 14)
        s.f = Face(s.o, 0, -.98, .9, 1.75); s.br = [box((.34, .09, .1), (q * .37, -1.05, 1.25), K0, s.o, .02) for q in (-1, 1)]
        s.c = empty((0, 0, 0), s.o); torus(1.03, .1, (0, 0, .28), M("FF3B3B"), s.c).scale = (1.12, .98, 1); ball(.17, (0, -1.12, .16), M("FFD23F"), s.c)
        s.t = tears(s.o, 1.4, -1.12, .8, .37)
    def put(s, loc, t, k=1, sq=0, rot=0, sad=False, collar=False, turn=0, tear=False):
        s.o.location = loc; s.o.scale = (k * (1 + sq * .6), k * (1 + sq * .6), k * (1 - sq)); s.o.rotation_euler = (0, rot, turn); s.f.set(t, sad)
        for q, b in zip((-1, 1), s.br): b.rotation_euler = (0, q * .38 if sad else -q * .2, 0)
        for o in s.c.children: o.hide_render = not collar
        cry(s.t, t, .82, tear)
    def off(s): s.o.location = HIDE
class Tray:
    """ワラを敷いた箱の下半分"""
    def __init__(s):
        s.o = empty(); box((3.1, 2.5, .14), (0, 0, .07), CT2, s.o); box((3.1, .14, .62), (0, -1.2, .31), CT, s.o); box((3.1, .14, .62), (0, 1.2, .31), CT, s.o); [box((.14, 2.5, .62), (q * 1.5, 0, .31), CT, s.o) for q in (-1, 1)]
        rd = random.Random(2); st = []
        for i in range(70):
            x, y, a = rd.uniform(-1.4, 1.4), rd.choice((rd.uniform(-1.25, -1.0), rd.uniform(-1, 1))), rd.uniform(0, 3.1); d = Vector((math.cos(a), math.sin(a) * .5, rd.uniform(-.25, .5))) * .3; p = Vector((x, y, .62)); st.append(line([p - d, p + d], .035, M("FFE27A"), None))
        j = join(st); j.parent = s.o
class Cover:
    """空気穴と持ち手のある箱"""
    def __init__(s):
        s.o = empty(); box((3.3, 2.7, 2.4), (0, 0, 1.2), CT, s.o, .06); [cyl(.17, .06, (x, -1.36, z), K0, s.o, 0, (math.pi / 2, 0, 0)) for x in (-1.1, -.37, .37, 1.1) for z in (1.95,)]
        box((2.3, .05, .95), (0, -1.36, 1.0), M("FFFFFF"), s.o, .02); text("PET?" if not JA else "ペット?", .62 if JA else .8, (0, -1.41, 1.0), M("E0392B"), s.o)
        prism([(-1.5, 0), (1.5, 0), (.55, .85), (-.55, .85)], .16, (0, 0, 2.38), CT2, s.o, .03); box((.62, .2, .2), (0, 0, 2.95), K0, s.o, .05)
    def put(s, loc, rot=0, k=1, sq=0): s.o.location = loc; s.o.rotation_euler = (0, rot, 0); s.o.scale = (k * (1 + sq * .5), k, k * (1 - sq))
def mini():
    o = [box((1.1, .95, .95), (0, 0, .475), CT, None, .05), prism([(-.5, 0), (.5, 0), (.2, .28), (-.2, .28)], .1, (0, 0, .94), CT2)] + [cyl(.07, .04, (x, -.48, .76), K0, None, 0, (math.pi / 2, 0, 0), 14) for x in (-.33, 0, .33)]
    o += [ball(.24, (0, -.45, .34), GY, None, (1.3, .5, .85), 18)] + [ball(.045, (q * .1, -.58, .38), K0, None, (1, .5, 1.2), 10) for q in (-1, 1)]; return join(o)
RK, RK2, TR, TR2, CV, CV2 = Rock(), Rock(), Tray(), Tray(), Cover(), Cover()
MB = copies(mini(), 42)
SL, BY, F1, F2, F3 = Person(3), Person(0), Person(1), Person(2), Person(5)
floor(0, "FFF3DC")
A1 = 200; floor(A1, "E4F0FF"); box((3.4, 1.8, 1.0), (A1, 0, .5), M("3A86FF"), bevel=.08); box((3.7, 2.1, .16), (A1, 0, 1.06), M("FFFFFF"), bevel=.05)
SG = empty((A1 + .0, -1.1, .05)); box((2.5, .12, .8), (0, 0, .48), M("FFE03A"), SG, .06); text("約1200円" if JA else "about $4", .5 if JA else .55, (0, -.08, .48), K0, SG)
A2 = 400; floor(A2, "FFE9F0"); box((2.6, 1.8, .7), (A2, .2, .35), M("8338EC"), bevel=.1)
A3 = 600; floor(A3, "DDF3E4")
A4 = 800; floor(A4, "FFF0C9")
BK = empty(); BKP = []                                              # 説明書
for q in (-1, 1): e = empty((0, 0, 0), BK); box((1.15, .1, 1.5), (q * .6, 0, 0), M("FF5A5F"), e, .03); text(("石の" if q < 0 else "飼い方") if JA else ("ROCK" if q < 0 else "CARE"), .36, (q * .6, -.07, .3), M("FFFFFF"), e); cyl(.26, .03, (q * .6, -.06, -.32), GY, e, 0, (math.pi / 2, 0, 0)); BKP.append(e)
A5 = 1000; floor(A5, "D6F2C4"); [cyl(.07, .9, (A5 + x, 2.6, .45), M("FFFFFF"), v=12) for x in range(-5, 6)]; box((11, .1, .16), (A5, 2.6, .65), M("FFFFFF"))
A6 = 1200; floor(A6, "E3DBFF")
A7 = 1400; floor(A7, "FFE3EA")

B0 = m(0, 1, .42); B1 = m(1, 1, .48); B2 = m(2, 1, .40); B3 = m(3, 1, .58); B4 = m(4, 1, .47); B5 = m(5, 1, .48); B6 = m(6, 1, .56); OPEN = .22
save(cut=CUT, open=OPEN, b0=B0, b1=B1, b2=B2, b3=B3, b4=B4, b5=B5, b6=B6, brk=BREAK)
def wall(t, t0, cx, dur, y=2.6, n=42):
    """小箱が降ってきて壁になる"""
    for i, o in enumerate(MB):
        r, c = divmod(i, 7); u = (t - t0 - (r * 7 + (c * 3) % 7) / n * dur) / .28
        if u < 0 or i >= n: o.location = HIDE; continue
        o.location = (cx + (c - 3) * 1.22 + .25 * (r % 2), y, r * 1.2 + 7 * max(0, 1 - u) ** 1.5 + (.12 * abs(math.sin((u - 1) * 2.4)) * math.exp(-(u - 1)) if u > 1 else 0)); o.rotation_euler = (0, .3 * max(0, 1 - u) * (-1) ** i, 0)
def update(t):
    for p in (SL, BY, F1, F2, F3, RK, RK2): p.off()
    for o in MB + [BK, TR.o, TR2.o, CV.o, CV2.o]: o.location = HIDE
    for p in (SL, BY, F1, F2, F3): p.o.rotation_euler = (0, 0, 0)
    if t < CUT[1]:
        TR.o.location = (0, 0, 0); q = t - OPEN; u = max(0, q)
        CV.put((1.2 * u * 2, 0, 14 * u - 6 * u * u) if u < 1.0 else HIDE, .05 * math.sin(t * 70) if q < 0 else 2.2 * u, 1)
        RK.put((0, 0, .3 + (1.1 * math.sin(math.pi * cl(q / .4)) if q > 0 else 0)), t, 1.12, squash(t, OPEN + .4, .28)); wall(t, B0, 0, .95)
        e = ease(t, B0, .7); sh = shake(t, OPEN + .4) + shake(t, B0 + .3, .08)
        return [dict(cam=((0, 0, 1.75 + 1.0 * e + sh), (0, -10.8 - 4.2 * e, 3.6 + .8 * e)), poly=FULL, bg=("burst",), anc=dict(rk=(0, -1, 2.3)))]
    if t < CUT[2]:
        e = ease(t, B1 - .05, .22); u, d = split(e, 1000); RK.put((A1, -.1, 1.14), t, .95, squash(t, CUT[1] + .1)); SG.location.z = HIDE[2] if t < B1 else .05
        F1.put((A1 - 2.35, -.4, 0), t, 1, turn=.5, k=1.05); BY.put((A1 + 2.35, -.4, 0), t, 2, turn=-.5, k=1.05)
        r = [dict(cam=((A1, 0, 1.75), (A1, -12.6 + .8 * e, 3.6)), poly=u, bg=("dots", "FFE3A6", "FFC861"), anc=dict(rk=(A1, -1, 2.9), l=(A1 - 2.35, -.4, 2.4)))]
        if e > .02:
            g = back(t, B1 + .05, .3); SG.location = (A1, -1.25, .05); SG.scale = (max(.01, g),) * 3; u_ = t > B1 + .4
            r.append(dict(cam=((A1, 0, .25), (A1, -10.6 + .3 * math.sin(t * 3), 1.6)), poly=d, bg=("burst",), anc=dict(sg=(A1, -1.3, .5))))
        return r
    if t < CUT[3]:
        g = back(t, B2, .3) if t > B2 else 0; SL.put((A2 - 2.1, -.5, 0), t, 3, hands=[(-.6, -.35, .9), (.75, -.5, 1.0 + .75 * g)], k=1.15, up=.12 * abs(math.sin(t * 9)) if t > B2 else 0); RK.put((A2, 0, .7 + .1 * abs(math.sin(t * 8)) * g), t, 1.0, squash(t, B2, .2), collar=t > B2)
        F2.put((A2 + 2.3, .1, 0), t, 1, sad=True, k=1.05, turn=-.35)
        z = 1.2 * ease(t, B2 - .05, .25)
        return [dict(cam=((A2, 0, 1.8 + shake(t, B2)), (A2, -13 + z, 3.5)), poly=FULL, bg=("dots", "FFD0DD", "FFA3BC") if t < B2 else ("burst",), anc=dict(sl=(A2 - 2.0, -.7, 2.6), f=(A2 + 2.3, 0, 2.6), rk=(A2, -1, 2.5)))]
    if t < CUT[4]:
        e = ease(t, B3 - .05, .22); u, d = split(e, 960); q = t - CUT[3]; TR.o.location = (A3, 0, 0); dr = CUT[3] + .1; cv = CUT[3] + .75
        RK.put((A3, 0, .3 + 5 * (1 - ease(t, dr, .25))), t, 1.0, squash(t, dr + .25, .25), collar=True); c = cl((t - cv) / .28)
        CV.put((A3, 0, 7 * (1 - c * c)), .02 * math.sin(t * 40) if c >= 1 else 0, 1, squash(t, cv + .28, .15))
        r = [dict(cam=((A3, 0, 1.55 + shake(t, cv + .28)), (A3, -11.2, 3.0)), poly=u, bg=("dots", "BFE0FF", "7FBCF5"), anc=dict(hole=(A3 - 1.1, -1.4, 1.95), top=(A3, 0, 3.2)))]
        if e > .02:
            BY.put((A4 - 1.35, -.2, 0), t, 0, hands=[(-.4, -.65, .95), (.75, -.6, .95)], k=1.15, turn=.25); RK2.put((A4 + 1.35, 0, 0), t, .95, .05 * abs(math.sin(t * 6)), collar=True); BK.location = (A4 - .95, -1.45, 1.0 + .04 * math.sin(t * 6)); BK.scale = (.88,) * 3
            BK.rotation_euler = (.0, .04 * math.sin(t * 5), 0); o = ease(t, B3 + .05, .3)
            for s, p in zip((-1, 1), BKP): p.rotation_euler = (0, 0, s * (1.4 - 1.1 * o))
            r.append(dict(cam=((A4, 0, .25), (A4, -11.6, 1.9)), poly=d, bg=("burst", "A5F0E0", "5AD6C0"), anc=dict(by=(A4 - 1.35, -.3, 2.4), bk=(A4 - 1, -1.5, 1.9))))
        return r
    if t < CUT[5]:
        e = ease(t, B4 - .05, .22); u, d = split(e, 960); pt = ease(t, CUT[4] + .1, .15)
        SL.put((A5 - 1.7, -.3, 0), t, 3, hands=[(-.6, -.1, .7), (.7, -.75, 1.0 + .5 * pt)], k=1.15, turn=.3); RK.put((A5 + 1.2, 0, 0), t, 1.15, squash(t, CUT[4] + .5, .12), collar=True)
        r = [dict(cam=((A5 + .1, 0, 1.6), (A5 + .1, -11.6, 3.1)), poly=u, bg=("burst", "A5DCFF", "7CC6F7"), anc=dict(sl=(A5 - 1.7, -.4, 2.6), rk=(A5 + 1.2, -1, 2.3)))]
        if e > .02:
            BY.put((A6 - 1.75, -.4, 0), t * .3, 0, sad=True, hands=[(-.6, -.1, .7), (1.05, -.6, .62)], k=1.15, turn=.3); RK2.put((A6 + 1.2, 0, 0), t, 1.15, collar=True)
            r.append(dict(cam=((A6 - .15, 0, .5), (A6 - .15, -13.4, 2.2)), poly=d, bg=("gloom",), anc=dict(by=(A6 - 1.75, -.4, 2.5), rk2=(A6 + 1.2, -1, 2.2))))
        return r
    if t < CUT[6]:
        if t < B5:
            RK.put((A6, 0, 0), t, 1.35, .04 * math.sin(t * 5), sad=True, collar=True, tear=True)
            return [dict(cam=((A6, 0, 1.6), (A6, -10.5 + .6 * ease(t, CUT[5], 1.2), 2.8)), poly=FULL, bg=("gloom",), anc=dict(rk=(A6, -1, 2.7)))]
        j = lambda p: .3 * abs(math.sin(t * 9 + p)); RK.put((A7, -.7, .15 * abs(math.sin(t * 9))), t, .95, collar=True, rot=.08 * math.sin(t * 9))
        F1.put((A7 - 1.95, -.2, j(0)), t, 1, arm=1, k=1.1, rot=.12 * math.sin(t * 8)); F2.put((A7 + 1.95, -.2, j(1)), t, 2, arm=1, k=1.1, rot=-.12 * math.sin(t * 8)); BY.put((A7 - .8, 1.7, .5 + j(2)), t, 0, arm=1, k=1.1); F3.put((A7 + .95, 1.7, .5 + j(3)), t, 4, arm=1, k=1.1)
        return [dict(cam=((A7, 0, 1.9 + shake(t, B5)), (A7, -13.2 + .7 * ease(t, B5, 1.2), 3.9)), poly=FULL, bg=("burst",), anc=dict(rk=(A7, -1.5, 2.0), l=(A7 - 1.95, -.2, 2.9)))]
    # ただの石 → 首輪・箱・行列 → 箱が閉じて冒頭へ
    g = t > B6; TR.o.location = (0, 0, 0) if g else HIDE; RK.put((0, 0, .3 if g else 0), t, 1.12, squash(t, B6, .28), collar=g and t < BREAK - .1)
    if g: wall(t, B6 + .05, 0, .8)
    c = cl((t - BREAK) / .26); CV.put((0, 0, 9 * (1 - c * c)) if c > 0 else HIDE, 0, 1, squash(t, BREAK + .26, .1))
    e = ease(t, B6, .5) * (1 - ease(t, BREAK - .3, .5))
    return [dict(cam=((0, 0, 1.75 + 1.0 * e + shake(t, B6)), (0, -10.8 - 4.2 * e, 3.6 + .8 * e)), poly=FULL, bg=("burst",) if g else ("dots", "E3E6EC", "C3C8D3"), anc=dict(rk=(0, -1, 2.3)))]
run(update)
