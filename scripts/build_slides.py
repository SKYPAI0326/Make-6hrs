#!/usr/bin/env python3
"""
Build the interactive 16:9 HTML classroom slide deck for Make-6hrs (48-slide full teaching edition).
Outputs:
  - web/slides.html (student public edition, 0 speaker notes)
  - docs/slides-instructor.html (instructor local edition, with structured speaker notes)
Self-contained, zero external deps, 1920x1080 auto-scaled stage, keyboard/touch nav,
unit jump bar, slide archetype badges, grid overview, clickable PDF refs, print CSS.
"""

import html
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT_SLIDES = ROOT / "web" / "slides.html"
OUT_INSTRUCTOR_SLIDES = ROOT / "docs" / "slides-instructor.html"


# Slide archetypes:
# - cover: Cover / wrap-up
# - section: Unit divider (dark)
# - concept: Concept & architecture (violet badge)
# - handson: Hands-on lab board (teal badge)
# - pitfall: Pitfall & troubleshooting (amber/red badge)
# - checkpoint: Verification & handover (indigo/teal badge)

SLIDES = [
    # 01
    {
        "unit": "開場",
        "label": "01 課程封面",
        "kind": "cover",
        "role": "",
        "notes": "【0:00 開場 2 分鐘｜講義 p.1】確認投影解析度與學員都已開啟線上互動講義。破冰舉手調查：誰平常已用過 ChatGPT/Gemini？說明今天目標：從零做出 3 條可實際執行的 Make 工作流，帶走 2 份標準母版與 1 套職場交接包。",
        "body": """
        <div class="cover-grid">
          <div class="cover-main">
            <div class="eyebrow">MAKE 6H HANDS-ON WORKSHOP · 2026</div>
            <h1 class="cover-title">Make 6 小時實戰班<br><span class="accent">AI 行政自動化工作流</span></h1>
            <p class="cover-sub">從零基礎手刻單筆三路中樞，進階到「母版驅動 × LLM 改裝 JSON」，<br>一次帶走可運作、可除錯、可交接的職場自動化系統。</p>
            <div class="tool-row">
              <span class="pill-solid">Make</span>
              <span class="pill-outline">Gemini 3.5 Flash Lite</span>
              <span class="pill-outline">Google AI Studio</span>
              <span class="pill-outline">Gmail V4</span>
              <span class="pill-outline">Google Sheets</span>
              <span class="pill-outline">Google Docs</span>
            </div>
          </div>
          <div class="cover-side">
            <div class="stat-block">
              <div class="stat-num">6<span class="stat-unit">hrs</span></div>
              <div class="stat-label">6 大實戰單元・全實機演練</div>
            </div>
            <div class="stat-block">
              <div class="stat-num">4<span class="stat-unit">套</span></div>
              <div class="stat-label">去敏可匯入 Make 範例藍圖</div>
            </div>
            <div class="stat-block">
              <div class="stat-num">0<span class="stat-unit">基礎</span></div>
              <div class="stat-label">免寫程式・個人 Gmail 直接授權</div>
            </div>
          </div>
        </div>
        """,
    },
    # 02
    {
        "unit": "開場",
        "label": "02 6 小時學習地圖",
        "kind": "standard",
        "role": "concept",
        "notes": "【開場總覽 3 分鐘｜講義 p.1】說明上下午節奏：上午放慢腳步手刻並匯出母版 A；午休備有線上救援包確保全班進度一致；下午練習「母版＋講義規則交給 AI 改裝」的職場複用法，收尾完成第 2 份日報母版與交接包。",
        "body": """
        <div class="slide-head">
          <div class="head-meta"><span class="unit-tag">COURSE ROADMAP</span><span class="role-badge rb-concept">觀念總覽</span></div>
          <h2>6 小時實戰路線：上午手刻母版，下午 AI 改裝複用</h2>
        </div>
        <div class="roadmap-split">
          <div class="half-panel">
            <div class="half-banner violet">上午場 3 小時｜打好基礎觀念與標準母版 A</div>
            <div class="timeline-list">
              <div class="tl-item"><span class="tl-time">0:00–0:45</span><div><strong>單元 1｜工作流架構解析（45 分）</strong><p>四層骨架、Make 四名詞，跑通第 1 顆 Gmail 模組看懂 Bundle</p></div></div>
              <div class="tl-item"><span class="tl-time">0:45–1:30</span><div><strong>單元 2｜資料契約與欄位設計（45 分）</strong><p>建立 11 欄總表、8 欄位純 JSON 契約，AI Studio 實測 3 封信</p></div></div>
              <div class="tl-item"><span class="tl-time">1:30–3:00</span><div><strong>單元 3｜實作範例流程 A 版（90 分）</strong><p>手刻 7 顆球三路分流，跑通 3 測試信並匯出第 1 份標準母版</p></div></div>
            </div>
          </div>
          <div class="half-panel">
            <div class="half-banner teal">下午場 3 小時｜母版驅動 × LLM 改裝與交接</div>
            <div class="timeline-list">
              <div class="tl-item"><span class="tl-time">3:00–4:00</span><div><strong>單元 4｜AI 協同設計（60 分）</strong><p>把母版＋講義規則餵給 AI，拆解「內部報修派工」修改清單</p></div></div>
              <div class="tl-item"><span class="tl-time">4:00–5:00</span><div><strong>單元 5｜JSON 修改與除錯（60 分）</strong><p>資料層 4 病症＋藍圖安全區／禁區，LLM 改寫匯入跑通</p></div></div>
              <div class="tl-item"><span class="tl-time">5:00–6:00</span><div><strong>單元 6｜流程變體與交接（60 分）</strong><p>4 顆球手做每日 HTML 日報、排程防呆、額度帳本與交接包</p></div></div>
            </div>
          </div>
        </div>
        <div class="bottom-strip">全課口訣：<strong>免費版練習・商用上線綁 Paid Tier・機密個資不亂餵</strong>（今天全程用假測試信安心練習）</div>
        """,
    },
    # 03
    {
        "unit": "開場",
        "label": "03 課前 5 分鐘環境檢核與 4 分頁清單",
        "kind": "standard",
        "role": "handson",
        "notes": "【開課前 3 分鐘｜講義 p.50–51】必提醒兩大地雷：1. 用個人 @gmail.com（勿用公司或學校 .edu.tw 信箱，常擋第三方授權）；2. 在同一個 Chrome/Edge 視窗一次開好這 4 個分頁（Gmail、Make、AI Studio、線上互動講義），複製提示詞最省時。",
        "body": """
        <div class="slide-head">
          <div class="head-meta"><span class="unit-tag">PRE-FLIGHT CHECK</span><span class="role-badge rb-handson">環境檢核</span></div>
          <h2>動手前 5 分鐘：用同一個瀏覽器視窗開好這 4 個分頁</h2>
        </div>
        <div class="cards-4">
          <div class="check-card"><div class="num-badge">TAB 01</div><h3>個人 Gmail</h3><p>登入 <code>@gmail.com</code><br><strong>避開公司與 <code>.edu.tw</code> 學校信箱</strong>（常封鎖第三方存取）</p></div>
          <div class="check-card"><div class="num-badge">TAB 02</div><h3>Make 免費版</h3><p><code>make.com</code><br>點 <code>Sign up with Google</code>，每月 1,000 次免綁卡</p></div>
          <div class="check-card"><div class="num-badge">TAB 03</div><h3>Google AI Studio</h3><p><code>aistudio.google.com</code><br>確認進 Chat 畫面且左側看得到 <code>Get API key</code></p></div>
          <div class="check-card highlight-v"><div class="num-badge">TAB 04</div><h3>線上互動講義</h3><p><code>skypai0326.github.io/Make-6hrs</code><br>提供提示詞一鍵複製、總表副本與救援藍圖下載</p></div>
        </div>
        <div class="callout-bar teal">
          <strong>新版 Gmail V4 免設定 Google Cloud OAuth（同時確認可開 <code>gemini.google.com</code> 與 <code>sheets.new</code>）</strong>
          <span>Make 的 Gmail、Google Sheets、Google Docs 三者皆直接點 <code>Sign in with Google</code> 並<strong>將權限方塊全部打勾</strong>即可完成連線（每 6 個月按一次 <code>Reauthorize</code>）。</span>
        </div>
        """,
    },

    # ================= UNIT 1 =================
    # 04
    {
        "unit": "單元 1",
        "label": "04 單元 1：工作流架構解析",
        "kind": "section",
        "role": "",
        "notes": "【0:00–0:45 單元 1，45 分鐘｜講義 p.2–7】目標：讓零基礎學員聽懂自動化流水線觀念，並在 45 分鐘內跑通第 1 顆 Gmail 模組親眼看到 Bundle 1。",
        "body": """
        <div class="section-layout">
          <div class="sec-meta">UNIT 01 · 0:00 – 0:45（45 分鐘）</div>
          <h1 class="sec-title">工作流架構解析</h1>
          <p class="sec-lead">把反覆手動複製貼上問 AI 的步驟，交給會自動收信、判讀、分流與執行的工作流。</p>
          <div class="sec-goals">
            <div class="goal-item"><span>01</span>分清網頁版聊天 AI 與 Make 自動化工作流的 3 大差異</div>
            <div class="goal-item"><span>02</span>看懂四層骨架與 Make 四名詞（Scenario / Module / Bundle / Mapping）</div>
            <div class="goal-item"><span>03</span>實機跑通 <code>#1 Gmail: Search Emails</code> 並判讀第一份 Bundle 1</div>
          </div>
        </div>
        """,
    },
    # 05
    {
        "unit": "單元 1",
        "label": "05 網頁版 Gemini 與 Make 自動化比較",
        "kind": "standard",
        "role": "concept",
        "notes": "【1-1 講解 5 分鐘｜講義 p.2】切入點：每天重複 20 次複製貼上，耗時的是人工搬運。強調第二列最關鍵：網頁版 AI 輸出是給人看的自然語言，Make 流程要 AI 輸出給「下一個軟體」讀的固定欄位資料。",
        "body": """
        <div class="slide-head">
          <div class="head-meta"><span class="unit-tag">UNIT 01 · 1-1 WHY MAKE</span><span class="role-badge rb-concept">觀念對比</span></div>
          <h2>已經會用網頁版 Gemini，為什麼還需要 Make？</h2>
        </div>
        <table class="deck-table big-matrix">
          <thead>
            <tr><th style="width:20%;">比較項目</th><th style="width:38%;">網頁版 AI（手動模式）</th><th style="width:42%;">Make ＋ Gemini（自動化工作流）</th></tr>
          </thead>
          <tbody>
            <tr>
              <td><strong>1. 資料怎麼進來</strong></td>
              <td>人眼開信箱 → 複製內容 → 貼到聊天室</td>
              <td class="yes">Make 自動去信箱撈取符合條件的信件</td>
            </tr>
            <tr class="row-v">
              <td><strong>2. AI 輸出什麼</strong></td>
              <td>一大段給「人」看懂的自然語言文字</td>
              <td class="yes">固定欄位的結構化資料，給「下一個軟體」接著處理</td>
            </tr>
            <tr>
              <td><strong>3. 做完之後呢</strong></td>
              <td>人工決定要不要寄信、手動貼回試算表與文件</td>
              <td class="yes">系統依條件自動寫入 Sheets、寄出通知信、建立 Docs</td>
            </tr>
          </tbody>
        </table>
        <div class="callout-bar violet">
          <strong>核心分工觀念</strong>
          <span><strong>Gemini 負責大腦工作</strong>（讀信、分類判斷、重點整理）；<strong>Make 負責雙手與搬運</strong>（把資料從一個軟體送到下一個軟體並執行動作）。</span>
        </div>
        """,
    },
    # 06
    {
        "unit": "單元 1",
        "label": "06 工作流四層骨架與兩大關鍵觀念",
        "kind": "standard",
        "role": "concept",
        "notes": "【1-2 講解 12 分鐘｜講義 p.2–3】由左至右帶看四層。務必打星星講透下面兩大觀念：1. Search vs. Watch（為何開發期選 Search + Limit=1 才有穩定資料且不燒額度）；2. Router 是由上而下逐條檢查、可同時多路通過。",
        "body": """
        <div class="slide-head">
          <div class="head-meta"><span class="unit-tag">UNIT 01 · 1-2 ARCHITECTURE</span><span class="role-badge rb-concept">架構骨架</span></div>
          <h2>拆解任何自動化工作流，永遠只有這「四層骨架」</h2>
        </div>
        <div class="flow-4">
          <div class="flow-stage s1">
            <div class="stage-no">LAYER 01</div>
            <h3>資料來源 Source</h3>
            <div class="stage-meta">觸發與收料口</div>
            <p>決定資料從哪來、一次讀幾筆</p>
            <div class="stage-ex">Gmail: Search Emails</div>
          </div>
          <div class="flow-arrow">→</div>
          <div class="flow-stage s2">
            <div class="stage-no">LAYER 02</div>
            <h3>處理流程 Process</h3>
            <div class="stage-meta">AI 大腦與拆箱員</div>
            <p>判讀、摘要、拆成獨立欄位</p>
            <div class="stage-ex">Gemini ＋ Parse JSON</div>
          </div>
          <div class="flow-arrow">→</div>
          <div class="flow-stage s3">
            <div class="stage-no">LAYER 03</div>
            <h3>控制邏輯 Control</h3>
            <div class="stage-meta">分岔路口與警衛</div>
            <p>把資料複製分送、逐條過濾</p>
            <div class="stage-ex">Router ＋ Filter</div>
          </div>
          <div class="flow-arrow">→</div>
          <div class="flow-stage s4">
            <div class="stage-no">LAYER 04</div>
            <h3>後續動作 Action</h3>
            <div class="stage-meta">落地執行產出</div>
            <p>必寫總表、條件通報與建檔</p>
            <div class="stage-ex">Sheets / Gmail / Docs</div>
          </div>
        </div>
        <div class="compare-strip">
          <div><strong>觀念 1｜為什麼前期選 <code>Search Emails (Limit=1)</code>？</strong><br><code>Watch</code> 只抓新信容易空轉無資料可測；<code>Search + Limit=1</code> 每次測試必有穩定 1 封信，也不會誤燒額度。</div>
          <div><strong>觀念 2｜<code>Router</code> 由上而下逐條檢查，可同時通過多路</strong><br>符合條件就執行，互不互斥：一封緊急且需歸檔的信，會<strong>同時走完路線 1＋2＋3</strong>；路線 1 不設 Filter 保留完整稽核軌跡。</div>
        </div>
        """,
    },
    # 07
    {
        "unit": "單元 1",
        "label": "07 Make 四大核心名詞",
        "kind": "standard",
        "role": "concept",
        "notes": "【1-3 講解 8 分鐘｜講義 p.4】用手勢強調 Bundle 連鎖反應：前面撈 3 封信，後面 Gemini 就會自動跑 3 次、Sheets 寫 3 列。提醒 Mapping 規則：永遠用滑鼠點彩色藥丸，不要用鍵盤手打雙大括號。",
        "body": """
        <div class="slide-head">
          <div class="head-meta"><span class="unit-tag">UNIT 01 · 1-3 VOCABULARY</span><span class="role-badge rb-concept">核心名詞</span></div>
          <h2>打開 Make 前，先用白話記住這 4 個英文名詞</h2>
        </div>
        <div class="grid-2x2">
          <div class="vocab-card">
            <div class="vocab-top"><span class="vocab-en">Scenario</span><span class="vocab-zh">整條流程畫布</span></div>
            <p>就像一份完整專案檔或一條生產線。今天會建立 3 條工作流，第 1 條命名為 <code>01_行政信件處理中樞</code>。</p>
          </div>
          <div class="vocab-card">
            <div class="vocab-top"><span class="vocab-en">Module</span><span class="vocab-zh">畫布上的圓球</span></div>
            <p>每顆球只對一個工具做一件事，底部會自動編上 <code>#1</code>、<code>#2</code>、<code>#3</code> 號碼，用來辨識資料來源。</p>
          </div>
          <div class="vocab-card highlight-v">
            <div class="vocab-top"><span class="vocab-en">Bundle</span><span class="vocab-zh">一筆完整資料包</span></div>
            <p>執行後點圓球右上角「白色氣泡」看到的一包資料。<strong>連鎖反應規則：吐出幾個 Bundle，後面模組預設就會重複跑幾次。</strong></p>
          </div>
          <div class="vocab-card highlight-t">
            <div class="vocab-top"><span class="vocab-en">Mapping</span><span class="vocab-zh">點選彩色欄位標籤</span></div>
            <p>把上一顆球的欄位點選進下一顆球（例 <code>1. Subject</code>），自動帶入當下那封信的內容。<strong>一律用滑鼠點選，不要手打 <code>{{}}</code>。</strong></p>
          </div>
        </div>
        """,
    },
    # 08
    {
        "unit": "單元 1",
        "label": "08 實作：第 1 顆 Gmail 模組與 Bundle 判讀",
        "kind": "standard",
        "role": "handson",
        "notes": "【1-4 實作 15 分鐘｜講義 p.4–6】先示範寄標準測試信 #1 給自己（2 分鐘），再帶拉 #1 Gmail: Search Emails（10 分鐘）並點白色氣泡 1 展開 Output → Bundle 1（3 分鐘）。務必盯緊 Folder=INBOX、Criteria=All messages、Limit=1、Subject=測試 四格。",
        "body": """
        <div class="slide-head">
          <div class="head-meta"><span class="unit-tag">UNIT 01 · 1-4 HANDS-ON（15 分鐘）</span><span class="role-badge rb-handson">實作看板</span></div>
          <h2>動手做：跑通 <code>#1 Gmail: Search Emails</code> 看懂 Bundle 1</h2>
        </div>
        <div class="split-60-40">
          <div class="step-panel compact-pad">
            <h3>步驟 1–4：先寄測試信，再建 6 欄設定</h3>
            <ol class="big-steps compact-list">
              <li><strong>寄測試信 #1 給自己</strong>：主旨含 <code>測試</code>（<code>【測試-緊急】下週三...</code>），確認出現在收件匣最上方。</li>
              <li><strong>開新 Scenario</strong>：改名 <code>01_行政信件處理中樞</code> → 點 <code>+</code> → 選 <code>Gmail</code> → <code>Search Emails</code>。</li>
              <li><strong>逐欄填妥這 6 格</strong>（其餘留空預設）：
                <div class="kv-grid">
                  <span><b>Connection</b>：<code>Sign in with Google</code>（權限全勾）</span>
                  <span><b>Folder</b>：<code>INBOX</code>（勿選 All Mail）</span>
                  <span><b>Filter type</b>：<code>Simple filter</code></span>
                  <span><b>Criteria</b>：<code>All messages</code>（已讀也能搜）</span>
                  <span><b>Limit</b>：<code>1</code>（測試期只抓最新 1 封）</span>
                  <span><b>Subject</b>（開進階設定）：<code>測試</code>（避開安全快訊）</span>
                </div>
              </li>
              <li><strong><code>Save</code> → <code>Ctrl+S / Cmd+S</code> 存檔 → 按 <code>▶ Run once</code></strong>，點右上角白色氣泡 <code>1</code>。</li>
            </ol>
          </div>
          <div class="bubble-mock">
            <div class="mock-head">Output → Bundle 1（畫面顯示 / 底層鍵名）</div>
            <div class="mock-row"><span class="k">Message ID (id)</span><span class="v">組原信直達連結用</span></div>
            <div class="mock-row"><span class="k">From (name)</span><span class="v">寄件人姓名 (fromName)</span></div>
            <div class="mock-row"><span class="k">From (email)</span><span class="v">寄件人信箱 (fromEmail)</span></div>
            <div class="mock-row"><span class="k">Subject</span><span class="v">【測試-緊急】下週三...</span></div>
            <div class="mock-row"><span class="k">Snippet</span><span class="v">前段文字預覽</span></div>
            <div class="mock-row"><span class="k">Full text body</span><span class="v">完整純文字內文 (fullTextBody)</span></div>
          </div>
        </div>
        <div class="copy-guide">📋 測試信 #1 主旨與內文複製處：<strong>線上互動講義 → 單元 1 第四節「事前準備」</strong>（對應 PDF p.4）</div>
        """,
    },
    # 09
    {
        "unit": "單元 1",
        "label": "09 Make 畫布 4 大工具列與單元 1 常見排錯",
        "kind": "standard",
        "role": "pitfall",
        "notes": "【1-5 排錯與檢核 5 分鐘｜講義 p.6–7】快速指出畫布 4 個必用按鈕，收斂巡堂常見 4 狀況。結尾口頭快問快答：「Limit 改成 5，後面 Gemini 會跑幾次？」（答：5 次，因為吐出 5 個 Bundle）。控時預案：授權卡住的學員單元 2 建表空檔由助教補齊。",
        "body": """
        <div class="slide-head">
          <div class="head-meta"><span class="unit-tag">UNIT 01 · 1-5 TOOLBAR &amp; DEBUG</span><span class="role-badge rb-pitfall">工具與排錯</span></div>
          <h2>Make 畫布 4 大必用按鈕 ＋ 單元 1 現場常見排錯</h2>
        </div>
        <div class="cards-4 tight-cards">
          <div class="tool-card"><div class="tc-icon">▶</div><h4>Run once</h4><p>左下角手動測跑一次（開發除錯最常用）</p></div>
          <div class="tool-card"><div class="tc-icon">💾</div><h4>Save（Ctrl+S）</h4><p>Make <strong>不會自動存檔</strong>，改完設定務必按</p></div>
          <div class="tool-card"><div class="tc-icon">🪄</div><h4>Auto-align</h4><p>底部工具列魔杖，一鍵自動對齊所有圓球</p></div>
          <div class="tool-card"><div class="tc-icon">1</div><h4>白色數字氣泡</h4><p>點圓球右上角檢視 Input 與 Output 資料</p></div>
        </div>
        <table class="deck-table compact">
          <thead><tr><th style="width:28%;">遇到的狀況</th><th style="width:32%;">常見原因</th><th style="width:40%;">立即解決方式</th></tr></thead>
          <tbody>
            <tr><td><strong>氣泡點開 Output 是空的</strong></td><td><code>Criteria</code> 誤選 <code>Only unread</code>、選錯資料夾或主旨漏打「測試」</td><td>確認 <code>Folder=INBOX</code>、<code>Criteria=All messages</code>、測試信主旨含 <code>測試</code></td></tr>
            <tr><td><strong>抓到純圖廣告信（內文空）</strong></td><td>最新一封是 EDM 或忘記開進階設定填主旨關鍵字</td><td>展開 <code>Show advanced settings</code> → <code>Subject</code> 填入 <code>測試</code></td></tr>
            <tr><td><strong>紅字 <code>401 / 403</code></strong></td><td>個人 Gmail 權限漏勾，或 6 個月授權憑證過期</td><td>左側 <code>Credentials → Connections</code> 點 <code>Reauthorize</code> 並勾選全部權限</td></tr>
            <tr><td><strong>重新整理後模組全不見</strong></td><td>忘記按底部 💾 Save 存檔</td><td>養成每完成一顆球就按 <code>Ctrl+S / Cmd+S</code> 的習慣</td></tr>
          </tbody>
        </table>
        """,
    },

    # ================= UNIT 2 =================
    # 10
    {
        "unit": "單元 2",
        "label": "10 單元 2：資料契約與欄位設計",
        "kind": "section",
        "role": "",
        "notes": "【0:45–1:30 單元 2，45 分鐘｜講義 p.8–15】目標：先定「表格要記什麼」與「AI 要回傳哪 8 欄」，再進 AI Studio 測通純 JSON 提示詞，單元 3 接模組就能照表對應。",
        "body": """
        <div class="section-layout">
          <div class="sec-meta">UNIT 02 · 0:45 – 1:30（45 分鐘）</div>
          <h1 class="sec-title">資料契約與欄位設計</h1>
          <p class="sec-lead">先定「資料契約」，再接模組：明確約定欄位與格式，讓 AI 穩定交出軟體讀得懂的制式表單。</p>
          <div class="sec-goals">
            <div class="goal-item"><span>01</span>3 分鐘看懂 JSON 外觀規則與 LLM 常犯的 3 大格式地雷</div>
            <div class="goal-item"><span>02</span>建立「原始事實直連、AI 只做判斷整理」的 8 欄位契約與 11 欄總表</div>
            <div class="goal-item"><span>03</span>在 AI Studio 用 <code>Gemini 3.5 Flash Lite</code> 實測 3 封測試信並通過 4 點驗收</div>
          </div>
        </div>
        """,
    },
    # 11
    {
        "unit": "單元 2",
        "label": "11 為何先定資料契約？JSON 4 規則與 LLM 地雷",
        "kind": "standard",
        "role": "concept",
        "notes": "【2-1 講解 5 分鐘｜講義 p.8–9】用「制式快遞單」比喻資料契約。務必安撫學員：大家不需要自己手寫 JSON，JSON 是給 AI 寫的；看懂這 4 條規則與 3 大地雷是為了當「驗收主管」監督 AI 輸出。",
        "body": """
        <div class="slide-head">
          <div class="head-meta"><span class="unit-tag">UNIT 02 · 2-1 DATA CONTRACT &amp; JSON</span><span class="role-badge rb-concept">觀念基礎</span></div>
          <h2>先定「制式快遞單」：JSON 4 規則與 LLM 3 大地雷</h2>
        </div>
        <div class="split-2">
          <div class="panel-card">
            <h3>JSON 4 個外觀規則（AI 負責寫，你負責看懂）</h3>
            <ol class="clean-list">
              <li><strong>頭尾大括號 <code>{</code> 與 <code>}</code></strong>：代表一份完整的制式表單。</li>
              <li><strong>每行 <code>"英文欄名": 內容</code></strong>：左邊名稱用英文雙引號，中間用英文冒號 <code>:</code>。</li>
              <li><strong>行間用英文逗號 <code>,</code></strong>：<strong>最後一行絕對不能加逗號</strong>。</li>
              <li><strong>本課只用兩種型別</strong>：文字用 <code>"..."</code>（無內容留 <code>""</code>）；開關只填 <code>true</code> / <code>false</code> <strong>絕不加引號</strong>。</li>
            </ol>
            <div class="code-compare ok" style="margin-top:16px;">
              <div class="cc-label">✅ 合格純 JSON 範例（注意空欄位留 ""、尾行無逗號）</div>
              <pre>{
  "need_notify": true,
  "category": "緊急處理",
  "notify_body": ""
}</pre>
            </div>
          </div>
          <div class="panel-card">
            <h3>驗收主管必抓：LLM 常犯的 3 大格式地雷</h3>
            <table class="deck-table compact">
              <thead><tr><th>檢查項目</th><th>✅ 合格輸出</th><th>❌ LLM 常犯地雷</th></tr></thead>
              <tbody>
                <tr><td><strong>1. 開關值</strong></td><td><code>"need_notify": true</code></td><td><code>"true"</code> 或 <code>"是"</code><br><small>變文字，Filter 會失敗</small></td></tr>
                <tr><td><strong>2. 留空欄位</strong></td><td><code>"notify_body": ""</code></td><td>整行直接刪掉<br><small>後段會找不到欄位</small></td></tr>
                <tr><td><strong>3. 符號與外框</strong></td><td>純 <code>{ ... }</code> 半形符號</td><td>偷包 <code>```json</code> 或中文全形引號 <code>“”</code></td></tr>
              </tbody>
            </table>
            <div class="mini-check" style="margin-top:18px;">為什麼先定契約？Make 看不懂每次換說法的自然語言，必須鎖死固定欄名與格式。</div>
          </div>
        </div>
        """,
    },
    # 12
    {
        "unit": "單元 2",
        "label": "12 分工原則與 8 欄位 AI 資料契約",
        "kind": "standard",
        "role": "concept",
        "notes": "【2-2 講解 8 分鐘｜講義 p.9–10】強調分工原則：原始事實（寄件人、主旨、ID）直接拿 #1 Gmail 原值，省額度也不會抄錯。帶看這 8 個 AI 欄位分成三區（2 開關＋4 情報＋2 動作文案）以及各自給哪個工具用。",
        "body": """
        <div class="slide-head">
          <div class="head-meta"><span class="unit-tag">UNIT 02 · 2-2 8-FIELD SCHEMA</span><span class="role-badge rb-concept">欄位契約</span></div>
          <h2>基本分工原則：系統原值直連 ＋ AI 產出 8 欄位契約</h2>
        </div>
        <div class="callout-bar violet" style="margin-bottom:22px; padding:16px 26px;">
          <strong>原始事實直接從 <code>#1 Gmail</code> 取用（不叫 AI 重抄，100% 準確又省 Token）：</strong>
          <span>寄件人姓名（<code>fromName</code>）、寄件人信箱（<code>fromEmail</code>）、信件主旨（<code>subject</code>）、信件代碼（<code>id</code>）、處理時間（<code>{{now}}</code>）。</span>
        </div>
        <table class="deck-table compact">
          <thead>
            <tr><th style="width:16%;">功能分區</th><th style="width:18%;">JSON Key</th><th style="width:12%;">型別</th><th style="width:32%;">AI 允許填寫的內容</th><th style="width:22%;">後段使用者</th></tr>
          </thead>
          <tbody>
            <tr class="row-t"><td><strong>一、控制開關</strong><br><small>（決定動作）</small></td><td><code>need_notify</code><br><code>need_doc</code></td><td>布林<br><code>true/false</code></td><td>緊急通報開關（24h 內急件／改期）<br>正式歸檔開關（決議／會議紀錄／辦法）</td><td>路線 2 Gmail Filter<br>路線 3 Docs Filter</td></tr>
            <tr class="row-v"><td><strong>二、情報欄位</strong><br><small>（必寫總表）</small></td><td><code>category</code><br><code>priority</code><br><code>summary</code><br><code>next_action</code></td><td>文字<br><code>string</code></td><td>4 選 1：<code>緊急處理</code> / <code>需回覆</code> / <code>資訊歸檔</code> / <code>忽略</code><br>3 選 1：<code>高</code> / <code>中</code> / <code>低</code><br>50 字內摘要；下一步建議（無則填 <code>無須處理</code>）</td><td>Sheets D 欄：分類<br>Sheets E 欄：優先度<br>Sheets F / G 欄</td></tr>
            <tr><td><strong>三、動作文案</strong><br><small>（工具正文）</small></td><td><code>notify_body</code><br><code>doc_content</code></td><td>文字<br><code>string</code></td><td>80 字內緊急通報內文（不通報必填 <code>""</code>）<br>條列式歸檔正文含 <code>\n</code>（不歸檔必填 <code>""</code>）</td><td><code>#6</code> Gmail 內文<br><code>#7</code> Docs 文件內容</td></tr>
          </tbody>
        </table>
        """,
    },
    # 13
    {
        "unit": "單元 2",
        "label": "13 實作 1：建立 Google Sheets 11 欄追蹤總表",
        "kind": "standard",
        "role": "handson",
        "notes": "【2-3 實作 10 分鐘｜講義 p.10–11】提供兩條路：推薦直接用線上講義「一鍵建立副本（/copy）」最省時且同時建好信件紀錄＋報修紀錄雙分頁（記得刪掉檔名前「副本」兩字）；想手建的同學去 sheets.new，提醒「單點一下 A1 不要雙擊」才不會全擠在 A1。",
        "body": """
        <div class="slide-head">
          <div class="head-meta"><span class="unit-tag">UNIT 02 · 2-3 HANDS-ON 1（10 分鐘）</span><span class="role-badge rb-handson">實作看板</span></div>
          <h2>動手做 1：建立 <code>01_行政信件追蹤總表</code>（<code>信件紀錄</code> 11 欄）</h2>
        </div>
        <div class="split-60-40">
          <div class="panel-card compact-pad">
            <h3>兩種建表通道（擇一完成即可）</h3>
            <div class="role-box teal-soft">
              <div class="role-title">✅ 快速通道（推薦）：一鍵建立標準副本</div>
              <p>到線上講義點「<strong>複製總表範本</strong>」→ 按「建立副本」→ <strong>把左上角檔名前方的「副本」二字刪掉</strong>，保留 <code>01_行政信件追蹤總表</code>（已內含 <code>信件紀錄</code> 11 欄＋下午 <code>報修紀錄</code> 12 欄）。</p>
            </div>
            <div class="role-box violet-soft">
              <div class="role-title">🛠️ 手刻通道（練基本功）：<code>sheets.new</code> 4 步驟</div>
              <p>1. 開 <code>sheets.new</code> 改檔名 <code>01_行政信件追蹤總表</code><br>2. 左下角工作表改名 <code>信件紀錄</code><br>3. 複製講義 11 欄表頭 → <strong>只點一下 <code>A1</code>（不可雙擊）</strong>按貼上</p>
            </div>
          </div>
          <div class="panel-card compact-pad">
            <h3>Make 試算表「三大地雷」</h3>
            <ul class="clean-list" style="margin-bottom:16px;">
              <li><strong>表頭必放第 1 列</strong>（A1:K1），上方不可加標題列。</li>
              <li><strong>不可合併儲存格</strong>，每格保持獨立。</li>
              <li><strong>接完勿任意改表頭或刪欄</strong>，以免寫入錯位。</li>
            </ul>
            <div class="mini-check"><strong>11 欄分工預告（A–K）</strong><br>A <code>now</code>｜B/C/J Gmail 原值｜D–I AI 欄位｜<strong>K 欄留空給人工備註</strong></div>
          </div>
        </div>
        <div class="copy-guide">📋 一鍵複製副本連結與 A1:K1 表頭：<strong>線上互動講義 → 頂部「複製總表範本」或單元 2 第三節</strong>（對應 PDF p.10–11）</div>
        """,
    },
    # 14
    {
        "unit": "單元 2",
        "label": "14 實作 2：AI Studio 調校與 3 封標準測試信",
        "kind": "standard",
        "role": "handson",
        "notes": "【2-4 實作 17 分鐘｜講義 p.11–14】說明為何用 AI Studio：它是工程調校台，可把 System Instructions 與信件分開並壓低 Temperature=0.1。課堂必測 #1 與 #3（時間夠再測 #2）。提醒「測下一封前點小垃圾桶刪舊對話」，不必重貼 System Instructions。",
        "body": """
        <div class="slide-head">
          <div class="head-meta"><span class="unit-tag">UNIT 02 · 2-4 HANDS-ON 2（17 分鐘）</span><span class="role-badge rb-handson">實作看板</span></div>
          <h2>動手做 2：Google AI Studio 實測 3 封標準測試信</h2>
        </div>
        <div class="config-strip">
          <span>Model：<strong>Gemini 3.5 Flash Lite</strong>（備援 <code>3.1</code> / <code>Flash-Lite Latest</code>）</span>
          <span>Temperature：<strong>0.1</strong>（低發散・穩格式）</span>
          <span>規則貼在上方 <strong>System Instructions</strong></span>
        </div>
        <div class="cards-3" style="margin-bottom:18px;">
          <div class="test-card tc-red">
            <div class="tc-head">測試信 #1（必測）｜緊急＋需歸檔</div>
            <h4>【測試-緊急】下週三簡報會議改期</h4>
            <p>林小明通知改期至下週二 14:00，今日 17:00 前確認會議室與預算表。</p>
            <div class="tc-flags">
              <span class="flag on">need_notify: true</span>
              <span class="flag on">need_doc: true</span>
            </div>
          </div>
          <div class="test-card tc-violet">
            <div class="tc-head">測試信 #2（選測）｜一般歸檔信</div>
            <h4>【測試-會議紀錄】11 月行政月會決議</h4>
            <p>陳小美寄發月會決議與新辦法，無需立即回覆，留存備查。</p>
            <div class="tc-flags">
              <span class="flag off">need_notify: false（notify_body: ""）</span>
              <span class="flag on">need_doc: true</span>
            </div>
          </div>
          <div class="test-card tc-gray">
            <div class="tc-head">測試信 #3（必測）｜廣告雜訊信</div>
            <h4>【測試-優惠】年底文具團購全館 8 折</h4>
            <p>快樂文具商城促銷活動，不通報、不建檔，僅留總表紀錄。</p>
            <div class="tc-flags">
              <span class="flag off">need_notify: false（notify_body: ""）</span>
              <span class="flag off">need_doc: false（doc_content: ""）</span>
            </div>
          </div>
        </div>
        <div class="copy-guide">📋 換封實測技巧：<strong>刪除上一則對話（垃圾桶）</strong>保留設定不重貼｜系統提示詞與測試信在<strong>線上講義 單元 2 第四節</strong>（PDF p.12–14）</div>
        """,
    },
    # 15
    {
        "unit": "單元 2",
        "label": "15 肉眼 4 點檢查法與單元 2 收尾排錯",
        "kind": "standard",
        "role": "checkpoint",
        "notes": "【2-4/2-5 驗收與排錯 5 分鐘｜講義 p.14–15】帶全班用「肉眼 4 點檢查法」檢查 AI Studio 輸出，順便指一下右側 Structured output 開關預告雙重保險。重要收尾：提醒「AI Studio 分頁絕對不要關」，單元 3 馬上要拿 API Key 與複製提示詞！休息 10 分鐘。",
        "body": """
        <div class="slide-head">
          <div class="head-meta"><span class="unit-tag">UNIT 02 · 2-5 CHECKPOINT</span><span class="role-badge rb-checkpoint">驗收把關</span></div>
          <h2>當 AI 的驗收主管：肉眼 4 點檢查法 ＋ 常見排錯</h2>
        </div>
        <div class="split-60-40">
          <table class="deck-table compact">
            <thead><tr><th style="width:24%;">檢查點</th><th style="width:38%;">✅ 過關長這樣</th><th style="width:38%;">❌ 不及格長這樣</th></tr></thead>
            <tbody>
              <tr><td><strong>1. 頭尾乾淨</strong></td><td>首字是 <code>{</code>、尾字是 <code>}</code></td><td>多出 <code>```json</code> 或客套話</td></tr>
              <tr><td><strong>2. 數一數數量</strong></td><td>剛好 <strong>8 個欄位</strong>，鍵名一字不差</td><td>偷刪空欄位變 6 個或自增第 9 欄</td></tr>
              <tr><td><strong>3. 開關無引號</strong></td><td><code>true</code> / <code>false</code> 無引號</td><td><code>"true"</code> / <code>"false"</code> 被包引號</td></tr>
              <tr><td><strong>4. 選項在名單內</strong></td><td>落在規定的 4 分類、3 優先度內</td><td>自創詞如 <code>"非常緊急"</code>、<code>"廣告信"</code></td></tr>
            </tbody>
          </table>
          <div class="panel-card compact-pad">
            <h3>現場常見排錯（30 秒排查）</h3>
            <ul class="clean-list" style="margin-bottom:16px;">
              <li><strong>貼表頭全擠在 A1</strong>：按 <code>Ctrl+Z</code> 復原，改<strong>只點一下 A1</strong> 再貼（或改用 <code>/copy</code> 副本）。</li>
              <li><strong>仍包 <code>```json</code></strong>：確認貼在上方 <code>System Instructions</code>、<code>Temp=0.1</code>（可試開右側 <code>Structured output</code>）。</li>
              <li><strong>第 2 封混到第 1 封內容</strong>：刪除上一則對話再跑。</li>
            </ul>
            <div class="callout-bar violet" style="padding:14px 18px; font-size:20px;">
              <strong>重要提醒：留著 AI Studio 分頁不要關</strong>
              <span>中場休息 10 分鐘後，單元 3 會直接從這裡取 API Key 與提示詞。</span>
            </div>
          </div>
        </div>
        """,
    },

    # ================= UNIT 3 =================
    # 16
    {
        "unit": "單元 3",
        "label": "16 單元 3：實作範例流程（A 版）",
        "kind": "section",
        "role": "",
        "notes": "【1:30–3:00 單元 3，90 分鐘｜講義 p.16–26】上午最核心的實作！教學節奏核心：分段小驗收（接完 #2 測一次、#3 測一次、路線 1 測一次），絕對不要 7 顆球全接完才按 Run。",
        "body": """
        <div class="section-layout">
          <div class="sec-meta">UNIT 03 · 1:30 – 3:00（90 分鐘）</div>
          <h1 class="sec-title">實作範例流程（A 版）</h1>
          <p class="sec-lead">一步步拼出 7 顆球「行政信件處理中樞」，完成三路分流驗收並匯出第 1 份標準母版。</p>
          <div class="sec-goals">
            <div class="goal-item"><span>01</span>接上大腦 <code>#2 Gemini</code>（JSON 模式）與拆箱員 <code>#3 Parse JSON</code></div>
            <div class="goal-item"><span>02</span>鋪設 <code>#4 Router</code> 三路分流（Sheets 必寫／Gmail 通報／Docs 建檔）</div>
            <div class="goal-item"><span>03</span>3 封測試信實戰驗收 ＋ 匯出 <code>01_行政信件處理中樞_母版.blueprint.json</code></div>
          </div>
        </div>
        """,
    },
    # 17
    {
        "unit": "單元 3",
        "label": "17 A 版 7 顆球全貌地圖與動手前 2 個習慣",
        "kind": "standard",
        "role": "concept",
        "notes": "【3-1 開工前 5 分鐘｜講義 p.16】先讓學員記住 #1 到 #7 的編號對應。開工前念一次 2 個保命習慣：1. 凡是看到點選標籤，不要手打 {{}}；2. 每接完測通一顆就按 Ctrl+S / Cmd+S。",
        "body": """
        <div class="slide-head">
          <div class="head-meta"><span class="unit-tag">UNIT 03 · 3-1 BLUEPRINT A MAP</span><span class="role-badge rb-concept">全景地圖</span></div>
          <h2>全貌預覽：<code>01_行政信件處理中樞</code> 7 顆球標準架構</h2>
        </div>
        <div class="arch-canvas" style="padding:32px 40px; gap:28px; margin-bottom:22px;">
          <div class="arch-main-chain">
            <div class="mod-node n-gmail"><span>#1</span><strong>Gmail</strong><small>Search emails<br>Limit=1, Subject=測試</small></div>
            <div class="arch-line"></div>
            <div class="mod-node n-ai"><span>#2</span><strong>Gemini AI</strong><small>3.5 Flash Lite<br>JSON Mode, T=0.1</small></div>
            <div class="arch-line"></div>
            <div class="mod-node n-json"><span>#3</span><strong>Parse JSON</strong><small>拆箱 8 欄位<br>變獨立彩色標籤</small></div>
            <div class="arch-line"></div>
            <div class="mod-node n-router"><span>#4</span><strong>Router</strong><small>三路分流<br>逐條獨立檢查</small></div>
          </div>
          <div class="arch-branches">
            <div class="branch-row">
              <div class="filter-pill f-all">路線 1｜無 Filter（一律寫入）</div>
              <div class="arch-line short"></div>
              <div class="mod-node wide n-sheets"><span>#5</span><strong>Google Sheets: Add a Row</strong><small>寫入 <code>信件紀錄</code> A–K 欄</small></div>
            </div>
            <div class="branch-row">
              <div class="filter-pill f-warn">路線 2｜Filter：<code>need_notify = true</code></div>
              <div class="arch-line short"></div>
              <div class="mod-node wide n-gmail"><span>#6</span><strong>Gmail: Send an Email</strong><small>寄出【緊急通報】通知信</small></div>
            </div>
            <div class="branch-row">
              <div class="filter-pill f-teal">路線 3｜Filter：<code>need_doc = true</code></div>
              <div class="arch-line short"></div>
              <div class="mod-node wide n-docs"><span>#7</span><strong>Google Docs: Create a Doc</strong><small>建立【信件歸檔】正式文件</small></div>
            </div>
          </div>
        </div>
        <div class="compare-strip">
          <div><strong>習慣 1｜一律點選彩色藥丸</strong>：不要用鍵盤手打 <code>{{1.subject}}</code>，務必從右側跳出面板用滑鼠點選。</div>
          <div><strong>習慣 2｜接一顆、測一次、存一次</strong>：每顆球驗收成功就按 <code>Ctrl+S / Cmd+S</code>，卡關當下馬上抓到。</div>
        </div>
        """,
    },
    # 18
    {
        "unit": "單元 3",
        "label": "18 接上大腦：#2 Google Gemini AI 設定看板",
        "kind": "standard",
        "role": "handson",
        "notes": "【3-2 實作 20 分鐘｜講義 p.17–18】先帶去 AI Studio 拿 API Key（提醒勿外流），再回 Make 點 #1 右側 + 加入 Google Gemini AI → Generate a response。盯緊兩大必踩坑：1. Parts 必先選 Message Type = Text；2. 開啟 Show advanced settings 設 Response Format = JSON。",
        "body": """
        <div class="slide-head">
          <div class="head-meta"><span class="unit-tag">UNIT 03 · 3-2 HANDS-ON（20 分鐘）</span><span class="role-badge rb-handson">實作看板</span></div>
          <h2>接上大腦：<code>#2 Google Gemini AI: Generate a response</code></h2>
        </div>
        <div class="split-60-40">
          <div class="panel-card compact-pad">
            <h3>逐欄設定表（開最下方 <code>Show advanced settings</code>）</h3>
            <table class="deck-table compact">
              <thead><tr><th style="width:32%;">畫面欄位</th><th>設定值與注意事項</th></tr></thead>
              <tbody>
                <tr><td><strong>Connection</strong></td><td>AI Studio 左側 <code>Get API key → Create</code> 複製 <code>AIza...</code> 貼入（全課只建一次）</td></tr>
                <tr><td><strong>AI Model</strong></td><td><code>Gemini 3.5 Flash Lite</code>（備援 <code>3.1 Flash Lite</code> / <code>Flash-Lite Latest</code>）</td></tr>
                <tr class="row-v"><td><strong>Messages → Parts</strong></td><td><code>Role = User</code> → <strong>先選 <code>Message Type = Text</code></strong> → 展開 <code>Text</code> 放入右側範例</td></tr>
                <tr><td><strong>System Instructions</strong></td><td><code>Prompts → + Add item → Value</code> 完整貼入單元 2 的 8 欄位系統提示詞</td></tr>
                <tr class="row-t"><td><strong>Generation config</strong></td><td><code>Temperature = 0.1</code>、<strong><code>Response Format = JSON</code></strong>（其餘進階格留空勿動）</td></tr>
              </tbody>
            </table>
          </div>
          <div class="panel-card compact-pad">
            <h3><code>Messages → Parts → Text</code> 填入對照</h3>
            <div class="code-compare ok" style="margin-bottom:14px;">
              <div class="cc-label">把中文字刪掉，改點右側 #1 藍色藥丸標籤</div>
              <pre>請分析以下信件並輸出純 JSON：
寄件人：[1. From (name)] &lt;[1. From (email)]&gt;
主旨：[1. Subject]
內文：
[1. Full text body]</pre>
            </div>
            <div class="mini-check"><strong>階段小驗收（接完先測！）</strong><br><code>Ctrl+S</code> → <code>▶ Run once</code> → 點 <code>#2</code> 白色氣泡 <code>1</code> → 展開 <code>Output → Candidates → 1 → Content → Parts → 1 → Text</code>，看到純 <code>{...}</code> 文字即過關。</div>
          </div>
        </div>
        <div class="copy-guide">📋 User Message 範本與系統提示詞複製處：<strong>線上互動講義 → 單元 3 第二節／單元 2 第四節</strong>（PDF p.17–18）</div>
        """,
    },
    # 19
    {
        "unit": "單元 3",
        "label": "19 拆箱員：#3 JSON: Parse JSON 設定看板",
        "kind": "standard",
        "role": "handson",
        "notes": "【3-3 實作 15 分鐘｜講義 p.18–19】講清楚為何不能省略 #3：沒有拆箱員，後面試算表只看得到一整團 Text 看不到 8 格欄位。帶點 Data structure → Add → Generator 貼範例 JSON，以及正確展開 Candidates[] → Content → Parts[] → Text。",
        "body": """
        <div class="slide-head">
          <div class="head-meta"><span class="unit-tag">UNIT 03 · 3-3 HANDS-ON（15 分鐘）</span><span class="role-badge rb-handson">實作看板</span></div>
          <h2>把純文字拆成 8 個欄位：<code>#3 JSON: Parse JSON</code></h2>
        </div>
        <div class="split-2">
          <div class="panel-card">
            <h3>3 步設定拆箱員（點 <code>#2</code> 右側 <code>+</code> 搜尋 <code>JSON</code>）</h3>
            <div class="kit-item"><span>1</span><div><strong>建立 Data structure</strong><p>點 <code>Add</code> → 命名 <code>行政信件AI輸出結構</code> → 點中間 <strong><code>Generator</code></strong>（<code>Content type = JSON</code>）。</p></div></div>
            <div class="kit-item"><span>2</span><div><strong>貼入 8 欄位範例 JSON（Sample data）</strong><p>按 <code>Save</code> 自動產生 8 個欄位（確認 <code>need_notify</code> / <code>need_doc</code> 為 <code>Boolean</code>，其餘為 <code>Text</code>）→ 再按 <code>Save</code>。</p></div></div>
            <div class="kit-item"><span>3</span><div><strong>指定 <code>JSON string</code> 來源</strong><p>展開 <code>#2 Google Gemini AI</code> → <strong><code>Candidates[] → Content → Parts[] → Text</code></strong>（舊版可直接點 <code>Result</code>）。</p></div></div>
          </div>
          <div class="panel-card dark-card">
            <h3>階段小驗收：拆箱前後氣泡對比</h3>
            <div class="before-after-box">
              <div class="ba-label">拆箱前（<code>#2 Gemini</code> 氣泡）</div>
              <p>只是一整段綁在一起的純文字 <code>"{\"need_notify\":true,...}"</code>，試算表無法逐格取用。</p>
            </div>
            <div class="before-after-box ok">
              <div class="ba-label">拆箱後（<code>#3 Parse JSON</code> 氣泡 Output → Bundle 1）</div>
              <p>整齊拆成 8 行獨立彩色標籤：<code>need_notify</code>、<code>need_doc</code>、<code>category</code>、<code>priority</code>、<code>summary</code>、<code>next_action</code>、<code>notify_body</code>、<code>doc_content</code>。</p>
            </div>
            <div class="dark-tip">按 <code>Ctrl+S</code> → <code>▶ Run once</code>，在 <code>#3</code> 氣泡看到 8 行獨立欄位才往下接 <code>#4 Router</code>！</div>
          </div>
        </div>
        <div class="copy-guide">📋 8 欄位 Sample data 複製處：<strong>線上互動講義 → 單元 3 第三節步驟 2</strong>（對應 PDF p.19）</div>
        """,
    },
    # 20
    {
        "unit": "單元 3",
        "label": "20 #4 Router 與路線 1：#5 Sheets 11 欄 Mapping",
        "kind": "standard",
        "role": "handson",
        "notes": "【3-4 步驟 1–2，15 分鐘｜講義 p.19–21】先放 #4 Flow Control: Router（不設 Filter），接上 #5 Google Sheets: Add a Row。強調 Table contains headers = Yes、Use column headers as IDs = No。做完路線 1 務必立刻按 Run once 驗證試算表第 2 列成功寫入，再接後兩路。",
        "body": """
        <div class="slide-head">
          <div class="head-meta"><span class="unit-tag">UNIT 03 · 3-4 ROUTE 1（15 分鐘）</span><span class="role-badge rb-handson">Mapping 速查看板</span></div>
          <h2><code>#4 Router</code> ＋ 路線 1 <code>#5 Google Sheets: Add a Row</code>（無 Filter）</h2>
        </div>
        <div class="config-strip" style="margin-bottom:18px; padding:12px 22px; font-size:20px;">
          <span>Spreadsheet：<strong>01_行政信件追蹤總表</strong></span>
          <span>Sheet Name：<strong>信件紀錄</strong></span>
          <span>Table contains headers：<strong>Yes</strong></span>
          <span>Use column headers as IDs：<strong>No</strong></span>
        </div>
        <div class="split-2">
          <table class="deck-table micro">
            <thead><tr><th style="width:28%;">總表欄位（A–F）</th><th>要點選的彩色標籤</th></tr></thead>
            <tbody>
              <tr><td><strong>A：處理時間</strong></td><td>面板上方「日曆/時鐘」分頁 → 綠標籤 <code>now</code></td></tr>
              <tr><td><strong>B：寄件人</strong></td><td><code>1. From (name)</code> 空一格 <code>&lt;</code> <code>1. From (email)</code> <code>&gt;</code></td></tr>
              <tr><td><strong>C：信件主旨</strong></td><td>藍標籤 <code>1. Subject</code></td></tr>
              <tr class="row-v"><td><strong>D：分類</strong></td><td>綠標籤 <code>3. category</code></td></tr>
              <tr class="row-v"><td><strong>E：優先度</strong></td><td>綠標籤 <code>3. priority</code></td></tr>
              <tr class="row-v"><td><strong>F：摘要</strong></td><td>綠標籤 <code>3. summary</code></td></tr>
            </tbody>
          </table>
          <div style="display:flex; flex-direction:column; gap:14px;">
            <table class="deck-table micro">
              <thead><tr><th style="width:28%;">總表欄位（G–K）</th><th>要點選的彩色標籤</th></tr></thead>
              <tbody>
                <tr class="row-v"><td><strong>G：建議下一步</strong></td><td>綠標籤 <code>3. next_action</code></td></tr>
                <tr class="row-t"><td><strong>H：需通報(AI判)</strong></td><td>綠標籤 <code>3. need_notify</code></td></tr>
                <tr class="row-t"><td><strong>I：需歸檔(AI判)</strong></td><td>綠標籤 <code>3. need_doc</code></td></tr>
                <tr><td><strong>J：原信直達連結</strong></td><td><code>https://mail.google.com/mail/u/0/#all/</code> ＋ <code>1. Message ID</code></td></tr>
                <tr><td><strong>K：人工覆核備註</strong></td><td><strong>留空</strong>（留給辦公室同仁手動填寫）</td></tr>
              </tbody>
            </table>
            <div class="mini-check" style="font-size:20px;"><strong>階段小驗收（必做！）</strong>：按 <code>Ctrl+S</code> → <code>▶ Run once</code>，切到 Google Sheets 確認第 2 列已自動寫入 A–J 欄（多帳號瀏覽器找不到原信時可將 <code>/u/0/</code> 改 <code>/u/1/</code>）。</div>
          </div>
        </div>
        """,
    },
    # 21
    {
        "unit": "單元 3",
        "label": "21 路線 2（#6 Gmail）與路線 3（#7 Google Docs）",
        "kind": "standard",
        "role": "handson",
        "notes": "【3-4 步驟 3–4，10 分鐘｜講義 p.21–23】先接完兩顆動作模組，下一頁再統一帶設兩條 Filter 警衛。提醒：1. #6 To 一律填自己信箱，Body type 維持預設 Collection of contents；2. 直接點一下 #4 Router 圓球就會長出第 3 條虛線；3. #7 記得先點 Add 完成 Google Docs 授權（權限全勾）。",
        "body": """
        <div class="slide-head">
          <div class="head-meta"><span class="unit-tag">UNIT 03 · 3-4 ROUTES 2 &amp; 3（10 分鐘）</span><span class="role-badge rb-handson">實作看板</span></div>
          <h2>接上後兩路：<code>#6 Gmail 緊急通報</code> ＋ <code>#7 Google Docs 正式歸檔</code></h2>
        </div>
        <div class="split-2">
          <div class="panel-card compact-pad">
            <div class="step-badge violet">路線 2｜#6 Gmail: Send an Email</div>
            <table class="deck-table micro">
              <tbody>
                <tr><td style="width:28%;"><strong>Connection</strong></td><td>沿用單元 1 個人 Gmail（免重連）</td></tr>
                <tr><td><strong>To</strong></td><td>點 <code>+ Add a recipient</code> 填<strong>自己信箱</strong>（勿填主管）</td></tr>
                <tr><td><strong>Subject</strong></td><td>手打 <code>【緊急通報】</code> ＋ 藍標籤 <code>1. Subject</code></td></tr>
                <tr class="row-v"><td><strong>Body type</strong></td><td>維持預設 <strong><code>Collection of contents</code></strong>（Gmail V4 無 Plain text）</td></tr>
                <tr><td><strong>Body contents → Text</strong></td><td>點 <code>+ Add item</code> 放入 <code>3. notify_body</code> ＋ 換行放原信連結 <code>.../u/0/#all/</code>＋<code>1. Message ID</code></td></tr>
              </tbody>
            </table>
          </div>
          <div class="panel-card compact-pad">
            <div class="step-badge teal">路線 3｜#7 Google Docs: Create a Document</div>
            <p class="lead-note" style="font-size:20px; padding:12px 16px; margin-bottom:14px;">如何長出第 3 條路？<strong>直接用滑鼠點一下畫布上的綠色 <code>#4 Router</code> 圓球</strong>即可。</p>
            <table class="deck-table micro">
              <tbody>
                <tr><td style="width:32%;"><strong>Connection</strong></td><td>點 <code>Add</code> → 登入個人 Gmail 授權（權限全勾）</td></tr>
                <tr><td><strong>Name</strong></td><td>手打 <code>【信件歸檔】</code> ＋ 藍標籤 <code>1. Subject</code></td></tr>
                <tr class="row-t"><td><strong>Content</strong></td><td>綠標籤 <code>3. doc_content</code>（<code>\n</code> 會自動換行）</td></tr>
                <tr><td><strong>Drive / Location</strong></td><td><code>My Drive</code> ／ 保持根目錄 <code>/</code>（Header/Footer 維持 <code>No</code>）</td></tr>
              </tbody>
            </table>
          </div>
        </div>
        <div class="copy-guide">📋 原信連結與 <code>#6</code> 內文組合複製處：<strong>線上互動講義 → 單元 3 第四節步驟 3–4</strong>（對應 PDF p.21–23）</div>
        """,
    },
    # 22
    {
        "unit": "單元 3",
        "label": "22 全課頭號地雷：#4 Router Filter 警衛設定",
        "kind": "standard",
        "role": "pitfall",
        "notes": "【3-4 Filter 設定 5 分鐘｜講義 p.22–23】全場手停一秒看螢幕！這裡是全課最容易踩的 1 號大地雷：Make 預設運算子是 Text operators，一定要往下滑找 Boolean operators → Equal to，右側點紫色分頁 true（全小寫無引號）。兩條設完按底部 🪄 Auto-align 與 Ctrl+S。",
        "body": """
        <div class="slide-head">
          <div class="head-meta"><span class="unit-tag">UNIT 03 · 3-4 FILTER PITFALL</span><span class="role-badge rb-pitfall">頭號避雷專頁</span></div>
          <h2>設警衛（Filter）：點虛線中央小扳手 <code>🔧 → Set up a filter</code></h2>
        </div>
        <div class="split-2" style="margin-bottom:20px;">
          <div class="panel-card compact-pad">
            <h3>路線 2 與路線 3 兩道 Filter 設定值</h3>
            <div class="role-box warn-soft">
              <div class="role-title">路線 2（#4 → #6 Gmail）｜Label：<code>需要緊急通報</code></div>
              <p>第 1 格：<code>3. need_notify</code><br>中間下拉：<strong><code>Boolean operators → Equal to</code></strong><br>第 3 格：<code>true</code>（紫色分頁 General functions → Keywords）</p>
            </div>
            <div class="role-box violet-soft">
              <div class="role-title">路線 3（#4 → #7 Docs）｜Label：<code>需要正式歸檔</code></div>
              <p>第 1 格：<code>3. need_doc</code><br>中間下拉：<strong><code>Boolean operators → Equal to</code></strong><br>第 3 格：<code>true</code>（無引號、全小寫）</p>
            </div>
          </div>
          <div class="vs-stack">
            <div class="zone-card safe">
              <div class="zone-head">✅ 正確設定（綠燈放行）</div>
              <ul style="padding:18px 26px 18px 46px; gap:10px; font-size:22px;">
                <li>運算子選 <strong><code>Boolean operators → Equal to</code></strong></li>
                <li>第 3 格比對值為 <strong><code>true</code></strong>（全小寫、無雙引號）</li>
              </ul>
            </div>
            <div class="zone-card danger">
              <div class="zone-head">❌ 常見錯誤（永遠擋住不執行）</div>
              <ul style="padding:18px 26px 18px 46px; gap:10px; font-size:22px;">
                <li>停在預設的 <code>Text operators → Equal to</code></li>
                <li>手打 <code>"true"</code>（多了雙引號）或 <code>True</code>（大寫 T）</li>
              </ul>
            </div>
          </div>
        </div>
        <div class="bottom-strip">兩條 Filter 設完後：點底部工具列 <strong>🪄（Auto-align）</strong>一鍵對齊 7 顆球 → 按 <strong><code>Ctrl+S / Cmd+S</code></strong> 存檔，準備 3 輪驗收！</div>
        """,
    },
    # 23
    {
        "unit": "單元 3",
        "label": "23 三封標準測試信實戰驗收與換信陷阱",
        "kind": "standard",
        "role": "checkpoint",
        "notes": "【3-5 實戰驗收 12 分鐘｜講義 p.23–25】按 Run 前先做 30 秒確認：#1 Subject = 測試（擋剛剛授權 Sheets/Docs 收到的安全快訊）。特別口頭提醒第 2 輪換信陷阱：第 1 輪 #6 寄出的【緊急通報】會排在收件匣第一封，必先寄出 #2 再 Run。控時預案：時間緊時學員必跑 #1 與 #2，#3 由講師投影示範。",
        "body": """
        <div class="slide-head">
          <div class="head-meta"><span class="unit-tag">UNIT 03 · 3-5 VERIFICATION（12 分鐘）</span><span class="role-badge rb-checkpoint">三輪實戰驗收</span></div>
          <h2>30 秒防干擾檢查 → 依序跑完 3 封標準測試信</h2>
        </div>
        <div class="callout-bar warn" style="margin-bottom:18px; padding:14px 24px; font-size:21px;">
          <strong>驗收前 2 個避雷提醒：</strong>
          <span>① 確認 <code>#1 Gmail</code> 進階設定 <code>Subject = 測試</code>（擋掉剛授權產生的 Google 安全快訊）；② 第 1 輪跑完會收到自己寄的 <code>【緊急通報】</code>，<strong>跑第 2、3 輪前必先寄出新測試信並確認排在收件匣第 1 封</strong>！</span>
        </div>
        <table class="deck-table compact" style="margin-bottom:18px;">
          <thead>
            <tr><th>輪次</th><th>最新寄出的測試信</th><th>路線 1 Sheets</th><th>路線 2 Gmail</th><th>路線 3 Docs</th></tr>
          </thead>
          <tbody>
            <tr><td><strong>第 1 輪</strong></td><td>測試信 #1（緊急改期）</td><td class="yes">✅ 寫入總表（高／雙 TRUE）</td><td class="yes">✅ 收到【緊急通報】</td><td class="yes">✅ 建立【信件歸檔】</td></tr>
            <tr><td><strong>第 2 輪</strong></td><td>測試信 #2（月會紀錄）</td><td class="yes">✅ 寫入總表（FALSE／TRUE）</td><td class="no">⛔ Filter 擋下不寄</td><td class="yes">✅ 建立【信件歸檔】</td></tr>
            <tr><td><strong>第 3 輪</strong></td><td>測試信 #3（文具廣告）</td><td class="yes">✅ 寫入總表（忽略／雙 FALSE）</td><td class="no">⛔ Filter 擋下不寄</td><td class="no">⛔ Filter 擋下不建</td></tr>
          </tbody>
        </table>
        <div class="compare-strip">
          <div><strong>為何總表 B 欄寄件人顯示自己？</strong><br>因為測試信是你寄給自己，且系統堅守「寄件人取 Gmail 原值」，屬正常現象。</div>
          <div><strong>怎樣算過關？</strong><br>✅ <strong>必一致</strong>：雙開關（亮哪幾路）、<code>category</code>、<code>priority</code>｜〰️ <strong>可略異</strong>：摘要與文案措辭。</div>
        </div>
        """,
    },
    # 24
    {
        "unit": "單元 3",
        "label": "24 匯出第 1 份標準母版 A 與單元 3 常見排錯",
        "kind": "standard",
        "role": "checkpoint",
        "notes": "【3-6 收尾 3 分鐘＋排錯 5 分鐘｜講義 p.25–26】午休前絕對不能省的動作：Ctrl+S 存檔 → 底部 ... → Export Blueprint → 改名 01_行政信件處理中樞_母版.blueprint.json 放桌面。未完成者午休直接從線上講義救援包下載母版 A 匯入，下午保證無縫接軌！",
        "body": """
        <div class="slide-head">
          <div class="head-meta"><span class="unit-tag">UNIT 03 · 3-6 EXPORT &amp; DEBUG</span><span class="role-badge rb-checkpoint">母版交付＋排錯</span></div>
          <h2>午休前必做：匯出第 1 份標準母版 A ＋ 常見卡點排錯</h2>
        </div>
        <div class="callout-bar violet" style="margin-bottom:20px;">
          <strong>3 分鐘存下標準母版（下午單元 4～6 全靠這份檔案！）</strong>
          <span>① 按 <code>Ctrl+S / Cmd+S</code> 存檔 → ② 點底部工具列 <code>... (More)</code> → <code>Export Blueprint</code> → ③ 到下載資料夾改名為 <strong><code>01_行政信件處理中樞_母版.blueprint.json</code></strong> 移至桌面。<em>（若未跑完，午休可從線上講義直接下載母版 A 救援包）</em></span>
        </div>
        <table class="deck-table micro">
          <thead><tr><th style="width:32%;">單元 3 常見卡點</th><th style="width:28%;">原因</th><th style="width:40%;">立即解決方式</th></tr></thead>
          <tbody>
            <tr><td><strong>Sheets 直接印出 <code>{{1.subject}}</code></strong></td><td>手打雙大括號</td><td>刪掉手打文字，改用滑鼠點選面板藍色藥丸標籤</td></tr>
            <tr><td><strong><code>#3</code> 紅字 <code>Unexpected token</code></strong></td><td><code>#2</code> 漏設 JSON 模式</td><td><code>#2</code> 展開 <code>Generation configurations</code> 選 <code>Response Format = JSON</code></td></tr>
            <tr><td><strong><code>need_notify=true</code> 仍被擋</strong></td><td>Filter 運算子或引號錯</td><td>改選 <code>Boolean operators → Equal to</code> ＋ 無引號小寫 <code>true</code></td></tr>
            <tr><td><strong><code>#5</code> 看不到 A–K 欄輸入框</strong></td><td>沒開表頭或選錯分頁</td><td>確認 <code>Table contains headers = Yes</code>，按旁邊重整小箭頭</td></tr>
            <tr><td><strong>第 2 輪抓到自己寄的【緊急通報】</strong></td><td>通報信排在收件匣最上方</td><td>重新寄出測試信 #2 給自己，確認在第一封再按 Run once</td></tr>
            <tr><td><strong><code>#6</code> 或 <code>#7</code> 出現 <code>403</code> 權限錯</strong></td><td>Google 授權漏勾權限框</td><td>左側 <code>Credentials → Connections → Reauthorize</code> 全部打勾</td></tr>
          </tbody>
        </table>
        """,
    },

    # ================= UNIT 4 =================
    # 25
    {
        "unit": "單元 4",
        "label": "25 單元 4：AI 協同設計",
        "kind": "section",
        "role": "",
        "notes": "【3:00–4:00 單元 4，60 分鐘｜講義 p.27–32】午休回來先確認人人桌面都有 01_行政信件處理中樞_母版.blueprint.json（沒有的立刻到線上講義救援包下載）。下午進入職場最高 CP 值的「母版驅動 × AI 改裝」階段。",
        "body": """
        <div class="section-layout">
          <div class="sec-meta">UNIT 04 · 3:00 – 4:00（60 分鐘）</div>
          <h1 class="sec-title">AI 協同設計</h1>
          <p class="sec-lead">學會「母版驅動設計法」：把跑通的藍圖與講義規則交給 LLM，10 分鐘拆解出可落地的改裝施工清單。</p>
          <div class="sec-goals">
            <div class="goal-item"><span>01</span>懂為何不能空手叫 AI 寫流程，掌握「三件套素材」與 4 條改裝紅線</div>
            <div class="goal-item"><span>02</span>全班統一將母版改裝規劃成「<code>02_內部報修派工中樞</code>」5 段式清單</div>
            <div class="goal-item"><span>03</span>用「4 大盲點檢核表」驗收 AI 規劃，帶走課後空白 5 格需求表</div>
          </div>
        </div>
        """,
    },
    # 26
    {
        "unit": "單元 4",
        "label": "26 為何不能空手叫 AI 寫流程？裝潢房子分工",
        "kind": "standard",
        "role": "concept",
        "notes": "【4-1 講解 8 分鐘｜講義 p.27】點出初學者痛點：空手叫 AI 寫 Make JSON 十次九次匯入失敗。用「裝潢房子」記住單元 3、4、5 的三階段分工：先列清單確認，再讓 AI 改 JSON。",
        "body": """
        <div class="slide-head">
          <div class="head-meta"><span class="unit-tag">UNIT 04 · 4-1 TEMPLATE-DRIVEN AI</span><span class="role-badge rb-concept">核心心法</span></div>
          <h2>為什麼不能空手叫 AI 寫流程？用「裝潢房子」記住三階段</h2>
        </div>
        <table class="deck-table compact" style="margin-bottom:24px;">
          <thead><tr><th style="width:18%;">做法比較</th><th style="width:40%;">❌ 空手叫 AI 憑空寫藍圖</th><th style="width:42%;">✅ 母版驅動法（本課核心做法）</th></tr></thead>
          <tbody>
            <tr><td><strong>AI 手上有什麼</strong></td><td>什麼都沒有，只能靠記憶猜測</td><td class="yes">已跑通的 <code>.blueprint.json</code> 母版 ＋ 講義紅線規則</td></tr>
            <tr><td><strong>產出品質</strong></td><td>常捏造舊模組名稱、錯誤參數與連線格式</td><td class="yes">保留 100% 合法骨架，專注改業務規則與欄位</td></tr>
            <tr><td><strong>匯入成功率</strong></td><td>極低（常見紅字無法讀取）</td><td class="yes">高（補綁個人連線後大多可直接執行）</td></tr>
          </tbody>
        </table>
        <div class="cards-3" style="margin-bottom:0;">
          <div class="route-card">
            <div class="rc-tag">單元 3（上午已完成）</div>
            <h3>🏠 蓋好標準樣品屋</h3>
            <p style="margin-bottom:0;">水電管線全通順的 <code>01_行政信件處理中樞_母版.blueprint.json</code>。</p>
          </div>
          <div class="route-card" style="border-color:var(--violet); background:#FAF8FF;">
            <div class="rc-tag">單元 4（現在）</div>
            <h3>📋 先列改裝施工清單</h3>
            <p style="margin-bottom:0;">拿原屋平面圖＋紅線＋新需求，請 AI 先開清單讓你審核確認。</p>
          </div>
          <div class="route-card">
            <div class="rc-tag">單元 5（下一堂）</div>
            <h3>🔧 動工改寫 JSON 跑通</h3>
            <p style="margin-bottom:0;">清單沒漏洞後，再請 AI 直接改寫藍圖檔，匯入 Make 體檢除錯。</p>
          </div>
        </div>
        """,
    },
    # 27
    {
        "unit": "單元 4",
        "label": "27 餵給 AI 的三件套素材與 4 條改裝紅線",
        "kind": "standard",
        "role": "concept",
        "notes": "【4-2 講解 7 分鐘｜講義 p.28】用手指數 1、2、3 強調三件套素材，並逐條講透右側 4 條改裝紅線，特別強調紅線 4「新增欄位必須 #2、#3、#5 三處同步連動」。",
        "body": """
        <div class="slide-head">
          <div class="head-meta"><span class="unit-tag">UNIT 04 · 4-2 INPUT KIT &amp; RED LINES</span><span class="role-badge rb-concept">素材與紅線</span></div>
          <h2>交給 AI 的「三件套素材」＋ 拴住 AI 的 4 條改裝紅線</h2>
        </div>
        <div class="split-2">
          <div class="panel-card">
            <h3>三件套素材（任何業務改裝都適用）</h3>
            <div class="kit-item"><span>1</span><div><strong>已跑通的標準母版檔</strong><p>上傳 <code>01_行政信件處理中樞_母版.blueprint.json</code>，定錨正確模組版本與 <code>#1</code>–<code>#7</code> 編號。</p></div></div>
            <div class="kit-item"><span>2</span><div><strong>講義裡的 4 條改裝紅線</strong><p>直接寫進提示詞約束 AI，防止 AI 亂加工具或破壞結構。</p></div></div>
            <div class="kit-item"><span>3</span><div><strong>白話寫的 3–5 句新需求</strong><p>講清楚「改做什麼事、分哪幾類、什麼算緊急、要多記哪 1 欄」。</p></div></div>
          </div>
          <div class="zone-card danger" style="border-color:#C4B5FD;">
            <div class="zone-head" style="background:var(--violet-soft); color:var(--violet-dark);">必寫進提示詞的 4 條改裝紅線</div>
            <ul style="font-size:22px; gap:14px;">
              <li><strong>紅線 1｜不動工具與連線</strong>：只沿用原 7 顆 Google 模組，禁加 Slack / LINE / Notion。</li>
              <li><strong>紅線 2｜分工不重抄</strong>：寄件人、主旨、信件 ID 照舊拿 <code>#1</code> 原值。</li>
              <li><strong>紅線 3｜型別與空值一致</strong>：開關維持英文布林 <code>true/false</code>；無動作留空字串 <code>""</code> 不可刪欄。</li>
              <li><strong>紅線 4｜新增欄位三處連動</strong>：只要新增欄位，必同時列出 <strong><code>#2 Gemini</code>、<code>#3 Parse JSON</code>、<code>#5 Sheets</code></strong> 同步改法。</li>
            </ul>
          </div>
        </div>
        """,
    },
    # 28
    {
        "unit": "單元 4",
        "label": "28 統一改裝題：02_內部報修派工中樞",
        "kind": "standard",
        "role": "concept",
        "notes": "【4-3 任務說明 5 分鐘｜講義 p.28】帶看這次改動的 5 個地方。特別點出架構彩蛋：因為上午把開關命名成通用的 need_notify 與 need_doc，換成報修場景後 #4 Router 兩條 Filter 一個字都不用改！",
        "body": """
        <div class="slide-head">
          <div class="head-meta"><span class="unit-tag">UNIT 04 · 4-3 CASE STUDY</span><span class="role-badge rb-concept">統一改裝題</span></div>
          <h2>跨場景改裝任務：從「行政信件」變身「<code>02_內部報修派工中樞</code>」</h2>
        </div>
        <table class="deck-table compact" style="margin-bottom:20px;">
          <thead>
            <tr><th style="width:22%;">改裝項目（5 處）</th><th style="width:34%;">原母版 A（01_行政信件）</th><th style="width:44%;">改裝目標（02_內部報修派工）</th></tr>
          </thead>
          <tbody>
            <tr><td><strong>7 顆球骨架與工具</strong></td><td>Gmail → Gemini → Parse → Router → 3 動作</td><td><strong>100% 沿用不動</strong>（零重新授權）</td></tr>
            <tr class="row-v"><td><strong>1. 分類 <code>category</code></strong></td><td>緊急處理／需回覆／資訊歸檔／忽略</td><td><code>設備報修</code>／<code>系統異常</code>／<code>帳號權限</code>／<code>一般詢問</code></td></tr>
            <tr><td><strong>2. 優先度 <code>priority</code></strong></td><td>高／中／低</td><td><code>緊急</code>／<code>普通</code>／<code>低</code></td></tr>
            <tr class="row-t"><td><strong>3. 新增第 9 欄位</strong></td><td>8 欄位契約（無地點欄）</td><td>新增 <strong><code>location_or_item</code></strong>（報修地點／項目；未提填 <code>"未註明"</code>）→ 放 Sheets <strong><code>L1</code> 防位移</strong></td></tr>
            <tr><td><strong>4. 雙開關新規則</strong></td><td>行政急件／正式決議歸檔</td><td><code>need_notify</code>：影響多人、斷網、急修、安全問題<br><code>need_doc</code>：需叫修、留紀錄、變更權限（純詢問為 false）</td></tr>
            <tr class="row-v"><td><strong>5. 輸出標題前綴</strong></td><td><code>【緊急通報】</code> ／ <code>【信件歸檔】</code></td><td><strong><code>【緊急派工】</code></strong> ／ <strong><code>【報修單】</code></strong></td></tr>
          </tbody>
        </table>
        <div class="callout-bar teal" style="padding:14px 24px; font-size:21px;">
          <strong>通用開關設計的省事優點：</strong><span>因為開關名稱固定為 <code>need_notify</code> 與 <code>need_doc</code>，改裝成全新業務後 <strong><code>#4 Router</code> 兩條 Filter 完全不用改</strong>！</span>
        </div>
        """,
    },
    # 29
    {
        "unit": "單元 4",
        "label": "29 課堂實作：上傳母版產出 5 段式施工清單",
        "kind": "standard",
        "role": "handson",
        "notes": "【4-3 帶練實作 20 分鐘｜講義 p.29–30】實機示範在網頁版 Gemini 或 AI Studio 開新對話、點 + 上傳母版（若瀏覽器選不到 .json，可用記事本全選貼在提示詞尾端）、貼入規劃提示詞並送出，帶全班一起核對右側 5 段式輸出。",
        "body": """
        <div class="slide-head">
          <div class="head-meta"><span class="unit-tag">UNIT 04 · 4-3 HANDS-ON（20 分鐘）</span><span class="role-badge rb-handson">實作看板</span></div>
          <h2>動手做：上傳母版請 Gemini 產出「5 段式改裝施工清單」</h2>
        </div>
        <div class="split-2">
          <div class="panel-card">
            <h3>操作 3 步驟</h3>
            <div class="kit-item"><span>1</span><div><strong>開啟全新對話</strong><p>進入 <code>gemini.google.com</code> 或 <code>aistudio.google.com</code>，務必開「新對話」避免舊話題干擾。</p></div></div>
            <div class="kit-item"><span>2</span><div><strong>點 <code>+</code> 上傳標準母版檔</strong><p>選擇桌面的 <code>01_行政信件處理中樞_母版.blueprint.json</code>。<br><small>※ 若選不到 <code>.json</code>：用記事本／文字編輯打開全選複製，貼在提示詞最尾端即可。</small></p></div></div>
            <div class="kit-item"><span>3</span><div><strong>貼上「母版改裝規劃提示詞」送出</strong><p>本輪要求<strong>先列清單、先不要吐完整 JSON 檔</strong>，等待 10–20 秒產出報告。</p></div></div>
          </div>
          <div class="panel-card dark-card">
            <h3>檢查 AI 是否交齊這 5 段施工清單</h3>
            <ol class="dark-steps" style="font-size:22px; gap:14px; margin-bottom:18px;">
              <li><strong>受影響模組對照表</strong>：叫得出 <code>#1</code>–<code>#7</code> 哪顆不動、哪顆改什麼</li>
              <li><strong>新版 9 欄位 JSON 契約</strong>：含新增 <code>location_or_item</code> 型別與允許值</li>
              <li><strong>Google Sheets 同步修改處</strong>：新增分頁與第 12 欄調整</li>
              <li><strong><code>#4 Router</code> Filter 評估</strong>：明確指出兩條 Filter 可沿用不改</li>
              <li><strong>3 封報修情境測試信</strong>：3 路全走／走 1+3／只走 1</li>
            </ol>
            <div class="dark-tip">這份回覆先別直接照單全收，下一頁用 4 大盲點表逐項驗收！</div>
          </div>
        </div>
        <div class="copy-guide">📋 「母版改裝規劃提示詞」一鍵複製處：<strong>線上互動講義 → 單元 4 第三節步驟 2</strong>（對應 PDF p.29–30）</div>
        """,
    },
    # 30
    {
        "unit": "單元 4",
        "label": "30 當 AI 的驗收主管：4 大規劃盲點與修正話術",
        "kind": "standard",
        "role": "pitfall",
        "notes": "【4-4 驗收練習 12 分鐘｜講義 p.30】請學員拿這張表檢查自己剛剛的 Gemini 回覆，抽點詢問有沒有誰的 AI 踩到地雷（最常踩盲點 2 漏提 #3 Parse JSON）。超重要提醒：驗收完後務必留著這個 Gemini 分頁不要關，單元 5 接續下令動工！",
        "body": """
        <div class="slide-head">
          <div class="head-meta"><span class="unit-tag">UNIT 04 · 4-4 REVIEW GATE（12 分鐘）</span><span class="role-badge rb-pitfall">驗收與避雷</span></div>
          <h2>動工前先審核 AI：4 大常見規劃盲點與修正話術</h2>
        </div>
        <table class="deck-table compact" style="margin-bottom:20px;">
          <thead><tr><th style="width:20%;">常見盲點</th><th style="width:36%;">❌ AI 容易犯的錯</th><th style="width:44%;">抓到時直接複製修正句回覆 AI</th></tr></thead>
          <tbody>
            <tr><td><strong>盲點 1<br>亂加新工具</strong></td><td>擅自建議加 Slack / LINE / Notion 或 IT 群組</td><td><code>請刪除所有原本母版沒有的工具，只保留原本的 7 顆模組。</code></td></tr>
            <tr class="row-v"><td><strong>盲點 2<br>漏連動更新</strong></td><td>改了 <code>#2</code> 加 <code>location_or_item</code>，卻漏提 <code>#3 Parse JSON</code> 與 <code>#5 Sheets</code></td><td><code>你新增了 location_or_item，請補充說明 #3 Parse JSON 與 #5 Google Sheets 要怎麼同步更新。</code></td></tr>
            <tr><td><strong>盲點 3<br>破壞資料契約</strong></td><td>開關寫成 <code>"是"/"否"</code>，或叫 AI 重抄寄件人與時間</td><td><code>寄件人與時間請維持系統原值不要重抄；開關請保持布林值 true/false。</code></td></tr>
            <tr class="row-t"><td><strong>盲點 4<br>一次改太大</strong></td><td>擅自加批次迴圈、Webhook 或自動回信給報修人</td><td><code>請先做最小改裝，不要增加迴圈或新路線，維持原本單筆 3 條路線即可。</code></td></tr>
          </tbody>
        </table>
        <div class="callout-bar violet">
          <strong>重要提醒：4 項都過關後，請保留這個 Gemini 對話分頁不要關閉！</strong>
          <span>下一堂（單元 5）會直接在同一個對話裡，叫 AI 照這份確認過的施工清單動工改寫 <code>.blueprint.json</code>。</span>
        </div>
        """,
    },
    # 31
    {
        "unit": "單元 4",
        "label": "31 課後自用工具箱：空白 5 格需求表與萬用提示詞",
        "kind": "standard",
        "role": "checkpoint",
        "notes": "【4-5 課後工具導覽 8 分鐘｜講義 p.31–32】強調這兩頁課堂不用填，是特地做給大家回單位套用自己業務（請假、採購詢價、活動報名、客訴）用的工具。快速核對 3 項自我檢核後進入單元 5。",
        "body": """
        <div class="slide-head">
          <div class="head-meta"><span class="unit-tag">UNIT 04 · 4-5 TAKE-HOME TOOLKIT</span><span class="role-badge rb-checkpoint">課後複製工具</span></div>
          <h2>回職場套用自己業務：只要填這「空白 5 格需求表」</h2>
        </div>
        <div class="split-60-40">
          <div class="panel-card compact-pad">
            <h3>工具 1｜空白工作流改裝需求表（課堂免填，課後直接用）</h3>
            <div class="kit-item" style="padding:12px 0;"><span>1</span><div><strong>流程名稱與處理信件</strong><p>例：客戶詢價自動分類中樞，處理官網表單轉寄信</p></div></div>
            <div class="kit-item" style="padding:12px 0;"><span>2</span><div><strong>分類清單（3–5 詞）與優先度</strong><p>例：大宗採購、一般報價、合作提案、廣告忽略／高、中、低</p></div></div>
            <div class="kit-item" style="padding:12px 0;"><span>3</span><div><strong>緊急通報條件（<code>need_notify</code>）＋ 主旨前綴</strong><p>例：預算超過 10 萬或今日截止／前綴 <code>【大單急件】</code></p></div></div>
            <div class="kit-item" style="padding:12px 0;"><span>4</span><div><strong>正式建檔條件（<code>need_doc</code>）＋ 檔名前綴</strong><p>例：所有正式詢價與合作提案／前綴 <code>【詢價單】</code></p></div></div>
            <div class="kit-item" style="padding:12px 0;"><span>5</span><div><strong>想多抓的 1–2 個新欄位（無則填「無」）</strong><p>例：<code>budget</code> 預算區間、<code>company_name</code> 公司名稱</p></div></div>
          </div>
          <div class="panel-card compact-pad">
            <h3>工具 2｜課後萬用提示詞用法</h3>
            <ol class="clean-list" style="margin-bottom:20px;">
              <li>打開 Gemini 上傳 <code>01_行政信件處理中樞_母版.blueprint.json</code>。</li>
              <li>從講義複製「課後萬用提示詞」，貼進你填好的 5 格需求表。</li>
              <li>用盲點表審核施工清單 → 接續單元 5 指令產出新版藍圖。</li>
            </ol>
            <div class="mini-check"><strong>單元 4 檢核清單（進入單元 5 前確認）</strong><br>☑ 已產出 02 報修 5 段施工清單<br>☑ 已核對 4 大盲點無漏改<br>☑ <strong>Gemini 對話分頁仍開著沒關</strong></div>
          </div>
        </div>
        """,
    },

    # ================= UNIT 5 =================
    # 32
    {
        "unit": "單元 5",
        "label": "32 單元 5：JSON 修改與除錯",
        "kind": "section",
        "role": "",
        "notes": "【4:00–5:00 單元 5，60 分鐘｜講義 p.33–41】本課最實用的一小時：先分清兩種 JSON 與 4 大病症，接著畫好藍圖紅線叫 AI 動工改寫，實作避雷存檔、匯入 3 步體檢、跑通 9 欄位報修派工，最後學會除錯 3 寶。",
        "body": """
        <div class="section-layout">
          <div class="sec-meta">UNIT 05 · 4:00 – 5:00（60 分鐘）</div>
          <h1 class="sec-title">JSON 修改與除錯</h1>
          <p class="sec-lead">雙層實戰：排除資料層 JSON 常見錯誤，並讓 LLM 安全改寫 <code>.blueprint.json</code> 匯入跑通。</p>
          <div class="sec-goals">
            <div class="goal-item"><span>01</span>分清「資料層 JSON」與「藍圖層 JSON」，學會 Make 紅字 3 步定位法</div>
            <div class="goal-item"><span>02</span>掌握資料層 4 大病症與藍圖安全區／禁區，用 AI 改出 <code>02_內部報修派工中樞</code></div>
            <div class="goal-item"><span>03</span>完成 Win/Mac 避雷存檔、匯入 3 步體檢跑通，並學會「除錯 3 寶貼回法」</div>
          </div>
        </div>
        """,
    },
    # 33
    {
        "unit": "單元 5",
        "label": "33 兩種 JSON 與 Make 紅字 3 步定位法",
        "kind": "standard",
        "role": "concept",
        "notes": "【5-1 講解 5 分鐘｜講義 p.33】用「開餐廳（菜色點單 vs. 廚房平面圖）」幫學員區分兩種 JSON。強調遇紅字不要緊張把整條流程刪掉重做，照右側 3 步定位法就能找到問題源頭。",
        "body": """
        <div class="slide-head">
          <div class="head-meta"><span class="unit-tag">UNIT 05 · 5-1 TWO KINDS OF JSON</span><span class="role-badge rb-concept">觀念區分</span></div>
          <h2>先分清「兩種 JSON」＋ Make 跳紅字「3 步定位法」</h2>
        </div>
        <div class="split-2">
          <div class="panel-card">
            <h3>用「開餐廳」分清今天遇到的兩種 JSON</h3>
            <div class="role-box violet-soft">
              <div class="role-title">① 資料層 JSON（菜色點單）</div>
              <p><strong>位置</strong>：<code>#2 Gemini</code> 吐給 <code>#3 Parse JSON</code> 的 8–9 行判斷結果。<br><strong>壞掉現象</strong>：畫布能按 Run，但跑到 <code>#3</code> 或 Filter 會冒紅字。</p>
            </div>
            <div class="role-box teal-soft">
              <div class="role-title">② 藍圖層 JSON（廚房平面圖）</div>
              <p><strong>位置</strong>：Make 匯出／匯入的整份 <code>.blueprint.json</code>（數百行）。<br><strong>壞掉現象</strong>：連 <code>Import Blueprint</code> 都會直接失敗或圓球錯亂。</p>
            </div>
          </div>
          <div class="panel-card dark-card">
            <h3>看到紅字驚嘆號別刪流程！先做「3 步定位法」</h3>
            <ol class="dark-steps">
              <li><strong>看哪一顆圓球亮紅字</strong>：問題通常就在這顆球本身，或<strong>它正前面那一顆</strong>（例 <code>#3</code> 出錯多半是 <code>#2</code> 格式錯）。</li>
              <li><strong>點「前一顆圓球」白色氣泡看 Output</strong>：確認上一棒交過來的資料乾淨且不為空。</li>
              <li><strong>點出錯球紅驚嘆號複製錯誤原文</strong>：看不懂英文沒關係，整段複製貼給 AI 翻譯指路。</li>
            </ol>
          </div>
        </div>
        """,
    },
    # 34
    {
        "unit": "單元 5",
        "label": "34 資料層 JSON 除錯：4 大病症與防呆口訣",
        "kind": "standard",
        "role": "pitfall",
        "notes": "【5-2 講解 8 分鐘｜講義 p.33–34】逐條說明 4 大病症，預告「病症 4」等一下匯入 02 藍圖會親身踩一遍再 30 秒修好。順便提醒底部純 HTML 通知信的 ifempty 保底公式。",
        "body": """
        <div class="slide-head">
          <div class="head-meta"><span class="unit-tag">UNIT 05 · 5-2 DATA LAYER DEBUG</span><span class="role-badge rb-pitfall">病症速查表</span></div>
          <h2>資料層 JSON 除錯：4 大常見病症與急救藥方</h2>
        </div>
        <table class="deck-table compact" style="margin-bottom:20px;">
          <thead><tr><th style="width:22%;">常見病症</th><th style="width:24%;">錯誤現象</th><th style="width:24%;">真正原因</th><th style="width:30%;">解決方法</th></tr></thead>
          <tbody>
            <tr><td><strong>1. 夾帶 Markdown</strong></td><td><code>#3</code> 紅字 <code>Unexpected token</code></td><td><code>#2</code> 頭尾多了 <code>```json</code> 或問候語</td><td><code>#2</code> 開 <code>Response Format = JSON</code></td></tr>
            <tr class="row-v"><td><strong>2. 開關加引號／中文</strong></td><td><code>#3</code> 沒錯，但路線 2/3 永遠被擋</td><td>AI 吐 <code>"true"</code> 或 <code>"是"</code> 變文字</td><td>提示詞禁引號；Filter 選 <code>Boolean → Equal to true</code></td></tr>
            <tr><td><strong>3. 欄名拼錯／刪空欄</strong></td><td>總表某格空白或抓不到值</td><td>鍵名打錯或無內容時偷刪整行</td><td>核對鍵名一致；規定無動作必填 <code>""</code></td></tr>
            <tr class="row-t"><td><strong>4. <code>#3</code> 結構未更新</strong></td><td><code>#5</code> 找不到新欄位標籤</td><td>只改 <code>#2</code> 提示詞，忘了教 <code>#3</code> 拆新欄</td><td>進 <code>#3</code> 重跑 <code>Generator</code> 貼新版範例 JSON</td></tr>
          </tbody>
        </table>
        <div class="callout-bar teal" style="padding:16px 26px; font-size:21px;">
          <strong>資料層防呆一句話：<code>#2</code> 選 <code>Response Format = JSON</code>、<code>#3</code> 加欄位重跑 <code>Generator</code>、開關不加引號。</strong>
          <span>職場彩蛋：若純 HTML 行銷／系統通知信導致 <code>fullTextBody</code> 為空，於 <code>#2</code> 內文改用 <code>ifempty(1.fullTextBody; 1.snippet)</code> 即可保底。</span>
        </div>
        """,
    },
    # 35
    {
        "unit": "單元 5",
        "label": "35 藍圖層改裝守則：安全區、禁區與手接區",
        "kind": "standard",
        "role": "concept",
        "notes": "【5-3 講解 7 分鐘｜講義 p.34–35】講清楚三區人機分工：AI 改文字量最大的提示詞與名稱前綴；絕對禁區一字不能碰；#3 udt 與 #5 分頁因為綁定個人帳號 ID，匯入後花 2 分鐘手動點選最穩。",
        "body": """
        <div class="slide-head">
          <div class="head-meta"><span class="unit-tag">UNIT 05 · 5-3 BLUEPRINT SAFETY</span><span class="role-badge rb-concept">安全紅線</span></div>
          <h2>叫 AI 改寫 <code>.blueprint.json</code> 的三區分工與 5 條安全紅線</h2>
        </div>
        <div class="split-2">
          <div class="zone-card safe">
            <div class="zone-head">✅ 安全可改區（交給 AI 改）＋ 🔧 匯入後手接最快</div>
            <ul>
              <li><strong>✅ Scenario 名稱（<code>name</code>）</strong>：如改為 <code>02_內部報修派工中樞</code></li>
              <li><strong>✅ <code>#2 Gemini</code> 系統提示詞</strong>：分類詞彙、新增 <code>location_or_item</code>、雙開關新規則</li>
              <li><strong>✅ <code>#6</code> 主旨前綴／<code>#7</code> 檔名前綴</strong>：改為 <code>【緊急派工】</code>、<code>【報修單】</code></li>
              <li><strong>🔧 匯入後花 2 分鐘手接（不叫 AI 猜帳號 ID）</strong>：<code>#3 Parse JSON</code> 9 欄結構（<code>udt</code>）與 <code>#5 Sheets</code> 切換 <code>報修紀錄</code> 分頁及補接 L 欄</li>
            </ul>
          </div>
          <div class="zone-card danger">
            <div class="zone-head">⛔ 絕對禁區（改錯會直接匯入失敗或斷線）</div>
            <ul>
              <li><strong><code>id</code>（編號 1–7）與 <code>routes</code> 結構</strong>：動到編號會讓所有 <code>{{1.xxx}}</code>、<code>{{3.xxx}}</code> 斷鏈</li>
              <li><strong><code>module</code> 程式代號與 <code>version</code></strong>：拼錯一個字母就無法匯入 Make</li>
              <li><strong><code>__IMTCONN__</code>（連線 ID）</strong>：不可硬塞他人 ID，匯入後選回自己帳號</li>
              <li><strong><code>metadata</code>（座標與 restore 介面）</strong>：破壞會導致畫面欄位消失</li>
              <li><strong>禁造新模組</strong>：嚴禁加塞原母版沒有的 App</li>
            </ul>
          </div>
        </div>
        """,
    },
    # 36
    {
        "unit": "單元 5",
        "label": "36 實作步驟 1–2：AI 改寫藍圖與 Win/Mac 存檔避雷",
        "kind": "standard",
        "role": "handson",
        "notes": "【5-4 步驟 1–2，8 分鐘｜講義 p.35–36】先在原 Gemini 對話貼動工提示詞（若免費網頁版截斷，3 備案：要求重出 / 改開 AI Studio / 下載線上救援包 02）。步驟 2 全場停一秒看螢幕：Windows 存檔類型必選「所有檔案 *.*」，Mac 必按 Shift+Cmd+T 轉純文字！",
        "body": """
        <div class="slide-head">
          <div class="head-meta"><span class="unit-tag">UNIT 05 · 5-4 STEPS 1–2（8 分鐘）</span><span class="role-badge rb-handson">實作＋存檔避雷</span></div>
          <h2>步驟 1–2：請 AI 動工改寫 → Win / Mac 純文字避雷存檔</h2>
        </div>
        <div class="callout-bar violet" style="margin-bottom:18px; padding:14px 24px; font-size:20px;">
          <strong>步驟 1｜回單元 4 的 Gemini 對話貼上「藍圖改裝動工提示詞」→ 點 Copy code 做頭尾 2 秒檢查（首字 <code>{</code>、尾字 <code>}</code>、無 <code>...略過</code>）</strong>
          <span>※ 若免費網頁版輸出截斷：① 回覆「請完整重出不可省略」 ② 改開 <strong>Google AI Studio</strong> 執行 ③ 或直接下載線上講義 <strong>救援包 <code>02</code></strong> 體驗匯入。</span>
        </div>
        <div class="split-2">
          <div class="panel-card compact-pad">
            <div class="step-badge violet">Windows 電腦（記事本 Notepad）</div>
            <ol class="clean-list" style="margin-bottom:14px; font-size:21px;">
              <li>打開內建「記事本」→ <code>Ctrl+V</code> 貼上 JSON。</li>
              <li>檔案 → 另存新檔 → 位置選桌面。</li>
              <li><strong>關鍵一步：「存檔類型」必改選 <code>所有檔案 (*.*)</code></strong>。</li>
              <li>檔名輸入 <code>02_內部報修派工中樞.blueprint.json</code> 存檔。</li>
            </ol>
            <div class="bad-strip">❌ 沒改存檔類型會變成 <code>.json.txt</code>，Make 直接拒收！</div>
          </div>
          <div class="panel-card compact-pad">
            <div class="step-badge teal">Mac 電腦（文字編輯 TextEdit）</div>
            <ol class="clean-list" style="margin-bottom:14px; font-size:21px;">
              <li>打開「文字編輯」→ 新增文件。</li>
              <li><strong>關鍵一步：按 <code>Shift+Cmd+T</code>（格式 → 製作純文字）</strong>，確認上方字體工具列消失。</li>
              <li><code>Cmd+V</code> 貼上 → <code>Cmd+S</code> 存桌面，檔名同左。</li>
              <li>跳出詢問是否附加 <code>.txt</code> → 選<strong>「使用 .json」</strong>。</li>
            </ol>
            <div class="bad-strip">❌ 沒轉純文字會存成 <code>.rtf</code> 格式，Make 無法解析！</div>
          </div>
        </div>
        <div class="copy-guide">📋 「藍圖改裝動工提示詞」一鍵複製處：<strong>線上互動講義 → 單元 5 第四節步驟 1</strong>（對應 PDF p.35–36）</div>
        """,
    },
    # 37
    {
        "unit": "單元 5",
        "label": "37 實作步驟 3–4：新畫布匯入與「匯入後 3 步體檢」",
        "kind": "standard",
        "role": "handson",
        "notes": "【5-4 步驟 3–4，14 分鐘｜講義 p.36–38】提醒開全新空白畫布 Import Blueprint（勿蓋掉 01）。體檢 ② 先點開 #5 讓大家親眼看到病症 4（只有 8 欄沒有 location_or_item），再進 #3 新建「報修派工AI輸出結構」。體檢 ③ 強調新欄放最尾 L1 讓 A–K 10 格全部直接沿用！",
        "body": """
        <div class="slide-head">
          <div class="head-meta"><span class="unit-tag">UNIT 05 · 5-4 STEPS 3–4（14 分鐘）</span><span class="role-badge rb-handson">實作看板</span></div>
          <h2>步驟 3–4：開新畫布 <code>Import Blueprint</code> → 做完「3 步體檢」</h2>
        </div>
        <div class="config-strip" style="margin-bottom:18px; padding:12px 22px; font-size:20px;">
          <span><strong>步驟 3：</strong>Make 開<strong>全新空白畫布</strong>（勿蓋掉 01）→ 底部 <code>... → Import Blueprint</code> 選 <code>02</code> 檔 → 立刻 <code>Ctrl+S</code></span>
        </div>
        <div class="cards-3" style="margin-bottom:16px;">
          <div class="route-card">
            <div class="rc-tag">體檢 ①｜連線與防干擾（2 分）</div>
            <h3>補綁連線＋檢查設定</h3>
            <p>點有驚嘆號圓球選回自己帳號；確認 <code>#1 Limit=1, Subject=測試</code>、<code>#2</code> 已換報修詞且 <code>JSON</code> 模式開啟；<strong>若用救援包，必刪 <code>#6</code> 預設 <code>your-email@gmail.com</code> 改自己信箱</strong>。</p>
          </div>
          <div class="route-card" style="border-color:var(--violet); background:#FAF8FF;">
            <div class="rc-tag">體檢 ②｜親身治好病症 4（4 分）</div>
            <h3>升級 <code>#3</code> 成 9 欄位</h3>
            <p>先瞄一眼 <code>#5</code>（此時還找不到 <code>location_or_item</code>）→ 點開 <code>#3 Parse JSON</code> → <code>Add</code> 建 <strong><code>報修派工AI輸出結構</code></strong> → <code>Generator</code> 貼 9 欄報修範例 JSON → 兩次 <code>Save</code>。</p>
          </div>
          <div class="route-card" style="border-color:var(--teal); background:#F4FDFA;">
            <div class="rc-tag">體檢 ③｜L 欄防位移（5 分）</div>
            <h3>切換 <code>報修紀錄</code> 補 L 欄</h3>
            <p>Sheets 確認已有 <code>報修紀錄</code> 分頁（A1:L1，新欄放最尾 <strong><code>L1 報修地點/項目</code></strong>）→ 回 <code>#5</code> 把 <code>Sheet Name</code> 改 <code>報修紀錄</code> → 最底下 L 欄點 <code>3. location_or_item</code> → <code>Save</code>。</p>
          </div>
        </div>
        <div class="copy-guide">📋 9 欄位報修範例 JSON 與 <code>報修紀錄</code> 12 欄表頭複製處：<strong>線上互動講義 → 單元 5 第四節步驟 4</strong>（PDF p.37–38）</div>
        """,
    },
    # 38
    {
        "unit": "單元 5",
        "label": "38 實作步驟 5：報修測試信驗收表與雙開關覆核",
        "kind": "standard",
        "role": "checkpoint",
        "notes": "【5-4 步驟 5，8 分鐘｜講義 p.38–39】帶全班寄出報修測試信 #1（3 樓大會議室投影機黑屏），按 Run once 核對下方 4 項驗收結果。時間充裕者加測報修測試信 #2（5 樓茶水間影印紙，純詢問只走路線 1）。最後 2 分鐘覆核 2 個高頻防呆開關。",
        "body": """
        <div class="slide-head">
          <div class="head-meta"><span class="unit-tag">UNIT 05 · 5-4 STEP 5（8 分鐘）</span><span class="role-badge rb-checkpoint">改裝實戰驗收</span></div>
          <h2>步驟 5：寄出報修測試信 #1 → 4 項驗收跑通 9 欄位流程</h2>
        </div>
        <div class="config-strip" style="margin-bottom:18px; padding:14px 24px; font-size:21px;">
          <span><strong>必測信 #1</strong>：<code>【測試-急修】3樓大會議室投影機黑屏，半小時後要對客戶簡報</code>（預期 3 路全走）</span>
          <span><strong>選測信 #2</strong>：<code>【測試-詢問】5 樓影印紙放哪</code>（只走路線 1）</span>
        </div>
        <table class="deck-table compact" style="margin-bottom:18px;">
          <thead><tr><th style="width:24%;">驗收項目</th><th style="width:52%;">預期看到的結果（報修測試信 #1）</th><th style="width:24%;">判斷標準</th></tr></thead>
          <tbody>
            <tr><td><strong>1. Make 畫布反應</strong></td><td><code>#1</code>–<code>#7</code> 全部出現白色氣泡 <code>1</code>（3 條路線全亮綠燈）</td><td class="yes">✅ 必須一致</td></tr>
            <tr class="row-t"><td><strong>2. Sheets <code>報修紀錄</code></strong></td><td><code>設備報修</code>／<code>緊急</code>／雙 <code>TRUE</code>／<strong>L 欄出現 <code>3樓大會議室投影機</code></strong></td><td class="yes">✅ 欄位與 L 欄必有值</td></tr>
            <tr><td><strong>3. Gmail 收件匣</strong></td><td>收到主旨開頭為 <strong><code>【緊急派工】</code></strong> 的通知信</td><td class="yes">✅ 必須一致</td></tr>
            <tr><td><strong>4. Google 雲端硬碟</strong></td><td>多出檔名開頭為 <strong><code>【報修單】</code></strong> 的 Google Docs 文件</td><td class="yes">✅ 必須一致</td></tr>
          </tbody>
        </table>
        <div class="copy-guide">📋 報修測試信 #1、#2 複製處：<strong>線上互動講義 → 單元 5 第四節步驟 5</strong>（PDF p.38–39）｜萬一失敗先檢 <code>#2</code> JSON 模式與 <code>need_notify</code> 無引號</div>
        """,
    },
    # 39
    {
        "unit": "單元 5",
        "label": "39 Make 紅字急救：除錯 3 寶與匯入排錯 6 題",
        "kind": "standard",
        "role": "pitfall",
        "notes": "【5-5 除錯流程 10 分鐘｜講義 p.39–41】教會學員回職場沒有老師巡堂時的 24 小時自救法：收集除錯 3 寶貼進講義急救提示詞，要求 AI 用一句白話講原因＋指出點哪顆球改哪一格。同步帶看右側匯入常見 5 狀況。",
        "body": """
        <div class="slide-head">
          <div class="head-meta"><span class="unit-tag">UNIT 05 · 5-5 AI DEBUG LOOP</span><span class="role-badge rb-pitfall">排錯急救包</span></div>
          <h2>回職場遇到紅字別慌：「除錯 3 寶貼回法」＋ 匯入排錯速查</h2>
        </div>
        <div class="split-35-65">
          <div class="panel-card dark-card">
            <h3>收集「除錯 3 寶」貼給 Gemini</h3>
            <ol class="dark-steps" style="font-size:22px; gap:16px; margin-bottom:20px;">
              <li><strong>哪顆圓球出錯</strong>（例 <code>#3 Parse JSON</code> 或 Import 時失敗）</li>
              <li><strong>完整紅字錯誤原文</strong>（直接複製英文 Error 或截圖）</li>
              <li><strong>前一顆球的 Output</strong>（點上一球白色氣泡複製實際輸出）</li>
            </ol>
            <div class="dark-tip">搭配講義「<strong>Make 報錯急救提示詞</strong>」（PDF p.39–40），命令 AI 用一句白話說原因並指出要改哪一格。</div>
          </div>
          <table class="deck-table micro">
            <thead><tr><th style="width:34%;">匯入與改裝常見卡點</th><th style="width:66%;">立即解決方式</th></tr></thead>
            <tbody>
              <tr><td><strong><code>Invalid JSON</code> 無法匯入</strong></td><td>檢查頭尾是 <code>{</code> 與 <code>}</code>、副檔名非 <code>.json.txt</code>／<code>.rtf</code>、未遭截斷</td></tr>
              <tr><td><strong>畫布多顆球亮驚嘆號</strong></td><td>點開選回自己的 Google / Gemini 連線（使用他人藍圖必做）</td></tr>
              <tr><td><strong><code>#5</code> 找不到 <code>location_or_item</code></strong></td><td>進 <code>#3</code> 新建 <code>報修派工AI輸出結構</code> 並用 <code>Generator</code> 貼 9 欄範例</td></tr>
              <tr><td><strong>資料寫進舊分頁 <code>信件紀錄</code></strong></td><td><code>#5</code> 把 <code>Sheet Name</code> 切換成 <code>報修紀錄</code>，並在 L 欄補選標籤</td></tr>
              <tr><td><strong>純 HTML 信 <code>fullTextBody</code> 空</strong></td><td><code>#2</code> 內文改用 <code>ifempty(1.fullTextBody; 1.snippet)</code> 或開啟 <code>Include HTML body</code></td></tr>
            </tbody>
          </table>
        </div>
        """,
    },

    # ================= UNIT 6 =================
    # 40
    {
        "unit": "單元 6",
        "label": "40 單元 6：流程變體與交接",
        "kind": "section",
        "role": "",
        "notes": "【5:00–6:00 單元 6，60 分鐘｜講義 p.42–49、53】下午休息 10 分鐘後進入最後一小時：15–22 分鐘完成第 2 份不同骨架的 HTML 每日彙報母版，再交代企業與主管最在乎的「上線 4 防呆、額度帳本、資安紅綠燈、交接包 5 件套」。",
        "body": """
        <div class="section-layout">
          <div class="sec-meta">UNIT 06 · 5:00 – 6:00（60 分鐘）</div>
          <h1 class="sec-title">流程變體與交接</h1>
          <p class="sec-lead">學會多筆彙整變體、排程防呆、額度控管與資安紅綠燈，帶走同事 10 分鐘就能接手的標準交接包。</p>
          <div class="sec-goals">
            <div class="goal-item"><span>01</span>分清行政自動化 3 種常用骨架（A 單筆／B1 日報／B2 批次陣列）</div>
            <div class="goal-item"><span>02</span>手做 4 顆球 <code>03_每日信件彙報</code>（HTML 日報）並匯出第 2 份標準母版</div>
            <div class="goal-item"><span>03</span>掌握上線 4 大防呆、1,000 次額度帳本、資安紅綠燈與交接包 5 件套</div>
          </div>
        </div>
        """,
    },
    # 41
    {
        "unit": "單元 6",
        "label": "41 流程演進地圖：3 種常用骨架與兩顆關鍵積木",
        "kind": "standard",
        "role": "concept",
        "notes": "【6-1 講解 8 分鐘｜講義 p.42】用手勢比劃「裝訂機（多變一）」與「拆訂書針（一變多）」。說明為何本堂實作挑 B1：4 顆球免 Parse JSON、直接沿用既有連線，做完就同時擁有「分流型＋彙報型」雙母版。",
        "body": """
        <div class="slide-head">
          <div class="head-meta"><span class="unit-tag">UNIT 06 · 6-1 WORKFLOW VARIANTS</span><span class="role-badge rb-concept">骨架演進圖</span></div>
          <h2>行政自動化 3 種常用骨架 × 裝訂機與拆訂書針</h2>
        </div>
        <div class="cards-3">
          <div class="skel-card">
            <div class="sk-badge">骨架 A · 母版 01 / 02（已練熟）</div>
            <h3>單筆即時三路分流</h3>
            <p><code>Gmail(1)</code> → <code>Gemini(JSON)</code> → <code>Parse</code> → <code>Router</code></p>
            <div class="sk-use">適用：每封即刻登記總表、急件通報、派工建單。</div>
          </div>
          <div class="skel-card featured">
            <div class="sk-badge">骨架 B1 · 母版 03（本節實作）</div>
            <h3>4 顆球每日 HTML 日報</h3>
            <p><code>Gmail(5)</code> → <code>Text Aggregator</code> → <code>Gemini(HTML)</code> → <code>Gmail(Raw HTML)</code></p>
            <div class="sk-use">免 Parse JSON，把多封信濃縮成 1 封彩色重點日報。</div>
          </div>
          <div class="skel-card">
            <div class="sk-badge">骨架 B2 · 進階 04（10 顆球）</div>
            <h3>高量批次陣列分流</h3>
            <p><code>Array Aggregator</code> → <code>Transform to JSON</code> → <code>Gemini(陣列)</code> → <code>Iterator</code> → <code>Router</code></p>
            <div class="sk-use">大量客服／訂單一次問 AI 省 80% 呼叫，再逐筆分流。</div>
          </div>
        </div>
        <div class="callout-bar teal">
          <strong>30 秒記住兩顆多筆積木：</strong>
          <span><code>Aggregator（裝訂機）</code>＝把 5 個 Bundle 併成 1 份，讓 AI 只叫 1 次、只寄 1 封日報；<code>Iterator（拆訂書針，B2 用）</code>＝把 AI 吐回的清單陣列重新拆回一筆一筆進 Router。</span>
        </div>
        """,
    },
    # 42
    {
        "unit": "單元 6",
        "label": "42 實作 03_每日信件彙報（上）：#1 Limit=5 與 #2 裝訂機",
        "kind": "standard",
        "role": "handson",
        "notes": "【6-2 步驟 1–2，10 分鐘｜講義 p.43–44】控時預案：若 5:30 剩餘時間不足 25 分鐘，改讓全班直接匯入救援包 03_每日信件彙報_母版.blueprint.json 補連線按 Run（省 12 分鐘）。現場強調不需重寄信，#2 Text Aggregator 第一格 Source Module 必選 Gmail [1]，並跑一次階段驗收看多筆併 1 筆。",
        "body": """
        <div class="slide-head">
          <div class="head-meta"><span class="unit-tag">UNIT 06 · 6-2 BUILD PART 1（10 分鐘）</span><span class="role-badge rb-handson">實作看板</span></div>
          <h2>手做 <code>03_每日信件彙報</code>（上）：<code>#1 撈 5 封</code> ＋ <code>#2 裝訂機</code></h2>
        </div>
        <div class="config-strip" style="margin-bottom:18px; padding:12px 24px; font-size:20px;">
          <span><strong>免重寄測試信！</strong>直接把上午累積在收件匣的主旨含「測試」信件一次撈出濃縮成今日重點日報</span>
        </div>
        <div class="split-2">
          <div class="panel-card compact-pad">
            <div class="step-badge violet">步驟 1｜#1 Gmail: Search Emails</div>
            <ul class="clean-list" style="font-size:21px;">
              <li>開新畫布改名 <strong><code>03_每日信件彙報</code></strong>。</li>
              <li><code>Connection</code>：選既有個人 Gmail（免重連）。</li>
              <li><code>Folder = INBOX</code>、<code>Filter type = Simple filter</code>、<code>Criteria = All messages</code>。</li>
              <li><strong>本次調整：<code>Limit = 5</code></strong>（一次最多撈 5 封）。</li>
              <li>展開 <code>Show advanced settings</code> → <code>Subject = 測試</code>。</li>
            </ul>
          </div>
          <div class="panel-card compact-pad">
            <div class="step-badge teal">步驟 2｜#2 Tools: Text aggregator</div>
            <ul class="clean-list" style="margin-bottom:14px; font-size:21px;">
              <li>點 <code>#1</code> 右側 <code>+</code> → 搜尋 <code>Tools</code> → 選 <code>Text aggregator</code>。</li>
              <li><strong>最容易漏選：<code>Source Module</code> 必選 <code>Gmail - Search Emails [1]</code></strong>！</li>
              <li><code>Text</code> 框放入分隔線＋<code>1. From (name)/(email)</code>、<code>1. Subject</code>、<code>1. Full text body</code>（結尾多按 Enter 留白行）。</li>
            </ul>
            <div class="mini-check" style="font-size:20px;"><strong>階段小驗收</strong>：<code>Ctrl+S</code> → <code>▶ Run once</code>，看 <code>#1</code> 有多個 Bundle，點開 <code>#2</code> 氣泡已全部合併成 <strong>1 個 <code>text</code></strong>！</div>
          </div>
        </div>
        <div class="copy-guide">📋 <code>#2 Text</code> 分隔範本複製處：<strong>線上互動講義 → 單元 6 第二節步驟 2</strong>（對應 PDF p.43–44）</div>
        """,
    },
    # 43
    {
        "unit": "單元 6",
        "label": "43 實作 03_每日信件彙報（下）：#3 HTML 與 #4 Raw HTML",
        "kind": "standard",
        "role": "handson",
        "notes": "【6-2 步驟 3–5，12 分鐘｜講義 p.44–46】這兩顆球各有一個新手必踩地雷（剛做完兩次 JSON 流程容易慣性選錯）：1. #3 Gemini 的 Response Format 必留預設 Text（不可選 JSON）；2. #4 Gmail 的 Body type 必選 Raw HTML（否則信裡印出 <h2> 原始碼）。跑通後立刻匯出第 2 份母版 03_每日信件彙報_母版.blueprint.json！",
        "body": """
        <div class="slide-head">
          <div class="head-meta"><span class="unit-tag">UNIT 06 · 6-2 BUILD PART 2（12 分鐘）</span><span class="role-badge rb-handson">實作＋避雷看板</span></div>
          <h2>手做 <code>03_每日信件彙報</code>（下）：<code>#3 產 HTML</code> ＋ <code>#4 寄日報</code> ＋ 存母版</h2>
        </div>
        <div class="split-2" style="margin-bottom:16px;">
          <div class="panel-card compact-pad">
            <div class="step-badge violet">步驟 3｜#3 Google Gemini AI</div>
            <ul class="clean-list" style="margin-bottom:14px; font-size:21px;">
              <li>選既有連線與 <code>Gemini 3.5 Flash Lite</code>。</li>
              <li><code>Messages</code>：<code>Role = User</code> → <code>Message Type = Text</code> → 貼引導句換行後點紫標籤 <strong><code>2. text</code></strong>。</li>
              <li><code>System Instructions</code>：貼講義「HTML 日報系統提示詞」。</li>
              <li><code>Temperature = 0.1</code>。</li>
            </ul>
            <div class="bad-strip">⚠️ 必檢地雷：<code>Response Format</code> 保持預設 <strong><code>Text</code>（千萬別選 JSON！）</strong></div>
          </div>
          <div class="panel-card compact-pad">
            <div class="step-badge teal">步驟 4–5｜#4 Gmail 寄出 ＋ 匯出第 2 份母版</div>
            <ul class="clean-list" style="margin-bottom:14px; font-size:21px;">
              <li><code>To</code>：自己信箱；<code>Subject</code>：<code>【每日信件彙報】行政信件重點摘要</code>。</li>
              <li><strong>必檢地雷：<code>Body type</code> 改選 <code>Raw HTML</code></strong>（否則寄出 <code>&lt;h2&gt;</code> 原始碼）。</li>
              <li><code>Content</code>：展開 <code>#3 Candidates[] → Content → Parts[] → Text</code>。</li>
              <li><code>🪄</code> → <code>Ctrl+S</code> → <code>▶ Run once</code> 收紅藍灰三色日報！</li>
            </ul>
            <div class="mini-check" style="font-size:20px;"><strong>步驟 5 存第 2 份母版</strong>：<code>... → Export Blueprint</code> 改名 <strong><code>03_每日信件彙報_母版.blueprint.json</code></strong></div>
          </div>
        </div>
        <div class="copy-guide">📋 HTML 日報系統提示詞複製處：<strong>線上互動講義 → 單元 6 第二節步驟 3</strong>（對應 PDF p.44–46）</div>
        """,
    },
    # 44
    {
        "unit": "單元 6",
        "label": "44 開啟定時排程（Scheduling ON）前必檢 4 大防呆",
        "kind": "standard",
        "role": "pitfall",
        "notes": "【6-3 上線防呆 6 分鐘｜講義 p.46–47】切到 Make 畫布指出右上角排程時鐘區與 Inactive/Active 開關（提醒今天只看不開！）。逐條說明 4 大防呆，特別強調「自己寄給自己＋Subject=測試」開 ON 會變成無限迴圈互寄燒光額度。",
        "body": """
        <div class="slide-head">
          <div class="head-meta"><span class="unit-tag">UNIT 06 · 6-3 SCHEDULING GUARDRAILS</span><span class="role-badge rb-pitfall">上線前必檢</span></div>
          <h2>撥開右上角 <code>Inactive → Active (ON)</code> 前，先檢這 4 大防呆</h2>
        </div>
        <div class="callout-bar warn" style="margin-bottom:18px; padding:14px 24px; font-size:21px;">
          <strong>課堂原則：測試狀態下千萬不要把排程開關撥成 Active / ON</strong>
          <span>畫布右上角時鐘區（預設 <code>Every 15 minutes</code>）與開關用來正式定時排程；上線前必須完成以下 4 項改造：</span>
        </div>
        <table class="deck-table compact">
          <thead><tr><th style="width:22%;">防呆項目</th><th style="width:36%;">❌ 沒改直接開 ON 會發生什麼？</th><th style="width:42%;">✅ 正式上線前的安全改法</th></tr></thead>
          <tbody>
            <tr><td><strong>1. 防重複讀舊信</strong></td><td><code>All messages</code> 每 15 分鐘重複通報同一封舊信、重複寫總表</td><td>單筆版改 <code>Watch Emails</code> 或 <code>Only unread</code>；日報版限抓「過去 24 小時」每天跑 1 次</td></tr>
            <tr class="row-v"><td><strong>2. 防無限迴圈互寄</strong></td><td>自己寄給自己的 <code>【緊急通報】</code> 下一輪又被自己抓進來重複觸發</td><td>清空測試用 <code>Subject=測試</code>；改寄主管／團隊信箱，或加 Filter 排除通報主旨</td></tr>
            <tr><td><strong>3. 守住免費額度</strong></td><td>誤設「每 1 分鐘跑一次」一天空轉 1,440 次，半天用光額度</td><td>日報設 <code>Every day</code> 固定時段（08:30/17:30）；單筆版設每 30–60 分＋合理 <code>Limit</code></td></tr>
            <tr class="row-t"><td><strong>4. 防靜默自動停機</strong></td><td>連續失敗 3 次 Make 會自動關閉成 <code>Inactive</code>，沒注意就停擺</td><td>留意 <code>Execution error</code> 通知信 → 開左側 <code>History</code> 用除錯 3 寶修好再重開 ON</td></tr>
          </tbody>
        </table>
        """,
    },
    # 45
    {
        "unit": "單元 6",
        "label": "45 額度帳本：Make 免費版每月 1,000 次怎麼用最省",
        "kind": "standard",
        "role": "concept",
        "notes": "【6-3 額度計算 4 分鐘｜講義 p.47】幫大家算一筆實務帳：挑選對的骨架（A / B1 / B2）可直接省下高達 80% 操作額度與 AI 呼叫。安心提醒：免費版未綁卡，超額只暫停不扣錢。",
        "body": """
        <div class="slide-head">
          <div class="head-meta"><span class="unit-tag">UNIT 06 · 6-3 OPERATIONS BUDGET</span><span class="role-badge rb-concept">額度控管</span></div>
          <h2>算一筆額度帳：Make 免費版每月 1,000 Operations 怎麼用最省？</h2>
        </div>
        <table class="deck-table big-matrix" style="margin-bottom:24px; font-size:23px;">
          <thead>
            <tr><th style="width:26%;">流程骨架</th><th style="width:26%;">每次執行消耗</th><th style="width:24%;">每月 1,000 次可跑量</th><th style="width:24%;">最推薦業務場景</th></tr>
          </thead>
          <tbody>
            <tr>
              <td><strong>骨架 A：單筆三路分流</strong><br><small>（<code>01</code>／<code>02</code>）</small></td>
              <td>1 封急件約 <strong>6–7 次</strong><br><small>（空跑查信耗 1 次）</small></td>
              <td>約處理 <strong>140–160 封／月</strong></td>
              <td>每日 3–5 封高價值急件／報修派工</td>
            </tr>
            <tr class="row-t">
              <td><strong>骨架 B1：每日 HTML 彙報</strong><br><small>（<code>03</code>，最省額度！）</small></td>
              <td>每天 1 次固定耗 <strong>4 次</strong><br><small>（不管彙整 5 封或 20 封）</small></td>
              <td class="yes">每月僅花 <strong>~120 次</strong><br><small>（剩餘 88% 額度）</small></td>
              <td>每日／每週主管摘要、部門日報</td>
            </tr>
            <tr class="row-v">
              <td><strong>骨架 B2：批次逐筆分流</strong><br><small>（<code>04</code> 進階 10 顆球）</small></td>
              <td>一次撈 5 封只叫 <strong>1 次 AI</strong><br><small>（省 80% AI 呼叫）</small></td>
              <td>適合中大量信件批次入表</td>
              <td>每日 20 封以上客服／訂單／報名整理</td>
            </tr>
          </tbody>
        </table>
        <div class="callout-bar teal">
          <strong>免費方案安心機制：</strong>
          <span>免費版未綁定信用卡，<strong>超過 1,000 次只會自動暫停執行，絕不會偷偷扣款</strong>；團隊量大時最小付費方案（Core）每月約 10 美元含 10,000 次。</span>
        </div>
        """,
    },
    # 46
    {
        "unit": "單元 6",
        "label": "46 職場資安紅綠燈與課堂最高頻 3 大 Q&A",
        "kind": "standard",
        "role": "concept",
        "notes": "【6-4 資安與 Q&A 7 分鐘｜講義 p.53】這頁是單位主管與資訊處最在乎的關鍵！務必把綠／黃／紅三燈講清楚，並口頭預判回答三個最高頻提問（免費額度扣款？Outlook/LINE 能否套用？跟 n8n 怎麼選？）。",
        "body": """
        <div class="slide-head">
          <div class="head-meta"><span class="unit-tag">UNIT 06 · 6-4 SECURITY &amp; TOP FAQ</span><span class="role-badge rb-concept">資安與常見問答</span></div>
          <h2>職場資安紅綠燈（資料能不能餵 AI？）＋ 課堂 3 大高頻 Q&amp;A</h2>
        </div>
        <div class="split-2">
          <div class="panel-card compact-pad">
            <h3>三色資安分級把關</h3>
            <div class="light-row g"><span>綠燈</span><div><strong>練習測試信、公開公告、去識別報修</strong><p>可用個人免費 Google AI Studio API Key 練習與驗證。</p></div></div>
            <div class="light-row y"><span>黃燈</span><div><strong>內部會議紀錄、專案進度、客戶詢價</strong><p>正式上線必切換 <strong>Paid Tier 付費 API</strong> 或企業 Workspace（官方承諾不用於訓練模型）。</p></div></div>
            <div class="light-row r"><span>紅燈</span><div><strong>薪資、個資病歷、未公開財報、機密合約</strong><p>嚴禁走個人雲端 API，須改採 IT 核准企業加密或地端環境。</p></div></div>
          </div>
          <div class="panel-card compact-pad">
            <h3>學員最高頻 3 大 Q&amp;A</h3>
            <div class="qa-box">
              <strong>Q1：免費版超額會扣錢嗎？</strong>
              <p>不會，未綁卡只暫停；量大可升 Core（約 US$10／10,000 次）。</p>
            </div>
            <div class="qa-box">
              <strong>Q2：公司用 Outlook (M365) 或 LINE 也能改嗎？</strong>
              <p>可以！把 <code>#1</code>／<code>#6</code> 換成 M365 Email 或 LINE / Teams，中間的 <code>Gemini</code>、<code>Parse JSON</code>、<code>Router</code> 與資料契約全沿用。</p>
            </div>
            <div class="qa-box">
              <strong>Q3：為何從 Make 開始學，不直接學 n8n？</strong>
              <p>Make 免自架伺服器、Google 一鍵授權、氣泡除錯直覺；學會資料契約與 AI 改藍圖心法後，未來轉學 n8n 觀念 90% 相通。</p>
            </div>
          </div>
        </div>
        """,
    },
    # 47
    {
        "unit": "單元 6",
        "label": "47 職場交接包 5 件套與 1 頁式交接規格書",
        "kind": "standard",
        "role": "checkpoint",
        "notes": "【6-4 交接包導覽 6 分鐘｜講義 p.47–49】解決「三個月後忘記怎麼設、換人交接同事不敢動」的辦公室痛點。帶看左側 5 件套資料夾目錄與右側 1 頁式交接規格書 5 大區塊，讓同事 10 分鐘就能接手。",
        "body": """
        <div class="slide-head">
          <div class="head-meta"><span class="unit-tag">UNIT 06 · 6-4 HANDOVER PACKAGE</span><span class="role-badge rb-checkpoint">標準交接包</span></div>
          <h2>讓同事 10 分鐘就接手：職場交接包「5 件套」＋ 1 頁規格書</h2>
        </div>
        <div class="split-2">
          <div class="panel-card dark-card">
            <h3>📁 部門AI自動化_交接包/（5 件套目錄）</h3>
            <div class="tree-list">
              <div class="tree-row"><span>01</span><div><strong>標準母版藍圖資料夾</strong><p><code>01_母版</code>（單筆）＋ <code>02_報修</code> ＋ <code>03_母版</code>（日報）＋ <code>04_批次</code></p></div></div>
              <div class="tree-row"><span>02</span><div><strong>1 頁式職場交接規格書</strong><p>開一份 Google Docs 複製講義現成範本填寫</p></div></div>
              <div class="tree-row"><span>03</span><div><strong>資料契約與總表連結</strong><p>Google Sheets 網址（含 <code>信件紀錄</code>／<code>報修紀錄</code> 分頁）</p></div></div>
              <div class="tree-row"><span>04</span><div><strong>AI 改裝與除錯提示詞總庫</strong><p>單元 4 規劃詞 ＋ 單元 5 動工詞 ＋ 單元 5 除錯 3 寶詞</p></div></div>
              <div class="tree-row"><span>05</span><div><strong>維運與異常排錯 3 步驟</strong><p>看哪顆球出錯 → 看上一球 Output → 貼給 AI 修正</p></div></div>
            </div>
          </div>
          <div class="panel-card compact-pad">
            <h3>📄 1 頁式職場交接規格書（5 大區塊）</h3>
            <ol class="clean-list" style="margin-bottom:18px; font-size:21px;">
              <li><strong>基本資料</strong>：Scenario 名稱、母版檔名、負責人、排程頻率、總表連結。</li>
              <li><strong>連線替換清單</strong>：標明接手人匯入後要換哪幾顆球（<code>#1/#2/#5/#6/#7</code>）的帳號與權限。</li>
              <li><strong>資料契約與連動提醒</strong>：列出全部欄位，註記新增欄位必同步改 <code>#2</code>、<code>#3</code>、<code>#5</code>。</li>
              <li><strong>上線安全檢核紀錄</strong>：已清 <code>Subject=測試</code>、防重複讀信、防無限迴圈。</li>
              <li><strong>異常排錯 3 步驟</strong>：<code>History</code> 查紅球 → 收集除錯 3 寶 → 貼給 AI 修好測通。</li>
            </ol>
            <div class="mini-check">完整可複製 Markdown 範本與 3 大提示詞索引見 <strong>線上講義 單元 6 第四節</strong>（PDF p.48–49）。</div>
          </div>
        </div>
        """,
    },
    # 48
    {
        "unit": "單元 6",
        "label": "48 全課成果總盤點與回職場第 1 週行動建議",
        "kind": "cover",
        "role": "",
        "notes": "【6-5 結業收尾 7 分鐘｜講義 p.49】盤點今天帶走的實際成果（3 條跑通工作流＋2 份不同骨架母版＋1 套交接工具箱），給出溫暖務實的「回職場第 1 週小建議」，提醒線上互動講義、4 套藍圖與 PDF 永久可查閱，最後開放現場 Q&A。",
        "body": """
        <div class="slide-head">
          <div class="head-meta"><span class="unit-tag">WRAP-UP &amp; NEXT STEP</span><span class="role-badge rb-checkpoint">結業盤點</span></div>
          <h2>6 小時結業成果盤點：你今天親手帶走了這些資產</h2>
        </div>
        <div class="cards-3" style="margin-bottom:28px;">
          <div class="ho-box">
            <div class="ho-num">3 條</div>
            <h4>真實跑通的 Make 工作流</h4>
            <p>① <code>01_行政信件處理中樞</code>（7 球三路）<br>② <code>02_內部報修派工中樞</code>（AI 改裝 9 欄）<br>③ <code>03_每日信件彙報</code>（4 球 HTML 日報）</p>
          </div>
          <div class="ho-box">
            <div class="ho-num">2 份</div>
            <h4>不同骨架標準母版（＋進階 04）</h4>
            <p><code>01_母版</code>（逐筆登記派工）＋ <code>03_母版</code>（多封彙整日報），外加 <code>04_批次進階版</code> 與雙分頁總表範本</p>
          </div>
          <div class="ho-box">
            <div class="ho-num">1 套</div>
            <h4>職場可延續 AI 交接工具箱</h4>
            <p>5 格需求表、3 套萬用提示詞、匯入 3 步體檢、上線 4 防呆、資安紅綠燈與 1 頁交接規格書</p>
          </div>
        </div>
        <div class="closing-cta">
          <div>
            <h3>回職場第 1 週行動建議：先挑 1 件每週手動複製貼上超過 3 次的信件任務</h3>
            <p>花 3 分鐘判斷像母版 <code>01</code>（分流）或 <code>03</code>（彙報）→ 填好 5 格需求表 → 交給 Gemini 照「清單 → 改 JSON → 3 步體檢」跑一遍，30 分鐘做出你的第一個職場 AI 助理。</p>
          </div>
          <div class="closing-links">
            <a class="cta-btn primary" href="./index.html">開啟完整互動講義</a>
            <a class="cta-btn ghost" href="./Make-6hrs-學員講義.pdf" target="_blank">下載列印版 PDF</a>
          </div>
        </div>
        """,
    },
]


# Exact 1:1 mapping from 1-indexed slide number to (display range, target physical PDF page)
# Verified directly against web/Make-6hrs-學員講義.pdf (53 pages: p.1 Cover, p.2-53 Body).
PDF_REFS = {
    1:  ("p.1", 1),
    2:  ("p.1（目錄）", 1),
    3:  ("p.50–51", 50),
    # Unit 1 (p.2–7)
    4:  ("p.2", 2),
    5:  ("p.2", 2),
    6:  ("p.2–3", 3),
    7:  ("p.4", 4),
    8:  ("p.4–6", 5),
    9:  ("p.6–7", 6),
    # Unit 2 (p.8–15)
    10: ("p.8", 8),
    11: ("p.8–9", 8),
    12: ("p.9–10", 9),
    13: ("p.10–11", 10),
    14: ("p.11–14", 12),
    15: ("p.14–15", 15),
    # Unit 3 (p.16–26)
    16: ("p.16", 16),
    17: ("p.16", 16),
    18: ("p.17–18", 17),
    19: ("p.18–19", 19),
    20: ("p.19–21", 20),
    21: ("p.21–23", 22),
    22: ("p.22–23", 22),
    23: ("p.23–25", 24),
    24: ("p.25–26", 25),
    # Unit 4 (p.27–32)
    25: ("p.27", 27),
    26: ("p.27", 27),
    27: ("p.28", 28),
    28: ("p.28", 28),
    29: ("p.29–30", 29),
    30: ("p.30", 30),
    31: ("p.31–32", 31),
    # Unit 5 (p.33–41)
    32: ("p.33", 33),
    33: ("p.33", 33),
    34: ("p.33–34", 34),
    35: ("p.34–35", 34),
    36: ("p.35–36", 35),
    37: ("p.36–38", 37),
    38: ("p.38–39", 38),
    39: ("p.39–41", 40),
    # Unit 6 (p.42–49, 53)
    40: ("p.42", 42),
    41: ("p.42", 42),
    42: ("p.43–44", 43),
    43: ("p.44–46", 45),
    44: ("p.46–47", 47),
    45: ("p.47", 47),
    46: ("p.53", 53),
    47: ("p.47–49", 48),
    48: ("p.49", 49),
}


def render_deck(include_notes: bool = False, asset_prefix: str = ".") -> str:
    total = len(SLIDES)
    assert len(PDF_REFS) == total, f"PDF_REFS ({len(PDF_REFS)}) != SLIDES ({total})"
    slide_html = []
    unit_starts = []
    seen_units = set()

    role_labels = {
        "concept": "觀念",
        "handson": "實作",
        "pitfall": "避雷",
        "checkpoint": "驗收",
    }

    for idx, s in enumerate(SLIDES, start=1):
        if s["unit"] not in seen_units:
            seen_units.add(s["unit"])
            unit_starts.append((s["unit"], idx))
        pdf_label, pdf_page = PDF_REFS[idx]
        pdf_href = f"{asset_prefix}/Make-6hrs-學員講義.pdf#page={pdf_page}"
        notes_attr = f' data-notes="{html.escape(s["notes"])}"' if include_notes else ""
        slide_html.append(
            f'''<section class="slide kind-{s["kind"]}{" active" if idx == 1 else ""}" data-index="{idx}" data-unit="{html.escape(s["unit"])}" data-screen-label="{html.escape(s["label"])}"{notes_attr} data-pdf-label="{html.escape(pdf_label)}" data-pdf-page="{pdf_page}">
  <div class="slide-inner">
    {s["body"]}
  </div>
  <footer class="slide-foot">
    <span class="foot-brand">Make 6 小時實戰班 · AI 行政自動化工作流</span>
    <span class="foot-label">{html.escape(s["label"])}</span>
    <span class="foot-right">
      <a class="foot-pdf" href="{pdf_href}" target="_blank" rel="noopener" title="開啟完整列印版 PDF 對應頁碼">對應 PDF 講義：{html.escape(pdf_label)}</a>
      <span class="foot-page">{idx:02d} / {total:02d}</span>
    </span>
  </footer>
</section>'''
        )

    unit_btns = "".join(
        f'<button type="button" class="unit-pill" data-jump="{start}" data-unit="{html.escape(u)}">{html.escape(u)}</button>'
        for u, start in unit_starts
    )

    grid_cards = []
    for idx, s in enumerate(SLIDES, start=1):
        r_tag = role_labels.get(s.get("role", ""), "")
        r_pill = f'<span class="ov-role ov-r-{s.get("role", "")}">{r_tag}</span>' if r_tag else ""
        grid_cards.append(
            f'''<button type="button" class="ov-card" data-jump="{idx}">
  <div class="ov-top"><span class="ov-num">{idx:02d}</span><span class="ov-right-tags">{r_pill}<span class="ov-pdf">PDF {html.escape(PDF_REFS[idx][0])}</span></span></div>
  <span class="ov-unit">{html.escape(s["unit"])}</span>
  <span class="ov-title">{html.escape(s["label"].split(" ", 1)[1] if " " in s["label"] else s["label"])}</span>
</button>'''
        )
    grid_cards_html = "".join(grid_cards)

    deck_title = (
        f"Make 6 小時實戰班：講師專用簡報（含備忘錄，{total} 頁）"
        if include_notes
        else f"Make 6 小時實戰班：課堂互動簡報（{total} 頁）"
    )
    deck_desc = (
        f"Make 6 小時實戰班全套 6 單元 {total} 頁 16:9 講師專用簡報，含講師備忘錄、章節跳轉、實作看板、網格總覽與列印模式。"
        if include_notes
        else f"Make 6 小時實戰班全套 6 單元 {total} 頁 16:9 課堂投影片，含章節跳轉、實作看板、對應 PDF 頁碼、網格總覽與全螢幕模式。"
    )
    notes_btn_html = '<button type="button" class="ctrl-btn" id="notesBtn" title="切換講師備忘錄 (N)">講師備忘 (N)</button>\n      ' if include_notes else ""
    notes_bar_html = (
        '\n  <aside class="notes-bar" id="notesBar" aria-label="講師備忘錄">\n'
        '    <div class="notes-tag">INSTRUCTOR SPEAKER NOTES</div>\n'
        '    <p class="notes-text" id="notesText"></p>\n'
        '  </aside>\n'
        if include_notes
        else ""
    )
    shortcut_hint = (
        "快捷鍵：<code>←</code> <code>→</code> / <code>Space</code> 換頁・<code>G</code> 總覽・<code>N</code> 講師備忘・<code>F</code> 全螢幕"
        if include_notes
        else "快捷鍵：<code>←</code> <code>→</code> / <code>Space</code> 換頁・<code>G</code> 總覽・<code>F</code> 全螢幕"
    )

    doc = f'''<!DOCTYPE html>
<html lang="zh-Hant">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>{deck_title}</title>
  <meta name="description" content="{deck_desc}">
  <style>
    :root {{
      --stage-bg: #161412;
      --paper: #F7F6F2;
      --surface: #FFFFFF;
      --surface-soft: #FAF9F6;
      --ink: #1C1917;
      --muted: #57534E;
      --border: #E5E1D8;
      --violet: #6D28D9;
      --violet-dark: #5B21B6;
      --violet-soft: #F3EEFE;
      --teal: #0F766E;
      --teal-soft: #ECFDF5;
      --warn: #B45309;
      --warn-soft: #FFFBEB;
      --red: #B91C1C;
      --red-soft: #FEF2F2;
      --dark-card: #1E1B2E;
      --font-sans: "Noto Sans TC", "PingFang TC", "Microsoft JhengHei", -apple-system, BlinkMacSystemFont, sans-serif;
      --font-mono: "JetBrains Mono", "SFMono-Regular", Menlo, Monaco, Consolas, monospace;
    }}

    * {{ box-sizing: border-box; }}
    html, body {{
      margin: 0;
      padding: 0;
      width: 100%;
      height: 100%;
      background: var(--stage-bg);
      color: var(--ink);
      font-family: var(--font-sans);
      overflow: hidden;
      -webkit-font-smoothing: antialiased;
    }}

    /* Chrome bar outside scaled canvas */
    .deck-chrome {{
      position: fixed;
      top: 0; left: 0; right: 0;
      height: 52px;
      background: rgba(22, 20, 18, 0.94);
      border-bottom: 1px solid rgba(255,255,255,0.1);
      display: flex;
      align-items: center;
      justify-content: space-between;
      padding: 0 18px;
      z-index: 500;
      gap: 12px;
      color: #E7E5E4;
    }}
    .chrome-left, .chrome-center, .chrome-right {{
      display: flex;
      align-items: center;
      gap: 8px;
    }}
    .chrome-link {{
      color: #D6D3D1;
      text-decoration: none;
      font-size: 13px;
      font-weight: 600;
      padding: 6px 11px;
      border-radius: 7px;
      border: 1px solid rgba(255,255,255,0.16);
      background: rgba(255,255,255,0.06);
      transition: background .15s, color .15s;
    }}
    .chrome-link:hover {{ background: rgba(255,255,255,0.16); color: #fff; }}
    .unit-pill {{
      border: 1px solid transparent;
      background: transparent;
      color: #A8A29E;
      font-family: inherit;
      font-size: 12.5px;
      font-weight: 600;
      padding: 5px 10px;
      border-radius: 999px;
      cursor: pointer;
      transition: all .15s;
    }}
    .unit-pill:hover {{ color: #fff; background: rgba(255,255,255,0.08); }}
    .unit-pill.active {{
      background: var(--violet);
      color: #fff;
    }}
    .ctrl-btn {{
      border: 1px solid rgba(255,255,255,0.16);
      background: rgba(255,255,255,0.07);
      color: #F5F5F4;
      font-family: inherit;
      font-size: 12.5px;
      font-weight: 600;
      padding: 6px 11px;
      border-radius: 7px;
      cursor: pointer;
      transition: background .15s;
    }}
    .ctrl-btn:hover {{ background: rgba(255,255,255,0.18); }}
    .ctrl-btn.on {{ background: var(--teal); border-color: #34D399; }}
    .page-indicator {{
      font-family: var(--font-mono);
      font-size: 13px;
      color: #D6D3D1;
      min-width: 68px;
      text-align: center;
    }}

    /* Viewport + 1920x1080 Stage */
    .stage-viewport {{
      position: fixed;
      top: 52px;
      bottom: 44px;
      left: 0;
      right: 0;
      display: flex;
      align-items: center;
      justify-content: center;
      overflow: hidden;
    }}
    .stage-viewport.notes-open {{ bottom: 164px; }}

    .stage {{
      width: 1920px;
      height: 1080px;
      min-width: 1920px;
      min-height: 1080px;
      flex-shrink: 0;
      aspect-ratio: 16 / 9;
      position: relative;
      transform-origin: center center;
      box-shadow: 0 28px 90px rgba(0, 0, 0, 0.55);
      border-radius: 6px;
      overflow: hidden;
      background: var(--paper);
    }}

    /* Bottom Progress + Nav Bar */
    .deck-footer {{
      position: fixed;
      bottom: 0; left: 0; right: 0;
      height: 44px;
      background: rgba(22, 20, 18, 0.96);
      border-top: 1px solid rgba(255,255,255,0.1);
      display: flex;
      align-items: center;
      justify-content: space-between;
      padding: 0 18px;
      z-index: 500;
      color: #A8A29E;
      font-size: 12.5px;
    }}
    .progress-track {{
      position: absolute;
      top: 0; left: 0; right: 0;
      height: 3px;
      background: rgba(255,255,255,0.08);
    }}
    .progress-fill {{
      height: 100%;
      background: var(--violet);
      width: 0%;
      transition: width .22s ease;
    }}
    .nav-arrows {{ display: flex; gap: 8px; align-items: center; }}

    /* Speaker Notes Drawer */
    .notes-bar {{
      display: none;
      position: fixed;
      left: 0; right: 0; bottom: 44px;
      height: 120px;
      background: #1C1917;
      border-top: 2px solid var(--teal);
      padding: 14px 28px;
      color: #F5F5F4;
      z-index: 480;
      overflow-y: auto;
    }}
    .notes-bar.open {{ display: block; }}
    .notes-tag {{
      font-size: 11px;
      font-weight: 700;
      letter-spacing: 0.08em;
      color: #5EEAD4;
      text-transform: uppercase;
      margin-bottom: 6px;
    }}
    .notes-text {{ font-size: 16px; line-height: 1.6; margin: 0; }}

    /* Grid Overview Modal */
    .overview-modal {{
      display: none;
      position: fixed;
      inset: 52px 0 44px 0;
      background: rgba(22, 20, 18, 0.96);
      z-index: 600;
      padding: 28px 36px;
      overflow-y: auto;
    }}
    .overview-modal.open {{ display: block; }}
    .ov-header {{
      display: flex;
      justify-content: space-between;
      align-items: center;
      margin-bottom: 20px;
      color: #fff;
    }}
    .ov-header h2 {{ margin: 0; font-size: 20px; }}
    .ov-grid {{
      display: grid;
      grid-template-columns: repeat(auto-fill, minmax(255px, 1fr));
      gap: 12px;
    }}
    .ov-card {{
      text-align: left;
      background: #262320;
      border: 1px solid #3D3833;
      border-radius: 10px;
      padding: 13px 15px;
      color: #F5F5F4;
      font-family: inherit;
      cursor: pointer;
      display: flex;
      flex-direction: column;
      gap: 6px;
      transition: border-color .15s, background .15s;
    }}
    .ov-card:hover {{ border-color: #A78BFA; background: #2F2A3A; }}
    .ov-card.current {{ border-color: var(--violet); background: #332654; }}
    .ov-top {{ display: flex; justify-content: space-between; align-items: center; gap: 8px; }}
    .ov-right-tags {{ display: flex; align-items: center; gap: 6px; }}
    .ov-num {{ font-family: var(--font-mono); font-size: 12px; color: #C4B5FD; font-weight: 700; }}
    .ov-role {{ font-size: 10.5px; font-weight: 800; padding: 2px 7px; border-radius: 999px; }}
    .ov-r-concept {{ background: rgba(139,92,246,0.22); color: #DDD6FE; }}
    .ov-r-handson {{ background: rgba(20,184,166,0.22); color: #99F6E4; }}
    .ov-r-pitfall {{ background: rgba(245,158,11,0.22); color: #FDE68A; }}
    .ov-r-checkpoint {{ background: rgba(59,130,246,0.22); color: #BFDBFE; }}
    .ov-pdf {{ font-family: var(--font-mono); font-size: 11px; color: #FDE68A; background: rgba(251,191,36,0.14); padding: 2px 7px; border-radius: 999px; font-weight: 700; }}
    .ov-unit {{ font-size: 11.5px; color: #5EEAD4; font-weight: 700; }}
    .ov-title {{ font-size: 14.5px; font-weight: 700; line-height: 1.38; }}

    /* ================= SLIDE CANVAS STYLES (1920x1080) ================= */
    .slide {{
      display: none;
      position: absolute;
      inset: 0;
      background: var(--paper);
      padding: 60px 88px 86px;
      flex-direction: column;
      justify-content: space-between;
    }}
    .slide.active {{ display: flex; }}
    .slide.kind-section {{
      background: var(--dark-card);
      color: #F8F7FC;
    }}
    .slide-inner {{
      flex: 1;
      display: flex;
      flex-direction: column;
      justify-content: center;
      min-height: 0;
    }}
    .slide-foot {{
      position: absolute;
      left: 88px; right: 88px; bottom: 26px;
      display: flex;
      justify-content: space-between;
      align-items: center;
      font-size: 18px;
      color: var(--muted);
      border-top: 1px solid var(--border);
      padding-top: 12px;
    }}
    .slide.kind-section .slide-foot {{
      color: #A7A2C2;
      border-top-color: rgba(255,255,255,0.14);
    }}
    .foot-right {{
      display: flex;
      align-items: center;
      gap: 20px;
    }}
    .foot-pdf {{
      text-decoration: none;
      font-family: var(--font-mono);
      font-size: 18px;
      font-weight: 700;
      color: var(--violet-dark);
      background: var(--violet-soft);
      border: 1.5px solid #DDD6FE;
      padding: 4px 16px;
      border-radius: 999px;
      transition: background .15s, color .15s;
    }}
    .foot-pdf:hover {{
      background: var(--violet);
      color: #FFFFFF;
      border-color: var(--violet);
    }}
    .slide.kind-section .foot-pdf {{
      color: #CCFBF1;
      background: rgba(15, 118, 110, 0.35);
      border-color: rgba(94, 234, 212, 0.45);
    }}
    .slide.kind-section .foot-pdf:hover {{
      background: var(--teal);
      color: #FFFFFF;
    }}
    .foot-page {{ font-family: var(--font-mono); font-weight: 700; }}

    code {{
      font-family: var(--font-mono);
      font-size: 0.88em;
      background: #EFECE6;
      color: var(--violet-dark);
      padding: 2px 8px;
      border-radius: 6px;
    }}
    .slide.kind-section code {{
      background: rgba(167, 139, 250, 0.18);
      color: #DDD6FE;
    }}

    /* Headings + Slide Archetype Badges */
    .slide-head {{ margin-bottom: 26px; }}
    .head-meta {{
      display: flex;
      align-items: center;
      gap: 14px;
      margin-bottom: 8px;
    }}
    .unit-tag {{
      display: inline-block;
      font-family: var(--font-mono);
      font-size: 17px;
      font-weight: 700;
      letter-spacing: 0.1em;
      color: var(--violet);
    }}
    .role-badge {{
      display: inline-block;
      font-size: 16px;
      font-weight: 800;
      padding: 3px 14px;
      border-radius: 999px;
      letter-spacing: 0.04em;
    }}
    .rb-concept {{ background: var(--violet-soft); color: var(--violet-dark); border: 1.5px solid #DDD6FE; }}
    .rb-handson {{ background: var(--teal-soft); color: #0F766E; border: 1.5px solid #99F6E4; }}
    .rb-pitfall {{ background: var(--warn-soft); color: var(--warn); border: 1.5px solid #FCD34D; }}
    .rb-checkpoint {{ background: #EFF6FF; color: #1D4ED8; border: 1.5px solid #BFDBFE; }}
    .slide-head h2 {{
      margin: 0;
      font-size: 42px;
      line-height: 1.24;
      font-weight: 800;
      color: var(--ink);
      text-wrap: pretty;
    }}

    /* Copy Guide Strip */
    .copy-guide {{
      margin-top: 18px;
      background: #FFFDF7;
      border: 2px dashed #C4B5FD;
      border-radius: 12px;
      padding: 12px 22px;
      font-size: 20px;
      line-height: 1.45;
      color: var(--ink);
    }}

    /* Bad Strip */
    .bad-strip {{
      background: var(--red-soft);
      border: 1.5px solid #FCA5A5;
      color: var(--red);
      border-radius: 10px;
      padding: 11px 16px;
      font-size: 19px;
      font-weight: 700;
      line-height: 1.4;
    }}

    /* Cover Slide */
    .cover-grid {{
      display: grid;
      grid-template-columns: 1.45fr 0.75fr;
      gap: 64px;
      align-items: center;
    }}
    .eyebrow {{
      font-family: var(--font-mono);
      font-size: 20px;
      font-weight: 700;
      letter-spacing: 0.14em;
      color: var(--violet);
      margin-bottom: 22px;
    }}
    .cover-title {{
      margin: 0 0 28px;
      font-size: 80px;
      line-height: 1.15;
      font-weight: 900;
      letter-spacing: -0.02em;
      color: var(--ink);
    }}
    .cover-title .accent {{ color: var(--violet); }}
    .cover-sub {{
      margin: 0 0 38px;
      font-size: 28px;
      line-height: 1.6;
      color: var(--muted);
      text-wrap: pretty;
    }}
    .tool-row {{ display: flex; flex-wrap: wrap; gap: 14px; }}
    .pill-solid {{
      background: var(--violet);
      color: #fff;
      font-size: 22px;
      font-weight: 700;
      padding: 10px 24px;
      border-radius: 999px;
    }}
    .pill-outline {{
      background: var(--surface);
      border: 2px solid var(--border);
      color: var(--ink);
      font-size: 21px;
      font-weight: 600;
      padding: 10px 22px;
      border-radius: 999px;
    }}
    .cover-side {{
      display: flex;
      flex-direction: column;
      gap: 24px;
    }}
    .stat-block {{
      background: var(--surface);
      border: 2px solid var(--border);
      border-radius: 20px;
      padding: 28px 34px;
    }}
    .stat-num {{
      font-size: 62px;
      font-weight: 900;
      line-height: 1.05;
      color: var(--violet);
    }}
    .stat-unit {{ font-size: 26px; font-weight: 700; margin-left: 8px; color: var(--ink); }}
    .stat-label {{ font-size: 22px; color: var(--muted); margin-top: 8px; font-weight: 600; }}

    /* Section Divider Slide */
    .section-layout {{ max-width: 1480px; }}
    .sec-meta {{
      font-family: var(--font-mono);
      font-size: 22px;
      font-weight: 700;
      letter-spacing: 0.14em;
      color: #5EEAD4;
      margin-bottom: 20px;
    }}
    .sec-title {{
      margin: 0 0 24px;
      font-size: 82px;
      line-height: 1.15;
      font-weight: 900;
      color: #FFFFFF;
    }}
    .sec-lead {{
      margin: 0 0 48px;
      font-size: 31px;
      line-height: 1.55;
      color: #D6D3E6;
      max-width: 1280px;
    }}
    .sec-goals {{
      display: flex;
      flex-direction: column;
      gap: 20px;
    }}
    .goal-item {{
      display: flex;
      align-items: center;
      gap: 22px;
      font-size: 27px;
      line-height: 1.45;
      background: rgba(255,255,255,0.06);
      border: 1px solid rgba(255,255,255,0.12);
      padding: 20px 28px;
      border-radius: 16px;
      color: #F4F3FA;
    }}
    .goal-item span {{
      font-family: var(--font-mono);
      font-weight: 800;
      font-size: 22px;
      color: #C4B5FD;
      background: rgba(109,40,217,0.35);
      padding: 6px 14px;
      border-radius: 10px;
      flex-shrink: 0;
    }}

    /* Roadmap */
    .roadmap-split {{
      display: grid;
      grid-template-columns: 1fr 1fr;
      gap: 32px;
      margin-bottom: 24px;
    }}
    .half-panel {{
      background: var(--surface);
      border: 2px solid var(--border);
      border-radius: 20px;
      overflow: hidden;
    }}
    .half-banner {{
      padding: 16px 28px;
      font-size: 23px;
      font-weight: 800;
      color: #fff;
    }}
    .half-banner.violet {{ background: var(--violet); }}
    .half-banner.teal {{ background: var(--teal); }}
    .timeline-list {{ padding: 22px 26px; display: flex; flex-direction: column; gap: 20px; }}
    .tl-item {{ display: flex; gap: 18px; align-items: flex-start; }}
    .tl-time {{
      font-family: var(--font-mono);
      font-size: 18px;
      font-weight: 700;
      color: var(--violet-dark);
      background: var(--violet-soft);
      padding: 5px 11px;
      border-radius: 8px;
      flex-shrink: 0;
      margin-top: 2px;
    }}
    .tl-item strong {{ font-size: 23px; display: block; margin-bottom: 4px; }}
    .tl-item p {{ margin: 0; font-size: 20px; color: var(--muted); line-height: 1.45; }}

    .bottom-strip {{
      background: var(--surface);
      border: 2px solid var(--border);
      border-radius: 14px;
      padding: 16px 26px;
      font-size: 22px;
      line-height: 1.5;
      color: var(--ink);
    }}

    /* 4-column grids */
    .cards-4 {{
      display: grid;
      grid-template-columns: repeat(4, 1fr);
      gap: 22px;
      margin-bottom: 26px;
    }}
    .cards-4.tight-cards {{ margin-bottom: 20px; gap: 18px; }}
    .check-card, .tool-card {{
      background: var(--surface);
      border: 2px solid var(--border);
      border-radius: 18px;
      padding: 24px 22px;
    }}
    .check-card.highlight-v {{ border-color: #C4B5FD; background: #FAF8FF; }}
    .tool-card {{ padding: 18px 20px; }}
    .tc-icon {{
      display: inline-flex;
      align-items: center;
      justify-content: center;
      width: 44px; height: 44px;
      border-radius: 12px;
      background: var(--violet-soft);
      color: var(--violet-dark);
      font-size: 22px;
      font-weight: 800;
      margin-bottom: 10px;
    }}
    .tool-card h4 {{ margin: 0 0 6px; font-size: 23px; }}
    .tool-card p {{ margin: 0; font-size: 19px; line-height: 1.45; color: var(--muted); }}
    .num-badge {{
      font-family: var(--font-mono);
      font-size: 20px;
      font-weight: 800;
      color: var(--violet);
      margin-bottom: 12px;
    }}
    .check-card h3 {{ margin: 0 0 10px; font-size: 25px; }}
    .check-card p {{ margin: 0; font-size: 20px; line-height: 1.5; color: var(--muted); }}

    .callout-bar {{
      border-radius: 16px;
      padding: 20px 28px;
      font-size: 22px;
      line-height: 1.5;
      display: flex;
      flex-direction: column;
      gap: 6px;
    }}
    .callout-bar.teal {{ background: var(--teal-soft); border: 2px solid #99F6E4; color: #115E59; }}
    .callout-bar.violet {{ background: var(--violet-soft); border: 2px solid #DDD6FE; color: var(--violet-dark); }}
    .callout-bar.warn {{ background: var(--warn-soft); border: 2px solid #FCD34D; color: #92400E; }}

    /* 4-layer flow */
    .flow-4 {{
      display: flex;
      align-items: stretch;
      gap: 14px;
      margin-bottom: 24px;
    }}
    .flow-stage {{
      flex: 1;
      background: var(--surface);
      border: 2px solid var(--border);
      border-radius: 20px;
      padding: 26px 22px;
      display: flex;
      flex-direction: column;
    }}
    .flow-stage.s2 {{ border-color: #C4B5FD; background: #FAF8FF; }}
    .flow-stage.s3 {{ border-color: #99F6E4; background: #F3FDFA; }}
    .stage-no {{ font-family: var(--font-mono); font-size: 16px; font-weight: 700; color: var(--muted); margin-bottom: 8px; }}
    .flow-stage h3 {{ margin: 0 0 6px; font-size: 28px; }}
    .stage-meta {{ font-size: 20px; font-weight: 700; color: var(--violet); margin-bottom: 12px; }}
    .flow-stage p {{ margin: 0 0 18px; font-size: 21px; color: var(--muted); flex: 1; }}
    .stage-ex {{
      font-family: var(--font-mono);
      font-size: 18px;
      font-weight: 700;
      background: var(--paper);
      padding: 9px 12px;
      border-radius: 10px;
      text-align: center;
    }}
    .flow-arrow {{
      display: flex;
      align-items: center;
      font-size: 36px;
      font-weight: 800;
      color: var(--violet);
    }}
    .compare-strip {{
      display: grid;
      grid-template-columns: 1fr 1fr;
      gap: 22px;
    }}
    .compare-strip > div {{
      background: var(--surface);
      border: 2px solid var(--border);
      border-radius: 16px;
      padding: 18px 24px;
      font-size: 21px;
      line-height: 1.5;
    }}

    /* 2x2 grids */
    .grid-2x2 {{
      display: grid;
      grid-template-columns: 1fr 1fr;
      gap: 26px;
    }}
    .vocab-card {{
      background: var(--surface);
      border: 2px solid var(--border);
      border-radius: 20px;
      padding: 32px 34px;
    }}
    .vocab-card.highlight-v {{ border-color: #C4B5FD; background: #FAF8FF; }}
    .vocab-card.highlight-t {{ border-color: #99F6E4; background: #F4FDFA; }}
    .vocab-top {{ display: flex; justify-content: space-between; align-items: baseline; margin-bottom: 14px; }}
    .vocab-en {{ font-family: var(--font-mono); font-size: 34px; font-weight: 800; color: var(--violet); }}
    .vocab-zh {{ font-size: 23px; font-weight: 700; color: var(--ink); }}
    .vocab-card p {{ margin: 0; font-size: 23px; line-height: 1.6; color: var(--muted); }}

    /* Splits */
    .split-60-40 {{ display: grid; grid-template-columns: 1.32fr 0.98fr; gap: 30px; align-items: stretch; }}
    .split-35-65 {{ display: grid; grid-template-columns: 0.78fr 1.22fr; gap: 28px; align-items: stretch; }}
    .split-2 {{ display: grid; grid-template-columns: 1fr 1fr; gap: 28px; align-items: stretch; }}
    .vs-stack {{ display: flex; flex-direction: column; gap: 20px; justify-content: space-between; }}

    .step-panel, .panel-card {{
      background: var(--surface);
      border: 2px solid var(--border);
      border-radius: 20px;
      padding: 28px 32px;
    }}
    .step-panel.compact-pad, .panel-card.compact-pad {{ padding: 22px 26px; }}
    .step-panel h3, .panel-card h3 {{ margin: 0 0 16px; font-size: 25px; }}
    .big-steps {{ margin: 0; padding-left: 28px; display: flex; flex-direction: column; gap: 16px; font-size: 22px; line-height: 1.5; }}
    .big-steps.compact-list {{ gap: 12px; font-size: 21px; }}
    .kv-grid {{
      display: grid;
      grid-template-columns: 1fr 1fr;
      gap: 8px 12px;
      margin-top: 8px;
    }}
    .kv-grid span {{
      font-size: 18.5px;
      background: var(--paper);
      padding: 7px 11px;
      border-radius: 8px;
      line-height: 1.4;
    }}

    .bubble-mock {{
      background: var(--dark-card);
      color: #F4F3FA;
      border-radius: 20px;
      padding: 26px 30px;
      display: flex;
      flex-direction: column;
      justify-content: center;
    }}
    .mock-head {{ font-family: var(--font-mono); font-size: 20px; font-weight: 700; color: #5EEAD4; margin-bottom: 18px; }}
    .mock-row {{
      display: flex;
      justify-content: space-between;
      gap: 16px;
      padding: 12px 0;
      border-bottom: 1px solid rgba(255,255,255,0.1);
      font-size: 20px;
    }}
    .mock-row:last-child {{ border-bottom: none; }}
    .mock-row .k {{ font-family: var(--font-mono); color: #C4B5FD; font-weight: 700; }}
    .mock-row .v {{ color: #E7E5F2; text-align: right; }}

    /* Role boxes & Code Compare */
    .role-box {{
      border-radius: 14px;
      padding: 18px 22px;
      margin-bottom: 16px;
    }}
    .role-box:last-child {{ margin-bottom: 0; }}
    .role-box.violet-soft {{ background: var(--violet-soft); }}
    .role-box.teal-soft {{ background: var(--teal-soft); }}
    .role-box.warn-soft {{ background: var(--warn-soft); }}
    .role-title {{ font-size: 22px; font-weight: 800; margin-bottom: 6px; }}
    .role-box p {{ margin: 0; font-size: 20px; line-height: 1.5; }}

    .code-compare {{
      border-radius: 14px;
      overflow: hidden;
      border: 2px solid var(--border);
    }}
    .code-compare.ok {{ border-color: #6EE7B7; }}
    .cc-label {{ padding: 10px 16px; font-size: 19px; font-weight: 700; }}
    .code-compare.ok .cc-label {{ background: var(--teal-soft); color: #065F46; }}
    .code-compare pre {{
      margin: 0;
      padding: 14px 18px;
      background: var(--dark-card);
      color: #F4F3FA;
      font-family: var(--font-mono);
      font-size: 19px;
      line-height: 1.5;
      white-space: pre-wrap;
    }}

    /* Tables */
    .deck-table {{
      width: 100%;
      border-collapse: collapse;
      background: var(--surface);
      border: 2px solid var(--border);
      border-radius: 16px;
      overflow: hidden;
      font-size: 21px;
      line-height: 1.45;
    }}
    .deck-table.compact {{ font-size: 19.5px; }}
    .deck-table.micro {{ font-size: 18.5px; line-height: 1.4; }}
    .deck-table thead th {{
      background: #EFECE6;
      text-align: left;
      padding: 13px 18px;
      font-weight: 800;
      border-bottom: 2px solid var(--border);
    }}
    .deck-table tbody td {{
      padding: 12px 18px;
      border-bottom: 1px solid var(--border);
      vertical-align: top;
    }}
    .deck-table.micro thead th {{ padding: 10px 14px; }}
    .deck-table.micro tbody td {{ padding: 10px 14px; }}
    .deck-table tbody tr:last-child td {{ border-bottom: none; }}
    .deck-table tr.row-v td {{ background: #FAF8FF; }}
    .deck-table tr.row-t td {{ background: #F2FDF9; }}
    .deck-table.big-matrix {{ margin-bottom: 24px; font-size: 23px; }}
    .deck-table.big-matrix td, .deck-table.big-matrix th {{ padding: 18px 22px; }}
    .deck-table td.yes {{ color: #065F46; font-weight: 800; }}
    .deck-table td.no {{ color: var(--muted); font-weight: 600; }}
    .deck-table small {{ color: var(--muted); font-size: 0.88em; }}

    /* Test cards & 3-col cards */
    .config-strip {{
      display: flex;
      justify-content: space-between;
      align-items: center;
      gap: 16px;
      background: var(--surface);
      border: 2px solid var(--border);
      border-radius: 14px;
      padding: 14px 24px;
      font-size: 21px;
      margin-bottom: 22px;
    }}
    .cards-3 {{
      display: grid;
      grid-template-columns: repeat(3, 1fr);
      gap: 24px;
      margin-bottom: 22px;
    }}
    .test-card, .route-card, .skel-card {{
      background: var(--surface);
      border: 2px solid var(--border);
      border-radius: 20px;
      padding: 24px 24px;
      display: flex;
      flex-direction: column;
    }}
    .tc-head, .rc-tag, .sk-badge {{
      font-family: var(--font-mono);
      font-size: 17px;
      font-weight: 800;
      margin-bottom: 10px;
    }}
    .tc-red .tc-head {{ color: var(--red); }}
    .tc-violet .tc-head {{ color: var(--violet); }}
    .tc-gray .tc-head {{ color: var(--muted); }}
    .test-card h4, .route-card h3, .skel-card h3 {{ margin: 0 0 12px; font-size: 25px; line-height: 1.35; }}
    .test-card p, .route-card p, .skel-card p {{ margin: 0 0 18px; font-size: 20px; line-height: 1.5; color: var(--muted); flex: 1; }}
    .tc-flags {{ display: flex; flex-direction: column; gap: 8px; }}
    .flag {{
      font-family: var(--font-mono);
      font-size: 18px;
      font-weight: 700;
      padding: 8px 12px;
      border-radius: 10px;
    }}
    .flag.on {{ background: var(--teal-soft); color: #065F46; }}
    .flag.off {{ background: #F1EFEA; color: var(--muted); }}

    /* Architecture canvas */
    .arch-canvas {{
      background: var(--surface);
      border: 2px solid var(--border);
      border-radius: 22px;
      padding: 36px 42px;
      display: flex;
      flex-direction: column;
      gap: 32px;
    }}
    .arch-main-chain {{
      display: flex;
      align-items: center;
      justify-content: space-between;
    }}
    .mod-node {{
      background: var(--surface-soft);
      border: 3px solid var(--border);
      border-radius: 16px;
      padding: 16px 14px;
      min-width: 220px;
      flex: 1;
      text-align: center;
    }}
    .mod-node span {{
      display: inline-block;
      font-family: var(--font-mono);
      font-size: 17px;
      font-weight: 800;
      padding: 3px 12px;
      border-radius: 999px;
      margin-bottom: 6px;
      background: var(--violet);
      color: #fff;
    }}
    .mod-node.n-gmail span {{ background: #DC2626; }}
    .mod-node.n-ai span {{ background: #2563EB; }}
    .mod-node.n-json span {{ background: #D97706; }}
    .mod-node.n-router span {{ background: var(--violet); }}
    .mod-node.n-sheets span {{ background: #15803D; }}
    .mod-node.n-docs span {{ background: #1D4ED8; }}
    .mod-node strong {{ display: block; font-size: 24px; margin-bottom: 4px; }}
    .mod-node small {{ display: block; font-size: 18px; color: var(--muted); line-height: 1.38; }}
    .mod-node.wide {{
      flex: 1;
      text-align: left;
      display: flex;
      align-items: center;
      gap: 18px;
      padding: 14px 22px;
    }}
    .mod-node.wide span {{ margin-bottom: 0; }}
    .mod-node.wide strong {{ margin-bottom: 0; font-size: 22px; min-width: 280px; }}
    .arch-line {{ flex: 0 0 32px; height: 4px; background: #C4B5FD; }}
    .arch-line.short {{ flex: 0 0 42px; }}
    .arch-branches {{
      display: flex;
      flex-direction: column;
      gap: 14px;
      padding-left: 54px;
      border-left: 4px dashed #C4B5FD;
    }}
    .branch-row {{ display: flex; align-items: center; gap: 0; }}
    .filter-pill {{
      width: 440px;
      flex-shrink: 0;
      font-size: 20px;
      font-weight: 700;
      padding: 12px 20px;
      border-radius: 12px;
      border: 2px solid var(--border);
    }}
    .filter-pill.f-all {{ background: #F0FDF4; border-color: #86EFAC; color: #166534; }}
    .filter-pill.f-warn {{ background: var(--warn-soft); border-color: #FCD34D; color: #92400E; }}
    .filter-pill.f-teal {{ background: var(--violet-soft); border-color: #C4B5FD; color: var(--violet-dark); }}

    /* Lists & badges */
    .step-badge {{
      display: inline-block;
      font-size: 20px;
      font-weight: 800;
      padding: 8px 18px;
      border-radius: 10px;
      margin-bottom: 16px;
      color: #fff;
    }}
    .step-badge.violet {{ background: var(--violet); }}
    .step-badge.teal {{ background: var(--teal); }}
    .clean-list {{
      margin: 0 0 16px;
      padding-left: 26px;
      display: flex;
      flex-direction: column;
      gap: 11px;
      font-size: 21px;
      line-height: 1.48;
    }}
    .lead-note {{ font-size: 21px; line-height: 1.5; color: var(--ink); margin: 0 0 16px; background: var(--paper); padding: 14px 18px; border-radius: 12px; }}
    .mini-check {{
      background: var(--teal-soft);
      color: #065F46;
      font-size: 19.5px;
      font-weight: 700;
      padding: 13px 18px;
      border-radius: 12px;
      line-height: 1.45;
    }}
    .rc-tag {{ color: var(--violet); }}

    /* Kit items & Zones */
    .kit-item {{
      display: flex;
      gap: 18px;
      align-items: flex-start;
      padding: 15px 0;
      border-bottom: 1px solid var(--border);
    }}
    .kit-item:last-child {{ border-bottom: none; }}
    .kit-item span {{
      width: 40px; height: 40px;
      border-radius: 11px;
      background: var(--violet);
      color: #fff;
      font-family: var(--font-mono);
      font-size: 20px;
      font-weight: 800;
      display: flex;
      align-items: center;
      justify-content: center;
      flex-shrink: 0;
    }}
    .kit-item strong {{ font-size: 22px; display: block; margin-bottom: 3px; }}
    .kit-item p {{ margin: 0; font-size: 19.5px; color: var(--muted); line-height: 1.45; }}

    .zone-card {{
      border-radius: 20px;
      overflow: hidden;
      border: 2px solid var(--border);
      background: var(--surface);
    }}
    .zone-card.safe {{ border-color: #6EE7B7; }}
    .zone-card.danger {{ border-color: #FCA5A5; }}
    .zone-head {{ padding: 18px 26px; font-size: 24px; font-weight: 800; }}
    .zone-card.safe .zone-head {{ background: var(--teal-soft); color: #065F46; }}
    .zone-card.danger .zone-head {{ background: var(--red-soft); color: var(--red); }}
    .zone-card ul {{
      margin: 0;
      padding: 22px 30px 22px 48px;
      display: flex;
      flex-direction: column;
      gap: 14px;
      font-size: 21px;
      line-height: 1.48;
    }}

    /* Dark Cards, Before/After, Tree */
    .panel-card.dark-card {{
      background: var(--dark-card);
      border-color: #35304D;
      color: #F4F3FA;
    }}
    .panel-card.dark-card h3 {{ color: #5EEAD4; }}
    .dark-steps {{
      margin: 0 0 22px;
      padding-left: 28px;
      display: flex;
      flex-direction: column;
      gap: 16px;
      font-size: 22px;
      line-height: 1.5;
    }}
    .panel-card.dark-card code {{ background: rgba(167,139,250,0.2); color: #DDD6FE; }}
    .dark-tip {{
      background: rgba(94, 234, 212, 0.14);
      border: 1px solid rgba(94, 234, 212, 0.35);
      color: #CCFBF1;
      padding: 15px 20px;
      border-radius: 12px;
      font-size: 20px;
      line-height: 1.48;
    }}
    .before-after-box {{
      background: rgba(255,255,255,0.06);
      border: 1px solid rgba(255,255,255,0.14);
      border-radius: 14px;
      padding: 16px 20px;
      margin-bottom: 16px;
    }}
    .before-after-box.ok {{
      background: rgba(16,185,129,0.12);
      border-color: rgba(52,211,153,0.4);
    }}
    .ba-label {{ font-size: 18px; font-weight: 800; color: #C4B5FD; margin-bottom: 6px; }}
    .before-after-box.ok .ba-label {{ color: #5EEAD4; }}
    .before-after-box p {{ margin: 0; font-size: 20px; line-height: 1.5; color: #F4F3FA; }}

    .tree-list {{ display: flex; flex-direction: column; gap: 12px; }}
    .tree-row {{
      display: flex;
      gap: 16px;
      align-items: flex-start;
      background: rgba(255,255,255,0.06);
      border: 1px solid rgba(255,255,255,0.12);
      border-radius: 12px;
      padding: 12px 16px;
    }}
    .tree-row span {{
      font-family: var(--font-mono);
      font-size: 18px;
      font-weight: 800;
      color: #5EEAD4;
      background: rgba(15,118,110,0.35);
      padding: 4px 10px;
      border-radius: 8px;
      flex-shrink: 0;
    }}
    .tree-row strong {{ font-size: 21px; display: block; margin-bottom: 2px; color: #fff; }}
    .tree-row p {{ margin: 0; font-size: 18px; color: #D6D3E6; line-height: 1.4; }}

    /* Skeleton featured */
    .skel-card.featured {{ border-color: var(--violet); background: #FAF8FF; }}
    .sk-badge {{ color: var(--violet); }}
    .sk-use {{
      background: var(--paper);
      padding: 13px 16px;
      border-radius: 12px;
      font-size: 19px;
      font-weight: 600;
      color: var(--ink);
    }}

    /* Traffic Light & QA */
    .light-row {{
      display: flex;
      gap: 18px;
      align-items: flex-start;
      padding: 15px 18px;
      border-radius: 14px;
      margin-bottom: 14px;
    }}
    .light-row:last-child {{ margin-bottom: 0; }}
    .light-row.g {{ background: #ECFDF5; }}
    .light-row.y {{ background: #FFFBEB; }}
    .light-row.r {{ background: #FEF2F2; }}
    .light-row span {{
      font-size: 19px;
      font-weight: 800;
      padding: 5px 13px;
      border-radius: 999px;
      color: #fff;
      flex-shrink: 0;
    }}
    .light-row.g span {{ background: #059669; }}
    .light-row.y span {{ background: #D97706; }}
    .light-row.r span {{ background: #DC2626; }}
    .light-row strong {{ font-size: 21px; display: block; margin-bottom: 3px; }}
    .light-row p {{ margin: 0; font-size: 19px; line-height: 1.45; color: var(--ink); }}

    .qa-box {{
      background: var(--paper);
      border-radius: 12px;
      padding: 15px 18px;
      margin-bottom: 14px;
    }}
    .qa-box:last-child {{ margin-bottom: 0; }}
    .qa-box strong {{ display: block; font-size: 21px; color: var(--violet-dark); margin-bottom: 5px; }}
    .qa-box p {{ margin: 0; font-size: 19px; line-height: 1.48; color: var(--ink); }}

    /* Wrap-up Slide */
    .ho-box {{
      background: var(--surface);
      border: 2px solid var(--border);
      border-radius: 20px;
      padding: 28px 26px;
    }}
    .ho-num {{ font-family: var(--font-mono); font-size: 32px; font-weight: 900; color: var(--violet); margin-bottom: 10px; }}
    .ho-box h4 {{ margin: 0 0 12px; font-size: 26px; }}
    .ho-box p {{ margin: 0; font-size: 20px; line-height: 1.55; color: var(--muted); }}
    .closing-cta {{
      background: var(--dark-card);
      color: #fff;
      border-radius: 20px;
      padding: 30px 38px;
      display: flex;
      justify-content: space-between;
      align-items: center;
      gap: 30px;
    }}
    .closing-cta h3 {{ margin: 0 0 10px; font-size: 28px; color: #fff; }}
    .closing-cta p {{ margin: 0; font-size: 21px; color: #D6D3E6; line-height: 1.5; }}
    .closing-cta code {{ background: rgba(167,139,250,0.22); color: #DDD6FE; }}
    .closing-links {{ display: flex; gap: 14px; flex-shrink: 0; }}
    .cta-btn {{
      text-decoration: none;
      font-size: 21px;
      font-weight: 700;
      padding: 15px 24px;
      border-radius: 12px;
    }}
    .cta-btn.primary {{ background: var(--violet); color: #fff; }}
    .cta-btn.ghost {{ border: 2px solid rgba(255,255,255,0.35); color: #fff; }}

    @media (max-width: 900px) {{
      .chrome-center {{ display: none; }}
    }}

    @media print {{
      @page {{ size: 1920px 1080px; margin: 0; }}
      html, body {{ overflow: visible; background: #fff; width: auto; height: auto; }}
      .deck-chrome, .deck-footer, .notes-bar, .overview-modal {{ display: none !important; }}
      .stage-viewport {{ position: static; display: block; overflow: visible; }}
      .stage {{ width: 1920px; height: auto; transform: none !important; box-shadow: none; }}
      .slide {{
        display: flex !important;
        position: relative;
        width: 1920px;
        height: 1080px;
        page-break-after: always;
        break-after: page;
      }}
    }}
  </style>
</head>
<body>
  <header class="deck-chrome">
    <div class="chrome-left">
      <a class="chrome-link" href="{asset_prefix}/index.html">← 回學員網頁講義</a>
      <a class="chrome-link" id="chromePdfLink" href="{asset_prefix}/Make-6hrs-學員講義.pdf#page=1" target="_blank" rel="noopener">對應 PDF：p.1</a>
    </div>
    <nav class="chrome-center" aria-label="單元快速跳轉">
      {unit_btns}
    </nav>
    <div class="chrome-right">
      {notes_btn_html}<button type="button" class="ctrl-btn" id="gridBtn" title="全頁總覽 (G)">總覽 (G)</button>
      <button type="button" class="ctrl-btn" id="fsBtn" title="全螢幕簡報 (F)">全螢幕 (F)</button>
    </div>
  </header>

  <main class="stage-viewport" id="viewport">
    <div class="stage" id="stage">
      {"".join(slide_html)}
    </div>
  </main>
{notes_bar_html}
  <section class="overview-modal" id="overviewModal" aria-label="投影片總覽">
    <div class="ov-header">
      <h2>全課 {total} 頁投影片總覽（點選直接跳轉，按 Esc 關閉）</h2>
      <button type="button" class="ctrl-btn" id="closeGridBtn">關閉 (Esc)</button>
    </div>
    <div class="ov-grid" id="ovGrid">
      {grid_cards_html}
    </div>
  </section>

  <footer class="deck-footer">
    <div class="progress-track"><div class="progress-fill" id="progressFill"></div></div>
    <div>{shortcut_hint}</div>
    <div class="nav-arrows">
      <button type="button" class="ctrl-btn" id="prevBtn">← 上一頁</button>
      <span class="page-indicator" id="pageIndicator">01 / {total:02d}</span>
      <button type="button" class="ctrl-btn" id="nextBtn">下一頁 →</button>
    </div>
  </footer>

  <script>
    (function() {{
      const STORAGE_KEY = "make6hrs_slide_idx_v2";
      const ASSET_PREFIX = "{asset_prefix}";
      const slides = Array.from(document.querySelectorAll(".slide"));
      const unitPills = Array.from(document.querySelectorAll(".unit-pill"));
      const ovCards = Array.from(document.querySelectorAll(".ov-card"));
      const stage = document.getElementById("stage");
      const viewport = document.getElementById("viewport");
      const progressFill = document.getElementById("progressFill");
      const pageIndicator = document.getElementById("pageIndicator");
      const notesBar = document.getElementById("notesBar");
      const notesText = document.getElementById("notesText");
      const chromePdfLink = document.getElementById("chromePdfLink");
      const notesBtn = document.getElementById("notesBtn");
      const gridBtn = document.getElementById("gridBtn");
      const closeGridBtn = document.getElementById("closeGridBtn");
      const overviewModal = document.getElementById("overviewModal");
      const fsBtn = document.getElementById("fsBtn");
      const total = slides.length;
      let current = 1;

      function fitStage() {{
        const vw = viewport.clientWidth - 28;
        const vh = viewport.clientHeight - 24;
        const scale = Math.min(vw / 1920, vh / 1080);
        stage.style.transform = `scale(${{Math.max(scale, 0.15)}})`;
      }}

      function goTo(idx) {{
        current = Math.max(1, Math.min(total, idx));
        slides.forEach(s => s.classList.toggle("active", Number(s.dataset.index) === current));
        const activeSlide = slides[current - 1];
        const unit = activeSlide.dataset.unit;
        unitPills.forEach(p => p.classList.toggle("active", p.dataset.unit === unit));
        ovCards.forEach(c => c.classList.toggle("current", Number(c.dataset.jump) === current));
        progressFill.style.width = `${{(current / total) * 100}}%`;
        pageIndicator.textContent = `${{String(current).padStart(2, "0")}} / ${{String(total).padStart(2, "0")}}`;
        if (notesText) {{
          notesText.textContent = activeSlide.dataset.notes || "";
        }}
        if (chromePdfLink) {{
          const pl = activeSlide.dataset.pdfLabel || "p.1";
          const pp = activeSlide.dataset.pdfPage || "1";
          chromePdfLink.textContent = `對應 PDF：${{pl}}`;
          chromePdfLink.href = `${{ASSET_PREFIX}}/Make-6hrs-學員講義.pdf#page=${{pp}}`;
        }}
        try {{ localStorage.setItem(STORAGE_KEY, String(current)); }} catch (e) {{}}
        history.replaceState(null, "", `#s=${{current}}`);
      }}

      function toggleNotes() {{
        if (!notesBar || !notesBtn) return;
        const open = notesBar.classList.toggle("open");
        viewport.classList.toggle("notes-open", open);
        notesBtn.classList.toggle("on", open);
        fitStage();
      }}

      function toggleGrid(force) {{
        const open = typeof force === "boolean"
          ? overviewModal.classList.toggle("open", force)
          : overviewModal.classList.toggle("open");
        gridBtn.classList.toggle("on", open);
      }}

      function toggleFullscreen() {{
        if (!document.fullscreenElement) {{
          document.documentElement.requestFullscreen().catch(() => {{}});
        }} else {{
          document.exitFullscreen().catch(() => {{}});
        }}
      }}

      document.getElementById("prevBtn").addEventListener("click", () => goTo(current - 1));
      document.getElementById("nextBtn").addEventListener("click", () => goTo(current + 1));
      if (notesBtn) notesBtn.addEventListener("click", toggleNotes);
      gridBtn.addEventListener("click", () => toggleGrid());
      closeGridBtn.addEventListener("click", () => toggleGrid(false));
      fsBtn.addEventListener("click", toggleFullscreen);

      unitPills.forEach(p => p.addEventListener("click", () => {{
        toggleGrid(false);
        goTo(Number(p.dataset.jump));
      }}));
      ovCards.forEach(c => c.addEventListener("click", () => {{
        toggleGrid(false);
        goTo(Number(c.dataset.jump));
      }}));

      document.addEventListener("keydown", (e) => {{
        if (e.key === "Escape" && overviewModal.classList.contains("open")) {{
          toggleGrid(false); return;
        }}
        if (e.key === "ArrowRight" || e.key === " " || e.key === "PageDown") {{
          e.preventDefault(); goTo(current + 1);
        }} else if (e.key === "ArrowLeft" || e.key === "PageUp") {{
          e.preventDefault(); goTo(current - 1);
        }} else if (e.key === "Home") {{
          e.preventDefault(); goTo(1);
        }} else if (e.key === "End") {{
          e.preventDefault(); goTo(total);
        }} else if (e.key === "g" || e.key === "G") {{
          toggleGrid();
        }} else if ((e.key === "n" || e.key === "N") && notesBar) {{
          toggleNotes();
        }} else if (e.key === "f" || e.key === "F") {{
          toggleFullscreen();
        }}
      }});

      // Touch swipe support
      let startX = 0;
      viewport.addEventListener("touchstart", e => {{ startX = e.touches[0].clientX; }}, {{ passive: true }});
      viewport.addEventListener("touchend", e => {{
        const dx = e.changedTouches[0].clientX - startX;
        if (Math.abs(dx) > 50) goTo(dx < 0 ? current + 1 : current - 1);
      }}, {{ passive: true }});

      window.addEventListener("resize", fitStage);

      // Restore slide index from hash or localStorage
      const hashMatch = location.hash.match(/#s=(\\d+)/);
      let initIdx = 1;
      if (hashMatch) {{
        initIdx = Number(hashMatch[1]);
      }} else {{
        try {{ initIdx = Number(localStorage.getItem(STORAGE_KEY)) || 1; }} catch (e) {{}}
      }}
      goTo(initIdx);
      fitStage();
    }})();
  </script>
</body>
</html>
'''
    return doc


def build() -> None:
    total = len(SLIDES)
    OUT_SLIDES.parent.mkdir(parents=True, exist_ok=True)
    OUT_SLIDES.write_text(render_deck(include_notes=False, asset_prefix="."), encoding="utf-8")
    print(f"Built {OUT_SLIDES} ({OUT_SLIDES.stat().st_size:,} bytes, {total} slides, student edition)")

    OUT_INSTRUCTOR_SLIDES.write_text(render_deck(include_notes=True, asset_prefix="../web"), encoding="utf-8")
    print(f"Built {OUT_INSTRUCTOR_SLIDES} ({OUT_INSTRUCTOR_SLIDES.stat().st_size:,} bytes, {total} slides, instructor edition)")


if __name__ == "__main__":
    build()
