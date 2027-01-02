# 効果音の時刻（scene.js の動きに合わせる）。曲はすべて自作。はずむコミカルなビート
exec(open(f"{V}/../manga/beat.py").read()); _ = None
beat(118, [36, 33, 29, 31], [[72, _, _, 76, _, _, 79, _, _, 76, _, 72, 74, _, _, _], [69, _, _, 72, _, _, 76, _, _, 72, _, 69, 71, _, _, _], [65, _, _, 69, _, _, 72, _, _, 69, _, 65, 67, _, _, _], [67, _, _, 71, _, _, 74, _, 77, _, 76, _, 74, _, 71, _]], pluck, kicks=(0, 3, 8, 11), claps=(4, 12), drop=ph(0, 1) - .06, lg=.34, swing=.3)
def coko(t, g=.2): [add(sfx, t + d, low(saw(f, .09 if i < 2 else .22), 6) * env(len(saw(f, .09 if i < 2 else .22)), .06), g) for i, (d, f) in enumerate(((0, 520), (.11, 560), (.24, 840)))]
def honk(t, g=.16): [add(sfx, t + d, low(saw(392, .13) + saw(494, .13), 8) * .5, g) for d in (0, .18)]
boing(.05, 160, .4); quiet(ph(0, 1) - .06, .22); drop(ph(0, 1) - .06); wah(ph(0, 1) + .25, (58, 57, 56, 55), .15, .15); [pop(ph(0, 1) + .6 + k * .2, 300 - 40 * k, .15) for k in range(3)]
[bell(ph(1) + k * .3, m, .28) for k, m in enumerate((64, 60, 62, 55))]; slide(ph(1, 1) - .08); [pop(ph(1, 1) + k * .09, 300 + 60 * k, .18) for k in range(4)]; scratch(ph(1, 2) - .08, .4); pop(ph(1, 2), 500); stampS(ph(1, 2) + .25, .9)
[pop(ph(2) - .05 + k * .05, 260 + 22 * k, .12) for k in range(20)]; quiet(ph(2, 1) - .1, .2); [clank(ph(2, 1) - .1 + k * .06, .22) for k in range(15)]; boom(ph(2, 1) - .05, .8); stampS(ph(2, 1) + .85, .8)
boing(ph(3) - .05, 220, .3); coko(ph(3) + .1, .2); mute(ph(3, 1) - .2, ph(3, 1) - .05); [coko(ph(3, 1) + k * .17, .2) for k in range(6)]; stampS(ph(3, 1, .62), 1.1)
slide(ph(4) - .13); honk(ph(4) + .1); whoosh(ph(4, 0, .45), .6, .5); slide(ph(4, 0, .45)); shimmer(ph(4, 0, .45) + .1, .08, 6); scratch(ph(4, 1) - .15, .45); [pop(ph(4, 1) + .05 + k * .14, 420 + 90 * k, .22) for k in range(3)]; stampS(ph(4, 1, .45), 1.); honk(ph(4, 1, .45) + .35, .1)
heart(ph(5), .7); rise(ph(5, 1) + .15, .35, .25); whoosh(ph(5, 1) - .05, .5, .3); stampS(ph(5, 1) + .2, 1.); slide(ph(5, 2) - .08); boing(ph(5, 2) + .05, 140, .3); wah(ph(5, 2) + .5, (60, 57), .1, .22)
slide(ph(6) - .13); stampS(ph(6) + .32, .8); slide(ph(6, 1) - .06); pop(ph(6, 1) + .05, 500); quiet(ph(6, 2) - .04, .2); drop(ph(6, 2) - .04, .9); [pop(ph(6, 2) + k * .035, 300 + 40 * k, .14) for k in range(15)]; ching(ph(6, 2) + .15, .25)
