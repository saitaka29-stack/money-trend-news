# 298円の値札：怪談風。明朝体の字幕、停電の切り替え、オルゴールと低い響き（common/overlay.py から読み込まれる）
from PIL import ImageChops, ImageFilter
C = 1665; FONT[0] = "mincho.ttf"      # Shippori Mincho B1（Google Fonts）
BLOOD = "#FF4A4A"
CAP = [(0, .2, .55, C, ["これは、[夜のスーパー]で"]), (0, .55, 1.05, C, ["[本当にある]話です"]),
    (1, 0, .23, C, ["[298円]"]), (1, .23, .46, C, ["[498円]"]), (1, .46, .65, C, ["[980円]"]), (1, .65, 1.02, C, ["なぜか、いつも", "[少しだけ]足りない"]),
    (2, 0, 1.12, C, ["消えた[2円]は", "どこへ行ったのか"]),
    (3, 0, .7, C, ["実は、お店が", "[わざと]消した"]), (3, .7, 1.05, C, ["…と言われています"]),
    (4, 0, .4, C, ["人は、[左の数字]に", "引っぱられる"]), (4, .4, .68, C, ["だから、", "300円台ではなく"]), (4, .68, 1.05, C, ["[200円台]に", "見えるのです"]),
    (5, 0, .28, C, ["アメリカの実験では"]), (5, .28, .56, C, ["44ドルの服より"]), (5, .56, 1.05, C, ["[49ドル]の服のほうが", "売れました"]),
    (6, 0, .43, C, ["値段は、[左の数字]が", "語りかける"]), (6, .45, .79, C, ["ほら、あなたのカゴにも"])]
def ghost(im, xy, l, n, k=1, a=WH, b=BLOOD, glow=True):
    """にじむ赤い影つきの明朝体"""
    n = int(n * k); f = font(n); plain = l.replace("[", "").replace("]", ""); w = f.getlength(plain); x0 = xy[0] - w / 2; h = int(n * 1.8)
    box_ = (max(0, int(x0 - 50)), int(xy[1] - h / 2)); m = Image.new("L", (min(X, int(w + 100)), h), 0)
    ImageDraw.Draw(m).text((x0 - box_[0], h / 2), plain, font=f, fill=255, anchor="lm", stroke_width=14)
    im.paste("#3A0008", box_, m.filter(ImageFilter.GaussianBlur(13)).point(lambda v: min(255, int(v * 1.5))))
    d = ImageDraw.Draw(im); x = x0; c = a
    for ch in l:
        if ch in "[]": c = b if ch == "[" else a; continue
        d.text((x, xy[1]), ch, font=f, fill=c, anchor="lm", stroke_width=9, stroke_fill="#0A0610"); x += f.getlength(ch)
def caption(im, t, s, e, y, lines):
    j = 5 * math.sin(t * 53) * max(0, 1 - (t - s) / .25)
    for i, l in enumerate(lines): ghost(im, (540 + j, y + (i - (len(lines) - 1) / 2) * 122), l, 92)
def note(im, s): FONT[0] = "MPLUSRounded1c-Black.ttf"; text(im, (540, 95), s, 38, stroke=5); FONT[0] = "mincho.ttf"

yy, xx = np.mgrid[0:Y, 0:X]; _v = np.clip(1.12 - .62 * (((xx - 540) / 760) ** 2 + ((yy - 900) / 1250) ** 2), .22, 1)
VIG = Image.fromarray((_v * 255).astype(np.uint8)).convert("RGB")
HEAD = Image.fromarray((np.clip((640 - yy) / 90, 0, .93) * 255).astype(np.uint8))      # 冒頭の文字の後ろを暗くする
def light(t):
    """停電の明るさ。場面の切れ目で消えて、チカチカと戻る"""
    v = 1.
    for c in EV["cuts"] + [0, EV["hora"]]:
        u = t - c
        if -.1 < u < .06: v = 0
        elif .06 <= u < .3: v = min(v, (.85, .15, 1, .45, 1, 1)[int((u - .06) / .041) % 6])
    if t < .2: v = max(v, .55)
    if t > END - .14: v = .25
    return v
def draw(im, t):
    im.paste(ImageChops.multiply(im, VIG)); v = light(t)
    if v < 1: im.paste(Image.eval(im, lambda p: int(p * v)))
    if t < 1.65: im.paste("#070A18", (0, 0), HEAD)
    if t < 1.65: ghost(im, (540, 250), "[2円]、", 210, 1 + .02 * math.sin(t * 7)); ghost(im, (540, 480), "足りない…", 170, 1 + .02 * math.sin(t * 7))
    if S[4] + D[4] * .42 < t < S[5] - .16:
        q = t > S[4] + D[4] * .68; u = S[4] + D[4] * (.68 if q else .42)
        ghost(im, (540, 215), "[200円台]" if q else "300円台？", 170, pop(t, u))
    if t > S[5] - .1 and t < S[6] - .16: note(im, "※Anderson & Simester（2003年）")
    if S[3] + .3 < t < S[5] - .16: note(im, "※効果の大きさには諸説あります")
    if EV["win"] + .2 < t < S[6] - .16: x, y = anchor("s49", t); ghost(im, (x + 45, y - 110), "[売れた]", 105, pop(t, EV["win"] + .2))
    if t > EV["grin"]:
        k = pop(t, EV["grin"], .12); ghost(im, (540 + 7 * math.sin(t * 47) * max(0, 1 - (t - EV["grin"]) * 2), 330), "[298円]", 260, k)

def box_(m, d=2.2):
    """音程が少しゆれるオルゴール"""
    f = 440 * 2 ** ((m - 69) / 12); n = int(d * R); t = np.arange(n) / R; p = 2 * np.pi * f * (t + .0006 * np.sin(t * 9))
    return (np.sin(p) + .35 * np.sin(p * 3.01) * np.exp(-t * 7) + .2 * np.sin(p * 5.4) * np.exp(-t * 12)) * np.exp(-t * 2.4) * np.minimum(1, np.arange(n) / 40)
def bgm():
    b = np.zeros(N); e = END / 72; t = np.arange(N) / R; c = lambda f: round(f * END) / END     # つなぎ目で音がとぎれない高さにそろえる
    b += .16 * (np.sin(2 * np.pi * c(55) * t) + .6 * np.sin(2 * np.pi * c(58.3) * t) + .4 * np.sin(2 * np.pi * c(82.4) * t)) * (.75 + .25 * np.sin(2 * np.pi * c(.25) * t))
    P = [81, 76, 84, 83, 76, 80, 81, None, None, 77, 72, 81, 80, 71, 77, 76, None, None]
    for i in range(72):
        m = P[i % 18]
        if m: add(b, i * e, box_(m - (0 if i // 18 % 2 else 0)), .2, True)
    return b
def sting(t, g=.5):
    n = int(1.1 * R); q = np.arange(n) / R; add(sfx, t, sum(np.sign(np.sin(2 * np.pi * f * q + 3 * np.sin(q * 34))) for f in (622, 659, 932, 988)) * .09 * np.exp(-q * 3.2) * np.minimum(1, q / .01), g)
def heart(t, g=.8): add(sfx, t, tone(52, .3, .09, ((1, 1), (2, .4))), g); add(sfx, t + .22, tone(47, .3, .08, ((1, 1), (2, .4))), g * .7)
def buzz(t):
    n = int(.26 * R); q = np.arange(n) / R; add(sfx, t, np.sign(np.sin(2 * np.pi * 100 * q)) * (np.sin(2 * np.pi * 13 * q) > -.2) * .12 + .05 * rng.standard_normal(n), .4)
def sound():
    s_thud(.05, .8); s_pop(.4, 900, .16)
    for c in EV["cuts"]: s_thud(c - .1, .5); buzz(c + .06)
    for i, s in enumerate(EV["show"]): s_thud(s, .55); s_pop(s, 260 + 40 * i, .25)
    for k in range(5): s_tick(1.75 + k * .24, .14)
    s_whoosh(S[2] - .2, .5, 1.6); s_whoosh(EV["sw"] - .3, .7, .7); sting(EV["sw"] + .1, .3)
    s_thud(EV["rise"] + .5, .9); s_whoosh(EV["rise"], .6, .8); s_whoosh(S[4] + D[4] * .2, .5, 1.6)
    for k in range(6): heart(S[4] + .3 + k * .95)
    s_pop(S[5] + D[5] * .57, 500, .3); [s_pop(EV["win"] + i * .09, 420 + 35 * i, .26) for i in range(1, 8)]; s_ok(EV["win"] + .7, .2)
    for k in range(4): heart(S[6] + .2 + k * .8, .7)
    s_thud(EV["hora"], .6); buzz(EV["hora"] + .06); sting(EV["grin"], .75); s_thud(EV["grin"], 1)
