# ホットドッグ：字幕・ラベル・効果音（common/overlay.py から読み込まれる）。作業フォルダが W/ja か W/en かで言語を決める
EN = W.rstrip("/").endswith("en"); C = 1660
CAP = [(1, 0, 1.07, C, ["And it even comes", "[with a drink]"]),
    (2, 0, .5, 1700, ["Other prices", "[went up]"]), (2, .5, 1.08, 1700, ["So why didn't", "[this one?]"]),
    (3, 0, .3, C, ["[Here's the secret]"]), (3, .3, 1.07, C, ["This store charges", "a [yearly fee]"]),
    (4, 0, .55, C, ["Those fees equal", "[about half]"]), (4, .55, 1.35, C, ["of its", "[operating profit]"]),
    (5, 0, .5, C, ["The happier", "[members] are"]), (5, .5, 1.3, C, ["the [longer]", "they stay"]),
    (6, 0, .45, C, ["It's not just", "selling a hot dog"]), (6, .45, 1.4, 1725, ["It's selling a", "[reason to come back]"])] if EN else [
    (1, 0, 1.12, C, ["しかも[飲み物]まで", "ついてきます"]),
    (2, 0, .45, 1700, ["物価は[上がった]のに"]), (2, .45, 1.1, 1700, ["なぜ[値上げしない]", "のでしょう？"]),
    (3, 0, .36, C, ["実はこのお店"]), (3, .36, 1.08, C, ["入るのに", "[年会費]がいります"]),
    (4, 0, .32, C, ["その[会費]は"]), (4, .32, 1.07, C, ["営業利益の[約半分]に", "あたる金額です"]),
    (5, 0, .5, C, ["[安さ]で喜ばせるほど"]), (5, .5, 1.1, C, ["会員は", "[続けて]くれます"]),
    (6, 0, .36, C, ["売っているのは"]), (6, .36, 1.5, 1725, ["「[また来たい]」", "という気持ちです"])]
MUSIC = ([(60, 64, 67, 71), (57, 60, 64, 69), (62, 65, 69, 72), (55, 59, 62, 67)], [0, 2, None, 1, 3, None, 2, 1], 3)
def draw(im, t):
    if t < S[1] - .15:
        k = 1 + .025 * math.sin(t * 6); a = .55; y = min(40, int(40 * max(0, t - a) / 2.0))     # 0→40年のカウント（最初の画から謎を見せる）
        text(im, (540, 215), "Same price for" if EN else "値上げゼロ", 104 if EN else 124, k)
        text(im, (540, 385), f"[{y if t > a else 40} YEARS!?]" if EN else f"[{y if t > a else 40}年間!?]", 164, k)
    a = S[4]; f1 = EV["fall"][0][9] + .3; f2 = EV["fall"][1][4] + .3; z = S[5] - .2
    if S[3] + .5 < t < S[4] - .2: tag(im, (540, 130), "Yearly fee" if EN else "年会費", 76, pop(t, S[3] + .5), RE)
    if f1 < t < z: x, y = anchor("prof", t); tag(im, (x, y - 95), "Profit" if EN else "営業利益", 60, pop(t, f1), "#3A6FD8")
    if f2 < t < z: x, y = anchor("fee", t); tag(im, (x, y - 95), "Fees" if EN else "会費", 60, pop(t, f2), "#E08A00")
    if a < t < z: text(im, (540, 1830), "*FY2026 company results, a US warehouse club" if EN else "※米国の会員制倉庫店の2026年度決算より", 38 if EN else 42)
def sound():
    for k in range(20): s_tick(.55 + k * .1, .12)
    s_ok(2.6); s_whoosh(EV["drink"], .35, .4); s_thud(EV["drink"] + .45, .3); s_pop(EV["drink"] + .5, 600)
    for k in range(3): s_whoosh(EV["rise"] + .25 + k * .22, .4, .6); s_pop(EV["rise"] + .7 + k * .22, 420 + 90 * k, .3)
    s_ng(EV["rise"] + 1.7, .2); s_whoosh(S[3] - .25, .5, .7)
    for x in EV["tap"]:
        if x < S[4] - .2: s_ok(x, .12)
    s_whoosh(S[4] - .25, .5, .7)
    for c, r in enumerate(EV["fall"]):
        for k, x in enumerate(r): add(sfx, x + .28, tone(900 + 60 * k + 300 * c, .25, .06, BELL), .12)
    s_whoosh(S[5] - .25, .5, .8); s_tada(EV["heart"])
    for k in range(4): s_pop(EV["heart"] + .5 + k * .5, 480 + 50 * k, .16)
    s_whoosh(EV["home"], .45, 1.0); s_tada(EV["home"] + 1.0, .1)
