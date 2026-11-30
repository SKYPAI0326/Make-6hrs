# 附錄：課前準備與補充速查

> **使用方式**：
> - **學員**：上課前請先花 5 分鐘完成 **附錄一（課前環境檢核表）**；上課中與課後回職場時，隨時翻閱 **附錄二、附錄三** 查連線授權、名詞與快捷鍵。
> - **講師**：開課前 15 分鐘請依 **附錄四（講師課前實機走查清單）** 快速對照最新版 Make 與 AI Studio 畫面，確保課堂全程絲滑無卡點。

---

## 附錄一：學員課前 5 分鐘環境檢核表（上課前請先完成！）

為了讓 6 小時寶貴時間全部用在動手實戰，請務必於**開課前**完成以下 5 項準備（全程使用免費版本即可，不需要綁信用卡）：

| 步驟 | 準備項目 | 操作方式與網址 | 避雷提醒 |
| :---: | :--- | :--- | :--- |
| **1** | **準備 1 組個人 Gmail 帳號** | 建議使用個人 **`@gmail.com`** 信箱（並確認記得密碼與手機雙重驗證能正常收碼） | ⚠️ **不要使用公司管制信箱**（許多企業信箱封鎖第三方工具登入，上課會無法授權）。 |
| **2** | **安裝最新版 Chrome / Edge** | 在瀏覽器先登入你準備好的個人 Gmail 帳號 | 建議全課 4 個網頁（Make、Gmail、Sheets、AI Studio）都開在**同一個瀏覽器視窗的分頁**，最不容易登錯帳號。 |
| **3** | **註冊 Make 免費帳號** | 前往 `https://www.make.com` → 點 **Get started free** → 建議直接點 **`Sign up with Google`** 用同一個個人 Gmail 登入 | 免費方案每月含 **1,000 次 Operations**，完全足夠本課 6 小時與課後練習。 |
| **4** | **確認登入 Google AI Studio** | 前往 `https://aistudio.google.com` → 用同一個個人 Gmail 登入並同意服務條款 | 確認畫面能正常進入 Chat 介面，且左側看得到 **`Get API key`**。 |
| **5** | **確認登入網頁版 Gemini 與雲端硬碟** | 確認可開啟 `https://gemini.google.com` 與 `https://sheets.new` | 單元 2 會建試算表、單元 4～5 會用網頁版 Gemini 協助規劃與修改藍圖 JSON。 |

### 開課前打勾確認
- [ ] 已在瀏覽器登入自己的**個人 `@gmail.com`** 帳號。
- [ ] 已成功登入 **Make**（`https://www.make.com`）並看得到左側 `Scenarios` 選單。
- [ ] 已成功登入 **Google AI Studio**（`https://aistudio.google.com`）。
- [ ] 已確認 **網頁版 Gemini**（`https://gemini.google.com`）與 **Google Sheets**（`https://sheets.new`）皆可正常開啟。

---

## 附錄二：Make 帳號連線授權速查（Gmail / Sheets / Docs / Gemini）

本課程所有 Google 工具都採用**最簡便的個人帳號直接登入授權**，不需要任何工程背景，也不必進入 Google Cloud Console。

### 1. Gmail（新版 V4）、Google Sheets、Google Docs（三者授權步驟完全相同！）
當你在 Make 模組設定視窗中第一次看到 **Connection** 欄位為空時：
1. 點選 Connection 旁邊的 **`Add`** 按鈕。
2. Connection name 保持預設（或改成好認的名字，例如 `我的個人 Gmail`）。
3. 點擊 **`Sign in with Google`** 按鈕。
4. 在跳出的 Google 登入視窗中，選擇你的**個人 Gmail 帳號**。
5. **關鍵防漏勾動作**：在權限確認畫面，請確認**所有授權核取方塊都有打勾**，再點擊 **`繼續（Continue / Allow）`**。
6. 視窗自動關閉、回到 Make 並顯示剛剛建好的連線名稱，即完成授權！

> **兩個實務小提醒**：
> 1. **確認使用新版 Gmail（V4）**：Make 新版 Gmail App 已全面簡化個人帳號授權，直接按 `Sign in with Google` 即可連線（網路上舊教學提到要建 Google Cloud 專案與 OAuth 憑證，是針對早期舊版 Legacy Gmail 模組，本課不需要做）。
> 2. **個人帳號 6 個月重授權規則**：依 Google 安全政策，個人 `@gmail.com` 帳號的 Gmail 連線每 **6 個月**會需要重新確認一次權限。屆時只要點 Make 左側 **Connections** → 找到 Gmail 連線按 **`Reauthorize`** 再登入確認一次即可繼續運作。

### 2. Google Gemini AI（API Key 連線，單元 3 建立一次即可全課共用）
1. 打開 **Google AI Studio**（`https://aistudio.google.com`）→ 點左下角 **`Get API key`** → **`Create API key`**。
2. 複製畫面上 `AIza...` 開頭的金鑰密碼（像門禁卡一樣，勿張貼到公開群組）。
3. 回到 Make 的 Gemini 模組 → **Connection** 點 **`Add`** → 貼上 API Key → 按 **`Save`**。

---

## 附錄三：全課核心名詞、快捷鍵與產出資產總索引

### 1. Make 6 個核心名詞白話對照
| 英文名詞 | 一句白話解釋 | 所在單元 |
| :--- | :--- | :---: |
| **Scenario** | 一整條自動化工作流畫布（像一份專案檔） | 單元 1 |
| **Module** | 畫布上的每一顆圓球（對某工具做一個動作，底下有 `#1`、`#2` 編號） | 單元 1 |
| **Bundle** | 模組執行完吐出的「一筆完整資料包」（吐幾個，後面預設跑幾次） | 單元 1 |
| **Mapping** | 從跳出面板點選彩色標籤（如 `1. subject`），讓資料自動流動（不要手打 `{{}}`） | 單元 1、3 |
| **Router ＋ Filter** | 分岔路口（逐條檢查、可同時多路通過）＋ 路線上的過濾警衛 | 單元 1、3 |
| **Aggregator ＋ Iterator** | 裝訂機（多筆併 1 筆省額度）＋ 拆訂書針（1 份陣列拆回多筆分流） | 單元 6 |

### 2. Make 畫布常用按鈕與快捷鍵
| 操作需求 | 快捷鍵 / 畫面位置 | 提醒 |
| :--- | :--- | :--- |
| **手動存檔** | **`Ctrl+S`**（Mac **`Cmd+S`**）或底部 💾 | Make 不會自動存檔，改完必按！ |
| **自動排整齊** | 底部工具列 **🪄（Auto-align）** | 圓球亂掉時一鍵對齊 |
| **手動測試跑一次** | 左下角紫色 **`▶ Run once`** | 開發除錯必用 |
| **檢查執行資料** | 點擊圓球右上角 **白色數字氣泡（如 `1`）** | 展開 `Input` / `Output` 看實際內容 |
| **匯出／匯入藍圖** | 底部工具列 **`...`（More）** → `Export / Import Blueprint` | 製作母版與套用 AI 改裝檔入口 |
| **開啟定時自動跑** | 左下角 **時鐘排程區** ＋ **`Scheduling (ON/OFF)`** | 開 ON 前必查單元 6 三大防呆！ |

### 3. 全課完成之資產與雙母版清單
| 資產類別 | 檔名／名稱 | 對應用途 | 所在單元 |
| :--- | :--- | :--- | :---: |
| **Google Sheets 總表** | `01_行政信件追蹤總表` | 分頁 1 `信件紀錄`（A1:K1 共 11 欄）<br>分頁 2 `報修紀錄`（A1:L1 共 12 欄，L1 新增 `報修地點/項目`） | 單元 2、5 |
| **工作流 #1 ＋ 母版 A** | `01_行政信件處理中樞`<br>`01_行政信件處理中樞_母版.blueprint.json` | 7 顆球單筆三路分流（總表＋緊急通報＋正式建檔） | 單元 3 |
| **工作流 #2（AI 改裝成品）** | `02_內部報修派工中樞`<br>`02_內部報修派工中樞.blueprint.json` | 由母版 A 交給 LLM 改寫成 9 欄位內部報修派工流程 | 單元 4、5 |
| **工作流 #3 ＋ 母版 B** | `03_每日信件彙報`<br>`03_每日信件彙報_母版.blueprint.json` | 4 顆球多筆集中彙整（`Text Aggregator` → HTML 日報） | 單元 6 |

### 4. 全課 3 套 AI 萬用提示詞快速索引
1. **規劃改裝清單（先列清單不寫壞）**：見 `units/04-AI協同設計.md` 第五節「空白 5 格需求表 ＋ 萬用改裝規劃提示詞」。
2. **正式改寫 `.blueprint.json`（含 5 條安全紅線）**：見 `units/05-JSON修改與除錯.md` 第四節步驟 1「藍圖改裝動工提示詞」。
3. **Make 爆紅自動抓藥（除錯 3 寶閉環）**：見 `units/05-JSON修改與除錯.md` 第五節「Make 報錯急救提示詞」。

---

## 附錄四：講師課前實機走查核對清單（開課前 15 分鐘專用）

> **用途**：Make.com 與 Google AI Studio 介面與模型名稱會不定期微調。建議講師於每梯次開課前，用自己的個人 Gmail 測試帳號快速走查以下 6 項，並在課堂上對照最新畫面口頭同步：

- [ ] **1. Gmail（V4）模組欄位顯示名稱**：點開 `#1 Gmail: Search Emails` 後方的映射面板，確認畫面上顯示的標籤名是原始欄位名（`subject`、`fullTextBody`、`fromName`、`fromEmail`、`id`），還是友善顯示名稱（例如 `Subject`、`Text content`），必要時上課口頭對照提醒學員。
- [ ] **2. Gemini 模型與欄位名稱**：開啟 `#2 Google Gemini AI: Create a Completion` 與 Google AI Studio，確認下拉選單中 **`Gemini 3.5 Flash Lite`**（或最新 Flash Lite 型號）、`System Instructions → Prompts` 與 `Generation configurations → Response Format (JSON)` 的最新位置與名稱。
- [ ] **3. Google Docs `Content` 欄換行實測**：實測將含有 `\n` 的 `doc_content` 寫入 `#7 Google Docs: Create a Document`，打開雲端硬碟確認文件是否正常換行；若現行版本將 `Content` 視為 HTML 導致 `\n` 合併成同一段，可在單元 2／3 提示詞中微調為「換行請用 `<br>`」。
- [ ] **4. `Subject = 【` 避開 Google 安全通知信實測**：確認測試信箱在完成 Sheets/Docs 授權收到 Google 安全性快訊後，`Subject = 【` 確實只撈出課程測試信，不會誤抓安全快訊。
- [ ] **5. 單元 6 `Gmail: Send an Email` HTML 呈現實測**：實測 `#4 Gmail` 寄出 HTML 日報後，收件匣能正確顯示彩色標題與項目符號，沒有露出現成的 `<h2>` 原始碼。
- [ ] **6. 準備兩份「救援母版」供現場下載**：將講師實測跑通的 `01_行政信件處理中樞_母版.blueprint.json` 與 `03_每日信件彙報_母版.blueprint.json` 放入課堂雲端共享連結——萬一有學員上午單元 3 沒來得及匯出，下午單元 4～6 仍能直接下載母版無縫銜接！
