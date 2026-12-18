"""ショート動画用のBGM。

- assets/bgm/ に mp3 / wav / m4a を置けば、それを使う（動画ごとに順番に切り替え）
  ※ YouTubeオーディオライブラリなど、YouTubeで使ってよい曲だけを置くこと
- 置いていなければ、このプログラムがその場でオリジナル曲を作る（著作権の心配なし）

作る曲は、明るめのローファイ風（エレピの和音＋ベース＋軽いドラム）。曲調は数パターンあり、
動画ごとに切り替わる。
"""
from __future__ import annotations

import wave
from pathlib import Path

import numpy as np

SR = 44100
AUDIO_EXT = {".mp3", ".wav", ".m4a", ".aac", ".ogg"}

# 音名 → MIDI番号
NOTE = {"C": 60, "C#": 61, "D": 62, "Eb": 63, "E": 64, "F": 65, "F#": 66, "G": 67, "Ab": 68, "A": 69, "Bb": 70, "B": 71}
CHORD = {"maj7": [0, 4, 7, 11], "m7": [0, 3, 7, 10], "7": [0, 4, 7, 10], "add9": [0, 4, 7, 14], "6": [0, 4, 7, 9]}

# 曲調のパターン（テンポ, 4小節の和音進行）
STYLES = [
    (104, [("F", "maj7"), ("G", "6"), ("E", "m7"), ("A", "m7")]),
    (110, [("C", "add9"), ("A", "m7"), ("F", "maj7"), ("G", "6")]),
    (100, [("D", "m7"), ("G", "7"), ("C", "maj7"), ("A", "m7")]),
    (112, [("Bb", "maj7"), ("C", "6"), ("A", "m7"), ("D", "m7")]),
]
# きらきらした分散和音（和音の何番目の音を8分音符で鳴らすか）。曲調ごとに変える
ARPS = [[0, 1, 2, 3, 2, 1, 2, 3], [0, 2, 1, 3, 0, 2, 3, 2], [3, 2, 1, 2, 0, 2, 1, 3], [0, 1, 3, 1, 2, 3, 2, 1]]


def _freq(midi: float) -> float:
    return 440.0 * 2 ** ((midi - 69) / 12)


def _env(n: int, attack: float, decay: float) -> np.ndarray:
    t = np.arange(n) / SR
    return np.minimum(1.0, t / attack) * np.exp(-t / decay)


def _epiano(freq: float, dur: float) -> np.ndarray:
    """やわらかいエレピ風の音（倍音少なめ＋ゆるい減衰）。"""
    n = int(dur * SR)
    t = np.arange(n) / SR
    tone = np.sin(2 * np.pi * freq * t) + 0.25 * np.sin(2 * np.pi * 2 * freq * t) + 0.08 * np.sin(2 * np.pi * 3 * freq * t)
    trem = 1 + 0.08 * np.sin(2 * np.pi * 4.5 * t)  # ゆらぎ
    return tone * trem * _env(n, 0.01, dur * 0.6)


def _bass(freq: float, dur: float) -> np.ndarray:
    n = int(dur * SR)
    t = np.arange(n) / SR
    return (np.sin(2 * np.pi * freq * t) + 0.15 * np.sin(2 * np.pi * 2 * freq * t)) * _env(n, 0.005, dur * 0.5)


def _pluck(freq: float) -> np.ndarray:
    """ベルのような明るく短い音（分散和音用）。"""
    n = int(0.35 * SR)
    t = np.arange(n) / SR
    tone = np.sin(2 * np.pi * freq * t) + 0.12 * np.sin(2 * np.pi * 3 * freq * t) * np.exp(-t * 25)
    return tone * _env(n, 0.002, 0.12)


def _snare(rng: np.random.Generator) -> np.ndarray:
    n = int(0.18 * SR)
    t = np.arange(n) / SR
    noise = np.diff(rng.standard_normal(n), prepend=0) * np.exp(-t * 28)
    body = np.sin(2 * np.pi * 190 * t) * np.exp(-t * 40)
    return 0.6 * noise + 0.5 * body


def _kick() -> np.ndarray:
    n = int(0.25 * SR)
    t = np.arange(n) / SR
    pitch = 50 + 70 * np.exp(-t * 30)
    return np.sin(2 * np.pi * np.cumsum(pitch) / SR) * np.exp(-t * 14)


def _hat(rng: np.random.Generator) -> np.ndarray:
    n = int(0.06 * SR)
    noise = rng.standard_normal(n)
    noise = np.diff(noise, prepend=0)  # 高い音だけ残す
    return noise * np.exp(-np.arange(n) / SR * 70)


def _add(buf: np.ndarray, sig: np.ndarray, start: float, gain: float) -> None:
    i = int(start * SR)
    if i >= len(buf):
        return
    j = min(len(buf), i + len(sig))
    buf[i:j] += sig[: j - i] * gain


def generate(seconds: float, style: int = 0, seed: int = 0) -> np.ndarray:
    """オリジナルのBGMを作る（ステレオ, -1〜1）。"""
    bpm, prog = STYLES[style % len(STYLES)]
    beat = 60 / bpm
    bar = beat * 4
    total = seconds + 2
    rng = np.random.default_rng(seed)
    left = np.zeros(int(total * SR))
    right = np.zeros_like(left)
    n_bars = int(np.ceil(total / bar))
    for b in range(n_bars):
        root, kind = prog[b % len(prog)]
        base = NOTE[root] - 12
        start = b * bar
        # 和音（左右に少し散らして広がりを出す）
        for k, iv in enumerate(CHORD[kind]):
            f = _freq(base + 12 + iv)
            pan = 0.35 + 0.3 * (k % 2)
            for hit in (0, 2.5):  # 1拍目と3拍目の裏で弾く
                s = _epiano(f, bar * 0.55)
                _add(left, s, start + hit * beat, 0.09 * (1 - pan) * 2)
                _add(right, s, start + hit * beat, 0.09 * pan * 2)
        # 分散和音（高い音域・左右に振る）
        tones = CHORD[kind]
        for e, idx in enumerate(ARPS[style % len(ARPS)]):
            f = _freq(base + 24 + tones[idx % len(tones)])
            s = _pluck(f)
            pan = 0.3 if e % 2 else 0.7
            _add(left, s, start + e * beat / 2, 0.075 * (1 - pan) * 2)
            _add(right, s, start + e * beat / 2, 0.075 * pan * 2)
        # ベース
        for beat_i, oct_up in ((0, 0), (1.5, 0), (2, 0), (3, 12)):
            s = _bass(_freq(base + oct_up), beat * 0.9)
            _add(left, s, start + beat_i * beat, 0.16)
            _add(right, s, start + beat_i * beat, 0.16)
        # ドラム（キック・スネア・ハイハット）
        for k in (0, 2.5):
            _add(left, _kick(), start + k * beat, 0.26)
            _add(right, _kick(), start + k * beat, 0.26)
        for k in (1, 3):
            sn = _snare(rng)
            _add(left, sn, start + k * beat, 0.16)
            _add(right, sn, start + k * beat, 0.16)
        for e in range(8):
            g = 0.07 if e % 2 else 0.11
            swing = 0.04 * beat if e % 2 else 0
            h = _hat(rng)
            _add(left, h, start + e * beat / 2 + swing, g * 0.8)
            _add(right, h, start + e * beat / 2 + swing, g * 1.2)
    stereo = np.stack([left, right], axis=1)[: int(seconds * SR)]
    stereo = np.tanh(stereo)  # 軽く丸めて音割れ防止
    peak = np.max(np.abs(stereo)) or 1.0
    return stereo / peak * 0.8


def write_wav(samples: np.ndarray, path: Path) -> Path:
    pcm = (np.clip(samples, -1, 1) * 32767).astype("<i2")
    with wave.open(str(path), "wb") as w:
        w.setnchannels(2)
        w.setsampwidth(2)
        w.setframerate(SR)
        w.writeframes(pcm.tobytes())
    return path


def user_tracks(folder: Path) -> list[Path]:
    """assets/bgm/ に置かれた曲の一覧。"""
    if not folder.is_dir():
        return []
    return sorted(p for p in folder.iterdir() if p.suffix.lower() in AUDIO_EXT)


def pick(index: int, seconds: float, folder: Path, tmp: Path) -> Path:
    """動画 index 番目に使うBGMを返す（置かれた曲があればそれ、なければ作る）。"""
    tracks = user_tracks(folder)
    if tracks:
        return tracks[index % len(tracks)]
    return write_wav(generate(seconds, style=index, seed=index), tmp / f"bgm{index}.wav")
