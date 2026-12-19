"""YouTubeの「独自性のないコンテンツ」にならないための仕組みのテスト。"""
from pathlib import Path

from make_shorts import parse_text
from src.short_script import (FORMATS, clean_script, Line, ShortScript, beats, check, copied_lines, cta_for, formats_by_recency,
                              repair)
from src.shorts import THEMES, description, render_beat, theme_by_name, themes_by_recency

ROOT = Path(__file__).parent.parent
TOPIC = parse_text((ROOT / "docs/sample_output_live.txt").read_text(encoding="utf-8")).topics[1]


def _script(lines, fmt="chance3"):
    return ShortScript(format=fmt, tag="要注目", video_title="テスト", lines=[Line(**x) for x in lines])


def test_check_requires_opinion_and_question():
    s = _script([{"section": "hook", "text": "つかみ"}, {"section": "news", "text": "ニュースだにゃ"}])
    problems = check(s, [])
    assert any("opinion" in p for p in problems) and any("ask" in p for p in problems)
    fixed = repair(s, TOPIC)
    assert fixed.texts("opinion") and fixed.texts("ask")


def test_copied_article_sentence_is_detected():
    src = "大変な力仕事の現場で代わりに動いてくれるロボットを作る会社が、お金を集めたよ。"
    s = _script([{"section": "news", "text": "大変な力仕事の現場で代わりに動いてくれるロボットだにゃ"},
                 {"section": "opinion", "text": "ボクは導入支援が伸びると思うにゃ"}])
    assert copied_lines(s, [src]) == ["大変な力仕事の現場で代わりに動いてくれるロボットだにゃ"]


def test_formats_and_themes_rotate():
    assert formats_by_recency(["chance3"])[0] != "chance3"
    used = []
    for _ in range(len(FORMATS)):
        used.insert(0, formats_by_recency(used)[0])
    assert sorted(used) == sorted(FORMATS)  # 5本続けて作れば5種類すべて使う
    assert themes_by_recency(["navy"])[0] != "navy"
    assert len({th.pattern for th in THEMES}) == len(THEMES)  # 背景の柄はすべて違う


def test_cta_varies():
    s = _script([{"section": "hook", "text": "x"}])
    first = cta_for(s)
    assert cta_for(s, [first]) != first


def test_every_section_renders_and_description_has_originality():
    lines = [
        {"section": "hook", "text": "現場の力仕事、誰がやるにゃ？"},
        {"section": "summary", "text": "結論、導入支援がアツいにゃ"},
        {"section": "news", "text": "PR TIMESによると資金調達したにゃ"},
        {"section": "question", "text": "ロボットって高くないにゃ？"},
        {"section": "answer", "text": "レンタルの形も増えてるにゃ"},
        {"section": "merit", "label": "人手不足の解消", "text": "重い作業を任せられるにゃ"},
        {"section": "merit", "label": "安全", "text": "けがが減るにゃ"},
        {"section": "caution", "label": "導入コスト", "text": "最初はお金がかかるにゃ"},
        {"section": "future", "label": "まず物流から", "text": "倉庫で広がりそうだにゃ"},
        {"section": "opinion", "text": "ボクは保守の仕事が伸びると思うにゃ。動く機械は必ず点検がいるからにゃ"},
        {"section": "action", "text": "近くの現場の自動化を調べるにゃ"},
        {"section": "ask", "text": "あなたの職場、何を任せたいにゃ？"},
        {"section": "closing", "text": "現場の未来が楽しみだにゃ！"},
    ]
    s = _script(lines, "qa")
    bs = beats(s)
    for th in THEMES:
        for k, b in enumerate(bs):
            assert render_beat(b, s, TOPIC, "2026/12/17", k, len(bs), th).size == (1080, 1920)
    title, body = description(TOPIC, s)
    assert "ネコの考察" in body and "保守の仕事" in body and "何を任せたい" in body
    assert "AI音声" in body and "独自の解説" in body
    assert theme_by_name("nope").name == THEMES[0].name


def test_legacy_script_still_loads():
    old = {"tag": "要注目", "video_title": "t", "hook": "h", "news": ["n"], "why": [], "points": [
        {"label": "a", "detail": "b"}], "you": ["y"], "action": "act", "closing": "c"}
    s = ShortScript.model_validate(old)
    assert [x.section for x in s.lines] == ["hook", "news", "point", "you", "action", "closing"]


def test_generic_labels_become_specific_without_repeating():
    s = ShortScript.model_validate({"format": "proscons", "tag": "x", "video_title": "x", "lines": [
        {"section": "hook", "text": "家は買う？借りる？"},
        {"section": "news", "text": "ニュースだにゃ。"},
        {"section": "merit", "label": "いいところ", "text": "賃貸なら身軽に引っ越せて生活費も調整しやすいんだにゃ！"},
        {"section": "caution", "label": "気をつけたいところ", "text": "でも賃貸はずっと家賃を払い続ける不安があるんだにゃ。"},
        {"section": "opinion", "text": "ボクは柔軟に選ぶべきだと思うにゃ。"},
        {"section": "ask", "text": "あなたはどっち派にゃ？"}]})
    s = clean_script(s, "proscons")
    labels = [x.label for x in s.lines if x.section in ("merit", "caution")]
    assert "いいところ" not in labels and "気をつけたいところ" not in labels
    texts = [b.text for b in beats(s) if b.section in ("merit", "caution")]
    assert all(t.count("賃貸") == 1 for t in texts)


def test_posting_list_is_minimal_and_has_no_placeholder():
    from src.shorts import POSTING_GUIDE, posting_list
    d = parse_text((Path(__file__).parent.parent / "docs/sample_output_live.txt").read_text(encoding="utf-8"))
    from src.short_script import fallback
    s = fallback(d.topics[1])
    title, body = description(d.topics[1], s, "")
    assert "ここに" not in body and "友だち追加" not in body  # URLが無いときはLINE案内を書かない
    assert "ネコの考察" in body and "AI音声" in body and "#Shorts" in title
    assert "https://lin.ee/x" in description(d.topics[1], s, "https://lin.ee/x")[1]
    text = posting_list([("a.mp4", title, body)])
    assert text.startswith(POSTING_GUIDE) and "▼タイトル" in text and "▼説明欄" in text


def test_news_date_and_lesson_are_required():
    from datetime import datetime, timezone

    from src.short_script import fallback
    from src.writer import jp_date

    assert jp_date(datetime(2026, 12, 29, 16, 0, tzinfo=timezone.utc)) == "12月30日"  # 日本時間に直す
    assert jp_date(None) == ""
    d = parse_text((Path(__file__).parent.parent / "docs/sample_output_live.txt").read_text(encoding="utf-8"))
    t = d.topics[1].model_copy(update={"date": "12月30日", "mindset": "変化の裏に仕事ありにゃ。"})
    s = ShortScript.model_validate({"format": "chance3", "tag": "x", "video_title": "x", "lines": [
        {"section": "hook", "text": "びっくりにゃ"}, {"section": "news", "text": "PR TIMESによると、何かが起きたにゃ。"},
        {"section": "opinion", "text": "ボクは良いと思うにゃ。"}, {"section": "ask", "text": "どう思う？"}]})
    probs = check(s, [], "12月30日")
    assert any("lesson" in p for p in probs) and any("いつのニュース" in p for p in probs)
    fixed = repair(s, t)
    assert fixed.texts("news")[0].startswith("12月30日、") and fixed.texts("lesson") == ["変化の裏に仕事ありにゃ。"]
    assert not check(fixed, [], "12月30日")
    fb = fallback(t)
    assert fb.texts("news")[0].startswith("12月30日、") and fb.texts("lesson")
    for i, b in enumerate(beats(fb)):
        render_beat(b, fb, t, d.issue_date, i, 3)
    assert "ここから学べること" in description(t, fb)[1]
