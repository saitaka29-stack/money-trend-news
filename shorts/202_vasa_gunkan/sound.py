# 30人の足音「ドドドド」が太鼓のビート。沈む場面の前は無音、最後に「ポチャン」。沈む所では明るい曲を鳴らさない
exec(open("common/beat.py").read()); B = 14; _ = None; MUSIC = (); BK["ring"] = b_step
def s_steps(t, t2, g=.9): [add(sfx, x + rng.random() * .02, b_step(), g * (.6 + .4 * rng.random())) for x in np.arange(t, t2, .075)]
def s_wave(t, d=1.2, g=.5): n = int(d * R); add(sfx, t, np.convolve(rng.standard_normal(n), np.ones(40) / 40, "same") * np.sin(np.pi * np.arange(n) / n) * 2.4, g)
def s_drop(t, g=.4): s_slide(t, 900, 260, .09, g); s_slide(t + .1, 420, 1150, .13, g * .8)
def s_creak(t, g=.25): n = int(.7 * R); f = 120 + 60 * np.sin(np.pi * np.arange(n) / n); add(sfx, t, np.sign(np.sin(2 * np.pi * np.cumsum(f) / R)) * np.sin(np.pi * np.arange(n) / n) * (.5 + .5 * rng.random(n)), g * .4)
def music():
    le = [62, _, 62, 65, _, 69, _, 69, 67, _, 65, _, 67, _, 69, _] + [60, _, 60, 64, _, 67, _, 67, 65, _, 64, _, 60, _, 64, _]
    le += [62, _, 62, 65, _, 69, _, 69, 72, _, 74, _, 72, _, 69, _] + [67, _, 65, _, 64, _, 60, _, 62, _, _, _, 62, _, _, _]; le = [m and m + 12 for m in le]
    ba = [38, _, _, 38, _, _, 50, _, 38, _, _, 38, 45, _, 50, _] + [36, _, _, 36, _, _, 48, _, 36, _, _, 36, 43, _, 48, _] + [38, _, _, 38, _, _, 50, _, 46, _, _, 46, 41, _, 53, _] + [43, _, _, 43, 45, _, _, 45, 38, _, _, 38, 50, _, 38, _]
    P = dict(lead=le, pluck=le, bass=ba, ring=[1, 0, 1, 1, 1, 0, 1, 0, 1, 1, 0, 1, 1, 0, 1, 1], kick=X4, clap=BACK, hat=HATS, open=OFF, bell=[m if i % 4 == 0 else _ for i, m in enumerate(le)]); full = "lead bass ring kick clap open"
    return song(B, P, [(0, full), (at(0, 2) - .05, "bass ring"), (at(0, 2) + 1.3, ""), (at(1) - .12, "bass pluck hat"), (at(1, 2) - .05, full), (at(2) - .1, "bass pluck hat"), (at(2, 1) - .05, "ring kick bass"), (at(2, 2) - .05, "ring bass hat"), (at(3) - .1, "ring bass"), (at(3, 1) - .04, ""), (at(3, 1) + .5, "ring bass kick clap"),
        (at(4) - .1, "bass pluck hat"), (at(4, 1) - .05, "ring kick clap bass"), (at(5) - .1, "bass pluck"), (at(5, 1) - .05, "ring bass"), (at(5, 1) + .75, ""), (at(6) - .1, "bass hat"), (at(6, 1) - .05, "bass"), (at(6, 2) - .05, "bass kick hat pluck"), (at(6, 2) + .6, ""), (at(6, 2) + .82, full)])
def sound():
    s_don(.02, .85); s_wave(.05, 1.6); s_creak(.3); s_page(at(0, 1)); s_tada(at(0, 1) + .05, .1); s_wave(at(0, 2), 1.5, .6); s_drop(at(0, 2) + 1.45); s_don(at(0, 2) + 1.38, .6)
    s_page(at(1)); s_thud(at(1) + .05); s_page(at(1, 1)); s_don(at(1, 2), .6); s_page(at(2)); s_wave(at(2), 1.1, .3); s_steps(at(2, 1) - .03, at(2, 2) - .1); s_creak(at(2, 2), .3); s_creak(at(2, 2) + .5, .3)
    s_page(at(3)); s_creak(at(3), .4); s_wave(at(3), 1.7, .7); s_creak(at(3) + .8, .4); s_don(at(3, 1) - .02, .95); s_page(at(4)); s_gaan(at(4) + .05, .2); s_don(at(4, 1), .9); [s_page(at(4, 2) + k * .08, .3) for k in range(6)]
    s_page(at(5)); s_wave(at(5) + .2, 1., .15); s_whoosh(at(5, 1), .9, 1.); s_creak(at(5, 1) + .2, .4); s_wave(at(5, 2), 1.3, .5); s_drop(at(5, 2) + 1.25, .5)
    s_ng(at(6) + .03, .35); s_ng(at(6) + .5, .3); s_page(at(6, 1), .3); s_page(at(6, 2)); s_pop(at(6, 2) + .1); s_don(at(6, 2) + .7, .8); s_ok(at(6, 2) + .8); s_tada(at(6, 3) + .1); s_don(END - .75, .7); s_wave(END - .7, .7, .5)
