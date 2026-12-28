"""漫画版の時間割。文ごとに間の長さを変えられる（オチの前に無音を作るため）。
使い方: python3 manga_timeline.py 作業フォルダ 設定.json ja|en"""
import json, sys, wave
W, C, L = sys.argv[1], json.load(open(sys.argv[2])), sys.argv[3]
t = .1; S = []; D = []
for i in range(7):
    w = wave.open(f"{W}/t{i}.wav"); d = w.getnframes() / w.getframerate(); S.append(round(t, 3)); D.append(round(d, 3)); t += d + C["gap"][i]
FPS = 12; n = round(t * FPS)
json.dump(dict(start=S, dur=D, end=n / FPS, frames=n, fps=FPS, lang=L, words=C[L]), open(f"{W}/timeline.json", "w")); print(S, D, n / FPS, n)
