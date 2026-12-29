# 効果音の時刻（scene.js の動きに合わせる）。曲はすべて自作
dark([(50, 57, 62, 65), (46, 58, 62, 65), (43, 58, 62, 67), (45, 57, 61, 64)], 70)
def creak(t, g=.3): n = int(.6 * R); q = 180 + 90 * np.sin(np.linspace(0, 5, n)); add(sfx, t, np.sign(np.sin(2 * np.pi * np.cumsum(q) / R)) * low(rng.standard_normal(n), 20) * 2 * np.sin(np.pi * np.arange(n) / n), g)
heart(0); heart(.75, .4); mute(ph(0, 1), ph(0, 1) + .5); creak(ph(0, 1) - .05, .5); stampS(ph(0, 1) + .22, .95)
bell(ph(1) - .05, 50, .3); slide(ph(1, 2) - .1); tick(ph(1, 3), .2, 600); boom(ph(1, 3), .4)
[add(sfx, ph(2) + k * .28, nz(.12, .03, 6), .4) for k in range(10)]; pop(ph(2, 3) - .1, 260, .3); stampS(ph(2, 4) + .05, .7)
[add(sfx, ph(2, 4) + k * .07, tone(2100 + 170 * k, .4, .08, ((1, 1), (2.7, .5))), .12) for k in range(7)]
boom(ph(3) - .13, .6); mute(ph(3, 1) - .05, ph(3, 2) - .1); heart(ph(3, 1) + .1); swell(ph(3, 3), .9, .5); mute(ph(3, 3) - .05, ph(3, 3) + .7); boom(ph(3, 3), 1); strings(ph(3, 3), 86, .8, .1); strings(ph(3, 3), 87, .8, .1)
a = ph(4) - .13; st = (ph(4, 1, 1) - a - .25) / 16
for k in range(16): add(sfx, a + .1 + k * st, tone(mid(60 - k * .8), .5, .14, PIANO), .4)
boom(ph(4, 1, 1) - .1, .7)
for k in range(6): add(sfx, ph(4, 2) - .15 + k * .3, nz(.18, .035, 7), .6); add(sfx, ph(4, 2) - .12 + k * .3, tone(95, .2, .05), .5)
whoosh(ph(5) - .15, .4); mute(ph(5, 1) - .1, ph(5, 1) + .5); stampS(ph(5, 1), 1); stampS(ph(5, 2), .8); bell(ph(5, 3) - .1, 50, .35)
[add(sfx, ph(5, 3) + .3 + k * .13, tone(1250 - 120 * (k % 3), .12, .025), .22) for k in range(5)]
pop(ph(6) + .1, 300, .25); [boom(ph(6, 1) - .1 + k * .22, .4) for k in range(5)]; stampS(ph(6, 2) + .05, .7); tick(ph(6, 3), .25, 900)
