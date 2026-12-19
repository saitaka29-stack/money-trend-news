"""YouTubeショート動画を作る（1トピック＝1本・縦型・30〜45秒）。

  python main.py --dry-run          # まず今週の配信内容を作る（output/digest.json に保存される）
  python make_shorts.py             # output/digest.json から動画を作る → output/shorts/
  python make_shorts.py --from-text docs/sample_output_live.txt   # LINEの文面（テキスト）から作る
  python make_shorts.py --only 1    # 1本目だけ作る
  python make_shorts.py --no-voice  # 読み上げ音声なし（あとで自分の声を足す用）
  python make_shorts.py --no-bgm    # BGMなし
  python make_shorts.py --fetch 10   # 新しいニュースを10本集めて、10本作る（週刊の配信とは別）
  python make_shorts.py --script-only  # 台本だけ作る → 「ネコの考察」を自分の言葉に直す → もう一度実行して動画に

BGMは assets/bgm/ に曲を置けばそれを使い、無ければオリジナル曲を自動で作る。

できあがるもの：output/shorts/日付_番号.mp4、YouTubeに貼るタイトルと説明欄（日付_投稿リスト.txt に全部まとめて）、台本（_台本.json）
台本は保存され、作り直しでは同じ台本を使う。台本を変えたいときは _台本.json を直すか消してから実行する。
"""
from __future__ import annotations

import argparse
import json
import logging
import re
import sys
from pathlib import Path

from dotenv import load_dotenv

from src.models import Digest, Topic
from src.shorts import make_shorts

ROOT = Path(__file__).parent
ICON_CATEGORY = {"🚀": "new_business", "💴": "money", "🏘️": "opportunity", "🏘": "opportunity"}


def parse_text(text: str) -> Digest:
    """LINEのテキスト文面（src/formatter/text.py の形）から配信内容を読み戻す。"""
    m = re.search(r"(\d{4}/\d{1,2}/\d{1,2})号", text)
    issue = m.group(1) if m else "今週"
    topics = []
    for block in re.split(r"━+", text):
        if "そもそも何？" not in block:
            continue
        lines = [ln.strip() for ln in block.strip().splitlines()]
        head = re.sub(r"^\S*\d\S*\s*", "", lines[0])  # 「1️⃣」を外す
        category = next((c for icon, c in ICON_CATEGORY.items() if head.startswith(icon)), "money")

        def after(label: str) -> list[str]:
            i = next(i for i, ln in enumerate(lines) if label in ln)
            out = []
            for ln in lines[i + 1:]:
                if not ln:
                    break
                out.append(ln)
            return out

        kw_line = " ".join(after("注目ポイント"))
        src_i = next((i for i, ln in enumerate(lines) if ln.startswith("🔗")), None)
        topics.append(
            Topic(
                headline=head,
                what="".join(after("そもそも何？")),
                chance="".join(after("どこにチャンス？")),
                keywords=[k.strip().lstrip("#") for k in kw_line.split("/") if k.strip()],
                source=lines[src_i].lstrip("🔗").strip() if src_i is not None else "",
                url=lines[src_i + 1] if src_i is not None and src_i + 1 < len(lines) else "",
                category=category,
            )
        )
    return Digest(issue_date=issue, topics=topics)


def main() -> int:
    load_dotenv(ROOT / ".env")
    ap = argparse.ArgumentParser(description="YouTubeショート動画を作る")
    ap.add_argument("--digest", type=Path, default=ROOT / "output/digest.json", help="main.py が保存した配信内容")
    ap.add_argument("--from-text", type=Path, help="LINEのテキスト文面から作る（preview.txt など）")
    ap.add_argument("--out", type=Path, default=ROOT / "output/shorts")
    ap.add_argument("--only", type=int, nargs="*", help="作る番号（例：--only 1 3）")
    ap.add_argument("--no-voice", action="store_true", help="読み上げ音声を入れない")
    ap.add_argument("--no-bgm", action="store_true", help="BGMを入れない")
    ap.add_argument("--script-only", action="store_true",
                    help="台本と投稿リストだけ作って止める（「ネコの考察」を自分の言葉に直してから動画にする用）")
    ap.add_argument("--fetch", type=int, metavar="N",
                    help="新しいニュースをN本集めて、そのぶん作る（一度使ったニュースは選ばない）")
    args = ap.parse_args()
    logging.basicConfig(level=logging.INFO, format="%(levelname)s %(message)s")

    summaries: dict[str, str] = {}
    if args.fetch:
        from src import stock

        digest, summaries = stock.fetch(args.fetch)
        args.out.mkdir(parents=True, exist_ok=True)
        stamp = re.sub(r"\D", "", digest.issue_date)
        (args.out / f"{stamp}_ニュース.json").write_text(digest.model_dump_json(indent=2), encoding="utf-8")
        (args.out / f"{stamp}_要約.json").write_text(json.dumps(summaries, ensure_ascii=False, indent=2),
                                                    encoding="utf-8")
        stock.mark_used([t.url for t in digest.topics])
    elif args.from_text:
        digest = parse_text(args.from_text.read_text(encoding="utf-8"))
    elif args.digest.exists():
        digest = Digest.model_validate_json(args.digest.read_text(encoding="utf-8"))
    else:
        print("配信内容がありません。先に `python main.py --dry-run` を実行してください。", file=sys.stderr)
        return 1
    if not digest.topics:
        print("トピックが見つかりませんでした。", file=sys.stderr)
        return 1

    sources = ROOT / "output/sources.json"  # 記事の要約（台本の材料）
    if not summaries and sources.exists():
        summaries = json.loads(sources.read_text(encoding="utf-8"))
    shorts = make_shorts(digest, args.out, voice=not args.no_voice, only=args.only, music=not args.no_bgm,
                         summaries=summaries, script_only=args.script_only)
    print("\nできあがり 🎬")
    for s in shorts:
        print(f"  {s.video}\n  {s.description}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
