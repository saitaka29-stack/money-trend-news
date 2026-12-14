"""F1: RSSから直近N日の記事を集める。1ソースが失敗しても他は続行する。"""
from __future__ import annotations

import html
import json
import logging
import re
from datetime import datetime, timedelta, timezone
from pathlib import Path
from urllib.parse import parse_qsl, urlencode, urlparse, urlunparse

import feedparser
import requests
import yaml
from bs4 import BeautifulSoup

from .models import Article

log = logging.getLogger(__name__)

TRACKING_PARAMS = re.compile(r"^(utm_|fbclid|gclid|yclid|ref$|source$)")


def normalize_url(url: str) -> str:
    """トラッキング用パラメータやフラグメントを除いて、重複判定しやすくする。"""
    p = urlparse(url.strip())
    query = [(k, v) for k, v in parse_qsl(p.query) if not TRACKING_PARAMS.match(k)]
    return urlunparse((p.scheme, p.netloc.lower(), p.path, "", urlencode(query), ""))


def _clean(text: str, limit: int = 300) -> str:
    text = BeautifulSoup(html.unescape(text or ""), "html.parser").get_text(" ")
    text = re.sub(r"\[画像[^\]]*\]", " ", text)  # PR TIMES の [画像: URL]
    text = re.sub(r"^\s*\[[^\]]{1,40}\]\s*", "", text)  # 先頭の [会社名]
    text = re.sub(r"https?://\S+", " ", text)
    text = re.sub(r"\s+", " ", text).strip()
    return text[:limit]


def _published(entry) -> datetime | None:
    for key in ("published_parsed", "updated_parsed"):
        t = entry.get(key)
        if t:
            return datetime(*t[:6], tzinfo=timezone.utc)
    return None


def load_sources(path: Path) -> tuple[dict, list[dict]]:
    conf = yaml.safe_load(path.read_text(encoding="utf-8"))
    sources = [s for s in conf.get("sources", []) if s.get("enabled", True)]
    return conf.get("settings", {}), sources


def fetch_source(src: dict, settings: dict, since: datetime) -> list[Article]:
    resp = requests.get(
        src["url"],
        timeout=settings.get("timeout_sec", 10),
        headers={"User-Agent": settings.get("user_agent", "WeeklyDigestBot/1.0")},
    )
    resp.raise_for_status()
    feed = feedparser.parse(resp.content)
    items: list[Article] = []
    for e in feed.entries:
        link, title = e.get("link"), _clean(e.get("title", ""), 150)
        if not link or not title:
            continue
        pub = _published(e)
        if pub and pub < since:
            continue
        items.append(
            Article(
                title=title,
                url=normalize_url(link),
                summary=_clean(e.get("summary", "") or e.get("description", "")),
                source=src["name"],
                category=src["category"],
                published=pub,
            )
        )
        if len(items) >= src.get("max_items", settings.get("max_items_per_source", 15)):
            break
    return items


def collect(sources_path: Path, lookback_days: int = 7) -> list[Article]:
    settings, sources = load_sources(sources_path)
    since = datetime.now(timezone.utc) - timedelta(days=lookback_days)
    articles: list[Article] = []
    for src in sources:
        try:
            got = fetch_source(src, settings, since)
            log.info("✓ %s: %d件", src["name"], len(got))
            articles.extend(got)
        except Exception as exc:  # 1つ落ちても続行
            log.warning("✗ %s の取得に失敗（スキップ）: %s", src["name"], exc)
    return articles


def load_fixture(path: Path) -> list[Article]:
    """オフライン確認用：保存済みの記事JSONを読む。"""
    data = json.loads(path.read_text(encoding="utf-8"))
    return [Article(**a) for a in data]
