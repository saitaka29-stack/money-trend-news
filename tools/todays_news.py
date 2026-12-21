"""「今日のニュース」からショート動画を作るための道具（スキル .claude/skills/todays-news で使う）。

  1) 候補を集める
     python tools/todays_news.py candidates            # 今日（日本時間）の未使用ニュースを点数順に出し、ランダムに3本選ぶ
     → output/today/candidates.json に保存。今日の記事が少なければ前日まで広げる（そのことも表示）

  2) Claude が記事を選び、台本を書いて output/today/plan.json に保存する（形は下の PLAN_EXAMPLE）

  3) 動画にする
     python tools/todays_news.py build output/today/plan.json [--no-voice]
     → 台本を検査（考察・学べること・問いかけ・日付・丸写し）→ 動画と投稿リストを作る → 使ったニュースを記録

できあがり：output/today/<日付>/<日付>_<番号>.mp4 と <日付>_投稿リスト.txt
"""
from __future__ import annotations

import argparse
import json
import logging
import os
import random
import re
import sys
from datetime import datetime, timedelta, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from src import collector, rule_based  # noqa: E402
from src.dedup import SentStore  # noqa: E402
from src.diversity import is_ai  # noqa: E402
from src.models import Article, Digest, Topic  # noqa: E402
from src.short_script import FORMATS, ShortScript, beats, check, clean_script, cta_for  # noqa: E402
from src.short_script import formats_by_recency  # noqa: E402
from src.shorts import HISTORY_FILE, load_history, make_shorts, save_history, themes_by_recency  # noqa: E402
from src.stock import USED_FILE, mark_used  # noqa: E402
from src.writer import jp_date  # noqa: E402

JST = timezone(timedelta(hours=9))
OUT = ROOT / "output/today"
TTS_PER_DAY = 10  # 音声合成の無料枠（1日。日本時間17時に回復）

PLAN_EXAMPLE = {
    "items": [{
        "url": "候補のURL（candidates.json のもの）",
        "topic": {"headline": "見出し", "what": "何が起きたか（自分の言葉）", "chance": "どこにチャンス？",
                  "keywords": ["キーワード1", "キーワード2"], "insight": "そこから考えられること",
                  "mindset": "身につけたい考え方"},
        "script": {"format": "chance3", "tag": "2〜6文字", "video_title": "30文字以内",
                   "lines": [{"section": "hook", "text": "…にゃ？"}, {"section": "news", "text": "12月21日、〇〇によると…"}]},
    }]
}


def today_jst() -> datetime:
    return datetime.now(JST)


def pick_window(articles: list[Article], now: datetime, want: int) -> tuple[list[Article], int]:
    """今日の記事だけにする。want 本に足りなければ1日ずつさかのぼる（最大2日前まで）。戻り値の2つ目は何日さかのぼったか。"""
    for back in range(0, 3):
        since = (now - timedelta(days=back)).replace(hour=0, minute=0, second=0, microsecond=0)
        got = [a for a in articles if a.published is None or a.published.astimezone(JST) >= since]
        dated = [a for a in got if a.published is not None]
        if len(dated) >= want or back == 2:
            return got, back
    return articles, 2


# 動画に向かない記事（セミナー・イベントの告知、入会・出展のお知らせ、CMなど）。ランダムに選ぶときは除く
NOT_NEWS = re.compile(r"セミナー|ウェビナー|イベント|開催|入会|出展|説明会|CM|キャンペーン|プレゼント|発売記念|受賞")


def shuffle_pick(items: list[dict], n: int, rng: random.Random | None = None) -> list[dict]:
    """良さそうな候補（点数がプラス・告知記事でない）からランダムに n 本選ぶ。
    AIの話題は無理に入れない（多くても1本）。同じ話題が重ならないようにする。"""
    rng = rng or random.Random()
    pool = [c for c in items if c["score"] > 0 and not NOT_NEWS.search(c["title"])]
    if len(pool) < n:  # 足りなければ点数0の記事も入れる
        pool += [c for c in items if c not in pool and c["score"] >= 0 and not NOT_NEWS.search(c["title"])]
    rng.shuffle(pool)
    out: list[dict] = []
    for c in pool:
        a = Article(title=c["title"], url=c["url"], source=c["source"], category=c["category"])
        if is_ai(a) and any(x["ai"] for x in out):
            continue
        if any(rule_based._similar(a, Article(title=x["title"], url=x["url"], source=x["source"],
                                              category=x["category"])) for x in out):
            continue
        out.append({**c, "ai": is_ai(a)})
        if len(out) >= n:
            break
    return out


def candidates(want: int, limit: int = 25, articles: list[Article] | None = None,
               now: datetime | None = None, used_path: Path = USED_FILE, rng: random.Random | None = None) -> dict:
    now = now or today_jst()
    if articles is None:
        articles = collector.collect(ROOT / "config/sources.yaml", 3)
    fresh = SentStore(used_path).filter_new(articles)
    pool, back = pick_window(fresh, now, max(want * 3, 8))
    scored = sorted(pool, key=lambda a: rule_based._score(a)[0], reverse=True)
    items = []
    for a in scored[:limit]:
        score, hits, _ = rule_based._score(a)
        items.append({"url": a.url, "title": a.title, "summary": a.summary, "source": a.source,
                      "category": a.category, "date": jp_date(a.published),
                      "published": a.published.isoformat() if a.published else "", "score": score, "hits": hits})
    history = load_history()
    recent = history[:6]
    return {
        "today": f"{now.month}月{now.day}日",
        "issue_date": now.strftime("%Y/%m/%d"),
        "days_back": back,
        "note": "" if back == 0 else f"今日の記事が少ないので、{back}日前までのニュースも候補に入れました",
        "next_formats": formats_by_recency([h.get("format", "") for h in recent]),
        "formats": {k: v[0] + "：" + v[1] for k, v in FORMATS.items()},
        "picks": shuffle_pick(items, want, rng),  # ランダムに選んだおすすめ（これを使う）
        "count": len(items),
        "candidates": items,
    }


def validate(plan: dict, cands: dict) -> list[str]:
    """台本の決まりを守れているか調べる。問題の一覧（空なら合格）。"""
    by_url = {c["url"]: c for c in cands.get("candidates", [])}
    problems = []
    for k, item in enumerate(plan.get("items", []), 1):
        c = by_url.get(item.get("url", ""))
        if c is None:
            problems.append(f"{k}本目：URLが候補にない（candidates.json のURLをそのまま使う）")
            continue
        s = clean_script(ShortScript.model_validate(item["script"]), item["script"].get("format", ""))
        if item["script"].get("format") not in FORMATS:
            problems.append(f"{k}本目：format が型5種類のどれでもない")
        src = [c["summary"], c["title"]]
        for p in check(s, src, c["date"]):
            problems.append(f"{k}本目：{p}")
        long = [x.text for x in s.lines if len(x.text) > 40]
        if long:
            problems.append(f"{k}本目：字幕が長すぎる（1つ40文字まで）：" + "／".join(long[:2]))
    return problems


def build(plan_path: Path, voice: bool = True, music: bool = True, cands_path: Path | None = None,
          out_root: Path = OUT, history_path: Path = HISTORY_FILE, used_path: Path = USED_FILE) -> list:
    plan = json.loads(plan_path.read_text(encoding="utf-8"))
    cands = json.loads((cands_path or out_root / "candidates.json").read_text(encoding="utf-8"))
    problems = validate(plan, cands)
    if problems:
        raise SystemExit("台本を直してください：\n- " + "\n- ".join(problems))
    by_url = {c["url"]: c for c in cands["candidates"]}
    stamp = cands["issue_date"].replace("/", "")
    out_dir = out_root / stamp
    out_dir.mkdir(parents=True, exist_ok=True)
    history = load_history(history_path)
    topics, summaries = [], {}
    for i, item in enumerate(plan["items"], 1):
        c = by_url[item["url"]]
        t = Topic(**{**item["topic"], "url": c["url"], "source": c["source"], "date": c["date"],
                     "category": c["category"]})
        s = clean_script(ShortScript.model_validate(item["script"]), item["script"]["format"])
        recent = history[:6]
        s.theme = themes_by_recency([h.get("theme", "") for h in recent])[0]
        s.cta = cta_for(s, [h.get("cta", "") for h in recent])
        (out_dir / f"{stamp}_{i}_台本.json").write_text(s.model_dump_json(indent=2), encoding="utf-8")
        hook, closing = s.texts("hook"), s.texts("closing")
        history.insert(0, {"date": today_jst().strftime("%Y-%m-%d"), "title": s.video_title, "format": s.format,
                           "theme": s.theme, "cta": s.cta, "hook": hook[0] if hook else "",
                           "closing": closing[0] if closing else ""})
        topics.append(t)
        summaries[t.url] = c["summary"]
        logging.info("%d本目：%s（型 %s・背景 %s・字幕 %d枚）", i, s.video_title, s.format, s.theme, len(beats(s)))
    save_history(history, history_path)
    digest = Digest(issue_date=cands["issue_date"], topics=topics)
    (out_dir / f"{stamp}_ニュース.json").write_text(digest.model_dump_json(indent=2), encoding="utf-8")
    shorts = make_shorts(digest, out_dir, voice=voice, music=music, summaries=summaries, history_path=history_path)
    mark_used([t.url for t in topics], used_path)
    return shorts


def main() -> int:
    ap = argparse.ArgumentParser(description="今日のニュースからショート動画を作る")
    sub = ap.add_subparsers(dest="cmd", required=True)
    c = sub.add_parser("candidates", help="今日の未使用ニュースの候補を集める")
    c.add_argument("--want", type=int, default=3, help="作る本数（候補はその数倍集める）")
    c.add_argument("--limit", type=int, default=25)
    b = sub.add_parser("build", help="plan.json から動画を作る")
    b.add_argument("plan", type=Path)
    b.add_argument("--no-voice", action="store_true")
    b.add_argument("--no-bgm", action="store_true")
    args = ap.parse_args()
    logging.basicConfig(level=logging.INFO, format="%(levelname)s %(message)s")
    os.environ.setdefault("GEMINI_API_KEY", "dummy")
    if args.cmd == "candidates":
        data = candidates(args.want, args.limit)
        OUT.mkdir(parents=True, exist_ok=True)
        (OUT / "candidates.json").write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")
        if data["note"]:
            print("※" + data["note"])
        print(f"候補 {data['count']}件 → {OUT / 'candidates.json'}（次に使う型の順：{', '.join(data['next_formats'])}）")
        print("\nランダムに選んだ{}本：".format(len(data["picks"])))
        for x in data["picks"]:
            print(f"  ★ {x['date']} {x['source']}｜{x['title']}")
        print("\n候補一覧：")
        for k, x in enumerate(data["candidates"], 1):
            print(f"{k:2d}. [{x['score']:3d}] {x['date']} {x['source']}｜{x['title']}")
        return 0
    if args.no_voice is False and len(json.loads(args.plan.read_text(encoding="utf-8"))["items"]) > TTS_PER_DAY:
        print(f"読み上げ枠は1日{TTS_PER_DAY}本までです。本数を減らしてください", file=sys.stderr)
        return 1
    shorts = build(args.plan, voice=not args.no_voice, music=not args.no_bgm)
    print("\nできあがり 🎬")
    for s in shorts:
        print(f"  {s.video}")
    if shorts:
        print(f"  {shorts[0].description}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
