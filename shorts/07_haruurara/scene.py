import os, sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "common"))
from cast2 import *
P_ = ink("FF7FB0", "D23C7C"); PD = flat("A81F5C"); sin = math.sin
hero = Horse(G2, acc=P_); duo = Horse(G2, acc=P_, jockey=P_); riv = [Horse(c, mane=m, jockey=j) for c, m, j in ((G3, WHT, G1), (WHT, G3, G3), (G1, BLK, G2), (G3, BLK, WHT))]
gnd = box((90, 70, .1), (0, 8, -.05), WHT, None, 0); lane = group(*[box((1.6, .16, .02), (-20 + 3.2 * i, -1.3, .01), G2, None, 0) for i in range(14)])
rail = group(box((60, .1, .12), (0, 3.2, 1.0), WHT, None, 0), *[box((.12, .1, 1.0), (-18 + 2.2 * i, 3.2, .5), WHT, None, 0) for i in range(17)])
fans = [Fan((G1, G2, P_, G3, WHT)[i * 7 % 5], (BLK, G3, BLK, G1)[i * 5 % 4], i) for i in range(48)]
dust = [ball(.3, (0, 0, 0), WHT, None, (1, .7, .8), 14) for _ in range(9)]
# 競馬場（顔つきの建物）
track = empty(); box((3.6, 1.2, 1.7), (0, .6, .85), G1, track, .05); box((4.2, 1.7, .22), (0, .5, 1.85), G3, track, .03); [box((.14, .14, .5), (q * 1.6, .1, 2.15), G3, track, 0) for q in (-1, 1)]
box((2.6 if JA else 3.2, .14, .55), (0, .1, 2.5), P_, track, .03)
with thin(0): text("高知競馬" if JA else "RACETRACK", .42 if JA else .46, (0, .01, 2.5), BLK, track)
tf = Mug(track, -.03, 1.0, 2.0); ta = [Limb(track, .1, BLK, WHT, .2) for _ in (0, 1)]
drops = [ball(.07, (0, 0, 0), flat("FFFFFF"), None, (1, .5, 1.4), 12) for _ in range(8)]
bags = [group() for _ in range(3)]
for g in bags: ball(.34, (0, 0, .3), G3, g, (1, .9, .9), 20); cyl(.12, .16, (0, 0, .64), G3, g, .02, v=16)
with thin(0): [text("赤字" if JA else "DEBT", .26 if JA else .24, (0, -.32, .3), flat("FFFFFF"), g) for g in bags]
# はずれ馬券 → お守り
tick = Prop(-.07, .12, 1.15, lambda b: (box((1.25, .1, 1.7), (0, 0, 0), WHT, b, .03), box((1.05, .11, .3), (0, -.01, .6), P_, b, .01), box((.9, .11, .07), (0, -.01, -.45), G2, b, 0), box((.9, .11, .07), (0, -.01, -.62), G2, b, 0)), h=1.25, arms=.62, legs=.25)
with thin(0): text("ハズレ" if JA else "LOST", .24, (0, -.075, .6), BLK, tick.b)
def _om(b):
    prism([(-.62, -.85), (.62, -.85), (.62, .55), (.38, .85), (-.38, .85), (-.62, .55)], .2, (0, 0, 0), P_, b, .04); box((.95, .23, .42), (0, -.01, .42), WHT, b, .02)
    [arc(q * .1, 0, .98, .13, .16, 0, 2 * math.pi, .035, b, WHT, 14) for q in (-1, 1)]
omam = Prop(-.13, -.12, 1.15, _om, h=1.25, arms=.62, legs=.25)
with thin(0): text("交通安全" if JA else "SAFE DRIVE", .2 if JA else .165, (0, -.14, .42), BLK, omam.b)
car = empty(); cb = empty((0, 0, 0), car); box((1.5, 2.4, .7), (0, 1.2, .6), G3, cb, .15); box((1.3, 1.2, .6), (0, 1.3, 1.2), G1, cb, .15); [ball(.13, (q * .5, 0, .68), WHT, cb, (1, .5, 1), 14) for q in (-1, 1)]
[cyl(.28, .2, (q * .72, y, .28), BLK, car, .03, (0, math.pi / 2, 0), 20) for q in (-1, 1) for y in (.5, 1.9)]; cf = Mug(cb, -.02, .72, 1.1)
stars = [star(.2, P_) for _ in range(12)]
goal = empty(); [cyl(.1, 3.1, (0, y, 1.5), WHT, goal, 0, v=16) for y in (-1.8,)]; box((1.6, .12, .7), (0, -2.0, 3.0), P_, goal, .03)
with thin(0): text("ゴール" if JA else "FINISH", .4 if JA else .42, (0, -2.08, 3.0), BLK, goal)
C0 = q4(S[0] + D[0] * .42); M1 = q4(S[1] + D[1] * (.38 if JA else .42)); A3 = q4(S[2] + D[2] * (.6 if JA else .62)); A4 = q4(S[3] + D[3] * (.45 if JA else .55)); A5 = q4(S[4] + D[4] * .5); A6 = q4(S[5] + D[5] * (.6 if JA else .5)); M6 = q4(S[6] + D[6] * (.52 if JA else .55)); SLIP = END - .75
def puff(t, x, y, z, a=0, k=1):
    for i, d in enumerate(dust): u = (t * 2.2 + i / 9) % 1 if a is None else cl((t - a) / .7); d.location = (x - (u * 1.6 if a is None else 0) + (0 if a is None else 1.5 * u * math.cos(i * .7)), y + .1 * (i % 3), z + .15 + .6 * u * ((i * 37 % 10) / 10)); d.scale = (max(.001, k * (1 - u) * (1.2 if u > .02 else 0)),) * 3
def f_trip(t):
    k = cl(t / .62); f = ease(t, .55, .35); x = -1.35 + .75 * k; sq = hop(t, .9, .35, .25)
    put(hero, (x, 0, .62 * f + sq), .75, 1.05, 1.15 * f); hero.pose(t * 22 if f < 1 else 1.2, "spark" if t < .55 else "shock", dz=.1 * abs(sin(t * 22)) * (1 - f)); puff(t, .5, -.9, 0, .85, 1.3); return (0, 0, 1.7), (0, -9.6 + .4 * ease(t, .8, .6), 2.0)
def f_zero(t):
    put(hero, (0, .3, 0), .0, 1.15); hero.pose(None, "sad", dz=-.04 * abs(sin(t * 5)), nod=.12 + .04 * sin(t * 5))
    for i, q in enumerate(drops): u = (t * 1.2 + i / 8) % 1; q.location = ((-1) ** i * (.3 + .35 * u), -.75, 2.05 + .1 * sin(u * 3.1) - .9 * u); q.scale = (1 - .3 * u,) * 3
    return (0, 0, 1.75), (0, -7.6 + .35 * (t - C0), 1.9)
def f_name(t):
    u = t - S[1]; put(hero, (-3 + 3 * ease(t, S[1], .45), 0, 0), .5, 1.1); hero.pose(t * 15, "spark" if u > .5 else "calm", dz=.1 * abs(sin(t * 7.5))); lane.location[0] = -(u * 7) % 3.2; puff(t, -1.0, .5, 0, None, .8); return (0, 0, 1.75), (0, -8.2, 1.95)
def f_debt(t):
    u = t - M1; tf.set("sad" if u < 1.4 else "shock"); ta[0].set((-1.8, .3, 1.2), (-1.0, -.7, 1.25 + .06 * sin(t * 20))); ta[1].set((1.8, .3, 1.2), (1.0, -.7, 1.25 - .06 * sin(t * 20)))
    for i, g in enumerate(bags): a = M1 + .3 + .35 * i; put(g, ((-1.4, 1.4, 0)[i], -1.1, 6 * (1 - ease(t, a, .25)) + hop(t, a + .25, .2, .15)), 0, 1.15)
    for i, q in enumerate(drops): w = (t * 1.3 + i / 8) % 1; q.location = ((-1) ** i * (.55 + .5 * w), -.35, 1.1 + .25 * sin(w * 3.1) - 1.0 * w); q.scale = (1.6 - .5 * w,) * 3
    return (0, 0, .5), (0, -11.2 + .2 * u, 1.1)
def f_lose(t):
    u = t - S[2]; put(hero, (-1.35 + .12 * sin(t * 3), -.4, 0), .85, 1); hero.pose(t * 13, "shock" if int(u * 1.5) % 2 else "angry", dz=.1 * abs(sin(t * 6.5)))
    for i, h in enumerate(riv): put(h, (.7 + .75 * i + .22 * u, 1.0 - .55 * (i % 3), 0), .95, .85); h.pose(t * 18 + i * 1.7, "calm", dz=.12 * abs(sin(t * 9 + i))); h.j.pose((-.45, -.5, 1), (.45, -.5, 1), lean=.3)
    lane.location[0] = -(u * 9) % 3.2; puff(t, -2.2, -.2, 0, None, .9); return (.1, 0, 1.75), (.1, -9.6, 2.1)
def f_cheer(t):
    for i in range(18):
        a = A3 + .06 * i; r = i // 6; k = ease(t, a, .18); put(fans[i], ((i % 6 - 2.5) * 1.05 + .4 * (r % 2), 1.2 * r, .5 * r - 2 * (1 - k) + .22 * abs(sin(t * 6.28 + i * 1.3))), 0, .95)
    return (0, 0, 1.35), (0, -12.0, 2.2)
def f_ticket(t):
    put(tick, (0, 0, 0)); tick.pose((-.95, -.2, .7), (.95, -.2, .7), 0, "sad", .06 * sin(t * 5)); return (0, 0, 1.3), (0, -6.8 + .3 * (t - S[3]), 1.5)
def f_charm(t):
    u = t - A4; k = back(t, A4, .3); hit = A4 + .75; b = ease(t, A4 + .1, .65); y = 9 * (1 - b) if t < hit else 0; sq = hop(t, hit, .3, .35); bk = ease(t, hit, .5)
    put(omam, (-1.05, -.3, 0), 0, max(.02, k) * 1.12); s = t > hit - .15; omam.pose((-.95, -.3, 1.9), (.95, -.35, 1.45) if s else (.9, -.2, .9), 0, "spark" if s else "happy", .05 * sin(t * 8), .06 * abs(sin(t * 8)))
    put(car, (3.6 - 2.55 * b + .35 * bk, .2 + .6 * bk, sq), -1.1, 1.05); cf.set("angry" if t < hit else "shock"); cb.scale = (1 + .3 * sq, 1 - .7 * sq, 1 + .2 * sq)
    for i, s_ in enumerate(stars): a = i * math.pi / 6; w = cl((t - hit) / .6); s_.location = (.45 + 2.4 * w * math.cos(a), -.8, 1.4 + 2.2 * w * sin(a)); s_.scale = (max(.001, 1.2 * (1 - w) * (w > 0)),) * 3; s_.rotation_euler[1] = t * 5 + i
    return (.1, 0, 1.75), (.1, -10.6, 2.1)
def stand(t, n, a, y0=2.2):
    for i in range(n):
        r = i // 8; k = ease(t, a + .02 * i, .2); put(fans[i], ((i % 8 - 3.5) * 1.0 + .5 * (r % 2), y0 + .9 * r, .85 * r + .9 - 6 * (1 - k) + .25 * abs(sin(t * 6.28 + i * 1.9))), 0, .95)
def f_race(t):
    put(duo, (0, -.8, 0), .25 * sin(t * 2), 1.05); duo.pose(t * 12, "calm" if t < A5 else "shock", dz=.08 * abs(sin(t * 6))); duo.j.pose((-.5, -.55, 1.0), (.5, -.55, 1.0), face="calm"); return (0, 0, 1.6), (0, -8.6 + .6 * ease(t, S[4], 1), 1.8)
def f_crowd(t):
    stand(t, 48, A5 - .2, .6); put(duo, (0, -2.4, 0), 0, .95); duo.pose(None, "shock", dz=.03 * sin(t * 30)); duo.j.pose((-.5, -.55, 1.0), (.5, -.55, 1.0), face="shock"); return (0, 0, 3.0), (0, -14.5 + .7 * (t - A5), 3.6)
def f_tenth(t):
    u = t - S[5]; put(goal, (1.0, 0, 0))
    for i, h in enumerate(riv): put(h, (.4 + 1.1 * i + 2.6 * u, 1.2 - .5 * (i % 3), 0), .95, .9); h.pose(t * 18 + i * 1.7, "happy", dz=.12 * abs(sin(t * 9 + i))); h.j.pose((-.45, -.5, 1), (.45, -.5, 1), lean=.3)
    put(duo, (-2.4 + 1.35 * u, -.6, 0), .8, 1.05); duo.pose(t * 13, "angry", dz=.1 * abs(sin(t * 6.5))); duo.j.pose((-.5, -.55, 1.0), (.5, -.55, 1.0), lean=.3); puff(t, -3.2 + 1.35 * u, -.4, 0, None, .9); return (0, 0, 1.75), (0, -10.6, 2.0)
def f_lap(t):
    u = t - A6; stand(t, 32, A6 - 1); put(duo, (-1.9 * (1 - ease(t, A6, .4)) + .15 * sin(t * 2), -1.2, 0), .35, 1.15); duo.pose(t * 10, "spark", dz=.16 * abs(sin(t * 6.28))); w = .25 * sin(t * 12)
    duo.j.pose((-.5, -.5, 1.0), (.75 + w, -.2, 2.0), face="happy")
    for i, s_ in enumerate(stars): v = (t * .55 + i / 12) % 1; s_.location = (-2.4 + (i * 47 % 48) / 10, -2.2, 5.6 - 6 * v); s_.rotation_euler = (t * 3 + i, t * 4 + i, 0); s_.scale = (.75,) * 3
    return (0, 0, 2.1), (0, -9.8 + .3 * u, 2.4)
def f_weak(t):
    u = t - S[6]; k = ease(t, S[6] + D[6] * .24, .3); put(hero, (0, 0, .25 * k), .3 * (1 - k), 1.12); hero.pose(None if k < .5 else t * 0 + .6, "sad" if k < .5 else "spark", dz=.05 * abs(sin(t * 6)) * k, nod=.15 * (1 - k) - .1 * k, lift=.55 * k + .1 * sin(t * 10) * k)
    for i, s_ in enumerate(stars): a = i * math.pi / 6 + t * .8; s_.location = (2.1 * math.cos(a), .9, 1.4 + 2.0 * sin(a)); s_.scale = (max(.001, 1.3 * k),) * 3; s_.rotation_euler = (0, t * 2, 0)
    return (0, 0, 1.75), (0, -8.4, 1.9)
def f_love(t):
    for i in range(7): put(fans[i], ((i - 3) * .95, 1.3 + .25 * (i % 2), .28 * abs(sin(t * 6.28 + i))), 0, 1.05)
    s = ease(t, SLIP, .45); put(hero, (0, -.5, .5 * s), .75 * s, 1.1, 1.15 * s); hero.pose(None if s == 0 else 1.2, "happy" if t < SLIP else "shock", dz=.08 * abs(sin(t * 6.28)) * (1 - s), nod=.06 * sin(t * 6)); return (0, 0, 1.75), (0, -9.2 + .3 * cl(t - M6), 2.0)
P = [gnd]; TR = [gnd, lane, rail]; FU = (1080, 1920)
run({"trip": dict(t=(0, C0), wh=FU, use=TR + [hero] + dust, f=f_trip), "zero": dict(t=(C0, S[1]), wh=FU, use=[hero] + drops, f=f_zero),
    "name": dict(t=(S[1], S[2]), wh=FU, use=TR + [hero] + dust, f=f_name), "debt": dict(t=(M1, S[2]), wh=(1080, 1060), use=P + [track] + bags + drops, f=f_debt),
    "lose": dict(t=(S[2], S[3]), wh=FU, use=TR + riv + [hero] + dust, f=f_lose), "cheer": dict(t=(A3, S[3]), wh=(1080, 1120), use=fans[:18], f=f_cheer),
    "ticket": dict(t=(S[3], A4), wh=FU, use=[tick], f=f_ticket), "charm": dict(t=(A4, S[4]), wh=FU, use=[omam, car] + stars, f=f_charm),
    "race": dict(t=(S[4], A5), wh=FU, use=[duo], f=f_race), "crowd": dict(t=(A5, S[5]), wh=FU, use=fans + [duo], f=f_crowd),
    "tenth": dict(t=(S[5], A6), wh=FU, use=TR + riv + [goal, duo] + dust, f=f_tenth), "lap": dict(t=(A6, S[6]), wh=FU, use=fans[:32] + [duo] + stars, f=f_lap),
    "weak": dict(t=(S[6], M6), wh=FU, use=[hero] + stars, f=f_weak), "love": dict(t=(M6, END), wh=FU, use=fans[:7] + [hero], f=f_love)})
