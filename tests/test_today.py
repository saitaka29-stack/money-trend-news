"""「今日のニュース」の仕組みと、新しい画面（大きい猫・ポンと出る字幕・効果音）のテスト。"""
import json
from datetime import datetime, timedelta, timezone
from pathlib import Path

import tools.todays_news as tn
from src import sfx
from src.models import Article
from src.short_script import beats, fallback, split_long
from src.shorts import CAT_BOTTOM, CAT_MIN, POP_SCALES, _font, render_beat_frames, render_layers, wrap

ROOT = Path(__file__).parent.parent
JST = timezone(timedelta(hours=9))
NOW = datetime(2026, 12, 21, 15, 0, tzinfo=JST)


def _art(i, hours_ago, title="新サービスで資金調達"):
    return Article(title=f"{title}{i}", url=f"https://e/{i}", summary=f"要約{i}", source="PR TIMES 新着",
                   category="new_business", published=NOW - timedelta(hours=hours_ago))


def test_pick_window_extends_to_yesterday_only_when_needed():
    arts = [_art(i, 2) for i in range(8)] + [_art(10 + i, 30) for i in range(5)]
    got, back = tn.pick_window(arts, NOW, 5)
    assert back == 0 and len(got) == 8
    got, back = tn.pick_window(arts, NOW, 12)
    assert back == 1 and len(got) == 13


def test_candidates_skip_used_urls(tmp_path):
    used = tmp_path / "used.json"
    used.write_text(json.dumps({"sent": [{"url": "https://e/0", "sent_at": "x"}]}))
    data = tn.candidates(1, articles=[_art(i, 1) for i in range(3)], now=NOW, used_path=used)
    urls = [c["url"] for c in data["candidates"]]
    assert "https://e/0" not in urls and len(urls) == 2
    assert data["today"] == "12月21日" and data["candidates"][0]["date"] == "12月21日"
    assert set(data["next_formats"]) == set(tn.FORMATS)


def test_validate_finds_missing_parts_and_copies():
    cands = {"candidates": [{"url": "u", "title": "t", "date": "12月21日", "source": "PR TIMES",
                             "summary": "中小企業向けにAIで図面を作るサービスを始めたと発表しました"}]}
    bad = {"items": [{"url": "u", "topic": {}, "script": {"format": "qa", "tag": "x", "video_title": "x", "lines": [
        {"section": "hook", "text": "図面、AIで作れる？"},
        {"section": "news", "text": "中小企業向けにAIで図面を作るサービスを始めたにゃ"}]}}]}
    probs = tn.validate(bad, cands)
    assert any("opinion" in p for p in probs) and any("lesson" in p for p in probs)
    assert any("いつのニュース" in p for p in probs) and any("そのまま写して" in p for p in probs)
    good = {"items": [{"url": "u", "topic": {}, "script": {"format": "qa", "tag": "x", "video_title": "x", "lines": [
        {"section": "hook", "text": "図面、AIで作れる？"},
        {"section": "news", "text": "12月21日、PR TIMESによると、図面づくりをAIが手伝うにゃ。"},
        {"section": "opinion", "text": "ボクは手書きの図面が多い会社に効くと思うにゃ。"},
        {"section": "lesson", "text": "面倒な作業ほど、お金になるにゃ。"},
        {"section": "ask", "text": "あなたの仕事で、任せたい作業は何にゃ？"}]}}]}
    assert tn.validate(good, cands) == []
    assert tn.validate({"items": [{"url": "zzz", "script": {}}]}, cands)[0].endswith("URLをそのまま使う）")


def test_wrap_avoids_breaking_inside_katakana_word():
    lines = wrap("重い荷物、ロボットが運ぶ時代にゃ？", _font(120), 850)
    assert lines[0] == "重い荷物、" and lines[1].startswith("ロボット")
    assert all(_font(120).getlength(x) <= 850 + 120 for x in lines)


def test_long_sentence_is_split_for_tempo():
    parts = split_long("12月17日、PR TIMESによると、現場向けロボットの会社がお金を集めたにゃ。")
    assert len(parts) == 2 and "".join(parts).endswith("集めたにゃ。")


def test_big_cat_never_overlaps_caption():
    from make_shorts import parse_text

    t = parse_text((ROOT / "docs/sample_output_live.txt").read_text(encoding="utf-8")).topics[1]
    s = fallback(t)
    bs = beats(s)
    for i, b in enumerate(bs):
        L = render_layers(b, s, t, "2026/12/21", i, len(bs))
        assert L.cat.height >= CAT_MIN and L.cat_xy[1] + L.cat.height == CAT_BOTTOM
        if L.cat.height > CAT_MIN:  # 字幕の下に猫を置く（重ならない）
            assert L.cat_xy[1] >= L.fg_box[3]
    frames = render_beat_frames(bs[0], s, t, "2026/12/21", 0, len(bs))
    assert len(frames) == len(POP_SCALES) and frames[-1].size == (1080, 1920)


def test_sound_effects_are_short_and_quiet(tmp_path):
    for kind in ("pop", "kira", "pico"):
        x = sfx.sound(kind)
        assert 0.05 < len(x) / sfx.SR < 0.5 and abs(x).max() <= 1.0
        assert sfx.write(kind, tmp_path / f"{kind}.wav").stat().st_size > 1000
    assert sfx.for_section("hook") == "kira" and sfx.for_section("news") == "pop"


def test_build_writes_scripts_history_and_marks_used(tmp_path, monkeypatch):
    cands = {"issue_date": "2026/12/21", "candidates": [{"url": "u1", "title": "t", "date": "12月21日",
                                                          "source": "PR TIMES 新着", "category": "new_business",
                                                          "summary": "要約"}]}
    (tmp_path / "candidates.json").write_text(json.dumps(cands, ensure_ascii=False))
    plan = {"items": [{"url": "u1", "topic": {"headline": "見出し", "what": "w", "chance": "c", "keywords": ["k"]},
                       "script": {"format": "future", "tag": "x", "video_title": "タイトル", "lines": [
                           {"section": "hook", "text": "つかみにゃ？"},
                           {"section": "news", "text": "12月21日、PR TIMESによると、何か始まったにゃ。"},
                           {"section": "opinion", "text": "ボクは伸びると思うにゃ。"},
                           {"section": "lesson", "text": "変化の裏に仕事ありにゃ。"},
                           {"section": "ask", "text": "あなたはどう思うにゃ？"}]}}]}
    pp = tmp_path / "plan.json"
    pp.write_text(json.dumps(plan, ensure_ascii=False))
    got = {}

    def fake_make(digest, out_dir, **kw):
        got["digest"], got["out"] = digest, out_dir
        return []

    monkeypatch.setattr(tn, "make_shorts", fake_make)
    hist, used = tmp_path / "h.json", tmp_path / "u.json"
    tn.build(pp, out_root=tmp_path, history_path=hist, used_path=used)
    assert got["digest"].topics[0].date == "12月21日" and got["digest"].topics[0].source == "PR TIMES 新着"
    script = json.loads((tmp_path / "20261221" / "20261221_1_台本.json").read_text())
    assert script["format"] == "future" and script["theme"]
    assert json.loads(hist.read_text())[0]["format"] == "future"
    assert "u1" in used.read_text()


def test_shuffle_pick_is_random_skips_notices_and_limits_ai():
    import random

    items = [{"url": f"u{i}", "title": t, "source": "PR TIMES", "category": "new_business", "score": 20, "date": ""}
             for i, t in enumerate(["AIで経理が楽に", "生成AIの新サービス", "空き家を店に変える", "NISAの新ルール",
                                    "副業の確定申告が変わる", "AI活用セミナーを開催", "円安で旅行客が増加"])]
    seen = set()
    for seed in range(20):
        got = tn.shuffle_pick(items, 3, random.Random(seed))
        assert len(got) == 3
        assert sum(x["ai"] for x in got) <= 1  # AIは多くても1本（必須ではない）
        assert all("セミナー" not in x["title"] for x in got)
        seen.add(tuple(sorted(x["url"] for x in got)))
    assert len(seen) > 3  # 毎回ちがう組み合わせになる
