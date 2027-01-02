# 「タタタ、ッターン！」という入力音が決めフレーズ。犯人の発表の前は無音
exec(open("common/beat.py").read()); B = 15; _ = None; MUSIC = (); BK["ring"] = b_enter; BK["hat"] = lambda: b_key() * .8
def s_type(t, n=8, d=.085): [add(sfx, t + k * d, b_key(), .8) for k in range(n)]
def s_enter(t, m=79, g=.8): add(sfx, t, b_enter(m), g)
def music():
    en = [_, _, _, _, 76, _, _, _, _, _, _, _, 79, _, _, _] + [_, _, _, _, 74, _, _, _, _, _, _, _, 83, _, 84, _]
    le = [64, 64, 67, _, 76, _, _, _, 64, 64, 67, _, 79, _, 76, _] + [62, 62, 67, _, 74, _, _, _, 62, 62, 65, _, 83, _, 84, _]
    ba = [45, _, 45, _, _, 45, _, 57, 41, _, 41, _, _, 41, _, 53] + [43, _, 43, _, _, 43, _, 55, 40, _, 40, _, _, 40, 43, 44]
    P = dict(ring=en, lead=le, pluck=[m and m - 12 for m in le], bass=ba, kick=X4, clap=BACK, hat=[1, 1, 1, 0, 0, 0, 1, 0] * 2, open=OFF); full = "ring lead bass kick clap hat open"
    return song(B, P, [(0, full), (at(0, 1) - .05, "bass kick hat pluck"), (at(0, 2) - .05, ""), (at(0, 3) + .5, full), (at(1) - .1, "bass kick hat"), (at(1, 1) - .05, "bass kick clap hat pluck"), (at(1, 2) - .02, ""), (at(1, 2) + .2, "bass kick clap open"), (at(2) - .1, "pluck hat"), (at(2, 1) - .05, "bass kick hat"),
        (at(3) - .1, "bass hat pluck"), (at(3, 1) - .05, "bass kick clap hat open pluck"), (at(4) - .1, "bass kick hat"), (at(4, 2) - .02, ""), (at(4, 2) + .5, full), (at(5) - .1, "bass kick clap hat pluck"), (at(5, 2) - .05, full), (at(6) - .1, "bass kick hat"), (at(6, 1) - .05, "bass"), (at(6, 2) - .05, "bass kick clap hat pluck"), (at(6, 3) - .05, full)])
def sound():
    s_type(.05, 5); s_enter(.5, 84); s_don(.53, .8); s_page(at(0, 1)); s_page(at(0, 2), .3); h = at(0, 3) + .49; s_don(h, .95); s_enter(h, 79)
    s_page(at(1)); s_type(at(1) - .05, 7, .16); s_enter(at(1, 1) - .06, 84); s_slide(at(1, 1), 700, 1400, .2, .12); h = at(1, 2) + .07; s_don(h, .95); s_gaan(h, .35)
    s_page(at(2)); s_page(at(2, 1)); s_ng(at(2, 1) + .28, .3); s_page(at(3)); [s_page(at(3, 1) + k * .1, .25) for k in range(5)]; s_ng(at(3, 1) + .8, .25); s_thud(at(3, 2) + .1)
    s_page(at(4)); s_thud(at(4) + .05); s_ng(at(4, 1) + .1, .3); h = at(4, 2) + .5; s_don(h, .8); s_tada(h + .05); s_enter(h, 84)
    s_page(at(5)); [s_page(at(5) + .15 + k * .14, .2) for k in range(3)]; [s_tick(at(5, 1) + k * .05, .25) for k in range(11)]; s_don(at(5, 1) + .5, .6); s_tada(at(5, 2), .12)
    s_don(at(6) + .03, .6); s_page(at(6, 1)); [s_thud(at(6, 1) + k * .15, .4) for k in range(5)]; s_whoosh(at(6, 2) + .35, .5, .4); s_enter(at(6, 2) + .74, 84, 1.); s_ok(at(6, 2) + .8); s_don(at(6, 3) + .1, .6); s_tada(at(6, 3) + .15); s_type(END - .72, 4); s_enter(END - .36, 84)
