"""漫画ショートの部品その13（300〜302で使用）：カードくん、硬貨くん、手数料くん、スマホくん、バーガー、配達員、どんぶり、はかり、具材、棚"""
from comic_brand import *
J = lambda a, b: a if JA else b
class Card(Thing):
    """架空のカード"""
    def __init__(s, c="3A6FD8"):
        m = M(c); s.base(1.45, m, hz=.8, r=.18, fx=.55); b = s.b; prism(rrect_(2.9, 1.85, .25), .28, (0, 0, 1.15), m, b, .05); box((2.9, .3, .3), (0, .0, 1.78), M("1F2F66"), b, 0)
        box((.5, .08, .38), (-.95, -.16, 1.2), M("FFD23F"), b, .05); [box((.42, .05, .1), (.25 + .5 * i - .6, -.16, .48), M("DCE8FF"), b, 0) for i in range(4)]; s.f = SFace(b, .2, -.17, 1.25, 1.45, M("F4F0FA"))
class Yen(Thing):
    """走って逃げる硬貨"""
    def __init__(s, c="FFD23F"): m = M(c); s.base(.78, m, hz=.75, r=.14, fx=.3); cyl(.8, .28, (0, 0, .95), m, s.b, .05, (math.pi / 2, 0, 0)); cyl(.64, .32, (0, 0, .95), M("FFE98A"), s.b, .02, (math.pi / 2, 0, 0)); s.f = SFace(s.b, 0, -.2, 1.0, 1.25)
class Fee(Thing):
    """覆面をした手数料くん"""
    def __init__(s, lab):
        m = M("7A4FD0"); s.base(1.15, m, hz=.95, r=.2, fx=.45); b = s.b; ball(1.15, (0, 0, 1.3), m, b, (1, .8, 1.08), 40); box((2.0, .5, .5), (0, -.68, 1.62), M("2A2438"), b, .2); s.f = SFace(b, 0, -.98, 1.5, 1.7)
        for q in (-1, 1): ball(.21, (q * .36, -.9, 1.6), M("FFFFFF"), b, (1, .35, 1), 20)
        g = Sign(lab, .5, 1.9, .72, "FFFFFF", "D8324A"); g.o.parent = b; g.put((0, -1.0, .55)); cone(.5, .08, .9, (0, 0, 2.75), M("2A2438"), b, 24)
class App(Thing):
    """スマホくん（配達アプリ。架空の画面）"""
    def __init__(s, c="1FAF7A"):
        m = M("2A2438"); s.base(1.0, m, hz=1.1, r=.18, fx=.42); b = s.b; prism(rrect_(1.95, 3.3, .28), .34, (0, 0, 1.75), m, b, .05); prism(rrect_(1.7, 2.95, .18), .38, (0, 0, 1.78), M("9FE8CB"), b, .02); box((1.7, .4, .6), (0, 0, 2.95), M(c), b, .02)
        for i in range(2): box((1.35, .05, .3), (0, -.2, .55 + .42 * i), M(("FFD23F", "FFC2A0")[i]), b, .04)
        s.f = SFace(b, 0, -.22, 1.95, 1.7)
class Burger(Thing):
    def __init__(s):
        m = M("E8A04B"); s.base(1.15, m, hz=.85, r=.17, fx=.45); b = s.b; cyl(1.05, .42, (0, 0, .42), m, b, .14); cyl(1.15, .22, (0, 0, .72), M("7A4326"), b, .08)
        [ball(.2, (1.05 * math.cos(q), 1.05 * math.sin(q), .9), M("7CCB5A"), b, (1.3, 1.3, .5), 12) for q in (math.pi * i / 7 for i in range(14))]; cyl(1.1, .12, (0, 0, .98), M("FFD23F"), b, .03); dome(1.15, 1.0, (0, 0, 1.03), m, b)
        [ball(.06, (.75 * math.cos(q) * r, .75 * math.sin(q) * r, 1.95 - .3 * r), M("FFF3D0"), b, (1, 1, .6), 8) for q, r in ((.3, .6), (1.5, .8), (2.8, .6), (4.0, .5), (5.2, .7))]; s.f = SFace(b, 0, -1.12, 1.35, 1.45)
def rider(i=4, c="1FAF7A"):
    """配達員（架空の色）"""
    p = Shock(i); dome(.6, .55, (0, .02, 1.62), M(c), p.b); box((.9, .12, .1), (0, -.5, 1.68), M("FFFFFF"), p.b, .03); box((1.35, .8, 1.3), (0, .75, 1.0), M(c), p.b, .1); box((1.38, .83, .14), (0, .75, 1.5), M("FFFFFF"), p.b, .02); return p
# ---------- マーラータン ----------
class Food(Thing):
    """顔つきの具材。kind: kinoko tofu ebi yasai renkon tamago wurst niku"""
    def __init__(s, kind, face=True):
        s.kind = kind; c = dict(kinoko="F3E3C4", tofu="FFF6DC", ebi="FF8A5C", yasai="57B85A", renkon="F2D9B0", tamago="FFFFFF", wurst="D9543F", niku="E8606A")[kind]; m = M(c); s.base(.62, m, hz=.55, r=.12, fx=.26); b = s.b; fz, fy = .75, -.5
        if kind == "kinoko": cyl(.34, .8, (0, 0, .5), m, b, .08); dome(.78, .6, (0, 0, .85), M("C0562F"), b); [ball(.13, (x, -.5, z), M("FFF3D0"), b, (1, .5, 1), 12) for x, z in ((-.35, 1.15), (.3, 1.2), (0, 1.35))]; fz, fy = .55, -.36
        elif kind == "tofu": box((1.15, .9, 1.1), (0, 0, .65), m, b, .09)
        elif kind == "ebi": [ball(.36 - .03 * i, (.5 * math.cos(q), 0, .85 + .5 * math.sin(q)), M(("FF8A5C", "FFC2A0")[i % 2]), b, (1, 1, 1), 18) for i, q in enumerate((2.2, 1.5, .8, .1, -.6, -1.3))]; ball(.45, (-.42, -.05, 1.05), m, b, seg=24); [line([(-.5, -.3, 1.4), (-.8 + .25 * i, -.4, 2.0), (-1.1 + .5 * i, -.4, 2.2)], .03, m, b) for i in (0, 1)]; fz, fy = 1.05, -.52
        elif kind == "yasai": [ball(.5, (x, 0, z), M(k), b, (1, .8, 1.1), 20) for x, z, k in ((-.35, 1.15, "3E9B57"), (.35, 1.15, "3E9B57"), (0, 1.3, "57B85A"))]; cyl(.36, .9, (0, -.05, .5), M("E9F7D8"), b, .1); fz, fy = .6, -.43
        elif kind == "renkon": cyl(.75, .4, (0, 0, .85), m, b, .06, (math.pi / 2, 0, 0)); [cyl(.13, .44, (.48 * math.cos(q), 0, .85 + .48 * math.sin(q)), M("8A5A33"), b, 0, (math.pi / 2, 0, 0), 16) for q in (math.pi * i / 3.5 for i in range(7))]; fz, fy = .9, -.23
        elif kind == "tamago": ball(.66, (0, 0, .72), m, b, (1, .8, 1.15), 28); ball(.34, (0, -.42, .5), M("FFB400"), b, (1, .4, 1), 20); fz, fy = 1.0, -.53
        elif kind == "wurst": ball(.5, (0, 0, .8), m, b, (.85, .85, 1.5), 24); fz, fy = .9, -.44
        else: prism(rrect_(1.3, .95, .3), .3, (0, 0, .75), m, b, .08); [line([(-.4, -.19, z + .05), (0, -.19, z - .04), (.4, -.19, z + .05)], .04, M("FFD9D6"), b) for z in (.38, 1.1)]; fz, fy = .78, -.2
        s.f = SFace(b, 0 if kind != "ebi" else -.42, fy, fz, .85 if kind in ("kinoko", "yasai", "tamago", "ebi") else 1.05)
KINDS = ("kinoko", "tofu", "ebi", "yasai", "renkon", "tamago", "wurst", "niku")
class Bowl(Thing):
    """赤いどんぶり。tops=上にのせる具材（種類の番号）"""
    def __init__(s, c="D8324A", tops=(), soup="F2642E"):
        m = M(c); s.base(1.45, m, hz=.85, r=.2, fx=.5); b = s.b; cone(.62, 1.5, 1.25, (0, 0, .85), m, b, 48, .05); cyl(1.56, .2, (0, 0, 1.5), M("FFFFFF"), b, .05, v=48); cyl(1.4, .06, (0, 0, 1.6), M(soup), b, 0, v=48); cyl(.62, .2, (0, 0, .2), M("8E1B2E"), b, .04); s.f = SFace(b, 0, -1.22, .98, 1.85); s.t = []
        n = len(tops)
        for i, k in enumerate(tops):
            a = math.pi * (i + .5) / n; f = Food(KINDS[k]); f.o.parent = b; f.at_ = (-.95 * math.cos(a) * (1 if n > 1 else 0), .35 * math.sin(a) - .25 * (i % 2), 1.35 + .55 * (i % 2 == 0) * (n > 3)); s.t.append(f)
    def deco(s, t, n=9, mode=""):
        for i, f in enumerate(s.t):
            if i < n: f.put(f.at_, t, mode, .8, arm=.3, ph=i); [setattr(x, "location", HIDE) for x in f.l.ft]
            else: f.o.location = HIDE
class Scale_(Thing):
    """はかりくん。v=0〜1 で針が回る"""
    def __init__(s):
        m = M("35B58C"); s.base(1.5, m, hz=.7, r=.18, fx=.7); b = s.b; prism([(-1.45, 0), (1.45, 0), (1.05, 1.9), (-1.05, 1.9)], 1.5, (0, 0, .1), m, b, .12); cyl(.78, .12, (0, -.78, 1.05), M("FFFFFF"), b, .02, (math.pi / 2, 0, 0)); cyl(1.9, .16, (0, 0, 2.3), M("C9D4E4"), b, .05, v=44); cyl(.3, .3, (0, 0, 2.1), M("8E99AB"), b)
        [box((.06, .04, .16), (.64 * math.sin(a), -.86, 1.05 + .64 * math.cos(a)), M("1A1420"), b, 0).__setattr__("rotation_euler", (0, a, 0)) for a in (-2, -1.3, -.65, 0, .65, 1.3, 2)]; s.n = empty((0, -.9, 1.05), b); box((.09, .05, .55), (0, 0, .25), M("FF3B3B"), s.n, 0); s.f = SFace(b, 0, -.9, 1.0, .01); s.f.set(0)
    def needle(s, v): s.n.rotation_euler = (0, -2 + 4 * v, 0)
def tongs(): e = empty(); [line([(0, 0, 1.1), (q * .25, 0, .5), (q * .08, 0, 0)], .07, M("C9D4E4"), e) for q in (-1, 1)]; return e
def coins(L, t, a, p, q, h=1.6, sp=1.3, gap=.12, k=.9, loop=False):
    """p から q へ飛ぶ硬貨の列"""
    for i, c in enumerate(L):
        u = (t - a - gap * i) * sp
        if loop and u > 0: u %= max(1.0, gap * len(L) * sp)
        if 0 < u < 1: put(c, (p[0] + (q[0] - p[0]) * u, p[1] + (q[1] - p[1]) * u, p[2] + (q[2] - p[2]) * u + h * math.sin(math.pi * u)), k, 0, t * 9 + i)
        else: c.location = HIDE
