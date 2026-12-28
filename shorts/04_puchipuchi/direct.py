# プチプチ：背景・字幕・描き文字・音（common/manga_overlay.py から読み込まれる）
BG = [("#FFE27A", "#FFD23F", "burst"), ("#C9B8FF", "#B49CFF", "dots"), ("#FFB7C5", "#FF9FB3", "dots"), ("#A9CDF2", "#86B2E3", "gloom"), ("#FFE9A8", "#FFC93C", "burst"), ("#FFD9EC", "#FFB3D9", "dots"), ("#FFF0A8", "#FFD23F", "burst"), ("#FFE27A", "#FFD23F", "burst")]
CAP = [[["プチプチ。実はこれ"], ["[壁紙の失敗作]なんです"]], [["1957年", "[二人の発明家]が"], ["[立体的な壁紙]を", "作ろうとしました"]], [["でも、できたのは"], ["[空気の粒]だらけのシート"], (.62, ["壁紙としては", "[大失敗]"])], [["次は、[温室の断熱材]に"], (.56, ["これも", "[うまくいきません]"])],
    [["ところが、コンピューターを", "[運ぶとき]"], (.55, ["包んでみたら", "[大活躍！]"])], [["これが、[ピボット]"], (.36, ["物は同じでも", "[使い道を変えた]んです"])], [["失敗作は"], ["[置き場所]を変えると"], ["[主役]になる"]]] if JA else [
    [["Bubble wrap started as"], ["a [failed wallpaper]"]], [["In 1957,", "[two inventors]"], ["tried to make a", "[textured wall covering]"]], [["They got a plastic sheet"], ["full of [air bubbles]"], (.62, ["As wallpaper,", "it [flopped]"])], [["Next, they tried", "[insulating greenhouses]"], (.64, ["[That failed too]"])],
    [["Then it was used to", "[protect computers]"], (.5, ["in shipping"]), (.72, ["[Perfect fit!]"])], [["That's a [pivot]"], (.42, ["Same product,", "[new purpose]"])], [["Sometimes,", "a failure is just"], ["in the [wrong place]"]]]
P3 = EV["press"]; FLASH = [EV["hit"]]; SHAKE = [(a, 16) for a in P3] + [(EV["hit"], 46), (S[2] + D[2] * .78, 24), (EV["fail3"] + .2, 20), (EV["hero"], 18)]
BAD, BAD2 = S[2] + D[2] * .78, EV["fail3"] + .2
def draw(im, t):
    n = shot(t)
    if n == 0:
        for i, a in enumerate(P3):
            if a <= t < a + .4:
                x, y = anchor(f"b{i}", a); focus(im, t, (540, 960), (560, 700), .8)
                sfxw(im, t, a, .4, ((300, 290, 790)[i], (600, 1230, 620)[i]), tr("プチッ！", "POP!"), 128 if JA else 190, (WH, "#7FE3FF", YE)[i], (-10, 9, -7)[i])
        if t < EV["out"]: title(im, t, tr("これ、元は…", "THIS WAS ONCE…"), tr("壁紙!?", "WALLPAPER?!"))
        else: title(im, t, tr("プチプチの正体", "BUBBLE WRAP"), tr("壁紙の失敗作", "FAILED WALLPAPER"), EV["out"])
    if n == 1:
        tag(im, t, CUT[1] + .15, EV["made"], (540, 330), "1957", 130, YE, DK, -4)
        for i in range(6): a = CUT[1] + .3 + i * .33; sfxw(im, t, a, .2, (250 + 560 * (i % 2), 560 + 50 * (i % 3)), tr("ガシャン", "CLANK"), 92, WH, (-12, 12)[i % 2]) if a < EV["made"] - .1 else None
        if EV["made"] <= t < EV["made"] + .5: focus(im, t, (540, 1000), (480, 560), 1)
        sfxw(im, t, EV["made"], 1.1, (540, 400), tr("ポンッ！", "TA-DA!"), 230, YE, 6)
    if n == 2:
        sfxw(im, t, S[2] + .1, 1.6, (540, 330), tr("ぶつぶつ…", "BUMPY..."), 150, "#7FE3FF", 4)
        bubble(im, t, S[2] + D[2] * .5, BAD, (400, 390), tr("ダサい…", "Ugh..."), (780, 760), 88)
        stamp(im, t, BAD, 99, (540, 400), tr("大失敗", "FLOP"), RE, 210, 10)
        sfxw(im, t, EV["peel"] + .1, .8, (300, 760), tr("ベリッ", "RIP"), 130, WH, -14)
    if n == 3:
        tag(im, t, CUT[3] + .2, EV["cold"], (540, 300), tr("温室の断熱材に！", "GREENHOUSE INSULATION!"), 78, GR, WH, -3)
        if EV["cold"] <= t: sfxw(im, t, EV["cold"], .75, (540, 330), tr("ブルブル…", "BRRR..."), 170, "#7FE3FF", 5, 14)
        stamp(im, t, BAD2, 99, (540, 370), tr("また失敗", "FAIL #2"), RE, 180, -9)
    if n == 4:
        if t < EV["fall"]: sfxw(im, t, S[4] + .1, 9, (560, 370), tr("ガタガタ", "RATTLE"), 140, WH, -5, 8)
        elif t < EV["hit"]: focus(im, t, anchor("comp", t), (330, 430), 1.5); sfxw(im, t, EV["fall"], 9, (540, 330), tr("あっ！！", "OH NO!!"), 200, WH, -7)
        elif t < EV["wrap"]: focus(im, t, (640, 1150), (430, 520), 1.2, YE); sfxw(im, t, EV["hit"], 9, (540, 350), tr("ボヨン！", "BOING!"), 270, YE, 8, 9)
        else: focus(im, t, (540, 950), (620, 850), .8, WH); sfxw(im, t, EV["wrap"], 9, (540, 340), tr("大活躍！", "PERFECT FIT!"), 220, "#FF5A5F", -5)
    if n == 5:
        a = CUT[5] + .22; inset(im, t, a, 99, BAD - .1, (430, 900, 700), (50, 250, 520, 640), True); inset(im, t, EV["spin"] + .45, 99, EV["wrap"] + .5, (520, 1000, 860), (560, 250, 1030, 640))
        tag(im, t, a + .15, 99, (285, 645), tr("壁紙 ×", "WALLPAPER ✕").replace("✕", "X"), 56, "#7A8199"); tag(im, t, EV["spin"] + .6, 99, (795, 645), tr("荷物を守る ◎", "PROTECTION!"), 56, RE)
        sfxw(im, t, EV["spin"], .8, (540, 780), tr("くるっ！", "SPIN!"), 130, YE, 8); tag(im, t, EV["spin"] + .85, 99, (540, 170), tr("ピボット＝使い道を変える", "PIVOT = NEW PURPOSE"), 62, YE, DK)
    if n == 6:
        if t >= EV["hero"]: sfxw(im, t, EV["hero"], 9, (540, 330), tr("主役！", "HERO!"), 250, YE, -5)
        else: tag(im, t, CUT[6] + .2, EV["hero"], (540, 330), tr("置き場所を変えたら…", "RIGHT PLACE..."), 78, WH, DK, -3)
    if n == 7: title(im, t, tr("これ、元は…", "THIS WAS ONCE…"), tr("壁紙!?", "WALLPAPER?!"))
def sound():
    for i, a in enumerate(P3): s_puchi(a, 1.1, 1 + .12 * i, (-.3, .3, 0)[i])
    s_whoosh(EV["out"], .8, .5); s_pop(EV["out"] + .3, 380)
    for c in CUT[1:]: s_whoosh(c, .7)
    for i in range(6):
        a = CUT[1] + .3 + i * .33
        if a < EV["made"] - .1: s_step(a, .5, .6); add(sfx, a, tone(520 + 90 * (i % 2), .15, .04, BELL), .12)
    s_boom(EV["made"], .5); s_tada(EV["made"] + .02, .22)
    s_pop(S[2] + D[2] * .5, 300); s_paper(EV["peel"], .9); s_paper(EV["peel"] + .1, .9); s_stamp(BAD, 1); s_fail(BAD + .12, .22) if D[2] * .22 > .5 else None
    for k in range(12): add(sfx, EV["cold"] + k * .05, tone(2200 + 300 * (k % 3), .05, .02, BELL), .08, (-1) ** k * .5)
    s_whoosh(CUT[3] + .3, .5); s_step(CUT[3] + .55, .6); s_stamp(BAD2, 1); s_fail(BAD2 + .12)
    for k in range(5): s_step(S[4] + .05 + k * .24, .4, .8)
    quiet(EV["fall"], EV["hit"]); s_fall(EV["fall"] + .05, EV["hit"] - .09, .22); s_boom(EV["hit"], .9); s_boing(EV["hit"], .75); s_puchi(EV["hit"] + .02, .6)
    s_tada(EV["wrap"], .4); s_star(EV["wrap"] + .1); s_whoosh(EV["spin"], .9, .6); s_star(EV["spin"] + .6, .14); s_paper(CUT[5] + .25, .5); s_paper(EV["spin"] + .5, .5)
    s_riser(EV["hero"] - .5, EV["hero"] - .03, .22); s_tada(EV["hero"], .45); s_boom(EV["hero"], .5)
    for k in range(9): s_puchi(EV["hero"] + .25 + k * .085, .45, 1 + k * .07, (-1) ** k * .5)
def lead(t, f, g):
    """プチッで弾くメロディ"""
    x = sweep(f * .75, f, .16, .06, curve=.25) + .2 * noise(.16, .003); add(mus, t, x, .3 * g, .25 if f > 500 else -.25, True)
SONG = (60, 16, lambda t: 1 if t < CUT[2] else 0 if t < EV["hit"] else 2, lead)
