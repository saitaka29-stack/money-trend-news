# 忍び足のベース＋指パッチン。新聞で太鼓が加わり、消えた壁で無音、行列で全部のせ
exec(open("common/beat.py").read()); B = 13; _ = None; MUSIC = ()
def music():
    P = dict(bass=[45, _, _, 45, _, _, 48, _, 50, _, 51, _, 52, _, _, _] + [45, _, _, 45, _, _, 48, _, 52, _, 51, _, 50, _, 48, _],
        snap=BACK, kick=X4, clap=BACK, hat=HATS, open=OFF, pluck=[_, _, 69, _, _, 72, _, _, _, _, 76, _, 75, _, _, _] + [_, _, 69, _, _, 72, _, _, 76, _, 75, _, 74, _, 72, _],
        lead=[81, _, 81, 84, _, 81, _, _, 86, _, 87, _, 88, _, _, _] + [81, _, 81, 84, _, 81, _, _, 88, _, 87, _, 86, _, 84, _])
    full = "bass kick clap hat open pluck lead"
    return song(B, P, [(0, full), (at(0, 1), full), (at(1) - .1, "bass snap pluck"), (at(1, 2) + .42, ""), (at(2) - .1, "bass snap"), (at(3) - .1, "bass kick snap pluck"), (at(3, 1), "bass kick clap hat pluck"),
        (at(4) - .1, ""), (at(4, 2), full), (at(5) - .1, "bass kick snap hat pluck"), (at(5, 1), full), (at(6) - .1, "bass snap"), (at(6, 1), "bass kick clap hat"), (at(6, 2), full)])
def sound():
    s_don(.02, .8); s_ng(.45, .2); s_page(at(0, 1)); s_slide(at(0, 1) + .1, 300, 900, .5, .12)
    s_page(at(1)); s_page(at(1, 1)); s_tada(at(1, 1) + .25, .08); h = at(1, 2) - .08 + .55; s_whoosh(h - .4, .5, .4); s_don(h, .7); s_whoosh(h + .1, .6, .4); s_gaan(h + .5, .3)
    for k in range(4): s_thud(at(2) + k * .18, .16)
    s_page(at(2, 1)); s_don(at(2, 1) - .05 + 1.02, .6)
    b = (at(3, 1) - at(3) + .06) / 5
    for i in range(4): s_don(at(3) + .1 + i * b, .5); s_tick(at(3) + .1 + i * b, .3)
    for k in range(4): s_pop(at(3, 1) - .1 + k * .4, 400 + 130 * k, .3)
    s_clang(at(4) + .02, .1); s_run(at(4, 1) + .3, at(4, 2)); s_don(at(4, 2), .7); s_run(at(4, 2), at(4, 2) + 1.7)
    s_page(at(5)); s_whoosh(at(5) + .4, .5, .4); s_thud(at(5) + .85); s_tada(at(5) + .88); s_don(at(5, 1) - .05, .6); [s_crack(at(5, 1) + .3 + k * .4, .12) for k in range(4)]
    s_gaan(at(6), .22); s_don(at(6, 1), .6); s_page(at(6, 2)); s_tada(at(6, 2) + .1); s_don(END - .75, .7)
