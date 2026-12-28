"""題材かぶりの確認：投稿済みの動画と、全ブランチで制作済み・制作中の題材を一覧にする。
使い方: python3 shorts/common/topics.py   （リポジトリの中で実行。先に git fetch する）"""
import re, subprocess, sys
from pathlib import Path
def git(*a): return subprocess.run(["git", "-c", "core.quotePath=false", *a], capture_output=True, text=True).stdout
print("### 投稿済み（チャンネル）", flush=True)
if subprocess.run([sys.executable, str(Path(__file__).with_name("channel.py"))]).returncode: print("!! チャンネルを確認できませんでした。その旨をユーザーに伝えること")
if subprocess.run(["git", "fetch", "-q", "origin", "+refs/heads/*:refs/remotes/origin/*"]).returncode: print("!! 最新のブランチを取得できませんでした")
seen = {}
for b in git("for-each-ref", "--sort=-committerdate", "--format=%(refname:short)", "refs/remotes/origin").split():
    for f in git("ls-tree", "-r", "--name-only", b, "--", "shorts").splitlines():
        m = re.match(r"shorts/(.*?)/?([^/]+)$", f)
        d = m[1].split("/")[0]
        if d and d != "common": seen.setdefault(d, [b, []])
        if f.endswith(".txt") and "プロンプト" not in f:
            L = [l.strip() for l in git("show", f"{b}:{f}").splitlines() if l.strip()]
            for i, l in enumerate(L[:-1]):
                if re.fullmatch(r"[■【\[]?(タイトル|Title|TITLE)[^。]{0,12}", l): seen.setdefault("題:" + L[i + 1], [b, []])
print("\n### 制作済み・制作中（全ブランチのフォルダ名）")
print(" / ".join(sorted(k for k in seen if not k.startswith("題:"))))
print("\n### 投稿文に書かれたタイトル（未投稿を含む）")
for k in seen:
    if k.startswith("題:"): print("-", k[2:])
