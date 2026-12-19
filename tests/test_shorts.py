from pathlib import Path

from make_shorts import parse_text
from src.shorts import _font, clean, description, wrap

ROOT = Path(__file__).parent.parent


def test_parse_sample_text():
    d = parse_text((ROOT / "docs/sample_output_live.txt").read_text(encoding="utf-8"))
    assert d.issue_date == "2026/12/17"
    assert len(d.topics) == 5
    t = d.topics[1]
    assert t.category == "new_business"
    assert t.keywords == ["Orboh", "現場ロボット", "人手不足"]
    assert t.source == "PR TIMES 新着"
    assert t.url.startswith("https://prtimes.jp/")


def test_wrap_keeps_punctuation_off_line_start():
    font = _font(80)
    lines = wrap("細かい節約をするより、お金が勝手に増えていく仕組みを作ることが大事なんだよ。", font, 400)
    assert all(line[0] not in "、。" for line in lines)
    assert "".join(lines) == "細かい節約をするより、お金が勝手に増えていく仕組みを作ることが大事なんだよ。"


def test_beats_render_and_description():
    from src.short_script import beats, fallback, narration
    from src.shorts import render_beat

    d = parse_text((ROOT / "docs/sample_output_live.txt").read_text(encoding="utf-8"))
    t = d.topics[1]
    script = fallback(t)
    bs = beats(script)
    assert bs[0].section == "hook" and bs[-1].section != "cta"
    assert beats(script, "LINEで配信中")[-1].section == "cta"
    assert [b.index for b in bs if b.section == "point"] == [0, 1, 2]
    assert any(b.section == "opinion" for b in bs) and any(b.section == "ask" for b in bs)
    img = render_beat(bs[0], script, t, d.issue_date, 0, len(bs))
    assert img.size == (1080, 1920)
    assert "ひとつ目" in narration(next(b for b in bs if b.section == "point"))
    title, body = description(t, script, "https://lin.ee/example")
    assert title.startswith("【") and title.endswith("#Shorts") and "https://lin.ee/example" in body
    assert clean("🚀 テスト！") == "テスト！"


def test_split_points_prefers_long_pause_near_expected_position():
    from src.shorts import split_points

    texts = ["あ" * 10, "い" * 30, "う" * 30, "え" * 30]  # 目安：3, 12, 21秒あたり
    silences = [(1.0, 1.3), (2.6, 3.6), (8.0, 8.3), (11.5, 12.5), (13.0, 13.2), (20.5, 21.5)]
    cuts = split_points(texts, 30.0, silences)
    assert [round(c, 1) for c in cuts] == [3.1, 12.0, 21.0]


def test_split_points_without_pauses_falls_back_to_text_length():
    from src.shorts import split_points

    cuts = split_points(["a" * 10, "b" * 10], 10.0, [])
    assert cuts == [5.0]
