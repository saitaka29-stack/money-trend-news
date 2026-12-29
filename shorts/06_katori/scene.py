"""蚊取り線香はなぜぐるぐるか（漫画風）"""
import os, sys
H = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.join(H, "../common"), H]
from people import *
from board import board
PAGES, C = board(T, "en" if "--en" in sys.argv else "ja")
GRN, FIRE, ASH = mat("3FA564"), mat("FF5A2A", flat=True), mat("D9D3C7")

# ---------- 線香くん ----------
def stick():
    r = rig(empty()); b = empty((0, 0, 0), r); sh = empty((0, 0, .35), b); cyl(.36, 1, (0, 0, .5), GRN, sh, .03, v=36)
    tip = empty((0, 0, 0), b); cyl(.37, .16, (0, 0, .08), FIRE, tip, .03, v=36); cyl(.35, .12, (0, 0, .2), ASH, tip, .03, v=36)
    f = Face(b, 0, -.375, 1.2, .74, True); pose = limbs(b, (.34, -.05, .95), GRN, WHT, .055, .13); feet = [ball(.16, (q * .2, -.05, .12), mat("E8352E"), r, (1, 1.4, .7), 18) for q in (-1, 1)]
    return dict(r=r, b=b, h=b, sh=sh, tip=tip, f=f, pose=pose, feet=feet)
ST = stick()
def stand(p, loc, k=1, h=2.3, fire=True, rz=0, ry=0):
    p["r"].location = loc; p["r"].scale = (k,) * 3; p["r"].rotation_euler = (0, ry, rz); p["sh"].scale = (1, 1, h); p["tip"].location = (0, 0, .35 + h) if fire else HIDE; p["f"].r.location.z = min(1.2, .3 + h * .6)
HALF = one(lambda r: (cyl(.36, 1.2, (0, 0, 0), GRN, r, .02, v=36), cyl(.37, .16, (0, 0, .68), FIRE, r, .03, v=36), cyl(.26, .05, (0, 0, -.62), mat("9BD9AE", flat=True), r, 0, v=9)))
# ぐるぐる：まっすぐ→うずまき の途中の形を先に作っておき、パラパラ漫画のように切り替える
NS = 30; R0, R1, TURN = .36, 1.42, 3.05
def curve(e, n=260):
    th = [2 * pi * TURN * i / n for i in range(n + 1)]; rad = [R0 + (R1 - R0) * i / n for i in range(n + 1)]; sp = [(r * cos(a), r * sin(a)) for r, a in zip(rad, th)]
    if e >= 1: return [(x, 0, z) for x, z in sp]
    x = z = 0; p = [(0, 0, 0)]; a0 = math.atan2(sp[1][1] - sp[0][1], sp[1][0] - sp[0][0]); prev = a0; h = 0
    for i in range(n):
        dx, dz = sp[i + 1][0] - sp[i][0], sp[i + 1][1] - sp[i][1]; a = math.atan2(dz, dx); d = (a - prev + pi) % (2 * pi) - pi; h += d; prev = a; w = a0 * e + h * e + pi / 2 * (1 - e) * 1.0; l = math.hypot(dx, dz); x += l * cos(w); z += l * sin(w); p.append((x, 0, z))
    q = p[0]; cx, cz = sum(v[0] for v in p) / len(p), sum(v[2] for v in p) / len(p); return [(v[0] - cx, 0, v[2] - cz) for v in p]
MORPH = [one(lambda r, i=i: tube(curve(i / NS), .118, GRN, r, .022)) for i in range(0, NS)]
def coil():
    r = rig(empty()); b = empty((0, 0, 1.85), r); tube(curve(1), .118, GRN, b, .022); flat(ell(.56, .5, 40), 0, -.12, 0, GRN, b, .022, .2); tip = empty((R1 * cos(2 * pi * TURN), 0, R1 * sin(2 * pi * TURN)), b); ball(.16, (0, 0, 0), FIRE, tip, seg=18)
    f = Face(b, 0, -.25, .06, 1.0, True); pose = limbs(b, (1.42, -.05, -.2), GRN, WHT, .06, .15); feet = [ball(.18, (q * .4, -.05, .13), mat("E8352E"), r, (1, 1.4, .7), 18) for q in (-1, 1)]; [cyl(.06, .36, (q * .4, 0, .34), GRN, r, 0, v=12) for q in (-1, 1)]
    return dict(r=r, b=b, h=b, f=f, pose=pose, feet=feet, tip=tip)
CO = coil()
PUFF = [one(lambda r: ball(.2, (0, 0, 0), mat("FFFFFF"), r, seg=18)) for _ in range(12)]
def smoke(t, o, k=1, n=12, h=2.0, sway=.28):
    for i, p in enumerate(PUFF[:n]): u = (t * .5 + i / n) % 1; p.location = (o[0] + sway * sin(u * 9 + t) * u, o[1] + .05, o[2] + u * h); p.scale = (k * (.25 + 1.0 * u) * min(1, (1 - u) * 4) + .001,) * 3
def mosq(big=False):
    r = rig(empty()); d = mat("4A4556"); ball(.3, (0, 0, 0), d, r, seg=24); [ball(.2 - .02 * i, (.0, .22 + i * .2, -.1 - .1 * i), mat("4A4556" if i % 2 else "C9C3D6"), r, seg=16) for i in range(4)]
    prism([(-.05, 0), (.05, 0), (0, -.5)], .06, (0, -.32, -.1), mat("E8352E"), r, 0).rotation_euler = (-.5, 0, 0); wg = []
    for q in (-1, 1): e = empty((q * .12, .1, .22), r); wg.append(e); o = flat(ell(.17, .4), 0, 0, .36, WHT, e, .02, .03)
    for q in (-1, 1): [tube([(q * .18, .1 * i, -.18), (q * .42, .1 * i - .05, -.32), (q * .45, .1 * i, -.6)], .022, BLK, r) for i in range(2)]
    return dict(r=r, w=wg, f=Face(r, 0, -.31, .07, .72, True))
MQ = [mosq() for _ in range(6)]
def fly(m, loc, k, t, eye="smg", mouth="smi", rz=0, ry=0):
    m["r"].location = loc; m["r"].scale = (k,) * 3; m["r"].rotation_euler = (0, ry, rz); m["f"].set(eye, mouth, -1)
    for q, w in zip((-1, 1), m["w"]): w.rotation_euler = (0, q * (.85 + .5 * sin(t * 70)), 0)
def snake():
    r = rig(empty()); g, y = mat("6CC04A"), mat("FFE36B"); q = []
    for i in range(181): a = -pi / 2 - .35 + 2 * pi * 2.35 * i / 180; rr = 1.55 - 1.05 * i / 180; q.append((rr * cos(a), rr * sin(a), .25 + .28 * i / 180))
    tube(q, .2, g, r, .024)
    for i in range(6, 176, 11): p, n = Vector(q[i]), Vector(q[i + 1]); e = cyl(.206, .1, p, y, r, 0, v=24, ink=0) if 0 else tube([p, p + (n - p).normalized() * .12], .212, y, r)      # しま模様
    e = q[-1]; tube([(e[0] * (1 - u), e[1] * (1 - u) - .15 * u, e[2] + 1.35 * u ** 1.3) for u in [i / 12 for i in range(13)]], .2, g, r, .024)
    h = empty((0, -.2, 2.1), r); ball(.52, (0, -.05, 0), g, h, (1.2, 1.1, .8), 32); tg = empty((0, -.6, -.2), h); tube([(0, 0, 0), (0, -.3, -.1)], .035, mat("E8352E", flat=True), tg); [tube([(0, -.3, -.1), (x, -.42, -.12)], .03, mat("E8352E", flat=True), tg) for x in (-.09, .09)]
    return dict(r=r, h=h, f=Face(h, 0, -.6, .06, .95), tg=tg)
SN = snake()
def pig():
    r = rig(empty()); w = mat("FFF6E8", .01); b = empty((0, 0, 0), r); ball(.95, (0, .2, 1.0), w, b, (1, 1.15, .92), 48); cyl(.5, .3, (0, -.88, .95), w, b, .05, (pi / 2, 0, 0), 40); cyl(.38, .06, (0, -1.03, .95), BLK, b, 0, (pi / 2, 0, 0), 36)
    for q in (-1, 1): prism([(-.18, 0), (.18, 0), (q * .16, .42)], .12, (q * .52, -.25, 1.66), w, b, 0); [cyl(.2, .4, (q * .5, y, .2), w, b, .03, v=24) for y in (-.3, .75)]; tube([(q * .52 + .13 * cos(pi * i / 10), -.79, 1.32 + .1 * sin(pi * i / 10)) for i in range(11)], .03, BLK, b); flat(ell(.12, .07), q * .74, -.62, 1.02, PNK, b)
    for x, z in ((-.62, 1.5), (.66, 1.55)): [ball(.075, (x + .1 * cos(a), -.42 - .1 * abs(cos(a)), z + .1 * sin(a)), mat("5B8DEF"), b, seg=10) for a in [i * 2 * pi / 5 for i in range(5)]]
    return r
PIG = pig()
BOY = person("5B8DEF", "2B2130"); WIF = person("9B6BC4", "3A2A2E", "bun", collar="FFFFFF"); FOU = person("4A6A5B", "4A3F3A", "side", collar="FFFFFF")
FLOOR = one(lambda r: (box((26, 24, .3), (0, -7, -.15), mat("CFC06A"), r, 0), [box((26, .09, .02), (0, -2 - 3 * i, .01), mat("5C7A4A", flat=True), r, 0) for i in range(3)]))     # たたみ
RUL = one(lambda r: (box((.42, .1, 2.3), (0, 0, 1.15), mat("FFD98A"), r, 0), [box((.2 if i % 5 else .32, .03, .03), (-.05, -.06, .02 + i * .23), BLK, r, 0) for i in range(11)]))
FUT = one(lambda r: (box((4.6, 2.0, .3), (0, .1, .15), WHT, r, .08), box((1.0, 1.3, .3), (-1.55, -.1, .42), mat("9ED8E8"), r, .1), box((2.5, 2.1, 1.3), (1.1, .1, .8), mat("E8574A"), r, .2), box((.45, 2.14, 1.33), (-.05, .1, .8), WHT, r, .2)))
BULB = one(lambda r: (ball(.34, (0, 0, .4), mat("FFE03A", .02), r), cyl(.17, .24, (0, 0, .02), ASH, r, .02, v=20)))
def feet0(p): [o.__setattr__("location", (q * .2, -.05, .1)) for q, o in zip((-1, 1), p["feet"])]

# ---------- コマ ----------
def stickf(t):
    h = C["hit"]; k = t > h; v = t - h; look((0, 0, 1.75), (0, -7.4, 2.1), jolt(t, h, .06), 40 + 230 * ease(t, C["coil"] - .3, .35)); p = ST; stand(p, (0, 0, 0), 1.18, 1.15 if k else 2.35, not k); p["b"].rotation_euler = (0, .06 * sin(t * 40) * math.exp(-max(0, v) * 4) if k else .04 * sin(t * 12), 0)
    p["f"].set("sho" if k else "smg", "wav" if k else "smi", 1 if k else 0, t); p["pose"]((-.75, -.3, 1.45 if k else .6), (.75, -.3, 1.45 if k else .6))
    if k: HALF.location = (.1 + 1.3 * min(v, .55) , -.4, 2.75 + 3.0 * v - 9 * v * v) if v < .75 else (.95, -1.0, .43); HALF.rotation_euler = (0, v * 8, 0) if v < .75 else (0, pi / 2, .3); HALF.scale = (1.18,) * 3
    else: smoke(t, (0, 0, 3.4), 1, 8, 1.3)
def loop(t): stickf(0)
def coilp(t):
    look((0, 0, 1.85), (0, -7.6, 2.0), -.03, 60); p = CO; put(p, (0, 0, 0), 1.0); p["f"].set("sho", "o", 1); p["b"].rotation_euler = (0, .1 * sin(t * 5), 0); p["pose"]((-1.5, -.45, .55), (1.5, -.45, .55))
def burn(t):
    a = C["burn"]; e = ease(t, a, C["swarm"] - a + .5); look((0, 0, 1.7), (0, -8.4, 2.3), 0, 40 + 280 * ease(t, C["swarm"] - .3, .35)); FLOOR.location = (0, 0, 0); h = 2.35 - 2.0 * e; stand(ST, (.35, 0, 0), 1.05, h); ST["f"].r.scale = (.74 * (1 - .25 * e),) * 3
    ST["f"].set("n" if e < .1 else "sho", "smi" if e < .1 else "wav", 1, t); ST["pose"]((-.7, -.3, .6 + .7 * (0 < e < 1)), (.7, -.3, .6 + .7 * (0 < e < 1))); smoke(t * 1.6, (.35, 0, (.5 + h) * 1.05), 1.1, 10, 1.6); RUL.location = (-1.0, 0, 0); RUL.scale = (1.15,) * 3; return dict(rul=(-1.0, 0, 2.75))
def swarm(t):
    look((0, 0, 1.7), (0, -7.4, 2.0), .04, 40); p = BOY; put(p, (0, .2, 0), 1.22); p["f"].set("x", "wav", 1); p["h"].rotation_euler = (0, .12 * sin(t * 15), 0); p["pose"]((-.62, -.4, 1.45 + .25 * sin(t * 20)), (.62, -.4, 1.45 - .25 * sin(t * 20)))
    for i, m in enumerate(MQ[:5]): u = t * 1.6 + i * 1.256; fly(m, (1.45 * cos(u), -.7 + .4 * sin(u * 1.3), 2.0 + .85 * sin(u * 1.1 + i)), .62, t + i, "smg", "opn", .4 * sin(u))
def snap(t):
    a = C["snap"]; k = t > a; v = t - a; g = back(t, S[2] - .1, .5); look((0, 0, 2.2), (0, -10.4, 2.5), jolt(t, a, .05), 0 + 260 * ease(t, C["fall"] - .3, .35)); FLOOR.location = (0, 0, 0); w = .05 * sin(t * 9) * (1 + 2 * ease(t, S[2], .8))
    stand(ST, (0, 0, 0), .95, (1.5 if k else 1.5 + 2.5 * g), not k, 0, w); ST["f"].set("x" if k else "sho", "wav", 1); ST["pose"]((-.8, -.3, 1.5), (.8, -.3, 1.5))
    if k: HALF.location = (.2 + 2.2 * v, -.3, 3.2 + 2.2 * v - 7 * v * v) if v < 1 else HIDE; HALF.rotation_euler = (0, v * 6, 0); HALF.scale = (.95, .95, 1.5)
def fall(t):
    a = C["fall"]; u = t - a; e = cl((u - .1) / .4) ** 2; b = .1 * abs(sin((u - .5) * 12)) * math.exp(-max(0, u - .5) * 5) if u > .5 else 0; look((0, 0, 1.1), (0, -7.6, 2.5), jolt(t, a + .5, .05), 90); FLOOR.location = (0, 0, 0); stand(ST, (-1.2, 0, .05 + .33 * e), .95, 2.1, True, 0, (1.5 - b) * e); ST["f"].set("sho" if e < 1 else "x", "o" if e < 1 else "wav", 1); ST["pose"]((-.7, -.35, 1.3), (.7, -.35, 1.3))
    if e >= 1: smoke(t * 1.8, (1.3, -.1, .5), 1.4, 12, 2.0)
def wife(t):
    a = C["snake"]; look((0, 0, 1.75), (0, -7.6, 2.1), .02, 40 + 260 * ease(t, a - .3, .35)); FLOOR.location = (0, 0, 0); p = WIF; k = ease(t, a - .75, .2); put(p, (0, 0, 0), 1.22); feet0(p); p["f"].set("sho" if k > .5 else "n", "big" if k > .5 else "o", .6, t); p["b"].location.z = hop(t, a - .7, .35, .3); p["h"].rotation_euler = (0, 0 if k > .5 else .15, 0); p["pose"](*(((-.62, -.4, 1.3), (.62, -.4, 1.3)) if k > .5 else ((-.4, -.5, .7), (.2, -.62, .98))))
    s = back(t, a - .65, .25); BULB.location = (1.12, -.4, 2.75); BULB.scale = (.9 * max(.01, s),) * 3
def snakef(t):
    look((0, 0, 1.0), (0, -7.4, 5.2), -.03, 20); SN["r"].location = (0, 0, 0); SN["r"].scale = (1.0,) * 3; SN["r"].rotation_euler = (0, 0, .15 * sin(t * 3)); SN["h"].rotation_euler = (0, .12 * sin(t * 6), 0); SN["f"].set("hap", "opn"); SN["tg"].scale = (1, .3 + abs(sin(t * 9)), 1)
def curlf(t):
    a, d, h = C["curl"], C["done"], C["push"]; e = ease(t, a + .1, d - a - .1); z = ease(t, a, d - a); look((0, 0, 1.9), (0, -15 + 6.8 * z, 2.2), jolt(t, d, .06) + jolt(t, h + .25, .03), 30)
    if t < d: i = min(NS - 1, int(e * NS)); o = MORPH[i]; o.location = (0, 0, 1.85); o.rotation_euler = (0, 0, 0)
    else:
        p = CO; v = t - h - .25; put(p, (0, 0, 0), 1.08 * (1 + .3 * squash(t, d))); lean = .13 * math.exp(-max(0, v) * 3) * sin(v * 16) if v > 0 else 0; p["r"].rotation_euler = (0, lean, 0); p["b"].rotation_euler = (0, 0, 0); p["f"].set("hap" if t < h else "smg", "big" if t < h else "smi", .5 if t < h else -1); p["pose"]((-1.55, -.4, .8), (1.55, -.4, .8)) if t < h else p["pose"]((-1.1, -.55, -.55), (1.1, -.55, -.55))
        if t > h: u = ease(t, h, .25); FI.location = (-3.6 + 1.75 * u - .35 * ease(t, h + .3, .3), -.2, 2.4); FI.rotation_euler = (0, -pi / 2, 0)
FI = one(lambda r: (cyl(.24, 1.7, (0, 0, 1.0), mat("FFD2A6"), r, .05, v=24), ball(.24, (0, 0, .15), mat("FFD2A6"), r, seg=20)))
def hours(t):
    a = C["clock"]; look((0, 0, 1.75), (0, -9.0, 2.4), 0, 0 + 300 * ease(t, C["flee"] - .3, .35)); FLOOR.location = (0, 0, 0); p = CO; put(p, (0, 0, 0), 1.0); p["b"].rotation_euler = (0, .06 * sin(t * 4), 0); p["f"].set("hap" if t > a else "smg", "opn" if t > a else "smi", 0, t); p["pose"]((-1.5, -.4, .55), (1.5, -.4, .55)); b = p["b"].rotation_euler.y; q = Vector((R1 * cos(2 * pi * TURN), 0, R1 * sin(2 * pi * TURN))); smoke(t, (q.x, 0, 1.85 + q.z + .1), 1.1, 12, 2.0)
def flee(t):
    a = C["flee"]; u = t - a; look((0, 0, 1.45), (0, -7.6, 2.3), .03, 40); FLOOR.location = (0, 0, 0); PIG.location = (-.75, .2, 0); PIG.scale = (.95,) * 3; PIG.rotation_euler = (0, 0, .55)
    for i, p in enumerate(PUFF): w = (t * .8 + i / 12) % 1; p.location = (-.2 + 1.9 * w, -1.0, .95 + 1.5 * w + .2 * sin(w * 8 + t)); p.scale = (1.5 * (.25 + w) * min(1, (1 - w) * 4) + .001,) * 3
    for i, m in enumerate(MQ[:4]): d = .15 + i * .22; v = max(0, u - d); z = 2.55 + .3 * (i % 2) + .15 * sin(t * 9 + i) - 4.5 * v * v; x = .25 + i * .5; g = z < .3; fly(m, (x, -1.3 - .25 * (i % 2), max(.3, z)), .55, t if not g else 0, "x" if v else "sho", "wav", 0, pi if g else v * 4)
def change(t):
    a = C["change"]; k = t > a; look((0, 0, 1.75), (0, -8.2, 2.1), jolt(t, a, .05), 30); FLOOR.location = (0, 0, 0)
    if not k: stand(ST, (0, 0, 0), 1.15, 2.2, True, 0, .08 * sin(t * 6)); ST["f"].set("n", "sad", 1); ST["pose"]((-.42, -.45, 1.35), (.42, -.45, 1.35)); smoke(t, (0, 0, 3.0), 1, 8, 1.2)
    else: p = CO; put(p, (0, 0, hop(t, a, .4, .5)), 1.1 * (1 + .3 * squash(t, a))); p["b"].rotation_euler = (0, 2 * pi * (1 - ease(t, a, .5)), 0); p["f"].set("hap", "big", .5); p["pose"]((-1.55, -.4, .85), (1.55, -.4, .85))
def sleep(t):
    u = t - C["sleep"]; m = ease(t, C["morn"], .4); look((0, 0, 1.0), (0, -9.8 + .25 * u, 3.6), 0, 10); FLOOR.location = (0, 0, 0); FUT.location = (0, .8, 0); FUT.scale = (.88,) * 3; b = .035 * sin(t * 3); p = BOY; put(p, (.78, .55, .82), 1.0); feet0(p); p["b"].location.z = 0; p["r"].rotation_euler = (0, -pi / 2 * .97, 0); p["r"].scale = (1 + b, 1, 1); p["f"].set("hap", "opn" if m > .5 else "smi"); p["pose"]((-.3, -.3, .7), (.3, -.3, .7))
    PIG.location = (1.35, -1.5, 0); PIG.scale = (.62,) * 3; PIG.rotation_euler = (0, 0, -.35); [(q.__setattr__('location', (1.0 - 1.5 * v, -2.2 + .6 * v, .7 + 1.9 * v + .12 * sin(v * 9 + t))), q.__setattr__('scale', (.8 * (.25 + v) * min(1, (1 - v) * 4) + .001,) * 3)) for q, v in ((q, (t * .4 + i / 12) % 1) for i, q in enumerate(PUFF))]; return dict(boy=(-1.4, .3, 1.7))
def reset(f):
    def g(t):
        def pp(p): p["h"].rotation_euler = (0, 0, 0); p["b"].location.z = 0
        for fn in (lambda: pp(BOY), lambda: pp(WIF), lambda: ST["b"].__setattr__("rotation_euler", (0, 0, 0)), lambda: ST["f"].r.__setattr__("scale", (.74,) * 3)):
            try: fn()
            except ReferenceError: pass
        return f(t)
    return g
run(PAGES, {k: reset(v) for k, v in dict(stick=stickf, coilp=coilp, burn=burn, swarm=swarm, snap=snap, fall=fall, wife=wife, snake=snakef, curl=curlf, hours=hours, flee=flee, change=change, sleep=sleep, loop=loop).items()})
