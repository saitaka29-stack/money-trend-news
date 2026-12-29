"""初代ウォークマンの穴が2つある理由（漫画風）。機械のデザインはオリジナル"""
import os, sys
H = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.join(H, "../common"), H]
from people import *
from board import board
PAGES, C = board(T, "en" if "--en" in sys.argv else "ja")
SIL, ORA, WOD = mat("D5DBE3", .015), mat("FF7A1A", .02), mat("A9683A")

# ---------- カセットプレーヤーくん ----------
def player(limbs_=True):
    r = rig(empty()); b = empty((0, 0, 0), r); bl = mat("2FA7C9", .012)
    box((1.5, .55, 2.0), (0, 0, 1.25), bl, b, .07); box((1.52, .57, .16), (0, 0, 2.14), SIL, b, .03)
    box((1.2, .06, .72), (0, -.28, 1.68), mat("FFF3DC"), b, .03); box((.94, .05, .46), (0, -.32, 1.68), mat("3A3347"), b, .02)
    reels = []
    for q in (-1, 1):
        e = empty((q * .24, -.36, 1.68), b); reels.append(e); cyl(.17, .05, (0, 0, 0), WHT, e, 0, (pi / 2, 0, 0), 24)
        for i in range(3): box((.05, .03, .28), (0, -.035, 0), BLK, e, 0).rotation_euler = (0, i * pi / 3, 0)
    jack = []
    for q in (-1, 1):
        e = empty((q * .45, 0, 2.24), b); jack.append(e); cyl(.17, .1, (0, 0, 0), SIL, e, .02, v=28); cyl(.1, .03, (0, 0, .055), BLK, e, 0, v=24)
    btn = empty((0, 0, 2.24), b); cyl(.15, .16, (0, 0, .02), ORA, btn, .03, v=28)
    f = Face(b, 0, -.3, .92, 1.0, True); pose = limbs(b, (.76, -.05, 1.1), bl, WHT, .06, .14) if limbs_ else None
    feet = [ball(.17, (q * .35, -.05, .12), mat("E8352E"), r, (1, 1.4, .7), 18) for q in (-1, 1)]; [cyl(.06, .3, (q * .35, 0, .25), SIL, b, 0, v=12) for q in (-1, 1)]
    return dict(r=r, b=b, f=f, pose=pose, feet=feet, reels=reels, jack=jack, btn=btn, h=b)
PL = player()
def spin(t, w=4):
    for e in PL["reels"]: e.rotation_euler = (0, t * w, 0)
FOU = person("33415E", "8D8F98", "side", glasses=True, collar="FFFFFF", phones=True); GAL = person("FF6F91", "6B3A2A", "bob", phones=True); BOY = person("FFB02E", "2B2130", phones=True); KID = person("3DBB78", "3B2F33", "bun", phones=True)
def ph(p, on): p["ph"].location = (0, 0, 0) if on else HIDE
def small(loc, k, rz=0, rx=0):
    PL["r"].location = loc; PL["r"].scale = (k,) * 3; PL["r"].rotation_euler = (rx, 0, rz)
def cable(col="17121C"):
    """つなぐたびに形を作り直すかわりに、短い玉を並べた線"""
    r = rig(empty()); return r, [ball(.055, (0, 0, 0), mat(col, flat=True), r, seg=8) for _ in range(46)]
CB = [cable("FFF3DC"), cable("FF7A1A")]
def wire(i, a, b, sag=.5):
    r, bs = CB[i]; r.location = (0, 0, 0)
    for j, o in enumerate(bs): u = j / (len(bs) - 1); o.location = Vector(a).lerp(Vector(b), u) + Vector((0, -.15 * sin(pi * u), -sag * sin(pi * u)))
PLUG = one(lambda r: (cyl(.13, .5, (0, 0, .55), ORA, r, .03, v=24), cyl(.05, .35, (0, 0, .15), SIL, r, 0, v=16)))
NOTE = [one(lambda r, c=c: (ball(.16, (0, 0, 0), mat(c), r, (1.25, .6, .9), 18), box((.05, .08, .62), (.17, 0, .32), mat(c), r, 0), prism([(0, 0), (.3, -.16), (.26, -.32), (0, -.17)], .08, (.18, 0, .64), mat(c), r, 0))) for c in ("FF4F7B", "FFC21A", "3DDC84", "35B8FF", "B06BFF", "FF7A1A", "FF4F7B", "35B8FF")]
def notes(t, src, spread=1.6, k=1, n=8, h=2.6):
    for i, o in enumerate(NOTE[:n]):
        u = (t * .55 + i / n) % 1; q = -1 if i % 2 else 1; o.location = (src[0] + q * (.25 + u * spread) + .15 * sin(t * 3 + i), src[1], src[2] + h * u); o.scale = (k * min(1, u * 5) * min(1, (1 - u) * 5) + .001,) * 3; o.rotation_euler = (0, .3 * sin(t * 4 + i), 0)
FLOOR = one(lambda r: box((26, 24, .3), (0, -7, -.15), mat("C98A5A"), r, 0)); GRASS = one(lambda r: (box((30, 26, .3), (0, -4, -.15), mat("8CD36B"), r, 0), box((30, 3.2, .04), (0, -.6, .02), mat("F2E2BC"), r, 0)))
def stereo(r):
    box((3.2, 1.0, 1.0), (0, 0, .5), WOD, r, .03); box((2.6, .05, .5), (0, -.52, .55), SIL, r, .02)
    for i in range(4): cyl(.13, .1, (-.95 + i * .4, -.58, .55), mat("3A3347"), r, .01, (pi / 2, 0, 0), 20)
    box((.75, .04, .28), (.85, -.56, .55), mat("FFD23F"), r, 0); box((1.7, .95, .16), (0, 0, 1.1), SIL, r, .02); cyl(.42, .06, (-.2, 0, 1.22), mat("241E2E", .01), r, 0); cyl(.13, .08, (-.2, 0, 1.23), mat("E8352E"), r, 0, v=20)
    tube([(.62, .25, 1.35), (.5, -.1, 1.35), (.12, -.2, 1.3)], .035, WHT, r, .01)
STE = one(stereo)
def speaker():
    r = rig(empty()); box((1.15, .9, 2.5), (0, 0, 1.25), WOD, r, .03); box((1.0, .05, 2.3), (0, -.46, 1.25), mat("4B4152"), r, .02); cs = []
    for z, k in ((.8, .4), (1.75, .26)): e = empty((0, -.5, z), r); cs.append(e); cyl(k, .1, (0, 0, 0), mat("8E8798"), e, .02, (pi / 2, 0, 0), 28); cyl(k * .5, .14, (0, -.02, 0), mat("E9E4DA"), e, .02, (pi / 2, 0, 0), 24)
    return r, cs
SPK = [speaker(), speaker()]
BULB = one(lambda r: (ball(.34, (0, 0, .4), mat("FFE03A", .02), r), cyl(.17, .24, (0, 0, .02), SIL, r, .02, v=20)))
def tree(r): cyl(.16, 1.3, (0, 0, .65), WOD, r, 0, v=16); [ball(k, (x, 0, z), mat("4FB65A"), r, seg=24) for x, z, k in ((0, 2.0, .75), (-.5, 1.6, .5), (.5, 1.65, .52))]
TREE = [one(tree) for _ in range(3)]
FING = one(lambda r: (cyl(.17, 1.1, (0, 0, .75), mat("FFD2A6"), r, .05, v=24), ball(.17, (0, 0, .2), mat("FFD2A6"), r, seg=20), cyl(.24, .5, (0, 0, 1.4), mat("33415E"), r, .03, v=24)))

# ---------- コマ ----------
def holes(t):
    h = C["hit"]; k = ease(t, C["two"] - .1, .5); look(mix((0, 0, 1.4), (0, 0, 1.85), k), mix((0, -7.6, 3.2), (0, -4.6, 5.7), k), jolt(t, h, .05), 40)
    small((0, 0, slam(t, h, 4) * .0 + .0), 1.18 * (1 + squash(t, h) * .3)); PL["r"].scale.z *= 1 - squash(t, h) * .6; spin(t); two = t > C["two"]
    PL["f"].set("smg" if two else "n", "smi" if two else "opn", 0, t); PL["pose"]((-.95, -.35, 1.6 if two else .6), (.95, -.35, 1.6 if two else .6))
    for i, e in enumerate(PL["jack"]): a = C["two"] + i * .16; e.scale = (1 + .9 * max(0, sin(pi * cl((t - a) / .3))) + .12 * (t > a) * abs(sin(t * 9)),) * 3
    return dict(j0=(-.53, 0, 2.75), j1=(.53, 0, 2.75))
def loop(t): return holes(0)
def why(t):
    look((0, 0, 1.75), (0, -6.4, 2.1), -.04, 40); put(BOY, (0, .2, .1), 1.3); ph(BOY, 0); BOY["f"].set("sho", "o", 1); BOY["h"].rotation_euler = (0, .2 * sin(t * 3), 0); BOY["pose"]((-.4, -.62, 1.0), (.62, -.3, .45))
def home(t):
    look((0, 0, 1.55), (0, -11.4 + .3 * (t - S[1]), 3.4), 0, 60); FLOOR.location = (0, 0, 0); STE.location = (0, 1.4, 0); STE.scale = (.82, 1, 1); b = abs(sin(t * pi / .36))
    for q, (r, cs) in zip((-1, 1), SPK):
        r.location = (q * 1.95, 1.3, 0); r.scale = (1, 1, 1 + .03 * b)
        for c in cs: c.scale = (1 + .14 * b, 1 + .5 * b, 1 + .14 * b)
    for p, x in ((BOY, -1.05), (KID, 1.05)): put(p, (x, -1.6, 0), .95, .35 if x < 0 else -.35); ph(p, 0); p["f"].set("hap", "opn"); p["b"].location.z = beat(t + x, .05, .36); p["h"].rotation_euler = (0, .1 * sin(t * 8.7), 0)
    notes(t, (0, .6, 1.8), 1.5, .9)
def carry(t):
    look((0, 0, 1.45), (0, -8.2, 2.0), .03, 60 + 270 * ease(t, C['tryon'] - .3, .35)); FLOOR.location = (0, 0, 0); p = FOU; put(p, (0, 0, 0), 1.15, -.35); ph(p, 0); walk(p, t, 1, 11); p["f"].set("smg", "smi", .5); p["pose"]((-.05, -.72, .75), (.42, -.72, .75)); small((.38, -.98, .72 + p["b"].location.z), .36, -.35); PL["f"].set("hap", "opn"); spin(t)
    for i, tr in enumerate(TREE): tr.location = (((i * 3.2 - (t - S[2]) * 2.2) + 4.5) % 9.6 - 4.8, 4, 0)
def tryon(t):
    look((0, 0, 1.75), (0, -6.6, 2.1), -.04, 90); p = FOU; put(p, (0, .2, .1), 1.28); ph(p, 1); p["f"].set("hap", "big", .5); p["h"].rotation_euler = (0, .16 * sin(t * 8.7), 0); p["b"].location.z = beat(t, .07, .36); p["pose"]((-.7, -.25, 1.4), (.7, -.25, 1.4)); notes(t, (0, .9, 1.7), 1.5, 1.0, 8, 1.8)
def alone(t):
    look((0, 0, 1.6), (0, -8.8, 2.2), .02, 90 + 290 * ease(t, C['idea'] - .3, .35)); FLOOR.location = (0, 0, 0); p = FOU; put(p, (-.95, 0, 0), 1.05, .1); ph(p, 1); p["f"].set("hap", "opn"); p["h"].rotation_euler = (0, .16 * sin(t * 8.7), 0); p["b"].location.z = beat(t, .06, .36); p["pose"]((-.6, -.3, 1.2), (.45, -.6, .7)); notes(t, (-.95, .5, 2.4), .6, .7, 4, 1.2)
    small((-.5, -.95, .45), .33); PL["f"].set("n", "smi"); spin(t)
    g = GAL; put(g, (1.0, 0, 0), 1.0, .5); ph(g, 0); g["f"].set("smg", "sad", 1); g["pose"]((-.2, -.5, .75), (.2, -.52, .7)); g["b"].location.z = 0; return dict(gal=(1.0, -.4, 2.5))
def idea(t):
    a = C["idea"]; look((0, 0, 1.9), (0, -7.2, 2.2), .04, 40); p = FOU; put(p, (0, .2, .1 + hop(t, a + .1, .4, .4)), 1.2); ph(p, 1); p["f"].set("sho", "big", 1); p["pose"]((-.62, -.35, .8), (.62, -.5, 1.65)); BULB.location = (1.12, -.4, 2.0 + .08 * sin(t * 6)); s = back(t, a + .12, .25); BULB.scale = (.95 * max(.01, s),) * 3
def plug(t):
    a = C["plug"]; k = t > a; look((0, 0, 1.35), (0, -9.0, 3.1), jolt(t, a, .05), 60 + 170 * ease(t, C['talk'] - .3, .35)); FLOOR.location = (0, 0, 0); b = beat(t, .1, .36) if k else 0; small((0, -1.3, .0), .92 * (1 + .25 * squash(t, a))); PL["b"].location.z = b * .6; spin(t, 7 if k else 3)
    PL["f"].set("hap" if k else "n", "big" if k else "o", 0, t); PL["pose"](*(((-.95, -.35, 1.75), (.95, -.35, 1.75)) if k else ((-.95, -.35, .6), (.95, -.35, .6))))
    for p, x, on in ((FOU, -1.28, 1), (GAL, 1.28, k)):
        put(p, (x, .2, 0), 1.0, -.15 if x > 0 else .15); ph(p, on); p["f"].set("hap" if k else ("n" if x < 0 else "sho"), "big" if k else ("smi" if x < 0 else "o"), .5); p["b"].location.z = beat(t + (x > 0) * .18, .12, .36) if k else 0; p["pose"](*(((-.7, -.25, 1.4), (.7, -.25, 1.4)) if k else ((-.55, -.3, .5), (.55, -.3, .5)))); p["h"].rotation_euler = (0, .14 * sin(t * 8.7) if k else 0, 0)
    zt = 2.06 + b * .55; wire(0, (-.41, -1.3, zt + .25), (-.85, -.05, 1.35), .5); e = ease(t, a - .3, .3); q = mix((1.5, -2.0, 3.3), (.41, -1.3, zt + .02), e ** 2); PLUG.location = q; PLUG.scale = (.8,) * 3; wire(1, (q[0], q[1], q[2] + .6), (.9, -.05, 1.35), .35)
    if k: notes(t - a, (0, .7, 1.7), 1.9, 1.15, 8, 2.8)
    return dict(j=(.41, -1.4, 2.3))
def talk(t):
    a = C["talk"]; look((0, 0, 1.75), (0, -7.6, 3.4), -.03, 60); u = ((t - a) * 1.25) % 1; pr = max(0, sin(pi * cl(u / .45))); small((0, -.9, .1), .74); PL["btn"].location.z = 2.24 - .09 * pr; PL["f"].set("hap", "opn"); FING.location = (0, -.9, 1.84 + .5 * (1 - pr)); FING.scale = (.62,) * 3; spin(t)
    for p, x in ((FOU, -1.25), (GAL, 1.25)): put(p, (x, .3, -.1), 1.02, .35 if x < 0 else -.35); ph(p, 1); p["f"].set("hap", "opn" if (sin(t * 12) > 0) == (x < 0) else "smi", .5); p["b"].location.z = beat(t + x, .05)
def onej(t):
    a = C["one"]; k = t > a; v = t - a; look((0, 0, 1.75), (0, -5.6, 5.0), jolt(t, a, .03), 90 + 300 * ease(t, C['out'] - .3, .35)); small((0, 0, 0), .92); spin(t); PL["f"].set("sho" if v < .5 and k else "hap", "o" if v < .5 and k else "smi", 0, t); PL["pose"]((-.95, -.35, .7), (.95, -.35, .7))
    if k: PL["jack"][1].location = (.45 + v * 1.7, -.3 * v, 2.24 + 3.4 * v - 5 * v * v) if v < 1.2 else HIDE; PL["jack"][1].rotation_euler = (v * 9, v * 5, 0); PL["jack"][0].location.x = -.45 + .45 * ease(t, a + .15, .3); PL["btn"].location.x = .45 * ease(t, a + .15, .3)
    else: PL["jack"][0].location.x = -.45; PL["jack"][1].location = (.45, 0, 2.24); PL["jack"][1].rotation_euler = (0, 0, 0); PL["btn"].location.x = 0
def out(t):
    look((0, 0, 1.35), (0, -9.4, 2.7), 0, 60); GRASS.location = (0, 0, 0); u = t - C["out"]
    for i, tr in enumerate(TREE): tr.location = ((i * 3.4 - u * 1.8 + 5) % 10.2 - 5.1, 3.2, 0)
    for i, p in enumerate((BOY, GAL, KID)): put(p, (-1.5 + i * 1.5, -.3 * (i % 2), 0), .92, .55); ph(p, 1); walk(p, t + i * .12, 1, 9); p["f"].set("hap", ("opn", "big", "smi")[i], .5); p["h"].rotation_euler = (0, .12 * sin(t * 8.7 + i), 0); p["pose"]((-.55, -.3 + .25 * sin(t * 9 + i), .6), (.55, -.3 - .25 * sin(t * 9 + i), .6))
    notes(t, (0, .8, 1.6), 2.0, .8, 8, 1.9)
def see(t):
    a = C["see"]; k = t > a; look((0, 0, 1.6), (0, -7.8, 2.1), jolt(t, a, .03), 110); p = FOU; put(p, (-.55, .2, 0), 1.25, -.2); ph(p, 1); p["f"].set("sho" if k else "n", "big" if k else "smi", 1 if k else 0, t); p["pose"]((-.62, -.35, .7), (.7, -.6, .95)); p["b"].location.z = hop(t, a, .35, .3)
    small((.95, -1.0, 1.0 + .06 * sin(t * 4)), .62, -.25, .25); spin(t); PL["f"].set("hap" if k else "n", "opn" if k else "smi"); j = PL["jack"][1]; j.scale = ((max(.01, back(t, a, .3)) if k else .01) * (1 + .2 * abs(sin(t * 8))),) * 3; return dict(j=(1.2, -1.1, 2.6))
def day(t):
    a = C["day"]; look((0, 0, 1.45), (0, -9.4, 2.5), jolt(t, a, .03), 60); GRASS.location = (0, 0, 0)
    for i, tr in enumerate(TREE): tr.location = (-3 + i * 3, 3.4, 0)
    small((0, -1.4, hop((t - a) % .72, 0, .5, .35)), .85); PL["f"].set("hap", "big"); PL["pose"]((-.95, -.35, 1.75), (.95, -.35, 1.75)); spin(t, 7)
    for i, (p, x) in enumerate(((FOU, -1.35), (GAL, 1.35))): put(p, (x, .1, 0), 1.0, .15 if x < 0 else -.15); ph(p, 1); p["f"].set("hap", "big", .5); p["b"].location.z = beat(t + i * .18, .14, .36); p["pose"]((-.7, -.25, 1.4), (.7, -.25, 1.4)); p["h"].rotation_euler = (0, .14 * sin(t * 8.7 + i), 0)
    notes(t, (0, .9, 1.7), 2.0, 1.0, 8, 2.6)
def base_pl():
    for e, x in zip(PL["jack"], (-.45, .45)): e.location = (x, 0, 2.24); e.rotation_euler = (0, 0, 0); e.scale = (1, 1, 1)
    PL["btn"].location = (0, 0, 2.24); PL["b"].location = (0, 0, 0)
def base_p(p):
    p["h"].rotation_euler = (0, 0, 0); p["b"].location.z = 0
    for q, o in zip((-1, 1), p["feet"]): o.location = (q * .2, -.05, .1)
def reset(f):
    def g(t):
        for fn in (base_pl, *(lambda p=p: base_p(p) for p in (FOU, GAL, BOY, KID))):
            try: fn()
            except ReferenceError: pass      # このコマに出ない人物は消してある
        return f(t)
    return g
run(PAGES, {k: reset(v) for k, v in dict(holes=holes, why=why, home=home, carry=carry, tryon=tryon, alone=alone, idea=idea, plug=plug, talk=talk, onej=onej, out=out, see=see, day=day, loop=loop).items()})
