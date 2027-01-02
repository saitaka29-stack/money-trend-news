def chord(t, ns, g=.3, d=.9, st=.016): [add(sfx, t + k * st, pluck(110 * 2 ** (n / 12), d), g) for k, n in enumerate(ns)]
G_, C_, D_ = (-2, 2, 5, 10, 14, 22), (3, 7, 10, 15, 19), (5, 12, 17, 21)
def s_baki(t, g=1.): add(sfx, t, noise(.3, .03), g); add(sfx, t + .05, noise(.25, .05, 2), g * .8); s_don(t, 1.); chord(t + .03, (-5, 1, 6, 11, 13, 20), .5, .7, .004)
def MUSIC(): return beat_bgm([0, 0, 5, 7, 0, 5, 7, 0], [(0, 7, 1), (.5, 4, .5), (.75, 7, .5), (1, 9, 1), (1.5, 7, .5), (2, 4, 1), (2.5, 0, .5), (3, 2, .5), (3.5, 4, 1), (4, 7, 1), (4.5, 4, .5), (4.75, 7, .5), (5, 12, 1), (5.5, 9, .5), (6, 7, 1), (6.5, 4, .5), (7, 2, 1.2)], lambda f, d: pluck(f, max(.3, d)), 43, .26, drop=(7,))
def sound():
    s_baki(.03); s_tick(at(0, 1) - .1, .1); s_gaan(at(0, 2) + .1, .16); s_don(at(0, 2) + .8)
    s_page(at(1)); s_slide(at(1) + .2, 400, 1100, .5); s_thud(at(1) + 1.0, .8); s_page(at(1, 1)); chord(at(1, 1) + .1, (-5, 1, 6, 13), .28)
    s_page(at(2)); s_don(at(2, 1) + .1, .6); s_page(at(2, 2)); s_ng(at(2, 3)); s_don(at(2, 3), .5)
    s_page(at(3)); [s_tick(at(3) + .15 + k * .16, .3) for k in range(10)]; s_whoosh(at(3) + .5); s_whoosh(at(3) + 1.2); s_page(at(3, 1)); chord(at(3, 1) + .85, G_, .22)
    s_page(at(3, 2)); b = .28; [chord(at(3, 2) + k * b, c, .26, .5) for k, c in enumerate((G_, G_, C_, C_, D_, D_, G_, G_))]
    s_page(at(4)); [s_tick(at(4) + k * .06, .2) for k in range(18)]; s_slide(at(4), 300, 1800, 1.1, .16); s_don(at(4, 1) + .85, 1.); s_crack(at(4, 1) + .85); s_tada(at(4, 1) + .9)
    s_page(at(5)); s_run(at(5) + .1, at(5, 1) - .2); s_don(at(5, 1) + .05); s_ng(at(5, 1) + .2)
    s_page(at(6)); s_pop(at(6) + .2); s_page(at(6, 1)); add(sfx, at(6, 1) + .55, noise(.8, .3, 5), .5); s_ok(at(6, 1) + .9); s_don(at(6, 2)); s_tada(at(6, 2) + .1); s_baki(END - .74, .8)
