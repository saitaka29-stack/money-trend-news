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
src/line_sender.py      LINE送信（push / subscribers / broadcast。送信前に今月の残り通数を確認）
make_shorts.py          YouTubeショート動画を作る入口
src/shorts.py           ショート動画の画面・読み上げ・動画化
src/short_script.py     ショート動画の台本（AIで作成・場面ごとの字幕に分ける）
src/character.py        キャラクター（三毛猫）の画像選び・白背景の自動透過
src/mascot.py           予備のキャラクター（猫の画像が無いときに使う）
tools/gen_cat_pose.py   足りないポーズをGeminiの画像生成で作る
src/bgm.py              BGM（オリジナル曲の自動作成・assets/bgm/ の曲の選択）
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

## YouTubeショート動画を作る（集客用）

その週の5本を、**1本＝1つのショート動画（縦型・50秒前後・AIの読み上げつき）** にします。顔出し・声出しは不要です。

- 構成は毎回同じではありません（下の「YouTubeの規定への対応」）。どの型でも、つかみ → ニュース（「12月30日、〇〇によると」と**日付と出典つき**）→ 子猫の解説 → **ネコの考察** → **ここから学べること（考え方）** → **視聴者への問いかけ** → 締め が入ります。動画の最後にLINE案内の画面は入れません（LINEの案内は説明欄だけ。入れたいときは `.env` に `SHOW_LINE_END=1`）
- 字幕は1文ずつ大きく切り替わり、数字は黄色で強調。上部にタイトル帯、左下にキャラクターの三毛猫（場面ごとにポーズが変わる。画像は `assets/mascot/`、足りないポーズの作り方もそこに）
- 台本はAIが「最新ビジネスニュースのどこにチャンスがあるか」の目線で書き、`_台本.json` に保存（直してから作り直すこともできます）

```bash
python main.py --dry-run     # 今週の配信内容を作る（output/digest.json に保存）
python make_shorts.py        # → output/shorts/ に動画5本と「投稿リスト.txt」（タイトルと説明欄）ができる
```

- LINEの文面（テキスト）から作ることもできます：`python make_shorts.py --from-text output/preview.txt`
- 1本だけ作る：`--only 1`／読み上げなし：`--no-voice`／BGMなし：`--no-bgm`／台本だけ作る：`--script-only`
- **BGMは自動で入ります**。何もしなければオリジナル曲をその場で作ります（曲調は4パターン・動画ごとに切り替え・著作権の心配なし）。声がしている間はBGMが自動で小さくなります
- 好きな曲を使いたいときは `assets/bgm/` に mp3 などを置きます（YouTubeオーディオライブラリなど、YouTubeで使ってよい曲だけ）。音量は `.env` の `BGM_VOLUME`（既定 0.18）
- 読み上げは Gemini の音声合成（`GEMINI_API_KEY`）。声はキャラクターの子猫らしく、若々しい声（`Leda`）を少し高くしています。`.env` の `TTS_VOICE`（声の種類）と `VOICE_PITCH`（高さ。1.0＝そのまま）で変えられます。台本の語尾は「〜にゃ」
- 音声合成の無料枠は **1日10回**。動画1本につき1回しか使わないので、週5本なら余裕で収まります。作った音声は `output/shorts/.voice/` に保存し、作り直しでは使い回します（枠を使い切った日は音声なしで作られるので、翌日にもう一度実行してください）
- `.env` の `LINE_FRIEND_URL` に友だち追加URL（`https://lin.ee/...`）を入れると、説明欄にLINE案内が自動で入ります（入れていないときはLINE案内を書きません）
- 必要なもの：`ffmpeg` と日本語フォント（IPAゴシックなど）

- 動画の最初のコマは「つかみ」の画面なので、サムネイルが真っ黒になりません。ショートのサムネは動画の中から選べるので、画像は別に保存しません（保存したいときは `.env` に `SAVE_THUMB=1`）

### YouTubeの規定への対応（量産型・付加価値・AI開示）

YouTubeは「独自性のないコンテンツ（テンプレートの丸コピー量産）」を厳しく取り締まっています。新しく作る動画は次のようにしています。

1. **毎回同じ型にしない**
   - 台本の型は5つ（ここにチャンス3選／Q&A／いいところ・気をつけたいところ／これからどうなる？／結論から言うと）。背景の色と模様は6つ。
   - `data/shorts_history.json` に作った動画の記録を残し、**最近使っていない型・背景から順に**選びます。最近のつかみや締めの言い回しも、AIにくり返させません。
2. **自分の視点（付加価値）を必ず入れる**
   - どの動画にも「🐱 ネコの考察（子猫自身の意見と理由）」と「💬 あなたはどう思う？（視聴者への問いかけ）」が入ります。ないときは作り直します。
   - 記事の文をそのまま写した字幕（18文字以上一致）は、言い換えさせます。
   - `python make_shorts.py --script-only` で台本だけ作れます。`_台本.json` の opinion（考察）を**自分の言葉に直してから**もう一度 `python make_shorts.py` を実行すると、直した台本で動画になります。これがいちばん効果的です。
3. **AIの使用を書いておく**
   - 説明欄に「AI音声・AIによる台本作成を使っています」「ニュースの要約に、チャンネル独自の解説・考察を加えています」と自動で入ります。
   - `_投稿リスト.txt` の先頭に、毎回同じ設定（子ども向けではない・AI開示の選び方・1日1本）と、投稿前の確認が入ります。
   - YouTube Studioの「改変されたコンテンツ」は、実写と見分けがつかないAI映像・音声のときに「はい」にします。このチャンネルはイラストの猫と、人の声に聞こえない猫キャラの声なので、通常は対象外です。迷ったら「はい」で問題ありません（収益化に不利になりません）。

**投稿のしかた**：YouTubeアプリの「＋」→「ショート」→ 動画を選ぶ → `_投稿リスト.txt` のタイトルと説明欄を貼って公開。1日1本ずつ出すのがおすすめです。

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
