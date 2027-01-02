"""データ型の定義。"""
from __future__ import annotations

from datetime import datetime
from typing import Literal

from pydantic import BaseModel, Field

Category = Literal["new_business", "money", "opportunity"]


class Article(BaseModel):
    """RSSから取得した1記事（タイトルと要約。選んだ記事だけ detail に詳しい中身）。"""

    id: int = 0
    title: str
    url: str
    summary: str = ""
    source: str
    category: Category
    published: datetime | None = None
    theme: str = ""  # 種類（diversity.THEMES のどれか）
    detail: str = ""  # 選んだ記事だけ：元ページの詳しい中身（enrich.py）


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
    insight: str = Field(default="", description="② 思考：なぜ今？誰が得して誰が損する？次に何が起きそう？")
    act_work: str = Field(default="", description="③ 行動（仕事・ビジネスで）")
    act_money: str = Field(default="", description="③ 行動（お金で。分野・確かめ方まで、個別銘柄の売買は勧めない）")
    act_self: str = Field(default="", description="③ 行動（自分の身の回りで、今週できること）")
    keywords: list[str] = Field(description="④ 注目キーワード 2〜3個")
    hook: str = Field(default="", description="通知の1行目に出す、思わず開きたくなる一言（25文字以内）")
    url: str = ""
    source: str = ""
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
