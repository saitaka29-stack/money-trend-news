"""lines.json の文を1つずつ音声にし、前後の無音を切る（t0.wav, t1.wav ...）。
使い方: python3 tts.py lines.json 作業フォルダ [番号 ...]   無料枠の回数制限に当たったら待って再試行する"""
import base64, json, subprocess, sys, time, urllib.error, urllib.request, wave
MODEL = "gemini-3.1-flash-tts-preview"   # 3.8系は読み方の指示文まで読み上げるため使わない
STYLE = "明るくテンポのよい、YouTubeショートの解説ナレーション。早口ぎみで、はきはきと、親しみやすく読んでください: "
lines, W = json.load(open(sys.argv[1])), sys.argv[2]
for i in [int(a) for a in sys.argv[3:]] or range(len(lines)):
    body = {"contents": [{"parts": [{"text": STYLE + lines[i]}]}], "generationConfig": {"responseModalities": ["AUDIO"],
        "speechConfig": {"voiceConfig": {"prebuiltVoiceConfig": {"voiceName": "Puck"}}}}}
    for n in range(8):
        try:
            r = urllib.request.Request(f"https://generativelanguage.googleapis.com/v1beta/models/{MODEL}:generateContent", json.dumps(body).encode(), {"Content-Type": "application/json"})
            raw = base64.b64decode(json.load(urllib.request.urlopen(r, timeout=50))["candidates"][0]["content"]["parts"][0]["inlineData"]["data"]); break
        except urllib.error.HTTPError as e:
            m = e.read().decode(); print(i, e.code, [l.strip()[:150] for l in m.split("\n") if "quotaId" in l or "retryDelay" in l], flush=True)
            if "PerDay" in m: sys.exit("1日の上限に達しました")
            time.sleep(21)
        except Exception as e: print(i, e, flush=True)
    else: sys.exit(f"{i} 失敗")
    with wave.open(f"{W}/n{i}.wav", "wb") as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(24000); w.writeframes(raw)
    cut = "silenceremove=start_periods=1:start_threshold=-42dB:start_silence="
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", f"{W}/n{i}.wav", "-af", f"{cut}0.03,areverse,{cut}0.12,areverse", f"{W}/t{i}.wav"], check=True)
    print(i, round(wave.open(f"{W}/t{i}.wav").getnframes() / 24000, 2), flush=True)
