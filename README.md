# Threads AI 開發者推廣模式解碼器 (Threads AI Promoter)

> 社群運算課程實作：以 675 篇 Threads AI 相關貼文進行「行為指標 × LLM 語意標註」交叉分析，歸納開源專案與 AI Skills 在 Threads 上的高觸及推廣規律，並打造互動式視覺化與文案健檢工具。

🔗 **線上展示（GitHub Pages）**：[(https://lin-yu5.github.io/thread_share_analysis/)](https://lin-yu5.github.io/thread_share_analysis/)*(上架後替換為實際網址)*

---

## 研究方法與資料管線

本研究採用兩階段混合方法（行為指標 × 語意分類），資料來源涵蓋公開科技媒體帳號 `@aiposthub`（$n = 32$ 篇主文）與關鍵字搜尋取得之社群／獨立開發者貼文（$n = 643$ 篇），過濾無瀏覽紀錄與純回覆後共計 **675 篇**有效樣本，其中經語意辨識屬於專案或工具推廣文者共 **291 篇**。

### 1. 行為指標定義（`scripts/step1_clean_and_metrics.py`）

| 指標 | 定義公式 | 分析意義 |
| :--- | :--- | :--- |
| **破圈倍數 (`viral_multiplier`)** | `views / max(followers, 1)` | 衡量貼文突破原有粉絲圈層、獲得演算法推薦的能力 |
| **互動率 (`engagement_rate`)** | `(likes + replies + reposts + shares) / views × 100%` | 衡量曝光後的整體互動轉換效率 |
| **分享讚比 (`share_to_like_ratio`)** | `shares / max(likes, 1)` | 衡量貼文的實用性與收藏／轉傳價值 |

### 2. LLM 結構化語意標註（`scripts/step2_semantic_tagging.py`）

使用 Google Gemini API 搭配 Pydantic `Literal` Schema 強制結構化輸出，對每篇貼文進行五個維度之語意編碼（支援批次處理與斷點續傳）：

| 標註維度 | 分類類別 |
| :--- | :--- |
| **是否為推廣文** | `true` / `false`（共識別出 291 篇專案／工具推廣文） |
| **切入視角 (`framing`)** | 免費開源資源型、開發日誌故事型、技術實作炫技型、痛點解決型、新聞資訊觀點型 |
| **開頭鉤子 (`hook_type`)** | 具體數據成果、痛點提問、反直覺與警告、平鋪直敘 |
| **技術門檻 (`tech_level`)** | 白話場景、半技術實戰、硬核底層 |
| **互動誘因 (`cta_type`)** | 無明顯 CTA、引導留言領取、提問引發討論、直接附連結導流 |

---

## 核心實證發現

針對 **291 篇專案／工具推廣文** 進行分組統計（考量社群流量呈高度右偏分佈，觸及與破圈倍數皆採用**中位數**作為主要比較基準）：

| 分析維度 | 最佳表現組別 | 實證表現 | 對照基準 |
| :--- | :--- | :--- | :--- |
| **外部連結位置** | 主文不含連結（$n = 186$） | 中位數瀏覽 **263** | 主文含連結中位數 **71**（差距 **3.7×**；單圖組落差更達 **9.5×**） |
| **媒體格式** | 多圖輪播 Carousel（$n = 27$） | 中位數瀏覽 **340**、破圈 **5.90×**（無連結組達 **708**） | 純文字 **212**、單圖 **123**、影片 **97.5** |
| **切入視角** | 免費開源資源型（$n = 105$） | 中位數瀏覽 **237**、平均分享讚比 **0.37** | 新聞資訊觀點型中位數 **31.5** |
| **開頭鉤子** | 具體數據成果（$n = 75$） | 中位數瀏覽 **272** | 平鋪直敘中位數 **90**（差距 **3.0×**） |
| **技術門檻** | 半技術實戰（$n = 148$） | 中位數瀏覽 **213**、破圈 **2.27×** | 白話場景 **91**、硬核底層 **90** |
| **互動誘因** | 無明顯 CTA 純乾貨（$n = 122$） | 中位數瀏覽 **323** | 直接附連結導流中位數 **66** |

> 註：分享讚比因多數低互動樣本中位數為 `0.0`，表格內之 `0.37` 為組別平均值，用以反映高價值貼文的長尾轉傳效果。

---

## 互動網頁系統

線上版本部署於 [GitHub Pages](https://lin-yu5.github.io/thread_share_analysis/)，以單頁靜態架構實作三個模組：

1. **數據洞察**：以 5 張水平長條圖呈現切入視角、開頭鉤子、CTA、技術門檻與「媒體格式 × 外連懲罰」交叉效果，並提供可點擊跳轉篩選的熱門 AI 技術關鍵字排行（`AI Agent`、`Claude`、`MCP`、`Claude Code` 等）與可收合之研究方法及資料限制說明。
2. **案例檢索**：收錄 44 篇代表性去識別化貼文，支援多維度標籤、排序依據（瀏覽數／破圈倍數／分享數）與關鍵字即時篩選。
3. **文案健檢與串文生成**：依據本研究實證規則與 Threads 單篇 500 字上限即時診斷草稿，並支援「三欄卡片／Threads 擬真串文預覽」切換（自動將連結移至第 3 篇以避開主文外連降權）。

---

## 專案結構

```text
.
├── index.html                           # 互動式研究報告與文案工具（GitHub Pages 入口）
├── README.md                            # 專案研究說明文件
├── requirements.txt                     # Python 分析相依套件
├── .env.example                         # API 金鑰環境變數範本
├── .gitignore                           # 排除本地金鑰與未去識別化之原始資料
├── scripts/
│   ├── step1_clean_and_metrics.py       # 資料清洗、去識別化與行為指標計算
│   └── step2_semantic_tagging.py        # Gemini API 批次結構化語意標註
└── data/
    └── processed/                       # 已去識別化之分析資料集（675 篇）
        ├── cleaned_posts.json
        └── tagged_posts.json
```

---

## 本機重現流程

```bash
pip install -r requirements.txt
```

1. **資料清洗與指標計算**（需先將原始爬蟲 JSON 置於本機 `data/raw/`）：
   ```bash
   python scripts/step1_clean_and_metrics.py
   ```
2. **語意標註**（請先依 `.env.example` 設定環境變數 `GEMINI_API_KEY`）：
   ```bash
   # macOS / Linux
   export GEMINI_API_KEY="your_api_key"

   # Windows PowerShell
   $env:GEMINI_API_KEY="your_api_key"

   python scripts/step2_semantic_tagging.py
   ```

---

## 資料倫理與隱私保護

- **原始資料隔離**：未經清理的原始爬蟲資料僅留存於研究端本機（`data/raw/`），已透過 `.gitignore` 排除，不公開釋出。
- **帳號去識別化**：公開資料集與互動網頁中的所有個人社群帳號皆以 SHA-256 雜湊轉換為匿名代碼（`user_<8碼>`），僅保留公開媒體帳號 `@aiposthub` 作為研究對照組。
- **敏感資訊清除**：移除所有個人貼文 URL，並自動遮蔽內文出現之電子郵件地址（`[REDACTED_EMAIL]`）；程式碼中不含任何硬編碼之 API 金鑰。
