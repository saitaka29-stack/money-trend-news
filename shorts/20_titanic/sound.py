# 効果音の時刻（scene.js の動きに合わせる）。曲はすべて自作
dark([(50, 57, 62, 65), (46, 58, 62, 65), (43, 58, 62, 67), (45, 57, 61, 64)], 72)
for k, (m, d) in enumerate(((74, .55), (77, .4), (76, .45))): strings(.0 + k * .42, m, d, .2)
mute(ph(0, 1), ph(0, 1) + .8); stampS(ph(0, 1) + .25, .95)
st = (PH[1][1][1] - .35) / 8
for k in range(8): add(sfx, ph(1) + .15 + k * st, tone(mid(62 - k * 1), .9, .25, PIANO), .5)
mute(ph(1, 1, 1) - .3, ph(2) - .1); heart(ph(1, 1, 1) - .1)
slide(ph(2, 0) - .1); slide(ph(2, 1) + .02, .25); whoosh(ph(2, 2) - .15, .35); pop(ph(2, 2) + .2, 340, .25)
whoosh(ph(3, 0) - .1, .3, .5); tick(ph(3, 1), .2, 700); whoosh(ph(3, 1) + .42, .5, .2); mute(ph(3, 1, 1) - .1, ph(3, 2) + .5); stampS(ph(3, 2) + .2, 1); boom(ph(3, 2) + .55, .4)
boom(ph(4, 0) - .1, .6); heart(ph(4, 0) + .3, .4)
for k, d in enumerate((0, .3, .75, 1.05)): pop(ph(4, 1) + d, 320 + k * 50, .28)
strings(ph(5, 0) - .1, 65, 1.4, .06); boom(ph(5, 1) - .05, .4); mute(ph(5, 1, 1) - .05, ph(5, 2) + .5); stampS(ph(5, 2), .8)
heart(ph(6, 0) + .1); heart(ph(6, 0) + .8); bell(ph(6, 1) - .05, 62, .25)
for k, (m, d) in enumerate(((74, .6), (77, .5), (76, .5), (74, 1.1))): strings(ph(6, 1) + .85 + k * .5, m, d, .11)
