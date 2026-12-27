Q3 = .55
MEL = [(79, 1), (74, .5), (76, .5), (83, 1.5), (81, .5), (78, 1), (74, .5), (78, .5), (86, 1.5), (83, .5), (84, 1), (79, .5), (81, .5), (88, 1), (86, .5), (83, .5), (81, .5), (83, .5), (78, .5), (81, .5), (79, 2.5)]   # 自作の発車メロディ
def melody(q=.2, d=9., br=1., low=1): 
    s = Song(d); t = 0
    for m, l in MEL: s.n(t, bell(m, 1.4, .4, br), .5, .1); s.n(t + .012, bell(m - 12, 1., .3, .4), .16 * low, -.3); t += l * q
    for k, r in enumerate((55, 50, 52, 48)): [s.n(k * 4 * q + j * q, pluck(r + (0, 7, 12, 7)[j] + 12, .5, .2), .22 * low, -.4) for j in range(4)]
    s.n(16 * q, bell(67, 1.6, .6), .3); return s.out(.2)
def groove(d, q=.25, fast=0, drums=1):
    s = Song(d); n = 0; ch = [(43, (59, 62, 67, 69)), (42, (57, 62, 66, 69)), (40, (59, 62, 64, 67)), (36, (60, 64, 67, 71))]
    while n * 4 * q < d:
        r, c = ch[n % 4]; t = n * 4 * q
        for k in range(8):
            u = t + k * q / 2
            if drums and k % (2 if fast else 4) == 0: s.n(u, kick(), .7)
            if drums and k % 4 == 2: s.n(u, snare(), .4)
            if drums: s.n(u, hat(k % 2), .12, .35)
            if k in (0, 3, 6): s.n(u, bass(r + (12 if k == 3 else 0), q * .8), .5)
            if k in (1, 4, 7): [s.n(u, epiano(m, q * 1.3), .12, -.4 + .25 * i) for i, m in enumerate(c)]
            if fast: s.n(u, pluck(c[k % 4] + 12, .3, .07), .16, .4)
        n += 1
    return s.out(.12)
def run(t0, t1, dt=.085, g=.2, spread=.7):
    t = t0; i = 0
    while t < t1: add("sfx", t, step(), g * rng.uniform(.7, 1.1), spread * np.sin(i * 1.7)); t += dt * rng.uniform(.85, 1.15); i += 1
def far(x, lp=1700, wet=1.3): return norm(reverb(filt(x, 300, lp), 2.2, wet, 2500, .03))
add("sfx", 0, melody(), .5); add("sfx", Q3, impact(.8), .42); run(Q3, S[1] - .15, .075, .24); add("bgm", Q3, groove(S[1] - .12 - Q3, .2, 1), .32)
# 階段まで届くメロディ：左の近くから右の遠くへ
m = melody(.2, 9); m = m[:int((S[2] - S[1] + .1) * R)]; f = far(m)[:len(m)]; k = np.linspace(0, 1, len(m))[:, None]; add("sfx", S[1] - .1, fade(m * (1 - k) * np.array([1.1, .5]) + f * k * np.array([.5, 1.1]), .02, .2), .42)
add("sfx", S[1] + D[1] * .55, popn(700), .3, .6); add("sfx", S[1] - .15, whoosh(.3), .15)
# 心臓の音とドア
q = S[2] + D[2] * .69; [add("sfx", S[2] + i * .5, heart(), .5) for i in range(int((q - S[2]) / .5) + 1)]; [add("sfx", S[2] + i * .125, click(), .035 + .005 * i, .3) for i in range(int((q - S[2]) / .125))]
add("sfx", S[2] - .05, far(m)[:int((q - S[2]) * R)], .2, 0); add("sfx", q, impact(.9), .5); run(q, S[3] - .5, .1, .4, .3); add("sfx", q + .5, door(.8), .3, .4); add("bgm", q, groove(S[3] - .5 - q, .19, 1), .3)
# スピーカーの引っ越し
g = S[3] + D[3] * .72; add("bgm", S[3] - .45, groove(g - S[3] + .1, .26, 0, 0), .3); add("sfx", g - .3, whoosh(.5), .3); add("sfx", g + .2, clunk(), .85); add("sfx", g + .2, impact(.7), .3); [add("sfx", g + .5 + i * .1, bell(74 + (0, 5, 9)[i], .8, .2), .15) for i in range(3)]
# ドアの近くだけ：乾いて小さい、左寄り
add("sfx", S[4] - .1, fade(norm(filt(melody(.2, 9, .6, .4), 500))[:int((S[5] - S[4]) * R)], .02, .2) * np.array([1.2, .25]), .26)
add("bgm", S[5] - .1, groove(S[6] - S[5], .29), .42); [add("sfx", S[5] + i * .52, step(), .16, -.5 + .25 * i) for i in range(5)]; q = S[5] + D[5] * .45; add("sfx", q, reverb(bell(79, 1, .3) + bell(86, 1, .3), 1, .3), .15)
q = S[6] + D[6] * .54; u = T_(.13); [add("sfx", S[6] + i * .19, norm(np.tanh(6 * filt(add_harm(330 * (1, 1.25, 1.12, .95, 1.3, 1.)[i % 6], .15, (1, .9, .8, .7, .6)), 700, 3000))) * np.minimum(1, (.15 - T_(.15)) / .03), .13, -.3) for i in range(7)]
add("sfx", q, buzzer(), .3); add("bgm", q + .3, groove(E - .45 - q - .3, .25), .4); [add("sfx", S[7] + .05 + i * .09, bell(79 + (0, 4, 7, 12)[i], 1, .3), .12, -.5 + .3 * i) for i in range(4)]
add("sfx", S[8] - .1, fade(melody(.21, 9, .3, .3)[:int((E - .45 - S[8]) * R)], .02, .3), .2)
[add("sfx", E - .42 + i * .1, reverb(bell(m, .8, .25), 1, .25), .3) for i, m in enumerate((74, 76, 78, 81))]
