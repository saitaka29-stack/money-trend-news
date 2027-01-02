# 忍び足の曲（自作）。法廷で無音 → 木づちの「カンッ！」で戻る
groove([(50, 62, 65, 69), (50, 62, 65, 69), (46, 62, 65, 70), (45, 61, 64, 69)], 118, .24, [74, 0, 77, 0, 81, 80, 0, 77, 0, 74, 0, 73, 74, 0, 0, 0])
G0 = ph(4, 2) + .12
mute(0, .5); whoosh(0, .5, .25); stampS(.28, 1.5); boom(.28, 1.); whoosh(.55, .25)
[tick(ph(0, 1) - .05 + k * .085 + .02 * (k % 3), .3, 1500 + 350 * (k % 4)) for k in range(18)]
[(stampS(t, .55 + .2 * i), ding(t + .03, .12)) for i, t in enumerate((ph(1, 0) + .42, ph(1, 1) + .12, ph(1, 2) + .65))]; slide(ph(1) - .13)
whoosh(ph(2) - .1, .55, .7); [stampS(ph(2, 1) - .1 + .066 + k * .19, .42) for k in range(4)]; swell(ph(2, 2), .3, .2); stampS(ph(2, 2) - .02, .7); ding(ph(2, 2) + .05, .3); coinS(ph(2, 2) + .3, .25)
mute(ph(3) - .13, ph(3, 1)); bell(ph(3) - .05, 50, .5); stampS(ph(3, 2) - .05, 1.); clank(ph(3, 3) + .1, .5); boom(ph(3, 3) + .1, 1.)
mute(ph(4) - .13, G0); [heart(ph(4) + k * .55, .7) for k in range(3)]; swell(G0, .6, .3); stampS(G0, 1.3); clank(G0, .7); cheer(G0 + .1, 1.2, .35)
[tick(ph(5, 1) + .2 + k * .06, .25, 2100 - 80 * k) for k in range(12)]; coinS(ph(5, 1) + .92, .3); stampS(ph(5, 1) + .9, .6); slide(ph(5) - .13)
pop(ph(6), 300, .3); stampS(ph(6, 1) - .08, 1.1); whoosh(ph(6, 2) - .1, .35); stampS(ph(6, 2) + .04, .7); ding(ph(6, 3), .28)
