"""AIの約束：笑顔のロボが割引を約束 → 誰が払う？ → カナダの空 → サイトのAIが案内 → 窓口で断られる → 会社はAIのせいに → 判断は会社の負け → 9万円 → 仕事と責任 → またロボへ"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../common"))
from comic_more import *
class Robo:
    def __init__(s, c="8FD3FF"):
        s.o = empty(); b = s.b = empty((0, 0, 0), s.o); m, w = M(c), M("F4F9FF"); box((1.15, .85, .95), (0, 0, .75), m, b, .16); cyl(.16, .2, (0, -.42, .8), M("FFD23F"), b, .02, (math.pi / 2, 0, 0)); cyl(.16, .2, (0, 0, 1.28), M("8C94A6"), b, 0)
        box((1.75, 1.15, 1.25), (0, 0, 1.95), w, b, .2); box((1.5, .1, .98), (0, -.57, 1.95), M("BFF3E6"), b, .1); s.f = Face(b, 0, -.64, 2.0, 1.55); cyl(.05, .4, (0, 0, 2.72), M("8C94A6"), b, 0); s.l = ball(.15, (0, 0, 2.98), M("FF5A5F"), b); [cyl(.22, .16, (q * .92, 0, 1.95), M("FFD23F"), b, .03, (0, math.pi / 2, 0)) for q in (-1, 1)]
        s.h = [ball(.18, (q * .8, -.1, .8), w, b) for q in (-1, 1)]; s.ft = [box((.36, .55, .22), (q * .3, -.05, .12), M("4B5488"), s.o, .06) for q in (-1, 1)]
    def put(s, loc, t, k=1, rot=0, sq=0, arm=0, sad=False, turn=0, hands=None):
        s.o.location = loc; s.o.scale = (k * (1 + sq * .5), k * (1 + sq * .5), k * (1 - sq)); s.o.rotation_euler = (0, rot, turn); s.f.set(t, sad); s.b.location.z = .05 * abs(math.sin(t * 6))
        for i, (q, h) in enumerate(zip((-1, 1), s.h)): h.location = hands[i] if hands else (q * (.8 + .35 * arm), -.15, .8 + arm * (1.35 + .12 * math.sin(t * 20 + q)))
def ticket():
    """割引券（%の形）"""
    e = empty(); box((1.7, .14, 1.0), (0, 0, 0), M("FF5A5F"), e, .06); box((1.5, .18, .8), (0, 0, 0), M("FFF3D6"), e, .03); [cyl(.13, .24, p, M("FF3B3B"), e, 0, (math.pi / 2, 0, 0)) for p in ((-.28, 0, .17), (.28, 0, -.17))]; o = box((.09, .24, .72), (0, 0, 0), M("FF3B3B"), e, 0); o.rotation_euler = (0, .6, 0); return e
def judge():
    p = Person(3); [ball(.21, (.58 * math.cos(math.pi * i / 8), 0, 1.45 + .62 * math.sin(math.pi * i / 8)), M("FFFFFF"), p.b, seg=14) for i in range(9)]; return p
RB, RB2, RB3 = Robo(), Robo(), Robo(); CS, CS2 = Person(5), Person(5); ST, ST2 = Person(1, "3A86FF"), Person(1, "3A86FF"); JD = judge(); TK, TK2 = ticket(), ticket(); PL, PF = plane("FF5A5F"); CLD = [cloud() for _ in range(6)]; BL = [bill(k=.75) for _ in range(12)]
XS = [200 * i for i in range(10)]
for x, c in zip(XS, ("FFF0C9", "FFE3EC", "", "E4F0FF", "E4F0FF", "D9DEF2", "F3E2CF", "FFF0C9", "FFF0C9", "FFE7C2")):
    if c: floor(x, c)
def desk(x, y=-.2, w=4.6): box((w, 1.1, 1.15), (x, y, .58), M("3A86FF"), None, .1); box((w + .3, 1.3, .16), (x, y, 1.22), M("FFFFFF"), None, .05)
PC_ = empty((600.75, .7, .35)); box((4.0, .3, 4.5), (0, 0, 2.5), M("2A2438"), PC_, .18); box((3.65, .36, 4.05), (0, 0, 2.5), M("DFF6FF"), PC_, .08); box((3.65, .4, .45), (0, 0, 4.3), M("3A86FF"), PC_, .05); [cyl(.09, .44, (-1.55 + .3 * i, 0, 4.3), M(c), PC_, 0, (math.pi / 2, 0, 0)) for i, c in enumerate(("FF5A5F", "FFD23F", "5CC86A"))]
desk(801.2, .3, 3.4); box((3.8, 1.2, 2.0), (1200, 1.6, 1.0), M("9C5A2E"), bevel=.1); box((4.1, 1.4, .2), (1200, 1.6, 2.05), M("7A4226"), bevel=.06); GV = empty(); cyl(.07, 1.0, (0, 0, -.4), M("7A4226"), GV); cyl(.26, .75, (0, 0, .1), M("7A4226"), GV, .04, rot=(0, math.pi / 2, 0))
SP = empty((1000.9, -.2, 0)); cyl(1.7, .1, (0, 0, .03), M("FFF6B0"), SP, 0)
WK = [box((1.25, 1.0, .85), HIDE, M(c), bevel=.08) for c in ("F2B66D", "E8A050", "F2B66D")]; [box((.24, 1.04, .88), (0, 0, 0), M("FFF3D6"), o, 0) for o in WK]
WT = empty(); prism([(-1.25, 0), (1.25, 0), (.85, 1.5), (-.85, 1.5)], 1.2, (0, 0, 0), M("4A4458"), WT, .08); bpy.ops.mesh.primitive_torus_add(major_radius=.34, minor_radius=.1, location=(0, 0, 1.75), rotation=(math.pi / 2, 0, 0)); fin(bpy.context.object, M("4A4458"), WT); text("責任" if JA else "BLAME", .95 if JA else .72, (0, -.64, .72), M("FFFFFF"), WT)
SW = [ball(.14, HIDE, M("7CD0FF"), None, (1, 1, 1.5), 14) for _ in range(6)]
def leaf(c="FF3B3B"): return prism([(0, 1), (.2, .62), (.42, .74), (.36, .28), (.62, .5), (.7, .3), (.98, .34), (.86, .08), (1, -.02), (.48, -.42), (.54, -.6), (.07, -.52), (.07, -1), (-.07, -1), (-.07, -.52), (-.54, -.6), (-.48, -.42), (-1, -.02), (-.86, .08), (-.98, .34), (-.7, .3), (-.62, .5), (-.36, .28), (-.42, .74), (-.2, .62)], .16, (0, 0, 0), M(c), None, .02)
LF = [leaf() for _ in range(5)]

WHO = tm(0, 2.0, .52); WHO2 = tm(0, 3.0, .72); REAL = tm(1, 1.0, .35); LATER = tm(2, 1.0, 1.0); DENY = tm(3, 1.35, 2.1); BLAME = tm(4, 1.0, 1.0); LOSE = tm(5, 1.0, .1); PAY = tm(5, 2.0, .45); H6 = tm(6, 1.0, .5); DROP = END - .3
events(who=WHO, who2=WHO2, real=REAL, later=LATER, deny=DENY, blame=BLAME, lose=LOSE, pay=PAY, h6=H6, drop=DROP)
def first(t):
    RB.put((0, 0, 0), t, 1.5, .06 * math.sin(t * 7), bounce(t, .15, .15) if t < 5 else 0, hands=[(-1.15, -.15, 2.0 + .15 * math.sin(t * 16)), (1.05, -.5, 1.45)]); TK.location = (1.5, -1.5, 2.6 + .08 * math.sin(t * 9)); TK.rotation_euler = (0, -.12 + .06 * math.sin(t * 8), 0); TK.scale = (1.15,) * 3
    return [shot(0, 13.0 - .7 * (ease(t, 0, 1.6) if t < 5 else 0), 2.5, 3.3, bg=("burst", "A5F0E0", "5AD6C0"), rb=(0, 0, 4.6))]
def sweat(x, y, z, t):
    for i, o in enumerate(SW): v = (t * 1.5 + i / 6) % 1; s = (-1) ** i; o.location = (x + s * (1.3 + .7 * v), y, z + .9 * math.sin(math.pi * v) + .25 * (i % 3) - .4 * v)
def update(t):
    for o in [p.o for p in (RB, RB2, RB3, CS, CS2, ST, ST2, JD)] + [TK, TK2, PL, GV, WT] + CLD + BL + WK + SW + LF: o.location = HIDE
    if t < WHO or t >= DROP: return first(t)
    if t < CUT[1]:
        g = t > WHO2; h = lambda s: [(-.95, -.35, 1.3), (.6, -.1, .8)] if s < 0 else [(-.6, -.1, .8), (.95, -.35, 1.3)]
        CS.put((198.3, -1.2, 0), t, 5, k=1.1, hands=h(1)); ST.put((201.7, -1.2, 0), t, 1, k=1.1, hands=h(-1)); RB.put((200, .6, 0), t, 1.0, .05 * math.sin(t * 30), sad=True, hands=[(-.75, -.45, 1.35), (.75, -.45, 1.35)]); sweat(200, .2, 2.9, t)
        return [shot(200, 13.4 - .9 * ease(t, WHO2, .25), 2.2, 3.4, bg=("burst",) if g else ("dots", "FFD0DE", "FF9BBE"), rb=(200, .5, 3.2))]
    if t < CUT[2]:
        PL.location = (400, 0, .2 + .15 * math.sin(t * 6)); PL.rotation_euler = (0, .08 * math.sin(t * 4), -.35); PF.set(t)
        for i, c in enumerate(CLD): c.location = (400 + 7 - (t * 5 + i * 2.7) % 14, 4 + i % 2, (-3.6, 3.2, -1.8, 4.6, 1.6, -5)[i]); c.scale = (.8 + .1 * i,) * 3
        for i, o in enumerate(LF): v = (t * .45 + i / 5) % 1; o.location = (400 + (-2.4, 2.3, -1.2, 1.4, 2.7)[i] + .4 * math.sin(t * 3 + i), -1.6, 5 - 9.5 * v); o.rotation_euler = (0, t * 2 + i, .5 * math.sin(t * 3 + i)); o.scale = (.42,) * 3
        return [shot(400, 12.8 - .5 * ease(t, REAL, .3), 0, 1.2, bg=("speed",), pl=(400, 0, 2))]
    if t < CUT[3]:
        g = t > LATER; RB.put((600.75, .1, .75), t, 1.05, .05 * math.sin(t * 8), arm=1 if g else 0); CS.put((598.45, -2.0, .3 * abs(math.sin(t * 8)) if g else 0), t, 5, k=.95, arm=1 if g else 0)
        if g: TK.location = (601.75, -1.6, 1.3 + .1 * math.sin(t * 9)); TK.scale = (.95 * back(t, LATER, .25),) * 3; TK.rotation_euler = (0, .1, 0)
        return [shot(600, 13.6 - .5 * ease(t, LATER, .3), 2.6, 3.5, bg=("dots", "BFE9FF", "7CC6F7"), rb=(600.75, 0, 3.9), cs=(598.45, -2, 2.7))]
    if t < CUT[4]:
        g = t > DENY; ST.put((801.3, 1.3, .35), t, 1, k=1.25, hands=[(-.3, -.72, 1.35), (.3, -.72, 1.35)] if g else None); CS.put((798.35, -1.4, 0), t, 5, k=1.25, sad=g, rot=-.12 * ease(t, DENY, .2), hands=None if g else [(-.6, -.1, .8), (.8, -.3, 1.4)]); q = ease(t, DENY, .5)
        TK.location = (799.9 + .5 * q, -2.1, 2.1 - 1.9 * q); TK.scale = (.8,) * 3; TK.rotation_euler = (-1.2 * q, 1.4 * q, 0)
        return [shot(800, 13.0 - .5 * ease(t, DENY, .2), 2.1 + shake(t, DENY, .1), 3.4, bg=("gloom",) if g else ("dots", "FFE3A6", "FFC861"), st=(801.3, 1, 3.3), cs=(798.35, -1.4, 3.0))]
    if t < CUT[5]:
        g = t > BLAME; ST.put((998.35, -.6, 0), t, 1, k=1.3, hands=[(-.6, -.1, .75), (1.0, -.4, 1.35)] if g else [(-.62, -.3, .8), (.62, -.3, .8)]); RB.put((1001.1, -.2, .05), t, 1.15, .05 * math.sin(t * 36) if g else 0, sad=True, hands=[(-.8, -.45, 1.4), (.8, -.45, 1.4)] if g else None)
        if g: sweat(1001.1, -.6, 3.3, t)
        return [shot(1000, 13.0 - .6 * ease(t, BLAME, .25), 2.2, 3.4, bg=("burst", "C9B8FF", "A48BF0") if g else ("dots", "D6DEFF", "A9B9F5"), st=(998.35, -.6, 3.2), rb=(1001.1, -.2, 3.6))]
    if t < CUT[6]:
        e = ease(t, PAY - .05, .22); u, d = split(e, 960); b = abs(math.sin((t - LOSE) * 9)) if LOSE < t < LOSE + .7 else (1 if t < LOSE else 0)
        JD.put((1200, 1.7, 1.55), t, 3, k=1.25, hands=[(-.56, -.4, .75), (.85, -.6, .95)]); GV.location = (1201.15, .6, 2.75 + .6 * b); GV.rotation_euler = (0, .9 - 1.1 * b, 0); ST.put((1198.1, -1.2, 0), t, 1, k=1.0, sad=t > LOSE, hands=[(-.5, -.35, 1.7), (.5, -.35, 1.7)] if t > LOSE else None); CS.put((1201.9, -1.2, 0), t, 5, k=1.0, arm=1 if t > LOSE else 0)
        r = [shot(1200, 13.4, 2.5 + .45 * e + shake(t, LOSE, .16), 4.0, u, ("burst", "FFD0A8", "FFAE6B") if t > LOSE else ("dots", "FFE3C8", "FFC48A"), jd=(1200, 1.7, 4.7), st=(1198.1, -1.2, 2.6))]
        if e > .02:
            ST2.put((1398.0, 0, 0), t, 1, k=1.15, sad=True, hands=[(-.6, -.2, .8), (.9, -.4, 1.1)]); CS2.put((1402.0, 0, .2 * abs(math.sin(t * 8))), t, 5, k=1.15, arm=1)
            for i, o in enumerate(BL[:9]): v = (t * .8 + i / 9) % 1; o.location = (1398.8 + 2.5 * v, -.9 - .2 * (i % 2), 1.0 + 1.5 * math.sin(math.pi * v) + .18 * (i % 3)); o.rotation_euler = (0, .4 * math.sin(t * 6 + i), .3 * math.sin(t * 5 + i))
            r.append(shot(1400, 13.0, 1.0, 3.0, d, ("burst",), st=(1398, 0, 2.8), cs=(1402, 0, 2.8)))
        return r
    e = ease(t, H6 - .05, .22); u, d = split(e, 960)
    RB2.put((1600, 0, .15 * abs(math.sin(t * 9))), t, 1.1, .05 * math.sin(t * 9), hands=[(-.75, -.5, 1.2), (.75, -.5, 1.2)])
    for i, o in enumerate(WK): o.location = (1600 + (-2.15, 2.15, 2.15)[i], -.2, (.45, .45, 1.32)[i] + .15 * abs(math.sin(t * 9 + i)))
    r = [shot(1600, 12.6, 1.9 + .3 * e, 3.2, u, ("burst", "A5F0E0", "5AD6C0"), rb=(1600, 0, 3.6))]
    if e > .02:
        z = 5 * (1 - ease(t, H6 + .05, .25)); ST2.put((1798.5, 0, 0), t, 1, k=.95, sad=False, hands=[(-.6, -.2, .8), (.95, -.35, .95)], rot=.04 * math.sin(t * 25)); WT.location = (1801.2, -.3, .05 + z); WT.scale = (.92,) * 3
        r.append(shot(1800, 12.6, .82 + shake(t, H6 + .3, .12), 3.0, d, ("burst",), wt=(1801.2, -.3, 2.4), st=(1798.4, 0, 2.8)))
    return r
run(update)
