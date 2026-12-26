"""「夕焼けの海」シリーズの仕上げ：縦書き明朝の字幕、光のにじみ、ピアノ、波の音。
direct.py の先頭で exec して使う。CAP = [(文番号, 始まり割合, 終わり割合, "R"か"L", [右の行, 左の行, ...], 文字サイズ)]  [ ]で囲むと大きく金色"""
from PIL import ImageFilter, ImageChops, ImageEnhance
import os, re
_mf = {}
def mf(n): return _mf.setdefault(n, ImageFont.truetype(f"{W}/../ShipporiMincho-Bold.ttf", n))
def runs(col, size):
    """1行を (文字, 大きさ, 色) に分ける。2〜3桁の数字は横に並べたまま1文字分に収める"""
    out = []; big = False
    for q in re.findall(r"[\[\]]|\d+|.", col):
        if q in "[]": big = q == "["; continue
        out.append((q, int(size * (1.22 if big else 1)), "#FFE2A3" if big else "#FFFFFF"))
    return out
_lc = {}
def layer(cols, side, size):
    k = (tuple(cols), side, size)
    if k in _lc: return _lc[k]
    ink = Image.new("RGBA", (X, Y), (255, 255, 255, 0)); d = ImageDraw.Draw(ink); order = Image.new("L", (X, Y), 0); od = ImageDraw.Draw(order)
    while max(150 + i * int(size * .7) + sum(z * 1.09 for _, z, _c in runs(c, size)) for i, c in enumerate(cols)) > 1040: size -= 2
    gap = int(size * 1.62); n = len(cols); x0 = 925 - size // 2 if side == "R" else 150 + size // 2 + (n - 1) * gap; tot = sum(len(runs(c, size)) for c in cols); c_ = 0
    for i, c in enumerate(cols):
        x, y = x0 - i * gap, 150 + i * int(size * .7)
        for ch, z, colr in runs(c, size):
            f = mf(z); h = z * 1.09
            if ch.isdigit() and len(ch) > 1:
                w = f.getlength(ch); im = Image.new("RGBA", (int(w) + 8, int(z * 1.4)), (255, 255, 255, 0)); ImageDraw.Draw(im).text((im.width / 2, im.height / 2), ch, font=f, fill=colr, anchor="mm")
                w2 = min(im.width, int(z * 1.3)); im = im.resize((w2, im.height), Image.LANCZOS); ink.alpha_composite(im, (int(x - w2 / 2), int(y + h / 2 - im.height / 2)))
            else: d.text((x, y + h / 2), ch, font=f, fill=colr, anchor="mm", direction="ttb", features=["vert"])
            c_ += 1; od.rectangle((x - gap / 2, y - 4, x + gap / 2, y + h + 4), fill=int(c_ / tot * 250)); y += h
    a = ink.getchannel("A"); dark = a.filter(ImageFilter.MaxFilter(5)).filter(ImageFilter.GaussianBlur(9)).point(lambda v: min(255, int(v * 1.25)))
    _lc[k] = (ink, dark, np.asarray(order, np.float32) / 250, np.asarray(a, np.float32), np.asarray(dark, np.float32), tot); return _lc[k]
def put(im, cols, side, size, dt, left):
    ink, dark, order, a, dk, tot = layer(cols, side, size); sp = min(.045 * tot, .75)
    k = np.clip((dt + .06 - (order * sp - sp / tot)) / .16, 0, 1) * (order > 0) * min(1, max(0, left / .12)) if dt < sp + .3 or left < .12 else None
    if k is None: A_, K_ = ink.getchannel("A"), dark
    else:
        soft = np.asarray(Image.fromarray((k * 255).astype(np.uint8)).resize((270, 480)).filter(ImageFilter.BoxBlur(3)).resize((X, Y)), np.float32) / 255
        A_, K_ = Image.fromarray((a * k).astype(np.uint8)), Image.fromarray((dk * soft).astype(np.uint8))
    im.paste(Image.new("RGB", (X, Y), "#2A1B2E"), (0, 0), K_.point(lambda v: int(v * .62))); im.paste(ink.convert("RGB"), (0, 0), A_)
yy, xx = np.mgrid[0:Y, 0:X]; VIG = Image.fromarray((255 * (1 - .15 * np.clip(((xx / X - .5) ** 2 * 1.1 + (yy / Y - .48) ** 2 * 1.3) * 2.2, 0, 1))).astype(np.uint8)); VIG = Image.merge("RGB", (VIG,) * 3)
GR = [Image.fromarray((128 + np.random.default_rng(i).normal(0, 1.6, (Y // 2, X // 2))).clip(0, 255).astype(np.uint8)).resize((X, Y)) for i in range(6)]
def grade(im, n):
    s = im.resize((X // 4, Y // 4)); hi = s.point(lambda v: max(0, int((v - 205) * 3.2)))
    b = ImageChops.add(hi.filter(ImageFilter.GaussianBlur(5)), hi.filter(ImageFilter.GaussianBlur(20))).resize((X, Y), Image.BILINEAR).point(lambda v: int(v * .30))
    im = ImageChops.multiply(ImageChops.screen(im, b), VIG); g = GR[n % 6]; return ImageChops.add(im, Image.merge("RGB", (g,) * 3), 1, -128)
CRF = 22
NOTE = []       # [(始まり秒, 終わり秒, "※…")]
def FRAME(n):
    t = n / FPS; im = grade(Image.open(f"{W}/{os.environ.get('FRAMES', 'f')}/{fidx(t):04d}.png").convert("RGB").resize((X, Y), Image.LANCZOS), n); im = im.filter(ImageFilter.UnsharpMask(2, 60, 2)); im = ImageEnhance.Brightness(ImageEnhance.Color(im).enhance(1.1)).enhance(1.05)
    now = None
    for q in CAP:
        i, a, b, side, cols = q[:5]; size = q[5] if len(q) > 5 else 92; s, e = S[i] + D[i] * a - .04, S[i] + D[i] * b
        if s <= t < e: now = (cols, side, size, t - s + (.6 if i == 0 and a == 0 else 0), e - t)      # 1コマ目から謎の文字を見せる
    if now: put(im, *now)
    for a, b, s in NOTE:
        if a <= t < b:
            f = mf(min(36, int(36 * 930 / mf(36).getlength(s)))); w = f.getlength(s) / 2 + 26; q = im.crop((int(540 - w), 1468, int(540 + w), 1532))
            m = Image.new("L", q.size, 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, q.width - 1, 63), 14, fill=165); q.paste("#2A1B2E", (0, 0, *q.size), m); im.paste(q, (int(540 - w), 1468))
            ImageDraw.Draw(im).text((540, 1500), s, font=f, fill="white", anchor="mm")
    if FLASH:
        k = max([math.exp(-(t - a) * 7) * g for a, g in FLASH if t >= a] or [0])
        if k > .02: im = Image.blend(im, Image.new("RGB", (X, Y), "#FFF6EA"), min(.9, k))
    return im
FLASH = []      # [(秒, 強さ)] 画面がふわっと白くなる
def draw(im, t): pass
# ---------- 音 ----------
def piano(m, d=2.6, v=1.):
    f = 440 * 2 ** ((m - 69) / 12); n = int(d * R); t = np.arange(n) / R; x = np.zeros(n)
    for k, a in ((1, 1), (2, .42), (3, .2), (4, .1), (5, .05), (6, .025)): fk = f * k * math.sqrt(1 + .0004 * k * k); x += a * np.sin(2 * np.pi * fk * t) * np.exp(-t * (1.1 + .7 * k) * (f / 330) ** .35)
    x += .05 * np.convolve(rng.standard_normal(n), np.ones(30) / 30, "same") * np.exp(-t * 60); return x * np.minimum(1, t / .006) * np.minimum(1, (d - t) / .2) * v
def reverb(x, sec=2.2, wet=.3):
    n = int(sec * R); ir = rng.standard_normal(n) * np.exp(-np.arange(n) / R * 3.0); ir = np.convolve(ir, np.ones(8) / 8, "same"); ir /= np.sqrt((ir ** 2).sum()); L = len(x)
    y = np.fft.irfft(np.fft.rfft(x, L + n) * np.fft.rfft(ir, L + n), L + n); w = y[:L].copy(); w[:n] += y[L:L + n]; return x + wet * w
def MUSIC_FN(key, mel):
    """王道進行（IV-V-iii-vi）の分散和音に、ゆったりした旋律を重ねる。16小節で動画と同じ長さ、最初へつながる"""
    b_ = np.zeros(N); bar = END / 16; e = bar / 8; CH = [(5, 9, 12, 16), (7, 11, 14, 17), (4, 7, 11, 14), (9, 12, 16, 19)]; CH2 = [(5, 9, 12, 16), (7, 11, 14, 17), (0, 4, 7, 12), (0, 4, 7, 14)]
    for b in range(16):
        c = (CH2 if b % 8 >= 4 else CH)[b % 4]; t0 = b * bar; full = b >= 4
        for k, p in enumerate((0, 1, 2, 3, 2, 3, 2, 1)):
            if full or k % 2 == 0: add(b_, t0 + k * e, piano(key + c[p], 2.2, .15 if k else .2), 1, True)
        add(b_, t0, piano(key + c[0] - 12, 3, .3), 1, True)
        if full: n = int(bar * 1.15 * R); t = np.arange(n) / R; [add(b_, t0, np.sin(2 * np.pi * 440 * 2 ** ((key + p - 69) / 12) * t + .6 * np.sin(2 * np.pi * 4.6 * t)) * np.sin(np.pi * np.arange(n) / n) ** .7 * .035, 1, True) for p in c[:3]]
        for k, p in mel[b % len(mel)]: add(b_, t0 + k * e, piano(key + 12 + p, 2.8, .3), 1, True)
    b_ = reverb(b_); return b_ / np.abs(b_).max() * .95
def s_waves(g=.10):
    x = rng.standard_normal(N); F = np.fft.rfft(x); f = np.fft.rfftfreq(N, 1 / R); F *= 1 / (1 + (f / 500) ** 1.5) * (f > 60); x = np.fft.irfft(F, N); x /= x.std(); t = np.arange(N) / R
    k = max(1, round(END / 5.2)); sfx[:] += x * (.35 + .65 * (.5 - .5 * np.cos(2 * np.pi * k * t / END)) ** 1.6) * g
def s_chime(t, m=84, g=.12): add(sfx, t, tone(440 * 2 ** ((m - 69) / 12), 1.6, .5, BELL), g)
def s_shutter(t, g=.4): add(sfx, t, noise(.05, .01), g); add(sfx, t + .07, noise(.07, .015, 2), g); s_chime(t + .02, 91, .06)
def s_coin(t, g=.10): add(sfx, t, tone(2350, .5, .11, BELL), g); add(sfx, t + .05, tone(3130, .5, .13, BELL), g * .8)
def s_boom(t, g=.8):
    n = int(1.3 * R); q = np.arange(n) / R; add(sfx, t + .12, np.sin(2 * np.pi * (38 * q + 6 * (1 - np.exp(-q * 9)))) * np.exp(-q * 4.2), g); add(sfx, t + .12, noise(.9, .16, 40) * 3, g * .8)
    for k in range(26): add(sfx, t + .55 + rng.random() * 1.0, noise(.02, .004), .05 * g)
def s_water(t, g=.4): n = int(.9 * R); add(sfx, t, np.convolve(rng.standard_normal(n), np.ones(12) / 12, "same") * np.exp(-np.arange(n) / R * 5) * np.minimum(1, np.arange(n) / 900), g)
