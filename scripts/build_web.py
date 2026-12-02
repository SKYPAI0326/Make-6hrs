#!/usr/bin/env python3
"""
Build the interactive learner-facing HTML course handout for Make-6hrs.
Source of truth: docs/課程總藍圖.md, units/01..06.md, units/appendix-課前準備與附錄.md
Output: web/index.html (self-contained, zero external JS deps, one-click Copy buttons,
        interactive localStorage checklists, responsive CJK typography, blueprint downloads).
"""

import html
import os
import re
import shutil
from pathlib import Path
from markdown_it import MarkdownIt

ROOT = Path(__file__).resolve().parent.parent
OUT_HTML = ROOT / "web" / "index.html"

SECTIONS = [
    {
        "id": "unit-1",
        "nav_badge": "單元 1",
        "nav_title": "工作流架構解析",
        "duration": "45 分",
        "file": ROOT / "units" / "01-工作流架構解析.md",
    },
    {
        "id": "unit-2",
        "nav_badge": "單元 2",
        "nav_title": "資料契約與欄位設計",
        "duration": "45 分",
        "file": ROOT / "units" / "02-資料契約與欄位設計.md",
    },
    {
        "id": "unit-3",
        "nav_badge": "單元 3",
        "nav_title": "實作範例流程（A 版）",
        "duration": "90 分",
        "file": ROOT / "units" / "03-實作範例流程.md",
    },
    {
        "id": "unit-4",
        "nav_badge": "單元 4",
        "nav_title": "AI 協同設計",
        "duration": "60 分",
        "file": ROOT / "units" / "04-AI協同設計.md",
    },
    {
        "id": "unit-5",
        "nav_badge": "單元 5",
        "nav_title": "JSON 修改與除錯",
        "duration": "60 分",
        "file": ROOT / "units" / "05-JSON修改與除錯.md",
    },
    {
        "id": "unit-6",
        "nav_badge": "單元 6",
        "nav_title": "流程變體與交接",
        "duration": "60 分",
        "file": ROOT / "units" / "06-流程變體與交接.md",
    },
    {
        "id": "appendix",
        "nav_badge": "附錄",
        "nav_title": "課前準備、速查與藍圖下載",
        "duration": "工具箱",
        "file": ROOT / "units" / "appendix-課前準備與附錄.md",
        "show_blueprints": True,
        "strip_instructor_notes": True,
    },
]

BLUEPRINTS = [
    {
        "tag": "母版 A · 單元 3",
        "title": "01_行政信件處理中樞_母版",
        "file": "01_行政信件處理中樞_母版.blueprint.json",
        "desc": "7 顆球單筆三路分流標準母版（Gmail → Gemini 8 欄 JSON → Parse JSON → Router → Sheets／Gmail／Docs），可作為單元 4～5 改裝與課後延伸起點。",
    },
    {
        "tag": "AI 改裝成品 · 單元 4–5",
        "title": "02_內部報修派工中樞",
        "file": "02_內部報修派工中樞.blueprint.json",
        "desc": "由母版 A 改寫為 9 欄位內部報修派工中樞（含 location_or_item，對接報修紀錄 12 欄分頁、緊急派工信與報修單）。",
    },
    {
        "tag": "母版 B1 · 單元 6",
        "title": "03_每日信件彙報_母版",
        "file": "03_每日信件彙報_母版.blueprint.json",
        "desc": "4 顆球多筆集中彙報母版（Gmail Limit=5 → Text Aggregator → Gemini HTML 日報 → Gmail Raw HTML）。",
    },
    {
        "tag": "批次進階 B2 · 延伸參考",
        "title": "04_行政信件處理中樞_批次進階版",
        "file": "04_行政信件處理中樞_批次進階版.blueprint.json",
        "desc": "10 顆球高量批次進階版（Array Aggregator → Filter → Transform to JSON → Gemini 陣列 JSON → Parse JSON → Iterator → Router）。",
    },
]

UNIT_RESCUE_MAP = {
    "unit-3": {
        "badge": "跟不上救援包 · 單元 3",
        "title": "手拉模組跟不上或想直接對照成品？一鍵下載 JSON 藍圖匯入 Make",
        "hint": "在 Make 空白畫布點底部 <code>... → Import Blueprint</code> 匯入後，補綁自己的連線、選取總表並將 #6 預設收件人改為自己的 Gmail 即可跑通。",
        "indices": [0],
    },
    "unit-4": {
        "badge": "母版起點下載 · 單元 4",
        "title": "上午母版還沒匯出？直接下載母版 A（.blueprint.json）餵給 Gemini 規劃改裝",
        "hint": "下載後直接上傳給網頁版 Gemini，搭配本單元規劃提示詞即可產出修改清單。",
        "indices": [0],
    },
    "unit-5": {
        "badge": "跟不上救援包 · 單元 5",
        "title": "AI 改寫或純文字存檔卡住了？直接下載本單元改裝成品匯入 Make",
        "hint": "匯入 <code>02_內部報修派工中樞</code> 後，照本單元「匯入後 3 步體檢」補連線、對接 <code>報修紀錄</code> 分頁與改收件信箱即可一次跑通。",
        "indices": [1, 0],
    },
    "unit-6": {
        "badge": "變體成品下載 · 單元 6",
        "title": "想直接體驗每日 HTML 日報或 10 顆球批次進階版？點下方下載 JSON 藍圖匯入 Make",
        "hint": "在 Make 空白畫布點底部 <code>... → Import Blueprint</code> 匯入，補綁連線並把寄信模組（03 為 #4、04 為 #9）的預設收件人改為自己信箱即可立刻試跑。",
        "indices": [2, 3],
    },
}

md = MarkdownIt("gfm-like", {"html": True, "breaks": False, "linkify": False})


def render_diagram_svg(plain_body: str):
    """Replace ASCII architecture / tree diagrams with crisp responsive inline SVGs."""
    # 1. Unit 1: 4-Layer Workflow Architecture
    if "1. 資料來源" in plain_body and "4. 後續動作" in plain_body:
        return (
            "架構圖｜工作流四層骨架",
            '''<svg viewBox="0 0 880 268" width="100%" role="img" aria-label="工作流四層骨架：資料來源、處理流程、控制邏輯、後續動作" xmlns="http://www.w3.org/2000/svg">
  <defs>
    <marker id="arr-v" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto">
      <path d="M0,1 L9,5 L0,9 z" fill="#6D28D9"/>
    </marker>
  </defs>
  <!-- Stage 1 -->
  <g transform="translate(10,12)">
    <rect width="194" height="244" rx="12" fill="#FFFFFF" stroke="#E5E1D8" stroke-width="1.5"/>
    <path d="M12,0 H182 A12,12 0 0 1 194,12 V62 H0 V12 A12,12 0 0 1 12,0 Z" fill="#FEF2F2"/>
    <line x1="0" y1="62" x2="194" y2="62" stroke="#FECACA" stroke-width="1.2"/>
    <text x="97" y="29" text-anchor="middle" font-size="14" font-weight="700" fill="#B91C1C">1. 資料來源</text>
    <text x="97" y="49" text-anchor="middle" font-size="11.5" font-weight="600" fill="#DC2626">Source</text>
    <text x="16" y="92" font-size="12.5" font-weight="700" fill="#1C1917">Gmail:</text>
    <text x="16" y="112" font-size="12.5" font-weight="700" fill="#1C1917">Search Emails</text>
    <text x="16" y="138" font-size="12" fill="#57534E">（讀取信件進來）</text>
  </g>
  <line x1="206" y1="134" x2="228" y2="134" stroke="#6D28D9" stroke-width="2" marker-end="url(#arr-v)"/>

  <!-- Stage 2 -->
  <g transform="translate(232,12)">
    <rect width="194" height="244" rx="12" fill="#FFFFFF" stroke="#DDD6FE" stroke-width="1.5"/>
    <path d="M12,0 H182 A12,12 0 0 1 194,12 V62 H0 V12 A12,12 0 0 1 12,0 Z" fill="#F3EEFE"/>
    <line x1="0" y1="62" x2="194" y2="62" stroke="#DDD6FE" stroke-width="1.2"/>
    <text x="97" y="29" text-anchor="middle" font-size="14" font-weight="700" fill="#5B21B6">2. 處理流程</text>
    <text x="97" y="49" text-anchor="middle" font-size="11.5" font-weight="600" fill="#6D28D9">Process</text>
    <text x="16" y="92" font-size="12.5" font-weight="700" fill="#1C1917">Gemini（分析與摘要）</text>
    <text x="88" y="122" font-size="15" font-weight="700" fill="#6D28D9">↓</text>
    <text x="16" y="150" font-size="12.5" font-weight="700" fill="#1C1917">JSON: Parse JSON</text>
    <text x="16" y="174" font-size="12" fill="#57534E">（把文字拆成可用欄位）</text>
  </g>
  <line x1="428" y1="134" x2="450" y2="134" stroke="#6D28D9" stroke-width="2" marker-end="url(#arr-v)"/>

  <!-- Stage 3 -->
  <g transform="translate(454,12)">
    <rect width="194" height="244" rx="12" fill="#FFFFFF" stroke="#99F6E4" stroke-width="1.5"/>
    <path d="M12,0 H182 A12,12 0 0 1 194,12 V62 H0 V12 A12,12 0 0 1 12,0 Z" fill="#ECFDF5"/>
    <line x1="0" y1="62" x2="194" y2="62" stroke="#A7F3D0" stroke-width="1.2"/>
    <text x="97" y="29" text-anchor="middle" font-size="14" font-weight="700" fill="#0F766E">3. 控制邏輯</text>
    <text x="97" y="49" text-anchor="middle" font-size="11.5" font-weight="600" fill="#0D9488">Control</text>
    <text x="16" y="96" font-size="12.5" font-weight="700" fill="#1C1917">Router（分岔路口）</text>
    <text x="16" y="124" font-size="12.5" font-weight="700" fill="#1C1917">+ Filter（過濾條件）</text>
    <text x="16" y="156" font-size="12" fill="#57534E">決定每封信要走哪幾條路</text>
  </g>
  <line x1="650" y1="134" x2="672" y2="134" stroke="#6D28D9" stroke-width="2" marker-end="url(#arr-v)"/>

  <!-- Stage 4 -->
  <g transform="translate(676,12)">
    <rect width="194" height="244" rx="12" fill="#FFFFFF" stroke="#E5E1D8" stroke-width="1.5"/>
    <path d="M12,0 H182 A12,12 0 0 1 194,12 V62 H0 V12 A12,12 0 0 1 12,0 Z" fill="#FFFBEB"/>
    <line x1="0" y1="62" x2="194" y2="62" stroke="#FDE68A" stroke-width="1.2"/>
    <text x="97" y="29" text-anchor="middle" font-size="14" font-weight="700" fill="#B45309">4. 後續動作</text>
    <text x="97" y="49" text-anchor="middle" font-size="11.5" font-weight="600" fill="#D97706">Action</text>
    <text x="14" y="88" font-size="12" font-weight="700" fill="#15803D">路線 1：Google Sheets</text>
    <text x="22" y="106" font-size="11.5" fill="#57534E">（一律寫入總表）</text>
    <text x="14" y="138" font-size="12" font-weight="700" fill="#DC2626">路線 2：Gmail 寄信</text>
    <text x="22" y="156" font-size="11.5" fill="#57534E">（緊急才寄）</text>
    <text x="14" y="188" font-size="12" font-weight="700" fill="#1D4ED8">路線 3：Google Docs</text>
    <text x="22" y="206" font-size="11.5" fill="#57534E">（需歸檔才建）</text>
  </g>
</svg>''',
        )

    # 2. Unit 1: Bundle 1 Output Tree
    if "Bundle 1" in plain_body and "fullTextBody" in plain_body:
        rows = [
            ("Message ID (id)", '"19ce8a4b2f..."', "信件唯一代碼（拼出原信連結）"),
            ("From (name) / fromName", '"你的名字"', "寄件人顯示名稱"),
            ("From (email) / fromEmail", '"yourname@gmail.com"', "寄件人 Email"),
            ("Subject (subject)", '"【測試-緊急】下週三跨部門簡報..."', "信件主旨"),
            ("Snippet (snippet)", '"您好，因客戶臨時調整行程..."', "簡短預覽片段"),
            ("Full text body", '"您好，\\n因客戶臨時調整行程..."', "完整純文字內文（fullTextBody）"),
        ]
        row_svg = []
        for idx, (k, val, desc) in enumerate(rows):
            y = 92 + idx * 36
            row_svg.append(
                f'''  <line x1="70" y1="{y + 12}" x2="94" y2="{y + 12}" stroke="#C4B5FD" stroke-width="1.8"/>
  <rect x="96" y="{y}" width="188" height="24" rx="6" fill="#F3EEFE" stroke="#DDD6FE" stroke-width="1"/>
  <text x="190" y="{y + 16}" text-anchor="middle" font-family="JetBrains Mono, Menlo, monospace" font-size="10.5" font-weight="700" fill="#5B21B6">{html.escape(k)}</text>
  <text x="294" y="{y + 16}" font-family="JetBrains Mono, Menlo, monospace" font-size="11" fill="#44403C">{html.escape(val)}</text>
  <rect x="598" y="{y}" width="268" height="24" rx="6" fill="#ECFDF5" stroke="#A7F3D0" stroke-width="1"/>
  <text x="610" y="{y + 16}" font-size="11.5" font-weight="600" fill="#065F46">{html.escape(desc)}</text>'''
            )
        return (
            "資料結構示意｜Gmail Output Bundle 1（畫面顯示名稱 / 底層鍵名）",
            f'''<svg viewBox="0 0 880 318" width="100%" role="img" aria-label="Gmail Output Bundle 1 欄位結構圖" xmlns="http://www.w3.org/2000/svg">
  <rect x="12" y="14" width="90" height="28" rx="8" fill="#1E1B2E"/>
  <text x="57" y="33" text-anchor="middle" font-family="JetBrains Mono, Menlo, monospace" font-size="12.5" font-weight="700" fill="#FFFFFF">Output</text>
  <path d="M36,42 V64 H54" fill="none" stroke="#6D28D9" stroke-width="2"/>
  <rect x="56" y="50" width="106" height="28" rx="8" fill="#6D28D9"/>
  <text x="109" y="69" text-anchor="middle" font-family="JetBrains Mono, Menlo, monospace" font-size="12.5" font-weight="700" fill="#FFFFFF">Bundle 1</text>
  <line x1="70" y1="78" x2="70" y2="284" stroke="#C4B5FD" stroke-width="1.8"/>
  <text x="600" y="69" font-size="11.5" font-weight="700" fill="#0F766E">欄位用途說明</text>
{"".join(row_svg)}
</svg>''',
        )

    # 3. Unit 3: 7-Module Router Architecture
    if "#4 Router" in plain_body and "#7 Google Docs" in plain_body:
        return (
            "架構圖｜A 版 7 顆球三路分流流程",
            '''<svg viewBox="0 0 880 250" width="100%" role="img" aria-label="A 版 7 顆球三路分流流程架構圖" xmlns="http://www.w3.org/2000/svg">
  <defs>
    <marker id="arr-u3" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6.5" markerHeight="6.5" orient="auto">
      <path d="M0,1 L9,5 L0,9 z" fill="#6D28D9"/>
    </marker>
  </defs>
  <!-- Left main chain: #1 -> #2 -> #3 -> #4 -->
  <g transform="translate(10,88)">
    <rect width="104" height="74" rx="11" fill="#FFFFFF" stroke="#FCA5A5" stroke-width="1.6"/>
    <rect x="34" y="8" width="36" height="19" rx="9" fill="#DC2626"/>
    <text x="52" y="21" text-anchor="middle" font-family="JetBrains Mono, Menlo, monospace" font-size="10.5" font-weight="700" fill="#FFF">#1</text>
    <text x="52" y="45" text-anchor="middle" font-size="12.5" font-weight="700" fill="#1C1917">Gmail</text>
    <text x="52" y="63" text-anchor="middle" font-size="10.5" fill="#57534E">讀最新 1 封</text>
  </g>
  <line x1="116" y1="125" x2="132" y2="125" stroke="#6D28D9" stroke-width="2" marker-end="url(#arr-u3)"/>

  <g transform="translate(136,88)">
    <rect width="114" height="74" rx="11" fill="#FFFFFF" stroke="#93C5FD" stroke-width="1.6"/>
    <rect x="39" y="8" width="36" height="19" rx="9" fill="#2563EB"/>
    <text x="57" y="21" text-anchor="middle" font-family="JetBrains Mono, Menlo, monospace" font-size="10.5" font-weight="700" fill="#FFF">#2</text>
    <text x="57" y="45" text-anchor="middle" font-size="12.5" font-weight="700" fill="#1C1917">Gemini AI</text>
    <text x="57" y="63" text-anchor="middle" font-size="10.5" fill="#57534E">AI 判斷輸出 JSON</text>
  </g>
  <line x1="252" y1="125" x2="268" y2="125" stroke="#6D28D9" stroke-width="2" marker-end="url(#arr-u3)"/>

  <g transform="translate(272,88)">
    <rect width="112" height="74" rx="11" fill="#FFFFFF" stroke="#FCD34D" stroke-width="1.6"/>
    <rect x="38" y="8" width="36" height="19" rx="9" fill="#D97706"/>
    <text x="56" y="21" text-anchor="middle" font-family="JetBrains Mono, Menlo, monospace" font-size="10.5" font-weight="700" fill="#FFF">#3</text>
    <text x="56" y="45" text-anchor="middle" font-size="12.5" font-weight="700" fill="#1C1917">Parse JSON</text>
    <text x="56" y="63" text-anchor="middle" font-size="10.5" fill="#57534E">拆成 8 個欄位</text>
  </g>
  <line x1="386" y1="125" x2="402" y2="125" stroke="#6D28D9" stroke-width="2" marker-end="url(#arr-u3)"/>

  <g transform="translate(406,88)">
    <rect width="94" height="74" rx="11" fill="#F3EEFE" stroke="#6D28D9" stroke-width="1.8"/>
    <rect x="29" y="8" width="36" height="19" rx="9" fill="#6D28D9"/>
    <text x="47" y="21" text-anchor="middle" font-family="JetBrains Mono, Menlo, monospace" font-size="10.5" font-weight="700" fill="#FFF">#4</text>
    <text x="47" y="45" text-anchor="middle" font-size="12.5" font-weight="700" fill="#5B21B6">Router</text>
    <text x="47" y="63" text-anchor="middle" font-size="10.5" fill="#5B21B6">分岔路口</text>
  </g>

  <!-- Branches -->
  <path d="M500,125 H522 V42 H674" fill="none" stroke="#6D28D9" stroke-width="1.8" marker-end="url(#arr-u3)"/>
  <line x1="500" y1="125" x2="674" y2="125" stroke="#6D28D9" stroke-width="1.8" marker-end="url(#arr-u3)"/>
  <path d="M500,125 H522 V208 H674" fill="none" stroke="#6D28D9" stroke-width="1.8" marker-end="url(#arr-u3)"/>

  <!-- Filter Pills -->
  <rect x="530" y="28" width="134" height="28" rx="8" fill="#ECFDF5" stroke="#86EFAC" stroke-width="1.2"/>
  <text x="597" y="46" text-anchor="middle" font-size="11" font-weight="700" fill="#166534">無條件，一律執行</text>

  <rect x="530" y="111" width="134" height="28" rx="8" fill="#FFFBEB" stroke="#FCD34D" stroke-width="1.2"/>
  <text x="597" y="129" text-anchor="middle" font-family="JetBrains Mono, Menlo, monospace" font-size="10.5" font-weight="700" fill="#92400E">need_notify = true</text>

  <rect x="530" y="194" width="134" height="28" rx="8" fill="#F3EEFE" stroke="#C4B5FD" stroke-width="1.2"/>
  <text x="597" y="212" text-anchor="middle" font-family="JetBrains Mono, Menlo, monospace" font-size="10.5" font-weight="700" fill="#5B21B6">need_doc = true</text>

  <!-- Target Action Nodes -->
  <g transform="translate(680,12)">
    <rect width="190" height="60" rx="11" fill="#FFFFFF" stroke="#86EFAC" stroke-width="1.6"/>
    <rect x="12" y="19" width="32" height="22" rx="9" fill="#15803D"/>
    <text x="28" y="34" text-anchor="middle" font-family="JetBrains Mono, Menlo, monospace" font-size="10.5" font-weight="700" fill="#FFF">#5</text>
    <text x="52" y="27" font-size="12.5" font-weight="700" fill="#1C1917">Google Sheets</text>
    <text x="52" y="46" font-size="11" fill="#57534E">寫入總表</text>
  </g>

  <g transform="translate(680,95)">
    <rect width="190" height="60" rx="11" fill="#FFFFFF" stroke="#FCA5A5" stroke-width="1.6"/>
    <rect x="12" y="19" width="32" height="22" rx="9" fill="#DC2626"/>
    <text x="28" y="34" text-anchor="middle" font-family="JetBrains Mono, Menlo, monospace" font-size="10.5" font-weight="700" fill="#FFF">#6</text>
    <text x="52" y="27" font-size="12.5" font-weight="700" fill="#1C1917">Gmail</text>
    <text x="52" y="46" font-size="11" fill="#57534E">寄緊急通報</text>
  </g>

  <g transform="translate(680,178)">
    <rect width="190" height="60" rx="11" fill="#FFFFFF" stroke="#93C5FD" stroke-width="1.6"/>
    <rect x="12" y="19" width="32" height="22" rx="9" fill="#1D4ED8"/>
    <text x="28" y="34" text-anchor="middle" font-family="JetBrains Mono, Menlo, monospace" font-size="10.5" font-weight="700" fill="#FFF">#7</text>
    <text x="52" y="27" font-size="12.5" font-weight="700" fill="#1C1917">Google Docs</text>
    <text x="52" y="46" font-size="11" fill="#57534E">建立歸檔文件</text>
  </g>
</svg>''',
        )

    # 4. Unit 6: 4-Module Daily Digest Flow
    if "Text Aggregator" in plain_body and "HTML日報" in plain_body:
        return (
            "架構圖｜4 顆球每日信件彙報流程",
            '''<svg viewBox="0 0 880 124" width="100%" role="img" aria-label="4 顆球每日信件彙報流程圖" xmlns="http://www.w3.org/2000/svg">
  <defs>
    <marker id="arr-u6" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto">
      <path d="M0,1 L9,5 L0,9 z" fill="#6D28D9"/>
    </marker>
  </defs>
  <g transform="translate(10,16)">
    <rect width="190" height="92" rx="12" fill="#FFFFFF" stroke="#FCA5A5" stroke-width="1.6"/>
    <rect x="74" y="10" width="42" height="20" rx="10" fill="#DC2626"/>
    <text x="95" y="24" text-anchor="middle" font-family="JetBrains Mono, Menlo, monospace" font-size="11" font-weight="700" fill="#FFF">#1</text>
    <text x="95" y="52" text-anchor="middle" font-size="14" font-weight="700" fill="#1C1917">Gmail</text>
    <text x="95" y="75" text-anchor="middle" font-size="12" fill="#57534E">撈最新 5 封</text>
  </g>
  <line x1="202" y1="62" x2="228" y2="62" stroke="#6D28D9" stroke-width="2" marker-end="url(#arr-u6)"/>

  <g transform="translate(234,16)">
    <rect width="196" height="92" rx="12" fill="#FAF8FF" stroke="#C4B5FD" stroke-width="1.8"/>
    <rect x="77" y="10" width="42" height="20" rx="10" fill="#6D28D9"/>
    <text x="98" y="24" text-anchor="middle" font-family="JetBrains Mono, Menlo, monospace" font-size="11" font-weight="700" fill="#FFF">#2</text>
    <text x="98" y="52" text-anchor="middle" font-size="14" font-weight="700" fill="#5B21B6">Text Aggregator</text>
    <text x="98" y="75" text-anchor="middle" font-size="12" fill="#57534E">裝訂成 1 份清單</text>
  </g>
  <line x1="432" y1="62" x2="458" y2="62" stroke="#6D28D9" stroke-width="2" marker-end="url(#arr-u6)"/>

  <g transform="translate(464,16)">
    <rect width="190" height="92" rx="12" fill="#FFFFFF" stroke="#93C5FD" stroke-width="1.6"/>
    <rect x="74" y="10" width="42" height="20" rx="10" fill="#2563EB"/>
    <text x="95" y="24" text-anchor="middle" font-family="JetBrains Mono, Menlo, monospace" font-size="11" font-weight="700" fill="#FFF">#3</text>
    <text x="95" y="52" text-anchor="middle" font-size="14" font-weight="700" fill="#1C1917">Gemini AI</text>
    <text x="95" y="75" text-anchor="middle" font-size="12" fill="#57534E">產出 HTML 日報</text>
  </g>
  <line x1="656" y1="62" x2="682" y2="62" stroke="#6D28D9" stroke-width="2" marker-end="url(#arr-u6)"/>

  <g transform="translate(688,16)">
    <rect width="182" height="92" rx="12" fill="#FFFFFF" stroke="#86EFAC" stroke-width="1.6"/>
    <rect x="70" y="10" width="42" height="20" rx="10" fill="#0F766E"/>
    <text x="91" y="24" text-anchor="middle" font-family="JetBrains Mono, Menlo, monospace" font-size="11" font-weight="700" fill="#FFF">#4</text>
    <text x="91" y="52" text-anchor="middle" font-size="14" font-weight="700" fill="#1C1917">Gmail</text>
    <text x="91" y="75" text-anchor="middle" font-size="12" fill="#57534E">Raw HTML 寄給自己</text>
  </g>
</svg>''',
        )

    # 5. Unit 6: Handover Package Folder Tree
    if "部門AI自動化_交接包" in plain_body:
        items = [
            (1, "folder", "01_標準母版藍圖/", "可匯入 Make 的去敏母版資料夾"),
            (2, "json", "01_行政信件處理中樞_母版.blueprint.json", "單筆分流骨架"),
            (2, "json", "02_內部報修派工中樞.blueprint.json", "跨場景改裝成品"),
            (2, "json", "03_每日信件彙報_母版.blueprint.json", "多筆 HTML 彙報骨架"),
            (1, "doc", "02_1頁式職場交接規格書.md（或 Google Docs）", "見下方現成範本"),
            (1, "doc", "03_資料契約與總表連結", "試算表網址＋欄位表"),
            (1, "doc", "04_AI改裝與除錯提示詞總庫", "單元 4 規劃詞＋單元 5 動工詞＋除錯 3 寶詞"),
            (1, "doc", "05_維運與異常排錯3步驟", "看哪顆球紅 → 看上一球 Output → 貼給 AI 修"),
        ]
        rows = []
        for idx, (lvl, kind, name, note) in enumerate(items):
            y = 58 + idx * 33
            x = 58 if lvl == 1 else 96
            branch_x = 34 if lvl == 1 else 70
            icon_fill = "#6D28D9" if kind == "folder" else ("#0F766E" if kind == "json" else "#B45309")
            icon_lbl = "DIR" if kind == "folder" else ("JSON" if kind == "json" else "DOC")
            name_font = 'font-family="JetBrains Mono, Menlo, monospace" font-size="11.5"' if kind == "json" else 'font-size="12.5" font-weight="700"'
            rows.append(
                f'''  <line x1="{branch_x}" y1="{y + 12}" x2="{x - 4}" y2="{y + 12}" stroke="#C4B5FD" stroke-width="1.6"/>
  <rect x="{x}" y="{y + 2}" width="38" height="20" rx="5" fill="{icon_fill}"/>
  <text x="{x + 19}" y="{y + 16}" text-anchor="middle" font-family="JetBrains Mono, Menlo, monospace" font-size="9.5" font-weight="700" fill="#FFF">{icon_lbl}</text>
  <text x="{x + 46}" y="{y + 16}" {name_font} fill="#1C1917">{html.escape(name)}</text>
  <rect x="530" y="{y + 1}" width="336" height="22" rx="6" fill="#F7F6F2" stroke="#E5E1D8" stroke-width="1"/>
  <text x="542" y="{y + 16}" font-size="11.5" fill="#44403C">{html.escape(note)}</text>'''
            )
        return (
            "目錄結構示意｜職場交接包 5 件套",
            f'''<svg viewBox="0 0 880 334" width="100%" role="img" aria-label="部門 AI 自動化交接包 5 件套目錄結構圖" xmlns="http://www.w3.org/2000/svg">
  <rect x="14" y="14" width="236" height="30" rx="8" fill="#1E1B2E"/>
  <text x="132" y="34" text-anchor="middle" font-size="13" font-weight="700" fill="#FFFFFF">部門AI自動化_交接包/</text>
  <text x="532" y="34" font-size="11.5" font-weight="700" fill="#6D28D9">檔案用途與對照說明</text>
  <line x1="34" y1="44" x2="34" y2="302" stroke="#C4B5FD" stroke-width="1.6"/>
  <line x1="70" y1="80" x2="70" y2="170" stroke="#C4B5FD" stroke-width="1.6"/>
{"".join(rows)}
</svg>''',
        )

    return None


def enhance_html(raw_html: str, sec_id: str):
    """Add heading anchors, table wrappers, copyable code cards, callouts, and interactive checklists."""
    h2_list = []
    h2_counter = [0]

    def repl_h2(match):
        h2_counter[0] += 1
        inner = match.group(1)
        plain = html.unescape(re.sub(r"<[^>]+>", "", inner)).strip()
        hid = f"{sec_id}-h2-{h2_counter[0]}"
        h2_list.append((hid, plain))
        return f'<h2 id="{hid}">{inner}</h2>'

    out = re.sub(r"<h2>(.*?)</h2>", repl_h2, raw_html, flags=re.S)

    # Wrap tables for responsive horizontal scrolling
    out = re.sub(r"<table>(.*?)</table>", r'<div class="table-wrap"><table>\1</table></div>', out, flags=re.S)

    # Upgrade code blocks with header label + Copy button (preserving tabs and newlines verbatim)
    code_counter = [0]

    def repl_code(match):
        code_counter[0] += 1
        lang = (match.group(1) or "").strip().lower()
        body = match.group(2)
        plain_body = html.unescape(body)

        # Detect ASCII diagram vs copyable block
        is_diagram = any(ch in plain_body for ch in ("┌", "├", "└", "──▶", "📁"))
        if is_diagram:
            svg_res = render_diagram_svg(plain_body)
            if svg_res:
                label, svg_markup = svg_res
                return (
                    f'<figure class="svg-diagram-card">'
                    f'<figcaption class="svg-diagram-head"><span>{label}</span></figcaption>'
                    f'<div class="svg-diagram-body">{svg_markup}</div>'
                    f'</figure>'
                )
            label = "架構圖／目錄示意"
            copy_btn = ""
            extra_cls = " is-diagram"
        else:
            is_mapping_tpl = ("[點選" in plain_body) or ("[點藍標籤" in plain_body) or ("[點綠標籤" in plain_body)
            if is_mapping_tpl:
                label = "Mapping 組合範例（貼入後務必刪除 [點選...] 改點右側彩色標籤）"
                copy_btn = '<button class="copy-btn" type="button" aria-label="複製固定文字骨架"><span class="copy-icon" aria-hidden="true">⧉</span><span class="copy-label">複製文字骨架</span></button>'
                extra_cls = " is-mapping-tpl"
            else:
                if lang == "json":
                    label = "JSON 格式（可直接複製）"
                elif lang == "markdown":
                    label = "Markdown 交接範本（可直接複製）"
                elif "\t" in plain_body and "\n" not in plain_body.strip():
                    label = "試算表表頭（一鍵複製後點 A1 貼上）"
                else:
                    label = "提示詞／測試內容（可直接複製）"
                copy_btn = '<button class="copy-btn" type="button" aria-label="複製此區塊內容"><span class="copy-icon" aria-hidden="true">⧉</span><span class="copy-label">一鍵複製</span></button>'
                extra_cls = ""

        return (
            f'<div class="code-card{extra_cls}">'
            f'<div class="code-card-head"><span class="code-lang">{label}</span>{copy_btn}</div>'
            f'<pre><code class="language-{lang or "text"}">{body}</code></pre>'
            f'</div>'
        )

    out = re.sub(
        r'<pre><code(?: class="language-([^"]*)")?>(.*?)</code></pre>',
        repl_code,
        out,
        flags=re.S,
    )

    # Convert task list items "- [ ] ..." into interactive checkboxes
    task_counter = [0]

    def repl_task(match):
        task_counter[0] += 1
        content = match.group(1)
        tid = f"{sec_id}-task-{task_counter[0]}"
        return (
            f'<li class="task-item">'
            f'<label class="task-label">'
            f'<input type="checkbox" class="task-cb" data-task-id="{tid}">'
            f'<span class="task-text">{content}</span>'
            f'</label></li>'
        )

    out = re.sub(r"<li>\[ \]\s*(.*?)</li>", repl_task, out, flags=re.S)
    # Mark parent ul of task items
    out = re.sub(r"<ul>(\s*<li class=\"task-item\">)", r'<ul class="task-list">\1', out)

    # Style blockquotes as callouts (warn vs info)
    def repl_bq(match):
        inner = match.group(1)
        if "⚠️" in inner or "救命警告" in inner or "千萬不要" in inner:
            return f'<blockquote class="callout warn">{inner}</blockquote>'
        return f'<blockquote class="callout info">{inner}</blockquote>'

    out = re.sub(r"<blockquote>(.*?)</blockquote>", repl_bq, out, flags=re.S)

    # Ensure all external links open in a new tab so learners don't lose the handout page
    def repl_ext_link(match):
        tag = match.group(0)
        if "target=" in tag:
            return tag
        return tag[:-1] + ' target="_blank" rel="noopener">'

    out = re.sub(r'<a\s+[^>]*href="https?://[^"]+"[^>]*>', repl_ext_link, out)

    return out, h2_list, task_counter[0]


def render_blueprint_cards():
    cards = []
    for bp in BLUEPRINTS:
        href = f'./blueprints/{bp["file"]}'
        cards.append(
            f'''<div class="bp-card">
  <div class="bp-tag">{html.escape(bp["tag"])}</div>
  <div class="bp-title">{html.escape(bp["title"])}</div>
  <p class="bp-desc">{html.escape(bp["desc"])}</p>
  <a class="bp-btn js-bp-dl" href="{html.escape(href)}" download="{html.escape(bp["file"])}" data-bp-file="{html.escape(bp["file"])}">
    <span aria-hidden="true">⬇</span> <span class="bp-btn-label">下載 .blueprint.json</span>
  </a>
</div>'''
        )
    return (
        '<section class="bp-section" id="blueprint-downloads" aria-labelledby="bp-heading">'
        '<div class="bp-header">'
        '<h2 id="bp-heading">課堂 4 套範例藍圖直接下載（已去敏，匯入 Make 補綁連線即用）</h2>'
        '<p class="bp-sub">課堂對照成品或課後延伸複用時，直接點下方下載，在 Make 空白畫布點底部 <code>... → Import Blueprint</code> 匯入，補綁自己的連線與分頁即可執行。</p>'
        '</div>'
        f'<div class="bp-grid">{"".join(cards)}</div>'
        '</section>'
    )


def render_unit_rescue_bar(sec_id: str) -> str:
    cfg = UNIT_RESCUE_MAP.get(sec_id)
    if not cfg:
        return ""
    btns = []
    for idx in cfg["indices"]:
        bp = BLUEPRINTS[idx]
        href = f'./blueprints/{bp["file"]}'
        btns.append(
            f'<a class="rescue-btn js-bp-dl" href="{html.escape(href)}" download="{html.escape(bp["file"])}" data-bp-file="{html.escape(bp["file"])}">'
            f'<span aria-hidden="true">⬇</span> <span class="bp-btn-label">下載 {html.escape(bp["title"])}.blueprint.json</span></a>'
        )
    btns.append(
        '<button type="button" class="rescue-btn ghost js-open-bp-modal">查看全部 4 套藍圖與匯入步驟</button>'
    )
    return (
        f'<aside class="unit-rescue web-only" aria-label="{html.escape(cfg["badge"])}">'
        f'<div class="rescue-top"><span class="rescue-badge">{html.escape(cfg["badge"])}</span>'
        f'<strong>{html.escape(cfg["title"])}</strong></div>'
        f'<p class="rescue-hint">{cfg["hint"]}</p>'
        f'<div class="rescue-actions">{"".join(btns)}</div>'
        '</aside>'
    )


def render_blueprint_modal() -> str:
    cards = []
    for bp in BLUEPRINTS:
        href = f'./blueprints/{bp["file"]}'
        cards.append(
            f'''<div class="bp-modal-card">
  <div class="bp-tag">{html.escape(bp["tag"])}</div>
  <div class="bp-title">{html.escape(bp["title"])}</div>
  <p class="bp-desc">{html.escape(bp["desc"])}</p>
  <a class="bp-btn js-bp-dl" href="{html.escape(href)}" download="{html.escape(bp["file"])}" data-bp-file="{html.escape(bp["file"])}">
    <span aria-hidden="true">⬇</span> <span class="bp-btn-label">下載 .blueprint.json</span>
  </a>
</div>'''
        )
    return f'''<div class="bp-modal web-only" id="bpModal" role="dialog" aria-modal="true" aria-labelledby="bpModalTitle" hidden>
  <div class="bp-modal-backdrop" id="bpModalBackdrop"></div>
  <div class="bp-modal-dialog">
    <div class="bp-modal-head">
      <div>
        <div class="rescue-badge">MAKE BLUEPRINT RESCUE KIT</div>
        <h2 id="bpModalTitle">JSON 藍圖直接下載（跟不上也能一鍵匯入 Make）</h2>
      </div>
      <button type="button" class="bp-modal-close" id="bpModalClose" aria-label="關閉視窗">✕</button>
    </div>
    <div class="bp-modal-steps">
      <strong>3 步匯入 Make：</strong>
      <span>① 點下方下載 <code>.blueprint.json</code></span>
      <span>② Make 空白畫布底部點 <code>... → Import Blueprint</code></span>
      <span>③ 補綁連線、選取試算表並刪除寄信模組（01/02 為 <code>#6</code>、03 為 <code>#4</code>、04 為 <code>#9</code>）預設的 <code>your-email@gmail.com</code> 改填自己信箱</span>
    </div>
    <div class="bp-modal-grid">{"".join(cards)}</div>
    <div class="bp-modal-foot">
      <button type="button" class="bp-btn primary-all" id="downloadAllBps">⬇ 一次下載全部 4 份藍圖</button>
      <span class="bp-modal-note">所有檔案皆已實機匯入 Make 驗證存檔與跑通，且已清除個人憑證與私密資訊。</span>
    </div>
  </div>
</div>'''


def strip_instructor_sections(md_text: str) -> str:
    """Remove instructor-only checklists & pacing notes when building learner-facing output."""
    # Remove instructor bullet in top blockquote
    out = re.sub(r"\n> - \*\*講師\*\*：[^\n]*", "", md_text)
    # Remove Appendix 5 (instructor pre-class walkthrough) and Appendix 6.1 (instructor pacing parachute),
    # keeping only the learner-helpful Q&A section renamed cleanly as 附錄五.
    qa_marker = "### 2. 課堂最高頻 3 大 Q&A 速答話術"
    app5_marker = "---\n\n## 附錄五：講師課前實機走查核對清單"
    if app5_marker in out and qa_marker in out:
        before = out.split(app5_marker, 1)[0].rstrip()
        qa_body = out.split(qa_marker, 1)[1].lstrip()
        out = (
            f"{before}\n\n---\n\n"
            "## 附錄五：課堂常見 Q&A 速查\n\n"
            f"{qa_body}"
        )
    return out


def sync_blueprints():
    src_dir = ROOT / "blueprints"
    dst_dir = OUT_HTML.parent / "blueprints"
    dst_dir.mkdir(parents=True, exist_ok=True)
    for bp in BLUEPRINTS:
        src = src_dir / bp["file"]
        dst = dst_dir / bp["file"]
        if src.exists():
            shutil.copy2(src, dst)


def build():
    nav_items = []
    panels = []
    total_tasks = 0

    for idx, sec in enumerate(SECTIONS):
        md_text = sec["file"].read_text(encoding="utf-8")
        if sec.get("strip_instructor_notes"):
            md_text = strip_instructor_sections(md_text)
        rendered = md.render(md_text)
        enhanced, h2_list, n_tasks = enhance_html(rendered, sec["id"])
        total_tasks += n_tasks

        sub_links = "".join(
            f'<li><a href="#{hid}" class="sub-link" data-sec="{sec["id"]}">{html.escape(title)}</a></li>'
            for hid, title in h2_list
        )
        nav_items.append(
            f'''<li class="nav-group" data-sec="{sec["id"]}">
  <button type="button" class="nav-btn{" active" if idx == 0 else ""}" data-target="{sec["id"]}" aria-current="{"page" if idx == 0 else "false"}">
    <span class="nav-badge">{html.escape(sec["nav_badge"])}</span>
    <span class="nav-text">{html.escape(sec["nav_title"])}</span>
    <span class="nav-dur">{html.escape(sec["duration"])}</span>
  </button>
  {f'<ul class="sub-nav">{sub_links}</ul>' if sub_links else ''}
</li>'''
        )

        # Prev / Next buttons
        prev_btn = ""
        next_btn = ""
        if idx > 0:
            p = SECTIONS[idx - 1]
            prev_btn = f'<button type="button" class="pager-btn prev" data-target="{p["id"]}"><span aria-hidden="true">←</span> 上一單元：{html.escape(p["nav_badge"])} {html.escape(p["nav_title"])}</button>'
        if idx < len(SECTIONS) - 1:
            n = SECTIONS[idx + 1]
            next_btn = f'<button type="button" class="pager-btn next" data-target="{n["id"]}">下一單元：{html.escape(n["nav_badge"])} {html.escape(n["nav_title"])} <span aria-hidden="true">→</span></button>'

        bp_block = render_blueprint_cards() if sec.get("show_blueprints") else ""
        rescue_bar = render_unit_rescue_bar(sec["id"])
        panels.append(
            f'''<article class="unit-panel{" active" if idx == 0 else ""}" id="panel-{sec["id"]}" data-sec="{sec["id"]}">
  {bp_block}
  {rescue_bar}
  <div class="prose">{enhanced}</div>
  <nav class="unit-pager" aria-label="單元上下頁切換">
    <div class="pager-slot">{prev_btn}</div>
    <div class="pager-slot right">{next_btn}</div>
  </nav>
</article>'''
        )

    page = f'''<!DOCTYPE html>
<html lang="zh-Hant">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Make 6 小時實戰班：互動式學員講義（Make × Gemini × Google Workspace）</title>
  <meta name="description" content="6 小時零基礎 Make 工作流自動化實戰課程完整互動講義：含 6 大單元、課前檢核、資安紅綠燈、一鍵複製提示詞與 4 套去敏 Make 藍圖下載。">
  <meta property="og:title" content="Make 6 小時實戰班：互動式學員講義">
  <meta property="og:description" content="從零基礎到母版驅動 × LLM 改裝 JSON，一次帶走 3 條可跑流程、2 份標準母版與職場交接包。">
  <meta property="og:type" content="website">
  <style>
    :root {{
      --bg: #F7F6F2;
      --surface: #FFFFFF;
      --surface-soft: #FAF9F6;
      --ink: #1C1917;
      --ink-muted: #57534E;
      --border: #E6E3DB;
      --primary: #6D28D9;
      --primary-soft: #F3EEFE;
      --primary-dark: #5B21B6;
      --teal: #0F766E;
      --teal-soft: #ECFDF5;
      --warn: #B45309;
      --warn-soft: #FFFBEB;
      --code-bg: #1E1B2E;
      --code-head: #2B2740;
      --code-ink: #F4F3FA;
      --radius: 12px;
      --sidebar-w: 296px;
      --topbar-h: 60px;
      --font-sans: "Noto Sans TC", "PingFang TC", "Microsoft JhengHei", -apple-system, BlinkMacSystemFont, sans-serif;
      --font-mono: "JetBrains Mono", "SFMono-Regular", Menlo, Monaco, Consolas, monospace;
    }}

    * {{ box-sizing: border-box; }}
    html {{ scroll-behavior: smooth; }}
    body {{
      margin: 0;
      font-family: var(--font-sans);
      font-size: 16px;
      line-height: 1.8;
      color: var(--ink);
      background: var(--bg);
      -webkit-font-smoothing: antialiased;
    }}

    .skip-link {{
      position: absolute;
      left: -9999px;
      top: 8px;
      z-index: 2000;
      background: var(--primary);
      color: #fff;
      padding: 10px 16px;
      border-radius: 8px;
      text-decoration: none;
      font-weight: 600;
    }}
    .skip-link:focus {{ left: 12px; }}

    :focus-visible {{
      outline: 3px solid var(--primary);
      outline-offset: 2px;
    }}

    /* Top Bar */
    .topbar {{
      position: fixed;
      top: 0; left: 0; right: 0;
      height: var(--topbar-h);
      background: rgba(255, 255, 255, 0.94);
      backdrop-filter: blur(10px);
      border-bottom: 1px solid var(--border);
      display: flex;
      align-items: center;
      justify-content: space-between;
      padding: 0 20px;
      z-index: 1000;
      gap: 12px;
    }}
    .topbar-left {{
      display: flex;
      align-items: center;
      gap: 12px;
      min-width: 0;
    }}
    .menu-toggle {{
      display: none;
      border: 1px solid var(--border);
      background: var(--surface);
      color: var(--ink);
      border-radius: 8px;
      padding: 6px 10px;
      font-size: 18px;
      cursor: pointer;
    }}
    .brand {{
      display: flex;
      align-items: center;
      gap: 10px;
      font-weight: 700;
      font-size: 15px;
      color: var(--ink);
      white-space: nowrap;
      overflow: hidden;
      text-overflow: ellipsis;
    }}
    .brand-pill {{
      background: var(--primary);
      color: #fff;
      font-size: 12px;
      font-weight: 700;
      padding: 3px 9px;
      border-radius: 999px;
      letter-spacing: 0.03em;
    }}
    .topbar-right {{
      display: flex;
      align-items: center;
      gap: 10px;
      flex-shrink: 0;
    }}
    .progress-pill {{
      display: inline-flex;
      align-items: center;
      gap: 6px;
      font-size: 13px;
      font-weight: 600;
      color: var(--teal);
      background: var(--teal-soft);
      border: 1px solid #A7F3D0;
      padding: 5px 12px;
      border-radius: 999px;
    }}
    .top-action {{
      display: inline-flex;
      align-items: center;
      text-decoration: none;
      border: 1px solid var(--border);
      background: var(--surface);
      color: var(--ink);
      font-family: inherit;
      font-size: 13px;
      font-weight: 600;
      padding: 6px 12px;
      border-radius: 8px;
      cursor: pointer;
      transition: background .15s, border-color .15s;
    }}
    .top-action:hover {{
      background: var(--primary-soft);
      border-color: #C4B5FD;
      color: var(--primary-dark);
    }}

    /* Layout */
    .shell {{
      display: flex;
      padding-top: var(--topbar-h);
      min-height: 100vh;
    }}
    .sidebar {{
      position: fixed;
      top: var(--topbar-h);
      bottom: 0;
      left: 0;
      width: var(--sidebar-w);
      background: var(--surface);
      border-right: 1px solid var(--border);
      display: flex;
      flex-direction: column;
      overflow: hidden;
      padding: 14px 12px 14px;
      z-index: 900;
    }}
    .sidebar-label {{
      flex-shrink: 0;
      font-size: 12px;
      font-weight: 700;
      color: var(--ink-muted);
      letter-spacing: 0.06em;
      padding: 4px 10px 10px;
      text-transform: uppercase;
    }}
    .nav-list {{
      flex: 1;
      min-height: 0;
      overflow-y: auto;
      list-style: none;
      margin: 0;
      padding: 0 2px 6px 0;
      display: flex;
      flex-direction: column;
      gap: 4px;
    }}
    .nav-btn {{
      width: 100%;
      text-align: left;
      border: 1px solid transparent;
      background: transparent;
      border-radius: 10px;
      padding: 9px 10px;
      display: flex;
      align-items: center;
      gap: 8px;
      font-family: inherit;
      font-size: 14px;
      color: var(--ink);
      cursor: pointer;
      transition: background .15s, border-color .15s;
    }}
    .nav-btn:hover {{
      background: var(--surface-soft);
      border-color: var(--border);
    }}
    .nav-btn.active {{
      background: var(--primary-soft);
      border-color: #DDD6FE;
      color: var(--primary-dark);
      font-weight: 700;
    }}
    .nav-badge {{
      flex-shrink: 0;
      font-size: 11px;
      font-weight: 700;
      padding: 2px 7px;
      border-radius: 6px;
      background: #F1EFEA;
      color: var(--ink-muted);
    }}
    .nav-btn.active .nav-badge {{
      background: var(--primary);
      color: #fff;
    }}
    .nav-text {{
      flex: 1;
      min-width: 0;
      line-height: 1.35;
    }}
    .nav-dur {{
      flex-shrink: 0;
      font-size: 11px;
      color: var(--ink-muted);
    }}
    .sub-nav {{
      display: none;
      list-style: none;
      margin: 4px 0 8px 18px;
      padding: 0 0 0 12px;
      border-left: 2px solid #E9D5FF;
    }}
    .nav-group.open .sub-nav {{ display: block; }}
    .sub-link {{
      display: block;
      font-size: 12.5px;
      line-height: 1.45;
      color: var(--ink-muted);
      text-decoration: none;
      padding: 4px 6px;
      border-radius: 6px;
    }}
    .sub-link:hover {{
      color: var(--primary-dark);
      background: var(--surface-soft);
    }}

    /* Main Content */
    .main {{
      margin-left: var(--sidebar-w);
      flex: 1;
      min-width: 0;
      padding: 32px 28px 72px;
    }}
    .unit-panel {{
      display: none;
      max-width: 880px;
      margin: 0 auto;
      background: var(--surface);
      border: 1px solid var(--border);
      border-radius: 16px;
      padding: 36px 42px 44px;
      box-shadow: 0 4px 20px rgba(28, 25, 23, 0.04);
    }}
    .unit-panel.active {{ display: block; }}

    /* Blueprint Download Cards */
    .bp-section {{
      background: linear-gradient(135deg, #F5F3FF 0%, #F0FDFA 100%);
      border: 1px solid #DDD6FE;
      border-radius: 14px;
      padding: 22px 24px;
      margin-bottom: 30px;
    }}
    .bp-header h2 {{
      margin: 0 0 6px;
      font-size: 19px;
      color: var(--primary-dark);
      border: none;
      padding: 0;
    }}
    .bp-sub {{
      margin: 0 0 16px;
      font-size: 14px;
      color: var(--ink-muted);
    }}
    .bp-grid {{
      display: grid;
      grid-template-columns: repeat(2, minmax(0, 1fr));
      gap: 14px;
    }}
    .bp-card {{
      background: var(--surface);
      border: 1px solid var(--border);
      border-radius: 12px;
      padding: 16px;
      display: flex;
      flex-direction: column;
      gap: 8px;
    }}
    .bp-tag {{
      font-size: 11.5px;
      font-weight: 700;
      color: var(--primary);
      letter-spacing: 0.03em;
    }}
    .bp-title {{
      font-weight: 700;
      font-size: 15px;
      color: var(--ink);
    }}
    .bp-desc {{
      margin: 0;
      font-size: 13.5px;
      line-height: 1.6;
      color: var(--ink-muted);
      flex: 1;
    }}
    .bp-btn {{
      display: inline-flex;
      align-items: center;
      justify-content: center;
      gap: 6px;
      text-decoration: none;
      background: var(--primary);
      color: #fff;
      font-size: 13px;
      font-weight: 600;
      padding: 8px 12px;
      border-radius: 8px;
      transition: background .15s;
    }}
    .bp-btn:hover {{ background: var(--primary-dark); }}

    /* Editorial Prose & CJK Typography */
    .prose h1 {{
      font-size: 28px;
      line-height: 1.35;
      margin: 0 0 18px;
      color: var(--ink);
      text-wrap: balance;
      letter-spacing: -0.01em;
    }}
    .prose h2 {{
      font-size: 21px;
      line-height: 1.4;
      margin: 34px 0 14px;
      padding-bottom: 8px;
      border-bottom: 2px solid var(--primary-soft);
      color: var(--ink);
      text-wrap: balance;
      scroll-margin-top: 80px;
    }}
    .prose h3 {{
      font-size: 17.5px;
      line-height: 1.45;
      margin: 24px 0 10px;
      color: var(--primary-dark);
    }}
    .prose h4 {{
      font-size: 15.5px;
      line-height: 1.5;
      margin: 18px 0 8px;
      color: var(--ink);
    }}
    .prose p {{ margin: 0 0 14px; }}
    .prose ul, .prose ol {{
      margin: 0 0 16px;
      padding-left: 24px;
    }}
    .prose li {{ margin-bottom: 6px; }}
    .prose hr {{
      border: none;
      border-top: 1px solid var(--border);
      margin: 28px 0;
    }}
    .prose code {{
      font-family: var(--font-mono);
      font-size: 0.88em;
      background: #F3F1EC;
      color: #5B21B6;
      padding: 2px 6px;
      border-radius: 5px;
      word-break: break-word;
    }}
    .prose strong {{ color: #111827; }}

    /* Callouts */
    .callout {{
      margin: 18px 0;
      padding: 14px 18px;
      border-radius: 10px;
      border-left: 4px solid var(--primary);
      background: var(--primary-soft);
      font-size: 15px;
    }}
    .callout p:last-child {{ margin-bottom: 0; }}
    .callout.warn {{
      border-left-color: var(--warn);
      background: var(--warn-soft);
    }}

    /* Tables */
    .table-wrap {{
      width: 100%;
      overflow-x: auto;
      margin: 18px 0;
      border: 1px solid var(--border);
      border-radius: 10px;
    }}
    .prose table {{
      width: 100%;
      border-collapse: collapse;
      font-size: 14.5px;
      line-height: 1.65;
      min-width: 520px;
    }}
    .prose thead th {{
      background: #F4F2EC;
      color: var(--ink);
      font-weight: 700;
      padding: 11px 14px;
      border-bottom: 1px solid var(--border);
      white-space: nowrap;
    }}
    .prose tbody td {{
      padding: 11px 14px;
      border-bottom: 1px solid #EFECE4;
      vertical-align: top;
    }}
    .prose tbody tr:last-child td {{ border-bottom: none; }}
    .prose tbody tr:nth-child(even) {{ background: #FCFBFA; }}

    /* Code Cards with One-Click Copy */
    .code-card {{
      margin: 16px 0 20px;
      border-radius: 12px;
      overflow: hidden;
      border: 1px solid #35304D;
      background: var(--code-bg);
    }}
    .code-card.is-diagram {{
      border-color: var(--border);
      background: #FAF9F6;
    }}
    .code-card.is-mapping-tpl {{
      border-color: #D97706;
    }}
    .code-card.is-mapping-tpl .code-card-head {{
      background: #451A03;
      border-bottom-color: rgba(251, 191, 36, 0.25);
    }}
    .code-card.is-mapping-tpl .code-lang {{
      color: #FDE68A;
    }}
    .code-card-head {{
      display: flex;
      align-items: center;
      justify-content: space-between;
      padding: 8px 14px;
      background: var(--code-head);
      border-bottom: 1px solid rgba(255,255,255,0.08);
      gap: 10px;
    }}
    .code-card.is-diagram .code-card-head {{
      background: #F1EFEA;
      border-bottom-color: var(--border);
    }}
    .code-lang {{
      font-size: 12px;
      font-weight: 700;
      color: #DDD6FE;
      letter-spacing: 0.03em;
    }}
    .code-card.is-diagram .code-lang {{ color: var(--ink-muted); }}
    .copy-btn {{
      display: inline-flex;
      align-items: center;
      gap: 5px;
      border: 1px solid rgba(255,255,255,0.22);
      background: rgba(255,255,255,0.1);
      color: #fff;
      font-family: inherit;
      font-size: 12.5px;
      font-weight: 600;
      padding: 4px 11px;
      border-radius: 7px;
      cursor: pointer;
      transition: background .15s, transform .1s;
    }}
    .copy-btn:hover {{ background: rgba(255,255,255,0.2); }}
    .copy-btn.copied {{
      background: var(--teal);
      border-color: #34D399;
    }}
    .code-card pre {{
      margin: 0;
      padding: 15px 16px;
      overflow-x: auto;
      line-height: 1.65;
    }}
    .code-card pre code {{
      background: transparent;
      color: var(--code-ink);
      padding: 0;
      font-size: 13.5px;
      white-space: pre;
      word-break: normal;
    }}
    .code-card.is-diagram pre code {{
      color: var(--ink);
      font-size: 13px;
    }}

    /* Vector SVG Diagram Cards */
    .svg-diagram-card {{
      margin: 18px 0 22px;
      border-radius: 12px;
      overflow: hidden;
      border: 1px solid var(--border);
      background: #FAF9F6;
    }}
    .svg-diagram-head {{
      display: flex;
      align-items: center;
      justify-content: space-between;
      padding: 8px 14px;
      background: #F1EFEA;
      border-bottom: 1px solid var(--border);
      font-size: 12px;
      font-weight: 700;
      color: var(--ink-muted);
      letter-spacing: 0.03em;
    }}
    .svg-diagram-body {{
      padding: 14px 12px;
      background: #FAF9F6;
      overflow-x: auto;
    }}
    .svg-diagram-body svg {{
      display: block;
      width: 100%;
      height: auto;
      min-width: 620px;
      font-family: var(--font-sans);
    }}

    /* Interactive Checklists */
    .prose ul.task-list {{
      list-style: none;
      padding-left: 0;
    }}
    .task-item {{
      margin-bottom: 10px;
      background: var(--surface-soft);
      border: 1px solid var(--border);
      border-radius: 10px;
      padding: 10px 14px;
      transition: background .15s, border-color .15s;
    }}
    .task-item.done {{
      background: var(--teal-soft);
      border-color: #A7F3D0;
    }}
    .task-label {{
      display: flex;
      align-items: flex-start;
      gap: 10px;
      cursor: pointer;
    }}
    .task-cb {{
      margin-top: 4px;
      width: 18px;
      height: 18px;
      accent-color: var(--teal);
      flex-shrink: 0;
      cursor: pointer;
    }}
    .task-item.done .task-text {{
      color: #065F46;
    }}

    /* Pager */
    .unit-pager {{
      display: flex;
      justify-content: space-between;
      gap: 14px;
      margin-top: 40px;
      padding-top: 22px;
      border-top: 1px solid var(--border);
      flex-wrap: wrap;
    }}
    .pager-slot.right {{ margin-left: auto; }}
    .pager-btn {{
      border: 1px solid var(--border);
      background: var(--surface-soft);
      color: var(--ink);
      font-family: inherit;
      font-size: 14px;
      font-weight: 600;
      padding: 10px 16px;
      border-radius: 10px;
      cursor: pointer;
      transition: background .15s, border-color .15s;
    }}
    .pager-btn:hover {{
      background: var(--primary-soft);
      border-color: #C4B5FD;
      color: var(--primary-dark);
    }}
    .pager-btn.next {{
      background: var(--primary);
      border-color: var(--primary);
      color: #fff;
    }}
    .pager-btn.next:hover {{
      background: var(--primary-dark);
      color: #fff;
    }}

    /* Prominent JSON Blueprint download CTA, per-unit rescue bar & modal */
    .top-action.primary-bp {{
      background: var(--primary);
      border-color: var(--primary);
      color: #fff;
      font-weight: 700;
    }}
    .top-action.primary-bp:hover {{
      background: var(--primary-dark);
      border-color: var(--primary-dark);
      color: #fff;
    }}
    .sidebar-rescue {{
      flex-shrink: 0;
      margin-top: 10px;
      padding: 12px;
      border-radius: 11px;
      background: linear-gradient(135deg, #F5F0FF, #ECFDF5);
      border: 1px solid #DDD6FE;
    }}
    .sidebar-rescue-title {{
      font-size: 12.5px;
      font-weight: 700;
      color: var(--primary-dark);
      margin-bottom: 6px;
    }}
    .sidebar-rescue-desc {{
      font-size: 12px;
      line-height: 1.5;
      color: var(--ink-muted);
      margin: 0 0 10px;
    }}
    .sidebar-rescue-btn {{
      width: 100%;
      border: none;
      border-radius: 8px;
      background: var(--primary);
      color: #fff;
      font-family: inherit;
      font-size: 13px;
      font-weight: 700;
      padding: 8px 10px;
      cursor: pointer;
      transition: background .15s;
    }}
    .sidebar-rescue-btn:hover {{ background: var(--primary-dark); }}

    .unit-rescue {{
      margin: 0 0 24px;
      padding: 16px 18px;
      border-radius: 12px;
      background: linear-gradient(135deg, #F5F0FF 0%, #F0FDF9 100%);
      border: 1px solid #DDD6FE;
    }}
    .rescue-top {{
      display: flex;
      align-items: center;
      flex-wrap: wrap;
      gap: 8px;
      font-size: 15px;
      color: var(--ink);
      margin-bottom: 6px;
    }}
    .rescue-badge {{
      display: inline-block;
      font-size: 11px;
      font-weight: 700;
      letter-spacing: 0.04em;
      color: var(--primary-dark);
      background: #EDE9FE;
      border: 1px solid #DDD6FE;
      padding: 2px 8px;
      border-radius: 999px;
    }}
    .rescue-hint {{
      margin: 0 0 12px;
      font-size: 13.5px;
      line-height: 1.6;
      color: var(--ink-muted);
    }}
    .rescue-hint code {{
      font-family: var(--font-mono);
      font-size: 12.5px;
      background: rgba(109,40,217,0.08);
      color: var(--primary-dark);
      padding: 1px 5px;
      border-radius: 4px;
    }}
    .rescue-actions {{
      display: flex;
      flex-wrap: wrap;
      gap: 8px;
      align-items: center;
    }}
    .rescue-btn {{
      display: inline-flex;
      align-items: center;
      gap: 6px;
      text-decoration: none;
      border: 1px solid var(--primary);
      background: var(--primary);
      color: #fff;
      font-family: inherit;
      font-size: 13px;
      font-weight: 700;
      padding: 7px 13px;
      border-radius: 8px;
      cursor: pointer;
      transition: background .15s, border-color .15s;
    }}
    .rescue-btn:hover {{ background: var(--primary-dark); border-color: var(--primary-dark); color: #fff; }}
    .rescue-btn.ghost {{
      background: #fff;
      color: var(--primary-dark);
      border-color: #C4B5FD;
      font-weight: 600;
    }}
    .rescue-btn.ghost:hover {{ background: var(--primary-soft); color: var(--primary-dark); }}

    .bp-modal[hidden] {{ display: none !important; }}
    .bp-modal {{
      position: fixed;
      inset: 0;
      z-index: 1200;
      display: flex;
      align-items: center;
      justify-content: center;
      padding: 16px;
    }}
    .bp-modal-backdrop {{
      position: absolute;
      inset: 0;
      background: rgba(28, 25, 23, 0.56);
      backdrop-filter: blur(2px);
    }}
    .bp-modal-dialog {{
      position: relative;
      z-index: 1;
      width: 100%;
      max-width: 820px;
      max-height: 88vh;
      overflow-y: auto;
      background: var(--surface);
      border: 1px solid var(--border);
      border-radius: 16px;
      box-shadow: 0 24px 60px rgba(0,0,0,0.22);
      padding: 22px 24px;
    }}
    .bp-modal-head {{
      display: flex;
      align-items: flex-start;
      justify-content: space-between;
      gap: 12px;
      margin-bottom: 14px;
    }}
    .bp-modal-head h2 {{
      margin: 6px 0 0;
      font-size: 20px;
      color: var(--ink);
    }}
    .bp-modal-close {{
      border: 1px solid var(--border);
      background: var(--surface-soft);
      color: var(--ink-muted);
      width: 34px;
      height: 34px;
      border-radius: 8px;
      font-size: 16px;
      cursor: pointer;
      flex-shrink: 0;
    }}
    .bp-modal-close:hover {{ background: var(--primary-soft); color: var(--primary-dark); }}
    .bp-modal-steps {{
      display: flex;
      flex-wrap: wrap;
      gap: 8px 14px;
      padding: 11px 14px;
      border-radius: 10px;
      background: var(--surface-soft);
      border: 1px solid var(--border);
      font-size: 13px;
      color: var(--ink);
      margin-bottom: 16px;
      line-height: 1.5;
    }}
    .bp-modal-steps code {{
      font-family: var(--font-mono);
      font-size: 12px;
      background: var(--primary-soft);
      color: var(--primary-dark);
      padding: 1px 5px;
      border-radius: 4px;
    }}
    .bp-modal-grid {{
      display: grid;
      grid-template-columns: repeat(2, minmax(0, 1fr));
      gap: 12px;
    }}
    .bp-modal-card {{
      background: var(--surface-soft);
      border: 1px solid var(--border);
      border-radius: 12px;
      padding: 14px 15px;
      display: flex;
      flex-direction: column;
      gap: 6px;
    }}
    .bp-modal-foot {{
      margin-top: 16px;
      padding-top: 14px;
      border-top: 1px solid var(--border);
      display: flex;
      align-items: center;
      justify-content: space-between;
      flex-wrap: wrap;
      gap: 10px;
    }}
    .bp-btn.primary-all {{
      border: none;
      background: var(--teal);
      color: #fff;
      cursor: pointer;
      font-family: inherit;
    }}
    .bp-btn.primary-all:hover {{ background: #0D625B; }}
    .bp-modal-note {{
      font-size: 12.5px;
      color: var(--ink-muted);
    }}

    /* Backdrop for mobile sidebar */
    .backdrop {{
      display: none;
      position: fixed;
      inset: 0;
      background: rgba(28,25,23,0.4);
      z-index: 850;
    }}
    .backdrop.show {{ display: block; }}

    /* Responsive */
    @media (max-width: 1180px) {{
      .brand > span:not(.brand-pill) {{ display: none; }}
    }}
    @media (max-width: 960px) {{
      .menu-toggle {{ display: inline-flex; flex-shrink: 0; }}
      .sidebar {{
        transform: translateX(-100%);
        transition: transform .22s ease;
        box-shadow: 4px 0 24px rgba(0,0,0,0.12);
      }}
      .sidebar.open {{ transform: translateX(0); }}
      .main {{
        margin-left: 0;
        padding: 20px 14px 56px;
      }}
      .unit-panel {{
        padding: 24px 18px 30px;
        border-radius: 12px;
      }}
      .bp-grid, .bp-modal-grid {{ grid-template-columns: 1fr; }}
      .progress-pill {{ display: none; }}
    }}
    @media (max-width: 780px) {{
      .topbar {{ padding: 0 12px; gap: 8px; }}
      .brand {{ display: none; }}
      .topbar-right {{ gap: 6px; }}
      .top-action {{ padding: 6px 9px; font-size: 12.5px; }}
    }}
    @media (max-width: 600px) {{
      #printBtn, .top-action-sheet, .top-action-pdf {{ display: none; }}
      .top-action {{ padding: 6px 10px; font-size: 12.5px; white-space: nowrap; }}
    }}

    @media print {{
      .topbar, .sidebar, .backdrop, .unit-pager, .copy-btn, .web-only {{ display: none !important; }}
      .shell {{ padding-top: 0; display: block; }}
      .main {{ margin-left: 0; padding: 0; }}
      .unit-panel {{
        display: block !important;
        border: none;
        box-shadow: none;
        padding: 0 0 24px;
        page-break-after: always;
      }}
      .code-card {{ border: 1px solid #999; background: #f8f8f8 !important; }}
      .code-card pre code {{ color: #111 !important; white-space: pre-wrap; }}
    }}
  </style>
</head>
<body>
  <a href="#main" class="skip-link">跳至主要內容</a>

  <header class="topbar">
    <div class="topbar-left">
      <button type="button" class="menu-toggle" id="menuToggle" aria-label="開啟章節目錄" aria-expanded="false">☰</button>
      <div class="brand">
        <span class="brand-pill">Make 6H 實戰班</span>
        <span>AI 行政自動化工作流學員講義</span>
      </div>
    </div>
    <div class="topbar-right">
      <span class="progress-pill" id="progressPill">✓ 檢核進度 0 / {total_tasks}</span>
      <a class="top-action" href="./slides.html">課堂簡報</a>
      <a class="top-action top-action-sheet" href="https://docs.google.com/spreadsheets/d/1ioAiFLA2nDrIIHzJfMBHRlBfEG8fh-PlfFlQSD3Nf3Q/copy" target="_blank" rel="noopener">複製總表範本</a>
      <a class="top-action top-action-pdf" href="./Make-6hrs-學員講義.pdf" download="Make-6hrs-學員講義.pdf">下載 PDF</a>
      <button type="button" class="top-action primary-bp js-open-bp-modal" id="jumpBlueprints">⬇ 下載 JSON 藍圖</button>
      <button type="button" class="top-action" id="printBtn">🖨 列印</button>
    </div>
  </header>

  <div class="backdrop" id="backdrop"></div>

  <div class="shell">
    <aside class="sidebar" id="sidebar" aria-label="課程章節導覽">
      <div class="sidebar-label">課程章節（6 小時）</div>
      <ul class="nav-list" id="navList">
        {"".join(nav_items)}
      </ul>
      <div class="sidebar-rescue web-only">
        <div class="sidebar-rescue-title">跟不上實作進度？</div>
        <p class="sidebar-rescue-desc">直接下載去敏 <code>.blueprint.json</code>，在 Make 空白畫布點 <code>... → Import Blueprint</code> 就能跟上全班！</p>
        <button type="button" class="sidebar-rescue-btn js-open-bp-modal">⬇ 下載 4 套 JSON 藍圖</button>
      </div>
    </aside>

    <main id="main" class="main">
      {"".join(panels)}
    </main>
  </div>

  {render_blueprint_modal()}

  <script>
    (function() {{
      const STORAGE_KEY = "make6hrs_checklist_v1";
      const LAST_SEC_KEY = "make6hrs_last_sec_v1";
      const navBtns = document.querySelectorAll(".nav-btn");
      const navGroups = document.querySelectorAll(".nav-group");
      const panels = document.querySelectorAll(".unit-panel");
      const sidebar = document.getElementById("sidebar");
      const backdrop = document.getElementById("backdrop");
      const menuToggle = document.getElementById("menuToggle");
      const progressPill = document.getElementById("progressPill");

      function closeDrawer() {{
        sidebar.classList.remove("open");
        backdrop.classList.remove("show");
        menuToggle.setAttribute("aria-expanded", "false");
      }}

      function showSection(secId, anchorId) {{
        panels.forEach(p => p.classList.toggle("active", p.dataset.sec === secId));
        navBtns.forEach(b => {{
          const active = b.dataset.target === secId;
          b.classList.toggle("active", active);
          b.setAttribute("aria-current", active ? "page" : "false");
        }});
        navGroups.forEach(g => g.classList.toggle("open", g.dataset.sec === secId));
        try {{ localStorage.setItem(LAST_SEC_KEY, secId); }} catch (e) {{}}
        closeDrawer();
        if (anchorId) {{
          const el = document.getElementById(anchorId);
          if (el) {{ el.scrollIntoView({{ behavior: "smooth", block: "start" }}); return; }}
        }}
        window.scrollTo({{ top: 0, behavior: "smooth" }});
      }}

      navBtns.forEach(btn => {{
        btn.addEventListener("click", () => showSection(btn.dataset.target));
      }});

      document.querySelectorAll(".sub-link").forEach(a => {{
        a.addEventListener("click", (e) => {{
          e.preventDefault();
          const secId = a.dataset.sec;
          const anchor = a.getAttribute("href").slice(1);
          showSection(secId, anchor);
        }});
      }});

      document.querySelectorAll(".pager-btn").forEach(btn => {{
        btn.addEventListener("click", () => showSection(btn.dataset.target));
      }});

      // Blueprint download modal & reliable Blob force-download
      const bpModal = document.getElementById("bpModal");
      const bpModalClose = document.getElementById("bpModalClose");
      const bpModalBackdrop = document.getElementById("bpModalBackdrop");
      const downloadAllBps = document.getElementById("downloadAllBps");
      const ALL_BP_FILES = [
        "01_行政信件處理中樞_母版.blueprint.json",
        "02_內部報修派工中樞.blueprint.json",
        "03_每日信件彙報_母版.blueprint.json",
        "04_行政信件處理中樞_批次進階版.blueprint.json"
      ];

      function openBpModal() {{
        if (!bpModal) return;
        closeDrawer();
        bpModal.hidden = false;
        document.body.style.overflow = "hidden";
      }}
      function closeBpModal() {{
        if (!bpModal) return;
        bpModal.hidden = true;
        document.body.style.overflow = "";
      }}

      document.querySelectorAll(".js-open-bp-modal").forEach(btn => {{
        btn.addEventListener("click", openBpModal);
      }});
      if (bpModalClose) bpModalClose.addEventListener("click", closeBpModal);
      if (bpModalBackdrop) bpModalBackdrop.addEventListener("click", closeBpModal);
      document.addEventListener("keydown", (e) => {{
        if (e.key === "Escape" && bpModal && !bpModal.hidden) closeBpModal();
      }});

      async function forceDownloadBlueprint(fileName, linkEl) {{
        const url = "./blueprints/" + encodeURIComponent(fileName);
        if (location.protocol === "file:") {{
          return false; // Let native <a download> handle local file:// cleanly
        }}
        const res = await fetch(url);
        if (!res.ok) throw new Error("HTTP " + res.status);
        const blob = await res.blob();
        const blobUrl = URL.createObjectURL(new Blob([blob], {{ type: "application/json;charset=utf-8" }}));
        const a = document.createElement("a");
        a.href = blobUrl;
        a.download = fileName;
        document.body.appendChild(a);
        a.click();
        a.remove();
        setTimeout(() => URL.revokeObjectURL(blobUrl), 4000);
        if (linkEl) {{
          const lbl = linkEl.querySelector(".bp-btn-label");
          if (lbl) {{
            const orig = lbl.textContent;
            lbl.textContent = "✓ 已下載，可至 Make 匯入";
            setTimeout(() => {{ lbl.textContent = orig; }}, 2200);
          }}
        }}
        return true;
      }}

      document.querySelectorAll(".js-bp-dl").forEach(a => {{
        a.addEventListener("click", async (e) => {{
          const fname = a.dataset.bpFile;
          if (!fname || location.protocol === "file:") return;
          e.preventDefault();
          try {{
            await forceDownloadBlueprint(fname, a);
          }} catch (err) {{
            window.location.href = a.getAttribute("href");
          }}
        }});
      }});

      if (downloadAllBps) {{
        downloadAllBps.addEventListener("click", async () => {{
          const orig = downloadAllBps.textContent;
          downloadAllBps.disabled = true;
          downloadAllBps.textContent = "正在依序下載 4 份藍圖...";
          for (const fname of ALL_BP_FILES) {{
            try {{
              if (location.protocol === "file:") {{
                const a = document.createElement("a");
                a.href = "./blueprints/" + fname;
                a.download = fname;
                document.body.appendChild(a);
                a.click();
                a.remove();
              }} else {{
                await forceDownloadBlueprint(fname, null);
              }}
            }} catch (e) {{}}
            await new Promise(r => setTimeout(r, 260));
          }}
          downloadAllBps.textContent = "✓ 4 份藍圖已全部觸發下載";
          setTimeout(() => {{
            downloadAllBps.disabled = false;
            downloadAllBps.textContent = orig;
          }}, 2400);
        }});
      }}

      document.getElementById("printBtn").addEventListener("click", () => window.print());

      menuToggle.addEventListener("click", () => {{
        const open = sidebar.classList.toggle("open");
        backdrop.classList.toggle("show", open);
        menuToggle.setAttribute("aria-expanded", open ? "true" : "false");
      }});
      backdrop.addEventListener("click", closeDrawer);

      // Copy buttons with clipboard API + file:// fallback
      function copyText(text) {{
        if (navigator.clipboard && window.isSecureContext) {{
          return navigator.clipboard.writeText(text);
        }}
        return new Promise((resolve, reject) => {{
          const ta = document.createElement("textarea");
          ta.value = text;
          ta.style.position = "fixed";
          ta.style.opacity = "0";
          document.body.appendChild(ta);
          ta.focus();
          ta.select();
          try {{
            document.execCommand("copy") ? resolve() : reject();
          }} catch (err) {{
            reject(err);
          }} finally {{
            document.body.removeChild(ta);
          }}
        }});
      }}

      document.querySelectorAll(".copy-btn").forEach(btn => {{
        const lbl = btn.querySelector(".copy-label");
        const origLabel = lbl ? lbl.textContent : "一鍵複製";
        btn.addEventListener("click", () => {{
          const card = btn.closest(".code-card");
          const code = card ? card.querySelector("pre code") : null;
          if (!code) return;
          const raw = code.textContent.replace(/\\n$/, "");
          copyText(raw).then(() => {{
            btn.classList.add("copied");
            if (lbl) lbl.textContent = "✓ 已複製";
            setTimeout(() => {{
              btn.classList.remove("copied");
              if (lbl) lbl.textContent = origLabel;
            }}, 1800);
          }}).catch(() => {{
            if (lbl) lbl.textContent = "請手動 Ctrl+C";
          }});
        }});
      }});

      // Persistent interactive checklists
      const checkboxes = document.querySelectorAll(".task-cb");
      let saved = {{}};
      try {{ saved = JSON.parse(localStorage.getItem(STORAGE_KEY) || "{{}}"); }} catch (e) {{}}

      function updateProgress() {{
        let done = 0;
        checkboxes.forEach(cb => {{
          const li = cb.closest(".task-item");
          if (cb.checked) {{
            done++;
            if (li) li.classList.add("done");
          }} else if (li) {{
            li.classList.remove("done");
          }}
        }});
        progressPill.textContent = `✓ 檢核進度 ${{done}} / ${{checkboxes.length}}`;
      }}

      checkboxes.forEach(cb => {{
        if (saved[cb.dataset.taskId]) cb.checked = true;
        cb.addEventListener("change", () => {{
          saved[cb.dataset.taskId] = cb.checked;
          try {{ localStorage.setItem(STORAGE_KEY, JSON.stringify(saved)); }} catch (e) {{}}
          updateProgress();
        }});
      }});
      updateProgress();

      // Restore last active section (default unit-1)
      let initSec = "unit-1";
      try {{
        const stored = localStorage.getItem(LAST_SEC_KEY);
        if (stored && document.getElementById("panel-" + stored)) initSec = stored;
      }} catch (e) {{}}
      showSection(initSec);
    }})();
  </script>
</body>
</html>
'''

    OUT_HTML.parent.mkdir(parents=True, exist_ok=True)
    sync_blueprints()
    OUT_HTML.write_text(page, encoding="utf-8")
    print(f"Built {OUT_HTML} ({OUT_HTML.stat().st_size:,} bytes, {total_tasks} checklist items, synced {len(BLUEPRINTS)} blueprints)")


if __name__ == "__main__":
    build()
