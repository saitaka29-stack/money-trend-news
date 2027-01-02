# 曲も効果音もすべて自作。ひずんだギター風の速いビート。「分裂」の前で止めて、地割れの音で落とす
exec(open(f"{V}/../manga/beat.py").read()); _ = None
SPL = ph(2, 1) + .62; SEE = ph(0, 2) - .08; KICK = ph(5, 0) + .7; LAST = ph(6, 1) - .08
def gtr(f, d=.24): x = saw(f / 2, d, 12) + saw(f * .75, d, 12); return low(np.tanh(x * 2.2), 7) * env(len(x), .13) * .8
beat(140, [40, 40, 36, 38], [[64, _, 64, _, 67, _, 64, _, _, 64, 71, _, 69, _, 67, _], [64, _, 64, _, 67, _, 64, _, _, 64, 74, _, 71, _, 69, _], [60, _, 60, _, 64, _, 60, _, _, 60, 67, _, 64, _, 67, _], [62, _, 62, _, 66, _, 62, _, _, 62, 69, _, 71, _, 74, _]], gtr, kicks=(0, 6, 8, 14), claps=(4, 12), drop=ph(1, 1) - .08, lg=.2)
def zap(t, g=.25): n = int(.3 * R); add(sfx, t, low(np.sign(np.sin(2 * np.pi * np.cumsum(90 + 60 * rng.standard_normal(n)) / R)) * rng.random(n), 3) * env(n, .12), g)
def crack(t, g=.5): [add(sfx, t + d, nz(.2, .03, 4), g * k) for d, k in ((0, 1), (.05, .7), (.12, .9), (.2, .5), (.31, .4))]
def whistle(t, d=.5, g=.12): n = int(d * R); x = np.arange(n) / R; add(sfx, t, np.sin(2 * np.pi * np.cumsum(2500 + 120 * np.sign(np.sin(2 * np.pi * 34 * x))) / R) * np.minimum(1, np.minimum(x / .02, (d - x) / .05)), g)
drop(0, .7); [tick(ph(0, 1) + k * .16, .2, 1300) for k in range(3)]; mute(SEE - .1, SEE + .45); scratch(SEE - .05, .4); stampS(SEE, .8)
heart(ph(1) - .05, .8); rise(ph(1, 1) - .08, .4, .25); mute(ph(1, 1) - .25, ph(1, 1) - .08); drop(ph(1, 1) - .08, 1.); [zap(ph(1, 1) + .1 + k * .3, .2) for k in range(4)]
ding(ph(2) - .05, .2); mute(ph(2, 1) - .1, SPL); crack(ph(2, 1) + .05, .3); crack(ph(2, 1) + .35, .4); drop(SPL, 1.3); crack(SPL, .8); stampS(SPL, .9)
slide(ph(3) - .13); stampS(ph(3) + .12, .8); slide(ph(3, 1) - .1); stampS(ph(3, 1) + .15, .9)
stampS(ph(4) + .12, .9); stampS(ph(4) + .42, 1.); whoosh(ph(4, 1) - .1, .4); [zap(ph(4, 1) + .1 + k * .45, .18) for k in range(3)]; drop(ph(4, 1) - .1, .8)
whistle(ph(5) - .05, .35); quiet(KICK, .2); boom(KICK, 1.1); stampS(KICK, .8); cheer(KICK + .25, 1.2, .3); drop(ph(5, 1) - .08, .8); cheer(ph(5, 1), 1.5, .3)
zap(ph(6) - .05, .3); quiet(LAST, .28); drop(LAST, 1.15); ching(LAST + .1, .25); cheer(LAST + .3, END - LAST - .4, .22)
