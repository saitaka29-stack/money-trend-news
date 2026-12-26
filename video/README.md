# 縦型ショート（1080×1920 / 60fps / ループ対応）

| フォルダ | 内容 | 長さ | 作り方 |
|---|---|---|---|
| `coin-tower/` | お年玉、100万円か毎日2倍の1円か | 25.6秒 | `bash coin-tower/build.sh` |
| `ticket-hunt/` | 宝くじ1等から目を離すな（2000万枚） | 23.2秒 | `bash build.sh ticket-hunt` |
| `trillion-pig/` | 1秒に1円、1兆円まで何年？ | 27秒 | `bash build.sh trillion-pig` |

確認用の静止画一覧：`bash shots.sh trillion-pig 0 6.6 20.5` → `trillion-pig/frames/sheet.jpg`
テンポは各 `timeline.json`、言葉と絵は `scene.js`、音は `audio.py`。

## 数字の根拠
- 宝くじ：2026年末ジャンボ 1等7億円、1ユニット2,000万枚に1本。3,200列×6,250行＝2,000万枚を配置。毎年10枚なら平均 2,000万÷10＝200万年に1回
- 1秒1円：1年＝約3,156万秒。1兆円＝約3万1,700年。国の予算は2026年度当初 122兆3,092億円＝約388万年
