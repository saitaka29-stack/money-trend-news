"""読まなくていい週刊「お金・トレンド」AI新聞 — 実行エントリ。

  python main.py --dry-run                 # RSS収集→AI→文面を表示（LINE送信しない）
  python main.py --dry-run --fixture tests/fixtures/sample_articles.json
  python main.py                           # .env の DELIVERY_MODE で送信（push/broadcast）
  python main.py --mode subscribers        # 友だち登録の先着40人に送信（無料枠を超えない）
  python main.py --mode openchat           # オープンチャットに貼る用の文章を自分のLINEに送る
"""
from __future__ import annotations

import argparse
import json
import logging
import os
import sys
from pathlib import Path

from dotenv import load_dotenv

from src import collector, rule_based, selector, writer
from src.dedup import SentStore
from src.formatter import flex, openchat, text
from src.line_sender import send, to_messages
from src.personalize import digest_for

ROOT = Path(__file__).parent


def main() -> int:
    load_dotenv(ROOT / ".env")
    ap = argparse.ArgumentParser(description="週刊お金・トレンドAI新聞")
    ap.add_argument("--dry-run", action="store_true", help="LINE送信せず文面を表示する")
    ap.add_argument("--mode", choices=["push", "subscribers", "broadcast", "openchat"], default=os.getenv("DELIVERY_MODE", "push"))
    ap.add_argument("--format", choices=["text", "flex"], default="text", help="LINEメッセージ形式")
    ap.add_argument("--fixture", type=Path, help="RSSの代わりに保存済み記事JSONを使う（オフライン確認用）")
    ap.add_argument("--save-articles", type=Path, help="収集した記事をJSONに保存する（fixture作成用）")
    ap.add_argument("--sources", type=Path, default=ROOT / "config/sources.yaml")
    ap.add_argument("--history", type=Path, default=ROOT / "data/sent_urls.json")
    args = ap.parse_args()

    logging.basicConfig(level=logging.INFO, format="%(levelname)s %(message)s")
    log = logging.getLogger("main")

    # F1 収集
    if args.fixture:
        articles = collector.load_fixture(args.fixture)
        log.info("fixtureから %d件 読み込み", len(articles))
    else:
        articles = collector.collect(args.sources, int(os.getenv("LOOKBACK_DAYS", "7")))
        log.info("RSSから合計 %d件 取得", len(articles))
    if args.save_articles:
        args.save_articles.write_text(
            json.dumps([a.model_dump(mode="json") for a in articles], ensure_ascii=False, indent=2), encoding="utf-8"
        )

    # F5 重複除外
    store = SentStore(args.history)
    fresh = store.filter_new(articles)
    log.info("配信済み・重複を除いて %d件", len(fresh))
    if len(fresh) < 3:
        log.error("配信できる記事が足りません（%d件）。今週の配信は中止します。", len(fresh))
        return 1

    # F2 厳選 → F3 文章化
    max_n = int(os.getenv("MAX_TOPICS", "5"))
    # 興味に合わせて選び分けられるよう、候補は多めに用意する（そこから1人5本）
    pool_n = max(max_n, int(os.getenv("POOL_SIZE", "8")))
    # AIが使えなくても配信を止めない：失敗した段階だけキーワード方式の予備で作る
    try:
        chosen = selector.select(fresh, 3, pool_n)
        if len(chosen) < 3:
            raise RuntimeError(f"AIが選んだ記事が足りません（{len(chosen)}件）")
    except Exception as exc:
        log.warning("記事選びはAIなし（キーワード方式）で行います: %s", str(exc)[:200])
        chosen = rule_based.select(fresh, pool_n)
        if len(chosen) < 3:
            log.error("配信できる記事が足りません（%d件）。今週の配信は中止します。", len(chosen))
            return 1
    try:
        pool = writer.write(chosen)
    except Exception as exc:
        log.warning("文章はAIなし（決まった型）で作ります: %s", str(exc)[:200])
        pool = rule_based.write(chosen)

    # F4 整形・送信（読む人の興味ごとに5本を選んで作る）
    invite_url = os.getenv("OPENCHAT_URL", "").strip()

    def build(interests: tuple[str, ...]) -> list[dict]:
        d = digest_for(pool, interests, max_n)
        if args.mode == "openchat":  # みんなで読むので興味は使わず標準の5本。貼るのでテキストのみ
            return to_messages(openchat.kit(d, invite_url))
        return flex.render(d) if args.format == "flex" else to_messages(text.render(d))

    digest = digest_for(pool, (), max_n)  # 興味が未回答の人向け（標準）
    texts = openchat.kit(digest, invite_url) if args.mode == "openchat" else text.render(digest)
    messages = build(())

    out = ROOT / "output"
    out.mkdir(exist_ok=True)
    # 貼る用の文章は毎回ファイルにも残す（LINEに届かなかったときは Actions の Artifacts から取れる）
    (out / "openchat.txt").write_text(
        "\n\n=== ここで区切って貼る ===\n\n".join(openchat.render(digest, invite_url)), encoding="utf-8"
    )
    (out / "preview.txt").write_text("\n\n=== 次のメッセージ ===\n\n".join(texts), encoding="utf-8")
    (out / "messages.json").write_text(json.dumps(messages, ensure_ascii=False, indent=2), encoding="utf-8")

    if args.dry_run:
        print("\n" + "=" * 40 + " DRY RUN（LINE送信なし） " + "=" * 40 + "\n")
        print("\n\n=== 次のメッセージ ===\n\n".join(texts))
        print(f"\n（{sum(len(t) for t in texts)}文字 / {len(texts)}通。output/ にも保存しました）")
        sample = ("投資・資産運用", "副業・稼ぎ方")
        log.info("（例）興味が「%s」の人には: %s", "・".join(sample),
                 " / ".join(t.headline for t in digest_for(pool, sample, max_n).topics))
        check_delivery(args.mode)
        return 0

    groups = send(build, args.mode)
    delivered = {t.url for g in groups for t in digest_for(pool, g, max_n).topics}
    store.add(sorted(delivered))
    store.save()
    log.info("配信履歴を更新しました: %s", args.history)
    return 0


def check_delivery(mode: str) -> None:
    """dry-run 用：送らずに、LINEの残り通数と（subscribersなら）名簿が取れるかを確認する。"""
    from src import line_sender

    log = logging.getLogger("check")
    if not os.getenv("LINE_CHANNEL_ACCESS_TOKEN"):
        log.info("（LINEのトークンが無いので、配信設定の確認は省略）")
        return
    try:
        remaining = line_sender.remaining_quota()
        log.info("✓ LINEの残り通数を取得できました（残り %s通）", "無制限" if remaining is None else remaining)
    except Exception as exc:
        log.error("✗ LINEの残り通数を取得できません: %s", exc)
        remaining = None
    if mode != "subscribers":
        log.info("配信モード: %s", mode)
        return
    try:
        subs = line_sender.fetch_subscribers()
        max_n = int(os.getenv("MAX_RECIPIENTS", line_sender.DEFAULT_MAX_RECIPIENTS))
        to, skipped = line_sender.plan_recipients([s["id"] for s in subs], os.getenv("LINE_USER_ID"), max_n, remaining)
        answered = sum(1 for s in subs if s["interests"])
        log.info("✓ 名簿を取得できました：登録 %d人（うちアンケート回答 %d人）→ 今回送るなら %d人（自分を含む）、送らない %d人（定員 %d人）",
                 len(subs), answered, len(to), len(skipped), max_n)
    except Exception as exc:
        log.error("✗ 名簿（Apps Script）を取得できません: %s", str(exc)[:300])


if __name__ == "__main__":
    sys.exit(main())
