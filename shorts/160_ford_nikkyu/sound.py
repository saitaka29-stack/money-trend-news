# 効果音の時刻（scene.js の動きに合わせる）。曲はすべて自作。明るめの行進ふう
def march(chords, bpm=112, g=.17):
    e = 60 / bpm / 2; t = 0; k = 0
    while t < END - .9:
        c = chords[(k // 8) % len(chords)]
        if k % 4 == 0: add(bgm, t, tone(mid(c[0] - 12), .5, .16, PIANO, .004), g * 1.8)
        if k % 4 == 2: add(bgm, t, tone(mid(c[2] - 12), .4, .12, PIANO, .004), g * 1.3)
        if k % 2: [add(bgm, t, tone(mid(m), .3, .07, PIANO), g * .6) for m in c[:3]]; add(bgm, t, nz(.05, .012), g * .5)
        if k % 8 in (0, 3, 6): add(bgm, t, tone(mid(c[(k // 3) % 4] + 12), .5, .16, PIANO), g * .8)
        t += e; k += 1
    [add(bgm, END - .85, tone(mid(m), .85, .4, PIANO), g) for m in (chords[0][0] - 12, *chords[0][:3])]
march([(48, 64, 67, 72), (45, 60, 64, 69), (53, 60, 65, 69), (55, 62, 65, 71)])
def coinS(t, g=.18, f=2100): add(sfx, t, tone(f, .45, .09, ((1, 1), (2.7, .5))), g); add(sfx, t + .06, tone(f * 1.33, .5, .1, ((1, 1), (2.7, .5))), g)
def steps(a, b, g=.25): [add(sfx, t, nz(.08, .02, 8), g * (1 if i % 2 else .7)) for i, t in enumerate(np.arange(a, b, .17))]
boom(0, .6); steps(.1, ph(0, 2) - .2); pop(ph(0, 1), 300, .3); whoosh(ph(0, 2) - .15, .35); stampS(ph(0, 4) - .04, 1); stampS(ph(0, 4) + .08, .7); coinS(ph(0, 4) + .3); coinS(ph(0, 4) + .55)
bell(ph(1) - .05, 60, .25); slide(ph(1, 1) - .1); whoosh(ph(1, 1) + .2, .3, .9); pop(ph(1, 2), 360, .3)
[clank(ph(2) - .13 + .15 + k * .5, .35) for k in range(3)]; tick(ph(2, 1), .3, 800); pop(ph(2, 2) - .05, 420, .3); pop(ph(2, 3), 480, .3); steps(ph(2, 2) + .3, ph(3) - .1, .3); whoosh(ph(2, 4) - .1, .3)
[pop(ph(3) + k * .085, 240 + 11 * k, .15) for k in range(28)]; tick(ph(3, 1), .3, 700); stampS(ph(3, 2) - .05, .95)
pop(ph(4), 300, .25); stampS(ph(4, 1) + .55, .9); [coinS(ph(4, 1) + .75 + k * .18, .15) for k in range(3)]; slide(ph(4, 3) - .1); [tick(ph(4, 3) - .1 + d, .35, 1300) for d in (.25, .5)]; bell(ph(4, 3) + .65, 72, .2)
stampS(ph(5) - .1, .6); whoosh(ph(5, 1) + .4, .3); boom(ph(5, 1) + .5, .4); pop(ph(5, 2), 260, .3); stampS(ph(5, 3) + .1, .9); bell(ph(5, 3) + .2, 76, .2)
[coinS(ph(6) + k * .22, .13, 1700) for k in range(8)]; boom(ph(6, 1), .45); clank(ph(6, 2) - .1, .4); clank(ph(6, 2) + .1, .4); stampS(ph(6, 4) - .05, .8); [coinS(ph(6, 4) + .1 + k * .15, .14) for k in range(4)]
