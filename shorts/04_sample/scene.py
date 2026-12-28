"""食品サンプル（漫画風）。コマごとのポーズとカメラ"""
import os, sys
H = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.join(H, "../common"), H]
from manga import *
from board import board
PAGES, C = board(T, "en" if "--en" in sys.argv else "ja")
sin, cos, pi = math.sin, math.cos, math.pi
RED, CRM, NOOD, GOLD = mat("E8352E", .012), mat("FFF3DC"), mat("FFD75E"), mat("FFC21A", .02)

# ---------- 料理 ----------
def bowl():
    r = rig(empty()); o = empty((0, 0, .12), r)
    lathe([(0, -.12), (.46, -.12), (.44, .0)] + [(.44 + .6 * sin(a * pi / 24) ** .9, .02 + .82 * (1 - cos(a * pi / 24))) for a in range(1, 13)] + [(.97, .84), (.88, .62), (0, .6)], RED, o)
    lathe([(1.034, .7), (1.05, .8), (1.054, .8), (1.04, .7)], GOLD, o, ink=0)
    cyl(.95, .04, (0, 0, .7), mat("E39A45", .006), o, 0)
    for j in range(5):
        for q in (-1, 1): tube([(-.62 + i * .062, -.36 + j * .13 + .05 * sin(i * .9 + j * 2) + (q > 0) * .04, .73 + .06 * sin(pi * i / 20) + .035 * sin(i * 1.3 + j + q)) for i in range(21)], .038, NOOD, o, .012, 2)
    tp = empty((0, 0, 0), o)
    for x, y, a in ((-.42, .2, .2), (-.2, .36, .0)):       # チャーシュー
        e = empty((x, y, .84), tp); e.rotation_euler = (.3, .1, a); cyl(.29, .08, (0, 0, 0), mat("C9744A"), e, .02); cyl(.24, .085, (0, 0, .005), mat("F0B08A"), e, .01)
        tube([(cos(i * .55) * .012 * i, sin(i * .55) * .012 * i, .055) for i in range(15)], .014, mat("C9744A", flat=True), e)
    for x, y in ((.38, -.12), (.16, -.36)):                # 味玉
        e = empty((x, y, .8), tp); e.rotation_euler = (.35, 0, .3); ball(.21, (0, 0, 0), WHT, e, (1, 1.25, .55)); ball(.125, (0, -.02, .075), mat("FF9A1F", .02), e, (1, 1, .55))
    e = empty((-.36, -.32, .84), tp); e.rotation_euler = (.35, 0, 0)   # なると
    lathe([(0, -.03), (.2, -.03), (.2, .035), (0, .035)], WHT, e); tube([(cos(i * .5) * .0085 * i, sin(i * .5) * .0085 * i, .045) for i in range(18)], .017, mat("FF5C93", flat=True), e)
    for i in range(3): e = box((.34, .05, .5), (.5 + i * .13, .42 - i * .1, .94), mat("1E3B2C"), tp, .01); e.rotation_euler = (-.18, .1, -.35)
    for i in range(12): a = i * 2.4; lathe([(.03, 0), (.05, 0), (.05, .04), (.03, .04), (.03, 0)], mat("63C132", flat=True), tp, (.13 * cos(a) + .06, .12 * sin(a) + .04, .84 + .03 * (i % 3)), 12, .008)
    f = Face(o, 0, -1.05, .52, .92); r["top"] = 0
    return r, o, f
RA, RAO, RF = bowl()
def plate(r, k=1): return lathe([(0, 0), (.5 * k, 0), (.8 * k, .1), (.8 * k, .14), (0, .08)], WHT, r)
def omu():
    r = rig(empty()); plate(r); ball(.6, (0, 0, .33), mat("FFC928", .012), r, (1, .72, .62), 32)
    tube([(-.4 + i * .05, -.12 + .1 * sin(i * 1.3), .7 - .5 * (abs(-.4 + i * .05)) ** 2) for i in range(17)], .04, mat("E8352E"), r, .01); return r, Face(r, 0, -.46, .36, .7)
def cream():
    r = rig(empty()); g = mat("35D07F", .02); lathe([(0, 0), (.3, 0), (.3, .05), (.08, .1), (.08, .25), (.3, .42), (.4, 1.15), (0, 1.15)], g, r); ball(.33, (0, 0, 1.25), CRM, r); ball(.1, (.12, -.1, 1.6), RED, r)
    tube([(.15, .1, 1.1), (.32, .15, 1.9)], .04, WHT, r, .012); return r, Face(r, 0, -.4, .85, .62)
def sushi():
    r = rig(empty()); box((1.5, .8, .1), (0, 0, .05), mat("B9763B"), r, .02)
    for q in (-1, 1): ball(.3, (q * .36, 0, .28), WHT, r, (1, 1.05, .7)); e = box((.62, .74, .16), (q * .36, 0, .5), mat("FF7F50" if q < 0 else "E0314F", .01), r, .07)
    return r, Face(r, 0, -.36, .3, .6)
def ebi():
    r = rig(empty()); plate(r)
    for i in range(2):
        e = empty((-.18 + i * .4, 0, .15), r); e.rotation_euler = (.12, .28 - i * .5, 0)
        for j in range(5): ball(.17 - j * .008, (0, 0, .1 + j * .16), mat("F2A93B"), e, seg=14)
        for q in (-1, 1): prism([(0, 0), (.16 * q, .3), (.02 * q, .26)] if q > 0 else [(0, 0), (.02 * q, .26), (.16 * q, .3)], .06, (0, 0, .82), mat("F0482E"), e, 0)
    ball(.3, (0, .28, .3), mat("7ED348"), r); return r, Face(r, 0, -.24, .38, .62)
SAMP = [omu(), cream(), sushi(), ebi()]

# ---------- 人 ----------
def person(shirt, hair, hat=None, pack=None, skin="FFD2A6"):
    r = rig(empty()); b = empty((0, 0, 0), r); sk, sh, hm = mat(skin), mat(shirt), mat(hair)
    ball(.46, (0, 0, .62), sh, b, (1, .82, 1.12), 28); h = empty((0, 0, 1.45), b); ball(.56, (0, 0, .02), sk, h, (1, .95, .95), 56)
    ball(.6, (0, .11, .1), hm, h, (1.02, .95, 1), 56)
    for i in range(7):                                     # 前髪のギザギザ
        a = -1.15 + i * .383; e = prism([(-.17, 0), (.17, 0), (.05, -.33 - .07 * (i % 2))], .12, (.55 * sin(a), -.5 * cos(a) + .02, .47 - .03 * abs(i - 3)), hm, h, 0); e.rotation_euler = (-.42, 0, a)
    if hat: ball(.6, (0, .1, .4), mat(hat), h, (1.06, 1, .72), 32); lathe([(0, 0), (.44, 0), (.44, .06), (0, .06)], mat(hat), h, (0, -.5, .47))
    else: [setattr(prism([(-.13, 0), (.13, 0), (q * .16, .34)], .14, (q * .14, .05, .62), hm, h, 0), "rotation_euler", (0, q * .5, 0)) for q in (-1, 0, 1)]
    if pack: box((.7, .42, .85), (0, .5, .72), mat(pack), b, .14)
    f = Face(h, 0, -.545, -.04, 1.02, True)
    arms = [tube([(0, 0, 0), (0, 0, -1)], .095, sh, b, .02) for _ in (0, 1)]; hands = [ball(.15, (0, 0, 0), sk, b) for _ in (0, 1)]
    feet = [ball(.17, (q * .2, -.05, .1), mat("22304F"), r, (1, 1.4, .7)) for q in (-1, 1)]
    def pose(L, R):
        for q, a, hd, p in zip((-1, 1), arms, hands, (L, R)):
            s = Vector((q * .36, -.05, .9)); v = Vector(p) - s; a.location = s; a.rotation_euler = v.to_track_quat("-Z", "Y").to_euler(); a.scale = (1, 1, v.length); hd.location = p
    pose((-.55, -.1, .4), (.55, -.1, .4))
    return dict(r=r, b=b, h=h, f=f, pose=pose, feet=feet)
BOY, TOU = person("2F7BFF", "2B2130"), person("FF8A1F", "D9A441", "1FBF8F", "8E4DFF", "FFDFC2")
def walk(p, t, v=1):
    p["b"].location.z = abs(sin(t * 10)) * .1 * v
    for i, f in enumerate(p["feet"]): f.location.z = .1 + .16 * max(0, sin(t * 10 + i * pi)) * v

# ---------- 小道具 ----------
def one(fn): r = rig(empty()); fn(r); return r
WD, WD2 = mat("C98A4B"), mat("9A5B2C")
TABLE = one(lambda r: (box((12, 3.4, .3), (0, .4, -.15), WD, r, .04), box((11.6, .3, 7), (0, -.95, -3.7), WD2, r, 0), [box((.05, .34, 7), (x * 1.15, -.95, -3.8), WD, r, 0) for x in range(-4, 5)]))
CHOP = one(lambda r: [tube([(q * .05, 0, 0), (q * .13, 0, 1.7)], .035, mat("D7263D"), r, .015) for q in (-1, 1)])
TOOTH = one(lambda r: flat([(-.14, .1), (-.09, .17), (0, .12), (.09, .17), (.14, .1), (.1, -.17), (.04, -.02), (-.04, -.02), (-.1, -.17)], 0, 0, 0, WHT, r, .025, .1))
NOREN_Z = 3.05
def shop(r):
    box((7.6, .3, 6.4), (0, .9, 3.0), mat("F6DDB0"), r, 0); box((20, 3.2, .3), (0, -.2, -.16), mat("C3D0DA"), r, 0); box((30, 14, .3), (0, -8.5, -.4), mat("8193A6"), r, 0)
    for x in (-3.6, -.35, 3.6): box((.24, .4, 5.6), (x, .75, 2.6), WD2, r, .03)
    box((7.9, 1.5, .3), (0, .3, 5.0), mat("2C4A78"), r, .04)
    for i in range(16): cyl(.13, 1.6, (-3.75 + i * .5, .28, 5.2), mat("3A5E96"), r, 0, (1.35, 0, 0), 14)
    box((3.1, .12, 3.5), (-1.95, .72, 2.1), mat("BFE9FF", flat=True), r, 0)
    for z in (.42, 1.78, 3.1): box((3.1, .95, .12), (-1.95, .28, z), WD, r, .02)
    box((1.9, .1, 3.6), (1.62, .7, 1.8), mat("5A3420"), r, .02)
    for i in (-1, 0, 1): box((.05, .14, 3.5), (1.62 + i * .5, .66, 1.8), WD, r, 0)
    for i in range(4): box((.6, .06, .95), (.75 + i * .62, .42, 3.35), mat("E8352E"), r, .02)
    ball(.42, (3.15, .1, 3.5), mat("FF4B3A"), r, (1, 1, 1.25)); cyl(.22, .1, (3.15, .1, 4.04), BLK, r, 0); cyl(.22, .1, (3.15, .1, 2.95), BLK, r, 0)
SHOP = one(shop)
YEN, COIN = mat("BFE3C0"), mat("FFC21A", .02)
def pile(r):
    for i in range(70):
        a, q = i * 2.399, (i / 70) ** .5; R = 2.0 * q; z = max(0, 1.05 * (1 - q * 1.1)) + .06
        e = cyl(.25, .08, (R * cos(a), R * sin(a) * .8, z), COIN, r, .015, (.35 * sin(i * 3), .35 * cos(i * 5), 0), 20)
PILE = one(pile); BILLS = [one(lambda r: (box((.78, .4, .03), (0, 0, 0), YEN, r, 0), cyl(.12, .05, (0, 0, 0), mat("7DBB86", flat=True), r, 0, v=16))) for _ in range(7)]
BOARD = one(lambda r: (box((3.5, .15, 3.1), (0, 0, 1.8), mat("FFF8E6"), r, .03), [box((.16, .24, 3.3), (x, 0, 1.8), WD2, r, .02) for x in (-1.8, 1.8)],
    [kit.text(s, .3, (-1.25 + i * .5, -.1, 1.8), BLK, r) for i, s in enumerate(["麻\n婆\n豆\n腐\n飯", "冷\nや\nし\n中\n華", "親\n子\n丼\n定\n食", "肉\n野\n菜\n炒\nめ", "日\n替\nわ\nり\n膳", "本\n日\nの\n一\n品"])]))
def ghost():
    r = rig(empty()); m = mat("6B4FA8")
    ball(.62, (0, 0, 0), m, r, (1, .8, .95), 28)
    for i in range(3): ball(.24, (-.36 + i * .36, 0, -.5), m, r)
    for q in (-1, 1): prism([(-.13, 0), (.13, 0), (q * .1, .32)], .14, (q * .36, 0, .42), m, r, 0)
    f = Face(r, 0, -.52, .05, 1.15, True); return r, f
GH = [ghost() for _ in range(3)]
PAPER = [one(lambda r: (box((1.5, 1.1, .1), (0, 0, 0), WHT, r, 0), [box((1.1 - .3 * (j == 2), .02, .02), (-.05, -.56, -.02 + .02 * j), BLK, r, 0) for j in ()], [box((1.15 - .4 * (j % 3 == 2), .05, .02), (0, -.35 + j * .17, .055), BLK, r, 0) for j in range(5)])) for _ in range(14)]
def steam(r):
    for q in (-1, 0, 1): tube([(q * .5 + .13 * sin(i * .75 + q), .1, i * .09) for i in range(13)], .06, WHT, r, .022)
STEAM = one(steam)

def ramen(loc, t, eye="n", mouth="smi", k=1, rz=0, sq=0):
    RA.location = loc; RA.scale = (k * (1 + sq), k * (1 + sq), k * (1 - sq)); RA.rotation_euler = (0, 0, rz); RF.set(eye, mouth, 0, t)
beat = lambda t, a=.05: a * abs(sin(t * pi / .42))
def slam(t, a, h=6): return h * (1 - ease(t, a - .16, .16)) if t < a else 0
def squash(t, a): x = t - a; return .28 * math.exp(-x * 9) * cos(x * 26) if x > 0 else 0

# ---------- コマ ----------
def eat(t, k):
    """k: 0=あーん 1=かみつき"""
    TABLE.location = (0, 0, 0); p = BOY; p["r"].location = (0, 1.25, -.1); p["r"].scale = (1.45,) * 3
    hit = k >= 1; x = t - C["bite"] if hit else -1
    p["h"].location = (0, -.36 * k - (.05 * sin(x * 60) * math.exp(-x * 5) if hit else 0), 1.45 - .1 * k + (.16 * ease(x, .05, .25) if hit else 0)); p["h"].rotation_euler = (.05 + .12 * k - (.2 * ease(x, .05, .2) if hit else 0), 0, .1 * sin(x * 50) * math.exp(-x * 4) if hit else 0)
    p["pose"]((-.72, -.85, .5), (.72, -.85, .5 if not hit else .75)); return hit, x
def bite(t):
    look((0, 0, 1.2), (0, -7.5, 3.3 - .25 * ease(t, .3, 3)), .03 * sin(max(0, t - C["bite"]) * 40) * math.exp(-max(0, t - C["bite"]) * 6))
    hit, x = eat(t, cl(t / C["bite"]) ** 3)
    if hit: BOY["f"].set("x" if x < .5 else "sho", "grt" if x < .5 else "wav", -1)
    else: BOY["f"].set("hap", "big", .5)
    ramen((0, -.75, -.0), t, "smg" if x > .35 else "n", "smi", 1.12, 0, squash(t, C["bite"]) * .5)
    if hit and x < 1.6: TOOTH.location = (.5 + x * 1.5, -1.4, 1.9 + 3.6 * x - 5 * x * x); TOOTH.rotation_euler = (0, x * 13, 0); TOOTH.scale = (1.5,) * 3
    return dict(top=(0, 0, 3.6))
def loop(t):
    look((0, 0, 1.2), (0, -7.5, 3.3)); eat(t, 0); BOY["f"].set("hap", "big", .5, t); BOY["b"].location.z = beat(t, .04); ramen((0, -.75, 0), t, "n", "smi", 1.12)
def smug(t):
    u = t - C["no"]; look((0, 0, .35), (-.5 + .25 * u, -6.0, 1.8), -.06, 60); ramen((0, 0, beat(t, .06)), t, "smg", "smi", 1, .12 * sin(t * 3)); TABLE.location = (0, 0, 0)
SPOT = [(-1.95, .05, 1.84), (-2.95, .1, .48), (-1.95, .1, .48), (-.95, .1, .48)]
def window(t, hopat=None):
    SHOP.location = (0, 0, 0); xs = [(-2.95, 1.84), (-.98, 1.84), (-2.75, .48), (-1.25, .48)]
    for i, ((r, f), (x, z)) in enumerate(zip(SAMP, xs)):
        r.location = (x, -.02, z + (hop(t, hopat + i * .12, .4, .3) if hopat else 0)); r.scale = (.6 if i != 1 else .58,) * 3; f.set("hap" if hopat and t > hopat + i * .12 else "n", "opn" if hopat and t > hopat + i * .12 else "smi", 0, t + i * .6)
def shopf(t):
    e = ease(t, PAGES[1]["start"] + .25, .85); look(mix((-1.95, 0, 2.2), (-.75, 0, 1.9), e), mix((-1.95, -3.6, 2.7), (-.75, -13.2, 3.0), e)); window(t, C["name"] + .1)
    ramen((-1.95, -.12, 1.84 + hop(t, C["name"], .45, .3)), t, "smg" if t < C["name"] else "hap", "smi" if t < C["name"] else "opn", .56)
    TOU["r"].location = (1.0, -1.8, 0); TOU["r"].scale = (.95,) * 3; TOU["r"].rotation_euler = (0, 0, -.75); TOU["f"].set("n", "o", 0, t); TOU["pose"]((-.5, -.3, .5), (.5, -.3, .5))
    return dict(case=(-1.95, -.2, 3.2), ra=(-1.95, -.2, 2.7))
def why(t):
    u = t - S[2]; look((0, 0, 1.45), (.2, -7.2 + .3 * u, 1.9), .04, 440); p = TOU; p["r"].location = (0, 0, 0); p["r"].scale = (1.25,) * 3; p["f"].set("sho", "o" if u < 1 else "wav", 1); p["h"].rotation_euler = (0, .16 * sin(t * 4), 0)
    p["pose"]((-.62, -.45, 1.35), (.62, -.45, 1.35)); p["b"].location.z = hop(t, S[2], .35, .3)
def coin(t):
    a = C["coin"]; u = t - a; look((0, 0, 1.05), (0, -7.4, 3.1), -.03); PILE.location = (0, 0, 0); ramen((0, -.1, 1.0 + beat(t, .1)), t, "smg", "opn", .95, .1 * sin(t * 4))
    for i, b in enumerate(BILLS):
        w = (u * .55 + i / 7) % 1; b.location = (-1.6 + i * .53, -.7 + .5 * (i % 2) - .3, 4.1 - 4.6 * w); b.rotation_euler = (sin(u * 5 + i) * .7 + .6, cos(u * 4 + i * 2) * .5, i + u)
def size(t): u = t - C["p1"]; look((0, 0, .72), (0, -7.0, 1.4)); s = back(t, C["p1"] - .05, .3); ramen((0, 0, 0), t, "n", "opn", .55 + .6 * s, 0, squash(t, C["p1"] + .2) * .4); TABLE.location = (0, 0, 0); return dict(l=(-1.2, 0, 0), r=(1.2, 0, 0))
def top(t): u = t - C["p2"]; look((0, .02, .8), (.35 * sin(u * .8), -1.5, 4.9 - .25 * u), .15 - .1 * u); ramen((0, 0, 0), t); TABLE.location = (0, 0, 0); return dict(cha=(-.4, .25, .9), egg=(.38, -.12, .9), nar=(-.36, -.32, .9), nori=(.7, .3, 1.1))
def shine(t): u = t - C["p3"]; look((0, 0, .5), (-1.3 + .5 * u, -6.2, 2.5), -.05, 130); ramen((0, 0, beat(t, .05)), t, "hap", "opn", 1, -.2); TABLE.location = (0, 0, 0)
def menu(t):
    u = t - S[4]; look((.15, 0, 1.62), (.2, -7.7, 1.9), .03, 480); BOARD.location = (-.75, .6, 0); BOARD.scale = (.95,) * 3
    p = TOU; p["r"].location = (1.05, -.7, .1); p["r"].rotation_euler = (0, 0, -.35); p["r"].scale = (1.12,) * 3; p["f"].set("sho", "wav", 1); p["h"].rotation_euler = (0, .14 * sin(t * 6), 0); p["pose"]((-.62, -.3, 1.35), (.6, -.4, .5))
def point(t):
    a = C["point"]; look((0, 0, 1.15), (0, -8.4, 2.4), -.03); TABLE.location = (0, .3, .1); TABLE.scale = (1, .7, 1)
    ramen((-.98, 0, .1 + hop(t, a + .25, .4, .45) + beat(t, .05)), t, "hap", "opn", .92, .2)
    p = TOU; p["r"].location = (1.12, .2, -.1); p["r"].scale = (1.35,) * 3; p["r"].rotation_euler = (0, 0, -.32); p["b"].location.z = beat(t, .08); p["f"].set("hap", "big", .5); p["pose"]((-.98 - .1 * back(t, a, .3), -.62, .92), (.62, -.3, 1.55)); return dict(ra=(-.98, 0, 1.6))
def worry(t):
    a, h, d = S[5], C["punch"], C["door"]; look((0, 0, 1.75), (0, -10.6, 2.9), .02 * sin(max(0, t - h) * 45) * math.exp(-max(0, t - h) * 6) if t > h else 0)
    SHOP.location = (-1.75, 1.9, 0); e = ease(t, d - .1, .8); p = BOY; ok = t > h + .1
    p["r"].location = (.0 + .1 * e, -1.0 + 2.1 * e, 0); p["r"].scale = (1.3 - .1 * e,) * 3; walk(p, t, 1 if t > d - .1 else 0)
    p["f"].set("hap" if ok else "sho", "big" if ok else "wav", .5 if ok else -1); p["h"].rotation_euler = (0, 0, 0 if ok else .12 * sin(t * 14)); p["pose"](*(((-.7, -.2, 1.6), (.7, -.2, 1.6)) if ok else ((-.3, -.55, 1.0), (.3, -.55, 1.0))))
    out = {}
    for i, ((r, f), (x, z)) in enumerate(zip(GH, ((-1.35, 3.0), (.05, 4.0), (1.4, 3.0)))):
        k = back(t, a + .0 + i * .2, .3); v = max(0, t - h - i * .05)
        r.location = (x + v * (x * 5 + 1.5), -1.3, z + .1 * sin(t * 5 + i * 2) + v * (5 + 2 * i)) if v < 1.3 else HIDE; r.scale = (max(.01, k) * .95,) * 3; r.rotation_euler = (0, v * 14, 0); f.set("smg" if not v else "x", "grt" if not v else "wav", 1); out[f"g{i}"] = (x, -1.6, z)
    # ラーメンのパンチ（横から飛んでくる）
    if t > h - .3:
        q = ease(t, h - .3, .3); q2 = ease(t, h + .25, .5); ramen(mix(mix((-4.2, -2.2, 1.2), (-.2, -2.2, 3.0), q), (-1.2, -2.3, .0), q2), t, "smg" if t < h + .5 else "hap", "grt" if t < h + .4 else "opn", .85); RA.rotation_euler = (0, 2 * pi * ease(t, h - .3, .55), 0)
    return out
def paper(t):
    a, h = S[6], C["stamp"]; look((0, 0, 1.25), (0, -7.8, 2.7), .03 * sin(max(0, t - h) * 45) * math.exp(-max(0, t - h) * 7) if t > h else 0, 560); TABLE.location = (0, 0, 0)
    for i, r in enumerate(PAPER):
        n = a - .1 + i * .06; v = max(0, t - h); s = 1 if i % 2 else -1
        z = .06 + i * .125 + slam(t, n + .16, 3) if t > n else -900; r.rotation_euler = (v * (3 + i % 4), v * s * (4 + i % 3), .25 * sin(i * 5)); r.location = (.1 * sin(i * 7) + s * v * (3 + i % 5), 0 - v * 1.5, z + v * (4 + i % 3) - 5 * v * v)
    if t > h - .16: ramen((0, 0, slam(t, h, 5)), t, "smg", "smi", 1.15, 0, squash(t, h))
def sell(t):
    a = C["sell"]; look((-.1, 0, 1.15), (-.1, -9.5, 2.8), -.02, 130); TABLE.location = (0, 0, 0); p = BOY; p["r"].location = (.75, 1.1, .15); p["r"].scale = (1.3,) * 3; p["b"].location.z = beat(t, .09)
    p["f"].set("hap", "big", .5); p["pose"]((-.62, -.7, .75), (.75, -.5, 1.55)); CHOP.location = (1.62, .3, 1.95); CHOP.rotation_euler = (0, .5, 0)
    ramen((-1.15, -.75, beat(t + .2, .06)), t, "smg" if t < a + .9 else "hap", "smi" if t < a + .9 else "opn", .82, .25)
    r2 = REAL; r2[0].location = (.72, -.75, 0); r2[0].scale = (.85,) * 3; r2[2].set("hap", "opn"); STEAM.location = (.72, -.55, 1.12 + .08 * sin(t * 5)); STEAM.scale = (.8, 1, .42 + .06 * sin(t * 7))
    return dict(fake=(-1.15, -1, 1.35), real=(.72, -1.6, .0))
RED = mat("2F6BDE", .012); REAL = bowl()
run(PAGES, dict(bite=bite, smug=smug, shop=shopf, why=why, coin=coin, size=size, top=top, shine=shine, menu=menu, point=point, worry=worry, paper=paper, sell=sell, loop=loop))
