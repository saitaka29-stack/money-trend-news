"""漫画ショートの部品その6（43〜45で使用）：お金の木、お金の袋、コインのキャラ、虫めがね、鑑定カード、金庫、銀行"""
from comic_shock import *
def torus(R_, r, loc, m, parent=None, rot=(math.pi / 2, 0, 0)):
    bpy.ops.mesh.primitive_torus_add(major_radius=R_, minor_radius=r, location=loc, rotation=rot, major_segments=48, minor_segments=12); return fin(bpy.context.object, m, parent)
class CoinC(Thing):
    """顔つきコイン。mark="¥" か "$"。pack=荷物つき"""
    def __init__(s, mark="¥", c="FFD23F", c2="FFB400", pack=False):
        s.base(1.0, M(c), hz=.85, r=.17, fx=.38); cyl(1.05, .34, (0, 0, 1.1), M(c2), s.b, .05, (math.pi / 2, 0, 0)); cyl(.88, .4, (0, 0, 1.1), M(c), s.b, .03, (math.pi / 2, 0, 0))
        text(mark, .62, (0, -.23, 1.58), M("8A4B00" if c == "FFD23F" else "0B5A35"), s.b); s.f = SFace(s.b, 0, -.24, 1.02, 1.3)
        if pack: ball(.62, (0, .62, 1.55), M("2EC4B6"), s.b, (1.15, .8, 1)); [ball(.1, p, M("FFFFFF"), s.b, (1, .5, 1), 12) for p in ((-.6, .3, 1.95), (.62, .3, 1.9))]; ball(.2, (0, .5, 2.25), M("2EC4B6"), s.b, (1.6, .6, 1), 14)
def yen(pack=False): return CoinC(pack=pack)
def dollar(): return CoinC("$", "5FD38D", "2FA566")
class Tree:
    """お金の木。grow(e) で 0→1 に育つ。n=実の数"""
    def __init__(s, n=9, c="4CC26B", fruit=("FFD23F", "FFB400")):
        s.o = empty(); s.t = empty((0, 0, .95), s.o); cyl(.72, .85, (0, 0, .45), M("E8794A"), s.o, .08); cyl(.82, .22, (0, 0, .88), M("C95F35"), s.o, .04); cyl(.17, 2.2, (0, 0, 1.0), M("9A6236"), s.t, .03)
        [ball(r, (x, .15, z), M(c), s.t, seg=24) for r, x, z in ((1.05, 0, 2.75), (.8, -.95, 2.25), (.8, .95, 2.25), (.7, 0, 3.6))]; s.c = []
        P_ = [(-.95, 2.2), (.95, 2.3), (0, 2.7), (-.45, 3.3), (.5, 3.4), (0, 1.95), (-1.35, 2.75), (1.4, 2.8), (0, 3.95)][:n]
        for x, z in P_: e = empty((x, -.95, z), s.t); cyl(.3, .1, (0, 0, 0), M(fruit[0]), e, rot=(math.pi / 2, 0, 0)); cyl(.19, .13, (0, 0, 0), M(fruit[1]), e, rot=(math.pi / 2, 0, 0)); s.c.append(e)
    def put(s, loc, t, e=1, k=1):
        s.o.location = loc; s.o.scale = (k,) * 3; s.t.scale = (max(.02, e),) * 3; s.t.rotation_euler = (0, .04 * math.sin(t * 5), 0)
        for i, c in enumerate(s.c): c.scale = (max(.01, back(e, .3 + .06 * i, .2) if e > .3 + .06 * i else .01),) * 3; c.rotation_euler = (0, .3 * math.sin(t * 6 + i), 0)
class Bag(Thing):
    """お金の袋"""
    def __init__(s, c="E3B66B", mark="$"):
        s.base(1.0, M(c), hz=.8, r=.17, fx=.4); ball(1.08, (0, 0, 1.0), M(c), s.b, (1.05, .85, .95), 32); cone(.62, .3, .6, (0, 0, 2.05), M(c), s.b); cyl(.36, .16, (0, 0, 2.28), M("B5482F"), s.b, .04); cone(.3, .58, .36, (0, 0, 2.52), M(c), s.b)
        text(mark, .7, (0, -.95, .62), M("7A4A12"), s.b); s.f = SFace(s.b, 0, -.93, 1.28, 1.35)
class Lens:
    """虫めがね"""
    def __init__(s): s.o = empty(); torus(1.0, .13, (0, 0, 0), M("8338EC"), s.o); h = cyl(.17, 1.5, (1.2, 0, -1.2), M("4A2E20"), s.o, .05); h.rotation_euler = (0, -math.pi / 4, 0)
    def put(s, loc, k=1, rot=0): s.o.location = loc; s.o.scale = (k,) * 3; s.o.rotation_euler = (0, rot, 0)
class Card(Thing):
    """架空のカード。grade を渡すと鑑定ケースつき（show で出し入れ）"""
    def __init__(s, grade=None, c="3A6FD8", limbs=True):
        s.base(1.25, M("FFE0B5"), hz=1.3, r=.18, fx=.5); box((2.3, .14, 3.2), (0, 0, 1.75), M(c), s.b, .04); box((2.02, .18, 2.92), (0, 0, 1.75), M("FFF6DC"), s.b, .03); box((1.8, .22, 1.62), (0, 0, 2.2), M("FFB3D1"), s.b, .03)
        h = [(math.cos(math.pi * (i / 5 + .5)) * (.78 if i % 2 == 0 else .5), math.sin(math.pi * (i / 5 + .5)) * (.78 if i % 2 == 0 else .5)) for i in range(10)]; prism(h, .1, (0, -.13, 2.16), M("FFD23F"), s.b, .02)
        [box((w, .2, .12), (x, -.02, z), M("8E9BC9"), s.b, 0) for w, x, z in ((1.6, 0, 1.12), (1.6, 0, .86), (1.0, -.3, .6))]; s.f = SFace(s.b, 0, -.24, 2.18, 1.0); s.cs = []; s.grade = grade
        if grade:
            m = M("BFE9FF"); s.cs = [box(z, p, m, s.b, .05) for z, p in (((2.9, .4, .24), (0, 0, .05)), ((2.9, .4, .24), (0, 0, 4.55)), ((.24, .4, 4.7), (-1.36, 0, 2.3)), ((.24, .4, 4.7), (1.36, 0, 2.3)), ((2.9, .3, .16), (0, 0, 3.45)))]
            g = "E0263C" if grade == 10 else "3A6FD8"; s.cs += [box((2.5, .3, .9), (0, 0, 4.0), M(g), s.b, .02), text(str(grade), .95, (0, -.2, 4.0), M("FFFFFF"), s.b)]
    def case(s, on):
        for o in s.cs: o.hide_render = not on
        return s
class Vault:
    """大きな金庫。door(e) で開く（0=しまる）"""
    def __init__(s, k=1):
        s.o = empty(); b = s.b = empty((0, 0, 0), s.o); box((4.4, 2.4, 4.6), (0, .6, 2.5), M("6D7A9C"), b, .15); [box((.7, .7, .3), (q * 1.6, 0, .12), M("3A4260"), b, .04) for q in (-1, 1)]; cyl(1.75, .2, (0, -.58, 2.6), M("1E2338"), b, .02, (math.pi / 2, 0, 0))
        s.d = empty((-1.75, -.72, 2.6), b); cyl(1.72, .4, (1.75, 0, 0), M("A9B4D0"), s.d, .06, (math.pi / 2, 0, 0)); cyl(1.42, .5, (1.75, 0, 0), M("C9D2E6"), s.d, .05, (math.pi / 2, 0, 0)); s.w = empty((1.75, -.38, -.72), s.d); torus(.38, .07, (0, 0, 0), M("FFB400"), s.w)
        for a in range(3): h = cyl(.05, 1.05, (0, 0, 0), M("FFB400"), s.w); h.rotation_euler = (0, a * math.pi / 3, 0)
        s.f = SFace(s.d, 1.75, -.27, .35, 1.9)
    def put(s, loc, t, mode="", k=1, door=0, wheel=0, rot=0, sq=0): s.o.location = loc; s.o.scale = (k * (1 + sq * .4), k, k * (1 - sq)); s.o.rotation_euler = (0, rot, 0); s.d.rotation_euler = (0, 0, -2.0 * door); s.w.rotation_euler = (0, wheel, 0); s.f.set(t, mode)
class Bank:
    """顔つきの銀行"""
    def __init__(s, c="FFFFFF", roof="3A6FD8"):
        s.o = empty(); s.b = empty((0, 0, 0), s.o); box((3.0, 1.6, .3), (0, 0, .15), M("B9C2DA"), s.b, .04); box((2.6, 1.2, 2.1), (0, .1, 1.3), M(c), s.b, .05); [cyl(.17, 2.0, (x, -.62, 1.3), M("E3E8F5"), s.b, .02) for x in (-1.12, 1.12)]
        prism([(-1.65, 0), (1.65, 0), (0, 1.0)], 1.6, (0, 0, 2.4), M(roof), s.b, .05); s.f = SFace(s.b, 0, -.55, 1.5, 1.7)
    def put(s, loc, t, mode="", k=1, sq=0): s.o.location = loc; s.o.scale = (k * (1 + sq * .5), k * (1 + sq * .5), k * (1 - sq)); s.f.set(t, mode)
def wall(x, fl, w=None, y=4.2):
    floor(x, fl)
    if w: box((18, .3, 18), (x, y, 8.8), M(w), bevel=0).data.shade_flat()
