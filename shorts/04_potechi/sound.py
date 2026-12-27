A = S[1] + D[1] + .12; B = S[3] + D[3] + .62; base = munch(3)
# つかみ：耳元でサクッ
add("sfx", .02, reverb(wide(bright(bite(11, .5, 220))), .5, .12), .85); add("sfx", .02, impact(.7), .28)
add("sfx", .82, whoosh(.3), .16)
add("sfx", .8 + .3, muffled(bite(3)), .5, -.5); add("sfx", .8 + .5, bright(bite(3)), .24, .5)
# 聴き比べ：同じ音 base の高音だけを変える
add("sfx", A, wide(muffled(base)), 1.15); add("sfx", B, reverb(wide(bright(base)), .4, .08), .85); add("sfx", B, impact(1.), .34)
for i in range(3): add("sfx", S[2] + .15 + i * .3, pluck(55 - i * 3, .5, .16), .3)
n = 14; a = S[3] + D[3] * .35; [add("sfx", a + i * D[3] * .6 / n, popn(300 * 1.09 ** i), .1 + .006 * i) for i in range(n)]
[add("sfx", S[4] + i * .16, bell(84 + (0, 4, 7, 12)[i], .8, .2), .08, (-.6, .6, -.3, .4)[i]) for i in range(4)]
add("sfx", S[5] - .1, whoosh(.3), .15); [add("sfx", S[5] + .5 + i * .45, click(), .12, -.4) for i in range(3)]; add("sfx", S[5] + .9, bite(21, .25), .22, .3)
add("sfx", S[6] + D[6] * .45, bright(bite(22, .35)), .3); add("sfx", S[6] + D[6] * .6, bright(bite(23, .35)), .32)
add("sfx", S[7] - .02, reverb(tada(), 1.2, .3), .34); add("sfx", S[7] + .5, crowd(2.4), .17)
add("sfx", S[8] + D[8] * .36, popn(500), .22, -.5); e = S[8] + D[8] * .67; add("sfx", e, impact(.7), .32); add("sfx", e, reverb(bell(88, 1, .3), 1, .4), .12)
[add("sfx", S[9] + .25 + i * .14, bell(72 + (0, 2, 4, 7, 9)[i], .6, .15), .13, -.7 + .35 * i) for i in range(5)]
[add("sfx", S[10] + D[10] * .4 + i * .17, bright(bite(30 + i, .16, 60, .4)), .2, (-1) ** i * .3) for i in range(5)]
add("sfx", E - .42, whoosh(.42, 300, 3000), .2)
# 曲：ドラムの一部が本物の「かじる音」になっているビート
bars = round((E - .85) / 2.14); bar = (E - .85) / bars; s16 = bar / 16; G = Song(E - .85); cr = [bright(bite(40 + i, .12, 45, .3)) for i in range(4)]; big = bright(bite(50, .25, 100))
ch = [(45, (57, 60, 64, 67)), (50, (57, 60, 62, 66)), (41, (57, 60, 64, 65)), (40, (56, 59, 62, 64))]; bl = [0, None, None, 0, None, None, 12, None, 0, None, 7, None, None, 10, 12, None]
for b in range(bars):
    r, c = ch[b % 4]; t0 = b * bar
    for k in range(16):
        t = t0 + k * s16 + (s16 * .14 if k % 2 else 0)
        if k in (0, 7, 10): G.n(t, kick(), .8)
        if k in (4, 12): G.n(t, big, .34, .05); G.n(t, snare(), .3)
        if k % 2 == 0: G.n(t, cr[(k // 2 + b) % 4], .15 if k % 4 else .1, .35)
        if k % 4 == 2: G.n(t, hat(k == 14), .13, -.3)
        if bl[k] is not None: G.n(t, bass(r + bl[k] - (12 if r > 45 else 0), s16 * 1.7), .55)
        if k in (3, 6, 11): [G.n(t, epiano(m, .28), .13, -.35 + .2 * i) for i, m in enumerate(c)]
        if b % 2 and k in (0, 2, 3, 6, 8, 11): G.n(t, pluck(c[(k * 7 + b) % 4] + 24), .1, .5)
g = G.out(.1); u = .85 + np.arange(len(g)) / R; K = [(0, 1), (S[1] - .2, 1), (S[1] - .05, .22), (S[2] - .2, .22), (S[2], .4), (S[3] + .1, .5), (S[3] + D[3], .8), (S[3] + D[3] + .03, 0), (S[4] - .35, 0), (S[4] - .3, 1), (E - .1, 1), (E, .3)]
add("bgm", .85, g * np.interp(u, *zip(*K))[:, None], .3)
