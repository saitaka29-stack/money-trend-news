"""声ができる前の下見用：文字数から長さを見積もり、無音の t0〜t6.wav と phrases.json を作る。使い方: python3 fake_voice.py 作業フォルダ"""
import json, re, sys, wave
W = sys.argv[1]; P = []
for i, s in enumerate(json.load(open(f"{W}/lines.json"))):
    ja = any("ぁ" <= c <= "ん" for c in s); t = 0; ps = []
    for x in [x for x in re.split(r"[、。:!?]\s*" if ja else r"[:!?]\s+|(?<=\D),\s|\.$|\.\s", s) if x and x.strip()]:
        d = max(.4, len(x) * .135 if ja else len(x) * .068); ps.append([round(t, 3), round(t + d, 3)]); t += d + .09
    P.append(ps)
    with wave.open(f"{W}/t{i}.wav", "wb") as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(24000); w.writeframes(b"\1\0" * int(ps[-1][1] * 24000))
json.dump(P, open(f"{W}/phrases.json", "w")); print([len(p) for p in P])
