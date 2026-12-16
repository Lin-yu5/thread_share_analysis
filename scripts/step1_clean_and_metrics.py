import hashlib
import json
import re
from pathlib import Path
import pandas as pd

BASE_DIR = Path(__file__).resolve().parent.parent
RAW_DIR = BASE_DIR / "data" / "raw"
PROCESSED_DIR = BASE_DIR / "data" / "processed"

EMAIL_RE = re.compile(r"[a-zA-Z0-9._%+\-]+@[a-zA-Z0-9.\-]+\.[a-zA-Z]{2,}")


def anonymize_username(username, keep_public=False):
    """將一般用戶帳號做不可逆雜湊去識別化，同時保留同作者關聯性"""
    if not username:
        return "anonymous"
    if keep_public:
        return username
    digest = hashlib.sha256(username.encode("utf-8")).hexdigest()[:8]
    return f"user_{digest}"


def sanitize_text(text):
    """遮蔽內文中的 Email 地址"""
    return EMAIL_RE.sub("[REDACTED_EMAIL]", text or "")


def process_aiposthub(posts):
    """取出公開媒體帳號 @aiposthub 的首篇主文（排除回覆串文）"""
    cleaned = []
    for p in posts:
        if not p.get("reply_to_username"):
            cleaned.append({
                "source_group": "media_kol",
                "username": anonymize_username(p.get("username"), keep_public=True),
                "followers": p.get("followers_count") or 1,
                "text": sanitize_text(p.get("text_content", "")),
                "views": p.get("view_count") or 0,
                "likes": p.get("like_count") or 0,
                "replies": p.get("reply_count") or 0,
                "reposts": p.get("repost_count") or 0,
                "shares": p.get("share_count") or 0,
                "media_type": p.get("media_type", "text"),
                "has_url_in_main": len(p.get("urls", [])) > 0,
                "language": p.get("language", "zh_TW"),
            })
    return cleaned


def process_search(posts):
    """處理關鍵字搜尋的獨立開發者與社群貼文（排除純回覆並去識別化）"""
    cleaned = []
    for p in posts:
        if p.get("is_reply"):
            continue
        cleaned.append({
            "source_group": "community_builder",
            "username": anonymize_username(p.get("username"), keep_public=False),
            "followers": max(p.get("followers_count") or 1, 1),
            "text": sanitize_text(p.get("text_content", "")),
            "views": p.get("view_count") or 0,
            "likes": p.get("like_count") or 0,
            "replies": p.get("reply_count") or 0,
            "reposts": p.get("repost_count") or 0,
            "shares": p.get("share_count") or 0,
            "media_type": p.get("media_type", "text"),
            "has_url_in_main": len(p.get("urls", [])) > 0,
            "language": p.get("language", "unknown"),
        })
    return cleaned


def main():
    # 1. 讀取兩份原始資料（需放置於 data/raw/，該目錄已列入 .gitignore）
    with open(RAW_DIR / "aiposthub.json", "r", encoding="utf-8") as f:
        aipost_raw = json.load(f)

    with open(RAW_DIR / "search_posts.json", "r", encoding="utf-8") as f:
        search_raw = json.load(f)

    # 2. 合併並計算行為指標
    all_posts = process_aiposthub(aipost_raw) + process_search(search_raw)
    df = pd.DataFrame(all_posts)

    # 過濾掉沒有瀏覽數的極新貼文
    df = df[df["views"] > 0].copy()

    # 計算核心社群行為指標
    df["viral_multiplier"] = (df["views"] / df["followers"]).round(2)  # 破圈倍數
    df["engagement_rate"] = ((df["likes"] + df["replies"] + df["reposts"] + df["shares"]) / df["views"] * 100).round(2)
    df["share_to_like_ratio"] = (df["shares"] / df["likes"].replace(0, 1)).round(2)  # 乾貨收藏/分享指標

    # 3. 輸出摘要統計與去識別化後的乾淨 JSON
    print(f"總計有效分析貼文數：{len(df)} 篇")
    print("\n=== 各媒體類型平均瀏覽數 ===")
    print(df.groupby("media_type")["views"].agg(["count", "mean", "median"]).round(1))

    print("\n=== 主文含外部連結 vs 不含連結的平均瀏覽數 ===")
    print(df.groupby("has_url_in_main")["views"].agg(["count", "mean", "median"]).round(1))

    PROCESSED_DIR.mkdir(parents=True, exist_ok=True)
    output_path = PROCESSED_DIR / "cleaned_posts.json"
    df.to_json(output_path, orient="records", force_ascii=False, indent=2)
    print(f"\n已成功輸出 {output_path}！")


if __name__ == "__main__":
    main()
