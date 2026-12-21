"""ショート動画の効果音（その場でプログラムで作る。著作権の心配なし）。

場面が切り替わる瞬間に、短い音を小さく鳴らしてテンポを出す。
  pop    … ふつうの場面（字幕がポンと出る）
  kira   … つかみ（キラーンと上がる音）
  pico   … ネコの考察・学べること・問いかけ（ピコンと気づく音）
"""
from __future__ import annotations

import wave
from pathlib import Path

import numpy as np

SR = 48000

SECTION_SFX = {"hook": "kira", "opinion": "pico", "lesson": "pico", "ask": "pico", "summary": "pico"}


def _tone(f0: float, f1: float, dur: float, decay: float) -> np.ndarray:
    t = np.arange(int(SR * dur)) / SR
    freq = f0 + (f1 - f0) * (t / dur)
    phase = 2 * np.pi * np.cumsum(freq) / SR
    env = np.exp(-t / decay) * np.minimum(1, t / 0.004)
    return np.sin(phase) * env


def sound(kind: str) -> np.ndarray:
    if kind == "kira":  # 上がっていく音＋きらきら
        x = _tone(700, 1900, 0.28, 0.12) * 0.6
        for k, f in enumerate((2400, 3000, 3600)):
            s = int(SR * (0.06 + 0.05 * k))
            b = _tone(f, f, 0.18, 0.05) * 0.25
            x[s:s + len(b)] += b[: len(x) - s]
        return x
    if kind == "pico":  # ピコン（2音）
        a, b = _tone(1320, 1320, 0.09, 0.04), _tone(1760, 1760, 0.16, 0.06)
        return np.concatenate([a, b]) * 0.5
    # pop：ポン（低めに下がる短い音）
    return _tone(900, 420, 0.11, 0.035) * 0.8


def write(kind: str, path: Path, volume: float = 0.35) -> Path:
    x = np.clip(sound(kind) * volume, -1, 1)
    with wave.open(str(path), "wb") as w:
        w.setnchannels(1)
        w.setsampwidth(2)
        w.setframerate(SR)
        w.writeframes((x * 32767).astype("<i2").tobytes())
    return path


def for_section(section: str) -> str:
    return SECTION_SFX.get(section, "pop")
