# 無料ティッシュ：字幕・ラベル・効果音（common/overlay.py から読み込まれる）
CAP = []
SUB = [(0, 0, .40, ["At train stations", "in Japan…"], "日本の駅前では"), (0, .40, 1.09, ["strangers", "[hand you tissues]"], "知らない人が、ティッシュをくれます"),
    (1, 0, .52, ["And they're [free]!"], "しかも、無料"), (1, .52, 1.09, ["[But why?]"], "いったい、なぜでしょう？"),
    (2, 0, .55, ["Look at", "[the back]"], "答えは、袋の裏側"), (2, .55, 1.06, ["There's", "[an ad] inside!"], "ここに、広告が入っているんです"),
    (3, 0, 1.12, ["Many flyers get", "[tossed unread]"], "チラシだと、読まずに捨てる人も多い"),
    (4, 0, .36, ["But tissues?"], "でもティッシュなら"), (4, .36, 1.09, ["People [carry them]", "until they run out"], "使い切るまで、持ち歩いてもらえる"),
    (5, 0, .36, ["Every time", "you [blow your nose]…"], "鼻をかむたびに"), (5, .36, 1.09, ["…you see", "[the ad again]"], "広告が目に入る、というわけです"),
    (6, 0, .50, ["The ad", "[nobody throws away]"], "捨てられない広告は"), (6, .50, 1.3, ["is the ad", "[that's useful]"], "役に立つ広告です")]
MUSIC = ([(65, 69, 72, 76), (64, 67, 71, 74), (62, 65, 69, 72), (60, 64, 67, 70)], [0, 1, None, 2, None, 3, 2, None], -2)
def draw(im, t):
    if t < S[1] - .15:
        k = 1 + .025 * math.sin(t * 6); text(im, (540, 195), "Why does Japan", 100, k); text(im, (540, 332), "[give these FREE?]", 112, k); text(im, (540, 448), "なぜ無料でくれるの？", 62, k)
    sub(im, t, SUB)
    if S[1] - .15 <= t < S[2] - .15:
        if t > EV["free"]: text(im, (540, 385), "[FREE!]", 170, pop(t, EV["free"])); text(im, (540, 505), "無料", 60, pop(t, EV["free"] + .05))
        if t > S[1] + D[1] * .55: [text(im, (anchor(v, t)[0], anchor(v, t)[1] - 60), "?", 130, pop(t, S[1] + D[1] * .55), WH) for v in ("v0", "v1")]
    if EV["shown"] <= t < S[3] - .15: text(im, (540, 340), "[It's an AD!]", 140, pop(t, EV["shown"])); text(im, (540, 460), "裏側が広告！", 62, pop(t, EV["shown"] + .05))
    if S[3] - .15 <= t < S[4] - .15:
        n = sum(t > a + .55 for a in EV["toss"])
        if n: x, y = anchor("bin", t); tag(im, (x, y - 60), "Tossed! ポイッ", 50, pop(t, EV["toss"][n - 1] + .55), RE)
    if S[4] - .15 <= t < S[5] - .15:
        i = sum(t >= a for a in EV["tr"]) - 1; tag(im, (540, 330), ("At home 家", "On the train 電車", "At work 会社")[i], 66, pop(t, EV["tr"][i] + .1), ("#FF7F50", "#3A86FF", "#8338EC")[i])
    if S[5] - .15 <= t < S[6] - .15:
        if t < EV["snz"] + .9 and t > EV["snz"] + .35: text(im, (540, 350), "ACHOO!", 150, pop(t, EV["snz"] + .35), WH)
        n = sum(t > a for a in EV["ads"])
        if n: tag(im, (540, 350), f"Ad seen x{n}  広告{n}回目", 60, pop(t, EV["ads"][n - 1]), GR)
    if S[6] - .15 <= t < EV["last"]:
        x, y = anchor("l", t); tag(im, (x, y - 60), "Trash ゴミ", 50, pop(t, S[6]), RE); x, y = anchor("r", t); tag(im, (x, y - 60), "Kept! 残る", 50, pop(t, S[6] + .3), GR)
def sound():
    s_pop(.12, 560, .3); s_pop(.6, 640, .25)
    for i in range(1, 7): s_whoosh(S[i] - .35, .4, .4)
    s_tada(EV["free"]); [s_pop(EV["free"] + .3 + k * .4, 480 + 90 * k, .3) for k in (0, 1)]; s_ng(S[1] + D[1] * .55, .15)
    s_whoosh(EV["flip"], .5, .5); s_ok(EV["shown"], .2)
    for a in EV["toss"]: add(sfx, a, noise(.18, .05), .25); s_thud(a + .55, .35)
    for k, a in enumerate(EV["tr"]): s_whoosh(a - .1, .35, .4); s_pop(a + .12, 460 + 80 * k, .3)
    add(sfx, EV["snz"] + .35, noise(.45, .1, 3), .8); s_thud(EV["snz"] + .35, .3)
    for k, a in enumerate(EV["ads"]): add(sfx, a, tone(210 + 20 * k, .22, .08, ((1, 1), (2, .7), (3, .5))), .2); s_ok(a + .1, .14)
    s_ng(S[6] + .1, .18); s_ok(S[6] + .35); s_tada(EV["last"] + .15)
