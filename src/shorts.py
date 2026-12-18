"""YouTubeショート動画（縦型・1本30〜45秒）を、配信内容（Digest）から自動で作る。

1トピック = 1本の動画。画面は4枚の紙芝居で、それぞれにAIの読み上げ音声がつく。

  ① つかみ   … 見出しを大きく
  ② そもそも何？
  ③ どこにチャンス？
  ④ まとめ   … キーワード＋「毎週LINEで無料配信中」の案内

読み上げは Gemini の音声合成を使う（GEMINI_API_KEY）。使えないときは音声なしで作るので、
あとから CapCut / VREW などで自分の声やBGMを足せばよい。
"""
from __future__ import annotations

import base64
import hashlib
import logging
import os
import re
import shutil
import subprocess
import tempfile
import time
import wave
from dataclasses import dataclass
from pathlib import Path

import requests
from PIL import Image, ImageDraw, ImageFont

from . import bgm
from .models import Digest, Topic

log = logging.getLogger(__name__)

W, H = 1080, 1920
BGM_DIR = Path(__file__).parent.parent / "assets/bgm"  # ここに置いた曲をBGMに使う（無ければ自動で作る）
FPS = 30
# ショートの画面下（タイトル・ボタン）と右側（いいね等）に隠れない範囲に文字を置く
MARGIN_X = 90
TEXT_RIGHT = W - 150
FONT_CANDIDATES = [
    "/usr/share/fonts/opentype/ipafont-gothic/ipag.ttf",
    "/usr/share/fonts/truetype/fonts-japanese-gothic.ttf",
    "/System/Library/Fonts/ヒラギノ角ゴシック W6.ttc",
    "C:/Windows/Fonts/meiryob.ttc",
]

BG_TOP = (14, 24, 48)
BG_BOTTOM = (28, 52, 96)
WHITE = (255, 255, 255)
YELLOW = (255, 214, 0)
GREEN = (0, 200, 120)
SKY = (80, 170, 255)
GRAY = (190, 200, 215)
LINE_GREEN = (6, 199, 85)

CATEGORY_LABEL = {"new_business": "新ビジネス", "money": "お金", "opportunity": "チャンス"}

TTS_MODEL = "gemini-2.5-flash-preview-tts"
TTS_VOICE = "Kore"
TTS_STYLE = "明るく、テンポよく、ニュース解説の口調で読み上げてください。段落の間は1秒ほど間をあけてください：\n"

# 行頭に来てはいけない文字（禁則）
NO_LINE_START = set("、。，．！？!?）」』】ーぁぃぅぇぉっゃゅょァィゥェォッャュョ…・：:")

EMOJI_RE = re.compile(
    "[\U0001F000-\U0001FAFF\u2600-\u27BF\u2B00-\u2BFF\uFE0F\u200D\u20E3]+", flags=re.UNICODE
)


def clean(text: str) -> str:
    """絵文字と余分な空白を取る（フォントに絵文字が無いため）。"""
    return re.sub(r"\s+", " ", EMOJI_RE.sub("", text)).strip()


# ---------------------------------------------------------------- 文字の折り返し
def wrap(text: str, font: ImageFont.FreeTypeFont, max_width: int) -> list[str]:
    """日本語を1文字ずつ詰めて折り返す。句読点などは行頭に来ないよう前の行に入れる。"""
    lines: list[str] = []
    cur = ""
    for ch in text:
        if font.getlength(cur + ch) <= max_width or not cur or ch in NO_LINE_START:
            cur += ch
        else:
            lines.append(cur)
            cur = ch
    if cur:
        lines.append(cur)
    return lines


def _font(size: int) -> ImageFont.FreeTypeFont:
    for path in FONT_CANDIDATES:
        if Path(path).exists():
            return ImageFont.truetype(path, size)
    raise FileNotFoundError("日本語フォントが見つかりません（IPAゴシックを入れてください：apt install fonts-ipafont-gothic）")


def _fit(text: str, max_width: int, max_lines: int, sizes: list[int]) -> tuple[ImageFont.FreeTypeFont, list[str]]:
    """指定行数に収まる一番大きい文字サイズを選ぶ。"""
    for size in sizes:
        font = _font(size)
        lines = wrap(text, font, max_width)
        if len(lines) <= max_lines:
            return font, lines
    font = _font(sizes[-1])
    return font, wrap(text, font, max_width)[:max_lines]


# ---------------------------------------------------------------- 画面（紙芝居）
def _canvas() -> tuple[Image.Image, ImageDraw.ImageDraw]:
    img = Image.new("RGB", (W, H), BG_TOP)
    d = ImageDraw.Draw(img)
    for y in range(H):  # 縦のグラデーション
        t = y / H
        d.line([(0, y), (W, y)], fill=tuple(int(a + (b - a) * t) for a, b in zip(BG_TOP, BG_BOTTOM)))
    return img, d


def _header(d: ImageDraw.ImageDraw, issue_date: str, step: int, total: int) -> None:
    f = _font(40)
    d.text((MARGIN_X, 150), "読まなくていい週刊", font=f, fill=GRAY)
    d.text((MARGIN_X, 200), "お金・トレンド新聞", font=_font(56), fill=WHITE, stroke_width=1, stroke_fill=WHITE)
    d.text((MARGIN_X, 275), f"{issue_date}号", font=f, fill=GRAY)
    # 進み具合（4つの点）
    for i in range(total):
        x = W - 150 - (total - 1 - i) * 44
        color = YELLOW if i <= step else (70, 90, 130)
        d.ellipse([x, 200, x + 26, 226], fill=color)


def _pill(d: ImageDraw.ImageDraw, x: int, y: int, text: str, bg, fg=(10, 20, 40), size: int = 54) -> int:
    f = _font(size)
    w = int(f.getlength(text))
    d.rounded_rectangle([x, y, x + w + 60, y + size + 40], radius=(size + 40) // 2, fill=bg)
    d.text((x + 30, y + 18), text, font=f, fill=fg, stroke_width=1, stroke_fill=fg)
    return y + size + 40


def _lines(d: ImageDraw.ImageDraw, x: int, y: int, lines: list[str], font, fill, gap: float = 1.45,
           highlight=None) -> int:
    step = int(font.size * gap)
    for line in lines:
        if highlight:  # 蛍光ペン風の下線
            w = int(font.getlength(line))
            d.rectangle([x - 6, y + int(font.size * 0.62), x + w + 6, y + int(font.size * 1.08)], fill=highlight)
        d.text((x, y), line, font=font, fill=fill, stroke_width=2, stroke_fill=fill)
        y += step
    return y


def render_slides(t: Topic, issue_date: str) -> list[Image.Image]:
    """1トピック分の4枚の画面を作る。"""
    width = TEXT_RIGHT - MARGIN_X
    slides = []

    # ① つかみ：見出し
    img, d = _canvas()
    _header(d, issue_date, 0, 4)
    y = _pill(d, MARGIN_X, 640, f"今週の{CATEGORY_LABEL.get(t.category, 'ニュース')}ニュース", YELLOW)
    font, lines = _fit(clean(t.headline), width, 4, [120, 108, 96, 84])
    _lines(d, MARGIN_X, y + 70, lines, font, WHITE, gap=1.38, highlight=(200, 60, 90))
    slides.append(img)

    # ② そもそも何？ / ③ どこにチャンス？
    for step, (label, color, body) in enumerate(
        [("そもそも何？", SKY, t.what), ("どこにチャンス？", GREEN, t.chance)], start=1
    ):
        img, d = _canvas()
        _header(d, issue_date, step, 4)
        f_head, head_lines = _fit(clean(t.headline), width, 2, [52, 46, 40])
        y = _lines(d, MARGIN_X, 520, head_lines, f_head, GRAY, gap=1.3)
        y = _pill(d, MARGIN_X, y + 40, label, color, size=64)
        font, lines = _fit(clean(body), width, 7, [84, 76, 68, 60])
        _lines(d, MARGIN_X, y + 70, lines, font, WHITE, gap=1.5)
        slides.append(img)

    # ④ まとめ：キーワード＋LINE案内
    img, d = _canvas()
    _header(d, issue_date, 3, 4)
    y = _pill(d, MARGIN_X, 480, "注目キーワード", YELLOW, size=50)
    y += 40
    f_kw = _font(60)
    for kw in t.keywords[:3]:
        d.text((MARGIN_X, y), f"# {clean(kw).lstrip('#')}", font=f_kw, fill=WHITE, stroke_width=1, stroke_fill=WHITE)
        y += 90
    # LINEの案内カード
    y += 50
    d.rounded_rectangle([MARGIN_X - 20, y, TEXT_RIGHT + 40, y + 420], radius=36, fill=LINE_GREEN)
    f1, f2 = _font(58), _font(46)
    d.text((MARGIN_X + 20, y + 45), "こんな話題を毎週5本", font=f1, fill=WHITE, stroke_width=2, stroke_fill=WHITE)
    d.text((MARGIN_X + 20, y + 125), "LINEで無料配信中", font=f1, fill=WHITE, stroke_width=2, stroke_fill=WHITE)
    d.text((MARGIN_X + 20, y + 215), "毎週月曜の朝・1分で読める", font=f2, fill=(230, 255, 240))
    d.text((MARGIN_X + 20, y + 300), "▼ 概要欄から友だち追加", font=f2, fill=YELLOW, stroke_width=1, stroke_fill=YELLOW)
    y += 470
    f_s = _font(36)
    if t.source:
        d.text((MARGIN_X, y), f"出典：{t.source}", font=f_s, fill=GRAY)
        y += 55
    d.text((MARGIN_X, y), "※投資判断はご自身でお願いします", font=f_s, fill=GRAY)
    slides.append(img)
    return slides


# ---------------------------------------------------------------- 読み上げ
CTA_NARRATION = "こんな話題を、毎週月曜の朝、5本まとめてLINEで無料配信しています。概要欄から友だち追加してね！"


def narrations(t: Topic) -> list[str]:
    """4枚それぞれの読み上げ原稿。"""
    return [
        clean(t.headline),
        "そもそも何かというと、" + clean(t.what),
        "どこにチャンスがあるのか。" + clean(t.chance),
        CTA_NARRATION,
    ]


class QuotaExhausted(RuntimeError):
    """今日の無料枠を使い切った（明日まで待つ必要がある）。"""


def tts(text: str, out: Path, retries: int = 7) -> bool:
    """Geminiで読み上げ音声（wav）を作る。作れなければ False。"""
    key = os.getenv("GEMINI_API_KEY", "")
    body = {
        "contents": [{"parts": [{"text": TTS_STYLE + text}]}],
        "generationConfig": {
            "responseModalities": ["AUDIO"],
            "speechConfig": {"voiceConfig": {"prebuiltVoiceConfig": {"voiceName": os.getenv("TTS_VOICE", TTS_VOICE)}}},
        },
    }
    url = f"https://generativelanguage.googleapis.com/v1beta/models/{TTS_MODEL}:generateContent"
    for attempt in range(retries):
        try:
            r = requests.post(url, json=body, headers={"x-goog-api-key": key or "none"}, timeout=180)
            if r.status_code == 429 and "PerDay" in r.text:
                raise QuotaExhausted("音声合成の今日の無料枠（1日10回）を使い切りました。明日もう一度実行してください")
            if r.status_code == 429 or r.status_code >= 500:
                wait = min(60, 20 * (attempt + 1))  # 無料枠は1分あたりの回数にも上限がある
                log.info("音声合成が混んでいます（%s）。%d秒待って再試行", r.status_code, wait)
                time.sleep(wait)
                continue
            r.raise_for_status()
            data = r.json()["candidates"][0]["content"]["parts"][0]["inlineData"]["data"]
            pcm = base64.b64decode(data)
            with wave.open(str(out), "wb") as w:
                w.setnchannels(1)
                w.setsampwidth(2)
                w.setframerate(24000)
                w.writeframes(pcm)
            return True
        except QuotaExhausted:
            raise
        except Exception as exc:  # noqa: BLE001
            log.warning("音声合成に失敗: %s", str(exc)[:200])
            if attempt + 1 < retries:
                time.sleep(5)
    return False


def _duration(wav: Path) -> float:
    with wave.open(str(wav)) as w:
        return w.getnframes() / w.getframerate()


def _silences(wav: Path) -> list[tuple[float, float]]:
    """音声の中の「間（無音）」の位置を返す。"""
    r = subprocess.run(
        ["ffmpeg", "-hide_banner", "-i", str(wav), "-af", "silencedetect=n=-40dB:d=0.25", "-f", "null", "-"],
        capture_output=True, text=True, check=True,
    )
    starts = [float(x) for x in re.findall(r"silence_start: ([\d.]+)", r.stderr)]
    ends = [float(x) for x in re.findall(r"silence_end: ([\d.]+)", r.stderr)]
    return list(zip(starts, ends))


def split_points(texts: list[str], total: float, silences: list[tuple[float, float]]) -> list[float]:
    """まとめて読んだ音声を、場面ごとに切る位置（秒）を決める。

    文字数から「だいたいこのあたりで次の場面」という位置を出し、その近くで一番長い間を選ぶ。
    """
    counts = [len(t) for t in texts]
    cuts: list[float] = []
    acc = 0
    for n in counts[:-1]:
        acc += n
        guess = total * acc / sum(counts)
        window = total * 0.15
        low = cuts[-1] + 0.5 if cuts else 0.0
        near = [(e - s, (s + e) / 2) for s, e in silences if abs((s + e) / 2 - guess) <= window and (s + e) / 2 > low]
        cuts.append(max(near)[1] if near else max(guess, low))
    return cuts


def voice_for_topic(texts: list[str], tmp: Path, cache_dir: Path) -> list[Path] | None:
    """4場面ぶんの読み上げを「1回の音声合成」で作り、場面ごとのwavに切り分ける。

    無料枠は1日10回なので、1本の動画で1回しか使わない。作った音声は保存して、作り直しでは使い回す。
    """
    joined = "\n\n".join(texts)
    key = hashlib.sha1(f"{TTS_MODEL}|{os.getenv('TTS_VOICE', TTS_VOICE)}|{joined}".encode()).hexdigest()[:16]
    cache_dir.mkdir(parents=True, exist_ok=True)
    full = cache_dir / f"{key}.wav"
    if not full.exists():
        tmp_full = tmp / "full.wav"
        try:
            if not tts(joined, tmp_full):
                return None
        except QuotaExhausted as exc:
            log.warning("%s", exc)
            return None
        shutil.move(tmp_full, full)
    else:
        log.info("保存済みの読み上げ音声を使います")
    total = _duration(full)
    bounds = [0.0, *split_points(texts, total, _silences(full)), total]
    wavs = []
    for i in range(len(texts)):
        part = tmp / f"s{i}.wav"
        trim = f"atrim={bounds[i]:.3f}:{bounds[i + 1]:.3f},asetpts=PTS-STARTPTS," \
               "silenceremove=start_periods=1:start_threshold=-45dB,areverse," \
               "silenceremove=start_periods=1:start_threshold=-45dB,areverse"
        _ffmpeg("-i", str(full), "-af", trim, str(part))
        wavs.append(part)
    return wavs


# ---------------------------------------------------------------- 動画にする
@dataclass
class Short:
    video: Path
    description: Path
    title: str


def _ffmpeg(*args: str) -> None:
    subprocess.run(["ffmpeg", "-hide_banner", "-loglevel", "error", "-y", *args], check=True)


def make_topic_video(t: Topic, issue_date: str, out_path: Path, voice: bool = True,
                     bgm_index: int | None = None, bgm_dir: Path = BGM_DIR) -> Path:
    """1トピック分の縦型動画（mp4）を作る。bgm_index を渡すとBGMも入れる。"""
    if not shutil.which("ffmpeg"):
        raise RuntimeError("ffmpeg が見つかりません（https://ffmpeg.org/ から入れてください）")
    slides = render_slides(t, issue_date)
    texts = narrations(t)
    with tempfile.TemporaryDirectory() as tmp_s:
        tmp = Path(tmp_s)
        # 読み上げは1本につき1回だけ作って場面ごとに切る。作れなければ全体を音声なしにする
        wavs = voice_for_topic(texts, tmp, out_path.parent / ".voice") if voice else None
        if voice and wavs is None:
            if out_path.exists():  # 声入りで作った動画を、音声なしで上書きしてしまわないように
                log.warning("読み上げ音声を作れなかったので、今ある動画をそのまま残します: %s", out_path.name)
                return out_path
            log.warning("読み上げ音声を作れなかったので、音声なしで作ります（あとで声を足してください）")
        voice = wavs is not None
        wavs = wavs or [tmp / f"s{i}.wav" for i in range(len(texts))]
        parts = []
        for i, (img, text, wav) in enumerate(zip(slides, texts, wavs)):
            png = tmp / f"s{i}.png"
            img.save(png)
            has_voice = voice
            if has_voice:
                dur = _duration(wav) + 0.6
            else:  # 音声なし：文字を読める時間だけ表示（1秒あたり約7文字）
                dur = max(3.0, len(text) / 7)
            fade = f"fade=t=in:st=0:d=0.25,fade=t=out:st={dur - 0.25:.2f}:d=0.25"
            part = tmp / f"p{i}.mp4"
            audio_in = ["-i", str(wav)] if has_voice else ["-f", "lavfi", "-i", "anullsrc=r=48000:cl=mono"]
            _ffmpeg(
                "-loop", "1", "-framerate", str(FPS), "-i", str(png), *audio_in,
                "-t", f"{dur:.2f}", "-vf", fade, "-af", "apad,aresample=48000",
                "-c:v", "libx264", "-tune", "stillimage", "-pix_fmt", "yuv420p", "-r", str(FPS),
                "-c:a", "aac", "-b:a", "160k", "-ac", "2", "-shortest", str(part),
            )
            parts.append(part)
        listfile = tmp / "list.txt"
        listfile.write_text("".join(f"file '{p}'\n" for p in parts), encoding="utf-8")
        out_path.parent.mkdir(parents=True, exist_ok=True)
        if bgm_index is None:
            _ffmpeg("-f", "concat", "-safe", "0", "-i", str(listfile), "-c", "copy", "-movflags", "+faststart", str(out_path))
        else:
            plain = tmp / "plain.mp4"
            _ffmpeg("-f", "concat", "-safe", "0", "-i", str(listfile), "-c", "copy", str(plain))
            add_bgm(plain, out_path, bgm_index, bgm_dir, tmp, voiced=voice)
    return out_path


def _probe_duration(path: Path) -> float:
    r = subprocess.run(
        ["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(path)],
        capture_output=True, text=True, check=True,
    )
    return float(r.stdout.strip())


def add_bgm(video: Path, out_path: Path, index: int, bgm_dir: Path, tmp: Path, voiced: bool = True) -> Path:
    """動画にBGMを重ねる。声がしている間はBGMを自動で小さくする（ダッキング）。

    既定の音量では、話している間のBGMは声より約22dB小さい（ナレーション動画の目安 20〜25dB）。
    """
    dur = _probe_duration(video)
    track = bgm.pick(index, dur, bgm_dir, tmp)
    vol = float(os.getenv("BGM_VOLUME", "0.18" if voiced else "0.30"))
    fade_out = max(0.0, dur - 1.5)
    graph = (
        f"[1:a]aresample=48000,equalizer=f=2500:t=q:w=1.2:g=-6,volume={vol},afade=t=in:d=0.8,afade=t=out:st={fade_out:.2f}:d=1.5[m];"
        "[0:a]asplit=2[v][key];"
        "[m][key]sidechaincompress=threshold=0.03:ratio=4:attack=20:release=600[duck];"
        "[v][duck]amix=inputs=2:duration=first:normalize=0,alimiter=limit=0.95[a]"
    )
    _ffmpeg(
        "-i", str(video), "-stream_loop", "-1", "-i", str(track),
        "-filter_complex", graph, "-map", "0:v", "-map", "[a]",
        "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-ac", "2", "-t", f"{dur:.3f}",
        "-movflags", "+faststart", str(out_path),
    )
    return out_path


def description(t: Topic, line_url: str = "") -> tuple[str, str]:
    """YouTubeに貼るタイトルと概要欄の文章を作る。"""
    title = f"{clean(t.headline)} #Shorts"
    tags = " ".join(f"#{clean(k).lstrip('#')}" for k in t.keywords[:3])
    link = line_url or "（ここにLINE友だち追加のURLを貼る）"
    body = "\n".join(
        [
            clean(t.headline),
            "",
            f"そもそも何？：{clean(t.what)}",
            f"どこにチャンス？：{clean(t.chance)}",
            "",
            "📰 こんなニュースを毎週月曜の朝、5本まとめてLINEで無料配信中！",
            "1分で読める「読まなくていい週刊 お金・トレンド新聞」",
            f"▼ 友だち追加はこちら\n{link}",
            "",
            f"出典：{t.source}\n{t.url}" if t.source else "",
            "※投資判断はご自身でお願いします",
            "",
            f"{tags} #お金の勉強 #ニュース解説 #Shorts",
        ]
    )
    return title, body


def make_shorts(digest: Digest, out_dir: Path, voice: bool = True, only: list[int] | None = None,
                music: bool = True, bgm_dir: Path = BGM_DIR) -> list[Short]:
    """全トピックぶんのショート動画と、概要欄テキストを作る。"""
    stamp = re.sub(r"\D", "", digest.issue_date) or "digest"
    line_url = os.getenv("LINE_FRIEND_URL", "")
    results = []
    for i, t in enumerate(digest.topics, start=1):
        if only and i not in only:
            continue
        video = out_dir / f"{stamp}_{i}.mp4"
        log.info("動画 %d/%d を作成中：%s", i, len(digest.topics), clean(t.headline))
        make_topic_video(t, digest.issue_date, video, voice=voice,
                         bgm_index=(i - 1) if music else None, bgm_dir=bgm_dir)
        title, body = description(t, line_url)
        desc = out_dir / f"{stamp}_{i}_概要欄.txt"
        desc.write_text(f"【タイトル】\n{title}\n\n【概要欄】\n{body}\n", encoding="utf-8")
        results.append(Short(video, desc, title))
    return results
