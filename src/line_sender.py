"""F4: LINE Messaging API で送信。

配信モード:
  push        … 自分（LINE_USER_ID）だけに送る
  subscribers … 友だち登録の先着 MAX_RECIPIENTS 人（既定40人）だけに送る ← 一般公開はこれ
                 （名簿は Google Apps Script の Webhook が作る。gas/Code.gs 参照）
  broadcast   … 友だち全員に送る（人数を制限できないので非推奨）

どのモードでも、送る前に「今月あと何通送れるか」をLINEに問い合わせ、
足りない分は送らない（＝無料枠を絶対に超えない）。
LINEで数えるのは「受け取る人数」なので、1回の配信＝1人1通。
"""
from __future__ import annotations

import logging
import os
import uuid
from datetime import datetime, timedelta, timezone

import requests

log = logging.getLogger(__name__)
API = "https://api.line.me/v2/bot"
JST = timezone(timedelta(hours=9))
DEFAULT_MAX_RECIPIENTS = 40  # 月200通 ÷ 月曜が5回ある月 = 40人


def to_messages(texts: list[str]) -> list[dict]:
    return [{"type": "text", "text": t} for t in texts][:5]  # 1リクエスト最大5吹き出し（何個でも1人1通）


def _headers(retry_key: bool = False) -> dict:
    h = {"Authorization": f"Bearer {os.environ['LINE_CHANNEL_ACCESS_TOKEN']}", "Content-Type": "application/json"}
    if retry_key:
        h["X-Line-Retry-Key"] = str(uuid.uuid4())  # 再送時の二重配信防止
    return h


def remaining_quota() -> int | None:
    """今月あと何人に送れるか。上限なし（有料プラン等）なら None。"""
    q = requests.get(f"{API}/message/quota", headers=_headers(), timeout=30)
    q.raise_for_status()
    if q.json().get("type") != "limited":
        return None
    limit = int(q.json()["value"])
    c = requests.get(f"{API}/message/quota/consumption", headers=_headers(), timeout=30)
    c.raise_for_status()
    used = int(c.json().get("totalUsage", 0))
    log.info("LINEの今月の送信数: %d / %d通（残り %d通）", used, limit, limit - used)
    return max(limit - used, 0)


def follower_reach() -> int | None:
    """broadcast で届く人数（昨日時点）。取れなければ None。"""
    day = (datetime.now(JST) - timedelta(days=1)).strftime("%Y%m%d")
    r = requests.get(f"{API}/insight/followers", params={"date": day}, headers=_headers(), timeout=30)
    if r.status_code != 200 or r.json().get("status") != "ready":
        return None
    return int(r.json().get("targetedReaches") or 0)


def fetch_subscribers() -> list[str]:
    """Google Apps Script の名簿から、登録順の有効な userId 一覧を取る。"""
    url, token = os.environ["SUBSCRIBERS_URL"], os.environ["SUBSCRIBERS_TOKEN"]
    r = requests.get(url, params={"token": token}, timeout=60)
    r.raise_for_status()
    data = r.json()
    if "error" in data:
        raise RuntimeError(f"名簿の取得に失敗: {data['error']}")
    return list(data.get("active", []))


def notify_owner(message: str) -> None:
    """運営者への通知（Apps Script 経由でメール。LINEの通数を使わない）。設定が無ければログだけ。"""
    log.warning("【運営者への通知】%s", message)
    url, token = os.environ.get("SUBSCRIBERS_URL"), os.environ.get("SUBSCRIBERS_TOKEN")
    if not (url and token):
        return
    try:
        requests.post(url, json={"type": "notify", "token": token, "message": message}, timeout=60)
    except Exception as exc:  # 通知の失敗で配信は止めない
        log.warning("通知の送信に失敗: %s", exc)


def plan_recipients(subscribers: list[str], owner: str | None, max_n: int, remaining: int | None) -> tuple[list[str], list[str]]:
    """送る人と送らない人を決める。自分（owner）を先頭に、登録順で max_n 人・残り通数まで。"""
    ordered = list(dict.fromkeys(([owner] if owner else []) + subscribers))
    cap = max_n if remaining is None else min(max_n, remaining)
    return ordered[:cap], ordered[cap:]


def send(messages: list[dict], mode: str = "push") -> None:
    max_n = int(os.getenv("MAX_RECIPIENTS", DEFAULT_MAX_RECIPIENTS))
    remaining = remaining_quota()

    if mode == "push":
        if remaining is not None and remaining < 1:
            notify_owner("今月のLINE無料枠（200通）を使い切ったため、今週の配信を止めました。")
            return
        _post("push", {"to": os.environ["LINE_USER_ID"], "messages": messages})
        return

    if mode == "broadcast":
        reach = follower_reach()
        if reach is None or reach > max_n or (remaining is not None and reach > remaining):
            notify_owner(
                f"broadcast を中止しました（届く人数={reach}, 定員={max_n}, 今月の残り={remaining}通）。"
                "無料枠を超えないよう、DELIVERY_MODE=subscribers を使ってください。"
            )
            return
        _post("broadcast", {"messages": messages})
        return

    if mode == "subscribers":
        to, skipped = plan_recipients(fetch_subscribers(), os.environ.get("LINE_USER_ID"), max_n, remaining)
        if skipped:
            notify_owner(
                f"今週は {len(to)}人に配信し、{len(skipped)}人には送りませんでした"
                f"（定員 {max_n}人 / 今月の残り {remaining if remaining is not None else '無制限'}通）。"
            )
        for i in range(0, len(to), 500):  # multicast は1回500人まで
            _post("multicast", {"to": to[i : i + 500], "messages": messages})
        return

    raise ValueError(f"不明な配信モード: {mode}（push / subscribers / broadcast）")


def _post(kind: str, body: dict) -> None:
    r = requests.post(f"{API}/message/{kind}", headers=_headers(retry_key=True), json=body, timeout=30)
    if r.status_code >= 400:
        raise RuntimeError(f"LINE送信に失敗 {r.status_code}: {r.text}")
    n = len(body.get("to", [])) if isinstance(body.get("to"), list) else 1
    log.info("LINE送信完了（%s, %s人）", kind, n if kind != "broadcast" else "友だち全員")
