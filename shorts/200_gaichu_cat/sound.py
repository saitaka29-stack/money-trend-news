# ネコの「ニャ」がメロディ、キーボードの「カタカタ」がリズム。「中国から」でいったん無音
exec(open("common/beat.py").read()); B = 13; _ = None; MUSIC = (); BK["ring"] = b_meow; BK["hat"] = lambda: b_key() * .55
def s_type(t, n=8, d=.085): [add(sfx, t + k * d, b_key(), .7) for k in range(n)]
def s_meow(t, m=76, d=.55, g=.5): add(sfx, t, b_meow(m, d, g))
def music():
    ca = [72, _, 72, 76, _, 72, 79, _, 76, _, 72, _, 74, _, _, _] + [71, _, 71, 74, _, 71, 77, _, 76, _, 74, _, 72, _, _, _]
    ba = [36, _, _, 48, _, 36, _, 43, 45, _, _, 57, _, 45, _, 43] + [41, _, _, 53, _, 41, _, 41, 43, _, _, 55, 43, _, 47, _]
    P = dict(ring=ca, bass=ba, pluck=[60, _, 67, _, 64, _, 67, _, 57, _, 64, _, 60, _, 64, _] + [57, _, 65, _, 60, _, 65, _, 59, _, 67, _, 62, _, 67, _], kick=X4, clap=BACK, snap=BACK, hat=[1, 1, 0, 1, 1, 0, 1, 1, 0, 1, 1, 0, 1, 1, 1, 1], open=OFF)
    full = "ring bass kick clap hat open"
    return song(B, P, [(0, full), (at(1) - .1, "bass snap hat pluck"), (at(1, 2) - .04, ""), (at(1, 2) + .42, "bass kick clap hat open pluck"), (at(2) - .1, "hat bass snap"), (at(2, 1) - .05, full), (at(3) - .1, "bass snap pluck hat"), (at(3, 2) - .05, "bass snap"), (at(4) - .1, "bass kick clap hat pluck"), (at(4, 2) - .05, full),
        (at(5) - .1, "bass kick clap hat open pluck"), (at(6) - .1, "bass snap hat"), (at(6, 1) - .05, ""), (at(6, 2) - .1, "bass kick clap hat open pluck"), (at(6, 3) - .05, full)])
def sound():
    s_don(.02, .75); s_meow(.12, 79, .45, .4); s_page(at(0, 1)); s_type(at(0, 1), 9); s_pop(at(0, 2)); s_meow(at(0, 2) + .05, 76, .7, .6)
    s_page(at(1)); s_page(at(1, 1)); h = at(1, 2) + .39; s_don(h, .95); s_ng(h + .05, .22); s_page(at(2)); s_gaan(at(2) + .05, .2); s_don(at(2, 1) + .04, .6); s_ok(at(2, 1) + .15)
    s_page(at(3)); s_whoosh(at(3, 1), .7, .8); s_slide(at(3, 1), 400, 1200, .7, .1); s_page(at(3, 2), .3); s_page(at(4)); s_whoosh(at(4, 1) + .2, .5, .6); s_thud(at(4, 1) + .3); [s_ok(at(4, 2) + .12 + k * .2, .07) for k in range(4)]
    s_page(at(5)); s_ok(at(5) + .2); s_page(at(5, 1)); s_tada(at(5, 1) + .05); s_laugh(at(5, 2) + .1, 5, .1); s_page(at(6)); s_don(at(6, 1) + .02, .9); s_meow(at(6, 1) + .1, 79, .5, .5)
    [s_ok(at(6, 2) + .04 + k * .28, .15) for k in range(3)]; s_don(at(6, 3) + .1, .6); s_tada(at(6, 3) + .15); s_don(END - .75, .6); s_meow(END - .62, 76, .5, .45)
