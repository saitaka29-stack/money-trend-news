# 葉っぱを売る町：コマ割り・字幕・描き文字・効果音
import os; exec(open(os.path.join(V, "../common/comic.py")).read())
C = 1600; CAP = []
LINES = [(0, 0, 1.08, C, ["[葉っぱ]を育てて売って", "稼いでいる町があります"]), (1, 0, 1.1, C, ["徳島県の、[上勝町]です"]), (2, 0, 1.1, C, ["え、葉っぱなんて", "[誰が買うの？]"]),
    (3, 0, .42, C, ["買うのは、[日本料理]のお店"]), (3, .42, 1.06, C, ["お皿に添える", "[飾り]になるんです"]),
    (4, 0, .42, C, ["主役は、町の", "[おばあちゃん]たち"]), (4, .42, 1.05, C, ["多い年は、町全体で", "[2億円以上]を売り上げた"]),
    (5, 0, .48, C, ["[見なれた葉っぱ]でも"]), (5, .48, 1.06, C, ["料理人には", "[必要な物]だった"]),
    (6, 0, .43, C, ["価値は", "[物だけでは決まらない]"]), (6, .43, 1.2, C, ["[欲しい人に届けて]", "生まれるんです"])]
MUSIC = ([(60, 64, 67, 72), (62, 65, 69, 74), (57, 60, 64, 69), (55, 59, 62, 67)], [0, 2, None, 3, 1, None, 2, None], 5)
def draw(im, t):
    cut = EV["cut"]; q = lambda a: math.ceil(a * T["fps"] - .5) / T["fps"]; on = lambda i: q(cut[i - 1]) <= t < (q(cut[i]) if i < len(cut) else 99)
    if t < q(cut[0]) or on(8):
        k = 1 if t < 5 else pop(t, cut[7] + .1)
        sfx_text(im, (540, 220), "ただの葉っぱが", 116, k, 3, WH); sfx_text(im, (540, 410), "お金になる!?", 152, k * (1 + .02 * math.sin(t * 7)), 3); 
        if t < 5: sfx_text(im, (800, 700), "チャリン!", 104, pop(t, .5) , 8, YE)
    if on(1): sfx_text(im, (540, 250), "徳島県", 130, pop(t, cut[0] + .25), 4, WH); sfx_text(im, (540, 430), "上勝町", 210, pop(t, cut[0] + .4), 4)
    if on(2): rays(im, t, (540, 1000), 620, 60); sfx_text(im, (540, 350), "え?", 330, pop(t, cut[1] + .1), 8, WH)
    if on(3):
        if t > EV["su"]: rays(im, t, (540, 1050), 660, 70, YE); sfx_text(im, (540, 330), "キラーン!", 190, pop(t, EV["su"] + .3), 6)
        else: bubble(im, (760, 420), ["飾りがほしいな"], 64, pop(t, cut[2] + .4), (-.8, 1))
    if on(4):
        if t < EV["oku"]: sfx_text(im, (540, 380), "主役!", 230, pop(t, cut[3] + .3), 6)
        else: rays(im, t, (540, 1080), 680, 70); burst(im, (540, 390), 490, 285, YE, t, 20, pop(t, EV["oku"], .2)); sfx_text(im, (540, 390), "2億円以上!", 150, pop(t, EV["oku"], .2), 5, RED); text(im, (540, 1790), "※町全体の売上。多い年の額です", 40)
    if on(5):
        src = frozen(S[2] + D[2] * .6).crop((0, 700, X, 1340)); top = Image.new("RGB", (X, Y), WH); top.paste(src, (0, 40)); split(im, top, 610, 1); tag(im, (200, 110), "ふだんは", 54, 1, "#2E8B57")
        if t < EV["need"]: tag(im, (230, 760), "料理店では", 54, pop(t, cut[4] + .3), RED)
        else: tag(im, (230, 760), "料理店では", 54, 1, RED); sfx_text(im, (780, 760), "必要!", 150, pop(t, EV["need"]), 8)
    if on(7): speed(im, t, 700, 1450, 16); sfx_text(im, (540, 380), "ブーン!", 190, pop(t, EV["deli"] + .1), 6, WH)
    wipe(im, t, cut); captions(im, t, LINES); page(im)
def sound():
    cut = EV["cut"]
    for c in cut: s_whoosh(c - .08, .4, .35)
    s_tada(.5, .16); s_pop(cut[0] + .25, 420, .35); s_pop(cut[0] + .4, 520, .35); s_thud(cut[1] + .1, .5); s_ng(cut[1] + .2, .15); s_pop(cut[2] + .4, 480); s_whoosh(EV["su"], .4, .4); s_tada(EV["su"] + .3)
    s_pop(cut[3] + .3, 460, .35); s_thud(EV["oku"], .8); s_tada(EV["oku"] + .1); s_pop(cut[4] + .3, 440); s_ok(EV["need"], .2)
    for i in range(12):
        u = EV["deli"] + i * .11
        if u < EV["home"]: add(sfx, u, tone(95 + 6 * (i % 2), .14, .06, ((1, 1), (2, .5), (3, .3))), .3)
