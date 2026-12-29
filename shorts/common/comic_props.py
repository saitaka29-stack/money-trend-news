"""漫画ショートの小道具と時刻の部品（10〜12で使用）"""
from comic_cast import *
P = json.load(open(f"{W}/phrases.json")); JA = any("ぁ" <= c <= "ん" for c in json.load(open(f"{W}/lines.json"))[0])
def tm(i, ja, en=None):
    """i文目の句の時刻。1.5 = 2番目の句のまん中。日英で別の値を渡せる"""
    q = ja if JA or en is None else en; j = int(q); p = P[i]
    return S[i] + (p[-1][1] if j >= len(p) else p[j][0] + (p[j][1] - p[j][0]) * (q - j))
CUT = [s - .12 for s in S]
def events(**k): json.dump(dict(cut=CUT, **k), open(f"{W}/events.json", "w"))
def floor(x, c): box((18, 13, .3), (x, -2.5, -.15), M(c), bevel=0)
def dome(r, h, loc, m, parent=None):
    o = ball(r, loc, m, parent, seg=40); o.data = o.data.copy()
    for v in o.data.vertices: v.co.z = max(0, v.co.z) * h / r
    return o
def bounce(t, a, k=.2):
    """着地のつぶれ"""
    q = t - a; return k * math.exp(-q * 6) * abs(math.cos(q * 15)) if q > 0 else 0
def shake(t, a, k=.1): q = t - a; return k * math.exp(-q * 5) * math.sin(q * 60) if q > 0 else 0
def crown(parent, loc, k=1):
    e = empty(loc, parent); e.scale = (k,) * 3; g = M("FFD23F"); cyl(.42, .22, (0, 0, .1), g, e)
    for i in range(6): q = math.pi * i / 3; ball(.12, (.38 * math.cos(q), .38 * math.sin(q), .3), g, e, (1, 1, 1.6), 12)
    return e
def bill(parent=None, k=1):
    """架空のお札（本物に似せない）"""
    e = empty((0, 0, 0), parent); e.scale = (k,) * 3; box((1.3, .08, .68), (0, 0, 0), M("6FCB8A"), e, .02); box((1.12, .1, .5), (0, 0, 0), M("D6F5DE"), e, .02); cyl(.17, .12, (0, 0, 0), M("6FCB8A"), e, rot=(math.pi / 2, 0, 0)); return e
def coin(k=1): e = empty(); e.scale = (k,) * 3; cyl(.3, .1, (0, 0, 0), M("FFD23F"), e, rot=(math.pi / 2, 0, 0)); cyl(.2, .12, (0, 0, 0), M("FFB400"), e, rot=(math.pi / 2, 0, 0)); return e
def plane(c="3F7BFF"):
    e = empty(); w = M("FFFFFF"); ball(1, (0, 0, 0), w, e, (1.35, 2.9, 1.3), 40)
    for q in (-1, 1): ball(1, (q * 2.0, .5, -.25), M(c), e, (1.9, .75, .14), 32).rotation_euler = (0, 0, q * .25); cyl(.36, .9, (q * 1.9, .1, -.62), M("FFB400"), e, rot=(math.pi / 2, 0, 0))
    ball(1, (0, 2.45, 1.05), M("FF5A5F"), e, (.16, .7, 1.05), 24); return e, Face(e, 0, -2.9, .12, 1.9)
def cloud():
    c = empty(); [ball(r, (x, 0, z), M("FFFFFF"), c, seg=20) for r, x, z in ((.7, 0, 0), (.5, .75, -.12), (.52, -.72, -.1))]; return c
