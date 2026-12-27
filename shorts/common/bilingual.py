"""日本語と英語で同じ3D映像を使うための時間割。文ごとに長いほうへ合わせる。
W/ja/t0..6.wav と W/en/t0..6.wav を先に用意する。 使い方: python3 bilingual.py 作業フォルダ [最後の余白秒]
W/timeline.json（3D用）と W/ja・W/en/timeline.json（字幕用。dur は各言語の実際の長さ）を書く"""
import json, os, sys, wave
W = sys.argv[1]; TAIL = float(sys.argv[2]) if len(sys.argv) > 2 else .8
def sec(p): w = wave.open(p); return w.getnframes() / w.getframerate()
D = {l: [round(sec(f"{W}/{l}/t{i}.wav"), 3) for i in range(7)] for l in ("ja", "en")}
M = [max(a, b) for a, b in zip(D["ja"], D["en"])]; t = .1; S = []
for i, d in enumerate(M): S.append(round(t, 3)); t += d + (.3 if i < 6 else TAIL)
n = round(t * 12); B = dict(start=S, end=n / 12, frames=n, fps=12)
json.dump(dict(B, dur=M), open(f"{W}/timeline.json", "w"))
for l in D:
    s = S[:]; s[6] = round(s[6] + min(.45, (M[6] - D[l][6]) * .5), 3)     # 最後の文が短い言語は少し遅らせ、終わりの間を縮める
    json.dump(dict(B, start=s, dur=D[l]), open(f"{W}/{l}/timeline.json", "w"))
    for f in ("f", "MPLUSRounded1c-Black.ttf", "events.json", "anchors.json"):
        if not os.path.lexists(f"{W}/{l}/{f}"): os.symlink(f"../{f}", f"{W}/{l}/{f}")
print(S, D, n / 12, n)
