# 📰 読まなくていい週刊「お金・トレンド」AI新聞（LINE Bot）

無料公開のRSSから1週間分のニュースを集め、AI（キー不要の無料AI、またはGemini。使えなければAIなしで作成）が「お金・投資・これから流行るビジネス」の目線で3〜5本に厳選。
スマホで1分で読める文章にして、毎週月曜の朝にLINEで届けます。

```
RSS収集 → 配信済み・重複を除外 → AIで採点・厳選 → AIで超噛み砕き文章化 → LINEに送信 → 配信履歴を保存
```

## 費用

| 項目 | 費用 |
|---|---|
| GitHub Actions（週1回・数分） | 無料枠内 |
| Gemini API（AI） | 無料枠内（週2回の呼び出し） |
| LINE公式アカウント（コミュニケーションプラン） | 無料（月200通まで） |

> ⚠️ LINEは「受け取る人数」で数えます。月曜が5回ある月は「人数×5通」になるため、無料枠（月200通）に必ず収まるのは **40人まで**。
> 一般公開するときは `DELIVERY_MODE=subscribers` にして、**先着40人だけに配信・41人目からは順番待ち＋運営者へメール通知** する仕組み（[gas/README.md](gas/README.md)）を使ってください。送信前に今月の残り通数も確認し、足りない分は送りません。

### 40人より多く届けたいとき：オープンチャット方式（0円・人数の上限なし）

LINEオープンチャットは参加人数が多くても無料です。ただしBotで自動投稿する公式の方法がないため、**最後の「貼る」だけを人がやり、それ以外は全部自動**にします。

```
月曜 7:30  記事を自動で作る → 自分のLINEに「貼る用の文章」が届く（LINEの通数は週1通だけ）
自分       吹き出しを長押し →「コピー」→ オープンチャットに貼る（30秒）
読者       オープンチャットの通知で読む
```

1. LINEアプリでオープンチャットを作る（参加者の発言を制限する設定があれば使うと読みやすい）
2. GitHub の **Variables** に `DELIVERY_MODE` = `openchat` を登録（Secrets は `LINE_CHANNEL_ACCESS_TOKEN` と `LINE_USER_ID` だけでOK）
3. （任意）**Variables** に `OPENCHAT_URL`（オープンチャットの参加URL）を登録すると、貼る文章の最後に「友だちにも教えてね」として付きます
4. 毎週月曜、自分のLINEに「📋 オープンチャット用の今週号」と貼る用の文章が届きます

- オープンチャットでは全員が同じ号を読むので、アンケートの興味による選び分けは使わず、標準の5本になります
- 貼る用の文章は毎回 `output/openchat.txt` にも保存されます（LINEに届かなかったときは Actions の Artifacts「preview」から取れます）
- 参加してもらうときは「通知をオンにしてね」と一言添えると、読まれやすくなります

## ディレクトリ構成

```
main.py                 実行の入口
config/sources.yaml     RSSソースの一覧（ここを編集してソースを増減）
src/collector.py        RSS取得（タイムアウト10秒・1つ落ちても続行・直近7日）
src/dedup.py            配信済みURLの管理（data/sent_urls.json）
src/personalize.py      読む人の興味（アンケート）に合わせて候補8本から5本を選ぶ
src/glossary.py         専門用語に（＝やさしい説明）を付ける
src/rule_based.py       AIが使えないときの予備（キーワードで選定・決まった型で文章化）
src/selector.py         AIによる採点・厳選（3〜5本、テーマ被りを除外）
src/writer.py           AIによる文章化（見出し／そもそも何？／どこにチャンス？／注目ポイント）
src/llm_client.py       AI呼び出し（GitHub Models / Gemini / OpenAI互換。JSONスキーマで出力固定・失敗時は別モデルに切替）
src/formatter/text.py   LINEテキストメッセージ（MVP）
src/formatter/flex.py   LINE Flex Message（カルーセル）
src/formatter/openchat.py  オープンチャットに貼る用の文章（自分に送ってコピー＆貼り付け）
src/line_sender.py      LINE送信（push / subscribers / broadcast / openchat。送信前に今月の残り通数を確認）
gas/Code.gs             友だち名簿・定員管理・通知（Google Apps Script。無料）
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

### 2. AIの準備（なくても動きます）

**何も登録しなくても動きます。** `LLM_PROVIDER=auto`（既定）では、次の順に自動で切り替えます。

1. `GEMINI_API_KEY` が登録されていれば Gemini
2. 無ければ、キー・登録不要の無料AI（[Pollinations](https://pollinations.ai/)）
3. それも使えなければ、**AIなし**（キーワードで記事を選び、決まった型の文章で作成）

文章の質を上げたいときだけ、Gemini のキー（[Google AI Studio](https://aistudio.google.com/apikey)）を Secrets の `GEMINI_API_KEY` に登録します。
※ GitHub Models（キー不要）は2026年7月にサービス終了したと報告されており、現在は応答しません。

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

# ⑤ オープンチャットに貼る用の文章を自分のLINEに送る
python main.py --mode openchat
```

`--dry-run` の結果は `output/preview.txt` と `output/messages.json` にも保存されます。
Flex Message（スワイプできるカード）で送りたいときは `--format flex` をつけます。

### 4. GitHub Actions で毎週自動配信する

1. このフォルダをGitHubのリポジトリにpush
2. リポジトリの **Settings → Secrets and variables → Actions** の **Secrets** に以下を登録
   - `LINE_CHANNEL_ACCESS_TOKEN`
   - `LINE_USER_ID`
   - （任意）`GEMINI_API_KEY`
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
