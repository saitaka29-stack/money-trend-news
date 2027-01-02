# 効果音の時刻（scene.js の動きに合わせる）。曲はすべて自作
dark([(50, 62, 65, 69), (46, 62, 65, 70), (53, 60, 65, 69), (48, 60, 64, 67)], 88)
boom(0, .6); pop(.2, 300, .35); whoosh(ph(0, 1) - .1, .35); stampS(ph(0, 1) + .25, .7); stampS(ph(0, 2) - .08, 1)
bell(ph(1) - .05, 50, .35); heart(ph(1, 1)); heart(ph(1, 1) + .6)
for k in range(8): add(sfx, ph(1, 2) + k * .08, tone(mid(81 - 2 * k), .5, .12, PIANO), .22)
pop(ph(2), 260, .35); stampS(ph(2, 1) - .05, .7); clank(ph(2, 1), .3)
[add(sfx, t, nz(.05, .014, 2), .16) for t in np.arange(ph(3) + .05, ph(3, 2) - .1, .11)]; swell(ph(3, 3) - .08, .7, .3); stampS(ph(3, 3) - .06, 1); [tick(ph(3, 3) + k * .05, .18, 1500) for k in range(10)]; bell(ph(3, 3) + .45, 57, .3)
whoosh(ph(4) - .1, .3); [tick(ph(4, 1) + k * .07, .25, 1100) for k in range(5)]
for k, m in enumerate((64, 60, 57)): add(sfx, ph(4, 2) + k * .25, tone(mid(m), .6, .2, PIANO), .35)
swell(ph(5, 1) - .1, .8, .25)
for k in range(12): add(sfx, ph(5, 1) + k * .1, tone(mid([62, 65, 69, 72, 74, 77, 81, 84, 86, 89, 93, 96][k]), .6, .18, PIANO), .22); pop(ph(5, 1) + k * .1, 300 + 30 * k, .12)
stampS(ph(5, 2) - .05, .9); bell(ph(5, 2) + .05, 74, .25); tick(ph(5, 2) + .35, .3, 900)
pop(ph(6), 280, .25); slide(ph(6, 1) - .05); pop(ph(6, 1) + .15, 520, .35); whoosh(ph(6, 2) - .2, .4); boom(ph(6, 2) - .1, .5); stampS(ph(6, 3, .45), 1); bell(ph(6, 3, .45) + .1, 62, .3)
