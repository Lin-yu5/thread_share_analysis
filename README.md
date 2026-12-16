# Threads AI 開發者推廣模式解碼器

[![Live Demo](https://img.shields.io/badge/Live_Demo-GitHub_Pages-18181B?style=flat-square)](https://lin-yu5.github.io/thread_share_analysis/)
[![Python](https://img.shields.io/badge/Python-3.10+-3776AB?style=flat-square)](https://www.python.org/)
[![Dataset](https://img.shields.io/badge/Sample-675_Posts-C2410C?style=flat-square)](#研究方法與資料管線)

**線上互動報告**：[https://lin-yu5.github.io/thread_share_analysis/](https://lin-yu5.github.io/thread_share_analysis/)

本專案為社群運算（Social Computing）課程之實證研究與系統實作。透過分析 **675 篇** Threads 上與 AI 工具、Agent 及開源專案相關之公開貼文，結合**量化行為指標**與 **LLM 結構化語意標註**，探討獨立開發者在演算法分發機制下的內容擴散規律，並將研究結果轉化為可互動的視覺化報告與文案檢核工具。

---

## 研究背景與問題意識

隨著 AI 開發工具與 Agent Skills 快速普及，越來越多獨立開發者選擇在 Threads 推廣個人開源專案。然而，高技術價值的貼文往往因忽略平台分發特性（如主文外連降權、敘事門檻過高或缺乏視覺載體）而難以觸及核心受眾。

本研究旨在透過實證資料回答以下問題：
1. **外部連結懲罰**：主文直接附上 GitHub 或外部網址，對觸及中位數造成多大的影響？
2. **內容框架與鉤子**：何種切入視角（Framing）、開頭鉤子（Hook）與技術深淺最能帶動小帳號破圈？
3. **互動誘因設計**：不同 CTA（引導留言、提問討論、直接導流或無明顯 CTA）在瀏覽與分享行為上的差異為何？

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
| **外部連結位置** | 主文不含連結（$n = 186$） | 中位數瀏覽 **263** | 主文含連結中位數 **71**（差距 **3.7×**） |
| **媒體格式** | 多圖輪播 Carousel（$n = 27$） | 中位數瀏覽 **340**、破圈 **5.90×** | 純文字 **212**、單圖 **123**、影片 **97.5** |
| **切入視角** | 免費開源資源型（$n = 105$） | 中位數瀏覽 **237**、平均分享讚比 **0.37** | 新聞資訊觀點型中位數 **31.5** |
| **開頭鉤子** | 具體數據成果（$n = 75$） | 中位數瀏覽 **272** | 平鋪直敘中位數 **90**（差距 **3.0×**） |
| **技術門檻** | 半技術實戰（$n = 148$） | 中位數瀏覽 **213**、破圈 **2.27×** | 白話場景 **91**、硬核底層 **90** |
| **互動誘因** | 無明顯 CTA 純乾貨（$n = 122$） | 中位數瀏覽 **323** | 直接附連結導流中位數 **66** |

> 註：分享讚比因多數低互動樣本中位數為 `0.0`，表格內之 `0.37` 為組別平均值，用以反映高價值貼文的長尾轉傳效果。

---

## 互動網頁系統

線上版本部署於 [GitHub Pages](https://lin-yu5.github.io/thread_share_analysis/)，以單頁靜態架構實作三個模組：

1. **數據洞察**：以水平長條圖呈現各語意與媒體維度的中位數瀏覽對比與關鍵結論。
2. **案例檢索**：收錄 44 篇代表性去識別化貼文，支援多維度標籤與關鍵字即時篩選。
3. **文案健檢與串文生成**：依據本研究實證規則對主文草稿進行即時診斷，並將專案重點結構化為「痛點鉤子 → 實戰拆解 → 尾篇導流」三段式串文（自動將連結移至第 3 篇以避開主文外連降權）。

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
