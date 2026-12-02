# Make 藍圖索引與匯入指南

本資料夾存放本課程全部 4 套對應工作流之可匯入 Make `.blueprint.json` 檔案（皆已基於真實 Make 匯出結構建置並完成去敏處理，不含任何個人連線 ID、信箱或試算表 ID）。

---

## 一、本課程已產出之 4 份完整藍圖（`blueprints/`）

| 檔名 | 對應單元 | 模組數 | 核心架構與用途 |
| :--- | :---: | :---: | :--- |
| **`01_行政信件處理中樞_母版.blueprint.json`** | 單元 3<br>*(黃金母版 A)* | 7 顆 | `#1 Gmail(Limit=1, Subject=測試)` → `#2 Gemini(JSON, 8 欄契約)` → `#3 Parse JSON` → `#4 Router` → 路線 1 `#5 Google Sheets(信件紀錄, 11 欄)` ／ 路線 2 Filter `需要緊急通報` `#6 Gmail` ／ 路線 3 Filter `需要正式歸檔` `#7 Google Docs` |
| **`02_內部報修派工中樞.blueprint.json`** | 單元 4～5<br>*(AI 改裝成品)* | 7 顆 | 沿用母版 A 骨架：`#2 Gemini` 升級 9 欄報修派工契約（新增 `location_or_item`）、`#5 Google Sheets` 對接 `報修紀錄` 分頁 12 欄（L 欄放 `{{3.location_or_item}}`）、`#6` 主旨改 `【緊急派工】`、`#7` 檔名改 `【報修單】` |
| **`03_每日信件彙報_母版.blueprint.json`** | 單元 6<br>*(黃金母版 B1)* | 4 顆 | `#1 Gmail(Limit=5, Subject=測試)` → `#2 Tools: Text Aggregator` → `#3 Gemini(HTML 日報，不開 JSON)` → `#4 Gmail(bodyType: rawHtml)` |
| **`04_行政信件處理中樞_批次進階版.blueprint.json`** | 總藍圖／單元 6<br>*(進階變體 B2)* | 10 顆 | `#1 Gmail(Limit=5, Subject=測試)` → `#2 Array Aggregator` → `#3 JSON: Transform to JSON(Filter: 有信件才處理)` → `#4 Gemini(輸出 {"items":[...]} 批次陣列 JSON)` → `#5 Parse JSON` → `#6 Iterator({{5.items}})` → `#7 Router` → `#8 Sheets` ／ `#9 Gmail` ／ `#10 Docs` |

---

## 二、匯入 Make 後必做「4 步快速體檢」

由於所有藍圖均已清除個人憑證與私密設定，在 Make 空白畫布點底部 **`... → Import Blueprint`** 匯入後，請依序完成以下 4 步即可直接 `▶ Run once` 跑通：

1. **補綁個人連線（Connection）**：點開畫布上出現驚嘆號的圓球（Gmail、Gemini AI、Google Sheets、Google Docs），在上方 **Connection** 選回自己帳號的連線（Gmail V4／Sheets／Docs 皆採 `Sign in with Google` 直接登入；Gemini 貼 AI Studio API Key）。
2. **確認 AI 模型名稱**：點開 Gemini 模組檢查 **AI Model**（4 份藍圖均已實機驗證對齊 **`gemini-3.5-flash-lite`**／`Gemini 3.5 Flash Lite`；若你的 Make 下拉選單尚未出現 3.5，改選同系列現役穩定版 `gemini-3.1-flash-lite` 或 `gemini-flash-lite-latest` 即可）。
3. **指定收件信箱與試算表**：
   - 在 `Gmail: Send an email` 將 `To` 預設項目 **`your-email@gmail.com` 整個刪除**，再填入你自己的個人 Gmail（切勿殘留預設項目，否則會觸發退信）。
   - 在 `Google Sheets: Add a Row`（`01`、`02`、`04`）下拉選取你建立的 **`01_行政信件追蹤總表`** 與對應分頁（`信件紀錄` 或 `報修紀錄`）——實測驗證選表後既有 11／12 欄映射皆會完整保留。
4. **（選做，編輯映射標籤用）綁定 `Parse JSON` Data structure**：若需在畫布上點選彩色欄位標籤，可點開 `Parse JSON` 按 `Add → Generator` 貼上對應講義的 8 欄／9 欄／批次 `items` 範例 JSON 儲存（不綁定時既有的 `{{3.xxx}}` 映射仍可直接執行）。

---

## 三、講師既有參考藍圖（外部來源，僅供技術結構參考）

來源資料夾：
`/Users/paichenwei/Library/CloudStorage/GoogleDrive-sky8697@gmail.com/我的雲端硬碟/01_授課專案/2026/2026_財團法人中華工商研究院：AI 行政自動化高效工作流實戰班：Gemini×Make×n8n/Make藍圖`

| 檔案名稱 | 架構摘要 | 借鏡重點 |
| :--- | :--- | :--- |
| `00_AI秘書_邏輯.blueprint.json` | Webhook → Router → Gmail / Telegram（含 `google-sheets:addRow` v2 結構） | `google-sheets:addRow` v2 模組規格與分流邏輯 |
| `01_AI 秘書_雛形.blueprint.json` | Watch Emails → Gemini → Parse JSON → Router + 3 Filter → TG / Gmail / Docs | 單筆即時分流架構原型（本課將 TG 改為 Google Sheets） |
| `02_AI秘書_基礎.blueprint.json` | Search Emails → Array Aggregator → Filter → Gemini → Parse JSON → Iterator → Router → Gmail | 批次處理與陣列拆解結構 |
| `03_AI秘書_進階.blueprint.json` | 同 `02`，Router 擴充至 4 路（TG / Gmail / Docs / HTTP `ntfy.sh`） | 批次多通道分流結構 |
| `04_AI秘書_信件彙報.blueprint.json` | Search Emails → Text Aggregator → Gemini（HTML 日報）→ Gmail（`rawHtml`） | 單元 6 每日信件彙報變體原型 |
