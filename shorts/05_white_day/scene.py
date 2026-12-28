import os, sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "common"))
from toon import *
P, PD, PL = ink("FF6FA5", "D93A78"), flat("B0245C"), ink("FFC4DA", "FF6FA5"); sin = math.sin
boy, girl, boss = Guy(G3), Guy(P, "bob", skirt=True, extra=P), Guy(WHT, "bald"); boys = [Guy(G3), Guy(WHT, "bald"), Guy(G1), Guy(G2, "cap"), Guy(G3)]
def heart_pts(k): return [(k * .062 * 16 * sin(a) ** 3, k * .062 * (13 * math.cos(a) - 5 * math.cos(2 * a) - 2 * math.cos(3 * a) - math.cos(4 * a))) for a in [2 * math.pi * i / 40 for i in range(40)]][::-1]
choco = empty(); prism(heart_pts(.55), .22, (0, 0, 0), P, choco, .05)
with thin(0): prism(heart_pts(.4), .02, (0, -.12, .01), PL, choco, 0)
def b_letter(b):
    box((1.9, .12, 1.25), (0, 0, 0), WHT, b, .04)
    with thin(0): line([(-.92, -.075, .6), (0, -.09, .02), (.92, -.075, .6)], .02, BLK, b); prism(heart_pts(.17), .02, (.68, -.08, -.38), P, b, 0)
letter = Prop(-.1, -.22, 1.15, b_letter, .95, .95, .3)
def b_marsh(b): cyl(.55, .85, (0, 0, 0), WHT, b, .16)
marsh = [Prop(-.56, .02, 1.0, b_marsh, .6, .55, .22) for _ in range(6)]
def b_candy(b):
    ball(.42, (0, 0, 0), P, b); [prism([(0, 0), (.36, .3), (.36, -.3)] if q > 0 else [(0, 0), (-.36, -.3), (-.36, .3)], .14, (q * .38, 0, 0), PL, b, .02) for q in (-1, 1)]
candy = [Prop(-.41, .02, .85, b_candy, .6, 0, .16) for _ in range(6)]
desk = empty(); box((3.2, 1.2, .14), (0, 0, .82), G1, desk, .03); [box((.14, 1, .8), (q * 1.45, 0, .4), G2, desk, .02) for q in (-1, 1)]; box((.8, .55, .03), (.1, -.1, .91), WHT, desk, 0)
pen = empty(); cyl(.045, .6, (0, 0, .3), P, pen, 0)
def mag(m, s):
    g = empty()
    for q in (-1, 1): b = box((.95, .07, 1.25), (q * .46, .02, 0), m, g, .03); b.rotation_euler[2] = q * .22
    with thin(0): text(s, .19, (.44, -.16, .42), WHT if m == P else BLK, g, (math.pi / 2, 0, .22)); prism(heart_pts(.3), .02, (.46, -.1, -.1), WHT, g, 0).rotation_euler[2] = .22; prism(heart_pts(.3), .02, (-.46, -.1, -.1), WHT, g, 0).rotation_euler[2] = -.22
    return g
book = mag(P, "少女" if JA else "GIRLS")
shop = empty((0, 2.2, 0)); box((5, .5, 3.4), (0, 0, 1.7), G1, shop, .03); [box((4.2, .5, .1), (0, -.4, 1.1 + .9 * j), G2, shop, .02) for j in range(3)]
for j in range(3):
    for i in range(7): ball(.2, (-1.75 + .58 * i, -.45, 1.33 + .9 * j), (P, WHT, PL)[(i + j) % 3], shop, seg=16)
cal = empty(); box((3, .16, 2.7), (0, 0, 0), WHT, cal, .05); box((3, .2, .62), (0, -.01, 1.05), P, cal, .05)
with thin(0): text("3月" if JA else "MARCH", .48, (0, -.13, 1.05), WHT, cal); text("14", 1.75, (0, -.1, -.3), PD, cal)
for q in (-1, 1): cyl(.07, .4, (q * .9, -.05, 1.42), G3, cal)
frame_ = empty(); [box((.24, .3, 3.6), (q * 1.15, 0, 1.8), G3, frame_, .03) for q in (-1, 1)]; box((2.54, .3, .24), (0, 0, 3.6), G3, frame_, .03)
with thin(0): box((2.1, .02, 3.5), (0, .3, 1.75), flat("FFE9F2"), frame_, 0)
door = empty(); box((2.05, .12, 3.4), (1.02, 0, 1.72), P, door, .03); ball(.1, (1.8, -.12, 1.65), WHT, door)
C0 = q4(S[0] + D[0] * (.38 if JA else .5)); M1 = q4(S[1] + D[1] * .5); M3 = q4(S[3] + D[3] * .82 - .1); M4 = q4(S[4] + D[4] * (.4 if JA else .5)); M5 = q4(S[5] + D[5] * .5); M6 = q4(S[6] + D[6] * .5)
def f_boy(t):
    k = t >= 1; j = .05 * sin(t * 40) * (1 < t < 1.5); put(boy, (j, 0, 0)); boy.pose((-.42, -.72, 1.02), (.42, -.72, 1.02), face="shock" if k else "spark", dz=.05 * abs(sin(t * 6)) * (not k)); put(choco, (j, -.8, 1.05 + .05 * abs(sin(t * 6)) * (not k)), 0, .95); return (0, 0, 1.25), (0, -6.4 + 1.2 * ease(t, 1, .15) - .3 * cl(t - 1.2), 1.4)
def f_letter(t):
    u = t - C0; put(letter, (0, -.0 - 1.2 * cl(u / 2), 0)); letter.pose((-1.35, -.3, .9 + .3 * sin(t * 12)), (1.35, -.3, .9 - .3 * sin(t * 12)), t * 12, "angry", .06 * sin(t * 12), .06 * abs(sin(t * 12))); return (0, 0, .95), (0, -7.6, 1.1)
def f_write(t):
    put(girl, (-.1, .55, 0)); girl.pose((-.5, -.75, 1.0), (.35 + .1 * sin(t * 26), -.7, 1.05), face="angry", lean=.14, dz=.02 * sin(t * 26)); put(desk, (0, 0, 0)); put(pen, (.33 + .1 * sin(t * 26), -.78, .95), 0, 1, 0, .4); return (0, 0, 1.35), (0, -7.6, 1.75)
def f_book(t):
    k = back(t, M1 + .1, .3); put(book, (0, 0, 1.45), .1 * sin(t * 3), 1.5 * max(.05, k)); put(letter, (.0, -1.0, .75 * k), 0, .62 * max(.02, ease(t, M1 + .4, .2))); letter.pose(face="angry", tilt=.05 * sin(t * 10)); return (0, 0, 1.05), (0, -8.6, 1.3)
def f_shout(t):
    u = t - S[2]; j = .03 * sin(t * 45); put(girl, (j, 0, 0)); girl.pose((-.8, -.35, 1.75 + .1 * sin(t * 20)), (.8, -.35, 1.75 - .1 * sin(t * 20)), face="angry", dz=.04 * abs(sin(t * 15)), lean=.1); return (0, 0, 1.75), (0, -7.2 + .9 * cl(u / .25), 1.6)
def f_read(t):
    put(shop, (0, 2.2, 0)); put(boss, (0, 0, 0)); boss.pose((-.62, -.65, .95), (.62, -.65, .95), face="calm", head=.06 * sin(t * 2), lean=.05); put(book, (0, -.85, .95), 0, .8); return (0, 0, 1.35), (0, -8.4, 1.7)
def f_that(t):
    k = back(t, M3, .2); put(boss, (0, 0, .25 * k)); boss.pose((-.7, -.2, 1.0), (.55, -.45, 1.1 + 1.35 * k), face="spark"); return (0, 0, 1.75), (0, -7.4 + .8 * k, 1.8)
def f_cal(t):
    put(cal, (0, .6, 3.0 + 4 * (1 - cl((t - S[4]) / .25))), .08 * sin(t * 3), .95)
    for i, m in enumerate(marsh[:3]): put(m, ((i - 1) * 1.45, -.5, hop(t % .5, 0, .5, .3) * (t > S[4] + .3)), 0, 1); m.pose(face="happy" if i != 1 else "spark", tilt=.08 * sin(t * 6.28 + i))
    return (0, 0, 2.1), (0, -10.4, 2.4)
def f_give(t):
    k = ease(t, M4 + .3, .25); put(boy, (-1.15, 0, 0), .5); boy.pose((-.2, -.5, .95 + .1 * k), (.5, -.55, .95 + .15 * k), face="calm" if k < .5 else "happy", lean=.12 * k); put(girl, (1.15, 0, 0), -.5); girl.pose((-.5, -.5, .8 + .3 * k), (.3, -.55, .8 + .3 * k), face="spark" if k > .5 else "calm", dz=.06 * abs(sin(t * 8)) * k); put(marsh[3], (-.35 + .4 * k, -.75, .75 + hop(t, M4 + .3, .3, .3)), 0, .62); marsh[3].pose(face="happy"); return (0, 0, 1.15), (0, -8.2, 1.5)
def f_army(t):
    u = t - S[5]
    for i, m in enumerate(marsh): r, c = i // 3, i % 3; put(m, ((c - 1) * 1.55, .7 + 1.4 * r + 7 * (1 - ease(t, S[5] - .1 + .05 * i, .3)), 1.15 + 2.25 * r), 0, .95); m.pose(face=("happy", "spark")[i % 2], walk=t * 12 + i, dz=.1 * abs(sin(t * 6.28 + i)))
    for i, c in enumerate(candy): a = S[5] + .35 + .1 * i; k = cl((t - a) / .25); put(c, (((i % 3) - 1) * 1.5, 1.4 * (i // 3), 2.25 * (i // 3) + 7 * (1 - k) + hop(t, a + .25, .25, .3)), 0, .85); c.pose(face=("spark", "happy")[i % 2], walk=t * 12 + i, dz=.1 * abs(sin(t * 6.28 + i + 1)))
    return (0, 0, 2.0), (0, -12.4, 2.6)
def f_door(t):
    k = ease(t, S[6] + .5, .45); put(frame_, (0, 1.2, 0)); put(door, (-1.02, 1.05, 0), -1.75 * k); put(letter, (0, -1.0 + 1.0 * ease(t, S[6] + .9, 1.2), 0), 0, .85); letter.pose((-1.2, -.2, 1.4), (1.2, -.2, 1.4), t * 12, "angry" if k < .6 else "spark", dz=.06 * abs(sin(t * 9))); return (0, 0, 1.7), (0, -10.6, 1.9)
def f_worry(t):
    for i, (b, x, y, z) in enumerate(zip(boys, (0, -1.35, 1.35, -.72, .72), (-.4, .4, .4, 1.6, 1.6), (0, .35, .35, 1.75, 1.75))): put(b, (x + .02 * sin(t * 40 + i), y, z)); b.pose((-.45, -.45, 1.55), (.45, -.45, 1.55), face=("shock", "sad")[(i + int(t * 2)) % 2], head=.1 * sin(t * 6.28 + i))
    k = ease(t, END - .6, .5); return (0, 0, 1.9 - .55 * k), (0, -10.4 + 4.0 * k, 2.1 - .6 * k)
F = (1080, 1920)
run({"boy": dict(t=(0, C0), wh=F, use=[boy, choco], f=f_boy), "letter": dict(t=(C0, S[1]), wh=F, use=[letter], f=f_letter), "write": dict(t=(S[1], S[2]), wh=(1080, 980), use=[girl, desk, pen], f=f_write), "book": dict(t=(M1, S[2]), wh=(1080, 1020), use=[book, letter], f=f_book),
    "shout": dict(t=(S[2], S[3]), wh=F, use=[girl], f=f_shout), "read": dict(t=(S[3], M3), wh=F, use=[shop, boss, book], f=f_read), "that": dict(t=(M3, S[4]), wh=F, use=[boss], f=f_that), "cal": dict(t=(S[4], M4), wh=F, use=[cal] + marsh[:3], f=f_cal), "give": dict(t=(M4, S[5]), wh=F, use=[boy, girl, marsh[3]], f=f_give),
    "army": dict(t=(S[5], S[6]), wh=F, use=marsh + candy, f=f_army), "door": dict(t=(S[6], M6), wh=F, use=[frame_, door, letter], f=f_door), "worry": dict(t=(M6, END), wh=F, use=boys, f=f_worry)})
