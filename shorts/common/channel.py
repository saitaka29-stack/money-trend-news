"""チャンネルの投稿済み動画を一覧にする（題材かぶりの確認用）。 使い方: python3 channel.py
www.googleapis.com/youtube/v3/ に認証なしで届く環境が必要"""
import json, re, urllib.parse, urllib.request
HANDLE = "@最新ニュースビジネス"
def get(p, **k): return json.load(urllib.request.urlopen(f"https://www.googleapis.com/youtube/v3/{p}?{urllib.parse.urlencode(k)}", timeout=30))
r = get("channels", part="snippet,statistics,contentDetails", forHandle=HANDLE).get("items")
if not r: raise SystemExit("チャンネルが見つかりません")
c = r[0]; s = c["statistics"]
print(f"{c['snippet']['title']} 登録者{s.get('subscriberCount')} 動画{s.get('videoCount')} 総再生{s.get('viewCount')}")
ids, tok = [], None
while True:
    d = get("playlistItems", part="contentDetails", playlistId=c["contentDetails"]["relatedPlaylists"]["uploads"], maxResults=50, **({"pageToken": tok} if tok else {}))
    ids += [i["contentDetails"]["videoId"] for i in d["items"]]; tok = d.get("nextPageToken")
    if not tok: break
for i in range(0, len(ids), 50):
    for v in get("videos", part="snippet,statistics,contentDetails", id=",".join(ids[i:i+50]))["items"]:
        print(v["snippet"]["publishedAt"][:10], v["contentDetails"]["duration"][2:], v["statistics"].get("viewCount", "-") + "回", v["snippet"]["title"], sep=" | ")
