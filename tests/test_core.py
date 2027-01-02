"""LLMやネットを使わずに確認できる部分のテスト。  python -m pytest -q"""
import json
from pathlib import Path

from src.collector import collect, load_fixture, normalize_url
from src.dedup import SentStore
from src.formatter import flex, text
from src.models import Digest, Topic

FIX = Path(__file__).parent / "fixtures/sample_articles.json"


def test_normalize_url_strips_tracking():
    assert normalize_url("https://Example.com/a?utm_source=x&id=1#top") == "https://example.com/a?id=1"


def test_dedup_excludes_sent_and_duplicates(tmp_path):
    arts = load_fixture(FIX)
    store = SentStore(tmp_path / "sent.json")
    store.add([arts[0].url])
    store.save()
    again = SentStore(tmp_path / "sent.json")
    fresh = again.filter_new(arts + [arts[1]])
    assert arts[0].url not in {a.url for a in fresh}
    assert len(fresh) == len(arts) - 1


def test_collect_continues_when_source_fails(tmp_path):
    cfg = tmp_path / "s.yaml"
    cfg.write_text(
        "settings: {timeout_sec: 2}\nsources:\n"
        "  - {name: bad, url: 'http://127.0.0.1:9/none.xml', category: money}\n",
        encoding="utf-8",
    )
    assert collect(cfg) == []  # 例外で止まらない


def test_render_text_and_flex():
    t = Topic(headline="見出し", what="何", keywords=["A", "B"], url="https://e.com", source="S")
    d = Digest(issue_date="2026/12/14", intro="導入", topics=[t] * 3)
    msgs = text.render(d)
    assert len(msgs) == 1 and "1️⃣" in msgs[0] and "#A / #B" in msgs[0]
    fl = flex.render(d)
    assert fl[0]["contents"]["type"] == "carousel" and len(fl[0]["contents"]["contents"]) == 3
    json.dumps(fl, ensure_ascii=False)


def test_openai_compatible_request_and_parse(monkeypatch):
    """GitHub Models 経路：送る中身（strictスキーマ・認証）と応答の読み取りを確認。"""
    from src import llm_client
    from src.models import Selection

    sent = {}

    class Resp:
        status_code = 200
        text = ""

        def json(self):
            content = json.dumps({"picks": [{"article_id": 1, "score": 90, "reason": "ok"}]})
            return {"choices": [{"message": {"content": content}}]}

    def fake_post(url, headers, json, timeout):
        sent.update(url=url, headers=headers, body=json)
        return Resp()

    monkeypatch.setattr(llm_client.requests, "post", fake_post)
    monkeypatch.setenv("LLM_PROVIDER", "github")
    monkeypatch.setenv("GITHUB_TOKEN", "t")
    monkeypatch.delenv("LLM_MODEL", raising=False)
    r = llm_client.generate_json("p", Selection, "s")
    assert r.picks[0].article_id == 1
    assert sent["url"] == "https://models.github.ai/inference/chat/completions"
    assert sent["headers"]["Authorization"] == "Bearer t"
    schema = sent["body"]["response_format"]["json_schema"]["schema"]
    item = schema["properties"]["picks"]["items"]
    assert item["additionalProperties"] is False and set(item["required"]) == {"article_id", "score", "theme", "reason"}


def test_strict_schema_topics_all_required():
    from src.llm_client import _schema
    from src.writer import _Written

    s = _schema(_Written, strict=True)
    topic = s["properties"]["topics"]["items"]
    assert set(topic["required"]) == set(topic["properties"]) and topic["additionalProperties"] is False


def test_extract_json_handles_fences_and_text():
    from src.llm_client import _extract_json

    assert _extract_json('```json\n{"a": 1}\n```') == {"a": 1}
    assert _extract_json('はい、こちらです。{"a": {"b": 2}} 以上です') == {"a": {"b": 2}}


def test_falls_back_to_json_object_mode(monkeypatch):
    """json_schemaで空応答が続いたら、最後は json_object モードで成功すること。"""
    from src import llm_client
    from src.models import Selection

    modes = []
    good = json.dumps({"picks": [{"article_id": 2, "score": 70, "reason": "x"}]})

    class Resp:
        status_code = 200
        text = ""

        def __init__(self, content):
            self.content = content

        def json(self):
            return {"choices": [{"message": {"content": self.content}, "finish_reason": "stop"}]}

    def fake_post(url, headers, json, timeout):
        mode = json["response_format"]["type"]
        modes.append(mode)
        return Resp(good if mode == "json_object" else "")

    monkeypatch.setattr(llm_client.requests, "post", fake_post)
    monkeypatch.setattr(llm_client.time, "sleep", lambda s: None)
    monkeypatch.setenv("LLM_PROVIDER", "github")
    monkeypatch.setenv("GITHUB_TOKEN", "t")
    r = llm_client.generate_json("p", Selection)
    assert r.picks[0].article_id == 2
    assert modes == ["json_schema", "json_schema", "json_object"]


def test_non_json_http_body_reports_details(monkeypatch):
    from src import llm_client

    class Resp:
        status_code = 200
        text = "<html>oops</html>"
        headers = {"Content-Type": "text/html"}
        url = "https://models.github.ai/inference/chat/completions"

        def json(self):
            raise ValueError("no json")

    monkeypatch.setattr(llm_client.requests, "post", lambda *a, **k: Resp())
    import pytest

    with pytest.raises(RuntimeError, match="text/html"):
        llm_client._post("u", {}, {})


def test_rule_based_selects_balanced_and_skips_noise():
    from src import rule_based

    arts = load_fixture(FIX)
    chosen = rule_based.select(arts, 5)
    titles = " ".join(a.title for a in chosen)
    assert 3 <= len(chosen) <= 5
    assert {a.category for a in chosen} == {"new_business", "money", "opportunity"}
    assert "プロ野球" not in titles and "社長交代" not in titles
    d = rule_based.write(chosen)
    assert all(t.headline and t.what and t.act_work and t.keywords for t in d.topics)
    assert text.render(d)[0]


def test_auto_skips_providers_without_keys(monkeypatch):
    from src import llm_client
    from src.models import Selection

    called = []

    def fake(provider, *a, **k):
        called.append(provider)
        raise RuntimeError("down")

    monkeypatch.setattr(llm_client, "_generate_with", fake)
    monkeypatch.setenv("LLM_PROVIDER", "auto")
    monkeypatch.delenv("GEMINI_API_KEY", raising=False)
    monkeypatch.delenv("OPENAI_API_KEY", raising=False)
    import pytest

    with pytest.raises(RuntimeError):
        llm_client.generate_json("p", Selection)
    assert called == ["pollinations"]


def test_selector_prompt_fits_free_ai_limit(monkeypatch):
    from src import selector
    from src.models import Article, Selection

    seen = {}

    def fake(prompt, schema, system=""):
        seen["len"] = len(prompt) + len(system)
        return Selection(picks=[])

    monkeypatch.setattr(selector, "generate_json", fake)
    arts = [Article(title="長いタイトル" * 20, url=f"https://e.com/{i}", summary="要約" * 100, source="S", category="money") for i in range(300)]
    selector.select(arts)
    assert seen["len"] < 14000  # 無料AI（1回16,000文字まで）に収まる


def test_clean_removes_prtimes_noise():
    from src.collector import _clean

    s = _clean("[株式会社ABC] [画像: https://prcdn.example/x.jpg] 新サービスを開始しました。")
    assert s == "新サービスを開始しました。"


def test_free_limit_waits_and_retries(monkeypatch):
    from src import llm_client
    from src.models import Selection

    waits, calls = [], []
    good = json.dumps({"picks": [{"article_id": 0, "score": 60, "reason": "x"}]})

    class Resp:
        def __init__(self, code, body):
            self.status_code, self.text, self.headers = code, body, {}

        def json(self):
            return {"choices": [{"message": {"content": good}}]}

    def fake_post(url, headers, json, timeout):
        calls.append(1)
        if len(calls) == 1:
            return Resp(402, '{"error":{"code":"FREE_LIMIT","message":"Free limit reached. Retry after 39s"}}')
        return Resp(200, "")

    monkeypatch.setattr(llm_client.requests, "post", fake_post)
    monkeypatch.setattr(llm_client.time, "sleep", lambda s: waits.append(s))
    monkeypatch.setattr(llm_client, "_pollinations_models", lambda: [])
    monkeypatch.setenv("LLM_PROVIDER", "pollinations")
    assert llm_client.generate_json("p", Selection).picks[0].score == 60
    assert waits == [42]


def test_pick_diverse_rules():
    from src.diversity import is_ai, pick_diverse
    from src.models import Article

    def art(t):
        return Article(title=t, url=f"https://e.com/{t}", source="S", category="money")

    ranked = [
        (art("AIで株価予測"), "投資・資産運用"),
        (art("生成AIの新機能"), "テクノロジー・AI"),
        (art("AI家計簿アプリ"), "家計・制度・税金"),
        (art("NISA口座が増加"), "投資・資産運用"),
        (art("消費税が下がる"), "家計・制度・税金"),
        (art("空き家ビジネス"), "不動産・地域・観光"),
        (art("推し活市場が拡大"), "消費・流行"),
        (art("冷凍食品の無人店で開業"), "新ビジネス・起業"),
    ]
    chosen = pick_diverse(ranked, 5)
    themes = [t for _, t in chosen]
    assert len(chosen) == 5
    assert len(set(themes)) == 5  # 種類がかぶらない
    assert sum(is_ai(a) for a, _ in chosen) <= 1  # AIは1本まで
    assert "新ビジネス・起業" in themes  # ビジネス系が入る


def test_plan_recipients_caps_and_owner_first():
    from src.line_sender import plan_recipients

    subs = [f"U{i}" for i in range(1, 61)]
    to, skipped = plan_recipients(subs, "OWNER", 40, 200)
    assert to[0] == "OWNER" and len(to) == 40 and to[-1] == "U39"
    assert skipped[0] == "U40" and len(skipped) == 21
    # 今月の残りが少なければ、そこまでしか送らない
    to, skipped = plan_recipients(subs, "OWNER", 40, 10)
    assert len(to) == 10
    # 自分が名簿にいても二重にならない
    to, _ = plan_recipients(["OWNER", "U1"], "OWNER", 40, None)
    assert to == ["OWNER", "U1"]


def test_send_subscribers_never_exceeds_quota(monkeypatch):
    from src import line_sender

    posted, notes = [], []
    monkeypatch.setenv("LINE_CHANNEL_ACCESS_TOKEN", "t")
    monkeypatch.setenv("LINE_USER_ID", "OWNER")
    monkeypatch.setattr(line_sender, "remaining_quota", lambda: 5)
    monkeypatch.setattr(line_sender, "fetch_subscribers", lambda: [{"id": f"U{i}", "interests": []} for i in range(50)])
    monkeypatch.setattr(line_sender, "_post", lambda kind, body: posted.append((kind, len(body["to"]))))
    monkeypatch.setattr(line_sender, "notify_owner", lambda m: notes.append(m))
    line_sender.send([{"type": "text", "text": "x"}], "subscribers")
    assert posted == [("multicast", 5)]
    assert notes and "46人には送りませんでした" in notes[0]


def test_broadcast_refused_when_too_many(monkeypatch):
    from src import line_sender

    posted, notes = [], []
    monkeypatch.setattr(line_sender, "remaining_quota", lambda: 200)
    monkeypatch.setattr(line_sender, "follower_reach", lambda: 55)
    monkeypatch.setattr(line_sender, "_post", lambda kind, body: posted.append(kind))
    monkeypatch.setattr(line_sender, "notify_owner", lambda m: notes.append(m))
    line_sender.send([], "broadcast")
    assert posted == [] and "broadcast を中止" in notes[0]


def test_pollinations_tries_default_then_listed_models(monkeypatch):
    from src import llm_client
    from src.models import Selection

    tried = []
    good = json.dumps({"picks": [{"article_id": 0, "score": 50, "theme": "消費・流行", "reason": "x"}]})

    class Resp:
        def __init__(self, code, body=""):
            self.status_code, self.text, self.headers = code, body, {}

        def json(self):
            return {"choices": [{"message": {"content": good}}]}

    def fake_post(url, headers, json, timeout):
        tried.append(json.get("model", ""))
        return Resp(200) if json.get("model") == "new-model" else Resp(400, "Invalid model")

    class ListResp:
        def raise_for_status(self):
            pass

        def json(self):
            return [{"name": "paid", "tier": "seed"}, {"name": "new-model", "tier": "anonymous", "output_modalities": ["text"]}]

    monkeypatch.setattr(llm_client.requests, "post", fake_post)
    monkeypatch.setattr(llm_client.requests, "get", lambda *a, **k: ListResp())
    monkeypatch.setenv("LLM_PROVIDER", "pollinations")
    monkeypatch.delenv("LLM_MODEL", raising=False)
    assert llm_client.generate_json("p", Selection).picks[0].score == 50
    assert tried == ["", "new-model"]


def test_pollinations_gives_up_fast_when_service_broken(monkeypatch):
    from src import llm_client
    from src.models import Selection
    import pytest

    tried = []

    class Resp:
        status_code, headers = 400, {}
        text = 'Invalid model or alias: "openai/gpt-6-luna:classic"'

    monkeypatch.setattr(llm_client.requests, "post", lambda url, headers, json, timeout: (tried.append(1), Resp())[1])
    monkeypatch.setattr(llm_client, "_pollinations_models", lambda: ["a", "b"])
    monkeypatch.setenv("LLM_PROVIDER", "pollinations")
    with pytest.raises(RuntimeError):
        llm_client.generate_json("p", Selection)
    assert len(tried) == 2  # 2回続けてモデル無効なら打ち切る（a, b は試さない）


def test_gemini_tries_other_key_styles(monkeypatch):
    from src import llm_client
    from src.models import Selection

    seen = []
    good = json.dumps({"picks": [{"article_id": 0, "score": 70, "theme": "消費・流行", "reason": "x"}]})

    class Resp:
        def __init__(self, code, text=""):
            self.status_code, self.text, self.headers = code, text, {}

        def json(self):
            return {"candidates": [{"content": {"parts": [{"text": good}]}}]}

    def fake_post(url, headers, json, timeout):
        seen.append(("key=" in url, "Authorization" in headers))
        if "Authorization" in headers:
            return Resp(200)
        return Resp(401, '{"error":{"status":"UNAUTHENTICATED","message":"API key not valid"}}')

    monkeypatch.setattr(llm_client.requests, "post", fake_post)
    monkeypatch.setenv("LLM_PROVIDER", "gemini")
    monkeypatch.setenv("GEMINI_API_KEY", "AQ.test")
    assert llm_client.generate_json("p", Selection).picks[0].score == 70
    assert seen == [(False, False), (True, False), (False, True)]


def test_gemini_key_loaded_from_apps_script(monkeypatch):
    from src import llm_client

    class R:
        def json(self):
            return {"active": [], "gemini_api_key": "AQ.fromsheet"}

    got = {}
    monkeypatch.setattr(llm_client.requests, "get", lambda url, params, timeout: (got.update(params), R())[1])
    monkeypatch.setattr(llm_client, "_gemini_loaded", False)
    monkeypatch.setenv("GEMINI_API_KEY", "")  # 終了後に元へ戻るよう setenv で記録
    monkeypatch.delenv("GITHUB_ACTIONS", raising=False)
    monkeypatch.setenv("SUBSCRIBERS_URL", "https://script.example/exec")
    monkeypatch.setenv("SUBSCRIBERS_TOKEN", "secret")
    llm_client._load_gemini_key_from_sheet()
    import os

    assert os.environ["GEMINI_API_KEY"] == "AQ.fromsheet" and got == {"token": "secret", "want": "gemini"}


def test_personalize_interest_first_and_rules():
    from src.personalize import pick_for
    from src.models import Topic

    def tp(h, theme, ai=False):
        return Topic(headline=h, what="w", keywords=["k"], theme=theme, ai=ai, url=f"https://e/{h}")

    pool = [
        tp("税", "家計・制度・税金"), tp("AI1", "テクノロジー・AI", True), tp("株", "投資・資産運用"),
        tp("起業", "新ビジネス・起業"), tp("旅", "不動産・地域・観光"), tp("流行", "消費・流行"),
        tp("副業", "副業・稼ぎ方"), tp("会社", "経済・企業動向"),
    ]
    got = [t.headline for t in pick_for(pool, ("消費・流行", "副業・稼ぎ方"), 5)]
    assert got[:2] == ["流行", "副業"] and len(got) == 5
    default = [t.headline for t in pick_for(pool, (), 5)]
    assert "起業" in default and len(default) == 5


def test_send_groups_by_interest(monkeypatch):
    from src import line_sender

    posted = []
    monkeypatch.setenv("LINE_USER_ID", "OWNER")
    monkeypatch.setattr(line_sender, "remaining_quota", lambda: 200)
    monkeypatch.setattr(line_sender, "fetch_subscribers", lambda: [
        {"id": "A", "interests": ["投資・資産運用"]}, {"id": "B", "interests": ["投資・資産運用"]}, {"id": "C", "interests": []}])
    monkeypatch.setattr(line_sender, "_post", lambda kind, body: posted.append((sorted(body["to"]), body["messages"][0]["text"])))
    groups = line_sender.send(lambda i: [{"type": "text", "text": "|".join(i) or "標準"}], "subscribers")
    assert sorted(posted) == [(["A", "B"], "投資・資産運用"), (["C", "OWNER"], "標準")]
    assert set(groups) == {("投資・資産運用",), ()}


def test_teaser_is_first_line():
    from src.models import Topic

    t = Topic(headline="見出し", hook="食費が下がる？来年4月に起きること", what="w", keywords=["k"])
    d = Digest(issue_date="2026/12/21", intro="i", topics=[t, t, t])
    assert text.render(d)[0].split("\n")[0] == "🔥食費が下がる？来年4月に起きること｜ほか2本"


def test_glossary_annotates_once():
    from src.glossary import annotate

    s = annotate("新NISAで投資。NISAは便利。インフレ（＝物価上昇）に強い")
    assert s.count("（＝") == 2 and s.startswith("新NISA（＝")


def test_actions_rendered_and_rule_based_fills_them():
    from src.formatter.text import render_topic
    from src.models import Topic
    t = Topic(headline="h", what="w", keywords=["k"], act_work="提案する", act_money="分野に注目", act_self="今日確認")
    out = render_topic(0, t)
    assert "🎯 行動（ビジネス視点）\n・仕事で：提案する\n・お金で：分野に注目\n・自分で：今日確認" in out
    assert "🎯" not in render_topic(0, Topic(headline="h", what="w", keywords=["k"]))
    from pathlib import Path
    from src import rule_based
    from src.collector import load_fixture
    d = rule_based.write(rule_based.select(load_fixture(Path("tests/fixtures/sample_articles.json"))))
    assert all(t.act_work and t.act_money and t.act_self for t in d.topics)


def test_main_falls_back_without_ai(tmp_path):
    """AIが全部使えなくても、キーワード方式で最後まで作れる（予備の道が壊れていないか）"""
    import os, subprocess, sys
    env = {**os.environ, "LLM_PROVIDER": "none"}
    r = subprocess.run([sys.executable, "main.py", "--dry-run", "--fixture", "tests/fixtures/sample_articles.json"],
                       capture_output=True, text=True, env=env, timeout=120)
    assert r.returncode == 0, r.stderr[-800:]
    assert "🎯 行動（ビジネス視点）" in r.stdout


def test_reading_comes_before_actions_and_hidden_when_empty():
    from src.formatter.text import render_topic
    from src.models import Topic
    out = render_topic(0, Topic(headline="h", what="w", keywords=["k"], insight="得するのは守る側", act_work="提案"))
    assert out.index("🤔 そもそも何") < out.index("🧠 思考") < out.index("🎯 行動") < out.index("👀 注目キーワード")
    assert "🧠" not in render_topic(0, Topic(headline="h", what="w", keywords=["k"]))
    assert "💰" not in out and "🔍" not in out


def test_busy_gemini_waits_and_retries_another_round(monkeypatch):
    from pydantic import BaseModel
    from src import llm_client

    class S(BaseModel):
        x: int

    calls = []

    def fake(provider, model, prompt, schema, system, retries):
        calls.append(model)
        if len(calls) <= 2:  # 1巡目は2モデルとも混雑
            raise llm_client.TemporaryError("一時的なエラー 503: overloaded")
        return S(x=1)

    monkeypatch.setattr(llm_client, "_with_retry", fake)
    monkeypatch.setattr(llm_client.time, "sleep", lambda s: None)
    assert llm_client._generate_with("gemini", "p", S, "", 0, False).x == 1
    assert len(calls) == 3

    calls.clear()

    def bad_key(*a):
        calls.append(1)
        raise RuntimeError("HTTP 400: API key not valid")

    monkeypatch.setattr(llm_client, "_with_retry", bad_key)
    import pytest
    with pytest.raises(RuntimeError):
        llm_client._generate_with("gemini", "p", S, "", 0, False)
    assert len(calls) == 2  # 待っても直らないエラーはもう一巡しない


def test_publish_latest_posts_groups_default_and_single_themes(monkeypatch):
    from src import line_sender
    from src.diversity import THEMES
    sent = {}

    class R:
        text = '{"ok":true}'

    monkeypatch.setenv("SUBSCRIBERS_URL", "https://gas.example/exec")
    monkeypatch.setenv("SUBSCRIBERS_TOKEN", "tok")
    monkeypatch.setattr(line_sender.requests, "post", lambda url, json, timeout: sent.update(json) or R())
    line_sender.publish_latest(lambda k: [{"type": "text", "text": "|".join(k) or "std"}], [("投資・資産運用", "副業・稼ぎ方")])
    assert sent["type"] == "latest" and sent["token"] == "tok"
    assert sent["issues"][""] == [{"type": "text", "text": "std"}]
    assert "投資・資産運用,副業・稼ぎ方" in sent["issues"]
    assert all(t in sent["issues"] for t in THEMES)


def test_annotate_skips_terms_inside_existing_explanation():
    from src.glossary import annotate

    s = "投資の詰め合わせパック（＝投資信託）の順位"
    assert annotate(s) == s


def test_sent_this_week_uses_japan_monday(tmp_path):
    from datetime import datetime, timezone
    from src.dedup import SentStore

    s = SentStore(tmp_path / "h.json")
    s.records = [{"url": "u", "sent_at": "2026-12-27T22:40:00+00:00"}]  # 月曜 7:40 JST
    assert s.sent_this_week(datetime(2026, 12, 28, 2, 0, tzinfo=timezone.utc))      # 同じ月曜の11時
    assert not s.sent_this_week(datetime(2027, 1, 3, 22, 30, tzinfo=timezone.utc))  # 次の月曜 7:30
    s.records = [{"url": "u", "sent_at": "2026-12-27T14:00:00+00:00"}]  # 日曜 23:00 JST＝先週分
    assert not s.sent_this_week(datetime(2026, 12, 28, 2, 0, tzinfo=timezone.utc))


def test_enrich_extract_uses_body_only_for_press_releases():
    from src.enrich import extract

    body = "〇〇社は1月10日から、会計ソフトにAIをつなげるサービスを月980円で始めます。" * 10
    html = f'<html><head><meta property="og:description" content="短い説明"></head><body><div class="rich-text">{body}</div></body></html>'
    assert extract(html, "prtimes.jp").startswith("〇〇社は1月10日から")
    assert extract(html, "toyokeizai.net") == "短い説明"   # ニュースサイトは説明文だけ
