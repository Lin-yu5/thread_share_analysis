import json
import os
import time
from pathlib import Path
from typing import List, Literal
from pydantic import BaseModel, Field
from google import genai
from google.genai import types

BASE_DIR = Path(__file__).resolve().parent.parent
PROCESSED_DIR = BASE_DIR / "data" / "processed"
INPUT_FILE = PROCESSED_DIR / "cleaned_posts.json"
OUTPUT_FILE = PROCESSED_DIR / "tagged_posts.json"

# 1. 從環境變數讀取 API Key（切勿將金鑰寫死在程式碼中）
API_KEY = os.environ.get("GEMINI_API_KEY")
if not API_KEY:
    raise RuntimeError(
        "請先設定環境變數 GEMINI_API_KEY（可參考 .env.example），再執行本腳本。"
    )

MODEL_NAME = os.environ.get("GEMINI_MODEL", "gemini-2.5-flash")
client = genai.Client(api_key=API_KEY)


# 2. 定義語意標註的結構化輸出格式（使用 Literal 約束避免模型輸出跨欄標籤）
class PostSemanticTag(BaseModel):
    index: int = Field(description="貼文編號")
    is_project_or_tool_promo: bool = Field(description="是否為推廣/介紹 AI 工具、Skills、Agent 或個人專案")
    framing: Literal[
        "痛點解決型", "技術實作炫技型", "免費開源資源型", "開發日誌故事型", "新聞資訊觀點型"
    ] = Field(description="切入視角（五選一）")
    hook_type: Literal[
        "反直覺與警告", "具體數據成果", "痛點提問", "平鋪直敘"
    ] = Field(description="開頭鉤子（四選一）")
    tech_level: Literal[
        "白話場景", "半技術實戰", "硬核底層"
    ] = Field(description="技術門檻（三選一）")
    cta_type: Literal[
        "引導留言領取", "提問引發討論", "直接附連結導流", "無明顯CTA"
    ] = Field(description="互動誘因（四選一）")
    key_tech_entities: List[str] = Field(description="提到的關鍵技術或工具名稱，最多3個，例如 Claude, MCP, n8n, AI Agent")


class BatchTagResponse(BaseModel):
    results: List[PostSemanticTag]


def main():
    # 3. 讀取資料與斷點續傳檢查
    with open(INPUT_FILE, "r", encoding="utf-8") as f:
        posts = json.load(f)

    if OUTPUT_FILE.exists():
        with open(OUTPUT_FILE, "r", encoding="utf-8") as f:
            tagged_posts = json.load(f)
        start_idx = len(tagged_posts)
        print(f"偵測到進度檔，從第 {start_idx} 篇繼續執行...")
    else:
        tagged_posts = []
        start_idx = 0

    BATCH_SIZE = 15

    for i in range(start_idx, len(posts), BATCH_SIZE):
        batch = posts[i : i + BATCH_SIZE]
        prompt_items = []
        for offset, p in enumerate(batch):
            snippet = (p.get("text") or "").replace("\n", " ")[:400]
            prompt_items.append(f"[{i + offset}] {snippet}")

        prompt = (
            "你是一位專精於社群運算與內容行銷的分析師。請針對以下 Threads AI 相關貼文，"
            "逐篇判斷它的語意特徵與推廣模式，嚴格依照指定分類回傳 JSON：\n\n"
            + "\n".join(prompt_items)
        )

        try:
            response = client.models.generate_content(
                model=MODEL_NAME,
                contents=prompt,
                config=types.GenerateContentConfig(
                    response_mime_type="application/json",
                    response_schema=BatchTagResponse,
                    temperature=0.1,
                ),
            )
            parsed = json.loads(response.text)
            tag_map = {item["index"]: item for item in parsed["results"]}

            for offset, p in enumerate(batch):
                idx = i + offset
                merged = dict(p)
                tag_data = tag_map.get(idx, {})
                tag_data.pop("index", None)
                merged.update(tag_data)
                tagged_posts.append(merged)

            # 每批立刻存檔，避免中斷白跑
            with open(OUTPUT_FILE, "w", encoding="utf-8") as f:
                json.dump(tagged_posts, f, ensure_ascii=False, indent=2)

            print(f"已完成：{len(tagged_posts)} / {len(posts)} 篇")
            time.sleep(2)  # 避免觸發免費額度每分鐘上限

        except Exception as e:
            print(f"第 {i} 批發生錯誤：{e}，已保留前面進度，請稍後重跑。")
            break

    print(f"🎉 語意標註執行結束！輸出檔案：{OUTPUT_FILE}")


if __name__ == "__main__":
    main()
