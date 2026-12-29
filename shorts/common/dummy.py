"""声ができる前の下見用に、仮の長さの t0.wav〜t6.wav と phrases.json を作る。 使い方: python3 dummy.py 作業フォルダ"""
import json, re, sys, wave
W = sys.argv[1]; P = []
for i, l in enumerate(json.load(open(f"{W}/lines.json"))):
    ja = any("ぁ" <= c <= "ん" for c in l); t, ps = 0, []
    for p in (re.findall(r"[^、。]+", l) if ja else re.findall(r"[^.?!]+", l)):
        d = max(.4, len(p) * (.135 if ja else .058)); ps.append([round(t, 3), round(t + d, 3)]); t += d + .09
    P.append(ps); n = int(24000 * (t - .09))
    with wave.open(f"{W}/t{i}.wav", "wb") as o: o.setnchannels(1); o.setsampwidth(2); o.setframerate(24000); o.writeframes(b"\1\1" * n)
json.dump(P, open(f"{W}/phrases.json", "w"))
