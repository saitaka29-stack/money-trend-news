# メロン：字幕（英語大・日本語小）・ラベル・効果音（common/overlay.py から読み込まれる）
C = 1420
SUB = [(0, .3, 1.07, C, ["2 melons sold for", "[¥5.8 million]"], "このメロン、2玉で580万円です"),
    (1, 0, .5, C, ["[Yubari] melons:", "[2026's] first auction"], "2026年、北海道の初競り"), (1, .5, 1.06, C, ["The [highest price ever]"], "過去最高額"),
    (2, 0, 1.1, C, ["Do they taste hundreds", "of times better? [No.]"], "味が何百倍もおいしいわけではない"),
    (3, 0, .5, C, ["But once they're [sold]..."], "でも、落札した瞬間"), (3, .5, 1.08, C, ["[the news] rushes in"], "ニュースが集まります"),
    (4, 0, .56, C, ["The [buyer's] name,", "the [melon's] name"], "お店の名前も、メロンの名前も"), (4, .56, 1.1, C, ["all across [Japan]"], "日本中へ"),
    (5, 0, 1.08, C, ["Many say it also works", "as [advertising]"], "広告の意味もある、と言われています"),
    (6, 0, .52, C, ["A shocking price", "is [news] by itself"], "高すぎる値段は、それだけでニュースになる"), (6, .52, 1.1, C, ["This melon is", "[an ad you can eat]"], "このメロンは、食べられる広告です")]
MUSIC = ([(60, 64, 67, 71), (57, 60, 64, 67), (62, 65, 69, 72), (55, 59, 62, 65)], [0, 2, None, 1, 3, None, 2, 1], 3)
STOP = 1.25
def draw(im, t):
    if t < S[1] - .3:
        n = 5800000 if t >= STOP else int(5800000 * (t / STOP) ** 2 / 1000) * 1000 + int(t * 7919) % 1000
        text(im, (540, 215), "2 MELONS", 120, 1 + .02 * math.sin(t * 6)); text(im, (540, 395), f"[¥{n:,}]", 150, 1 if t < STOP else .75 + .25 * pop(t, STOP, .2) + .02 * math.sin(t * 9))
        if t >= STOP: tag(im, (540, 545), "WHY?!", 70, pop(t, STOP + .3), RE)
    if EV["hit1"] <= t < S[2] - .2:
        tag(im, (540, 215), "2019  ¥5,000,000", 58, pop(t, EV["hit1"]), "#6B6480"); tag(im, (540, 365), "2026  ¥5,800,000", 78, pop(t, EV["hit1"] + .2), RE)
    if S[2] + .15 < t < S[3] - .25:
        for n, s in (("plain", S[2] + .3), ("royal", S[2] + .45)) if t < EV["up"] else (): x, y = anchor(n, t); tag(im, (x, y), "Tasty!", 56, pop(t, s), GR)
        if t > EV["up"] + .2: text(im, (330, 330), "TASTE [↑]", 92, pop(t, EV["up"] + .2))
        if t > EV["up"] + .8: tag(im, (330, 490), "PRICE ↑↑↑↑↑", 60, pop(t, EV["up"] + .8), RE)
    if EV["hit2"] <= t < EV["hit2"] + .75: text(im, (540, 300), "[SOLD!]", 210, pop(t, EV["hit2"], .18))
    if EV["hit2"] + .85 < t < S[4] - .1: tag(im, (540, 300), "BREAKING NEWS", 84, pop(t, EV["hit2"] + .85), RE)
    if S[6] + .1 < t < S[6] + D[6] * .5: tag(im, (540, 330), "NEWS!", 130, pop(t, S[6] + .1), RE)
    if S[6] + .6 < t < S[6] + D[6] * .5: text(im, (540, 520), "[¥5,800,000]", 110, pop(t, S[6] + .6))
def sound():
    for k in range(14): s_tick(STOP * (k / 14) ** .6, .16)
    s_thud(STOP, .7); s_tada(STOP + .1); s_whoosh(S[1] - .35, .5, .8)
    for k in range(5): s_pop(S[1] + .3 + k * .45, 400 + 50 * (k % 3), .2)
    for h in (EV["hit1"], EV["hit2"]): s_thud(h, .9); s_tick(h, .3)
    s_tada(EV["hit1"] + .2); s_whoosh(S[2] - .25, .5); s_ok(S[2] + .3)
    for k in range(18): s_ok(EV["up"] + .1 + k * .065, .035)
    s_whoosh(EV["hit2"] + .1, .6, .7)
    for k in range(9): s_tick(EV["hit2"] + .5 + k * .21, .28)
    for k in range(15): s_pop(S[4] + .05 + k * .075, 360 + 28 * k, .16)
    s_pop(S[5], 450, .35); s_pop(S[5] + .3, 600, .35); s_ok(S[5] + D[5] * .5, .12)
    s_whoosh(S[6] - .2, .4); s_pop(S[6] + .1, 500, .35); s_thud(S[6] + .6, .4)
    s_whoosh(EV["half"] - .1, .5); s_tada(EV["half"] + .3); s_whoosh(EV["home"], .4, .8)
