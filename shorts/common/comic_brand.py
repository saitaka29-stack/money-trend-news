"""漫画ショートの部品その11（95〜97で使用）：香水びん、しずく、箱、広告の看板、手足つきの工場、木の樽、ウイスキーびん、天使、お札の羽、暗転なしの集合部品"""
from comic_food import *
class Perfume(Thing):
    """架空の香水びん（特定のブランドに似せない）"""
    def __init__(s, c="FFC2D9", liq="FF7FB0"):
        m, g = M(c), M("FFD23F"); s.base(1.2, m, hz=1.05, r=.18, fx=.45); b = s.b
        box((2.3, 1.0, 2.3), (0, 0, 1.25), m, b, .22); box((1.9, 1.04, 1.35), (0, -.02, 1.0), M(liq), b, .14); box((.16, .06, 1.7), (-.95, -.52, 1.35), M("FFFFFF"), b, .03)
        cyl(.34, .35, (0, 0, 2.55), g, b, .04); box((.95, .8, .85), (0, 0, 3.1), g, b, .12); ball(.24, (0, 0, 3.65), M("FFF3B8"), b, seg=18); s.f = SFace(b, 0, -.56, 1.2, 1.75)
class Drop(Thing):
    """中身のしずくくん"""
    def __init__(s, c="FF7FB0"):
        m = M(c); s.base(.78, m, hz=.7, r=.14, fx=.3); b = s.b; ball(.85, (0, 0, .85), m, b, (1, .8, .95), 32); cone(.72, .02, 1.25, (0, 0, 1.85), m, b, 32, 0); ball(.14, (-.45, -.55, 1.2), M("FFFFFF"), b, (1, .5, 1.5), 14); s.f = SFace(b, 0, -.68, .88, 1.4)
class Gift(Thing):
    """化粧箱"""
    def __init__(s, c="8338EC"):
        m = M(c); s.base(.85, m, hz=.8, r=.15, fx=.35); b = s.b; box((1.6, 1.2, 1.7), (0, 0, .95), m, b, .08); box((1.72, 1.32, .35), (0, 0, 1.85), M("FFD23F"), b, .05); [ball(.28, (q * .3, 0, 2.2), M("FF5A5F"), b, (1.2, .6, .8), 18) for q in (-1, 1)]; s.f = SFace(b, 0, -.64, .95, 1.4, M(INKW))
class Ad(Thing):
    """広告の看板くん"""
    def __init__(s, txt="広告"):
        m = M("FFFFFF"); s.base(1.15, M("3A86FF"), hz=1.3, r=.16, fx=.4); b = s.b; [cyl(.09, 1.0, (q * .6, .1, .45), M("6B7890"), b, 0) for q in (-1, 1)]; box((2.5, .3, 2.0), (0, 0, 1.8), M("3A86FF"), b, .08); box((2.2, .34, 1.7), (0, -.02, 1.8), m, b, .05)
        text(txt, .72, (0, -.21, 2.22), M("D8324A"), b); [ball(.11, ((i - 2) * .55, 0, 2.95), M("FFE03A"), b, seg=12) for i in range(5)]; s.f = SFace(b, 0, -.24, 1.45, 1.35)
class Factory(Thing):
    """工場くん"""
    def __init__(s, c="FF9A4D", roof="C2542B"):
        m, r = M(c), M(roof); s.base(1.15, m, hz=.85, r=.18, fx=.45); b = s.b; box((2.2, 1.3, 1.7), (0, 0, .95), m, b, .07)
        for i in range(3): x = -1.1 + .733 * i; prism([(x, 0), (x + .733, 0), (x, .62)], 1.3, (0, 0, 1.78), r, b, .03)
        cyl(.2, 1.3, (.75, .25, 2.3), M("8E99AB"), b, .03); cyl(.22, .2, (.75, .25, 2.85), M("E0483C"), b, .02); s.f = SFace(b, 0, -.68, .95, 1.55); s.p = [ball(.2, (0, 0, 0), M("FFFFFF"), b, seg=14) for _ in range(3)]
    def put(s, loc, t, *a, **k):
        super().put(loc, t, *a, **k)
        for i, o in enumerate(s.p): u = (t * 1.1 + i / 3) % 1; o.location = (.75 + .35 * u, .25, 3.0 + 1.0 * u); o.scale = (max(.01, .5 + 1.2 * math.sin(math.pi * u)) * (1 if u < .95 else .01),) * 3
class Cask(Thing):
    """木の樽くん。level(a) で胸の窓の中身が減る。sleep=目を閉じる"""
    def __init__(s, c="C98A4B", win=False):
        m, h = M(c), M("5B6478"); s.base(1.25, m, hz=1.1, r=.18, fx=.45); b = s.b; P_ = [(.85, .1), (1.02, .5), (1.14, 1.0), (1.18, 1.45), (1.14, 1.9), (1.02, 2.4), (.85, 2.8)]
        for (r0, z0), (r1, z1) in zip(P_, P_[1:]): cone(r0, r1, z1 - z0 + .01, (0, 0, (z0 + z1) / 2), m, b, 44, 0)
        for r, z in ((1.0, .38), (1.17, 1.0), (1.17, 1.9), (1.0, 2.5)): cyl(r + .03, .15, (0, 0, z), h, b, .02, v=44)
        cyl(.78, .06, (0, 0, 2.82), M("A56B35"), b, 0); s.zl = []; f = -1.16
        for q in (-1, 1): s.zl.append(line([(q * .36 + .15 * math.cos(math.pi * i / 10), f - .06, (1.88 if win else 1.72) - .09 * math.sin(math.pi * i / 10)) for i in range(11)], .035, EYE, b))
        s.f = SFace(b, 0, f, 1.78 if win else 1.5, 1.6); s.w = None
        if win: box((1.5, .2, .78), (0, -1.1, .72), M("2A2438"), b, .05); box((1.34, .24, .62), (0, -1.1, .72), M("FFF6DC"), b, .02); s.w = box((1.34, .1, .62), (0, -1.2, .72), M("E8901E"), b, 0)
    def put(s, loc, t, mode="", **k):
        sl = mode == "sleep"; super().put(loc, t, "" if sl else mode, **k)
        for z in s.zl: z.hide_render = not sl
        if sl:
            for e in s.f.f.eyes: e.scale = (.001,) * 3
    def level(s, a): s.w.scale = (1, 1, max(.01, a)); s.w.location.z = .41 + .31 * a
class Whisky(Thing):
    """架空のウイスキーびん"""
    def __init__(s, lab="12年", size=.62):
        m = M("E8901E"); s.base(1.0, m, hz=1.1, r=.17, fx=.38); b = s.b; cyl(.95, 2.3, (0, 0, 1.25), m, b, .14); cone(.9, .36, .6, (0, 0, 2.62), m, b, 40, .03); cyl(.34, .7, (0, 0, 3.15), m, b, .03); cyl(.42, .42, (0, 0, 3.6), M("2A2438"), b, .05)
        box((1.5, .3, .85), (0, -.86, .78), M("FFF6DC"), b, .04); text(lab, size, (0, -1.04, .78), M("1A1420"), b); box((.13, .1, 1.1), (-.72, -.66, 1.85), M("FFD9A0"), b, .03); s.f = SFace(b, 0, -.98, 1.88, 1.45)
def angel(i=1):
    """天使の人：輪っかと羽"""
    p = Emo(i); torus(.42, .07, (0, 0, 2.45), M("FFD23F"), p.b, (0, 0, 0))
    for q in (-1, 1): [ball(r, (q * x, .35, z), M("FFFFFF"), p.b, (1.2, .3, .75), 20) for r, x, z in ((.42, .72, 1.05), (.34, 1.1, 1.25), (.26, 1.4, 1.5))]
    return p
def glass_(k=1):
    e = empty(); e.scale = (k,) * 3; cyl(.3, .5, (0, 0, 0), M("E6F6FF"), e, .04); cyl(.31, .28, (0, 0, -.1), M("E8901E"), e, .03); return e
def oldman(i=3):
    """白いひげと白髪の人"""
    p = Shock(i); w = M("FFFFFF"); ball(.56, (0, .12, 1.6), w, p.b, (1.02, .97, .92), 32); [ball(.17, (x, -.44, z), w, p.b, seg=14) for x, z in ((-.28, 1.13), (-.1, 1.02), (.1, 1.02), (.28, 1.13), (0, .88))]; return p
def parcel(k=1): e = empty(); e.scale = (k,) * 3; box((.9, .8, .75), (0, 0, 0), M("D9A05B"), e, .04); box((.2, .83, .78), (0, 0, 0), M("FFF0C4"), e, .01); return e
