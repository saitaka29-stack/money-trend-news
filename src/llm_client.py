"""LLM呼び出し（Structured Outputs / JSON固定）。

LLM_PROVIDER で切り替える:
  auto    … ※既定。キーがあるもの（gemini→openai）から順に試し、最後はキー不要の pollinations
  gemini  … Google Gemini API（GEMINI_API_KEY）
  pollinations … キー・登録不要の無料AI（text.pollinations.ai）
  github  … GitHub Models（※2026年7月にサービス終了の報告あり。現在は応答しない）
  openai  … OpenAI互換API全般（OPENAI_BASE_URL / OPENAI_API_KEY。Groq・OpenRouter なども可）
"""
from __future__ import annotations

import json
import logging
import os
import re
import time
from typing import TypeVar

import requests
from pydantic import BaseModel, ValidationError

log = logging.getLogger(__name__)
T = TypeVar("T", bound=BaseModel)

GEMINI_API = "https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent"

DEFAULTS = {
    "github": {
        "model": "openai/gpt-4.1-mini",
        "fallbacks": "openai/gpt-4o-mini,openai/gpt-4.1-nano",
        "base_url": "https://models.github.ai/inference",
    },
    "gemini": {"model": "gemini-flash-latest", "fallbacks": "gemini-3.5-flash-lite,gemini-flash-lite-latest"},
    "openai": {"model": "gpt-4.1-mini", "fallbacks": "", "base_url": "https://api.openai.com/v1"},
    # キー不要・登録不要の無料AI（混雑時は遅い/失敗することがある）
    "pollinations": {"model": "openai", "fallbacks": "openai-fast", "base_url": "https://text.pollinations.ai/openai"},
}

# auto のときに試す順番（キーが無いものは飛ばす）
AUTO_ORDER = ["gemini", "openai", "pollinations"]


class TemporaryError(RuntimeError):
    """しばらく待てば成功しそうなエラー。retry_after は待つ秒数（分かれば）。"""

    def __init__(self, msg: str, retry_after: float | None = None):
        super().__init__(msg)
        self.retry_after = retry_after


def _schema(model: type[BaseModel], strict: bool = False) -> dict:
    """pydanticのJSON Schemaを $ref 展開済みの素直な形にする。
    strict=True なら OpenAI系の strict モード向けに、全項目必須・追加項目禁止にする。"""
    schema = model.model_json_schema()
    defs = schema.pop("$defs", {})
    drop = {"title", "default"} | ({"minimum", "maximum"} if strict else set())

    def resolve(node):
        if isinstance(node, dict):
            if "$ref" in node:
                return resolve(defs[node["$ref"].split("/")[-1]])
            out = {k: resolve(v) for k, v in node.items() if k not in drop}
            if strict and out.get("type") == "object" and "properties" in out:
                out["required"] = list(out["properties"])
                out["additionalProperties"] = False
            return out
        if isinstance(node, list):
            return [resolve(n) for n in node]
        return node

    return resolve(schema)


_gemini_loaded = False


def _load_gemini_key_from_sheet() -> None:
    """GitHubに GEMINI_API_KEY が無いとき、Apps Script（gas/Code.gs の CONFIG）からキーを受け取る。"""
    global _gemini_loaded
    if _gemini_loaded or os.environ.get("GEMINI_API_KEY", "").strip():
        return
    _gemini_loaded = True
    url, token = os.environ.get("SUBSCRIBERS_URL"), os.environ.get("SUBSCRIBERS_TOKEN")
    if not (url and token):
        return
    try:
        r = requests.get(url, params={"token": token, "want": "gemini"}, timeout=60)
        key = str(r.json().get("gemini_api_key") or "").strip()
    except Exception as exc:
        log.info("Apps Script からGeminiのキーを受け取れませんでした: %s", str(exc)[:120])
        return
    if key:
        if os.environ.get("GITHUB_ACTIONS"):
            print(f"::add-mask::{key}", flush=True)  # ログにキーが出ないよう伏せ字にする
        os.environ["GEMINI_API_KEY"] = key
        log.info("Geminiのキーを Apps Script から受け取りました")


def _has_key(provider: str) -> bool:
    if provider == "gemini":
        return bool(os.environ.get("GEMINI_API_KEY", "").strip())
    if provider == "openai":
        return bool(os.environ.get("OPENAI_API_KEY", "").strip())
    return True  # pollinations / github はキー登録不要


def generate_json(prompt: str, schema: type[T], system: str = "", retries: int = 2) -> T:
    """LLM_PROVIDER=auto（既定）なら、キーがあるものから順に試し、最後はキー不要の無料AIを使う。"""
    provider = (os.environ.get("LLM_PROVIDER") or "auto").lower()
    if provider in ("auto", "gemini"):
        _load_gemini_key_from_sheet()
    if provider == "auto":
        last: Exception | None = None
        for p in AUTO_ORDER:
            if not _has_key(p):
                continue
            try:
                return _generate_with(p, prompt, schema, system, retries, use_env_model=False)
            except Exception as exc:
                last = exc
                log.warning("AI（%s）が使えなかったので次を試します: %s", p, str(exc)[:160])
        raise RuntimeError(f"使えるAIがありませんでした: {last}")
    if provider not in DEFAULTS:
        raise ValueError(f"LLM_PROVIDER が不正です: {provider}（auto / gemini / openai / pollinations / github）")
    if not _has_key(provider):
        raise RuntimeError(f"{provider} のAPIキーが設定されていません。")
    return _generate_with(provider, prompt, schema, system, retries, use_env_model=True)


def _generate_with(provider: str, prompt: str, schema: type[T], system: str, retries: int, use_env_model: bool) -> T:
    d = DEFAULTS[provider]
    env_model = os.environ.get("LLM_MODEL") if use_env_model else None
    env_fb = os.environ.get("LLM_FALLBACK_MODELS") if use_env_model else None
    models = [env_model or d["model"]] + [m.strip() for m in (env_fb or d["fallbacks"]).split(",") if m.strip()]
    if provider == "pollinations" and not env_model:
        # 無料AIはモデル名がよく変わるので、まず「指定なし（おまかせ）」、次に最新の一覧から選ぶ
        models = [""] + _pollinations_models() + models
    last_err: Exception | None = None
    # 混雑（503・タイムアウト）で全モデルに断られたときは、少し待ってもう一巡する（週1回なので時間は気にしない）
    rounds = 1 if provider == "pollinations" else 1 + int(os.getenv("LLM_BUSY_ROUNDS", "2"))
    for rnd in range(rounds):
        if rnd:
            wait = float(os.getenv("LLM_BUSY_WAIT", "90")) * rnd
            log.warning("AIが混み合っているので %d 秒待ってもう一度試します（%d/%d）", wait, rnd, rounds - 1)
            time.sleep(wait)
        invalid_streak = 0
        busy = True
        for model in dict.fromkeys(models):
            try:
                return _with_retry(provider, model, prompt, schema, system, retries)
            except Exception as exc:
                last_err = exc
                busy = busy and _is_busy(exc)
                log.warning("モデル %s を諦めて次を試します: %s", model or "（おまかせ）", str(exc)[:160])
                invalid_streak = invalid_streak + 1 if "Invalid model" in str(exc) else 0
                if provider == "pollinations" and invalid_streak >= 2:
                    # 続けて「モデル無効」＝サービス側の不具合。待っても直らないので打ち切る
                    log.warning("無料AI（Pollinations）側の不具合のため、今回は使いません")
                    break
        if not busy:  # キー違い・モデル名違いなどは待っても直らない
            break
    raise RuntimeError(f"LLMの呼び出しに失敗しました: {last_err}")


def _is_busy(exc: Exception) -> bool:
    """混雑・一時的な不調（待てば直りそう）かどうか"""
    text = str(exc)
    return isinstance(exc, (TemporaryError, requests.Timeout, requests.ConnectionError)) or any(
        k in text for k in ("503", "429", "500", "timed out", "UNAVAILABLE", "overloaded")
    )


def _pollinations_models(limit: int = 4) -> list[str]:
    """Pollinations の最新のモデル一覧から、登録なしで使える文章用モデルを取る。取れなければ空。"""
    try:
        r = requests.get("https://text.pollinations.ai/models", timeout=20)
        r.raise_for_status()
        data = r.json()
    except Exception as exc:
        log.info("Pollinations のモデル一覧を取得できませんでした: %s", str(exc)[:120])
        return []
    items = data.get("models", data) if isinstance(data, dict) else data
    names: list[str] = []
    for m in items if isinstance(items, list) else []:
        if isinstance(m, str):
            names.append(m)
            continue
        if not isinstance(m, dict) or not m.get("name"):
            continue
        tier = str(m.get("tier", "anonymous")).lower()  # noqa: 有料/登録必須のモデルは除く
        out = m.get("output_modalities") or ["text"]
        if tier in ("anonymous", "free", "") and "text" in out and not m.get("audio"):
            names.append(str(m["name"]))
    log.info("Pollinations の使えそうなモデル: %s", names[:limit])
    return names[:limit]


def _with_retry(provider: str, model: str, prompt: str, schema: type[T], system: str, retries: int) -> T:
    call = _call_gemini if provider == "gemini" else _call_openai_compatible
    last_err: Exception | None = None
    for attempt in range(retries + 1):
        text = ""
        # 最後の1回は「JSONモード＋プロンプトでスキーマ指定」の簡単な方式で試す（json_schema非対応の環境向け）
        simple = attempt == retries and attempt > 0
        try:
            text = call(provider, model, prompt, schema, system, simple=simple)
            result = schema.model_validate(_extract_json(text))
            log.info("LLM応答OK（%s / %s%s）", provider, model, "・簡易JSONモード" if simple else "")
            return result
        except (TemporaryError, ValidationError, json.JSONDecodeError, KeyError, IndexError, TypeError) as exc:
            last_err = exc
            log.warning("LLM応答の取得/解析に失敗（%s, %d回目）: %s", model, attempt + 1, str(exc)[:160])
            if text is not None and not isinstance(exc, TemporaryError):
                log.warning("  └ 応答の先頭: %r", str(text)[:300])
            if attempt < retries:
                wait = getattr(exc, "retry_after", None) or 10 * (attempt + 1)
                log.info("  └ %d秒待ってやり直します", int(wait))
                time.sleep(min(wait, 120))
    raise RuntimeError(str(last_err))


def _extract_json(text: str | None):
    """```json ... ``` で囲まれていたり前後に文章があっても、JSON部分を取り出して読む。"""
    if not text or not str(text).strip():
        raise json.JSONDecodeError("応答が空です", "", 0)
    text = str(text).strip()
    try:
        return json.loads(text)
    except json.JSONDecodeError:
        start, end = text.find("{"), text.rfind("}")
        if start == -1 or end <= start:
            raise
        return json.loads(text[start : end + 1])


def _post(url: str, headers: dict, body: dict) -> dict:
    r = requests.post(url, headers={**headers, "Content-Type": "application/json"}, json=body, timeout=120)
    if r.status_code in (429, 500, 502, 503, 504) or (r.status_code == 402 and "FREE_LIMIT" in r.text):
        # 無料枠の回数制限（例：Retry after 39s）なら、その秒数だけ待てばよい
        m = re.search(r"[Rr]etry after (\d+)", r.text)
        wait = float(m.group(1)) + 3 if m else (float(r.headers.get("Retry-After", 0) or 0) or None)
        raise TemporaryError(f"一時的なエラー {r.status_code}: {r.text[:200]}", wait)
    if r.status_code >= 400:  # 認証エラー・モデル名違いなど（リトライしても無駄なので次のモデルへ）
        raise RuntimeError(f"HTTP {r.status_code}: {r.text[:300]}")
    try:
        return r.json()
    except ValueError:
        # 本文がJSONでない：原因調査のため中身を残す（リトライしても同じなので次のモデルへ）
        raise RuntimeError(
            f"応答がJSONではありません（HTTP {r.status_code}, Content-Type={r.headers.get('Content-Type')}, "
            f"URL={r.url}, 本文の先頭={r.text[:300]!r}）"
        )


def _call_gemini(provider: str, model: str, prompt: str, schema: type[BaseModel], system: str, simple: bool = False) -> str:
    body = {
        "contents": [{"role": "user", "parts": [{"text": prompt}]}],
        "generationConfig": {
            "responseMimeType": "application/json",
            "responseJsonSchema": _schema(schema),
            "temperature": 0.6,
        },
    }
    if system:
        body["systemInstruction"] = {"parts": [{"text": system}]}
    key = os.environ.get("GEMINI_API_KEY", "").strip()
    url = GEMINI_API.format(model=model)
    # キーの渡し方を順に試す（従来の AIza… 形式も、新しい AQ.… 形式も通るように）
    ways = [({"x-goog-api-key": key}, url), ({}, f"{url}?key={key}"), ({"Authorization": f"Bearer {key}"}, url)]
    last: Exception | None = None
    for headers, target in ways:
        try:
            data = _post(target, headers, body)
            return "".join(p.get("text", "") for p in data["candidates"][0]["content"]["parts"])
        except TemporaryError:
            raise
        except RuntimeError as exc:
            # 認証で弾かれたときだけ、次の渡し方を試す
            if not re.search(r"HTTP (400|401|403).*(API key|API_KEY|credential|UNAUTHENTICATED|PERMISSION_DENIED)", str(exc), re.S):
                raise
            last = RuntimeError(str(exc).replace(key, "***") if key else str(exc))
            log.warning("Geminiのキーの渡し方を変えて再試行します: %s", str(last)[:160])
    raise last or RuntimeError("Gemini呼び出しに失敗")


def _call_openai_compatible(
    provider: str, model: str, prompt: str, schema: type[BaseModel], system: str, simple: bool = False
) -> str:
    if provider == "pollinations":
        base, key, simple = DEFAULTS["pollinations"]["base_url"], "", True  # json_schema非対応のためJSONモード
    elif provider == "github":
        base = os.environ.get("OPENAI_BASE_URL") or DEFAULTS["github"]["base_url"]
        key = os.environ.get("GITHUB_TOKEN", "")
        if not key:
            raise RuntimeError("GITHUB_TOKEN がありません（GitHub Actions では自動で入ります）")
    else:
        base = os.environ.get("OPENAI_BASE_URL") or DEFAULTS["openai"]["base_url"]
        key = os.environ.get("OPENAI_API_KEY", "")
    if simple:
        prompt += (
            "\n\n出力は次のJSON Schemaに従うJSONオブジェクトのみ。説明文やコードブロックは付けないこと。\n"
            + json.dumps(_schema(schema, strict=True), ensure_ascii=False)
        )
        response_format = {"type": "json_object"}
    else:
        response_format = {
            "type": "json_schema",
            "json_schema": {"name": schema.__name__.strip("_") or "result", "strict": True, "schema": _schema(schema, strict=True)},
        }
    messages = ([{"role": "system", "content": system}] if system else []) + [{"role": "user", "content": prompt}]
    body = {"messages": messages, "response_format": response_format}
    if model:  # 空なら指定しない（サービス側のおまかせ）
        body["model"] = model
    if provider != "pollinations":
        body["temperature"] = 0.6
    headers = {"Accept": "application/json"}
    if key:
        headers["Authorization"] = f"Bearer {key}"
    if provider == "github":
        headers.update({"Accept": "application/vnd.github+json", "X-GitHub-Api-Version": "2022-11-28"})
    url = base if provider == "pollinations" else f"{base.rstrip('/')}/chat/completions"
    data = _post(url, headers, body)
    choice = data["choices"][0]
    content = choice.get("message", {}).get("content")
    if not content:
        log.warning("  └ 応答が空（finish_reason=%s, refusal=%s）", choice.get("finish_reason"), choice.get("message", {}).get("refusal"))
    return content or ""
