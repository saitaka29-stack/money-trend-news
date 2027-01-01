"""漫画ショートの部品その8（60〜62で使用）：丸いチーズ、金庫、水槽と魚、管理の機械、泥棒、地球、書類、月、宇宙飛行士、会員カード、風船、硬貨キャラ、鎖"""
from comic_world import *
def inst(me): o = bpy.data.objects.new("i", me); sc.collection.objects.link(o); o.location = HIDE; return o
def at3(o, loc, k=1, rot=0, turn=0, tilt=0): o.location = loc; o.scale = (max(.001, k),) * 3; o.rotation_euler = (tilt, rot, turn); return o
class Cheese(Thing):
    """車輪のような丸いチーズ。old=True で貫禄つき（ひげと眉）"""
    def __init__(s, old=False, face="FFE08A", rind="E3A93F"):
        if old: face, rind = "F0B24A", "A8652A"
        r = M(rind); s.base(1.1, r, hz=.95, r=.18, fx=.42); b = s.b; cyl(1.1, 1.0, (0, 0, 1.25), r, b, .14, (math.pi / 2, 0, 0), 56); cyl(.95, 1.06, (0, 0, 1.25), M(face), b, .05, (math.pi / 2, 0, 0), 56)
        [ball(h, (x, -.52, z), M(rind), b, (1, .25, .8), 14) for h, x, z in ((.1, -.6, 1.75), (.08, .55, 1.9), (.09, .62, .75), (.07, -.2, .5))]; s.f = SFace(b, 0, -.56, 1.35, 1.65)
        if old:
            w = M("FFFFFF"); [fin_rot(ball(.2, (q * .2, -.66, 1.05), w, b, (1.35, .5, .55), 18), q * .4) for q in (-1, 1)]; [fin_rot(box((.34, .1, .1), (q * .36, -.62, 1.68), w, b, .03), q * -.25) for q in (-1, 1)]
def fin_rot(o, a): o.rotation_euler = (0, a, 0); return o
def mini_cheese(face="FFE08A", rind="E3A93F"):
    return joined([cyl(.5, .45, (0, 0, .5), M(rind), None, .05, (math.pi / 2, 0, 0), 32), cyl(.43, .49, (0, 0, .5), M(face), None, .02, (math.pi / 2, 0, 0), 32)] + [ball(.062, (q * .15, -.25, .56), EYE, seg=8) for q in (-1, 1)] + [line([(.09 * math.cos(math.pi * i / 6), -.26, .44 - .06 * math.sin(math.pi * i / 6)) for i in range(7)], .02, EYE)])
class Vault:
    """丸い扉の金庫。a=0 閉, 1 全開（左にひらく）。中は暗い円"""
    def __init__(s, x, z=3.0, wall="8FA9C9"):
        s.x, s.z = x, z; fl = (math.pi / 2, 0, 0); box((16, .5, 15), (x, 2.2, 5), M(wall), bevel=0); cyl(2.5, .1, (x, 1.9, z), M("2A2240"), None, 0, fl, 64); torus(2.62, .26, (x, 1.75, z), M("DDE4F0")); st = M("B9C6DA"); dk = M("6F7F9C")
        for i in range(12): q = i * math.pi / 6; ball(.13, (x + 2.62 * math.cos(q), 1.45, z + 2.62 * math.sin(q)), dk, seg=12)
        s.d = empty((x - 2.5, 1.35, z)); cyl(2.42, .5, (2.5, 0, 0), st, s.d, .1, fl, 64); cyl(2.0, .56, (2.5, 0, 0), M("D3DCEA"), s.d, .05, fl, 64); s.w = empty((2.5, -.5, -.72), s.d); torus(.62, .1, (0, 0, 0), M("FFC93C"), s.w)
        for i in range(3): box((1.5, .14, .14), (0, 0, 0), M("FFC93C"), s.w, .04).rotation_euler = (0, i * math.pi / 3, 0)
        ball(.2, (0, -.05, 0), M("E0483C"), s.w); s.f = SFace(s.d, 2.5, -.31, .75, 2.6)
    def put(s, t, a=0, mode="", spin=0): s.d.rotation_euler = (0, 0, -2.0 * a); s.w.rotation_euler = (0, spin, 0); s.f.set(t, mode)
class Fish:
    def __init__(s, c="FF8A3D", belly="FFE0B8"):
        s.o = empty(); m = M(c); ball(.8, (0, 0, 0), m, s.o, (1.15, .7, .95), 32); ball(.62, (0, -.14, -.16), M(belly), s.o, (1.1, .72, .8), 24); [ball(.34, (q * .95, .1, -.05), m, s.o, (1, .3, .6), 16) for q in (-1, 1)]; prism([(-.3, 0), (.3, 0), (0, .5)], .16, (0, 0, .68), M("FFFFFF"), s.o, .03); s.f = SFace(s.o, 0, -.58, .12, 1.45)
    def put(s, loc, t, mode="", k=1, rot=0, turn=0): s.o.location = (loc[0] + .08 * math.sin(t * 3), loc[1], loc[2] + .08 * math.sin(t * 5)); s.o.scale = (k,) * 3; s.o.rotation_euler = (0, rot, turn); s.f.set(t, mode)
class Gauge:
    """水そうの管理の機械"""
    def __init__(s, c="FFFFFF"):
        s.o = empty(); b = s.o; box((1.25, .6, 1.5), (0, 0, 0), M(c), b, .14); box((.9, .1, .34), (0, -.3, .47), M("2A2240"), b, .03); [ball(.06, (x, -.37, .47), M(k), b, seg=8) for x, k in ((-.25, "7CFF9B"), (0, "FFD23F"), (.25, "FF5A5F"))]; cyl(.05, .7, (.4, 0, 1.0), M("6B7890"), b, 0); s.l = ball(.13, (.4, 0, 1.4), M("FF3B3B"), b, seg=14); cyl(.07, 1.2, (-.3, 0, -1.2), M("6B7890"), b, 0); s.f = SFace(b, 0, -.33, -.08, 1.3)
    def put(s, loc, t, mode="", k=1, rot=0): s.o.location = loc; s.o.scale = (k,) * 3; s.o.rotation_euler = (0, rot, 0); s.f.set(t, mode); s.l.scale = (1 + .4 * math.sin(t * 16),) * 3
class Tank:
    def __init__(s, w=4.4, h=2.9):
        s.o = empty(); k = M("2A2240"); o = s.o; box((w + .3, 1.7, .8), (0, 0, .4), M("7A4A9E"), o, .08); box((w, .1, h), (0, .7, .8 + h / 2), M("7FD8F7"), o, 0); box((w, 1.4, .25), (0, 0, .92), M("FFE3A6"), o, .03); [box((.14, .14, h), (q * w / 2, y, .8 + h / 2), k, o, 0) for q in (-1, 1) for y in (-.72, .72)]; [box((w + .15, .14, .16), (0, y, .8 + h), k, o, .02) for y in (-.72, .72)]
        for x, c, n in ((-w * .38, "2FA866", 6), (w * .36, "35C07A", 5)): line([(x + .13 * math.sin(i * 1.2), .3, 1 + i * .3) for i in range(n)], .11, M(c), o)
        s.b = [ball(.09, HIDE, M("FFFFFF"), o, seg=10) for _ in range(5)]; s.w, s.h = w, h
    def put(s, loc, t, k=1, rot=0):
        s.o.location = loc; s.o.scale = (k,) * 3; s.o.rotation_euler = (0, rot, 0)
        for i, b in enumerate(s.b): u = (t * .7 + i * .21) % 1; b.location = ((i - 2) * s.w * .17, .2, 1.1 + u * (s.h - .5))
class Thief(Thing):
    """黒い影の犯人"""
    def __init__(s):
        m = M("2A2240"); s.base(.85, m, hz=.85, r=.18, fx=.36); b = s.b; ball(.95, (0, 0, 1.15), m, b, (.95, .8, 1.15), 32); box((1.55, .2, .5), (0, -.68, 1.45), M("6A4FB0"), b, .15); [ball(.17, (q * .9, 0, 1.55), M("6A4FB0"), b, seg=12) for q in (1,)]
        s.f = SFace(b, 0, -.86, 1.42, 1.5, M("FFFFFF"))
class Globe:
    def __init__(s, r=1.6):
        s.o = empty(); ball(r, (0, 0, 0), M("4AA8FF"), s.o, seg=48); s.g = empty((0, 0, 0), s.o); [ball(r * q, (r * x, r * y, r * z), M("4FC46A"), s.g, (1.2, .5, .8), 24) for q, x, y, z in ((.42, -.55, -.62, .45), (.35, .62, -.55, -.35), (.3, .5, -.55, .6), (.3, -.5, -.6, -.55))]; s.f = SFace(s.o, 0, -r * 1.02, .05, 1.9)
    def put(s, loc, t, mode="", k=1, rot=0): s.o.location = loc; s.o.scale = (k,) * 3; s.o.rotation_euler = (0, rot, 0); s.f.set(t, mode)
def folder(c="FFD23F"): e = empty(); box((1.1, .16, .78), (0, 0, 0), M(c), e, .05); box((.45, .16, .2), (-.3, 0, .45), M(c), e, .05); box((.9, .18, .5), (0, -.03, .03), M("FFFFFF"), e, .02); [box((.6, .2, .06), (0, -.03, .13 - .16 * i), M("8E99AB"), e, 0) for i in range(2)]; return e
class Moon:
    def __init__(s, r=2.3):
        s.o = empty(); ball(r, (0, 0, 0), M("FFE58A"), s.o, seg=56); s.r = r
        for a, b, q in ((-.62, .5, .2), (.6, .55, .15), (.68, -.4, .2), (-.6, -.5, .13), (.05, .75, .12)): ball(r * q, (r * a, -r * math.sqrt(max(.05, 1 - a * a - b * b)), r * b), M("F2C250"), s.o, (1, .25, .9), 20)
        s.f = SFace(s.o, 0, -r * 1.0, 0, 3.0); s.d = [drop(1.8) for _ in range(2)]
        for d in s.d: d.parent = s.o
    def put(s, loc, t, mode="", k=1, cry=False, rot=0):
        s.o.location = loc; s.o.scale = (k,) * 3; s.o.rotation_euler = (0, rot, 0); s.f.set(t, mode)
        for i, d in enumerate(s.d): u = (t * .9 + i * .5) % 1; d.location = ((-1, 1)[i] * .8, -s.r * 1.1, -.2 - 1.5 * u) if cry else HIDE
class Astro(Thing):
    def __init__(s):
        m = M("FFFFFF"); s.base(.62, m, hz=.8, r=.19, fx=.3); b = s.b; ball(.6, (0, 0, .75), m, b, (1, .8, 1.05), 28); ball(.72, (0, 0, 1.65), m, b, seg=32); ball(.56, (0, -.28, 1.65), M("2F3A78"), b, (1, .9, .85), 28); box((.5, .1, .3), (0, -.5, .8), M("FF5A5F"), b, .04); s.f = SFace(b, 0, -.8, 1.68, 1.15, M("FFFFFF"))
class Balloon:
    def __init__(s, c="FF5A7A", label="話題"):
        s.o = empty(); m = M(c); ball(1.6, (0, 0, 0), m, s.o, (1, .9, 1.1), 48); cone(.25, .02, .35, (0, 0, -1.85), m, s.o, 16, 0); line([(.1 * math.sin(i), 0, -2 - i * .25) for i in range(8)], .035, M("2A2240"), s.o); text(label, .95, (0, -1.5, .62), M("FFFFFF"), s.o); s.f = SFace(s.o, 0, -1.5, -.3, 2.3)
    def put(s, loc, t, mode="", k=1, rot=0): s.o.location = loc; s.o.scale = (max(.001, k),) * 3; s.o.rotation_euler = (0, rot, 0); s.f.set(t, mode)
class Coiny(Thing):
    """硬貨キャラ（架空）"""
    def __init__(s): m = M("FFC93C"); s.base(.9, m, hz=.85, r=.16, fx=.34); cyl(.9, .36, (0, 0, 1.05), m, s.b, .08, (math.pi / 2, 0, 0), 48); cyl(.72, .42, (0, 0, 1.05), M("FFE38A"), s.b, .03, (math.pi / 2, 0, 0), 48); s.f = SFace(s.b, 0, -.24, 1.08, 1.4)
def scenery(x, c, y=5, h=13): box((16, .3, h), (x, y, h / 2 - 1), M(c), bevel=0)
def worker(i): p = Shock(i); hat(p); return p
