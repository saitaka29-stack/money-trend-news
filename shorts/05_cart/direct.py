# 買い物カート：字幕・ラベル・効果音（common/overlay.py から読み込まれる）
CAP = []
SUB = [(0, 0, .40, ["This shopping cart…"], "この買い物カート"), (0, .40, 1.07, ["Shoppers", "[hated it] at first"], "最初は、お客さんに嫌がられました"),
    (1, 0, .42, ["[1937], a supermarket", "in the USA"], "1937年、アメリカのスーパーに"), (1, .42, 1.06, ["The shopping cart", "[makes its debut]"], "登場した、買い物カート"),
    (2, 0, .44, ["\"It's like", "[a baby stroller]\""], "ベビーカーみたいで嫌だ"), (2, .44, .72, ["\"It's [not manly]\""], "男らしくない"), (2, .72, 1.05, ["Shoppers", "[said no]"], "と、不評だったそうです"),
    (3, 0, .42, ["So the owner had", "[an idea]"], "そこで店主は、なんと"), (3, .42, 1.1, ["He [hired models]!"], "モデルを雇いました"),
    (4, 0, .42, ["Their job?"], "仕事は、お店の中で"), (4, .42, 1.07, ["Just [push carts]", "around the store"], "カートを押して歩くこと"),
    (5, 0, .42, ["People saw them", "[having fun]"], "楽しそうに使う姿を見て"), (5, .42, 1.06, ["…and started", "[pushing carts too]"], "お客さんも、カートを押し始めました"),
    (6, 0, .56, ["We want what we see", "[others using]"], "人は、使っている人を見て"), (6, .56, 1.3, ["That's", "[social proof]"], "使いたくなる（社会的証明）")]
MUSIC = ([(60, 64, 67, 69), (57, 60, 64, 67), (62, 65, 69, 72), (55, 59, 62, 65)], [0, None, 2, 1, 3, None, 2, 1], 2)
def draw(im, t):
    if t < S[1] - .15:
        k = 1 + .025 * math.sin(t * 6); text(im, (540, 230), "Why did everyone", 96, k); text(im, (540, 375), "[HATE this?]", 156, k); text(im, (540, 500), "嫌われた大発明", 62, k)
    sub(im, t, SUB)
    if S[1] < t < S[2] - .15: text(im, (540, 190), "[1937]", 170, pop(t, S[1])); text(im, (540, 305), "USA アメリカ", 52, pop(t, S[1] + .1))
    if S[2] - .15 <= t < S[3] - .15:
        if t > EV["hood"]: x, y = anchor("w1", t); tag(im, (x, y - 80), "No stroller!", 48, pop(t, EV["hood"]), "#FF5C93")
        if t > EV["man"]: x, y = anchor("m1", t); tag(im, (x, y - 80), "Not manly!", 48, pop(t, EV["man"]), "#3A6FD8")
    if S[3] - .15 <= t < S[4] - .15 and t > EV["model"] + .3:
        text(im, (540, 330), "[HIRED!]", 160, pop(t, EV["model"] + .3)); text(im, (540, 455), "採用！", 62, pop(t, EV["model"] + .35))
    if S[4] < t < S[5] - .15: tag(im, (540, 380), "Paid to shop! 押すのがお仕事", 50, pop(t, S[4] + .2), "#8338EC")
    if S[5] + .4 < t < EV["join"]:
        for k, u in (("l", .4), ("r", .65)):
            x, y = anchor(k, t); t > S[5] + u and text(im, (x, y - 70), "[!]", 150, pop(t, S[5] + u))
    if t > S[6] + D[6] * .56: text(im, (540, 300), "[I want one too!]", 100, pop(t, S[6] + D[6] * .56)); text(im, (540, 405), "私も使いたい！", 58, pop(t, S[6] + D[6] * .6))
def sound():
    s_pop(.12, 300, .25); s_ng(1.0, .2)
    for i in range(1, 7): s_whoosh(S[i] - .35, .4, .4)
    for k in range(4): s_pop(S[1] - .05 + k * .22, 380 + k * 70, .3)
    s_tada(S[1] + D[1] * .72); s_pop(EV["hood"], 520, .35); s_ng(EV["hood"] + .4, .25); s_ng(EV["man"] + .1, .25)
    s_ok(EV["idea"], .2); s_whoosh(EV["model"], .5, .4); s_tada(EV["model"] + .4)
    for k in range(3): add(sfx, EV["model"] + .6 + k * .13, tone(1700 + k * 150, .3, .06, BELL), .12)
    t = S[4]
    while t < S[5] - .2: s_tick(t, .14); t += math.pi / 11
    s_pop(S[5] + .4, 560); s_pop(S[5] + .65, 640); s_whoosh(EV["join"], .4, .5); s_tada(EV["join"] + .3)
    s_whoosh(EV["run"], .4, .5); s_pop(EV["run"] + .6, 500); s_ok(S[6] + D[6] * .56)
