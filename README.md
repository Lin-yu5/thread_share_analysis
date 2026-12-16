# Threads AI 開發者推廣模式解碼器 (Threads AI Promoter)

本專案為社群運算課程實作，透過 Apify 蒐集 675 篇 Threads AI 相關貼文（涵蓋公開媒體帳號 `@aiposthub` 32 篇與社群/獨立開發者貼文 643 篇，其中 291 篇為專案/工具推廣文），結合 Python 行為指標計算與 Gemini API 結構化語意標註，歸納開源專案與 AI Skills 在 Threads 上的高觸及推廣模式。

## 專案結構

```text
.
├── index.html                           # 單頁互動式網頁應用（儀表板、44 篇案例庫、文案健檢與生成器）
├── README.md                            # 專案說明
├── requirements.txt                     # Python 相依套件
├── .env.example                         # 環境變數設定範例
├── .gitignore                           # 排除金鑰與原始爬蟲資料
├── scripts/
│   ├── step1_clean_and_metrics.py       # 資料清洗、去識別化與行為指標計算
│   └── step2_semantic_tagging.py        # Gemini API 批次結構化語意標註（支援斷點續傳）
└── data/
    ├── raw/                             # [不納入版控] 原始爬蟲資料（含第三方個人資訊，已加入 .gitignore）
    └── processed/                       # 已去識別化之分析資料集
        ├── cleaned_posts.json           # 清洗與指標計算結果（675 篇）
        └── tagged_posts.json            # 語意標註結果（675 篇）
```

## 隱私與資料去識別化說明

- 原始爬蟲檔案放置於 `data/raw/` 並由 `.gitignore` 排除，不上傳至公開 Repository。
- `data/processed/` 與 `index.html` 內的個人帳號均已以 SHA-256 不可逆雜湊去識別化（`user_<hash>`），移除個人貼文連結並遮蔽內文中的 Email；僅保留公開媒體研究對象 `@aiposthub`。
- API Key 僅透過環境變數 `GEMINI_API_KEY` 注入，不寫死於程式碼中。

## 本機重現分析流程

1. 安裝套件：
   ```bash
   pip install -r requirements.txt
   ```
2. （選用）若要重新執行資料清洗，請將原始爬蟲檔放至 `data/raw/aiposthub.json` 與 `data/raw/search_posts.json`，再執行：
   ```bash
   python scripts/step1_clean_and_metrics.py
   ```
3. （選用）若要重新執行 Gemini 語意標註，請先設定環境變數（參考 `.env.example`）：
   ```powershell
   $env:GEMINI_API_KEY="your_api_key"
   python scripts/step2_semantic_tagging.py
   ```

## 如何部署至 GitHub Pages

1. 在 GitHub 建立一個公開 Repository（例如 `threads-ai-promoter`）並推送本專案。
2. 進入 Repository 的 **Settings → Pages**。
3. 在 **Source / Branch** 選擇 `main`、資料夾選擇 `/ (root)` 並按 **Save**。
4. 等待約 1 分鐘即可開啟公開網頁：`https://<你的帳號>.github.io/threads-ai-promoter/`。
