# 効果音の時刻（scene.js の動きに合わせる）。曲はすべて自作
groove([(48, 60, 64, 67), (45, 60, 64, 69), (41, 60, 65, 69), (43, 59, 65, 67)], 118, .2, [72, 0, 0, 76, 0, 79, 76, 0, 74, 0, 0, 72, 0, 67, 0, 0])
boom(0, .6); coinS(.05, .3); pop(1., 520, .4); coinS(1.05, .2); [coinS(ph(0, 1) + .2 + k * .5, .1) for k in range(3)]
[pop(ph(1) - .08 + k * .05, 300 + 25 * k, .16) for k in range(9)]; stampS(ph(1, 1) - .05, .9); tick(ph(1, 1) + .2, .3, 900)
slide(ph(2) - .13); [tick(ph(2) + .2 + k * .17, .14, 2600) for k in range(6)]; stampS(ph(2, 1) - .05, .8); coinS(ph(2, 1) + .05, .25); pop(ph(2, 1) + .3, 600, .4); stampS(ph(2, 1) + .7, .9)
pop(ph(3) - .03, 240, .35); pop(ph(3) + .12, 620, .35); pop(ph(3, 1) - .05, 260, .35); pop(ph(3, 1) + .4, 560, .35); [tick(ph(3, 1) + k * .24, .2, 800) for k in range(5)]; whoosh(ph(3, 2) - .1); [pop(ph(3, 2) + .6 + k * .1, 500 + 80 * k, .35) for k in range(3)]; ding(ph(3, 2) + .65, .15)
mute(ph(4) - .13, ph(4, 1) - .05); boom(ph(4) - .1, .7); heart(ph(4) + .2); whoosh(ph(4, 1), .35, 1.1); ding(ph(4, 1, .52) - .05, .2); stampS(ph(4, 1, .52) + .1, .8)
[stampS(ph(5) - .13 + k * .36, .35) for k in range(5)]; [add(sfx, ph(5, 1) + k * .11, tone(mid(74 - 2 * k), .4, .1, PIANO), .4) for k in range(9)]; stampS(ph(5, 2) - .05, 1.1); stampS(ph(5, 2) + .07, .9)
slide(ph(6) - .13); boom(ph(6), .6); [tick(ph(6) + .3 + k * .3, .2, 500) for k in range(4)]; stampS(ph(6, 1) - .08, .8); ding(ph(6, 1) + .1, .22); coinS(ph(6, 1) + .1, .2)
