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
from collections.abc import Callable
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


def fetch_subscribers() -> list[dict]:
    """Google Apps Script の名簿から、登録順の有効な人を取る。[{"id": userId, "interests": [...]}, ...]"""
    url, token = os.environ["SUBSCRIBERS_URL"], os.environ["SUBSCRIBERS_TOKEN"]
    r = requests.get(url, params={"token": token}, timeout=60)
    r.raise_for_status()
    data = r.json()
    if "error" in data:
        raise RuntimeError(f"名簿の取得に失敗: {data['error']}")
    out = []
    for x in data.get("active", []):
        if isinstance(x, str):  # 古い形式
            out.append({"id": x, "interests": []})
        elif isinstance(x, dict) and x.get("id"):
            out.append({"id": x["id"], "interests": [i for i in x.get("interests", []) if i]})
    return out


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


def publish_latest(build: "Builder", groups: list[tuple[str, ...]]) -> None:
    """今週号を Apps Script に保存する（「今週」と送った人への返信に使う。返信は無料）。
    実際に送った興味の組み合わせ＋標準＋テーマ1つずつの分を作っておき、途中から登録した人にも近いものを返せるようにする。"""
    url, token = os.environ.get("SUBSCRIBERS_URL"), os.environ.get("SUBSCRIBERS_TOKEN")
    if not (url and token):
        return
    from .diversity import THEMES

    keys = list(dict.fromkeys([(), *groups, *((t,) for t in THEMES)]))
    issues = {",".join(k): build(k) for k in keys}
    try:
        r = requests.post(url, json={"type": "latest", "token": token, "issues": issues}, timeout=60)
        log.info("今週号を保存しました（%d種類）: %s", len(issues), r.text[:100])
    except Exception as exc:  # 保存に失敗しても配信は済んでいるので止めない
        log.warning("今週号の保存に失敗: %s", exc)


def plan_recipients(subscribers: list[str], owner: str | None, max_n: int, remaining: int | None) -> tuple[list[str], list[str]]:
    """送る人と送らない人を決める。自分（owner）を先頭に、登録順で max_n 人・残り通数まで。"""
    ordered = list(dict.fromkeys(([owner] if owner else []) + subscribers))
    cap = max_n if remaining is None else min(max_n, remaining)
    return ordered[:cap], ordered[cap:]


Builder = Callable[[tuple[str, ...]], list[dict]]  # 興味 → 送るメッセージ


def send(build: Builder | list[dict], mode: str = "push") -> list[tuple[str, ...]]:
    """送る。build は「興味の組み合わせ → メッセージ」を作る関数（全員同じならメッセージのリストでも可）。
    戻り値：実際に送った「興味の組み合わせ」の一覧（配信履歴の記録に使う）。"""
    if not callable(build):
        fixed = build
        build = lambda _interests: fixed  # noqa: E731
    max_n = int(os.getenv("MAX_RECIPIENTS", DEFAULT_MAX_RECIPIENTS))
    remaining = remaining_quota()

    if mode == "push":
        if remaining is not None and remaining < 1:
            notify_owner("今月のLINE無料枠（200通）を使い切ったため、今週の配信を止めました。")
            return []
        _post("push", {"to": os.environ["LINE_USER_ID"], "messages": build(())})
        return [()]

    if mode == "broadcast":
        reach = follower_reach()
        if reach is None or reach > max_n or (remaining is not None and reach > remaining):
            notify_owner(
                f"broadcast を中止しました（届く人数={reach}, 定員={max_n}, 今月の残り={remaining}通）。"
                "無料枠を超えないよう、DELIVERY_MODE=subscribers を使ってください。"
            )
            return []
        _post("broadcast", {"messages": build(())})
        return [()]

    if mode == "subscribers":
        subs = fetch_subscribers()
        interests_of = {s["id"]: tuple(s["interests"]) for s in subs}
        to, skipped = plan_recipients([s["id"] for s in subs], os.environ.get("LINE_USER_ID"), max_n, remaining)
        if skipped:
            notify_owner(
                f"今週は {len(to)}人に配信し、{len(skipped)}人には送りませんでした"
                f"（定員 {max_n}人 / 今月の残り {remaining if remaining is not None else '無制限'}通）。"
            )
        # 興味が同じ人ごとにまとめて送る（中身は人によって違っても、1人1通なのは同じ）
        groups: dict[tuple[str, ...], list[str]] = {}
        for uid in to:
            groups.setdefault(interests_of.get(uid, ()), []).append(uid)
        for interests, ids in groups.items():
            messages = build(interests)
            for i in range(0, len(ids), 500):  # multicast は1回500人まで
                _post("multicast", {"to": ids[i : i + 500], "messages": messages})
        log.info("興味の組み合わせ %d通りで配信しました", len(groups))
        return list(groups)

    raise ValueError(f"不明な配信モード: {mode}（push / subscribers / broadcast）")


def _post(kind: str, body: dict) -> None:
    r = requests.post(f"{API}/message/{kind}", headers=_headers(retry_key=True), json=body, timeout=30)
    if r.status_code >= 400:
        raise RuntimeError(f"LINE送信に失敗 {r.status_code}: {r.text}")
    n = len(body.get("to", [])) if isinstance(body.get("to"), list) else 1
    log.info("LINE送信完了（%s, %s人）", kind, n if kind != "broadcast" else "友だち全員")
