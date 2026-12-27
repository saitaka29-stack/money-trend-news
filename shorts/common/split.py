"""全文音声を7文に切り分ける。 使い方: python3 split.py 全文.wav 作業フォルダ 言語(ja/en) 速さ 開始-終了 ×7
日本語は t0.wav〜、英語は t0_en.wav〜 に書き出す"""
import subprocess, sys
src, W, lang, tempo = sys.argv[1:5]
for i, r in enumerate(sys.argv[5:]):
    a, b = map(float, r.split("-")); out = f"{W}/t{i}{'' if lang == 'ja' else '_' + lang}.wav"
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", src, "-af", f"atrim={max(0, a - .04)}:{b + .08},asetpts=PTS-STARTPTS,atempo={tempo}", "-ar", "24000", "-ac", "1", out], check=True)
