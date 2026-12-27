Q = S[0] + D[0] * .54; G_ = S[3] - .62
def french(d, soft=0):                   # 自作のミュゼット風ワルツ
    s = Song(d); q = .315; ch = [(45, (57, 60, 64)), (45, (57, 60, 64)), (50, (57, 62, 65)), (50, (57, 62, 65)), (52, (56, 62, 64)), (52, (56, 59, 64)), (45, (57, 60, 64)), (52, (56, 59, 62))]
    mel = [(76, 1), (81, .5), (80, .5), (81, 1), (84, 2), (83, .5), (81, .5), (81, 1), (77, .5), (76, .5), (77, 1), (81, 2), (77, 1), (76, 1), (80, .5), (79, .5), (80, 1), (83, 2), (80, .5), (76, .5), (81, .5), (83, .5), (84, .5), (83, .5), (81, .5), (76, .5), (75, .5), (76, .5), (77, .5), (76, .5), (74, .5), (71, .5)]
    I = bell if soft else reed; n = 0
    while n * 3 * q < d:
        r, c = ch[n % 8]; t = n * 3 * q; s.n(t, tuba(r - (0 if n % 2 == 0 else 5), q * 1.2), .5)
        for k in (1, 2): [s.n(t + k * q, (epiano if soft else reed)(m, q * .45), .13, -.4) for m in c]
        n += 1
    t = i = 0
    while t < d: m, l = mel[i % len(mel)]; s.n(t, I(m - (0 if soft else 0), l * q * .95) if not soft else bell(m, 1, .35, .5), .34, .15); t += l * q; i += 1
    return s.out(.2)
def german(d):                           # 自作の酒場風ポルカ
    s = Song(d); q = .232; ch = [(46, 53, (58, 62, 65)), (46, 53, (58, 62, 65)), (53, 48, (57, 60, 63)), (46, 53, (58, 62, 65)), (51, 46, (58, 63, 67)), (46, 53, (58, 62, 65)), (53, 48, (57, 60, 63)), (46, 53, (58, 62, 65))]
    mel = [(77, 1), (74, .5), (77, .5), (82, 1), (77, 1), (79, .5), (77, .5), (75, .5), (74, .5), (72, 2), (75, 1), (72, .5), (75, .5), (81, 1), (75, 1), (74, .5), (75, .5), (77, .5), (79, .5), (77, 2), (79, 1), (75, .5), (79, .5), (82, 1), (79, 1), (77, .5), (79, .5), (77, .5), (74, .5), (70, 2), (72, .5), (74, .5), (75, .5), (77, .5), (79, .5), (81, .5), (82, .5), (81, .5), (82, 1), (77, 1), (82, 2)]
    n = 0
    while n * 4 * q < d:
        a, b, c = ch[n % 8]; t = n * 4 * q
        for k, r in ((0, a), (2, b)): s.n(t + k * q, tuba(r - 12 * (r > 50), q * 1.3), .75); s.n(t + k * q, kick(), .45)
        for k in (1, 3): [s.n(t + k * q, brass(m, q * .35), .13, -.35) for m in c]; s.n(t + k * q, snare(), .22, .1); s.n(t + k * q, hat(1), .12, .3)
        n += 1
    t = i = 0
    while t < d: m, l = mel[i % len(mel)]; s.n(t, clar(m, l * q * .85), .3, .3); s.n(t, brass(m - 12, l * q * .85), .17, -.1); t += l * q; i += 1
    return s.out(.16)
def shop(x): return norm(np.tanh(2 * filt(x, 450, 3200)))          # 店の小さなスピーカー越し
def tune(d=.32): u = T_(d); f = np.interp(u, (0, d * .5, d), (900, 2600, 700)); return norm(.6 * filt(noise(d), 700, 5000) + .5 * np.sin(2 * np.pi * np.cumsum(f) / R)) * np.sin(np.pi * u / d) ** .3
add("bgm", 0, french(Q), .5); add("sfx", Q - .02, clunk(), .55); add("bgm", Q + .06, german(S[1] - .15 - Q), .5)
add("sfx", S[1] - .15, whoosh(.35), .2); add("bgm", S[1] - .05, shop(french(S[2] - S[1] - .05)), .2)
[add("sfx", S[1] + .1 + i * .449, step(), .12, -.6 + .2 * i) for i in range(6)]; add("sfx", S[1] + .5, popn(420), .25, .5)
add("sfx", S[2] - .1, impact(.6), .3); add("bgm", S[2] - .1, french(G_ - S[2] + .1), .55); b = S[2] + D[2] * .57
[add("sfx", b + i * .07, popn(330 * 1.08 ** i), .14, .5) for i in range(10)]; add("sfx", b + .72, reverb(bell(88, 1, .3) + bell(93, 1, .3), 1, .3), .12, .5)
add("sfx", G_, tune(.3), .3); add("sfx", G_ + .3, clunk(), .75); add("sfx", G_ + .3, impact(.8), .35)
add("bgm", G_ + .4, shop(german(S[4] - .08 - G_ - .4)), .34); add("sfx", S[4] - .08, impact(.5), .3); g = german(S[5] - .1 - S[4] + .08); add("bgm", S[4] - .08, g, .58)
b = S[4] + D[4] * .35; [add("sfx", b + i * .06, popn(330 * 1.08 ** i), .14, .5) for i in range(10)]; add("sfx", b + .4, impact(.6), .3); add("sfx", b + .42, crowd(1.3), .16)
q = S[5] + D[5] * .54; add("bgm", S[5] - .1, filt(french(S[6] - S[5]), None, 700, 2), .42); add("sfx", q, reverb(bell(79, .6, .15) , .8, .3), .18); add("sfx", q + .14, reverb(bell(85, .8, .2), .8, .3), .18)
q = S[6] + D[6] * .47; add("bgm", S[6] - .1, french(q - S[6] + .1), .3); add("sfx", S[6] + .3, bell(96, .8, .2), .08, .5); add("sfx", q, impact(.8), .42); add("sfx", q - .25, whoosh(.3), .2); add("bgm", q + .05, german(S[7] - .15 - q - .05), .42)
[add("sfx", S[7] + .05 + i * .09, bell(76 + (0, 5, 9, 12)[i], 1, .3), .1, -.5 + .3 * i) for i in range(4)]
add("bgm", S[7] - .1, french(E - .5 - S[7] + .1, 1), .42); add("sfx", E - .52, clunk(), .5); add("bgm", E - .46, french(.46), .5)
