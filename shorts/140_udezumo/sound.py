# 効果音の時刻（scene.js の動きに合わせる）。曲はすべて自作
groove([(45, 60, 64, 69), (41, 60, 65, 69), (43, 59, 62, 67), (40, 59, 64, 68)], 126, .2, [69, 0, 72, 69, 0, 76, 74, 0, 72, 0, 69, 72, 0, 74, 72, 0])
boom(0, .8); cheer(0, 2.6, .18); stampS(ph(0, 1), .5)
whoosh(ph(1) - .1, .4, .8); slide(ph(1, 1) - .1); slide(ph(1, 1) + .7); stampS(ph(1, 2) - .02 + .1, .9)
clank(ph(2) + .29, .4); boom(ph(2) + .29, 1.); [tick(ph(2, 1) - .05 + k * .07, .22, 1500 + 60 * k) for k in range(12)]; coinS(ph(2, 1) + .75, .25); [stampS(ph(2, 2) - .1 + k * .38, .45) for k in range(4)]
slide(ph(3) - .13); slide(ph(3) - .03); [add(sfx, ph(3) + .3 + k * .13, nz(.06, .012, 2), .4) for k in range(7)]; cheer(ph(3, 2) - .1, 2.6, .35); bell(ph(3, 3) - .08, 79, .35); bell(ph(3, 3) + .12, 79, .3)
[heart(ph(4) + k * .5, .6) for k in range(2)]; mute(ph(4) - .1, ph(4, 1) + .12); swell(ph(4, 1) + .12, .9, .3); stampS(ph(4, 1) + .12, 1.3); cheer(ph(4, 1) + .2, 1.5, .4); stampS(ph(4, 1) + .62, .6)
[tick(ph(5) + k * .2, .25, 600) for k in range(4)]; pop(ph(5, 2) - .05, 420, .4); ding(ph(5, 2) + .5, .2); cheer(ph(5, 2) + .5, 1.6, .15)
slide(ph(6) - .13); slide(ph(6) + .02); [tick(ph(6, 1) + .4 + k * .06, .2, 2000 - 70 * k) for k in range(12)]; coinS(ph(6, 1) + 1.15, .2); stampS(ph(6, 2) - .1, .8); ding(ph(6, 2) + .1, .2); cheer(ph(6, 2), END - ph(6, 2) - .1, .15)
