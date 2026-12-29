"""テレビの箱：テレビの箱から自転車 → 投げられて壊れる → 会社を変えても同じ → 箱にテレビを印刷 → 配達員が急に丁寧 → 破損が激減 → 冒頭へ"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../common"))
from comic_props import *
CB, CB2, BK, TIRE = M("DDA468"), M("B97C40"), M("1E2230"), M("30364A")

class Bike:
    def __init__(s, col="FF5A5F", hurt=False):
        s.o = empty(HIDE); s.b = empty((0, 0, 0), s.o); m = M(col); s.w = []; b = s.b
        for x in (-1.12, 1.12):
            w = empty((x, 0, .66), b); ring(.57, .1, (0, 0, 0), TIRE, w); cyl(.12, .2, (0, 0, 0), M("C9D2E0"), w, rot=(math.pi / 2, 0, 0), v=16); [line([(-.52 * math.cos(q), 0, -.52 * math.sin(q)), (.52 * math.cos(q), 0, .52 * math.sin(q))], .018, M("C9D2E0"), w) for q in (0, 1.05, 2.1)]; s.w.append(w)
        A_, B_, C_, D_ = (-1.12, 0, .66), (-.55, 0, 1.6), (.75, 0, 1.7), (-.15, 0, .6)
        for p in ([A_, B_, C_, D_, A_], [B_, D_], [C_, (1.12, 0, .66)]): line(p, .075, m, b)
        line([C_, (.68, 0, 2.1), (.35, 0, 2.2)], .065, TIRE, b); line([B_, (-.62, 0, 1.85)], .06, TIRE, b); ball(.2, (-.62, 0, 1.9), TIRE, b, (1.7, 1, .55))
        ball(.62, (.08, -.05, 1.28), m, b, (1.08, .55, .92), 32); s.f = Face(b, .08, -.42, 1.3, 1.35)
        if hurt: [setattr(box((.42, .05, .13), (.45, -.38, 1.68), M("FFE3B8"), b, .02), "rotation_euler", (.3, r, 0)) for r in (.7, -.7)]
        s.hurt = hurt; hide(s.o)
    def put(s, loc, t, k=1, rot=0, sad=False, sq=0, turn=0):
        s.o.location = loc; s.o.scale = (k * (1 + sq * .5), k, k * (1 - sq)); s.o.rotation_euler = (0, rot, turn); s.f.set(t, sad)
        for w in s.w: w.rotation_euler = (0, t * 5, 0) if not s.hurt else (0, 0, 0)
        if s.hurt: s.w[1].rotation_euler = (0, 0, .75); s.w[1].location = (1.32, -.25, .6); s.w[0].scale = (1.12, 1, .84)
class Carton:
    """横長の箱。tv=テレビの絵つき"""
    def __init__(s, tv=False, note=False):
        s.o = empty(HIDE); o = s.o; box((3.5, .8, 2.3), (0, 0, 1.15), CB, o, .05); box((3.54, .3, .06), (0, 0, 2.31), CB2, o, 0)
        if tv:
            box((3.1, .06, 1.8), (0, -.41, 1.26), BK, o, .03); box((2.86, .06, 1.56), (0, -.44, 1.28), M("5CCBFF"), o, .02); box((1.1, .06, .1), (0, -.41, .26), BK, o, .02)
            for x in (-1.0, -.7): prism([(x - .1, .62), (x + .02, .62), (x + .42, 1.94), (x + .3, 1.94)], .03, (0, -.48, 0), M("D6F3FF"), o, 0)
            s.f = Face(o, .15, -.52, 1.32, 1.7)
        else:
            [ring(.17, .035, (x, -.41, 1.92), CB2, o) for x in (-1.42, -.92)]; line([(-1.42, -.42, 1.92), (-1.25, -.42, 2.12), (-1.02, -.42, 2.12), (-.92, -.42, 1.92)], .03, CB2, o)
            for x in (1.05, 1.4): prism([(x - .13, 1.95), (x + .13, 1.95), (x, 2.16)], .03, (0, -.41, 0), CB2, o, 0); box((.09, .03, .22), (x, -.41, 1.84), CB2, o, 0)
            s.f = Face(o, 0, -.46, 1.45 if note else 1.2, 1.5 if note else 1.7)
            if note: box((3.0, .05, .82), (0, -.43, .5), M("FFFFFF"), o, .02); text("丁寧に!" if JA else "CAREFUL!", .72 if JA else .56, (0, -.48, .5), M("E8303A"), o)
        hide(s.o)
    def put(s, loc, t, k=1, rot=0, sad=False, sq=0, turn=0): s.o.location = loc; s.o.scale = (k * (1 + sq * .5), k, k * (1 - sq)); s.o.rotation_euler = (0, rot, turn); s.f.set(t, sad)

TV, BX, BN, TV2 = Carton(True), Carton(), Carton(note=True), Carton(True); BIKE, HURT = Bike(), Bike(hurt=True); SH = Shards(["DDA468", "B97C40", "5CCBFF", "1E2230", "F0C48C"])
OW = Person(3); G1 = Person(1, True); G2 = Person(0, "2FA36B"); G3 = Person(4, "E07A1F"); G4 = Person(4, "E07A1F"); hide(OW, G1, G2, G3, G4); SW = drops(6, M("6CC9FF"), .13)
floor(0, "FFE9C2"); A1 = 200; floor(A1, "E3E8F2"); A2 = 400; floor(A2, "DDE9DF"); A3 = 600; floor(A3, "FFF0C9"); A4 = 800; floor(A4, "D9F0FF"); A5 = 1000; floor(A5, "FFE3E3"); A6 = 1200; floor(A6, "E2F6E4")
PILE = [box((3.2, .8, 1.0), (A1 + 1.5, .9, .5), CB2, bevel=.05), box((2.6, .8, 1.0), (A1 + 1.8, .9, 1.5), CB, bevel=.05)]
# スタンプ（印刷）
ST = empty(HIDE); box((3.7, 1.6, .5), (0, 0, .25), M("FF5A5F"), ST, .08); cyl(.32, 1.6, (0, 0, 1.2), M("C23A44"), ST); ball(.62, (0, 0, 2.3), M("FF5A5F"), ST); SF = Face(ST, 0, -.6, 2.35, 1.2); hide(ST)
BULB = empty(HIDE); ball(.42, (0, 0, .5), M("FFE03A"), BULB); cyl(.2, .26, (0, 0, .02), M("8E99AB"), BULB); hide(BULB)
# 10箱の成績表
MINI = []
for i in range(10):
    e = empty((A4 + 60 + (i % 5 - 2) * 1.22, 0, 1.75 - 1.5 * (i // 5))); box((1.0, .5, .9), (0, 0, .5), CB, e, .05); f = Face(e, 0, -.28, .55, .95); x = [box((1.15, .06, .17), (0, -.42, .5), M("FF3B3B"), e, .02) for _ in (0, 1)]; x[0].rotation_euler.y, x[1].rotation_euler.y = .75, -.75; ok = ring(.4, .07, (0, -.42, .5), M("23B75F"), e); MINI.append((e, f, x, ok))
floor(A4 + 60, "FFF6D6")

BURST = at(0, 2, 1.0) - .05; POKE = .55
B1 = at(1, 1, 1.0) - .05; B2 = at(2, 1, .45) - .05; ST0 = at(3, 1, .35); OPEN = at(3, 2, .8) + .05
B4 = at(4, 1.6, .42) - .05; DROP = at(4, 2, .55) + .1; B5 = at(5, 1, 1.0) - .05; H6 = at(6, 2, .62); BREAK = END - .34; TH = .95
events(burst=BURST, poke=POKE, b1=B1, b2=B2, st0=ST0, open=OPEN, b4=B4, drop=DROP, b5=B5, h6=H6, brk=BREAK, th=TH)
def toss(t, t0, a, b, h=1.6, T_=TH):
    """箱を放り投げ続ける。(位置, 回転, つぶれ, 0-1)"""
    u = ((t - t0) / T_) % 1; f = cl((u - .3) / .45); return (*mix(a, b, f)[:2], a[2] + (b[2] - a[2]) * f + 4 * h * f * (1 - f)), 6.28 * f * f, damp((u - .75) * T_, .3) if u > .75 else 0, u
def update(t):
    clear(); cut = CUT
    if t < cut[1]:
        q = t - BURST; j = .28 * abs(math.sin((t - POKE) * 9)) if t > POKE and q < 0 else 0
        if q < 0:
            TV.put((0, 0, j), t, 1.35, .05 * math.sin(t * 24) * (t > POKE), sq=damp(t, .2))
            if t > POKE: BIKE.put((.95 + .3 * back(t, POKE, .25), .1, .1 + j), t, 1.25)
        else:
            SH.put((0, -.5, 1.6), q); BIKE.put((0, -.4, 1.5 * max(0, math.sin(min(q, .8) * 3.93)) if q < .8 else .12 * abs(math.sin(t * 9))), t, 1.62, .1 * math.sin(t * 7), sq=damp(q - .8, .2))
        z = .7 * ease(t, 0, BURST); return [dict(cam=((0, 0, 2.0 + shake(q, .2)), (0, -14.4 + z, 3.9)), poly=FULL, bg=("burst",), anc=dict(top=(0, -.5, 4.2)))]
    if t < cut[2]:
        e = ease(t, B1, .22); u, d = split(e, 960); lc, r, sq, w = toss(t, cut[1], (A1 - 1.9, -.7, 2.95), (A1 + 1.55, .1, 1.9), .7); a = ease(w, .02, .2) - ease(w, .28, .15)
        G1.put((A1 - 2.1, -.5, 0), t, 1, hands=[(-.5, -.35, 2.3), (.5, -.35, 2.3)] if w < .34 else [(-.45, -.45, 1.2), (.75, -.5, 1.5)], k=1.25, rot=.12 * (1 - a)); BX.put(lc if w > .28 else (A1 - 1.9, -.7, 2.95 + .15 * a), t, .72, r, w > .3, sq)
        ps = [dict(cam=((A1, 0, 1.9 + shake((w - .75) * TH, .1) * (w > .75)), (A1, -13.6, 3.2)), poly=u, bg=("speed",), anc=dict(hit=(A1 + 1.6, -.4, 3.4), g=(A1 - 2.1, -.5, 3.1)))]
        if e > .02: x = A1 + 60; HURT.put((x + .6, -.3, 0), t, 1.0, .04 * math.sin(t * 12), True); OW.put((x - 2.0, -.6, 0), t, 3, sad=True, hands=[(-.42, -.52, 1.55), (.42, -.52, 1.55)], k=1.15); sweat(SW, t, (x + .65, -1.2, 1.7), 1.0); ps.append(dict(cam=((x, 0, .75), (x, -12.0, 2.1)), poly=d, bg=("gloom",), anc=dict(bk=(x + .65, -.5, 2.6), ow=(x - 2.0, -.6, 2.8))))
        return ps
    if t < cut[3]:
        q = t - cut[2]; x = A2; sw = ease(t, cut[2] + .1, .5); G1.put((x - 1.7 - 4 * sw, 0, 0), t, 1, sad=True, k=1.2, rot=-.2 * sw); lc, r, sq, w = toss(t, B2 - .32 * TH, (x - 1.5, -.7, 2.95), (x + 1.35, -.2, 0), 1.2)
        late = t > B2 - .25; G2.put((x + 3.5 - 5.1 * sw, -.4, 0), t, 0, hands=[(-.55, -.1, .75), (.45, -.35, 1.85)] if not late else [(-.5, -.35, 2.3), (.5, -.35, 2.3)] if w < .34 else [(-.45, -.45, 1.2), (.75, -.5, 1.5)], k=1.25)
        BX.put(lc if late and w > .28 else (x - 1.5, -.7, 2.95) if late else (x + 1.35, -.2, 0), t, .78, r if late else 0, True, sq)
        if late: OW.put((x + 1.9, -2.6, 0), t, 3, sad=True, hands=[(-.42, -.52, 1.55), (.42, -.52, 1.55)], k=.85)
        return [dict(cam=((x, 0, 1.9 + (shake((w - .75) * TH, .12) if late and w > .75 else 0)), (x, -13.2, 3.4)), poly=FULL, bg=("dots", "C9F2D6", "8FDDAA") if not late else ("gloom",), anc=dict(g=(x - 1.6, -.4, 3.2), hit=(x + 1.75, -.4, 2.6)))]
    if t < cut[4]:
        x = A3; dn = ease(t, ST0, .3) - ease(t, OPEN, .3); tv = t > ST0 + .35; q = t - OPEN; (TV if tv else BX).put((x, -.4, .25 * abs(math.sin(q * 8)) if q > .3 else 0), t, 1.2, sq=damp(t - ST0 - .28, .3))
        ST.location = (x, -1.7, 6.6 - 5.3 * dn) if q < .35 else HIDE; ST.rotation_euler = (math.pi / 2 * 0, 0, 0); SF.set(t)
        if t < ST0 + .25 or q > .3: OW.put((x - 1.9, -1.9, .4 * abs(math.sin(t * 8)) if q > .3 else 0), t, 3, arm=1, k=.95)
        if t < ST0: BULB.location = (x - 1.9, -1.9, 2.75 + .1 * math.sin(t * 9)); BULB.scale = (1.3 * back(t, cut[3] + .15, .25),) * 3
        return [dict(cam=((x, 0, 2.1 + shake(t - ST0 - .28, .22)), (x, -13.6 + .8 * ease(t, OPEN, .5), 3.6)), poly=FULL, bg=("burst", "A5DCFF", "7CC6F7") if q < .1 else ("burst",), anc=dict(hit=(x, -1.5, 3.4), ow=(x - 1.9, -1.9, 2.4)))]
    if t < cut[5]:
        e = ease(t, B4, .22); u, d = split(e, 900); x = A4; st = 1.6 - 1.7 * cl((t - cut[4]) / (B4 + .8 - cut[4])); z = .06 * abs(math.sin(t * 9)); g = [(-.62, -.62, .95), (.62, -.62, .95)]
        G1.put((x - 1.75 + st, -.2, 0), t, 1, sad=True, hands=[(-.3, -.7, .95), (.8, -.7, .95)], k=1.25); G2.put((x + 1.75 + st, -.2, 0), t, 0, sad=True, hands=[(-.8, -.7, .95), (.3, -.7, .95)], k=1.25); TV.put((x + st, -1.1, 1.0 + z), t, .82); sweat(SW, t, (x - 1.75 + st, -1.0, 2.9), .9)
        ps = [dict(cam=((x, 0, 1.75), (x, -13.2, 3.1)), poly=u, bg=("burst", "BFE9FF", "8FD3FA"), anc=dict(a=(x - 1.75 + st, -.2, 3.1), b=(x + 1.75 + st, -.2, 3.1), tv=(x + st, -1.1, 3.0)))]
        if e > .02:
            y = A4 + 60
            for i, (o, f, xs, ok) in enumerate(MINI):
                n = (3, 8, 1, 6, 4, 0, 9, 7, 2, 5).index(i); g = n < 8 and t > DROP + n * .06; blink = n == 7 and g and int(t * 5) % 2; g = g and not blink
                for b in xs: b.hide_render = bool(g)
                ok.hide_render = not g; f.set(t, not g, i); o.location.z = 1.75 - 1.5 * (i // 5) + (.22 * abs(math.sin((t - DROP) * 8 + i)) if g else 0); o.rotation_euler = (0, 0 if g else .06 * math.sin(t * 30 + i), 0)
            ps.append(dict(cam=((y, 0, 1.15), (y, -13.4, 1.5)), poly=d, bg=("dots", "FFF3B8", "FFDD6B"), anc=dict(m=(y, 0, 2.9))))
        return ps
    if t < cut[6]:
        e = ease(t, B5, .22); u, d = split(e, 860); x = A5; lc, r, sq, w = toss(t, cut[5] - .1, (x - 1.7, -.7, 2.85), (x + 1.5, -.2, 0), 1.0); G3.put((x - 2.0, -.4, 0), t, 4, hands=[(-.5, -.35, 2.3), (.5, -.35, 2.3)] if w < .34 else [(-.45, -.45, 1.2), (.75, -.5, 1.5)], k=1.2); BN.put(lc if w > .28 else (x - 1.7, -.7, 2.85), t, .72, r, True, sq)
        ps = [dict(cam=((x, 0, 1.75 + .55 * e), (x, -13.0 - .8 * e, 3.1 + .55 * e)), poly=u, bg=("gloom", "C9A6A6", "8E5F66"), anc=dict(hit=(x + 1.5, -.4, 2.8), g=(x - 2.0, -.4, 3.0)))]
        if e > .02: y = A5 + 60; r = .1 * math.sin(t * 3.2); G4.put((y - 1.2, -.1, 0), t, 4, hands=[(-.1, -.85, .8), (1.3, -.75, .8)], k=1.4, rot=r * .5); TV.put((y + .45, -1.2, .9 + .05 * math.sin(t * 5)), t, .95, r); sweat(SW, t, (y - 1.2, -1.3, 3.2), .8); ps.append(dict(cam=((y, 0, 1.45), (y, -12.4, 2.7)), poly=d, bg=("burst", "FFE9A8", "FFD45E"), anc=dict(g=(y - 1.2, -.1, 3.5), tv=(y + .45, -1.2, 3.1))))
        return ps
    if t < BREAK:
        x = A6; q = t - H6; j = lambda p: .4 * abs(math.sin(t * 7 + p)) if q > 0 else 0
        TV.put((x, -.6, 1.3), t, 1.0, .04 * math.sin(t * 6), sq=damp(q, .2)); OW.put((x - 2.05, -1.2, j(0)), t, 3, arm=1 if q > 0 else 0, k=1.1); G1.put((x + 2.05, -1.2, j(1)), t, 1, arm=1 if q > 0 else 0, k=1.1); BIKE.put((x, -1.9, .05 + j(2) * .5), t, .85)
        return [dict(cam=((x, 0, 2.05 + shake(q)), (x, -13.8 + .6 * ease(t, cut[6], 1.5), 3.6)), poly=FULL, bg=("burst", "B8F2CE", "86E0A8") if q < 0 else ("burst",), anc=dict(tv=(x, -.6, 3.8)))]
    q = t - BREAK; TV.put((0, 0, 1.6 * (1 - ease(t, BREAK, .22))), t, 1.35, sq=damp(q - .2, .2)); return [dict(cam=((0, 0, 2.0), (0, -14.4, 3.9)), poly=FULL, bg=("burst",), anc=dict(top=(0, -.5, 4.2)))]
run(update)
