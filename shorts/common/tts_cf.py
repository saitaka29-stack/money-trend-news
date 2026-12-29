"""英語の声：Cloudflare Workers AI の Aura-2 で1文ずつ t0.wav〜t6.wav を作る（Geminiの無料枠が切れたとき用）。
使い方: python3 tts_cf.py lines_en.json 作業フォルダ [声の名前] [速さ]"""
import json, os, subprocess, sys, urllib.request
L, W = json.load(open(sys.argv[1])), sys.argv[2]; V = sys.argv[3] if len(sys.argv) > 3 else "apollo"; SP = sys.argv[4] if len(sys.argv) > 4 else "1.0"
U = f"https://api.cloudflare.com/client/v4/accounts/{os.environ['CLOUDFLARE_ACCOUNT_ID']}/ai/run/@cf/deepgram/aura-2-en"
for i, s in enumerate(L):
    try: b = urllib.request.urlopen(urllib.request.Request(U, json.dumps(dict(text=s, speaker=V)).encode(), {"Content-Type": "application/json", "User-Agent": "curl/8"}), timeout=60).read()
    except Exception as e: sys.exit(f"{i} {e} {getattr(e, 'read', lambda: b'')().decode()[:400]}")
    open(f"{W}/n{i}.mp3", "wb").write(b); cut = "silenceremove=start_periods=1:start_threshold=-42dB:start_silence="
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", f"{W}/n{i}.mp3", "-af", f"{cut}0.03,areverse,{cut}0.12,areverse,atempo={SP}", "-ar", "24000", "-ac", "1", f"{W}/t{i}.wav"], check=True)
