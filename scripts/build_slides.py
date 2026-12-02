#!/usr/bin/env python3
"""
Build the interactive 16:9 HTML classroom slide deck for Make-6hrs.
Output: web/slides.html (self-contained, zero external deps, 1920x1080 auto-scaled stage,
        keyboard/touch nav, unit jump bar, grid overview, speaker notes, print CSS).
"""

import html
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT_SLIDES = ROOT / "web" / "slides.html"
OUT_INSTRUCTOR_SLIDES = ROOT / "docs" / "slides-instructor.html"


SLIDES = [
    # 01
    {
        "unit": "開場",
        "label": "01 課程封面",
        "kind": "cover",
        "notes": "【0:00 開場 2 分鐘】確認投影解析度與學員都已開啟網頁講義。提醒大家：今天的目標是親手帶走「能自己跑的流程＋能交給 AI 改裝複用的母版」。",
        "body": """
        <div class="cover-grid">
          <div class="cover-main">
            <div class="eyebrow">MAKE 6H HANDS-ON WORKSHOP · 2026</div>
            <h1 class="cover-title">Make 6 小時實戰班<br><span class="accent">AI 行政自動化工作流</span></h1>
            <p class="cover-sub">從零基礎手刻單筆三路中樞，進階到「母版驅動 × LLM 改裝 JSON」，<br>一次帶走可運作、可除錯、可交接的職場自動化系統。</p>
            <div class="tool-row">
              <span class="pill-solid">Make</span>
              <span class="pill-outline">Gemini 3.5 Flash-Lite</span>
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
        "notes": "【開場總覽 3 分鐘】說明上下午節奏：上午放慢腳步，手刻並存下標準母版 A；午休備有救援母版確保全班進度一致；下午練習「母版＋AI 改裝」的職場複用法。",
        "body": """
        <div class="slide-head">
          <span class="unit-tag">COURSE ROADMAP</span>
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
        <div class="bottom-strip">核心做法：把跑通的 <code>.blueprint.json</code> 母版與講義規則交給 LLM 改裝，零基礎回到職場也能持續複製出新流程</div>
        """,
    },
    # 03
    {
        "unit": "開場",
        "label": "03 課前 5 分鐘環境檢核",
        "kind": "standard",
        "notes": "【開課前確認】強調兩大避雷：1. 用個人 @gmail.com（公司信箱常擋授權）；2. 四個網頁開在同一個 Chrome 視窗分頁，避免授權時登錯帳號。",
        "body": """
        <div class="slide-head">
          <span class="unit-tag">PRE-FLIGHT CHECK</span>
          <h2>動手前 5 分鐘：確認這 5 項工具全亮綠燈</h2>
        </div>
        <div class="check-grid-5">
          <div class="check-card"><div class="num-badge">01</div><h3>個人 Gmail</h3><p>使用 <code>@gmail.com</code>，避免企業信箱封鎖第三方登入</p></div>
          <div class="check-card"><div class="num-badge">02</div><h3>同視窗瀏覽器</h3><p>Chrome / Edge 登入同一組 Gmail，4 個網頁全開同視窗</p></div>
          <div class="check-card"><div class="num-badge">03</div><h3>Make 免費版</h3><p><code>make.com</code> 以 Google 登入，每月 1,000 Operations 免綁卡</p></div>
          <div class="check-card"><div class="num-badge">04</div><h3>Google AI Studio</h3><p><code>aistudio.google.com</code> 確認左側看得到 <code>Get API key</code></p></div>
          <div class="check-card"><div class="num-badge">05</div><h3>Gemini 與試算表</h3><p>確認可開啟 <code>gemini.google.com</code> 與 <code>sheets.new</code></p></div>
        </div>
        <div class="callout-bar teal">
          <strong>好消息：新版 Gmail V4 免設定 Google Cloud OAuth</strong>
          <span>Make 的 Gmail、Google Sheets、Google Docs 三者皆直接點 <code>Sign in with Google</code> 並勾選全部權限即可完成連線（每 6 個月按一次 <code>Reauthorize</code>）。</span>
        </div>
        """,
    },
    # 04
    {
        "unit": "單元 1",
        "label": "04 單元 1：工作流架構解析",
        "kind": "section",
        "notes": "【0:00–0:45 單元 1，45 分鐘】目標：讓零基礎學員聽懂自動化流水線觀念，並在 45 分鐘內成功跑通第一顆 Gmail 模組看到 Bundle 1。",
        "body": """
        <div class="section-layout">
          <div class="sec-meta">UNIT 01 · 0:00 – 0:45（45 分鐘）</div>
          <h1 class="sec-title">工作流架構解析</h1>
          <p class="sec-lead">把反覆手動複製貼上問 AI 的步驟，交給會自動收信、判讀、分流與執行的工作流。</p>
          <div class="sec-goals">
            <div class="goal-item"><span>01</span>看懂自動化四層骨架（來源 → 處理 → 控制 → 動作）</div>
            <div class="goal-item"><span>02</span>用白話記住 Make 四名詞（Scenario / Module / Bundle / Mapping）</div>
            <div class="goal-item"><span>03</span>實機跑通 <code>#1 Gmail: Search Emails</code> 並判讀第一份 Bundle</div>
          </div>
        </div>
        """,
    },
    # 05
    {
        "unit": "單元 1",
        "label": "05 工作流四層骨架",
        "kind": "standard",
        "notes": "【12 分鐘】用工廠流水線比喻：每一個 Make 流程不管多複雜，拆開都只有這四層。先看懂骨架，下午改裝其他業務才不會迷路。",
        "body": """
        <div class="slide-head">
          <span class="unit-tag">UNIT 01 · ARCHITECTURE</span>
          <h2>拆解任何自動化工作流，永遠只有這「四層骨架」</h2>
        </div>
        <div class="flow-4">
          <div class="flow-stage s1">
            <div class="stage-no">LAYER 01</div>
            <h3>資料來源 Source</h3>
            <div class="stage-meta">觸發與收料口</div>
            <p>把外部資料抓進流程</p>
            <div class="stage-ex">Gmail: Search Emails</div>
          </div>
          <div class="flow-arrow">→</div>
          <div class="flow-stage s2">
            <div class="stage-no">LAYER 02</div>
            <h3>加工處理 Process</h3>
            <div class="stage-meta">AI 大腦與拆箱員</div>
            <p>判讀、摘要、轉換結構</p>
            <div class="stage-ex">Gemini ＋ Parse JSON</div>
          </div>
          <div class="flow-arrow">→</div>
          <div class="flow-stage s3">
            <div class="stage-no">LAYER 03</div>
            <h3>控制邏輯 Control</h3>
            <div class="stage-meta">分岔路口與警衛</div>
            <p>決定資料走哪幾條路</p>
            <div class="stage-ex">Router ＋ Filter</div>
          </div>
          <div class="flow-arrow">→</div>
          <div class="flow-stage s4">
            <div class="stage-no">LAYER 04</div>
            <h3>後續動作 Action</h3>
            <div class="stage-meta">落地執行產出</div>
            <p>寫表、寄信、建文件</p>
            <div class="stage-ex">Sheets / Gmail / Docs</div>
          </div>
        </div>
        <div class="compare-strip">
          <div><strong>網頁版 Gemini</strong>：每次手動複製信件 → 貼給 AI → 再貼回試算表與信箱。</div>
          <div><strong>Make ＋ Gemini</strong>：設定一次規則，系統自動完成「撈信 → 問 AI → 登記 → 通報 → 建檔」。</div>
        </div>
        """,
    },
    # 06
    {
        "unit": "單元 1",
        "label": "06 Make 四大核心名詞",
        "kind": "standard",
        "notes": "【8 分鐘】特別強調 Bundle 的觀念：「模組吐出幾個 Bundle，後面的模組預設就會跑幾次」— 所以單元 1～3 一律先設 Limit=1，避免一次重複處理多封信。",
        "body": """
        <div class="slide-head">
          <span class="unit-tag">UNIT 01 · VOCABULARY</span>
          <h2>打開 Make 前，先用白話記住這 4 個英文名詞</h2>
        </div>
        <div class="grid-2x2">
          <div class="vocab-card">
            <div class="vocab-top"><span class="vocab-en">Scenario</span><span class="vocab-zh">整條流程畫布</span></div>
            <p>就像一份完整的專案檔或一條工廠生產線。今天會建立 <code>01_行政信件處理中樞</code>。</p>
          </div>
          <div class="vocab-card">
            <div class="vocab-top"><span class="vocab-en">Module</span><span class="vocab-zh">畫布上的圓球</span></div>
            <p>每顆球只對一個工具做一件事，底部會自動編上 <code>#1</code>、<code>#2</code>、<code>#3</code> 號碼。</p>
          </div>
          <div class="vocab-card highlight-v">
            <div class="vocab-top"><span class="vocab-en">Bundle</span><span class="vocab-zh">一筆完整資料包</span></div>
            <p>執行後點圓球右上角「白色氣泡」看到的一包資料。<strong>吐出幾個 Bundle，後面就會重複執行幾次。</strong></p>
          </div>
          <div class="vocab-card highlight-t">
            <div class="vocab-top"><span class="vocab-en">Mapping</span><span class="vocab-zh">點擊彩色欄位標籤</span></div>
            <p>把上一顆球的輸出欄位點選進下一顆球（例 <code>1. subject</code>）。<strong>一律用滑鼠點選，不要手打 <code>{{}}</code>。</strong></p>
          </div>
        </div>
        """,
    },
    # 07
    {
        "unit": "單元 1",
        "label": "07 單元 1 實作：第一顆 Gmail 與 Bundle",
        "kind": "standard",
        "notes": "【15 分鐘實作＋5 分鐘排錯】控時預案：若少數學員授權卡住，先投影帶看氣泡判讀，單元 2 建表空檔由助教補齊授權。",
        "body": """
        <div class="slide-head">
          <span class="unit-tag">UNIT 01 · HANDS-ON</span>
          <h2>實作驗收：跑通 <code>#1 Gmail: Search Emails</code> 看懂氣泡</h2>
        </div>
        <div class="split-60-40">
          <div class="step-panel">
            <h3>現場 4 步完成第 1 顆圓球</h3>
            <ol class="big-steps">
              <li><strong>寄出標準測試信 #1 給自己</strong>：主旨含 <code>測試</code>（例 <code>【測試-緊急】下週三...</code>），確認已出現在收件匣。</li>
              <li><strong>新增模組</strong>：建立 Scenario <code>01_行政信件處理中樞</code> → 搜尋 <code>Gmail</code> → 選 <code>Search Emails</code>。</li>
              <li><strong>設定 3 個關鍵欄位</strong>：
                <span class="inline-kv">Connection: <code>Sign in with Google</code></span>
                <span class="inline-kv">Limit: <code>1</code></span>
                <span class="inline-kv">Show advanced settings → Subject: <code>測試</code></span>
              </li>
              <li><strong>按 <code>▶ Run once</code></strong> → 點擊右上角白色氣泡 <code>1</code> 檢查 <code>Bundle 1</code>。</li>
            </ol>
          </div>
          <div class="bubble-mock">
            <div class="mock-head">Bundle 1 — 必認 6 大原始欄位（畫面名稱 / 鍵名）</div>
            <div class="mock-row"><span class="k">Message ID (id)</span><span class="v">194a8f2c...（組原信連結）</span></div>
            <div class="mock-row"><span class="k">From (name)</span><span class="v">林小明（fromName）</span></div>
            <div class="mock-row"><span class="k">From (email)</span><span class="v">sender@gmail.com（fromEmail）</span></div>
            <div class="mock-row"><span class="k">Subject</span><span class="v">【測試-緊急】下週三簡報改期...</span></div>
            <div class="mock-row"><span class="k">Snippet</span><span class="v">前段文字預覽</span></div>
            <div class="mock-row"><span class="k">Full text body</span><span class="v">完整純文字內文（fullTextBody）</span></div>
          </div>
        </div>
        """,
    },
    # 08
    {
        "unit": "單元 2",
        "label": "08 單元 2：資料契約與欄位設計",
        "kind": "section",
        "notes": "【0:45–1:30 單元 2，45 分鐘】這是穩定工作流最關鍵的一步：先定好 AI 輸出格式與總表欄位，單元 3 串模組才會順水推舟。",
        "body": """
        <div class="section-layout">
          <div class="sec-meta">UNIT 02 · 0:45 – 1:30（45 分鐘）</div>
          <h1 class="sec-title">資料契約與欄位設計</h1>
          <p class="sec-lead">先定「資料契約」，再接模組：明確約定欄位與格式，讓 AI 穩定交出軟體讀得懂的制式表單。</p>
          <div class="sec-goals">
            <div class="goal-item"><span>01</span>建立「原始事實直連、AI 只做判斷與加工」的分工原則</div>
            <div class="goal-item"><span>02</span>完成 Google Sheets <code>01_行政信件追蹤總表</code>（A1:K1 共 11 欄）</div>
            <div class="goal-item"><span>03</span>在 AI Studio 用 <code>Gemini 3.5 Flash-Lite</code> 測通 8 欄位純 JSON</div>
          </div>
        </div>
        """,
    },
    # 09
    {
        "unit": "單元 2",
        "label": "09 分工原則與 JSON 4 點驗收",
        "kind": "standard",
        "notes": "【10 分鐘】務必安撫學員：大家不需要自己手寫 JSON！右側列出的地雷（包 ```json、布林加引號、多餘尾逗號）都是 LLM 生成式 AI 常犯的毛病，學懂規則是為了當驗收主管監督 LLM 吐出的結果。",
        "body": """
        <div class="slide-head">
          <span class="unit-tag">UNIT 02 · DATA CONTRACT</span>
          <h2>基本分工原則 ＋ 驗收純 JSON（AI 負責寫，你負責把關）</h2>
        </div>
        <div class="split-2">
          <div class="panel-card">
            <h3>誰該負責什麼欄位？</h3>
            <div class="role-box violet-soft">
              <div class="role-title">Gmail 模組原值（直接 Mapping）</div>
              <p>處理時間、寄件人姓名／信箱、主旨、信件 ID 連結。<br><strong>不讓 AI 重複抄寫</strong>，省額度也不會抄錯。</p>
            </div>
            <div class="role-box teal-soft">
              <div class="role-title">Gemini AI 產出（8 欄位契約）</div>
              <p><strong>控制開關（2）</strong>：要不要通知、要不要建檔<br><strong>情報欄位（4）</strong>：分類、優先度、摘要、下一步<br><strong>動作文案（2）</strong>：通知信內文、歸檔文件正文</p>
            </div>
          </div>
          <div class="panel-card">
            <h3>JSON 交給 AI 寫，你只要會看這 4 個驗收點</h3>
            <div class="code-compare ok">
              <div class="cc-label">✅ 合格輸出：頭是 {、尾是 }、布林無引號、尾行無逗號</div>
              <pre>{
  "need_notify": true,
  "need_doc": false,
  "category": "緊急處理",
  "priority": "高"
}</pre>
            </div>
            <div class="code-compare bad">
              <div class="cc-label">❌ LLM 常犯地雷：偷包 ```json、布林加引號、多餘尾逗號</div>
              <pre>```json
{ "need_notify": "true", "priority": "高", }
```</pre>
            </div>
          </div>
        </div>
        """,
    },
    # 10
    {
        "unit": "單元 2",
        "label": "10 8 欄位契約對接 11 欄總表",
        "kind": "standard",
        "notes": "【10 分鐘建表】提醒表頭直接用網頁講義的一鍵複製鈕，點 A1 貼上就自動填滿 A1:K1；避開三大地雷（不要合併儲存格、不要空出第 1 列、不要表頭重複）。時間緊可直接發 /copy 範本。",
        "body": """
        <div class="slide-head">
          <span class="unit-tag">UNIT 02 · SCHEMA &amp; SHEETS</span>
          <h2>8 欄位 AI 契約 × Google Sheets 11 欄總表（<code>信件紀錄</code>）</h2>
        </div>
        <div class="schema-wrap">
          <table class="deck-table">
            <thead>
              <tr><th>總表欄</th><th>表頭名稱（A1:K1）</th><th>資料來源</th><th>角色與說明</th></tr>
            </thead>
            <tbody>
              <tr><td><strong>A / B / C</strong></td><td>處理時間、寄件人、信件主旨</td><td><code>{{now}}</code> / Gmail 原值</td><td>原始事實直接映射</td></tr>
              <tr class="row-v"><td><strong>D / E</strong></td><td>分類、優先度</td><td><code>category</code> / <code>priority</code></td><td>限定詞彙：緊急處理・需回覆・資訊歸檔・忽略／高・中・低</td></tr>
              <tr class="row-v"><td><strong>F / G</strong></td><td>摘要、建議下一步</td><td><code>summary</code> / <code>next_action</code></td><td>50 字內摘要＋具體行動建議</td></tr>
              <tr class="row-t"><td><strong>H / I</strong></td><td><code>需通報(AI判)</code>、<code>需歸檔(AI判)</code></td><td><code>need_notify</code> / <code>need_doc</code></td><td>布林值 <code>true / false</code>，同時驅動 Router 分流</td></tr>
              <tr><td><strong>J / K</strong></td><td>原信直達連結、人工覆核備註</td><td>Gmail <code>id</code> 組合 / 留空</td><td>一鍵回原信＋人工追蹤欄</td></tr>
            </tbody>
          </table>
          <div class="side-note-box">
            <h4>另外 2 個動作文案欄位</h4>
            <p><code>notify_body</code><br>→ 送進路線 2 Gmail 通知</p>
            <p><code>doc_content</code><br>→ 送進路線 3 Google Docs</p>
            <hr>
            <h4>Sheets 三大地雷</h4>
            <ul>
              <li>不可合併儲存格</li>
              <li>表頭必放第 1 列</li>
              <li>分頁名必為 <code>信件紀錄</code></li>
            </ul>
          </div>
        </div>
        """,
    },
    # 11
    {
        "unit": "單元 2",
        "label": "11 AI Studio 實測與 3 封標準測試信",
        "kind": "standard",
        "notes": "【17 分鐘實測】模型選 Gemini 3.5 Flash-Lite、Temperature = 0.1。若時間緊，課堂先測 #1（雙 true）與 #3（雙 false），#2 留作課後選測。提醒學員不要關掉 AI Studio 分頁，單元 3 會直接複製系統提示詞。",
        "body": """
        <div class="slide-head">
          <span class="unit-tag">UNIT 02 · AI STUDIO LAB</span>
          <h2>AI Studio 實測：3 封標準測試信驗證分流開關</h2>
        </div>
        <div class="config-strip">
          <span>Model：<strong>Gemini 3.5 Flash-Lite</strong>（<code>gemini-3.5-flash-lite</code>）</span>
          <span>Temperature：<strong>0.1</strong>（低發散・高穩定）</span>
          <span>System Instructions：貼上講義 8 欄位系統提示詞</span>
        </div>
        <div class="cards-3">
          <div class="test-card tc-red">
            <div class="tc-head">測試信 #1｜緊急＋需歸檔</div>
            <h4>【測試-緊急】下週三跨部門簡報會議改期</h4>
            <p>林小明通知改期至下週二 14:00，今天 17:00 前確認會議室與預算表。</p>
            <div class="tc-flags">
              <span class="flag on">need_notify: true</span>
              <span class="flag on">need_doc: true</span>
            </div>
          </div>
          <div class="test-card tc-violet">
            <div class="tc-head">測試信 #2｜一般歸檔信</div>
            <h4>【測試-會議紀錄】11 月行政月會決議事項</h4>
            <p>陳小美寄發月會決議與新辦法，無需立即回覆，留存備查。</p>
            <div class="tc-flags">
              <span class="flag off">need_notify: false</span>
              <span class="flag on">need_doc: true</span>
            </div>
          </div>
          <div class="test-card tc-gray">
            <div class="tc-head">測試信 #3｜廣告雜訊信</div>
            <h4>【測試-優惠】年底文具團購全館 8 折</h4>
            <p>快樂文具商城促銷活動，不通報、不建檔，僅留總表紀錄。</p>
            <div class="tc-flags">
              <span class="flag off">need_notify: false</span>
              <span class="flag off">need_doc: false</span>
            </div>
          </div>
        </div>
        """,
    },
    # 12
    {
        "unit": "單元 3",
        "label": "12 單元 3：實作範例流程（A 版）",
        "kind": "section",
        "notes": "【1:30–3:00 單元 3，90 分鐘】上午主要實作！分段驗收是關鍵：接完 #2 測一次、接完 #3 測一次、接完路線 1 再測一次，不要 7 顆球全接完才按 Run。",
        "body": """
        <div class="section-layout">
          <div class="sec-meta">UNIT 03 · 1:30 – 3:00（90 分鐘）</div>
          <h1 class="sec-title">實作範例流程（A 版）</h1>
          <p class="sec-lead">一步步拼出 7 顆球「行政信件處理中樞」，完成三路分流驗收並匯出第 1 份標準母版。</p>
          <div class="sec-goals">
            <div class="goal-item"><span>01</span>串接 <code>#2 Gemini</code>（JSON 模式）＋ <code>#3 Parse JSON</code>（拆箱 8 欄位）</div>
            <div class="goal-item"><span>02</span>鋪設 <code>#4 Router</code> 三路分流（Sheets 必寫／Gmail 通報／Docs 建檔）</div>
            <div class="goal-item"><span>03</span>3 封測試信實戰驗收 ＋ 匯出 <code>01_行政信件處理中樞_母版.blueprint.json</code></div>
          </div>
        </div>
        """,
    },
    # 13
    {
        "unit": "單元 3",
        "label": "13 A 版 7 模組全景架構圖",
        "kind": "standard",
        "notes": "【5 分鐘看全貌】讓學員把這張圖印在腦裡：前面 3 顆球負責「抓信→判讀→拆欄位」，中間 #4 分岔路口，後面 3 條路平行判斷、互不干擾。",
        "body": """
        <div class="slide-head">
          <span class="unit-tag">UNIT 03 · BLUEPRINT A</span>
          <h2>全貌預覽：<code>01_行政信件處理中樞</code> 7 顆球標準架構</h2>
        </div>
        <div class="arch-canvas">
          <div class="arch-main-chain">
            <div class="mod-node n-gmail"><span>#1</span><strong>Gmail</strong><small>Search emails<br>Limit=1, Subject=測試</small></div>
            <div class="arch-line"></div>
            <div class="mod-node n-ai"><span>#2</span><strong>Gemini AI</strong><small>3.5 Flash-Lite<br>JSON Mode, T=0.1</small></div>
            <div class="arch-line"></div>
            <div class="mod-node n-json"><span>#3</span><strong>Parse JSON</strong><small>拆箱 8 欄位<br>變彩色標籤</small></div>
            <div class="arch-line"></div>
            <div class="mod-node n-router"><span>#4</span><strong>Router</strong><small>三路分流<br>逐路檢查</small></div>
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
        """,
    },
    # 14
    {
        "unit": "單元 3",
        "label": "14 關鍵組裝：#2 大腦與 #3 拆箱員",
        "kind": "standard",
        "notes": "【35 分鐘分段實作】這兩顆是新手最容易漏設的地方：1. #2 忘記把 Response Format 設成 application/json；2. #3 忘記點 Generator 貼範例 JSON，導致後面看不到 8 個彩色標籤。",
        "body": """
        <div class="slide-head">
          <span class="unit-tag">UNIT 03 · BUILD STEP 1–2</span>
          <h2>核心兩顆球：先接 <code>#2 大腦</code>，再接 <code>#3 拆箱員</code></h2>
        </div>
        <div class="split-2">
          <div class="panel-card">
            <div class="step-badge violet">#2 Google Gemini AI: Generate a response</div>
            <ul class="clean-list">
              <li><strong>API Key 連線</strong>：從 AI Studio <code>Get API key</code> 複製 <code>AIza...</code> 貼入（全課只建這一次）。</li>
              <li><strong>AI Model</strong>：選 <code>Gemini 3.5 Flash Lite</code>（備援可選 <code>3.1 Flash Lite</code> 或 <code>Flash-Lite Latest</code>）。</li>
              <li><strong>System Instructions</strong>：貼入單元 2 測通的 8 欄位系統提示詞。</li>
              <li><strong>User Message</strong>：<code>Parts</code> 先選 <code>Message Type = Text</code>，再點 <code>1. From (name)</code>、<code>1. From (email)</code>、<code>1. Subject</code>、<code>1. Full text body</code>。</li>
              <li><strong>進階防呆必開</strong>：開啟 <code>Show advanced settings</code> → <code>Temperature = 0.1</code>、<code>Response Format = JSON</code>。</li>
            </ul>
            <div class="mini-check">階段小驗收：按 <code>▶ Run once</code>，氣泡看到一整包 <code>{...}</code> 純文字。</div>
          </div>
          <div class="panel-card">
            <div class="step-badge teal">#3 JSON: Parse JSON（為什麼不能省略？）</div>
            <p class="lead-note">#2 吐出的是一整段「文字」；沒有 #3 拆箱，Google Sheets 沒辦法把摘要、分類、優先度各自塞進對應格子。</p>
            <ol class="clean-list">
              <li>在 <strong>Data structure</strong> 點 <code>Add</code> → 命名 <code>行政信件AI輸出結構</code>。</li>
              <li>點 <strong>Generator</strong> → 貼入講義的 8 欄位範例 JSON → 按 <code>Save</code>。</li>
              <li>在 <strong>JSON string</strong> 點選 <code>2. Candidates[]: Content.Parts[]: Text</code> 彩色標籤。</li>
            </ol>
            <div class="mini-check">階段小驗收：按 <code>▶ Run once</code>，氣泡出現 8 個獨立欄位（<code>need_notify</code> 為布林值）。</div>
          </div>
        </div>
        """,
    },
    # 15
    {
        "unit": "單元 3",
        "label": "15 三路分流：#4 Router 與 Filter 警衛",
        "kind": "standard",
        "notes": "【30 分鐘實作】強調 Make Router 的特性：三條路線各自獨立檢查、符合條件就會同時執行（不像 if-else 只走一條）— 所以緊急＋歸檔信會三條全亮！另外記得設 Filter 選 Boolean operators: Equal to true。",
        "body": """
        <div class="slide-head">
          <span class="unit-tag">UNIT 03 · BUILD STEP 3</span>
          <h2>分流核心：<code>#4 Router</code> 同時檢查三條路線</h2>
        </div>
        <div class="cards-3">
          <div class="route-card r1">
            <div class="rc-tag">路線 1 · 必走留底</div>
            <h3>#5 Google Sheets</h3>
            <div class="rc-filter">無 Filter（100% 執行）</div>
            <p>指定 <code>01_行政信件追蹤總表</code> → <code>信件紀錄</code>，將 A–J 欄對應原值與 <code>#3</code> 彩色標籤（K 欄留空）。</p>
            <div class="rc-tip">接完路線 1 先測跑一次，確認試算表新增一列。</div>
          </div>
          <div class="route-card r2">
            <div class="rc-tag">路線 2 · 緊急通報</div>
            <h3>#6 Gmail: Send</h3>
            <div class="rc-filter">Filter：<code>3. need_notify</code> <br>Boolean Equal to <code>true</code></div>
            <p>To 填自己信箱、Subject 填 <code>【緊急通報】{{1.subject}}</code>、<code>Body type</code> 維持 <code>Collection of contents</code> 放入 <code>3. notify_body</code>＋原信連結。</p>
            <div class="rc-tip">條件運算子必選 Boolean，不要選成文字。</div>
          </div>
          <div class="route-card r3">
            <div class="rc-tag">路線 3 · 正式存檔</div>
            <h3>#7 Google Docs</h3>
            <div class="rc-filter">Filter：<code>3. need_doc</code> <br>Boolean Equal to <code>true</code></div>
            <p>Name 填 <code>【信件歸檔】{{1.subject}}</code>，Content 點選 <code>3. doc_content</code>（已含完整條列內容）。</p>
            <div class="rc-tip">確認雲端硬碟自動建立正式 Google 文件。</div>
          </div>
        </div>
        """,
    },
    # 16
    {
        "unit": "單元 3",
        "label": "16 三輪驗收與匯出標準母版 A",
        "kind": "standard",
        "notes": "【15 分鐘收尾】提醒：先按 Ctrl+S / Cmd+S 存檔，再點底部 ... → Export Blueprint 存成 01_行政信件處理中樞_母版.blueprint.json。沒跑完的同學午休可直接從網頁下載母版 A 匯入。",
        "body": """
        <div class="slide-head">
          <span class="unit-tag">UNIT 03 · VERIFY &amp; EXPORT</span>
          <h2>三輪實戰驗收 ＋ 匯出第 1 份標準母版</h2>
        </div>
        <table class="deck-table big-matrix">
          <thead>
            <tr><th>實測輪次</th><th>最新寄出的測試信</th><th>路線 1 Sheets</th><th>路線 2 Gmail</th><th>路線 3 Docs</th></tr>
          </thead>
          <tbody>
            <tr><td><strong>第 1 輪</strong></td><td>測試信 #1（緊急改期）</td><td class="yes">✅ 寫入總表</td><td class="yes">✅ 寄出通報</td><td class="yes">✅ 建立文件</td></tr>
            <tr><td><strong>第 2 輪</strong></td><td>測試信 #2（月會紀錄）</td><td class="yes">✅ 寫入總表</td><td class="no">⛔ 擋下不寄</td><td class="yes">✅ 建立文件</td></tr>
            <tr><td><strong>第 3 輪</strong></td><td>測試信 #3（文具廣告）</td><td class="yes">✅ 寫入總表</td><td class="no">⛔ 擋下不寄</td><td class="no">⛔ 擋下不建</td></tr>
          </tbody>
        </table>
        <div class="callout-bar violet">
          <strong>午休前最後一步：匯出標準母版</strong>
          <span>先按 <code>Ctrl+S / Cmd+S</code> 存檔 → 點底部工具列 <code>... (More)</code> → <code>Export Blueprint</code> → 命名為 <code>01_行政信件處理中樞_母版.blueprint.json</code>。</span>
        </div>
        """,
    },
    # 17
    {
        "unit": "單元 4",
        "label": "17 單元 4：AI 協同設計",
        "kind": "section",
        "notes": "【3:00–4:00 單元 4，60 分鐘】下午進入職場複用階段：帶大家當「設計主管」，拿現成母版＋規則請 AI 協助規劃新流程。",
        "body": """
        <div class="section-layout">
          <div class="sec-meta">UNIT 04 · 3:00 – 4:00（60 分鐘）</div>
          <h1 class="sec-title">AI 協同設計</h1>
          <p class="sec-lead">學會「母版驅動設計法」：把跑通的藍圖與講義規則交給 LLM，10 分鐘拆解出可落地的改裝施工圖。</p>
          <div class="sec-goals">
            <div class="goal-item"><span>01</span>掌握「三件套素材」餵給 AI，避免 AI 憑空亂造不存在的模組</div>
            <div class="goal-item"><span>02</span>全班統一拆解「02_內部報修派工中樞」改裝施工清單</div>
            <div class="goal-item"><span>03</span>用「4 大盲點檢核表」當 AI 的驗收主管，帶走課後 5 格需求表</div>
          </div>
        </div>
        """,
    },
    # 18
    {
        "unit": "單元 4",
        "label": "18 為什麼不能空手叫 AI 寫流程？",
        "kind": "standard",
        "notes": "【15 分鐘】用裝潢房子比喻說明：直接叫 AI 從零寫 Make 藍圖容易匯入失敗（模組代碼、欄位格式常捏造）；給它現成跑通的母版當「房屋結構圖」，AI 只需要改室內裝潢。",
        "body": """
        <div class="slide-head">
          <span class="unit-tag">UNIT 04 · TEMPLATE-DRIVEN AI</span>
          <h2>用裝潢房子來理解：先拿「結構圖」畫施工清單，再動工</h2>
        </div>
        <div class="split-2">
          <div class="panel-card">
            <h3>空手問 AI ❌ vs. 餵三件套 ✅</h3>
            <div class="role-box warn-soft">
              <div class="role-title">❌ 什麼都不附直接問：「幫我寫一個 Make 報修流程 JSON」</div>
              <p>AI 會捏造舊版模組代碼、錯誤連線格式、缺漏 <code>metadata</code>，匯入直接報錯。</p>
            </div>
            <div class="role-box teal-soft">
              <div class="role-title">✅ 餵三件套：「請照這份母版骨架，先列改裝清單」</div>
              <p>骨架 100% 是 Make 剛匯出的合法結構，AI 只需專注改業務規則與欄位契約。</p>
            </div>
          </div>
          <div class="panel-card">
            <h3>交給 AI 的「三件套素材」</h3>
            <div class="kit-item"><span>1</span><div><strong>標準母版檔</strong><p>上傳 <code>01_行政信件處理中樞_母版.blueprint.json</code></p></div></div>
            <div class="kit-item"><span>2</span><div><strong>改裝紅線規則</strong><p>明確限定：不動模組代碼、不動連線、本輪只規劃不吐 JSON</p></div></div>
            <div class="kit-item"><span>3</span><div><strong>新業務需求表</strong><p>明確給出分類詞彙、新增欄位與輸出標題前綴</p></div></div>
          </div>
        </div>
        """,
    },
    # 19
    {
        "unit": "單元 4",
        "label": "19 統一改裝題：02_內部報修派工中樞",
        "kind": "standard",
        "notes": "【25 分鐘帶練】強調為什麼把新欄位放 L1：放在最後面完全不會讓原本 A–K 欄位錯位！而且 #4 Router 兩道 Filter 因為沿用 need_notify / need_doc，完全不用改。",
        "body": """
        <div class="slide-head">
          <span class="unit-tag">UNIT 04 · CASE STUDY</span>
          <h2>跨場景改裝實戰：從「行政信件」變身「內部報修派工中樞」</h2>
        </div>
        <table class="deck-table">
          <thead>
            <tr><th>改裝項目</th><th>原本母版 A（01_行政信件）</th><th>改裝目標（02_內部報修派工）</th></tr>
          </thead>
          <tbody>
            <tr><td><strong>7 顆球骨架與工具</strong></td><td>Gmail → Gemini → Parse → Router → Sheets/Gmail/Docs</td><td><strong>100% 沿用不動</strong>（零重新授權）</td></tr>
            <tr class="row-v"><td><strong>資料契約欄位</strong></td><td>8 欄位（<code>category</code> 行政 4 類、<code>priority</code> 高中低）</td><td>升級 <strong>9 欄位</strong>：新增 <code>location_or_item</code>（報修地點／項目）</td></tr>
            <tr><td><strong>分類與優先度詞彙</strong></td><td>緊急處理／需回覆／資訊歸檔／忽略</td><td><code>設備報修</code>／<code>系統異常</code>／<code>帳號權限</code>／<code>一般詢問</code>；<code>緊急／普通／低</code></td></tr>
            <tr class="row-t"><td><strong>Google Sheets 分頁</strong></td><td><code>信件紀錄</code>（A1:K1 共 11 欄）</td><td>新建分頁 <code>報修紀錄</code>（A1:L1 共 12 欄，<strong>L 欄放新欄位防位移</strong>）</td></tr>
            <tr><td><strong>通報／建檔前綴</strong></td><td><code>【緊急通報】</code> ／ <code>【信件歸檔】</code></td><td><code>【緊急派工】</code> ／ <code>【報修單】</code>（Router Filter 完全沿用！）</td></tr>
          </tbody>
        </table>
        """,
    },
    # 20
    {
        "unit": "單元 4",
        "label": "20 當 AI 的驗收主管：4 大規劃盲點",
        "kind": "standard",
        "notes": "【17 分鐘】帶學員拿這 4 條回頭檢查剛剛 Gemini 產出的施工清單。提醒講義第五節有空白 5 格需求表＋萬用提示詞，回公司就能套用請假、詢價、客訴等任何表單信件。",
        "body": """
        <div class="slide-head">
          <span class="unit-tag">UNIT 04 · REVIEW GATE</span>
          <h2>動工前先檢查 AI 的「4 大常見規劃盲點」</h2>
        </div>
        <div class="grid-2x2">
          <div class="blind-card"><div class="b-num">盲點 01</div><h3>亂加新工具</h3><p>擅自建議加 Slack / LINE / Notion → 嚴格控制在原本 7 顆模組，全部用現有 Google 帳號。</p></div>
          <div class="blind-card"><div class="b-num">盲點 02</div><h3>忘記連動更新</h3><p>改了 <code>#2</code> 提示詞新增 <code>location_or_item</code>，卻漏提 <code>#3 Parse JSON</code> 與 <code>#5 Sheets</code>（L 欄）要同步改。</p></div>
          <div class="blind-card"><div class="b-num">盲點 03</div><h3>破壞資料契約</h3><p>把開關寫成 <code>"是"/"否"</code>，或叫 AI 重抄寄件人與時間 → 維持布林值 <code>true/false</code> 與系統原值。</p></div>
          <div class="blind-card"><div class="b-num">盲點 04</div><h3>一次改太大</h3><p>擅自建議加批次迴圈、Webhook 或自動回覆寄件人 → 先做最小改裝跑通，再逐步升級。</p></div>
        </div>
        <div class="bottom-strip">課後延伸工具（收錄於講義單元 4）：只要填寫「<strong>5 格需求表</strong>」＋貼上萬用提示詞，任何部門流程都能照此複製。</div>
        """,
    },
    # 21
    {
        "unit": "單元 5",
        "label": "21 單元 5：JSON 修改與除錯",
        "kind": "section",
        "notes": "【4:00–5:00 單元 5，60 分鐘】本課最實用的一小時：先分清兩種 JSON、學安全改寫與純文字存檔，再實際演練「匯入 → 3 步體檢 → 貼給 AI 除錯」。",
        "body": """
        <div class="section-layout">
          <div class="sec-meta">UNIT 05 · 4:00 – 5:00（60 分鐘）</div>
          <h1 class="sec-title">JSON 修改與除錯</h1>
          <p class="sec-lead">雙層實作：排除資料層 JSON 常見錯誤，並讓 LLM 安全改寫 <code>.blueprint.json</code> 匯入跑通。</p>
          <div class="sec-goals">
            <div class="goal-item"><span>01</span>分清「資料層 JSON」與「藍圖層 JSON」，掌握 4 大常見錯誤解法</div>
            <div class="goal-item"><span>02</span>嚴守藍圖「安全區 vs. 不可改區」，用 LLM 改出 <code>02_內部報修派工中樞</code></div>
            <div class="goal-item"><span>03</span>完成匯入 3 步體檢 ＋ 學會收集「除錯 3 寶」讓 AI 協助修正</div>
          </div>
        </div>
        """,
    },
    # 22
    {
        "unit": "單元 5",
        "label": "22 兩種 JSON 與資料層 4 大病症",
        "kind": "standard",
        "notes": "【13 分鐘】順便點出實戰高頻坑：純 HTML 行銷信的 fullTextBody 可能是空的，用 Make 的 ifempty(1.fullTextBody; 1.snippet) 就能一行保底！",
        "body": """
        <div class="slide-head">
          <span class="unit-tag">UNIT 05 · DATA LAYER DEBUG</span>
          <h2>先分清「兩種 JSON」＋ 資料層 4 大病症急救表</h2>
        </div>
        <div class="split-35-65">
          <div class="panel-card">
            <h3>今天碰到的兩種 JSON</h3>
            <div class="role-box violet-soft">
              <div class="role-title">① 資料層 JSON</div>
              <p>每次跑流程時，<code>#2 Gemini</code> 吐給 <code>#3 Parse JSON</code> 的 8/9 欄位資料包。</p>
            </div>
            <div class="role-box teal-soft">
              <div class="role-title">② 藍圖層 JSON</div>
              <p>從 Make 匯出的整張畫布設定檔（<code>.blueprint.json</code>），記錄模組、連線與對應。</p>
            </div>
          </div>
          <table class="deck-table compact">
            <thead><tr><th>資料層 4 大病症</th><th>錯誤線索</th><th>解決方法</th></tr></thead>
            <tbody>
              <tr><td><strong>1. 夾帶 Markdown 符號</strong></td><td><code>Unexpected token `</code></td><td>開啟 <code>Response Format = JSON</code></td></tr>
              <tr><td><strong>2. 開關加引號或寫中文</strong></td><td>Router Filter 永遠不通過</td><td>提示詞禁加引號；Filter 選 <code>Boolean → Equal to true</code></td></tr>
              <tr><td><strong>3. 欄位名打錯或偷刪空欄</strong></td><td>總表某格空白或找不到值</td><td>確認欄位名一致；無動作必填 <code>""</code> 不可省略</td></tr>
              <tr><td><strong>4. #3 Parse JSON 未更新</strong></td><td>#5 面板找不到新欄位標籤</td><td>進 <code>#3</code> 重跑 <code>Generator</code> 貼入新版範例 JSON</td></tr>
            </tbody>
          </table>
        </div>
        <div class="bottom-strip">補充防呆：回職場若遇到純 HTML 信導致 <code>fullTextBody</code> 為空，可用 <code>ifempty(1.fullTextBody; 1.snippet)</code> 保底。</div>
        """,
    },
    # 23
    {
        "unit": "單元 5",
        "label": "23 藍圖層改裝守則：安全區 vs. 絕對禁區",
        "kind": "standard",
        "notes": "【7 分鐘】把這張左右對照變成鐵律貼在給 AI 的動工提示詞裡，AI 改寫藍圖的成功率會從 30% 直接跳到 95% 以上。",
        "body": """
        <div class="slide-head">
          <span class="unit-tag">UNIT 05 · BLUEPRINT SAFETY</span>
          <h2>叫 AI 改寫 <code>.blueprint.json</code> 的 5 條安全紅線</h2>
        </div>
        <div class="split-2">
          <div class="zone-card safe">
            <div class="zone-head">✅ 安全可改區（交給 AI 改）＋ 🔧 匯入後手接區</div>
            <ul>
              <li><strong>✅ Scenario 名稱</strong>：如改為 <code>02_內部報修派工中樞</code></li>
              <li><strong>✅ Gemini 系統提示詞</strong>：業務判斷標準、分類詞彙、新增 <code>location_or_item</code></li>
              <li><strong>✅ 信件主旨與文件前綴</strong>：如 <code>【緊急派工】</code>、<code>【報修單】</code></li>
              <li><strong>🔧 匯入後手接最快（不叫 AI 猜 ID）</strong>：<code>#3 Parse JSON</code> 的 9 欄結構（<code>udt</code>）與 <code>#5 Google Sheets</code> 切換 <code>報修紀錄</code> 分頁及補接 L 欄</li>
            </ul>
          </div>
          <div class="zone-card danger">
            <div class="zone-head">⛔ 絕對禁區（改錯會導致匯入失敗）</div>
            <ul>
              <li><strong><code>module</code> 模組代碼</strong>：例如 <code>gemini-ai:createACompletionGeminiPro</code></li>
              <li><strong><code>version</code> 與 <code>id</code> 編號</strong>：改動編號會讓所有 <code>{{1.xxx}}</code>、<code>{{3.xxx}}</code> 全斷鏈</li>
              <li><strong><code>metadata.restore</code> 介面結構</strong>：破壞會導致 Make 畫面欄位消失</li>
              <li><strong>憑證／連線 ID</strong>：切勿硬編碼他人 ID，留空匯入後再選自己帳號</li>
              <li><strong>編造不存在的模組</strong>：禁止自行加塞原母版沒有的新 App</li>
            </ul>
          </div>
        </div>
        """,
    },
    # 24
    {
        "unit": "單元 5",
        "label": "24 LLM 改寫、匯入 3 步體檢與除錯 3 寶",
        "kind": "standard",
        "notes": "【37 分鐘實作＋除錯流程】控時預案：若有學員卡在純文字副檔名存檔（存成 .json.txt），直接讓他從網頁下載 02_內部報修派工中樞.blueprint.json 繼續完成匯入 3 步體檢與測試信驗收。",
        "body": """
        <div class="slide-head">
          <span class="unit-tag">UNIT 05 · IMPORT &amp; DEBUG LOOP</span>
          <h2>改寫匯入「3 步體檢」＋ Make 出錯「除錯 3 寶」</h2>
        </div>
        <div class="split-2">
          <div class="panel-card">
            <h3>匯入新藍圖後，固定照順序做這 3 步體檢</h3>
            <div class="kit-item"><span>1</span><div><strong>補綁個人連線與防干擾檢查</strong><p>點開驚嘆號圓球選回自己帳號，確認 <code>#1 Subject=測試</code>，並刪除 <code>#6</code> 預設 <code>your-email@gmail.com</code> 改填自己信箱。</p></div></div>
            <div class="kit-item"><span>2</span><div><strong>先更新 #3 Parse JSON（9 欄位結構）</strong><p>新建 <code>報修派工AI輸出結構</code> → <code>Generator</code> 貼 9 欄範例存檔，讓 <code>location_or_item</code> 標籤先出現。</p></div></div>
            <div class="kit-item"><span>3</span><div><strong>再接 #5 Sheets 報修紀錄分頁與 L 欄</strong><p><code>#5</code> 改選 <code>報修紀錄</code> 並在 L 欄補點 <code>3. location_or_item</code>，寄出報修測試信按 Run 驗收。</p></div></div>
          </div>
          <div class="panel-card dark-card">
            <h3>出現紅字別慌，收集「除錯 3 寶」貼回給 AI</h3>
            <ol class="dark-steps">
              <li><strong>哪顆球出錯</strong>：模組編號與名稱（例 <code>#3 Parse JSON</code>）</li>
              <li><strong>完整紅字錯誤訊息</strong>：直接複製 Make 彈出的英文 Error 原文</li>
              <li><strong>上一顆球的 Output</strong>：點前顆球白色氣泡，複製實際吐出的資料</li>
            </ol>
            <div class="dark-tip">把這 3 寶搭配講義急救提示詞一起貼給 AI，通常一輪就能指出要修改哪一格。</div>
          </div>
        </div>
        """,
    },
    # 25
    {
        "unit": "單元 6",
        "label": "25 單元 6：流程變體與交接",
        "kind": "section",
        "notes": "【5:00–6:00 單元 6，60 分鐘】最後一小時把單筆工具升級成「可展示的每日彙報＋可安心排程上線＋可交接同事的標準包」。",
        "body": """
        <div class="section-layout">
          <div class="sec-meta">UNIT 06 · 5:00 – 6:00（60 分鐘）</div>
          <h1 class="sec-title">流程變體與交接</h1>
          <p class="sec-lead">學會多筆彙整變體、排程防呆、額度控管與資安紅綠燈，帶走能交給同事接手的標準交接包。</p>
          <div class="sec-goals">
            <div class="goal-item"><span>01</span>看懂 3 種常用骨架（單筆三路／每日 HTML 日報／批次陣列進階）</div>
            <div class="goal-item"><span>02</span>完成 4 顆球 <code>03_每日信件彙報</code>（HTML 日報）並匯出第 2 份母版</div>
            <div class="goal-item"><span>03</span>掌握上線 4 大防呆、1,000 次額度帳本、資安紅綠燈與交接 5 件套</div>
          </div>
        </div>
        """,
    },
    # 26
    {
        "unit": "單元 6",
        "label": "26 三種常用骨架與 03_每日信件彙報",
        "kind": "standard",
        "notes": "【30 分鐘】控時預案：若 5:30 剩餘時間不足 25 分鐘，將「手拉 4 顆球」改為直接匯入 03_每日信件彙報_母版.blueprint.json 補連線跑出 HTML 日報，可省下 12 分鐘保住上線防呆與交接重點。",
        "body": """
        <div class="slide-head">
          <span class="unit-tag">UNIT 06 · VARIANTS &amp; DAILY DIGEST</span>
          <h2>行政自動化 3 種常用骨架 × 4 顆球手做 HTML 日報</h2>
        </div>
        <div class="cards-3">
          <div class="skel-card">
            <div class="sk-badge">骨架 A · 母版 01 / 02</div>
            <h3>單筆三路分流</h3>
            <p><code>Gmail(1)</code> → <code>Gemini</code> → <code>Parse</code> → <code>Router</code></p>
            <div class="sk-use">適用：每封都要進總表、緊急即刻通知。</div>
          </div>
          <div class="skel-card featured">
            <div class="sk-badge">骨架 B1 · 母版 03（本節實作）</div>
            <h3>4 顆球每日 HTML 日報</h3>
            <p><code>Gmail(5)</code> → <code>Text Aggregator</code> → <code>Gemini(HTML)</code> → <code>Gmail(Raw HTML)</code></p>
            <div class="sk-use">裝訂機把 5 封信合 1 份，AI 只叫 1 次，寄出清楚好讀的彩色日報。</div>
          </div>
          <div class="skel-card">
            <div class="sk-badge">骨架 B2 · 進階 04（10 顆球）</div>
            <h3>高量批次陣列分流</h3>
            <p><code>Array Aggregator</code> → <code>Transform to JSON</code> → <code>Gemini(陣列)</code> → <code>Iterator</code> → <code>Router</code></p>
            <div class="sk-use">裝訂機合批＋序列化省額度，再用拆訂書針逐筆進分流。</div>
          </div>
        </div>
        <div class="callout-bar teal">
          <strong>兩個關鍵積木白話記：</strong>
          <span><code>Aggregator（裝訂機）</code>＝把多筆 Bundle 併成 1 份，大幅省下 AI 呼叫次數；<code>Iterator（拆訂書針）</code>＝把 AI 吐回的清單陣列重新拆回一筆一筆執行動作。</span>
        </div>
        """,
    },
    # 27
    {
        "unit": "單元 6",
        "label": "27 上線排程 4 大防呆、額度帳本與資安紅綠燈",
        "kind": "standard",
        "notes": "【10 分鐘】這頁是企業與主管最關心的風險控制！務必強調：免費版超額不會扣錢、公司正式上線要綁 Paid Tier 商用條款（不拿資料訓練模型）。",
        "body": """
        <div class="slide-head">
          <span class="unit-tag">UNIT 06 · PRODUCTION GUARDRAILS</span>
          <h2>正式打開 <code>Scheduling ON</code> 前：4 大防呆・額度・資安</h2>
        </div>
        <div class="split-2">
          <div class="panel-card">
            <h3>上線必檢 4 大防呆 ＋ 1,000 次額度帳本</h3>
            <ul class="clean-list">
              <li><strong>1. 防重複讀信</strong>：單筆版改 <code>Watch Emails</code> 或 <code>Only unread messages</code>（日報版改撈近 24 小時）。</li>
              <li><strong>2. 防自己寄自己無限迴圈</strong>：清空測試用 <code>Subject=測試</code>，寄給團隊信箱或加 Filter 排除通報主旨。</li>
              <li><strong>3. 守住免費額度</strong>：合理排程頻率＋<code>Limit 5–10</code>；<code>03 日報</code> 每天 1 次 ≈ <strong>每月僅 120 次</strong>（超額只暫停不扣款）。</li>
              <li><strong>4. 防靜默停機</strong>：Make 連續失敗 3 次會自動關閉排程，留意 <code>Execution error</code> 通知信。</li>
            </ul>
          </div>
          <div class="panel-card">
            <h3>職場資安紅綠燈（資料能不能餵 AI？）</h3>
            <div class="light-row g"><span>綠燈</span><div><strong>練習信、公開公告、去識別報修</strong><p>可用個人免費 AI Studio API Key 練習驗證。</p></div></div>
            <div class="light-row y"><span>黃燈</span><div><strong>內部會議紀錄、專案進度、客戶詢價</strong><p>正式上線必切換 <strong>Paid Tier 付費 API</strong> 或企業 Workspace（承諾不用於訓練模型）。</p></div></div>
            <div class="light-row r"><span>紅燈</span><div><strong>薪資、個資病歷、未公開財報、機密合約</strong><p>嚴禁走個人雲端 API，須走 IT 核准之企業加密／地端環境。</p></div></div>
          </div>
        </div>
        """,
    },
    # 28
    {
        "unit": "單元 6",
        "label": "28 職場交接 5 件套與結業總盤點",
        "kind": "cover",
        "notes": "【20 分鐘交接與結業】帶學員確認桌面已備妥 5 件套資料夾與 1 頁式交接規格書，最後提醒網頁講義網址、4 套藍圖與 PDF 下載入口可永久留存查閱。",
        "body": """
        <div class="slide-head">
          <span class="unit-tag">WRAP-UP &amp; HANDOVER</span>
          <h2>結業帶走這套「職場可複用・可交接自動化工具箱」</h2>
        </div>
        <div class="handover-grid">
          <div class="ho-box">
            <div class="ho-num">01</div>
            <h4>4 套去敏 Make 藍圖</h4>
            <p><code>01</code> 標準母版 A、<code>02</code> 報修派工、<code>03</code> 每日 HTML 彙報、<code>04</code> 批次進階版</p>
          </div>
          <div class="ho-box">
            <div class="ho-num">02</div>
            <h4>Google Sheets 雙分頁總表</h4>
            <p><code>信件紀錄</code>（11 欄）＋ <code>報修紀錄</code>（12 欄），標準欄位契約零位移</p>
          </div>
          <div class="ho-box">
            <div class="ho-num">03</div>
            <h4>3 套 AI 萬用提示詞</h4>
            <p>改裝規劃清單（單元 4）、安全改寫藍圖（單元 5）、Make 報錯急救（單元 5）</p>
          </div>
          <div class="ho-box">
            <div class="ho-num">04</div>
            <h4>1 頁式職場交接規格書</h4>
            <p>連線替換表、新增欄位 3 處同步清單、上線防呆與異常排錯 3 步驟</p>
          </div>
        </div>
        <div class="closing-cta">
          <div>
            <h3>下一步行動：挑一件每週重複做超過 30 分鐘的行政信件任務</h3>
            <p>填入講義「5 格需求表」→ 附上今天的標準母版 → 交給 AI 改裝，本週就能做出你的第一個職場自動化流程。</p>
          </div>
          <div class="closing-links">
            <a class="cta-btn primary" href="./index.html">開啟完整互動講義</a>
            <a class="cta-btn ghost" href="./Make-6hrs-學員講義.pdf" target="_blank">下載列印版 PDF</a>
          </div>
        </div>
        """,
    },
]


# Exact mapping from 1-indexed slide number to (display range, target physical PDF page)
# Verified directly against web/Make-6hrs-學員講義.pdf (53 pages: p.1 Cover, p.2-53 Body).
PDF_REFS = {
    1:  ("p.1", 1),
    2:  ("p.1（目錄）", 1),
    3:  ("p.50–51", 50),
    4:  ("p.2–7", 2),
    5:  ("p.2–3", 2),
    6:  ("p.4", 4),
    7:  ("p.4–7", 4),
    8:  ("p.8–15", 8),
    9:  ("p.8–9", 8),
    10: ("p.9–11", 9),
    11: ("p.11–15", 11),
    12: ("p.16–26", 16),
    13: ("p.16", 16),
    14: ("p.17–19", 17),
    15: ("p.19–22", 19),
    16: ("p.23–26", 23),
    17: ("p.27–32", 27),
    18: ("p.27–28", 27),
    19: ("p.28–30", 28),
    20: ("p.30–32", 30),
    21: ("p.33–41", 33),
    22: ("p.33–34", 33),
    23: ("p.34", 34),
    24: ("p.35–41", 35),
    25: ("p.42–49", 42),
    26: ("p.42–46", 42),
    27: ("p.46–47、53", 46),
    28: ("p.47–50", 47),
}


def render_deck(include_notes: bool = False, asset_prefix: str = ".") -> str:
    total = len(SLIDES)
    slide_html = []
    unit_starts = []
    seen_units = set()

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

    grid_cards = "".join(
        f'''<button type="button" class="ov-card" data-jump="{idx}">
  <div class="ov-top"><span class="ov-num">{idx:02d}</span><span class="ov-pdf">PDF {html.escape(PDF_REFS[idx][0])}</span></div>
  <span class="ov-unit">{html.escape(s["unit"])}</span>
  <span class="ov-title">{html.escape(s["label"].split(" ", 1)[1] if " " in s["label"] else s["label"])}</span>
</button>'''
        for idx, s in enumerate(SLIDES, start=1)
    )

    deck_title = "Make 6 小時實戰班：講師專用簡報（含備忘錄，28 頁）" if include_notes else "Make 6 小時實戰班：課堂互動簡報（28 頁）"
    deck_desc = (
        "Make 6 小時實戰班全套 6 單元 16:9 講師專用簡報，含講師備忘錄、章節跳轉、網格總覽與列印模式。"
        if include_notes
        else "Make 6 小時實戰班全套 6 單元 16:9 課堂投影片，含章節跳轉、對應 PDF 頁碼、網格總覽與全螢幕模式。"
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
      min-width: 64px;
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
    .stage-viewport.notes-open {{ bottom: 156px; }}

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
      height: 112px;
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
      grid-template-columns: repeat(auto-fill, minmax(260px, 1fr));
      gap: 14px;
    }}
    .ov-card {{
      text-align: left;
      background: #262320;
      border: 1px solid #3D3833;
      border-radius: 10px;
      padding: 14px 16px;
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
    .ov-num {{ font-family: var(--font-mono); font-size: 12px; color: #C4B5FD; font-weight: 700; }}
    .ov-pdf {{ font-family: var(--font-mono); font-size: 11px; color: #FDE68A; background: rgba(251,191,36,0.14); padding: 2px 7px; border-radius: 999px; font-weight: 700; }}
    .ov-unit {{ font-size: 11.5px; color: #5EEAD4; font-weight: 700; }}
    .ov-title {{ font-size: 15px; font-weight: 700; line-height: 1.4; }}

    /* ================= SLIDE CANVAS STYLES (1920x1080) ================= */
    .slide {{
      display: none;
      position: absolute;
      inset: 0;
      background: var(--paper);
      padding: 72px 96px 86px;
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
      left: 96px; right: 96px; bottom: 30px;
      display: flex;
      justify-content: space-between;
      align-items: center;
      font-size: 18px;
      color: var(--muted);
      border-top: 1px solid var(--border);
      padding-top: 14px;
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
      padding: 3px 9px;
      border-radius: 7px;
    }}
    .slide.kind-section code {{
      background: rgba(167, 139, 250, 0.18);
      color: #DDD6FE;
    }}

    /* Headings */
    .slide-head {{ margin-bottom: 34px; }}
    .unit-tag {{
      display: inline-block;
      font-family: var(--font-mono);
      font-size: 17px;
      font-weight: 700;
      letter-spacing: 0.1em;
      color: var(--violet);
      margin-bottom: 10px;
    }}
    .slide-head h2 {{
      margin: 0;
      font-size: 46px;
      line-height: 1.25;
      font-weight: 800;
      color: var(--ink);
      text-wrap: pretty;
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
      font-size: 84px;
      line-height: 1.15;
      font-weight: 900;
      color: #FFFFFF;
    }}
    .sec-lead {{
      margin: 0 0 52px;
      font-size: 32px;
      line-height: 1.55;
      color: #D6D3E6;
      max-width: 1260px;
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
      font-size: 28px;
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
      gap: 36px;
      margin-bottom: 28px;
    }}
    .half-panel {{
      background: var(--surface);
      border: 2px solid var(--border);
      border-radius: 20px;
      overflow: hidden;
    }}
    .half-banner {{
      padding: 18px 28px;
      font-size: 24px;
      font-weight: 800;
      color: #fff;
    }}
    .half-banner.violet {{ background: var(--violet); }}
    .half-banner.teal {{ background: var(--teal); }}
    .timeline-list {{ padding: 24px 28px; display: flex; flex-direction: column; gap: 22px; }}
    .tl-item {{ display: flex; gap: 20px; align-items: flex-start; }}
    .tl-time {{
      font-family: var(--font-mono);
      font-size: 19px;
      font-weight: 700;
      color: var(--violet-dark);
      background: var(--violet-soft);
      padding: 6px 12px;
      border-radius: 8px;
      flex-shrink: 0;
      margin-top: 2px;
    }}
    .tl-item strong {{ font-size: 24px; display: block; margin-bottom: 4px; }}
    .tl-item p {{ margin: 0; font-size: 21px; color: var(--muted); line-height: 1.45; }}

    .bottom-strip {{
      background: var(--surface);
      border: 2px solid var(--border);
      border-radius: 14px;
      padding: 20px 28px;
      font-size: 24px;
      line-height: 1.5;
      color: var(--ink);
    }}

    /* Check 5 */
    .check-grid-5 {{
      display: grid;
      grid-template-columns: repeat(5, 1fr);
      gap: 22px;
      margin-bottom: 34px;
    }}
    .check-card {{
      background: var(--surface);
      border: 2px solid var(--border);
      border-radius: 18px;
      padding: 28px 24px;
    }}
    .num-badge {{
      font-family: var(--font-mono);
      font-size: 22px;
      font-weight: 800;
      color: var(--violet);
      margin-bottom: 14px;
    }}
    .check-card h3 {{ margin: 0 0 12px; font-size: 26px; }}
    .check-card p {{ margin: 0; font-size: 21px; line-height: 1.55; color: var(--muted); }}

    .callout-bar {{
      border-radius: 16px;
      padding: 24px 32px;
      font-size: 24px;
      line-height: 1.55;
      display: flex;
      flex-direction: column;
      gap: 6px;
    }}
    .callout-bar.teal {{ background: var(--teal-soft); border: 2px solid #99F6E4; color: #115E59; }}
    .callout-bar.violet {{ background: var(--violet-soft); border: 2px solid #DDD6FE; color: var(--violet-dark); }}

    /* 4-layer flow */
    .flow-4 {{
      display: flex;
      align-items: stretch;
      gap: 16px;
      margin-bottom: 34px;
    }}
    .flow-stage {{
      flex: 1;
      background: var(--surface);
      border: 2px solid var(--border);
      border-radius: 20px;
      padding: 30px 26px;
      display: flex;
      flex-direction: column;
    }}
    .flow-stage.s2 {{ border-color: #C4B5FD; background: #FAF8FF; }}
    .flow-stage.s3 {{ border-color: #99F6E4; background: #F3FDFA; }}
    .stage-no {{ font-family: var(--font-mono); font-size: 17px; font-weight: 700; color: var(--muted); margin-bottom: 10px; }}
    .flow-stage h3 {{ margin: 0 0 8px; font-size: 30px; }}
    .stage-meta {{ font-size: 21px; font-weight: 700; color: var(--violet); margin-bottom: 14px; }}
    .flow-stage p {{ margin: 0 0 22px; font-size: 22px; color: var(--muted); flex: 1; }}
    .stage-ex {{
      font-family: var(--font-mono);
      font-size: 19px;
      font-weight: 700;
      background: var(--paper);
      padding: 10px 14px;
      border-radius: 10px;
      text-align: center;
    }}
    .flow-arrow {{
      display: flex;
      align-items: center;
      font-size: 40px;
      font-weight: 800;
      color: var(--violet);
    }}
    .compare-strip {{
      display: grid;
      grid-template-columns: 1fr 1fr;
      gap: 24px;
    }}
    .compare-strip > div {{
      background: var(--surface);
      border: 2px solid var(--border);
      border-radius: 16px;
      padding: 22px 28px;
      font-size: 23px;
      line-height: 1.55;
    }}

    /* 2x2 grids */
    .grid-2x2 {{
      display: grid;
      grid-template-columns: 1fr 1fr;
      gap: 28px;
      margin-bottom: 24px;
    }}
    .vocab-card, .blind-card {{
      background: var(--surface);
      border: 2px solid var(--border);
      border-radius: 20px;
      padding: 34px 36px;
    }}
    .vocab-card.highlight-v {{ border-color: #C4B5FD; background: #FAF8FF; }}
    .vocab-card.highlight-t {{ border-color: #99F6E4; background: #F4FDFA; }}
    .vocab-top {{ display: flex; justify-content: space-between; align-items: baseline; margin-bottom: 16px; }}
    .vocab-en {{ font-family: var(--font-mono); font-size: 36px; font-weight: 800; color: var(--violet); }}
    .vocab-zh {{ font-size: 24px; font-weight: 700; color: var(--ink); }}
    .vocab-card p, .blind-card p {{ margin: 0; font-size: 24px; line-height: 1.6; color: var(--muted); }}
    .b-num {{ font-family: var(--font-mono); font-size: 19px; font-weight: 800; color: var(--warn); margin-bottom: 10px; }}
    .blind-card h3 {{ margin: 0 0 12px; font-size: 28px; }}

    /* Splits */
    .split-60-40 {{ display: grid; grid-template-columns: 1.35fr 0.95fr; gap: 36px; align-items: stretch; }}
    .split-35-65 {{ display: grid; grid-template-columns: 0.72fr 1.28fr; gap: 32px; align-items: stretch; }}
    .split-2 {{ display: grid; grid-template-columns: 1fr 1fr; gap: 32px; align-items: stretch; }}

    .step-panel, .panel-card {{
      background: var(--surface);
      border: 2px solid var(--border);
      border-radius: 20px;
      padding: 32px 36px;
    }}
    .step-panel h3, .panel-card h3 {{ margin: 0 0 20px; font-size: 28px; }}
    .big-steps {{ margin: 0; padding-left: 30px; display: flex; flex-direction: column; gap: 20px; font-size: 24px; line-height: 1.55; }}
    .inline-kv {{ display: inline-block; margin: 8px 10px 0 0; font-size: 21px; background: var(--paper); padding: 4px 12px; border-radius: 8px; }}

    .bubble-mock {{
      background: var(--dark-card);
      color: #F4F3FA;
      border-radius: 20px;
      padding: 32px 34px;
      display: flex;
      flex-direction: column;
      justify-content: center;
    }}
    .mock-head {{ font-family: var(--font-mono); font-size: 22px; font-weight: 700; color: #5EEAD4; margin-bottom: 22px; }}
    .mock-row {{
      display: flex;
      justify-content: space-between;
      gap: 18px;
      padding: 13px 0;
      border-bottom: 1px solid rgba(255,255,255,0.1);
      font-size: 22px;
    }}
    .mock-row:last-child {{ border-bottom: none; }}
    .mock-row .k {{ font-family: var(--font-mono); color: #C4B5FD; font-weight: 700; }}
    .mock-row .v {{ color: #E7E5F2; text-align: right; }}

    /* Role boxes & Code Compare */
    .role-box {{
      border-radius: 14px;
      padding: 22px 24px;
      margin-bottom: 18px;
    }}
    .role-box:last-child {{ margin-bottom: 0; }}
    .role-box.violet-soft {{ background: var(--violet-soft); }}
    .role-box.teal-soft {{ background: var(--teal-soft); }}
    .role-box.warn-soft {{ background: var(--warn-soft); }}
    .role-title {{ font-size: 23px; font-weight: 800; margin-bottom: 8px; }}
    .role-box p {{ margin: 0; font-size: 21px; line-height: 1.55; }}

    .code-compare {{
      border-radius: 14px;
      overflow: hidden;
      margin-bottom: 18px;
      border: 2px solid var(--border);
    }}
    .code-compare:last-child {{ margin-bottom: 0; }}
    .code-compare.ok {{ border-color: #6EE7B7; }}
    .code-compare.bad {{ border-color: #FCA5A5; }}
    .cc-label {{ padding: 12px 18px; font-size: 20px; font-weight: 700; }}
    .code-compare.ok .cc-label {{ background: var(--teal-soft); color: #065F46; }}
    .code-compare.bad .cc-label {{ background: var(--red-soft); color: var(--red); }}
    .code-compare pre {{
      margin: 0;
      padding: 16px 20px;
      background: var(--dark-card);
      color: #F4F3FA;
      font-family: var(--font-mono);
      font-size: 20px;
      line-height: 1.5;
    }}

    /* Tables */
    .schema-wrap {{ display: grid; grid-template-columns: 1.45fr 0.55fr; gap: 28px; align-items: stretch; }}
    .deck-table {{
      width: 100%;
      border-collapse: collapse;
      background: var(--surface);
      border: 2px solid var(--border);
      border-radius: 16px;
      overflow: hidden;
      font-size: 22px;
      line-height: 1.45;
    }}
    .deck-table.compact {{ font-size: 21px; }}
    .deck-table thead th {{
      background: #EFECE6;
      text-align: left;
      padding: 16px 20px;
      font-weight: 800;
      border-bottom: 2px solid var(--border);
    }}
    .deck-table tbody td {{
      padding: 16px 20px;
      border-bottom: 1px solid var(--border);
      vertical-align: top;
    }}
    .deck-table tbody tr:last-child td {{ border-bottom: none; }}
    .deck-table tr.row-v td {{ background: #FAF8FF; }}
    .deck-table tr.row-t td {{ background: #F2FDF9; }}
    .deck-table.big-matrix {{ margin-bottom: 30px; font-size: 25px; }}
    .deck-table.big-matrix td, .deck-table.big-matrix th {{ padding: 22px 24px; }}
    .deck-table td.yes {{ color: #065F46; font-weight: 800; }}
    .deck-table td.no {{ color: var(--muted); font-weight: 600; }}

    .side-note-box {{
      background: var(--surface);
      border: 2px solid var(--border);
      border-radius: 16px;
      padding: 24px 26px;
      font-size: 21px;
      line-height: 1.55;
    }}
    .side-note-box h4 {{ margin: 0 0 10px; font-size: 23px; color: var(--violet-dark); }}
    .side-note-box p {{ margin: 0 0 14px; }}
    .side-note-box hr {{ border: none; border-top: 1px solid var(--border); margin: 18px 0; }}
    .side-note-box ul {{ margin: 0; padding-left: 22px; }}

    /* Test cards & 3-col cards */
    .config-strip {{
      display: flex;
      justify-content: space-between;
      background: var(--surface);
      border: 2px solid var(--border);
      border-radius: 14px;
      padding: 18px 28px;
      font-size: 22px;
      margin-bottom: 28px;
    }}
    .cards-3 {{
      display: grid;
      grid-template-columns: repeat(3, 1fr);
      gap: 26px;
      margin-bottom: 26px;
    }}
    .test-card, .route-card, .skel-card {{
      background: var(--surface);
      border: 2px solid var(--border);
      border-radius: 20px;
      padding: 30px 28px;
      display: flex;
      flex-direction: column;
    }}
    .tc-head, .rc-tag, .sk-badge {{
      font-family: var(--font-mono);
      font-size: 18px;
      font-weight: 800;
      margin-bottom: 12px;
    }}
    .tc-red .tc-head {{ color: var(--red); }}
    .tc-violet .tc-head {{ color: var(--violet); }}
    .tc-gray .tc-head {{ color: var(--muted); }}
    .test-card h4, .route-card h3, .skel-card h3 {{ margin: 0 0 14px; font-size: 28px; line-height: 1.35; }}
    .test-card p, .route-card p, .skel-card p {{ margin: 0 0 22px; font-size: 22px; line-height: 1.55; color: var(--muted); flex: 1; }}
    .tc-flags {{ display: flex; flex-direction: column; gap: 10px; }}
    .flag {{
      font-family: var(--font-mono);
      font-size: 20px;
      font-weight: 700;
      padding: 10px 14px;
      border-radius: 10px;
    }}
    .flag.on {{ background: var(--teal-soft); color: #065F46; }}
    .flag.off {{ background: #F1EFEA; color: var(--muted); }}

    /* Architecture canvas Slide 13 */
    .arch-canvas {{
      background: var(--surface);
      border: 2px solid var(--border);
      border-radius: 24px;
      padding: 44px 48px;
      display: flex;
      flex-direction: column;
      gap: 38px;
    }}
    .arch-main-chain {{
      display: flex;
      align-items: center;
      justify-content: space-between;
    }}
    .mod-node {{
      background: var(--surface-soft);
      border: 3px solid var(--border);
      border-radius: 18px;
      padding: 18px 16px;
      min-width: 230px;
      flex: 1;
      text-align: center;
    }}
    .mod-node span {{
      display: inline-block;
      font-family: var(--font-mono);
      font-size: 18px;
      font-weight: 800;
      padding: 3px 12px;
      border-radius: 999px;
      margin-bottom: 8px;
      background: var(--violet);
      color: #fff;
    }}
    .mod-node.n-gmail span {{ background: #DC2626; }}
    .mod-node.n-ai span {{ background: #2563EB; }}
    .mod-node.n-json span {{ background: #D97706; }}
    .mod-node.n-router span {{ background: var(--violet); }}
    .mod-node.n-sheets span {{ background: #15803D; }}
    .mod-node.n-docs span {{ background: #1D4ED8; }}
    .mod-node strong {{ display: block; font-size: 26px; margin-bottom: 6px; }}
    .mod-node small {{ display: block; font-size: 19px; color: var(--muted); line-height: 1.4; }}
    .mod-node.wide {{
      flex: 1;
      text-align: left;
      display: flex;
      align-items: center;
      gap: 20px;
      padding: 18px 26px;
    }}
    .mod-node.wide span {{ margin-bottom: 0; }}
    .mod-node.wide strong {{ margin-bottom: 0; font-size: 23px; min-width: 290px; }}
    .arch-line {{
      flex: 0 0 36px;
      height: 4px;
      background: #C4B5FD;
    }}
    .arch-line.short {{ flex: 0 0 48px; }}
    .arch-branches {{
      display: flex;
      flex-direction: column;
      gap: 18px;
      padding-left: 60px;
      border-left: 4px dashed #C4B5FD;
    }}
    .branch-row {{ display: flex; align-items: center; gap: 0; }}
    .filter-pill {{
      width: 460px;
      flex-shrink: 0;
      font-size: 21px;
      font-weight: 700;
      padding: 14px 22px;
      border-radius: 12px;
      border: 2px solid var(--border);
    }}
    .filter-pill.f-all {{ background: #F0FDF4; border-color: #86EFAC; color: #166534; }}
    .filter-pill.f-warn {{ background: var(--warn-soft); border-color: #FCD34D; color: #92400E; }}
    .filter-pill.f-teal {{ background: var(--violet-soft); border-color: #C4B5FD; color: var(--violet-dark); }}

    /* Lists & badges */
    .step-badge {{
      display: inline-block;
      font-size: 22px;
      font-weight: 800;
      padding: 10px 20px;
      border-radius: 12px;
      margin-bottom: 22px;
      color: #fff;
    }}
    .step-badge.violet {{ background: var(--violet); }}
    .step-badge.teal {{ background: var(--teal); }}
    .clean-list {{
      margin: 0 0 22px;
      padding-left: 28px;
      display: flex;
      flex-direction: column;
      gap: 14px;
      font-size: 22px;
      line-height: 1.5;
    }}
    .lead-note {{ font-size: 22px; line-height: 1.55; color: var(--ink); margin: 0 0 20px; background: var(--paper); padding: 16px 20px; border-radius: 12px; }}
    .mini-check {{
      background: var(--teal-soft);
      color: #065F46;
      font-size: 21px;
      font-weight: 700;
      padding: 14px 20px;
      border-radius: 12px;
    }}

    .rc-tag {{ color: var(--violet); }}
    .rc-filter {{
      background: var(--paper);
      padding: 14px 18px;
      border-radius: 12px;
      font-size: 21px;
      font-weight: 700;
      margin-bottom: 18px;
    }}
    .rc-tip {{
      font-size: 19px;
      font-weight: 700;
      color: var(--teal);
      border-top: 1px solid var(--border);
      padding-top: 14px;
    }}

    /* Kit items & Zones */
    .kit-item {{
      display: flex;
      gap: 20px;
      align-items: flex-start;
      padding: 18px 0;
      border-bottom: 1px solid var(--border);
    }}
    .kit-item:last-child {{ border-bottom: none; }}
    .kit-item span {{
      width: 44px; height: 44px;
      border-radius: 12px;
      background: var(--violet);
      color: #fff;
      font-family: var(--font-mono);
      font-size: 22px;
      font-weight: 800;
      display: flex;
      align-items: center;
      justify-content: center;
      flex-shrink: 0;
    }}
    .kit-item strong {{ font-size: 24px; display: block; margin-bottom: 4px; }}
    .kit-item p {{ margin: 0; font-size: 21px; color: var(--muted); line-height: 1.45; }}

    .zone-card {{
      border-radius: 20px;
      overflow: hidden;
      border: 2px solid var(--border);
      background: var(--surface);
    }}
    .zone-card.safe {{ border-color: #6EE7B7; }}
    .zone-card.danger {{ border-color: #FCA5A5; }}
    .zone-head {{ padding: 22px 30px; font-size: 26px; font-weight: 800; }}
    .zone-card.safe .zone-head {{ background: var(--teal-soft); color: #065F46; }}
    .zone-card.danger .zone-head {{ background: var(--red-soft); color: var(--red); }}
    .zone-card ul {{
      margin: 0;
      padding: 28px 34px 28px 54px;
      display: flex;
      flex-direction: column;
      gap: 18px;
      font-size: 23px;
      line-height: 1.5;
    }}

    .panel-card.dark-card {{
      background: var(--dark-card);
      border-color: #35304D;
      color: #F4F3FA;
    }}
    .panel-card.dark-card h3 {{ color: #5EEAD4; }}
    .dark-steps {{
      margin: 0 0 28px;
      padding-left: 30px;
      display: flex;
      flex-direction: column;
      gap: 20px;
      font-size: 24px;
      line-height: 1.55;
    }}
    .dark-steps code {{ background: rgba(167,139,250,0.2); color: #DDD6FE; }}
    .dark-tip {{
      background: rgba(94, 234, 212, 0.14);
      border: 1px solid rgba(94, 234, 212, 0.35);
      color: #CCFBF1;
      padding: 18px 22px;
      border-radius: 14px;
      font-size: 22px;
      line-height: 1.5;
    }}

    /* Skeleton featured */
    .skel-card.featured {{ border-color: var(--violet); background: #FAF8FF; }}
    .sk-badge {{ color: var(--violet); }}
    .sk-use {{
      background: var(--paper);
      padding: 14px 18px;
      border-radius: 12px;
      font-size: 20px;
      font-weight: 600;
      color: var(--ink);
    }}

    /* Traffic Light */
    .light-row {{
      display: flex;
      gap: 20px;
      align-items: flex-start;
      padding: 18px 20px;
      border-radius: 14px;
      margin-bottom: 16px;
    }}
    .light-row:last-child {{ margin-bottom: 0; }}
    .light-row.g {{ background: #ECFDF5; }}
    .light-row.y {{ background: #FFFBEB; }}
    .light-row.r {{ background: #FEF2F2; }}
    .light-row span {{
      font-size: 20px;
      font-weight: 800;
      padding: 6px 14px;
      border-radius: 999px;
      color: #fff;
      flex-shrink: 0;
    }}
    .light-row.g span {{ background: #059669; }}
    .light-row.y span {{ background: #D97706; }}
    .light-row.r span {{ background: #DC2626; }}
    .light-row strong {{ font-size: 23px; display: block; margin-bottom: 4px; }}
    .light-row p {{ margin: 0; font-size: 20px; line-height: 1.45; color: var(--ink); }}

    /* Handover Slide 28 */
    .handover-grid {{
      display: grid;
      grid-template-columns: repeat(4, 1fr);
      gap: 24px;
      margin-bottom: 34px;
    }}
    .ho-box {{
      background: var(--surface);
      border: 2px solid var(--border);
      border-radius: 20px;
      padding: 28px 26px;
    }}
    .ho-num {{ font-family: var(--font-mono); font-size: 24px; font-weight: 900; color: var(--violet); margin-bottom: 12px; }}
    .ho-box h4 {{ margin: 0 0 12px; font-size: 26px; }}
    .ho-box p {{ margin: 0; font-size: 21px; line-height: 1.55; color: var(--muted); }}
    .closing-cta {{
      background: var(--dark-card);
      color: #fff;
      border-radius: 20px;
      padding: 34px 42px;
      display: flex;
      justify-content: space-between;
      align-items: center;
      gap: 32px;
    }}
    .closing-cta h3 {{ margin: 0 0 10px; font-size: 30px; color: #fff; }}
    .closing-cta p {{ margin: 0; font-size: 22px; color: #D6D3E6; }}
    .closing-links {{ display: flex; gap: 16px; flex-shrink: 0; }}
    .cta-btn {{
      text-decoration: none;
      font-size: 22px;
      font-weight: 700;
      padding: 16px 28px;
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
      <h2>全課 28 頁投影片總覽（點選直接跳轉，按 Esc 關閉）</h2>
      <button type="button" class="ctrl-btn" id="closeGridBtn">關閉 (Esc)</button>
    </div>
    <div class="ov-grid" id="ovGrid">
      {grid_cards}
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
      const STORAGE_KEY = "make6hrs_slide_idx_v1";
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

    OUT_INSTRUCTOR_SLIDES.parent.mkdir(parents=True, exist_ok=True)
    OUT_INSTRUCTOR_SLIDES.write_text(render_deck(include_notes=True, asset_prefix="../web"), encoding="utf-8")
    print(f"Built {OUT_INSTRUCTOR_SLIDES} ({OUT_INSTRUCTOR_SLIDES.stat().st_size:,} bytes, {total} slides, instructor edition)")


if __name__ == "__main__":
    build()
