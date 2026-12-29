# 3Dショート動画の作り方（引き継ぎメモ）

身近なお金・ビジネスの「なんで？」を、Blenderのかわいい3Dで見せる日本向けYouTubeショート。
**作る前に必ず企画を見せて、OKをもらってから制作する。**

## 作ったもの
| 番号 | 題材 | 学び |
|---|---|---|
| 01 | 回転寿司のマグロはなぜ儲からない | 粗利ミックス |
| 02 | ATMに入れたお札はどこへ行く | 信用は確認の仕組みで作れる |
| 03 | コンビニの飲み物はなぜ一番奥 | 動線 |
| 04 | 飛行機が席より多く予約を受ける理由（漫画・日英） | イールドマネジメント |
| 05 | 忘れたカードの残高は誰のもの（漫画・日英） | ブレイケージ |
| 06 | 「残り1室」は本当か（漫画・日英） | 希少性 |

## 型
- 縦1080×1920、約30〜33秒、ナレーション7文、字幕・BGM・効果音つき
- 冒頭から大きな文字で謎を出す → 3Dで仕組み → ビジネスの学びを1つ → 最初の画に戻るループ
- **最後の文は必ず言い切る**（途中で切ると中途半端に聞こえる）。余韻は約0.8秒
- 物に目と口をつけてキャラにする。本物の紙幣や企業ロゴは再現しない
- 数字は出典を確認し、目安なら画面と説明文に「※」で書く。諸説あるものは「と言われています」

## 手順（02・03が見本。01は共通化する前の古い作り）
作業フォルダ W はリポジトリの外に作り、`W/f/` と `W/MPLUSRounded1c-Black.ttf` を用意する。

0. 準備：`pip install bpy pillow numpy`。フォントは `https://raw.githubusercontent.com/google/fonts/main/ofl/mplusrounded1c/MPLUSRounded1c-Black.ttf`
1. `NN_名前/lines.json` に7文を書く
2. 声：`python3 common/tts_all.py NN/lines.json W/all.wav gemini-3.8-flash-tts`（全文を1回で読む。同じ文を2回読むことがある）。
   ffmpeg の silencedetect で文の切れ目を探し、`atempo=1.12`・24kHz・モノラルで `W/t0.wav`〜`t6.wav` に切り分け、文字起こしで確認する
3. `python3 common/timeline.py W`
4. `NN/scene.py`（3D）と `NN/direct.py`（字幕・ラベル・効果音）を書く。部品は `common/kit.py`
5. 下見：`python3 scene.py W 0 999 28 216` → 全場面を並べて確認し、直す
6. 本番：`python3 scene.py W 0 999 8 648 --skip` のあと刻みを1に。1枚4〜5秒、1本30分前後。裏で動かす
7. 字幕の確認：`python3 common/overlay.py NN W x --still 0,2,4`（描き終えたコマの秒だけ指定）
8. 仕上げ：`python3 common/overlay.py NN W 出力.mp4` → 音量・文字起こし・つなぎ目を確認

## 漫画版・日英2本の作り方（04・05が見本）
映像は1回だけ描き、声・字幕・描き文字を日英で差し替える。フォントは `W/../fonts/` に MPLUSRounded1c-Black、ReggaeOne-Regular、Bangers-Regular（どれも google/fonts の ofl）。`pip install OpenEXR scipy` も必要。

1. `lines.json` と `lines_en.json` を書き、`tts_all.py` で `W/all_ja.wav` と `W/all_en.wav` を作る（英語は出力名を `_en.wav` で終える）
2. 文の切れ目を `W/cuts.json` に書き、`python3 common/bilingual.py W`（日英の尺をそろえて timeline.json まで作る）→ `python3 common/check_voice.py W/ja` で確認
3. `scene.py` の最後を `run(..., manga=True)` にして描く（EXR）→ `python3 common/manga.py W` で輪郭線と網点をつける
4. `python3 common/manga_overlay.py NN W ja 出力.mp4`（海外版は en）。`--still 秒,秒` で下見、`--audio` で音だけ
- 片方の声だけ先に作るとき：`cuts.json` に `"slots"`（1文ごとの秒数）を入れると、尺を固定できる（見本は `06_lastroom/cuts_en.json`）。もう片方の声は、あとから同じ尺に収める
- 使い回す人のキャラは `common/cast.py`
- ドキッとさせる型：冒頭は白黒＋心音 → 1秒前後で「ドン」と色がつく。オチの直前は `hush` でBGMを消す
- 3Dの中に文字を入れない（言葉は direct.py で `L("日本語", "English")`）
- セットを並べるときは、地面どうしが重ならないよう十分離す

## 注意
- 音声の無料枠はモデルごとに1日の回数制限がある。3.8は読み方の指示文まで読み上げるので、台本だけを渡す
- GPUなし。表面下散乱（SSS）は数倍重いので使わない。色は Standard 表示
- 字幕が顔や主役に重なっていないか、動きと声がずれていないかを必ず見る
- 動画ファイルはリポジトリに入れない。完成したらチャットで渡す

## 投稿文
- 見本は `投稿文.txt`。マークダウンなし、コピペできる普通の文章で渡す
- タイトルは「身近な謎＋【ビジネスの仕組み】など」。説明文に今日のビジネス用語、仕事での使い方、コメントを誘う質問
- ハッシュタグは5個（#ビジネス #お金の勉強 を軸に、題材のタグを足す）

## 戦略メモ
- ショートは「ビジネスに興味がある人を集める入口」。長い動画・LINE新聞・LP制作の仕事につなげる
- 「複利とは」のような概念の解説は伸びにくく、「身近なモノの裏側」が伸びていた（2026年12月に調査）
- ほぼ同じ動画の量産は避け、毎回しかけを変える
