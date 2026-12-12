# 6チャンネルの数字を YouTube Data API で毎日取って stats/ に保存する（Social Blade と vidIQ の代わり、2026-12-12）
#   クレジットを使わず、Social Blade に載らない小さいチャンネルも取れる。
#   出力：stats/daily/YYYY-MM-DD.json（その日の全チャンネル。subscribers・views・videoCount と、recent に直近150本までの動画）、stats/latest.json（同じ中身の最新版）、
#        stats/channels.csv（1日1チャンネル1行の履歴。Social Blade の日ごとの表の代わり）
#   鍵は、読み取りの権限がある宇宙チャンネルの鍵（uchu/token.enc）を先に使い、だめなら採掘場・図鑑の鍵を順に試す。
import os, sys, json, csv, re, datetime, urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, ROOT); sys.path.insert(0, os.path.join(ROOT, "uchu"))

CHANNELS = {
    "UCxQVyFcgIuFUOYaLHdiCRpg": "ポケモン雑学採掘場",
    "UCABOSQHDW7OjS8F_aavyiSw": "宇宙の衝撃ファイル",
    "UCjSHqJ7yPRyUIg4CkcGA-oQ": "図鑑で英単語クイズ",
    "UC1NvOBvf-G0JBpobnd9cCuw": "あなた損してます",
    "UCssyVt_PIUsK_xY2egLSzUA": "ゆっくり死体学",
    "UCx4CG65FZnspxH-1LNCs7qg": "戦史ファイル",
}
JST = datetime.timezone(datetime.timedelta(hours=9))


def env(k):
    return "".join((os.environ.get(k) or "").split())


def tokens():
    out = []
    try:
        import link as uchu_link
        t = uchu_link.load_token()
        if t: out.append(("宇宙", t))
    except Exception as e:
        print("宇宙の鍵を読めませんでした:", type(e).__name__)
    if env("YT2_REFRESH_TOKEN"): out.append(("採掘場", env("YT2_REFRESH_TOKEN")))
    try:
        import link_channel
        t = link_channel.load_token()
        if t: out.append(("採掘場(enc)", t))
    except Exception as e:
        print("採掘場の鍵を読めませんでした:", type(e).__name__)
    if env("YT_REFRESH_TOKEN"): out.append(("図鑑", env("YT_REFRESH_TOKEN")))
    return out


def api():
    from google.oauth2.credentials import Credentials
    from googleapiclient.discovery import build
    last = None
    for name, rt in tokens():
        cred = Credentials(None, refresh_token=rt, token_uri="https://oauth2.googleapis.com/token",
                           client_id=env("YT_CLIENT_ID"), client_secret=env("YT_CLIENT_SECRET"))
        yt = build("youtube", "v3", credentials=cred, cache_discovery=False)
        try:
            yt.channels().list(part="id", id=next(iter(CHANNELS))).execute()
            print("使った鍵:", name)
            return yt
        except Exception as e:
            last = e; print(f"{name}の鍵では読めませんでした:", str(e)[:200])
    sys.exit(f"読み取りできる鍵がありません: {last}")


def secs(iso):
    m = re.match(r"P(?:(\d+)D)?T?(?:(\d+)H)?(?:(\d+)M)?(?:(\d+)S)?", iso or "")
    if not m: return 0
    d, h, mi, s = (int(x or 0) for x in m.groups())
    return d * 86400 + h * 3600 + mi * 60 + s


def is_short(vid, sec):
    # /shorts/ID がそのまま開ければショート、/watch へ飛ばされれば横動画。調べられなければ3分以下をショートとみなす
    try:
        req = urllib.request.Request(f"https://www.youtube.com/shorts/{vid}", method="HEAD",
                                     headers={"User-Agent": "Mozilla/5.0"})
        class NoRedirect(urllib.request.HTTPRedirectHandler):
            def redirect_request(self, *a, **k): return None
        op = urllib.request.build_opener(NoRedirect)
        try:
            r = op.open(req, timeout=15); return r.status == 200
        except urllib.error.HTTPError as e:
            if e.code in (301, 302, 303, 307, 308): return False
    except Exception:
        pass
    return sec <= 180


def main():
    yt = api()
    now = datetime.datetime.now(JST)
    today = now.strftime("%Y-%m-%d")
    ch = yt.channels().list(part="snippet,statistics,contentDetails", id=",".join(CHANNELS), maxResults=50).execute()
    old_short = {}
    try:
        for c in json.load(open(os.path.join(HERE, "latest.json"), encoding="utf-8"))["channels"]:
            for v in c.get("recent", []): old_short[v["id"]] = v.get("type")
    except Exception:
        pass
    out = {"fetchedAt": now.isoformat(timespec="seconds"), "channels": []}
    for c in ch.get("items", []):
        st = c["statistics"]
        rec = {"channelId": c["id"], "name": CHANNELS.get(c["id"], c["snippet"]["title"]),
               "title": c["snippet"]["title"], "handle": c["snippet"].get("customUrl", ""),
               "subscribers": int(st.get("subscriberCount", 0)), "hiddenSubscribers": st.get("hiddenSubscriberCount", False),
               "views": int(st.get("viewCount", 0)), "videoCount": int(st.get("videoCount", 0))}
        # 直近の投稿（アップロード一覧の新しい順に最大50本）
        up = c["contentDetails"]["relatedPlaylists"]["uploads"]
        ids = []
        try:
            tok = None
            for _ in range(3):   # 新しい順に最大150本（採掘場は1日3本なので30日ぶんが入る）
                pl = yt.playlistItems().list(part="contentDetails", playlistId=up, maxResults=50, pageToken=tok).execute()
                ids += [i["contentDetails"]["videoId"] for i in pl.get("items", [])]
                tok = pl.get("nextPageToken")
                if not tok: break
        except Exception as e:
            print(rec["name"], "の動画一覧を取れませんでした:", str(e)[:200])
        vids = []
        items = []
        for k in range(0, len(ids), 50):
            items += yt.videos().list(part="snippet,statistics,contentDetails", id=",".join(ids[k:k + 50]), maxResults=50).execute().get("items", [])
        if items:
            for v in items:
                sec = secs(v["contentDetails"].get("duration"))
                t = old_short.get(v["id"]) or ("ショート" if is_short(v["id"], sec) else "横")
                pub = datetime.datetime.fromisoformat(v["snippet"]["publishedAt"].replace("Z", "+00:00")).astimezone(JST)
                vs_ = v.get("statistics", {})
                vids.append({"id": v["id"], "title": v["snippet"]["title"], "type": t, "seconds": sec,
                             "publishedAt": pub.isoformat(timespec="seconds"),
                             "views": int(vs_.get("viewCount", 0)), "likes": int(vs_.get("likeCount", 0)),
                             "comments": int(vs_.get("commentCount", 0))})
        vids.sort(key=lambda x: x["publishedAt"], reverse=True)
        rec["recent"] = vids
        out["channels"].append(rec)
        print(f'{rec["name"]}: 登録者 {rec["subscribers"]} / 再生 {rec["views"]} / 動画 {rec["videoCount"]}（直近 {len(vids)} 本）')
    os.makedirs(os.path.join(HERE, "daily"), exist_ok=True)
    for p in (os.path.join(HERE, "daily", today + ".json"), os.path.join(HERE, "latest.json")):
        json.dump(out, open(p, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    # 履歴の表（同じ日の行は置きかえる）
    hp = os.path.join(HERE, "channels.csv")
    rows = []
    if os.path.exists(hp):
        rows = [r for r in csv.DictReader(open(hp, encoding="utf-8")) if r["date"] != today]
    for c in out["channels"]:
        rows.append({"date": today, "time": now.strftime("%H:%M"), "channelId": c["channelId"], "name": c["name"],
                     "subscribers": c["subscribers"], "views": c["views"], "videos": c["videoCount"]})
    rows.sort(key=lambda r: (r["date"], r["name"]))
    with open(hp, "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=["date", "time", "channelId", "name", "subscribers", "views", "videos"])
        w.writeheader(); w.writerows(rows)


if __name__ == "__main__":
    main()
