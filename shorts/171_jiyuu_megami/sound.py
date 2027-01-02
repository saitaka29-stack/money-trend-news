# コインの「チャリン」がそのままメロディになり、寄付が増えるほど楽器が増える
exec(open("common/beat.py").read()); B = 14; _ = None; MUSIC = ()
def s_coin(t, m=88, g=.22): add(sfx, t, tone(hz(m), .1, .05, BELL), g); add(sfx, t + .07, tone(hz(m + 5), .6, .16, BELL), g)
def s_fan(t, g=.2):
    for d, c in ((0, (60, 64, 67)), (.14, (60, 64, 67)), (.28, (67, 72, 76))):
        for m in c: add(sfx, t + d, tone(hz(m), .12 if d < .28 else .9, .1 if d < .28 else .4, SAW), g * .5)
def music():
    mel = [84, _, 79, _, 81, _, 84, _, 86, _, 84, _, 79, _, _, _] + [81, _, 76, _, 79, _, 81, _, 84, _, 81, _, 76, _, _, _] + [77, _, 81, _, 84, _, 86, _, 88, _, 86, _, 84, _, _, _] + [79, _, 83, _, 86, _, 88, _, 91, _, 88, _, 86, _, 83, _]
    ba = sum([[r, _, _, r, _, _, r + 12, _, r, _, r, _, r + 7, _, r + 12, _] for r in (36, 33, 41, 43)], [])
    pl = sum([[_, _, r, _, _, _, r + 4, _, _, _, r + 7, _, _, _, r + 4, _] for r in (60, 57, 65, 67)], [])
    P = dict(bell=mel, bass=ba, pluck=pl, kick=X4, clap=BACK, hat=HATS, open=OFF, lead=[m and m - 12 for m in mel]); full = "bell bass pluck kick clap hat open lead"
    return song(B, P, [(0, "bell bass pluck kick clap hat"), (at(0, 1) - .05, "bell"), (at(0, 2) - .05, "bell bass pluck kick clap"), (at(1) - .1, "bell bass pluck hat"), (at(1, 1) - .05, "bell"), (at(1, 2) + .85, "bell bass pluck kick"), (at(2) - .1, "bell"), (at(2, 1) + .5, ""),
        (at(3) - .1, "pluck"), (at(3) + .6, "bell pluck bass kick"), (at(3, 1), "bell pluck bass kick clap hat"), (at(4) - .1, full), (at(5) - .1, "bell pluck bass kick clap hat"), (at(6) - .1, "bell"), (at(6, 1), "bell pluck bass kick"), (at(6, 2), full)])
def sound():
    s_don(.02, .7); s_ng(.4, .18); s_slide(at(0, 1), 900, 250, .6, .2); s_gaan(at(0, 2), .25); s_slide(at(0, 2) + .2, 500, 350, .5, .15)
    s_page(at(1)); s_coin(at(1) + .5); s_page(at(1, 1)); s_don(at(1, 2) + .9, .6); s_ng(at(1, 2) + 1.3, .18)
    s_page(at(2)); s_whoosh(at(2, 1) + .5, .4, .4); s_coin(at(2, 1) + 1.15, 84, .3); s_tick(at(2, 1) + 1.5, .3)
    s_page(at(3)); s_ok(at(3) + .59, .3); s_don(at(3, 1), .7); s_coin(at(3, 1) + .2, 84); s_coin(at(3, 1) + .35, 88); s_page(at(3, 2)); [s_tick(at(3, 2) + k * .1, .18) for k in range(8)]; s_don(at(3, 2) + .7, .7)
    for k in range(16): s_coin(at(4) + k * .13, 76 + [0, 3, 5, 8, 10, 12, 15, 17][k % 8] + (k // 8) * 2, .1 + .006 * k)
    s_slide(at(4, 1) + .1, 220, 1300, 1.1, .2); d = at(4, 1) + 1.2; s_don(d, 1.); s_fan(d + .05); [s_coin(d + .3 + k * .15, 84 + k * 2, .1) for k in range(5)]
    s_page(at(5)); s_ok(at(5) + .2); s_page(at(5, 1)); [s_coin(at(5, 1) + k * .18, 84 + k * 2, .13) for k in range(4)]; s_don(at(5, 1) + .67, .6)
    s_pop(at(6)); s_don(at(6, 1), .5); s_coin(at(6, 1) + .3); s_fan(at(6, 2)); s_don(END - .75, .7)
