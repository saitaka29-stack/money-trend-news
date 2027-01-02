# 黒電話の「ジリリリ」がリズムになる。思い出で音楽がオルゴールに変わり、戻す発表の前で全部止まる
exec(open("common/beat.py").read()); B = 13; _ = None; MUSIC = ()
def s_ringing(t, n=6, g=1.): [add(sfx, t + k * .11, b_ring(), g) for k in range(n)]
def s_fizz(t, g=.3): add(sfx, t, noise(.06, .02), g * 1.6); add(sfx, t + .05, noise(.9, .3), g * .5)
def music():
    ba = [40, _, 40, 52, _, 40, _, 52, 40, _, 40, 52, _, 43, 45, 47] + [40, _, 40, 52, _, 40, _, 52, 36, _, 36, 48, 38, _, 38, 50]
    le = [76, _, _, 79, _, _, 76, _, 83, _, 81, _, 79, _, 76, _] + [76, _, _, 79, _, _, 76, _, 74, _, 76, _, 71, _, _, _]
    P = dict(bass=ba, lead=le, pluck=[m and m - 12 for m in le], kick=X4, clap=BACK, hat=[1] * 16, open=OFF, ring=[1, 1, 1, 1, 0, 0, 0, 0, 1, 1, 1, 1, 0, 0, 0, 0] + [1, 1, 1, 0, 1, 1, 1, 0, 1, 1, 1, 1, 1, 1, 0, 0],
        bell=[76, _, _, _, 83, _, _, _, 79, _, _, _, 88, _, 86, _] + [72, _, _, _, 79, _, _, _, 76, _, _, _, 84, _, 83, _]); full = "ring bass kick clap hat open lead"
    return song(B, P, [(0, full), (at(1) - .1, "bass kick clap hat open pluck lead"), (at(1, 2) - .05, "hat"), (at(1, 2) + .24, "bass kick clap hat open lead"), (at(2) - .1, "bass kick clap hat pluck"), (at(3, 0) - .1, "bass kick clap hat open pluck lead"), (at(3, 0) + .95, ""), (at(3, 1) - .08, full),
        (at(4) - .1, "bell"), (at(5) - .1, "hat kick"), (at(5, 1) - .05, ""), (at(5, 1) + .69, "bass kick clap hat open lead"), (at(6) - .1, "bass kick pluck hat"), (at(6, 1), ""), (at(6, 2) - .06, "bass kick clap hat open lead")])
def sound():
    s_don(.02, .8); s_ringing(.05, 7, .9); [s_ringing(at(0, 1) + k * .7, 4, .5) for k in range(3)]; s_don(at(0, 1) + 1.3, .7)
    s_page(at(1)); s_tada(at(1) + .1, .08); s_page(at(1, 1)); h = at(1, 2) + .24; s_fizz(h, .5); s_don(h, .8); s_ok(h + .3)
    s_page(at(2)); [s_tick(at(2) + .1 + k * .08, .2) for k in range(14)]; s_slide(at(2, 1), 300, 1100, .6, .18); s_don(at(2, 1) + .67, .7); s_tada(at(2, 1) + .7)
    s_page(at(3)); s_fizz(at(3) + .1); [s_ringing(at(3, 1) - .08 + k * .36, 3, .7) for k in range(5)]; s_don(at(3, 1) + .67, .9)
    s_page(at(4), .3); s_pop(at(4, 1), 380, .2); [s_crack(at(4, 2) - .06 + k * .25, .2) for k in range(3)]
    [s_tick(at(5) + k * .07, .25) for k in range(11)]; s_thud(at(5) + .75); h = at(5, 1) + .69; s_don(h, .9); s_fizz(h + .05, .4); s_tada(h + .1)
    s_page(at(6)); s_ng(at(6, 1), .35); s_don(at(6, 2) + .04, .8); s_ok(at(6, 2) + .5, .2); s_don(END - .75, .7); s_ringing(END - .7, 5, .8)
