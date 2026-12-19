"""データ型の定義。"""
from __future__ import annotations

from datetime import datetime
from typing import Literal

from pydantic import BaseModel, Field

Category = Literal["new_business", "money", "opportunity"]


class Article(BaseModel):
    """RSSから取得した1記事（タイトルと要約のみ。本文は取得しない）。"""

    id: int = 0
    title: str
    url: str
    summary: str = ""
    source: str
    category: Category
    published: datetime | None = None
    theme: str = ""  # 種類（diversity.THEMES のどれか）


class Pick(BaseModel):
    """AIの選定結果1件。"""

    article_id: int
    score: int = Field(ge=0, le=100)
    theme: Literal[
        "新ビジネス・起業",
        "副業・稼ぎ方",
        "投資・資産運用",
        "家計・制度・税金",
        "テクノロジー・AI",
        "不動産・地域・観光",
        "消費・流行",
        "経済・企業動向",
    ] = "経済・企業動向"
    reason: str


class Selection(BaseModel):
    picks: list[Pick]


class Topic(BaseModel):
    """配信する1トピック。"""

    headline: str = Field(description="キャッチーな見出し（25文字以内）")
    what: str = Field(description="① そもそも何？専門用語なしで1〜2行")
    chance: str = Field(description="② どこにチャンス/お金がある？1〜2行")
    keywords: list[str] = Field(description="③ 注目キーワード・次に見るポイント 2〜3個")
    insight: str = Field(default="", description="考察：なぜ今起きているか・この先どうなりそうか 1〜2文")
    mindset: str = Field(default="", description="④ このニュースから身につけたい考え方 1〜2文")
    hook: str = Field(default="", description="通知の1行目に出す、思わず開きたくなる一言（25文字以内）")
    url: str = ""
    source: str = ""
    date: str = ""  # 記事が出た日（例：12月30日）。ショート動画で「〇月〇日、こんなニュースが」と言うため
    category: Category = "money"
    theme: str = ""
    ai: bool = False  # AI関連の話題か（1人あたり1本までにするため）


class Topics(BaseModel):
    topics: list[Topic]


class Digest(BaseModel):
    """1週間分の配信内容。"""

    issue_date: str
    intro: str = ""
    topics: list[Topic]
