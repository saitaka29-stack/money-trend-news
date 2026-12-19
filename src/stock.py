"""ショート動画用に、新しいニュースをまとめて集める（週刊のLINE配信とは別に、本数を多く作るとき用）。

  python make_shorts.py --fetch 10   # 新しいニュースを10本選んで、10本の動画を作る

一度ショートにしたニュースは data/shorts_used_urls.json に記録し、次からは選ばない。
"""
from __future__ import annotations

import logging
import os
from datetime import datetime, timedelta, timezone
from pathlib import Path

from . import collector, rule_based, selector, writer
from .dedup import SentStore
from .models import Article, Digest

log = logging.getLogger(__name__)
ROOT = Path(__file__).resolve().parent.parent
USED_FILE = ROOT / "data/shorts_used_urls.json"
JST = timezone(timedelta(hours=9))


def _pick(pool: list[Article], n: int) -> list[Article]:
    try:
        got = selector.select(pool, 1, n)
        if got:
            return got
    except Exception as exc:  # AIが使えなくても止めない
        log.warning("記事選びはキーワード方式で行います: %s", str(exc)[:200])
    return rule_based.select(pool, n)


def fetch(n: int, sources: Path = ROOT / "config/sources.yaml", used_path: Path = USED_FILE,
          articles: list[Article] | None = None) -> tuple[Digest, dict[str, str]]:
    """新しいニュースを n 本選び、配信内容（Digest）と、URL→要約 を返す。"""
    if articles is None:
        articles = collector.collect(sources, int(os.getenv("LOOKBACK_DAYS", "7")))
    fresh = SentStore(used_path).filter_new(articles)
    log.info("ショート未使用のニュース %d件", len(fresh))
    chosen: list[Article] = []
    for _ in range(4):  # 1回で選べるのは5本ほど（ジャンルが重ならないように選ぶため）なので、くり返す
        if len(chosen) >= n:
            break
        pool = [a for a in fresh if all(a.url != c.url for c in chosen)]
        got = _pick(pool, min(5, n - len(chosen)))
        got = [a for a in got if all(a.url != c.url for c in chosen)]
        if not got:
            break
        chosen += got
    chosen = chosen[:n]
    topics = []
    for i in range(0, len(chosen), 5):
        part = chosen[i:i + 5]
        try:
            topics += writer.write(part).topics
        except Exception as exc:
            log.warning("文章は決まった型で作ります: %s", str(exc)[:200])
            topics += rule_based.write(part).topics
    digest = Digest(issue_date=datetime.now(JST).strftime("%Y/%m/%d"), topics=topics)
    return digest, {a.url: a.summary for a in chosen}


def mark_used(urls: list[str], used_path: Path = USED_FILE) -> None:
    store = SentStore(used_path)
    store.add(urls)
    store.save()
