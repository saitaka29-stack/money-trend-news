"""漫画ショートの部品その11（220〜222で使用）：牛タン、スーツケース、七輪、ごはん、さおだけ、軽トラ、座席、横向きの飛行機、÷の記号、時計"""
from comic_wear import *
from comic_daily import steam_, puffs
class Tan(Thing):
    """牛タンくん（舌の形。まん中に筋、おなかに名前）。grill=焼き目つき"""
    def __init__(s, grill=False):
        rim, m = M("A8472F" if grill else "D9566E"), M("D98A5C" if grill else "FF9CA6"); s.base(1.1, m, hz=1.0, r=.18, fx=.4); b = s.b
        def shape(w, top, bot):
            r = w * 1.0; p = [(r * math.cos(a), bot + r + r * math.sin(a)) for a in [math.pi + math.pi * i / 20 for i in range(21)]]
            return p + [(w * 1.03, top - .35), (w * .9, top), (w * .45, top + .1), (0, top - .04), (-w * .45, top + .1), (-w * .9, top), (-w * 1.03, top - .35)]
        prism(shape(1.12, 3.15, .1), .55, (0, 0, 0), rim, b, .14); prism(shape(.95, 3.0, .26), .63, (0, 0, 0), m, b, .08); ink = M("5A2A1E")
        line([(0, -.33, 2.9), (0, -.33, 2.35)], .045, rim, b)
        if grill: [setattr(box((.62, .06, .13), (q * .5, -.31, z), ink, b, .02), "rotation_euler", (0, -.45, 0)) for q, z in ((-1, 2.55), (1, 2.8), (-1, 1.15), (1, 1.4))]
        else: [ball(.055, (x, -.32, z), M("D9566E"), b, (1, .4, 1), 10) for x, z in ((-.6, 2.6), (.6, 2.65), (-.35, 2.75), (.35, 2.5))]
        text("牛タン", .44, (0, -.36, .66), M("FFFFFF" if grill else "8E1F33"), b); s.f = SFace(b, 0, -.35, 1.92, 1.6)
class Case:
    """スーツケース"""
    def __init__(s, c="3A86FF"):
        s.o = empty(); box((1.0, .5, 1.25), (0, 0, .78), M(c), s.o, .12); [box((.07, .54, 1.2), (x, 0, .78), M("FFFFFF"), s.o, .02) for x in (-.25, .25)]; line([(-.25, 0, 1.35), (-.25, 0, 2.0), (.25, 0, 2.0), (.25, 0, 1.35)], .05, M("2A2438"), s.o); [ball(.1, (x, 0, .09), M("2A2438"), s.o, seg=12) for x in (-.35, .35)]
    def put(s, loc, k=1, rot=0): put(s, loc, k, rot)
class Grill:
    """七輪。炭が赤い。網の高さは z=1.62"""
    def __init__(s, face=True):
        o = s.o = empty(); cone(1.25, 1.6, 1.3, (0, 0, .75), M("C98A5B"), o, 44, .05); cyl(1.66, .2, (0, 0, 1.4), M("8A4B2A"), o, .04); cyl(1.45, .1, (0, 0, 1.49), M("FF5A1F"), o, .0)
        [ball(.26, (1.0 * math.cos(a), .8 * math.sin(a), 1.44), M("FFD23F" if i % 2 else "D8324A"), o, (1, 1, .5), 14) for i, a in enumerate([j * 2 * math.pi / 9 for j in range(9)])]
        [box((3.2, .05, .05), (0, y, 1.62), M("3A3F55"), o, 0) for y in (-1.2, -.6, 0, .6, 1.2)]; [box((.05, 2.6, .05), (x, 0, 1.62), M("3A3F55"), o, 0) for x in (-1.2, -.6, 0, .6, 1.2)]; box((.7, .12, .32), (0, -1.33, .35), M("3A2318"), o, .04)
        s.f = SFace(o, 0, -1.5, .95, 1.6) if face else None
    def put(s, loc, t, mode="", k=1, sq=0):
        s.o.location = loc; s.o.scale = (k * (1 + sq * .4), k, k * (1 - sq))
        if s.f: s.f.set(t, mode)
class Rice(Thing):
    """麦ごはんのお茶わん"""
    def __init__(s):
        m = M("3A6EA5"); s.base(1.0, m, hz=.8, r=.17, fx=.36); b = s.b; cone(.45, 1.0, .95, (0, 0, .6), m, b, 40, .05); ball(.95, (0, 0, 1.08), M("FFFBEE"), b, (1, 1, .8), 30); [ball(.07, (.75 * math.cos(a), .75 * math.sin(a), 1.5 - .1 * (i % 3)), M("D9B36A"), b, (1, 1, .6), 8) for i, a in enumerate([j * .9 - 3 for j in range(7)])]; s.f = SFace(b, 0, -.86, .72, 1.3, M(INKW))
class Pole(Thing):
    """さおだけくん"""
    def __init__(s, c="6DBE5A", dk="3E8E3F", h=3.9):
        m = M(c); s.base(.5, m, hz=1.25, r=.17, fx=.26); b = s.b; cyl(.46, h, (0, 0, h / 2 + .1), m, b, .05); [cyl(.52, .14, (0, 0, z), M(dk), b, .04) for z in (.7, 1.75, 2.95, h)]; cyl(.3, .05, (0, 0, h + .12), M(dk), b, 0); ball(.2, (-.13, -.38, 3.45), M("D9F2B8"), b, (.5, .4, 1.6), 12); s.f = SFace(b, 0, -.5, 2.42, 1.15)
class Kei:
    """右へ走る軽トラ。荷台の上に竿を積む。show(竿の本数)"""
    def __init__(s, c="FFFFFF", trim="2FA36B", label="金物屋"):
        o = s.o = empty(); b = s.b = empty((0, 0, 0), o); w = M(c); g = M(trim); box((3.1, 1.7, .75), (-.95, 0, 1.15), w, b, .05); box((3.14, 1.74, .2), (-.95, 0, .88), g, b, .03); box((1.45, 1.7, 1.75), (1.4, 0, 1.55), w, b, .2); box((.95, 1.74, .68), (1.52, 0, 1.95), M("BFE9FF"), b, .06); box((.1, 1.4, 1.1), (.55, 0, 2.3), g, b, .02); box((.1, 1.4, 1.5), (-2.4, 0, 2.05), g, b, .02); ball(.15, (2.1, -.72, 1.05), M("FFD23F"), b, seg=14)
        for x in (-1.75, 1.45): cyl(.5, .35, (x, -.76, .5), M("2A2438"), o, .05, (math.pi / 2, 0, 0)); cyl(.22, .4, (x, -.77, .5), M("E8EDF6"), o, .02, (math.pi / 2, 0, 0))
        s.f = SFace(b, 1.5, -.87, 1.35, 1.1); s.p = []
        for i in range(5): e = empty((-.5, -.55 + .27 * i, 2.95 + .1 * (i % 2)), b); cyl(.13, 5.6, (0, 0, 0), M("6DBE5A"), e, .02, (0, math.pi / 2, 0), 18); [cyl(.155, .1, (x, 0, 0), M("3E8E3F"), e, 0, (0, math.pi / 2, 0), 18) for x in (-1.9, -.6, .7, 2.0)]; s.p.append(e)
        box((2.5, .06, .74), (-.95, -.87, 1.2), g, b, .02); text(label, .56, (-.95, -.93, 1.2), w, b)
    def put(s, loc, t, mode="", k=1, drop_=None, run=1, rot=0):
        """drop_: 竿ごとの浮き上がり（0=荷台の上）。None で全部のる"""
        s.o.location = loc; s.o.scale = (k,) * 3; s.o.rotation_euler = (0, rot, 0); s.b.location.z = .07 * abs(math.sin(t * 16)) * run; s.b.rotation_euler = (0, .025 * math.sin(t * 16) * run, 0); s.f.set(t, mode)
        for i, e in enumerate(s.p): e.location.z = 2.95 + .1 * (i % 2) + (drop_[i] if drop_ else 0)
class Seat(Thing):
    """座席くん"""
    def __init__(s, c="2FA36B"):
        m = M(c); s.base(1.0, m, hz=1.05, r=.17, fx=.45); b = s.b; box((1.7, .5, 2.3), (0, .25, 1.45), m, b, .2); box((1.1, .55, .62), (0, .2, 2.75), M("FFFFFF"), b, .15); box((1.7, 1.3, .5), (0, -.25, .55), m, b, .16); [box((.24, 1.2, .3), (q * .92, -.2, 1.1), M("2A2438"), b, .08) for q in (-1, 1)]; s.f = SFace(b, 0, -.03, 1.75, 1.5)
class Jet:
    """横向き（右向き）の飛行機"""
    def __init__(s, c="2FA36B"):
        o = s.o = empty(); w, m = M("FFFFFF"), M(c); ball(1, (0, 0, 0), w, o, (3.0, .95, .98), 40); prism([(-2.9, .1), (-1.7, .55), (-2.5, 1.95), (-3.2, 1.95)][::-1], .25, (0, 0, 0), m, o, .05); prism([(-1.0, 0), (.7, 0), (-.9, -1.3), (-1.7, -1.3)], .22, (0, -1.0, -.25), m, o, .05).rotation_euler = (-.5, 0, 0)
        [ball(.17, (x, -.9 + .05 * abs(x), .28), M("6CC3F5"), o, (1, .4, 1.2), 14) for x in (-1.5, -1.05, -.6, -.15, .3)]; [cyl(.2, .2, (x, -.3, -1.1), M("2A2438"), o, .03, (math.pi / 2, 0, 0)) for x in (-.5, 1.6)]; s.f = SFace(o, 1.45, -.86, .1, 1.55)
    def put(s, loc, t, mode="", k=1, rot=0): s.o.location = loc; s.o.scale = (k,) * 3; s.o.rotation_euler = (0, rot, 0); s.f.set(t, mode)
class Div(Thing):
    """わり算の記号 ÷"""
    def __init__(s, c="8338EC"):
        m = M(c); s.base(1.6, m, hz=1.4, r=.2, fx=.45); b = s.b; box((3.0, .8, .95), (0, 0, 1.85), m, b, .2); [ball(.48, (0, 0, z), m, b, seg=28) for z in (.72, 3.0)]; s.f = SFace(b, 0, -.43, 1.93, 1.6, M(INKW))
class Clock:
    def __init__(s):
        o = s.o = empty(); cyl(1.15, .3, (0, 0, 0), M("2A2438"), o, .05, (math.pi / 2, 0, 0)); cyl(1.0, .36, (0, 0, 0), M("FFFFFF"), o, .02, (math.pi / 2, 0, 0)); [box((.08, .1, .2), (.82 * math.sin(a), -.2, .82 * math.cos(a)), M("1A1420"), o, 0) for a in (0, math.pi / 2, math.pi, -math.pi / 2)]
        s.a, s.b = empty((0, -.22, 0), o), empty((0, -.24, 0), o); box((.12, .06, .75), (0, 0, .35), M("1A1420"), s.a, 0); box((.12, .06, .5), (0, 0, .22), M("E0483C"), s.b, 0)
    def put(s, loc, a=0, k=1): put(s, loc, k); s.a.rotation_euler = (0, a, 0); s.b.rotation_euler = (0, a / 12 + 2.0, 0)
_put = put
def put(o, *a, **k): _put(o.o if hasattr(o, "o") else o, *a, **k)
def nabe():
    """なべ"""
    e = empty(); cyl(.7, .75, (0, 0, .4), M("AEB9CC"), e, .06); cyl(.76, .1, (0, 0, .8), M("8E99AB"), e, .02); ball(.12, (0, 0, .95), M("2A2438"), e, seg=12); [torus(.18, .06, (q * .82, 0, .55), M("2A2438"), e) for q in (-1, 1)]; return e
def nejis(): e = empty(); cyl(.45, .25, (0, 0, .9), M("8E99AB"), e, .03, v=6); cyl(.2, .9, (0, 0, .4), M("AEB9CC"), e, .02); [cyl(.24, .07, (0, 0, .1 + .18 * i), M("8E99AB"), e, 0) for i in range(4)]; return e
