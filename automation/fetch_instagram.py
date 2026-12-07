#!/usr/bin/env python3
"""Instagramのリールの数値とフォロワー数を取得してCSVに保存する（Instagram API with Instagram Login）。

必要な環境変数: IG_ACCESS_TOKEN（長期トークン。権限 instagram_business_basic, instagram_business_manage_insights）
出力:
  analytics/data/ig_media_YYYY-MM-DD.csv  … リールごとの累計値（その日に取得した値）
  analytics/data/ig_account.csv           … 日付ごとのフォロワー数（1日1行、同じ日は上書き）
使い方:
  python3 automation/fetch_instagram.py            # 取得
  python3 automation/fetch_instagram.py --refresh  # 長期トークンの期限を延長（60日）し、残り日数を表示
トークンの値は表示しない。
"""
import csv
import datetime
import json
import os
import sys
import urllib.error
import urllib.parse
import urllib.request

API = "https://graph.instagram.com"
VER = os.environ.get("IG_API_VERSION", "v25.0")
JST = datetime.timezone(datetime.timedelta(hours=9))
# views / ig_reels_avg_watch_time はMeta側で「開発中」扱い。取れない指標は空欄にする
REEL_METRICS = ["views", "reach", "likes", "comments", "shares", "saved", "total_interactions",
                "ig_reels_avg_watch_time", "ig_reels_video_view_total_time"]
DATA = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "analytics", "data")


def get(path, **params):
    params["access_token"] = os.environ["IG_ACCESS_TOKEN"]
    url = f"{API}/{path}?{urllib.parse.urlencode(params)}"
    try:
        with urllib.request.urlopen(url, timeout=30) as r:
            return json.load(r)
    except urllib.error.HTTPError as e:
        body = e.read().decode("utf-8", "replace")
        try:
            msg = json.loads(body)["error"]["message"]
        except Exception:
            msg = body[:300]
        raise RuntimeError(f"HTTP {e.code}: {msg}") from None


def insights(media_id):
    """まとめて取得し、失敗したら1指標ずつ取り直す（使えない指標があっても他は取る）。"""
    def parse(d):
        out = {}
        for m in d.get("data", []):
            vals = m.get("values") or [{}]
            out[m["name"]] = m.get("total_value", {}).get("value", vals[0].get("value"))
        return out
    try:
        return parse(get(f"{VER}/{media_id}/insights", metric=",".join(REEL_METRICS))), []
    except RuntimeError:
        res, errs = {}, []
        for m in REEL_METRICS:
            try:
                res.update(parse(get(f"{VER}/{media_id}/insights", metric=m)))
            except RuntimeError as e:
                errs.append(f"{m}: {e}")
        return res, errs


def fetch():
    today = datetime.datetime.now(JST).strftime("%Y-%m-%d")
    os.makedirs(DATA, exist_ok=True)
    me = get(f"{VER}/me", fields="user_id,username,followers_count,media_count")

    acc_path = os.path.join(DATA, "ig_account.csv")
    rows = []
    if os.path.exists(acc_path):
        rows = [r for r in csv.DictReader(open(acc_path, encoding="utf-8")) if r["date"] != today]
    rows.append({"date": today, "followers": me.get("followers_count", ""), "media_count": me.get("media_count", "")})
    with open(acc_path, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=["date", "followers", "media_count"])
        w.writeheader()
        w.writerows(sorted(rows, key=lambda r: r["date"]))

    media, page = [], get(f"{VER}/me/media", fields="id,media_type,media_product_type,permalink,timestamp,caption", limit=50)
    while True:
        media += page.get("data", [])
        nxt = page.get("paging", {}).get("next")
        if not nxt or len(media) >= 500:
            break
        with urllib.request.urlopen(nxt, timeout=30) as r:
            page = json.load(r)

    reels = [m for m in media if m.get("media_product_type") == "REELS"]
    out_rows, all_errs = [], []
    for m in reels:
        vals, errs = insights(m["id"])
        all_errs += [f"{m['id']} {e}" for e in errs]
        avg_ms = vals.get("ig_reels_avg_watch_time")
        out_rows.append({
            "fetched": today, "media_id": m["id"], "posted": m.get("timestamp", ""),
            "permalink": m.get("permalink", ""),
            "caption_head": (m.get("caption") or "").splitlines()[0][:40] if m.get("caption") else "",
            **{k: vals.get(k, "") for k in REEL_METRICS},
            "avg_watch_sec": round(avg_ms / 1000, 2) if isinstance(avg_ms, (int, float)) else "",
        })
    path = os.path.join(DATA, f"ig_media_{today}.csv")
    with open(path, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=["fetched", "media_id", "posted", "permalink", "caption_head",
                                          *REEL_METRICS, "avg_watch_sec"])
        w.writeheader()
        w.writerows(out_rows)
    print(f"@{me.get('username')} フォロワー {me.get('followers_count')} / リール {len(reels)}本 → {path}")
    for e in all_errs[:20]:
        print("取得できなかった指標:", e, file=sys.stderr)


def refresh():
    d = get("refresh_access_token", grant_type="ig_refresh_token")
    days = int(d.get("expires_in", 0)) // 86400
    same = d.get("access_token") == os.environ["IG_ACCESS_TOKEN"]
    print(f"トークンの期限を延長しました。残り約{days}日。")
    if not same:
        # 新しい文字列が返った場合は、GitHubのSecretを更新する必要がある（値は表示しない）
        print("::warning::新しいトークン文字列が発行されました。Secret IG_ACCESS_TOKEN の更新が必要です。")
        sys.exit(3)


if __name__ == "__main__":
    if not os.environ.get("IG_ACCESS_TOKEN"):
        raise SystemExit("IG_ACCESS_TOKEN が未設定です（GitHub の Secrets に登録してください）")
    refresh() if "--refresh" in sys.argv else fetch()
