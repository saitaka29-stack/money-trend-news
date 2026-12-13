"""LLM呼び出し（Structured Outputs / JSON固定）。

LLM_PROVIDER で切り替える:
  github  … GitHub Models（GitHub Actions の GITHUB_TOKEN だけで使える。APIキー不要・無料枠）※既定
  gemini  … Google Gemini API（GEMINI_API_KEY）
  openai  … OpenAI互換API全般（OPENAI_BASE_URL / OPENAI_API_KEY。Groq・OpenRouter なども可）
"""
from __future__ import annotations

import json
import logging
import os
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
    "gemini": {"model": "gemini-flash-latest", "fallbacks": "gemini-2.5-flash,gemini-flash-lite-latest"},
    "openai": {"model": "gpt-4.1-mini", "fallbacks": "", "base_url": "https://api.openai.com/v1"},
}


class TemporaryError(RuntimeError):
    pass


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


def generate_json(prompt: str, schema: type[T], system: str = "", retries: int = 2) -> T:
    """LLM_MODEL で失敗したら LLM_FALLBACK_MODELS（カンマ区切り）を順に試す。"""
    provider = os.environ.get("LLM_PROVIDER", "github").lower()
    if provider not in DEFAULTS:
        raise ValueError(f"LLM_PROVIDER が不正です: {provider}（github / gemini / openai）")
    d = DEFAULTS[provider]
    models = [os.environ.get("LLM_MODEL") or d["model"]] + [
        m.strip() for m in (os.environ.get("LLM_FALLBACK_MODELS") or d["fallbacks"]).split(",") if m.strip()
    ]
    last_err: Exception | None = None
    for model in dict.fromkeys(models):
        try:
            return _with_retry(provider, model, prompt, schema, system, retries)
        except Exception as exc:
            last_err = exc
            log.warning("モデル %s を諦めて次を試します: %s", model, str(exc)[:160])
    raise RuntimeError(f"LLMの呼び出しに失敗しました: {last_err}")


def _with_retry(provider: str, model: str, prompt: str, schema: type[T], system: str, retries: int) -> T:
    call = _call_gemini if provider == "gemini" else _call_openai_compatible
    last_err: Exception | None = None
    for attempt in range(retries + 1):
        try:
            text = call(provider, model, prompt, schema, system)
            result = schema.model_validate(json.loads(text))
            log.info("LLM応答OK（%s / %s）", provider, model)
            return result
        except (TemporaryError, ValidationError, json.JSONDecodeError, KeyError, IndexError) as exc:
            last_err = exc
            log.warning("LLM応答の取得/解析に失敗（%s, %d回目）: %s", model, attempt + 1, str(exc)[:160])
            if attempt < retries:
                time.sleep(10 * (attempt + 1))
    raise RuntimeError(str(last_err))


def _post(url: str, headers: dict, body: dict) -> dict:
    r = requests.post(url, headers={**headers, "Content-Type": "application/json"}, json=body, timeout=120)
    if r.status_code in (429, 500, 502, 503, 504):
        raise TemporaryError(f"一時的なエラー {r.status_code}: {r.text[:200]}")
    if r.status_code >= 400:  # 認証エラー・モデル名違いなど（リトライしても無駄なので次のモデルへ）
        raise RuntimeError(f"HTTP {r.status_code}: {r.text[:300]}")
    return r.json()


def _call_gemini(provider: str, model: str, prompt: str, schema: type[BaseModel], system: str) -> str:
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
    data = _post(GEMINI_API.format(model=model), {"x-goog-api-key": os.environ.get("GEMINI_API_KEY", "")}, body)
    return "".join(p.get("text", "") for p in data["candidates"][0]["content"]["parts"])


def _call_openai_compatible(provider: str, model: str, prompt: str, schema: type[BaseModel], system: str) -> str:
    if provider == "github":
        base = os.environ.get("OPENAI_BASE_URL") or DEFAULTS["github"]["base_url"]
        key = os.environ.get("GITHUB_TOKEN", "")
        if not key:
            raise RuntimeError("GITHUB_TOKEN がありません（GitHub Actions では自動で入ります）")
    else:
        base = os.environ.get("OPENAI_BASE_URL") or DEFAULTS["openai"]["base_url"]
        key = os.environ.get("OPENAI_API_KEY", "")
    messages = ([{"role": "system", "content": system}] if system else []) + [{"role": "user", "content": prompt}]
    body = {
        "model": model,
        "messages": messages,
        "temperature": 0.6,
        "response_format": {
            "type": "json_schema",
            "json_schema": {"name": schema.__name__.strip("_") or "result", "strict": True, "schema": _schema(schema, strict=True)},
        },
    }
    data = _post(f"{base.rstrip('/')}/chat/completions", {"Authorization": f"Bearer {key}"}, body)
    return data["choices"][0]["message"]["content"]
