# 3Dショート動画の作り方（引き継ぎメモ）

身近なお金・ビジネスの「なんで？」を、Blenderのかわいい3Dで見せる日本向けYouTubeショート。
**作る前に必ず企画を見せて、OKをもらってから制作する。**

## 作ったもの
| 番号 | 題材 | 学び |
|---|---|---|
| 01 | 回転寿司のマグロはなぜ儲からない | 粗利ミックス |
| 02 | ATMに入れたお札はどこへ行く | 信用は確認の仕組みで作れる |
| 03 | コンビニの飲み物はなぜ一番奥 | 動線 |
| 04 | ゲーム機の値上げとAI（漫画・日英） | 需要と供給 |
| 05 | カカオは半値、チョコは高いまま（漫画・日英） | 仕入れの時間差 |
| 06 | 銀行はなぜ利息をくれる（漫画・日英） | 利ざや |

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

## 漫画版の手順（04〜06。白黒＋差し色1色。3Dより速く、1本数分で描ける）
作業フォルダ W の下に `NN_名前/ja` と `NN_名前/en` を作る。フォント4つ（MPLUSRounded1c-Black、DelaGothicOne、ReggaeOne、Bangers）も google/fonts から W に入れる。

1. `NN_名前/ja.json` と `en.json` に7文ずつ書く
2. 声：Geminiの回数が残っていれば上の手順2。なければ `common/tts_local.py`（回数制限なし。日本語=VOICEVOX、英語=Kokoro）
   - 仮想環境に `kokoro-onnx soundfile` と voicevox_core 0.16.0（GitHub）を入れる
   - `W/vv/` に voicevox_vvm の `0.vvm`、voicevox_onnxruntime 1.17.3、open_jtalk の辞書。`W/ko/` に kokoro-onnx の `k.onnx` と `v.bin`
   - 説明文に「VOICEVOX:春日部つむぎ」のクレジットを必ず入れる
3. `python3 common/timeline.py W/NN/ja`
4. `NN_名前/manga.js` に7場面を書く（日英共通。`L('日本語','English')` で切り替え）。部品は `common/manga/props.js`、線・トーン・吹き出しは `engine.js`
5. 下見：`node common/manga/render.js $PWD/NN W/NN/ja ja W --still 0,2,4 出力の頭`
6. 本番：`--still` なしで同じ命令 → `python3 common/manga/mix.py W/NN/ja 出力.mp4 0`（最後の数字はBGM 0〜2）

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
