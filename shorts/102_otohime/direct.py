# 音姫：字幕・ラベル・音
import beat as Z
C = 1590; BAR = END / T["bars"]; e8 = BAR / 8; HOOK = [(0, 1, 7), (1, 1, 4), (2, 2, 12), (4, 1, 9), (5, 1, 7), (6, 2, 4)]
JA = [(0, 7.4, "ジャーーーッ!")]
CAP = [(0, 0, .34, C, ["この音、実は…"]), (0, .34, 1.1, C, ["水が[一滴も]", "流れていません"]),
    (1, 0, .4, C, ["昔、音を", "[聞かれたくなくて]"]), (1, .4, .72, C, ["1回のトイレで", "[2、3回流す]人が"]), (1, .72, 1.06, C, ["多くいました"]),
    (2, 0, .55, C, ["当時は", "1回流すだけで"]), (2, .55, 1.1, C, ["水を[約13リットル]"]),
    (3, 0, .54, C, ["そこで[1988年]に", "出たのが"]), (3, .54, .85, C, ["[流す音だけ]を出す"]), (3, .85, 1.12, C, ["[音姫]です"]),
    (4, 0, .43, C, ["「水を節約して」と"]), (4, .43, 1.12, C, ["[お願いした]のでは", "ありません"]),
    (5, 0, .66, C, ["[恥ずかしい]という", "困りごとを"]), (5, .66, 1.1, C, ["[音で消した]んです"]),
    (6, 0, .55, C, ["人を動かすのは", "[お願いより仕組み]"]), (6, .55, 1.12, C, ["だから今日も", "[姫は歌っています]"])]
def draw(im, t):
    if t < S[0] + D[0]:
        k = 1 + .03 * math.sin(t * 2 * math.pi / (BAR / 4)); text(im, (540, 200), "ジャーッと鳴るのに", 92, 1); text(im, (540, 360), "[水が出ない!?]", 140, k)
    for o in (0, END - 3 * e8):
        for p, d, w in JA:
            a = o + p * e8
            if a <= t < a + d * e8: text(im, (540, 620 if o == 0 else 480), w, 150, pop(t, a, .12), "#7FDCFF")
    if S[0] + D[0] * .5 <= t < S[1] - .2: tag(im, (540, 1400), "水：0リットル", 72, pop(t, S[0] + D[0] * .5), "#3A86FF")
    for i, a in enumerate(EV["fl"]):
        if a <= t < S[2] - .15 and (i == 2 or t < EV["fl"][i + 1]): text(im, (540, 300), f"[{i + 1}回目!]", 170, pop(t, a, .15))
    if EV["bott"][0] + .2 <= t < S[3] - .15: n = sum(t >= b + .2 for b in EV["bott"]); text(im, (540, 300), f"[{n}]リットル", 170, 1)
    if S[2] <= t < S[3] - .15: text(im, (540, 1840), "※当時の水の量と回数は、TOTOに取材した記事の数字です", 36, 1)
    if EV["pop"] + .1 <= t < S[4] - .15: text(im, (540, 260), "[音の姫]、登場！", 124, pop(t, EV["pop"] + .1))
    if EV["fall"] + .1 <= t < S[5] - .15: text(im, (540, 300), "お願い[じゃない!]", 120, pop(t, EV["fall"] + .1))
    if S[5] + .2 <= t < S[6] - .15:
        m = t >= EV["calm"]; x, y = anchor("lady", t); tag(im, (x, y), "ほっ♪" if m else "恥ずかしい…", 60, pop(t, EV["calm"] if m else S[5] + .2), GR if m else RE)
    if S[6] + .1 <= t < EV["home"] + .2: text(im, (540, 230), "[お願い]より[仕組み]", 112, pop(t, S[6] + .1))
def BGM():
    s = Z.Song(END, T["bars"], 65, [(0, 4, 7), (-3, 0, 4), (5, 9, 12), (-5, -1, 2)], HOOK, Z.hime)
    a, b = int(EV["pop"] / BAR), T["bars"]; s.groove(lambda i: 2 if i >= a else 0)
    c = math.ceil(EV["pop"] / (BAR / 4)) * BAR / 4; s.sing(c, .5)
    for i in range(b):
        if i * BAR > c + BAR * .9 and i < b - 1: s.sing(i * BAR, .11)
    return s.mix()
BGM_G = .42
def sound():
    for p, d, _ in JA: add(sfx, p * e8, Z.flush(d * e8 + .12), 1)
    add(sfx, END - 3 * e8, Z.flush(2.9 * e8), .45)
    s_whoosh(S[1] - .2, .4); s_pop(S[0] + D[0] * .5, 520)
    for a in EV["fl"]: add(sfx, a, Z.flush(.8), .42); s_pop(a, 420)
    s_whoosh(S[2] - .2, .4)
    for i, b in enumerate(EV["bott"]): s_pop(b + .2, 330 * 2 ** (i / 12), .3)
    s_whoosh(S[3] - .2, .4); s_tada(EV["pop"], .14); s_whoosh(S[4] - .2, .4); s_whoosh(EV["fall"], .3, .35); s_thud(EV["fall"] + .33); s_whoosh(S[5] - .2, .4); s_ok(EV["calm"], .22); s_pop(S[6] + .1, 560); s_whoosh(EV["home"], .5, .9)
