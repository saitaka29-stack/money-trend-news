"""シウマイ弁当の値上げ。実際の包み紙やロゴは使わない"""
import os, sys
H = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [H, os.path.join(H, "../common")]
from panels import *
from cast import *
SESAME = [(random.uniform(-.85, .85), random.uniform(-.75, .85)) for _ in range(26)]
def bento(plain=False):
    """立てたお弁当箱。左がごはん（顔）、右がおかず"""
    o = empty(); b = empty((0, 0, 0), o); box((3.7, .5, 2.4), (0, 0, 1.5), DARK if not plain else GRAY, b); box((2.05, .1, 2.05), (-.68, -.26, 1.5), WHT, b); box((1.15, .1, 2.05), (1.05, -.26, 1.5), WHT if not plain else GRAY, b)
    for x, z in SESAME:
        if abs(x) > .62 or z > .5 or z < -.55: ball(.035, (-.68 + x, -.33, 1.5 + z), FLAT, b, (1, .4, 1.6), 8)
    if not plain:
        ball(.2, (-.68, -.36, 2.28), GOLD, b, (1, .6, 1), 20)
        for x in (.78, 1.34):
            for z in (.85, 1.45, 2.05): ball(.27, (x, -.36, z), WHT, b, (1, .8, .95), 22); ball(.085, (x, -.6, z + .05), GOLD, b, seg=14)
    for x in (-.8, .8): ball(.24, (x, -.15, .18), DARK, b, (1.1, 1.3, .8), 20)
    return o, b, MFace(b, -.68, -.36, 1.62, 1.1, .3), hands(b, .27)
ARM = ((-2.1, -.5, 1.2), (2.1, -.5, 1.2)); UPH = ((-2.05, -.5, 2.7), (2.05, -.5, 2.7))
# 1・2
A1 = bento(); T1 = Tag(["950円", "1070円", "1180円", "1210円"], 2.5, .66); A2 = bento()
# 2 階段
HT = (1.0, 2.0, 2.9); SX = (-2.25, 0, 2.25); STP = [box((2.25, 1.8, h + 3), (ST + x, .3, h / 2 - 1.5), GOLD if i == 2 else WHT) for i, (x, h) in enumerate(zip(SX, HT))]; A2B = bento()
# 3 材料
def scallop():
    o = empty(); b = empty((0, 0, 0), o); fan = [(1.35 * math.cos(math.radians(a)) * (1 + .05 * (i % 2)), .55 + 1.25 * math.sin(math.radians(a)) * (1 + .05 * (i % 2))) for i, a in enumerate(range(-25, 206, 14))]
    prism(fan + [(-.35, 0), (.35, 0)], .45, (0, 0, .15), WHT, b, .02); box((1.0, .4, .3), (0, 0, .2), GRAY, b)
    for a in range(20, 170, 26): line([(.98 * math.cos(math.radians(a)), -.25, .62 + .92 * math.sin(math.radians(a))), (1.25 * math.cos(math.radians(a)), -.25, .7 + 1.17 * math.sin(math.radians(a)))], .02, FLAT, b)
    return o, b, MFace(b, 0, -.3, 1.15, 1.2, .34)
def carton():
    o = empty(); b = empty((0, 0, 0), o); box((2.3, 1.2, 1.7), (0, 0, .85), WHT, b); box((2.36, 1.26, .3), (0, 0, 1.75), GRAY, b); box((.36, 1.3, 1.95), (-.8, 0, .95), GOLD, b); text("包む材料", .3, (.25, -.62, .32), FLAT, b); return o, b, MFace(b, .25, -.62, 1.05, 1.1, .3)
IT = [scallop(), pig(), carton()]; TI = [Tag(["値上がり"], 2.5, .52) for _ in range(3)]
# 4 離れるお客さん
A4 = bento(); T4 = Tag(["値上げ"], 2.1, .62); PP = [person(c) for c in (GRAY, GOLD, DARK)]
# 5 これじゃなきゃ
RV = [bento(True) for _ in range(3)]; A5 = bento(); K5 = bento(); P5_ = person(DARK)
# 6 表彰台
A6 = bento(); T6 = Tag(["1210円"], 2.5, .66); box((4.8, 2.4, 3), (PD, .3, -.6), GOLD); FANS = [person(c) for c in (GRAY, DARK)]
# 7 順番
A7 = bento(); P7_ = person(DARK); T7 = Tag(["値上げ"], 2.3, .66)
json.dump({}, open(f"{W}/events.json", "w"))
def star(x, y, r=.45):
    p = [(r * (1 if i % 2 == 0 else .42) * math.sin(i * math.pi / 5), r * (1 if i % 2 == 0 else .42) * math.cos(i * math.pi / 5)) for i in range(9, -1, -1)]; return prism(p, .14, (x, 0, y), WHT, None, .01)
STARS = [star(OR, 0, .5) for _ in range(5)]
def update(t):
    u = t - LOOP if t >= LOOP else t + .34
    o, b, f, h = A1; put(o, HK, 0, 0, 1.15, 0, .05 * math.sin(u * 6)); squash(b, bounce(u, .6, .2)); f.set(9, "wow"); arms(h, (-2.05, -.5, 2.0), (2.05, -.5, 2.0))
    k = 0 if (t < .5) else min(3, int((t - .5) / .45)) ; k = 3 if t > YRS or t >= LOOP else k; T1.show(k); put(T1.o, HK + .2, -.6, 4.25 + .16 * abs(math.sin(u * 7)), 1.15, 0, -.07)
    o, b, f, h = A2; put(o, HK + 20, 0, 0, 1.15); squash(b, bounce(t, .55, .2)); f.set(t, "happy"); arms(h, *UPH)
    # 階段をのぼる
    o, b, f, h = A2B; j = [STAIR + .55, STAIR + 1.05]; e1, e2 = ease(t, j[0], .32), ease(t, j[1], .32); x = SX[0] + 2.25 * (e1 + e2); z = HT[0] + e1 * (HT[1] - HT[0]) + e2 * (HT[2] - HT[1]) + hop(t, j[0], .32, .7) + hop(t, j[1], .32, .7)
    put(o, ST + x, -.1, z, .55); squash(b, hop(t, STAIR + 1.6, .3, .3)); f.set(t, "norm" if t < j[1] else "wow"); arms(h, *(UPH if t > j[0] else ARM))
    # 3
    for i, ((o, b, f), g) in enumerate(zip(IT, TI)):
        s = (P3 + .25, BUTA, HAKO)[i]; put(o, RI + 20 * i - 1.45, 0, 0, (.95, .82, .95)[i]); squash(b, bounce(t + i * .2, .5, .16 + hop(t, s, .5, .3))); f.set(t, "wow" if t > s else "norm", i)
        e = back(t, s, .35); g.show(0); put(g.o, RI + 20 * i + 1.55, -.6, .5 + .85 * e, .98 * cl(e) if t > s else 0, 0, -.12)
    # 4
    o, b, f, h = A4; put(o, KY - 1.75, 0, 0, .88, .15); squash(b, .02 * math.sin(t * 9)); f.set(t, "norm" if t < AWAY else "sad"); arms(h, ARM[0], mix(ARM[1], (2.3, -.9, 1.9), ease(t, AWAY + .2, .3)))
    T4.show(0); put(T4.o, KY - 1.65, -.3, 3.15 + .05 * math.sin(t * 6), .95, 0, -.07)
    for i, (o, b, f, ft) in enumerate(PP):
        g = ease(t, AWAY + i * .12, 1.6); go = t > AWAY + i * .12; put(o, KY + 1.15 + i * .95 + 2.1 * g, -.9 + i * .5, 0, .85, 1.1 * ease(t, AWAY + i * .12, .25)); b.location.z = abs(math.sin(t * 11 + i)) * .16 * go; f.set(t, "sad" if go else "norm", i)
        for n, q_ in enumerate(ft): q_.location.z = .12 + .16 * max(0, math.sin(t * 11 + i + n * math.pi)) * go
    # 5
    for i, (o, b, f, h) in enumerate(RV): put(o, KO + (-2.0, 2.0, 0)[i], (.8, .8, 1.4)[i], (0, 0, 2.5)[i], .74); squash(b, 0); f.set(t, "norm", i); arms(h, *ARM)
    o, b, f, h = A5; put(o, KO, -1.6, -.75, .95); squash(b, bounce(t, .5, .2)); f.set(t, "happy"); arms(h, *UPH)
    o, b, f, h = K5; put(o, KO + 21.1, -.3, 0, .95, -.12); squash(b, bounce(t, .5, .15)); f.set(t, "happy"); arms(h, *ARM)
    o, b, f, ft = P5_; put(o, KO + 18.0, -1.0, 0, 1.05, .2); b.location.z = abs(math.sin(t * 9)) * .22; f.set(t, "wow" if t < at(4, .68) else "happy")
    # 6
    o, b, f, h = A6; put(o, PD, -.2, .9, 1.0); squash(b, bounce(t, .5, .18)); f.set(t, "happy" if t > POWER else "sly"); w = ease(t, POWER - .1, .25); arms(h, mix(ARM[0], UPH[0], w), mix(ARM[1], UPH[1], w)); T6.show(0); put(T6.o, PD + .2, -.4, 4.0 + .08 * math.sin(t * 8), 1.0, 0, -.07)
    for i, (o, b, f, ft) in enumerate(FANS): put(o, PD + (-2.3, 2.3)[i], -2.2, -1.2, .95, (.3, -.3)[i]); b.location.z = abs(math.sin(t * 8 + i)) * .3; f.set(t, "happy", i)
    # 7
    o, b, f, h = A7; put(o, OR + .95, 0, 0, .85, -.1); squash(b, bounce(t, .5, .15)); f.set(t, "happy" if t > RIYU else "norm"); arms(h, *(UPH if t > RIYU else ARM)); o, b, f, ft = P7_; put(o, OR - 1.95, -.4, 0, .95, .2); b.location.z = abs(math.sin(t * 9)) * .2 * (t > RIYU); f.set(t, "happy" if t > RIYU else "norm")
    for i, s in enumerate(STARS): e = back(t, RIYU + i * .07, .3); s.location = (OR - 2.5 + i * 1.25, -.8, 3.05 + .22 * math.sin(i * 2 + t * 5)); s.scale = (max(.0001, cl(e)) if t > RIYU + i * .07 else .0001,) * 3; s.rotation_euler = (0, .3 * math.sin(t * 4 + i), 0)
    e = back(t, JUN, .4); T7.show(0); put(T7.o, OR + 20.1, 0, .25 + .95 * e + .06 * math.sin(t * 8), 1.0 + .3 * cl(e), 0, -.1 * cl(e))
run(update, panels, {f"s{i}": ("step", (ST + SX[i], -.6, HT[i] - .45)) for i in range(3)})
