"""3D画像に字幕・数字を載せ、音と合わせてMP4にする。
使い方: python3 compose.py 作業フォルダ フォント.ttf 出力.mp4   /   確認用の静止画: 最後に --still 秒,秒,..."""
import json, math, subprocess, sys
from PIL import Image, ImageDraw, ImageFont
W, FONT, OUT = sys.argv[1:4]
T = json.load(open(f"{W}/timeline.json")); S, D, END = T["start"], T["dur"], T["end"]
FPS = 24; X, Y = 1080, 1920
WH, YE, RE, DK = "#FFFFFF", "#FFE03A", "#FF4D4D", "#1A1420"
F = {}
def font(n): return F.setdefault(n, ImageFont.truetype(FONT, n))

# 字幕：(文番号, 開始割合, 終了割合, 行のリスト)。[ ] の中は黄色
CAP = [(0, 0, .5, ["回転寿司の[マグロ]"]), (0, .5, 1.08, ["実は、ほとんど", "[儲かりません]"]),
    (1, 0, .56, ["100円のうち", "原価は[約75円]"]), (1, .56, 1.05, ["残りは、たった[25円]"]),
    (3, 0, .3, ["秘密は[となりのお皿]"]), (3, .3, .66, ["たまごの原価は[15円]"]), (3, .66, 1.05, ["ツナサラダは[20円]"]),
    (4, 0, .34, ["[マグロ目当て]の", "お客さんが"]), (4, .34, .62, ["ほかのお皿も取ると"]), (4, .62, 1.07, ["3皿で[190円]残る！"]),
    (5, 0, .3, ["これが[粗利ミックス]"]), (5, .3, .53, ["[お客を呼ぶ]商品と"]), (5, .53, .76, ["[利益を出す]商品を"]), (5, .76, 1.05, ["分けて考える"]),
    (6, 0, .46, ["[全部で儲けなくて]", "いいんです"]), (6, .46, 1.13, ["だから今日も、", "[マグロは回っています]"])]

def pop(t, a, d=.22):
    x = (t - a) / d
    return 0 if x < 0 else 1 if x >= 1 else 1 + 2.2 * (x - 1) ** 3 + 1.2 * (x - 1) ** 2
def text(im, xy, line, size, k=1, col=WH, stroke=None, anchor="mm"):
    size = max(8, int(size * k)); f = font(size); st = int(size * .16) if stroke is None else stroke
    parts, cur, c = [], "", col
    for ch in line:
        if ch in "[]":
            if cur: parts.append((cur, c))
            cur = ""; c = YE if ch == "[" else col
        else: cur += ch
    if cur: parts.append((cur, c))
    d = ImageDraw.Draw(im); w = sum(f.getlength(p) for p, _ in parts); x = xy[0] - w / 2
    for off, only in ((7, True), (0, True), (0, False)):       # 影→ふち→文字
        px = x
        for p, c in parts:
            if only: d.text((px, xy[1] + off), p, font=f, fill=DK, stroke_width=st, stroke_fill=DK, anchor="lm")
            else: d.text((px, xy[1]), p, font=f, fill=c, anchor="lm")
            px += f.getlength(p)
def tag(im, xy, s, size, k, bg, fg=WH):
    size = max(8, int(size * k)); f = font(size); w = f.getlength(s) / 2 + size * .45; h = size * .78
    d = ImageDraw.Draw(im); x, y = xy
    d.rounded_rectangle((x - w, y - h + 8, x + w, y + h + 8), h * .5, fill=DK)
    d.rounded_rectangle((x - w, y - h, x + w, y + h), h * .5, fill=bg, outline=WH, width=5); d.text((x, y), s, font=f, fill=fg, anchor="mm")

def overlay(im, t):
    def on(a, b): return a <= t < b
    if t < S[1] - .15:                                       # 冒頭：最初のコマから大きく見せる
        k = 1 + .03 * math.sin(t * 6)
        text(im, (540, 330), "マグロは", 150, k); text(im, (540, 520), "[儲からない!?]", 160, k)
    u = S[1] + 1.35
    if on(S[1] + .8, u): text(im, (850, 860), "100円", 100, pop(t, S[1] + .8), YE)
    if on(u, S[2] - .3):
        k = pop(t, u); text(im, (860, 640), "原価", 68, k); text(im, (860, 740), "75円", 116, k, RE)
    if on(S[1] + 2.7, S[2] - .1):
        k = pop(t, S[1] + 2.7); text(im, (840, 1070), "残り", 60, k); text(im, (840, 1165), "25円", 104, k, YE)
    if on(S[2] - .05, S[3] - .1):
        k = pop(t, S[2] - .05, .3); text(im, (540, 420), "じゃあ、", 110, k); text(im, (540, 580), "[なんで出すの？]", 136, k)
    for x, a in ((349, S[3] + 1.75), (727, S[3] + 3.75)):
        if on(a, S[4] - .35):
            k = pop(t, a); text(im, (x, 330), "原価", 56, k); text(im, (x, 425), "15円" if x < 500 else "20円", 100, k, RE)
    m = S[4] + 2.75
    for x, y, s, a in ((237, 985, "25円", S[4] + .6), (540, 740, "85円", S[4] + .9), (848, 760, "80円", S[4] + 1.2)):
        if on(a, m): text(im, (x, y), s, 76, pop(t, a), YE)
    if on(m + 1.1, S[5] - .05):
        k = pop(t, m + 1.1, .3); text(im, (835, 600), "粗利", 70, k); text(im, (835, 720), "190円", 130, k, YE)
    if on(S[5], S[6] + .1):
        text(im, (540, 215), "[粗利ミックス]", 128, pop(t, S[5], .3))
        if t > S[5] + 1.75: tag(im, (225, 1130), "お客を呼ぶ", 50, pop(t, S[5] + 1.75), "#E5383B")
        if t > S[5] + 3.1: tag(im, (835, 1130), "利益を出す", 50, pop(t, S[5] + 3.1), "#F2B705", DK)
    if on(S[1], S[6]) and not on(S[5], S[6]):
        text(im, (540, 150), "※1皿100円の場合の目安。店や時期で変わります", 34, stroke=5)
    for i, a, b, lines in CAP:
        s, e = S[i] + D[i] * a, S[i] + D[i] * b
        if on(s, e):
            for j, l in enumerate(lines):
                text(im, (540, (330 if i == 1 else 1470) + (j - (len(lines) - 1) / 2) * 104), l, 84, min(1.06, .8 + .2 * pop(t, s, .15)))

def frame(n):
    t = n / FPS; im = Image.open(f"{W}/f/{min(int(t * T['fps'] + 1e-6), T['frames'] - 1):04d}.png").convert("RGB").resize((X, Y), Image.LANCZOS)
    overlay(im, t); return im
if "--still" in sys.argv:
    for v in sys.argv[-1].split(","): frame(int(float(v) * FPS)).save(f"{W}/still_{float(v):05.1f}.jpg", quality=88)
else:
    p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{X}x{Y}", "-r", str(FPS), "-i", "-",
        "-i", f"{W}/mix.wav", "-c:v", "libx264", "-preset", "medium", "-crf", "17", "-pix_fmt", "yuv420p", "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709",
        "-vf", "unsharp=5:5:0.5,scale=out_color_matrix=bt709", "-af", "loudnorm=I=-14:TP=-1.5:LRA=11", "-ar", "48000", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", "-t", str(END), OUT], stdin=subprocess.PIPE)
    for n in range(round(END * FPS)): p.stdin.write(frame(n).tobytes())
    p.stdin.close(); sys.exit(p.wait())
