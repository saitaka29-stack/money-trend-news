"""専門用語に（＝やさしい説明）を付ける。AIが付け忘れたときの保険。"""
from __future__ import annotations

GLOSSARY: dict[str, str] = {
    "インフレ": "物の値段が上がり続けること",
    "デフレ": "物の値段が下がり続けること",
    "利上げ": "お金を借りるときの利息を上げること",
    "利下げ": "お金を借りるときの利息を下げること",
    "日銀": "日本のお金の量や金利を決める銀行",
    "新NISA": "投資のもうけに税金がかからない国の制度",
    "NISA": "投資のもうけに税金がかからない国の制度",
    "iDeCo": "老後用に自分で積み立てる年金。税金が安くなる",
    "インデックス投資": "市場全体にまとめて投資する方法",
    "投資信託": "プロがまとめて運用してくれる投資の商品",
    "オルカン": "世界中の株にまとめて投資できる投資信託",
    "配当": "会社がもうけの一部を株主に配るお金",
    "資金調達": "事業のためにお金を集めること",
    "シリーズA": "創業まもない会社の本格的な資金集めの段階",
    "プレシード": "創業すぐの会社の最初の資金集め",
    "シード": "創業すぐの会社の最初の資金集め",
    "スタートアップ": "新しいアイデアで急成長をめざす若い会社",
    "SaaS": "ネット経由で月額で使うソフト",
    "DX": "デジタル化で仕事のやり方を変えること",
    "インバウンド": "海外から日本に来る旅行客",
    "M&A": "会社の買収や合併",
    "IPO": "会社の株を初めて売り出して上場すること",
    "上場": "会社の株を誰でも売り買いできるようにすること",
    "円安": "円の価値が下がること。輸入品が高くなる",
    "円高": "円の価値が上がること。輸入品が安くなる",
    "GDP": "国全体で1年に生み出したもうけの合計",
    "決算": "会社の1年（や3カ月）の成績発表",
    "AIエージェント": "人の代わりに作業を進めてくれるAI",
    "生成AI": "文章や画像を作れるAI",
    "サブスク": "月額などで定額払いするサービス",
    "ROI": "かけたお金に対してどれだけもうかったか",
}


def annotate(text: str, used: set[str] | None = None, limit: int = 2) -> str:
    """文中の専門用語の最初の1回に（＝説明）を付ける。すでに（…）が付いていれば付けない。"""
    used = used if used is not None else set()
    count = 0
    for term in sorted(GLOSSARY, key=len, reverse=True):  # 長い語を先に（新NISA > NISA）
        if count >= limit or term in used:
            continue
        i = text.find(term)
        if i == -1:
            continue
        end = i + len(term)
        # 長い語の一部（「新NISA」の中の「NISA」など）や、注釈済みは飛ばす
        before = text[:i]
        inside = (before.count("（") + before.count("(")) > (before.count("）") + before.count(")"))
        if (end < len(text) and text[end] in "（(") or inside:  # すでに説明つき・説明の中にある
            used.add(term)
            continue
        if any(term in u and term != u for u in used):
            continue
        text = text[:end] + f"（＝{GLOSSARY[term]}）" + text[end:]
        used.add(term)
        count += 1
    return text
