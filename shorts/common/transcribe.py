"""音声を文字起こしする（確認用）。 使い方: python3 transcribe.py 音声ファイル ..."""
import base64, json, sys, urllib.request
for f in sys.argv[1:]:
    b = {"contents": [{"parts": [{"inlineData": {"mimeType": "audio/wav" if f.endswith("wav") else "audio/mp3", "data": base64.b64encode(open(f, "rb").read()).decode()}},
        {"text": "この音声の言葉を、漢字かな交じりでそのまま1行ずつ書き起こしてください。時刻は不要です。繰り返しや読み間違いもそのまま。言葉以外の音も一言で。"}]}]}
    for m in ("gemini-flash-lite-latest", "gemini-flash-latest"):
        try:
            r = urllib.request.Request(f"https://generativelanguage.googleapis.com/v1beta/models/{m}:generateContent", json.dumps(b).encode(), {"Content-Type": "application/json", "x-goog-api-key": "dummy"})
            print(f, m); print(json.load(urllib.request.urlopen(r, timeout=120))["candidates"][0]["content"]["parts"][0]["text"]); break
        except Exception as e: print(m, e)
