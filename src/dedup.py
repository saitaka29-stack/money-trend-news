"""F5: 配信済みURLの記録と除外。"""
from __future__ import annotations

import json
from datetime import datetime, timedelta, timezone
from pathlib import Path

from .models import Article


class SentStore:
    def __init__(self, path: Path, keep: int = 2000):
        self.path = path
        self.keep = keep
        self.records: list[dict] = []
        if path.exists():
            self.records = json.loads(path.read_text(encoding="utf-8")).get("sent", [])
        self.urls = {r["url"] for r in self.records}

    def filter_new(self, articles: list[Article]) -> list[Article]:
        """配信済みと、同じURL・同じタイトルの重複を除く。"""
        seen_urls, seen_titles, out = set(self.urls), set(), []
        for a in articles:
            key = a.title.replace(" ", "")
            if a.url in seen_urls or key in seen_titles:
                continue
            seen_urls.add(a.url)
            seen_titles.add(key)
            out.append(a)
        return out

    def sent_this_week(self, now: datetime | None = None) -> bool:
        """今週（日本時間の月曜0時から）すでに配信したか。二重配信を防ぐために使う。"""
        jst = timezone(timedelta(hours=9))
        now = (now or datetime.now(timezone.utc)).astimezone(jst)
        monday = (now - timedelta(days=now.weekday())).replace(hour=0, minute=0, second=0, microsecond=0)
        return any(datetime.fromisoformat(r["sent_at"]).astimezone(jst) >= monday for r in self.records if r.get("sent_at"))

    def add(self, urls: list[str]) -> None:
        now = datetime.now(timezone.utc).isoformat(timespec="seconds")
        for u in urls:
            if u not in self.urls:
                self.records.append({"url": u, "sent_at": now})
                self.urls.add(u)
        self.records = self.records[-self.keep :]

    def save(self) -> None:
        self.path.parent.mkdir(parents=True, exist_ok=True)
        self.path.write_text(
            json.dumps({"sent": self.records}, ensure_ascii=False, indent=2) + "\n",
            encoding="utf-8",
        )
