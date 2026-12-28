# QRコード：背景・字幕・描き文字・音
BG = [("#FFE27A", "#FFD23F", "burst"), ("#FFD9B8", "#FFC08A", "dots"), ("#B9B3D9", "#8F88BD", "gloom"), ("#FFB3D9", "#FF8FC7", "burst"), ("#8DE5BE", "#5FD3A0", "dots"), ("#FFE9A8", "#FFD460", "dots"), ("#2B2F77", "#3B42A0", "burst"), ("#FFE27A", "#FFD23F", "burst")]
CAP = [[["[QRコード]"], (.24, ["作った会社は、なぜ", "[タダで]使わせたの？"])], [["生まれたのは", "[1994年の日本]"], (.55, ["開発したのは", "[デンソー]です"])], [["特許があるなら"], (.38, ["[使用料]を取ることも", "できたはず"])], [["でも、[誰でも自由に]", "使えるようにしました"]],
    [["代わりに稼いだのは"], (.42, ["コードを", "[読み取る機械]です"])], [["これが、[オープン戦略]"], (.41, ["[広める物]と、[稼ぐ物]を", "分けたんです"])], [["[タダ]で配ったから"], (.45, ["[世界の標準]に", "なりました"])]] if JA else [
    [["The [QR code]"], (.27, ["Why did its maker let", "everyone use it [for free?]"])], [["It was born in", "[Japan in 1994]"], (.55, ["at a company", "called [Denso]"])], [["They had a [patent]"], (.46, ["They could have", "[charged a fee]"])], [["Instead, they let", "[anyone use it freely]"]],
    [["They made money from"], (.42, ["the machines that", "[read the codes]"])], [["That's an [open strategy]"], (.45, ["[Share] one thing,", "[sell] another"])], [["[Giving it away]"], (.42, ["made it a", "[world standard]"])]]
BP = EV["beep"]; FLASH = [EV["open"]]; SHAKE = [(a, 14) for a in BP] + [(EV["open"], 40), (EV["born"], 18), (EV["hero"], 20)] + [(a, 9) for a in EV["scan"]]
def draw(im, t):
    n = shot(t)
    if n == 0:
        for i, a in enumerate(BP):
            if a <= t < a + .35: focus(im, t, (480, 950), (520, 560), .7)
            sfxw(im, t, a, .5, (330 + 120 * i, 560 + 30 * i), tr("ピッ！", "BEEP!"), 190, "#7FE3FF", (-9, 7)[i])
        if t < EV["out"]: title(im, t, tr("QRコード", "THE QR CODE"), tr("なぜタダ!?", "WHY FREE?!"))
        else: title(im, t, tr("使っても、使っても", "USE IT ALL YOU WANT"), tr("0円!?", "$0?!"), EV["out"])
    if n == 1:
        tag(im, t, CUT[1] + .15, 99, (540, 260), tr("1994年 日本", "JAPAN, 1994"), 104, RE, WH, -4)
        if EV["born"] <= t < EV["born"] + .5: focus(im, t, (540, 820), (430, 520), 1)
        sfxw(im, t, EV["born"], 1.2, (540, 500), tr("誕生！", "BORN!"), 210, YE, 7)
        bubble(im, t, CUT[1] + .5, EV["born"], (620, 600), tr("バーコード、\n多すぎ…", "So many\nbarcodes..."), (330, 960), 64)
    if n == 2:
        sfxw(im, t, S[2] + .05, 9, (540, 300), tr("使用料？", "PAY UP?"), 200, YE, -5); 
        if t > EV["rain"]:
            for i in range(3): sfxw(im, t, EV["rain"] + i * .28, .5, ((230, 850, 540)[i], (560, 600, 470)[i]), tr("チャリン", "KA-CHING"), 96, WH, (-14, 12, 4)[i])
    if n == 3:
        if t < EV["open"]: sfxw(im, t, S[3], 9, (540, 340), tr("でも…", "BUT..."), 170, WH, 0, 0)
        else:
            if t < EV["open"] + .7: focus(im, t, (540, 1000), (460, 560), 1.2, WH)
            sfxw(im, t, EV["open"], 9, (540, 330), tr("どうぞ、\nご自由に！", "FREE FOR\nEVERYONE!"), 170, YE, -5)
    if n == 4:
        for i, a in enumerate(EV["scan"]): sfxw(im, t, a, .34, ((290, 780)[i % 2], (640, 700)[i % 2]), tr("ピッ！", "BEEP!"), 140, "#7FE3FF", (-10, 10)[i % 2])
        k = sum(t >= a for a in EV["scan"]); tag(im, t, CUT[4] + .2, 99, (540, 260), tr("読み取り機", "THE SCANNER"), 80, WH, DK, -3)
        if k: sfxw(im, t, EV["scan"][k - 1], 9, (540, 440), tr("売上 ", "SALES ") + "↑" * 0 + "+" * k, 130, YE, 3)
    if n == 5:
        tag(im, t, CUT[5] + .2, 99, (540, 220), tr("オープン戦略", "OPEN STRATEGY"), 92, YE, DK, -2)
        tag(im, t, EV["left"], 99, (290, 1235), tr("広める物", "SHARE IT"), 66, BL); tag(im, t, EV["right"], 99, (790, 1235), tr("稼ぐ物", "SELL IT"), 66, RE)
        sfxw(im, t, EV["left"], 99, (290, 430), tr("0円", "FREE"), 150, "#7FE3FF", -8); sfxw(im, t, EV["right"], 99, (790, 430), tr("売上！", "$$$"), 150, YE, 8)
    if n == 6:
        if t >= EV["hero"]: focus(im, t, (540, 960), (620, 700), .7, "#FFE03A"); sfxw(im, t, EV["hero"], 9, (540, 310), tr("世界標準！", "WORLDWIDE!"), 220, YE, -4)
        else: tag(im, t, CUT[6] + .15, 99, (540, 310), tr("タダで配ったら…", "GIVE IT AWAY..."), 80, WH, DK, -3)
    if n == 7: title(im, t, tr("QRコード", "THE QR CODE"), tr("なぜタダ!?", "WHY FREE?!"))
def sound():
    for a in BP: s_beep(a, .5)
    s_whoosh(EV["out"], .8, .5)
    for i in range(10): s_pop(EV["out"] + .1 + i * .05, 380 + 45 * i, .28, (i % 5 - 2) * .3)
    for c in CUT[1:]: s_whoosh(c, .7)
    for i in range(int((EV["born"] - CUT[1]) / .3)): s_step(CUT[1] + .2 + i * .3, .3, .7)
    s_pop(CUT[1] + .5, 330); s_boom(EV["born"], .5); s_tada(EV["born"], .3)
    for i in range(14): s_coin(EV["rain"] + i * .075, .13, (i % 5 - 2) * .35)
    s_stamp(CUT[2] + .1, .7); quiet(S[3], EV["open"])
    for i in range(4): s_step(EV["open"] - .4 + i * .09, .5, 1.6)
    s_boom(EV["open"], .9); s_star(EV["open"] + .04, .2); add(sfx, EV["open"], tone(1200, .5, .12, BELL), .3)
    for i in range(14): s_pop(EV["open"] + .1 + i * .06, 400 + 60 * (i % 7), .22, (i % 5 - 2) * .4)
    for i, a in enumerate(EV["scan"]): s_beep(a, .42); s_coin(a + .1, .22, .3); s_coin(a + .2, .16, -.3)
    s_pop(EV["left"], 420, .5, -.5); s_whoosh(EV["left"] + .1, .5, .6, -.5); s_coin(EV["right"], .3, .5); s_coin(EV["right"] + .15, .25, .5); s_stamp(EV["left"], .4); s_stamp(EV["right"], .4)
    for i in range(16): s_pop(CUT[6] + .15 + i * .07, 300 * 2 ** (i / 12), .2, (i % 5 - 2) * .4)
    s_tada(EV["hero"], .45); s_boom(EV["hero"], .6); s_star(EV["hero"] + .15)
def lead(t, f, g):
    """ピッという電子音でゲーム曲のように鳴らす"""
    n = int(.13 * R); p = 2 * np.pi * f * 2 * np.arange(n) / R; x = np.sin(p) + .33 * np.sin(3 * p) + .2 * np.sin(5 * p) * (f < 1500); add(mus, t, x * env(n, .07), .17 * g, .3 if int(t * 8) % 2 else -.3, True)
SONG = (62, 12, lambda t: 1 if t < CUT[2] else 0 if t < EV["open"] else 2, lead)
