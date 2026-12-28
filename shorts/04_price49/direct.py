# 44・49・54ドルの服：字幕・描き文字・音（common/manga_overlay.py から読み込まれる）
JA = LANG == "ja"; C = 1560
if JA:
    CAP = [(0, 0, .30, C, ["[同じ服]なのに"]), (0, .30, .70, C, ["[高い方]が売れた"]), (0, .72, 1.07, C, ["そんな[実験]があります"]),
        (1, 0, .47, C, ["アメリカの", "[通販カタログ]で"]), (1, .49, 1.1, C + 40, ["[値段だけ]を変えてみた"]),
        (3, 0, .55, C + 40, ["44ドルと54ドルの", "売れ方は"]), (3, .57, 1.04, C + 40, ["[ほぼ同じ]"]),
        (4, 0, .22, C, ["ところが"]), (4, .25, .6, C, ["[49ドル]だけ"]), (4, .61, 1.1, C, ["[はっきり多く]", "売れたんです"]),
        (5, 0, .36, C, ["最後が[9]の値段は"]), (5, .37, .70, C + 60, ["[お得の合図]に見える"]), (5, .72, 1.07, C + 60, ["と考えられています"]),
        (6, 0, .47, C, ["値段は、[数字の見え方]", "でも選ばれる"]), (6, .5, .87, C + 85, ["だから今日も", "[9で終わる値札]が"]), (6, .87, 1.03, C + 60, ["並んでいます"])]
else:
    CAP = [(0, 0, .19, C, ["Same clothes."]), (0, .2, .41, C, ["[Higher] price."]), (0, .44, .64, C, ["[More] sales."]), (0, .68, 1.06, C, ["This [really] happened."]),
        (1, 0, .43, C, ["A U.S. clothing", "catalog changed"]), (1, .45, .84, C + 40, ["just [one thing]:"]), (1, .85, 1.1, C + 40, ["[the price]"]),
        (3, 0, .52, C + 40, ["$44 and $54 sold"]), (3, .53, 1.04, C + 40, ["almost [exactly]", "[the same]"]),
        (4, 0, .41, C, ["But [$49?]"]), (4, .43, 1.1, C, ["It clearly", "[outsold them both]"]),
        (5, 0, .23, C, ["One theory:"]), (5, .24, .64, C + 60, ["a price ending in [9]"]), (5, .65, 1.08, C + 60, ["feels like [a deal]"]),
        (6, 0, .33, C, ["People don't just", "[read] a price."]), (6, .34, .5, C, ["They [feel] it."]), (6, .54, .78, C + 85, ["And that's why", "so many price tags"]), (6, .78, 1.05, C + 60, ["still end in [nine]"])]
W_ = dict(run="ドドドド", gaan="ガーン", flip="パッ", hit="ドン!", dash="ダダダダ", zoom="ビュン!!", ching="チーン!", ding="ピコーン!", flap="パタパタ") if JA else \
     dict(run="RUMBLE", gaan="GASP!", flip="FLIP!", hit="BAM!", dash="TAP TAP TAP", zoom="ZOOM!!", ching="CHA-CHING!", ding="DING!", flap="FLIP FLIP")
FLASH = K["p2"] + [K["win"], K["p4"], K["p1b"]]
def draw(im, t):
    c0, p1, p1b, p2, p3, p3b, hush, p4, win, p5, p5b, p6, wall_, loop = (K[k] for k in ("c0", "p1", "p1b", "p2", "p3", "p3b", "hush", "p4", "win", "p5", "p5b", "p6", "wall", "loop"))
    if t < c0 or t >= loop:                                               # 冒頭の謎
        k = 1 + .025 * math.sin(t * 9)
        if JA: text(im, (540, 130), "同じ服なのに…", 92); text(im, (540, 275), "[高い方が売れた!?]", 116, k)
        else: text(im, (540, 130), "SAME CLOTHES...", 92); text(im, (540, 275), "[WHY DID $49 WIN?!]", 98, k)
        if t < c0: sfx_text(im, (400, 1330), W_["run"], 150 if JA else 170, t, -1, .85, DK, -14, 9, .3)
    sfx_text(im, (540, 1810), W_["gaan"], 150, t, c0 + .2, p1, "#8E7BFF", 8, 3)
    if t >= p1 + .9 and t < p2[0]: bubble(im, (840, 250), 170, 110, ["値段は", "ひみつ"] if JA else ["Guess", "my price!"], 54, pop(t, p1 + .9), (700, 330))
    for i in range(3): sfx_text(im, (220 + i * 320, 1110), W_["flip"], 84, t, p1b + .3 + i * .2, p1b + .8 + i * .2, RE, -10, 2)
    for i, (x, y, s, c) in enumerate(((800, 300, "44", DK), (270, 930, "49", RE), (800, 1520, "54", DK))):
        a = p2[i]
        if a <= t < p3: sfx_text(im, (x, y - 40), s + "ドル" if JA else "$" + s, 122 if JA else 210, t, a, p3, c, -6 if i != 1 else 6, 1 if t > a + .3 else 8)
        sfx_text(im, (x + (120 if i != 1 else -110), y + 150), W_["hit"], 110, t, a + .04, a + .75, YE, 8, 7, edge=DK)
    sfx_text(im, (540, 1190 if JA else 1200), W_["dash"], 130, t, p3b, hush, DK, -5, 9, .25)
    a = S[3] + D[3] * .56
    if a <= t < hush: bubble(im, (540, 118), 235, 72, ["ほぼ同じ!"] if JA else ["It's a tie!"], 72, pop(t, a), None, True)
    if hush + .12 <= t < p4: sfx_text(im, (540, 1640), "シ ー ン" if JA else "SILENCE...", 150, t, hush + .12, p4, WH, 0, 0, edge="#6D6788")
    sfx_text(im, (560, 190), W_["zoom"], 240 if JA else 300, t, p4 + .08, win, RE, -9, 8, .3)
    if win <= t < p5: sfx_text(im, (540, 215), W_["ching"], 220 if JA else 235, t, win + .1, p5, RE, -7, 3 if t > win + .6 else 9)
    if p5 + .45 <= t < p6: bubble(im, (500, 140), 150, 85, ["おっ?"] if JA else ["Hmm?!"], 66, pop(t, p5 + .45), (330, 290), False)
    if p5b + .55 <= t < p6: bubble(im, (800, 1130), 215, 105, ["お得かも!"] if JA else ["A deal?!"], 74, pop(t, p5b + .55), (900, 1330), True)
    sfx_text(im, (270, 1140), W_["ding"], 105 if JA else 150, t, p5b + .1, p6, RE, -10, 3)
    if p6 + .9 <= t < wall_: bubble(im, (540, 230), 330, 125, ["これください!"] if JA else ["I'll take this one!"], 82 if JA else 66, pop(t, p6 + .9), (420, 1010) if 0 else None, True)
    sfx_text(im, (540, 100), W_["flap"], 105 if JA else 125, t, wall_ + .15, loop, RE, -5, 6)
    if t >= c0 and t < p1 or p4 <= t < p5: note(im, "※アメリカの服の通販で行われた実験。順位や人数はイメージです" if JA else "Based on a U.S. catalog experiment. Illustration, not to scale.")
    if p5 <= t < p6: note(im, "※研究者の解釈です" if JA else "The researchers' interpretation.")

# ---------- 音 ----------
def band():
    """場面に合わせて楽器が増減する、三味線＋太鼓のビート。1周でちょうど動画の長さ"""
    nb = round(END * 152 / 60 / 4) * 4; b = END / nb; e = b / 2; hz = lambda m: 440 * 2 ** ((m - 69) / 12)
    sec = lambda t: ("hook" if t < K["p1"] else "light" if t < K["p2"][0] else "hits" if t < K["p3"] else "race" if t < K["hush"] else "hush" if t < K["p4"] else "full" if t < K["p5"] else "light" if t < K["p6"] else "full" if t < K["loop"] else "hook")
    root = [45, 45, 48, 43]; rif = [0, None, 12, 0, 15, None, 12, 10, 0, 12, None, 15, 17, 15, 12, 10]; mel = [81, None, 79, 76, None, 79, 81, 84, 81, None, 79, 76, 74, 76, 79, None]
    sn = noise(.16, .05, 2); hat = noise(.04, .01)
    for i in range(nb * 2):
        t = i * e; s = sec(t + .02); bar = i // 8; r = root[bar % 4]
        if s in ("hush", "hits"): continue
        L = s in ("light",)
        if i % (4 if L else 2) == 0: add("bgm", t, drum(58, .35, .1, .4), .5 if L else .75)
        if i % 4 == 2 and not L: add("bgm", t, sn, .3); add("bgm", t, drum(170, .2, .05, .4), .22, .2)
        add("bgm", t, hat, .1 if i % 2 else .06, .35)
        if not L and i % 8 in (3, 6): add("bgm", t, drum(120, .3, .08, .8), .3, -.4)
        n = rif[i % 16]
        if n is not None and not (L and i % 2): add("bgm", t, pluck(hz(r + 12 + n), .45), .34 if L else .4, -.25)
        if not (L and i % 4): add("bgm", t, tone(hz(r - 12 + (12 if i % 4 == 3 else 0)), .24, .12, ((1, 1), (2, .5), (3, .25))), .34)
        if s == "full" and mel[i % 16]: add("bgm", t, pluck(hz(mel[i % 16]), .6, .3), .42, .3); add("bgm", t, tone(hz(mel[i % 16]), .3, .1, ((1, 1), (3, .3), (5, .15))), .09, .3)
        if s == "race": add("bgm", t, sn, .05 + .22 * (t - K["p3"]) / (K["hush"] - K["p3"]), .1); add("bgm", t, tone(hz(57 + int(5 * (t - K["p3"]) / (K["hush"] - K["p3"]))), .16, .08, ((1, 1), (2, .6), (3, .5), (5, .3))), .14, -.1)
def sound():
    band(); c0, p1, p1b, p2, p3, p3b, hush, p4, win, p5, p5b, p6, wall_, loop = (K[k] for k in ("c0", "p1", "p1b", "p2", "p3", "p3b", "hush", "p4", "win", "p5", "p5b", "p6", "wall", "loop"))
    slam(0, .95); stampede(0, 1.0, .5); cheer(.45, 1.8, .22)                    # 0秒：地鳴りの足音から始まる
    slam(c0, .6); slam(c0 + .14, .8, 60)
    for k, f in enumerate((392, 370, 349, 330)): add("sfx", c0 + .22 + k * .11, tone(f, .5 if k == 3 else .16, .2 if k == 3 else .1, ((1, 1), (2, .6), (3, .5), (4, .3), (5, .25))), .16, .2)   # ガーン
    slam(p1, .5); whoosh(p1 + .5, .35, .7, True, (-.6, .6)); popp(p1 + .85, 380, .4); bell(p1 + .98, 1568, .12)                       # 本が開いて服が出る
    slam(p1b, .6)
    for i in range(3): whoosh(p1b + .1 + i * .2, .25, .5, True, (i - 1.3, i - .7)) if 0 else whoosh(p1b + .1 + i * .2, .25, .5); popp(p1b + .32 + i * .2, 440 * 1.19 ** i, .36, (i - 1) * .7)
    for i, a in enumerate(p2): whoosh(a - .16, .18, .5); slam(a, 1.0 + .2 * (i == 1), 92 - 8 * i, (i - 1) * .5); bell(a, (880, 1175, 880)[i], .1, (i - 1) * .5)       # ドン! ドン! ドン!
    x = sweep(2300, 2350, .42) * (1 + .5 * np.sin(2 * np.pi * 38 * np.arange(int(.42 * R)) / R)) * np.minimum(1, np.minimum(np.arange(int(.42 * R)), np.arange(int(.42 * R))[::-1]) / 600); add("sfx", p3 - .3, x, .11)  # 笛
    run_steps(p3, hush, .105, .34, 150, (-.5, -.3)); run_steps(p3 + .02, hush, .105, .3, 170, (.5, .3)); slam(p3b, .5); riser(hush - 1.6, hush, .16); popp(S[3] + D[3] * .56, 500, .3)
    for b in ("sfx", "bgm"): cut(b, hush, hush + .1)                            # 急に無音 → 心臓の音だけ
    for k in (.14, .34): add("sfx", hush + k, drum(48, .3, .07, .1), .95)
    whoosh(p4 - .12, .55, 1.5, True, (-.9, .9)); slam(p4, 1.1, 70); run_steps(p4, win - .1, .075, .42, 160, (-.3, .3)); riser(win - .7, win, .14)
    slam(win, 1.2, 64); cash(win + .06, .95); cheer(win + .1, 2.2, .34)               # オチ：レジの「チーン!」
    slam(p5, .45); popp(p5 + .47, 520, .32); whoosh(p5b - .05, .5, .7, True, (-.8, 0)); slam(p5b + .1, .7)
    for k, f in enumerate((1319, 1760, 2637)): bell(p5b + .16 + k * .08, f, .2, .3 * (k - 1), .4)       # ピコーン
    popp(p5b + .57, 480, .3, .4); slam(p6, .5); run_steps(p6 + .2, p6 + 1.1, .095, .24, 170, (-.6, .1)); popp(p6 + .92, 440, .34); cheer(p6 + 1.0, 1.0, .12)
    whoosh(wall_ - .1, .3, .6)
    for i in range(15): a = wall_ + .12 + (i % 3 + i // 3) * .13; add("sfx", a + .1, noise(.05, .014, 3), .3, (i % 3 - 1) * .7); add("sfx", a + .2, tone((784, 880, 988, 1175, 1319, 1568, 1760)[i % 3 + i // 3], .4, .1, BELL), .1, (i % 3 - 1) * .7)
    whoosh(loop - .2, .3, .7); stampede(loop, END, .42); riser(loop, END, .1)           # 足音が大きくなって冒頭につながる
