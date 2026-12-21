"""届ける記事の「種類」をばらけさせるルール（AI選定・AIなし選定の両方で使う）。

- 届ける記事はすべて違う種類（テーマ）にする
- AI関連の記事は最大1本
- ビジネス系（新ビジネス・起業 / 副業・稼ぎ方）を最低1本入れる
"""
from __future__ import annotations

import re
from typing import Literal

from .models import Article

Theme = Literal[
    "新ビジネス・起業",
    "副業・稼ぎ方",
    "投資・資産運用",
    "家計・制度・税金",
    "テクノロジー・AI",
    "不動産・地域・観光",
    "消費・流行",
    "経済・企業動向",
]
THEMES: list[str] = list(Theme.__args__)
BUSINESS_THEMES = {"新ビジネス・起業", "副業・稼ぎ方"}

AI_PATTERN = re.compile(r"(?<![A-Za-z])AI(?![A-Za-z])|人工知能|生成ＡＩ|ＡＩ|ChatGPT|LLM|Gemini|Claude|エージェント|機械学習|ディープラーニング", re.I)

# AIなしのときにテーマを決めるためのキーワード（上から順に判定）
THEME_KEYWORDS: list[tuple[str, list[str]]] = [
    ("副業・稼ぎ方", ["副業", "副収入", "稼ぐ", "稼げ", "フリーランス", "個人事業", "転職", "年収", "スキル"]),
    ("新ビジネス・起業", ["資金調達", "起業", "スタートアップ", "開業", "創業", "フランチャイズ", "新事業", "新サービス", "提供開始", "サービス開始", "発売", "参入", "シリーズA", "シリーズB"]),
    ("投資・資産運用", ["NISA", "金利", "利上げ", "日銀", "株価", "株式", "投資信託", "オルカン", "資産運用", "配当", "銘柄", "日経平均", "利回り"]),
    ("家計・制度・税金", ["消費税", "税", "補助金", "助成", "給付", "年金", "制度", "保険料", "物価", "値上げ", "家計"]),
    ("不動産・地域・観光", ["不動産", "空き家", "マンション", "住宅", "地方", "自治体", "観光", "インバウンド", "訪日", "旅行", "ホテル"]),
    ("消費・流行", ["ブーム", "人気", "流行", "トレンド", "売れ", "ヒット", "行列", "推し", "若者"]),
    ("テクノロジー・AI", ["AI", "人工知能", "ロボット", "半導体", "アプリ", "DX", "データ", "クラウド"]),
]


def is_ai(a: Article) -> bool:
    return bool(AI_PATTERN.search(a.title))


def guess_theme(a: Article) -> str:
    text = f"{a.title} {a.summary}"
    for theme, kws in THEME_KEYWORDS:
        if any(k.lower() in text.lower() for k in kws):
            return theme
    return "経済・企業動向"


def pick_diverse(ranked: list[tuple[Article, str]], max_n: int = 5) -> list[tuple[Article, str]]:
    """点数順に並んだ (記事, テーマ) から、ルールを守って max_n 本選ぶ。"""
    chosen: list[tuple[Article, str]] = []

    def ok(a: Article, theme: str) -> bool:
        if any(a is c for c, _ in chosen) or any(t == theme for _, t in chosen):
            return False
        if is_ai(a) and any(is_ai(c) for c, _ in chosen):
            return False
        return True

    # 1) ビジネス系を最低1本、先に確保
    for a, t in ranked:
        if t in BUSINESS_THEMES and ok(a, t):
            chosen.append((a, t))
            break
    # 2) 残りを点数順に、種類がかぶらないように
    for a, t in ranked:
        if len(chosen) >= max_n:
            break
        if ok(a, t):
            chosen.append((a, t))
    # 元の点数順に並べ直す
    order = {id(a): i for i, (a, _) in enumerate(ranked)}
    return sorted(chosen, key=lambda x: order[id(x[0])])
