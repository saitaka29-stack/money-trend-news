# 3Dショート動画の作り方（引き継ぎメモ）

身近なお金・ビジネスの「なんで？」を、Blenderのかわいい3Dで見せる日本向けYouTubeショート。
**作る前に必ず企画を見せて、OKをもらってから制作する。**

## 作ったもの
| 番号 | 題材 | 学び |
|---|---|---|
| 01 | 回転寿司のマグロはなぜ儲からない | 粗利ミックス |
| 02 | ATMに入れたお札はどこへ行く | 信用は確認の仕組みで作れる |
| 03 | コンビニの飲み物はなぜ一番奥 | 動線 |
| 04 | 食べられないラーメンが9,800円（漫画風・日英2本。別ブランチ claude/friendly-bohr-aen95y の 04_sample） | 説明するより見せる |
| 04_invader | 敵が減ると速くなるゲーム（漫画＋昭和レトロ・日英） | 弱点は見方で武器になる |
| 05_walkman | 初代ウォークマンの穴はなぜ2つ（同上。日本版は声の生成待ち） | 自分で使うと足りない物が見える |
| 06_katori | 蚊取り線香はなぜぐるぐる（同上。日本版は声の生成待ち） | 行き詰まったら形を変える |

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

## 漫画風の作り方（04_invader・05_walkman・06_katori が見本。日本語版と英語版を同じ絵から作る）
- `04_invader/board.py` コマ割りと時刻 → `scene.py` 3D（`common/manga.py`、光源なしのセル塗り＋網点＋輪郭線、背景透明）→ `direct.py` 背景・描き文字・字幕・効果音（`common/page.py`）
- 作業フォルダは言語ごとに `W/ja` `W/en`。フォントは `W/fonts/` に DelaGothicOne と Bangers（google/fonts）を置く
- `python3 common/timeline.py W/ja .9 24` → `python3 04_invader/scene.py W/ja 0 0 1`（字幕の位置だけ計算。全コマ分なので `--only` を付けない）
- 本番：`python3 04_invader/scene.py W/ja 0 9999 2 80 --skip --only コマ名,コマ名`。コマごとに分けて3つ同時に動かす。英語版は `--en` を付ける
- 仕上げ：`python3 common/page.py 04_invader W/ja 出力.mp4`（英語版は `--en`）
- 英語の声は、日本語の指示文を付けると発音が崩れる。台本だけを `gemini-3.8-flash-lite-tts` に渡す
- 英語の声の予備：`python3 common/tts_cf.py NN/lines_en.json W/en apollo 1.08`（Cloudflare。Geminiの枠が切れたとき。日本語は不可）
- 人物・歩き・登場の動きは `common/people.py`。レトロ加工は `page.py` の `retro()`（色あせ）と `mono()`（白黒）。`direct.py` に `LAY`（重ね絵）`POST`（仕上げ加工）`BGM`（曲）を書くと差し替わる
- 声が効果音に埋もれるときは `direct.py` の `SFXG`（効果音、初期値 .62）を下げる。音だけの作り直しは `page.py … --sound`
- 音の型：0.4秒で衝撃音、オチの直前に音楽を一瞬止める、コマが出るたびに「バンッ」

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
