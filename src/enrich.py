"""選んだ記事だけ、元のページから「詳しい中身」を少し取ってきて、AIが具体的に書けるようにする。

- プレスリリース（配信・転載を前提に公開されているもの）は本文の冒頭を使う
- ニュースサイトは、ページが公開している説明文（meta description）だけを使う。有料部分は取らない
- robots.txt で禁止されているページは取らない。1週間に数本だけ、タイムアウト付きで取る
"""
from __future__ import annotations

import logging
import re
from urllib import robotparser
from urllib.parse import urlparse

import requests
from bs4 import BeautifulSoup

from .models import Article

log = logging.getLogger(__name__)
UA = "weekly-business-digest-bot/1.0"
BODY_HOSTS = {"prtimes.jp"}  # 本文を使ってよいサイト（プレスリリース）
BODY_SELECTORS = ["div.rich-text", "div[class*='release--body']", "div[class*='press-release-body']", "article", "main"]
_robots: dict[str, robotparser.RobotFileParser | None] = {}


def _allowed(url: str) -> bool:
    host = urlparse(url).scheme + "://" + urlparse(url).netloc
    if host not in _robots:
        rp = robotparser.RobotFileParser()
        try:
            r = requests.get(host + "/robots.txt", timeout=10, headers={"User-Agent": UA})
            rp.parse(r.text.splitlines() if r.status_code == 200 else [])
            _robots[host] = rp
        except Exception:
            _robots[host] = None  # 確かめられないときは取らない
    rp = _robots[host]
    return bool(rp and rp.can_fetch(UA, url))


def _text(el) -> str:
    return re.sub(r"\s+", " ", el.get_text(" ")).strip()


def extract(html: str, host: str, limit: int = 1500) -> str:
    soup = BeautifulSoup(html, "html.parser")
    meta = ""
    for attrs in ({"property": "og:description"}, {"name": "description"}):
        tag = soup.find("meta", attrs=attrs)
        if tag and tag.get("content"):
            meta = tag["content"].strip()
            break
    body = ""
    if host in BODY_HOSTS:
        for t in soup(["script", "style", "nav", "header", "footer", "aside"]):
            t.decompose()
        for sel in BODY_SELECTORS:
            el = soup.select_one(sel)
            if el and len(_text(el)) > 200:
                body = _text(el)
                break
    text = body if len(body) > len(meta) else meta
    text = re.sub(r"https?://\S+", " ", text)
    return text[:limit]


def fetch_detail(a: Article) -> str:
    host = urlparse(a.url).netloc.removeprefix("www.")
    try:
        if not _allowed(a.url):
            log.info("robots.txt により取得しません: %s", a.url)
            return ""
        r = requests.get(a.url, timeout=15, headers={"User-Agent": UA})
        r.raise_for_status()
        r.encoding = r.apparent_encoding or r.encoding
        return extract(r.text, host)
    except Exception as exc:  # 取れなくても要約だけで書く
        log.info("詳しい中身を取得できませんでした（%s）: %s", host, str(exc)[:100])
        return ""


def enrich(articles: list[Article]) -> None:
    for a in articles:
        d = fetch_detail(a)
        if len(d) > len(a.summary):
            a.detail = d
    log.info("記事の詳しい中身：%d/%d本で取得（平均%d文字）", sum(1 for a in articles if a.detail), len(articles),
             sum(len(a.detail) for a in articles) // max(1, len(articles)))
