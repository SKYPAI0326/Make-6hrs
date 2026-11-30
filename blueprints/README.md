# Make 藍圖索引

本資料夾用於存放本課程實際產出之 Make `.blueprint.json` 檔案（後續單元完成後加入），並記錄講師既有的參考藍圖來源。

## 一、講師既有參考藍圖（外部來源，僅供參考）

來源資料夾：
`/Users/paichenwei/Library/CloudStorage/GoogleDrive-sky8697@gmail.com/我的雲端硬碟/01_授課專案/2026/2026_財團法人中華工商研究院：AI 行政自動化高效工作流實戰班：Gemini×Make×n8n/Make藍圖`

| 檔案名稱 | 架構摘要 | 可借鏡重點 |
| :--- | :--- | :--- |
| `00_AI秘書_邏輯.blueprint.json` | Webhook → Router → Gmail / Telegram | 最小化分流與欄位映射邏輯 |
| `01_AI 秘書_雛形.blueprint.json` | Watch Emails → Gemini（扁平 JSON）→ Parse JSON → Router + 3 Filter → TG / Gmail / Docs | 單筆即時分流架構（A 版參考原型，本課將 TG 改為 Google Sheets） |
| `02_AI秘書_基礎.blueprint.json` | Search Emails → Array Aggregator → Filter → Gemini（四分區巢狀 JSON）→ Parse JSON → Iterator → Router → Gmail | 批次處理與分區資料契約概念（B 版延伸參考） |
| `03_AI秘書_進階.blueprint.json` | 同 `02`，Router 擴充至 4 路（TG / Gmail / Docs / HTTP `ntfy.sh`） | 多通道分流擴充範例 |
| `04_AI秘書_信件彙報.blueprint.json` | Search Emails → Text Aggregator → Gemini（HTML 日報）→ Gmail | 單元 6「流程變體」絕佳範例 |

## 二、本課程預計產出藍圖（後續補齊）

- [ ] `A_行政信件處理中樞_單筆標準版.blueprint.json`（單元 3 成品）
- [ ] `B_行政信件處理中樞_批次進階版.blueprint.json`（單元 5～6 延伸對照）
- [ ] `V_行政信件每日彙報_變體版.blueprint.json`（單元 6 變體範例）
