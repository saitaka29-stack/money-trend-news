# 📰 読まなくていい週刊「お金・トレンド」AI新聞（LINE Bot）

無料公開のRSSから1週間分のニュースを集め、AI（GitHub Models。APIキー不要・無料枠）が「お金・投資・これから流行るビジネス」の目線で3〜5本に厳選。
スマホで1分で読める文章にして、毎週月曜の朝にLINEで届けます。

```
RSS収集 → 配信済み・重複を除外 → AIで採点・厳選 → AIで超噛み砕き文章化 → LINEに送信 → 配信履歴を保存
```

## 費用

| 項目 | 費用 |
|---|---|
| GitHub Actions（週1回・数分） | 無料枠内 |
| GitHub Models（AI） | 無料枠内（週2回の呼び出し。APIキー不要） |
| LINE公式アカウント（コミュニケーションプラン） | 無料（月200通まで） |

> ⚠️ broadcast は「1通 × 友だちの人数」で数えます。無料プランでは友だち約50人で月200通を超えます。それ以上は有料プランが必要です。

## ディレクトリ構成

```
main.py                 実行の入口
config/sources.yaml     RSSソースの一覧（ここを編集してソースを増減）
src/collector.py        RSS取得（タイムアウト10秒・1つ落ちても続行・直近7日）
src/dedup.py            配信済みURLの管理（data/sent_urls.json）
src/selector.py         AIによる採点・厳選（3〜5本、テーマ被りを除外）
src/writer.py           AIによる文章化（見出し／そもそも何？／どこにチャンス？／注目ポイント）
src/llm_client.py       AI呼び出し（GitHub Models / Gemini / OpenAI互換。JSONスキーマで出力固定・失敗時は別モデルに切替）
src/formatter/text.py   LINEテキストメッセージ（MVP）
src/formatter/flex.py   LINE Flex Message（カルーセル）
src/line_sender.py      LINE送信（push / broadcast）
.github/workflows/weekly.yml  毎週月曜 7:30 JST に自動実行
```

## セットアップ

### 1. LINE公式アカウントとMessaging APIチャネルを作る

1. [LINE Developers](https://developers.line.biz/console/) にLINEアカウントでログイン
2. 「プロバイダー」を作成（名前は自由。例：お金トレンド新聞）
3. 「新規チャネル作成」→「Messaging API」を選択（画面の案内に沿うと、LINE公式アカウントも一緒に作られます）
4. **チャネルアクセストークン（長期）**：作ったチャネルの「Messaging API設定」タブ →「チャネルアクセストークン（長期）」で発行 → `LINE_CHANNEL_ACCESS_TOKEN`
5. **自分のユーザーID**：「チャネル基本設定」タブの一番下「あなたのユーザーID」（`U`で始まる33文字）→ `LINE_USER_ID`
6. 「Messaging API設定」タブのQRコードを自分のLINEで読み、友だち追加する
7. （おすすめ）[LINE Official Account Manager](https://manager.line.biz/) の「応答設定」で、自動応答メッセージをオフにする

### 2. AIの準備

**GitHub Actions で動かすなら準備は不要**です。GitHub Models を、Actions に自動で入る `GITHUB_TOKEN` で呼びます（無料枠：低ティアのモデルで1日150回程度。週2回なので十分）。

ローカルで動かすときだけ、GitHubの「Settings → Developer settings → Personal access tokens → Fine-grained tokens」でトークンを作り（Permissions の **Models: Read-only** を付ける）、`.env` の `GITHUB_TOKEN` に入れます。

別のAIを使う場合は `.env` / GitHub Variables の `LLM_PROVIDER` を変えます：
- `gemini` … `GEMINI_API_KEY` を Secrets に登録
- `openai` … `OPENAI_BASE_URL` と `OPENAI_API_KEY`（OpenAI互換なら Groq・OpenRouter なども可）

### 3. ローカルで動かす

```bash
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env   # 値を書き込む
```

```bash
# ① ネットなしで文面を確認（サンプル記事・AIは使う）
python main.py --dry-run --fixture tests/fixtures/sample_articles.json

# ② 実際のRSSで文面を確認（LINEには送らない）
python main.py --dry-run

# ③ 自分だけにLINE送信
python main.py --mode push

# ④ 友だち全員に送信
python main.py --mode broadcast
```

`--dry-run` の結果は `output/preview.txt` と `output/messages.json` にも保存されます。
Flex Message（スワイプできるカード）で送りたいときは `--format flex` をつけます。

### 4. GitHub Actions で毎週自動配信する

1. このフォルダをGitHubのリポジトリにpush
2. リポジトリの **Settings → Secrets and variables → Actions** の **Secrets** に以下を登録
   - `LINE_CHANNEL_ACCESS_TOKEN`
   - `LINE_USER_ID`
3. （任意）同じ画面の **Variables** に `DELIVERY_MODE`（`push` または `broadcast`）、`LLM_PROVIDER`、`LLM_MODEL` を登録
4. **Actions** タブ → `weekly-digest` → 「Run workflow」で、まず `dry_run` にチェックを入れて試す（文面は実行結果の Artifacts「preview」から見られます）
5. 以後は毎週月曜 7:30 JST に自動配信。配信したURLは `data/sent_urls.json` に自動でコミットされ、翌週以降は同じ記事を送りません

## カスタマイズ

- **ソースを増やす/減らす**：`config/sources.yaml` を編集（`enabled: false` で一時停止）。`category` は `new_business` / `money` / `opportunity` のいずれか
- **配信日時を変える**：`.github/workflows/weekly.yml` の `cron`（UTCで指定。日曜 20:00 JST なら `0 11 * * 0`）
- **本数**：`.env` の `MAX_TOPICS`（3〜5）
- **文体や選び方**：`src/selector.py` と `src/writer.py` のプロンプトを編集
- **別のLLMを使う**：`src/llm_client.py` の `generate_json()` を差し替え

## 取得ルール

- 無料公開のRSSのみを使い、記事の**タイトルとRSS内の要約だけ**を読みます。記事本文の取得やペイウォールの回避は行いません
- 各ソースへのアクセスは週1回・1リクエストのみ。タイムアウトは10秒です
- 各サイトの利用規約は運用前に確認し、問題があれば `enabled: false` にしてください

## テスト

```bash
pip install pytest && python -m pytest -q
```
