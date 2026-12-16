# Threads AI 開發者推廣模式解碼器 (Threads AI Promoter)

> 社群運算課程實作：以 675 篇 Threads AI 相關貼文進行「行為指標 × LLM 語意標註」交叉分析，歸納開源專案與 AI Skills 在 Threads 上的高觸及推廣規律，並打造互動式視覺化與文案健檢工具。

🔗 **線上展示（GitHub Pages）**：`[https://<你的GitHub帳號>.github.io/<Repository名稱>/](https://lin-yu5.github.io/thread_share_analysis/)` *(上架後替換為實際網址)*

---

## 核心發現（291 篇專案／工具推廣文實證）

| 維度 | 高表現模式 | 實證數據 |
| :--- | :--- | :--- |
| **外部連結位置** | 主文不放連結（移至留言區或串文尾篇） | 中位數瀏覽 **263** vs 含連結 **71**（差距 **3.7x**） |
| **媒體格式** | 多圖輪播（Carousel） | 中位數瀏覽 **340**、破圈倍數 **5.9x** |
| **切入視角** | 免費開源資源型 | 中位數瀏覽 **237**、平均分享讚比 **0.37** |
| **開頭鉤子** | 具體數據成果 | 中位數瀏覽 **272**（對比平鋪直敘 90） |
| **技術門檻** | 半技術實戰 | 中位數瀏覽 **213**、破圈倍數 **2.27x** |

---

## 互動網頁功能

開啟根目錄的 `index.html`（或透過 GitHub Pages 存取）包含三個模組：

1. **數據洞察儀表板**：以 Chart.js 呈現切入視角、開頭鉤子、CTA 類型、外連懲罰與技術門檻的中位數觸及比較。
2. **爆文案例庫**：收錄 44 篇代表性去識別化案例，支援依切入視角、鉤子類型、媒體格式與關鍵字即時篩選。
3. **文案流量健檢 & 三段式串文生成器**：即時評分草稿的演算法友善度，並將專案資訊轉為「痛點鉤子 → 實戰拆解 → 尾篇導流」三段式串文。

---

## 分析流程與專案結構

```text
.
├── index.html                           # 單頁互動式網頁應用（Tailwind CSS + Chart.js）
├── requirements.txt                     # Python 相依套件
├── .env.example                         # 環境變數範例
├── scripts/
│   ├── step1_clean_and_metrics.py       # 資料清洗、去識別化與行為指標（破圈倍數、互動率、分享讚比）
│   └── step2_semantic_tagging.py        # Gemini API 結構化語意標註（Pydantic Schema + 斷點續傳）
└── data/
    └── processed/                       # 已去識別化之分析資料集（675 篇）
        ├── cleaned_posts.json
        └── tagged_posts.json
```

### 資料隱私與去識別化
- 原始爬蟲檔案僅留存於本機，未納入公開版本庫（由 `.gitignore` 排除）。
- 公開資料集與網頁案例庫中的所有個人帳號皆經 SHA-256 不可逆雜湊處理（`user_<hash>`），已移除個人貼文連結並遮蔽內文 Email，僅保留公開媒體研究對象 `@aiposthub`。

---

## 本機執行分析腳本（選用）

若需重現資料處理與語意標註流程：

```bash
pip install -r requirements.txt
```

1. **資料清洗與指標計算**（需先將原始資料放置於 `data/raw/`）：
   ```bash
   python scripts/step1_clean_and_metrics.py
   ```
2. **Gemini 語意標註**（參考 `.env.example` 設定環境變數）：
   ```bash
   export GEMINI_API_KEY="your_api_key"
   python scripts/step2_semantic_tagging.py
   ```
