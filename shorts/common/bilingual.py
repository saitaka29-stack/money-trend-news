"""日英の声を文ごとに切り分け、同じ映像で使えるように尺をそろえる。
使い方: python3 bilingual.py 作業フォルダ   （W/all_ja.wav, W/all_en.wav, W/cuts.json = {"ja":[[開始,終了]×7], "en":[...]}）
出力: W/ja/t0〜t6.wav, W/en/t0〜t6.wav, W/timeline.json, W/{ja,en}/dur.json"""
import json, os, subprocess, sys, wave
W = sys.argv[1]; C = json.load(open(f"{W}/cuts.json")); FPS = 12; GAP, TAIL, MAXT = .3, .8, 1.22
def cut(lg, i, tempo):
    a, b = C[lg][i]; o = f"{W}/{lg}/t{i}.wav"; os.makedirs(f"{W}/{lg}", exist_ok=True)
    f = f"atrim={max(0, a - .06)}:{b + .1},asetpts=N/SR/TB,silenceremove=stop_periods=-1:stop_duration=0.22:stop_threshold=-38dB,atempo={tempo}"
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", f"{W}/all_{lg}.wav", "-af", f, "-ar", "24000", "-ac", "1", o], check=True)
    with wave.open(o) as w: return w.getnframes() / w.getframerate()
t = .1; S = []; D = []; dur = dict(ja=[], en=[])
if "slots" in C:      # 1文ごとの長さを先に決めておく方式（片方の声だけ先に作るとき）
    for i, m in enumerate(C["slots"]):
        for k in dur:
            if k not in C: continue
            d = cut(k, i, 1.08)
            if d > m: d = cut(k, i, min(1.3, 1.08 * d / m + .005))
            if d > m + .15: print("長すぎ", k, i, d, m)
            dur[k].append(round(d, 3))
        S.append(round(t, 3)); D.append(m); t += m + (GAP if i < 6 else TAIL)
for i in range(0 if "slots" in C else 7):
    base = {k: cut(k, i, 1.08) for k in dur}; tgt = max(min(base.values()), max(base.values()) * 1.08 / MAXT); m = 0
    for k in dur:
        d = cut(k, i, min(MAXT, 1.08 * base[k] / tgt)) if base[k] > tgt + .02 else base[k]
        dur[k].append(round(d, 3)); m = max(m, d)
    S.append(round(t, 3)); D.append(round(m, 3)); t += m + (GAP if i < 6 else TAIL)
n = round(t * FPS); json.dump(dict(start=S, dur=D, end=n / FPS, frames=n, fps=FPS), open(f"{W}/timeline.json", "w"))
for k in [k for k in dur if dur[k]]: json.dump(dur[k], open(f"{W}/{k}/dur.json", "w")); print(k, dur[k])
print(S, D, n / FPS, n)
