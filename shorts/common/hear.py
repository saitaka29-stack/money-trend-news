"""音声や動画の文字起こし（確認用）。 使い方: python3 hear.py ファイル..."""
import base64, json, subprocess, sys, urllib.request
parts = [{"text": "Transcribe each numbered audio clip verbatim in Japanese. One line per clip: number: text"}]
for i, p in enumerate(sys.argv[1:]):
    b = subprocess.run(["ffmpeg", "-loglevel", "error", "-i", p, "-ac", "1", "-ar", "16000", "-f", "wav", "-"], capture_output=True).stdout
    parts += [{"text": f"clip {i}"}, {"inlineData": {"mimeType": "audio/wav", "data": base64.b64encode(b).decode()}}]
for m in ("gemini-3.8-flash", "gemini-3.1-flash-lite", "gemini-2.5-flash", "gemini-flash-latest"):
    try:
        r = urllib.request.Request(f"https://generativelanguage.googleapis.com/v1beta/models/{m}:generateContent", json.dumps({"contents": [{"parts": parts}]}).encode(), {"Content-Type": "application/json"})
        print(m); print(json.load(urllib.request.urlopen(r, timeout=90))["candidates"][0]["content"]["parts"][0]["text"]); break
    except Exception as e: print(m, e)
