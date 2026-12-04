#!/usr/bin/env python3
"""
Generate a complete, print-ready A4 PDF handout from web/index.html using Playwright-managed Chromium.
Faithfully preserves 100% of the content from web/index.html (overview, units 1-6, appendix,
all tables, code/prompt blocks, callouts, checklists, and blueprint summary cards) without summarizing.
Output: web/Make-6hrs-學員講義.pdf
"""

import html
import re
import tempfile
import unicodedata
from pathlib import Path
from bs4 import BeautifulSoup
from playwright.sync_api import sync_playwright
from pypdf import PdfReader, PdfWriter

ROOT = Path(__file__).resolve().parent.parent
SRC_HTML = ROOT / "web" / "index.html"
OUT_PDF = ROOT / "web" / "Make-6hrs-學員講義.pdf"


PRINT_CSS = """
@page {
  size: A4;
  margin: 18mm 14mm 18mm 14mm;
}
* { box-sizing: border-box; }
html, body {
  margin: 0;
  padding: 0;
  background: #FFFFFF;
  color: #3E352D;
  font-family: "Noto Sans TC", "PingFang TC", "Microsoft JhengHei", sans-serif;
  font-size: 9.8pt;
  line-height: 1.62;
  -webkit-print-color-adjust: exact;
  print-color-adjust: exact;
}

/* Cover Page */
.pdf-cover {
  width: 210mm;
  height: 297mm;
  padding: 26mm 22mm 22mm;
  background: #F5F3F2;
  display: flex;
  flex-direction: column;
  justify-content: space-between;
  position: relative;
  overflow: hidden;
}
.pdf-cover::before {
  content: "";
  position: absolute;
  top: 0; left: 0; right: 0;
  height: 7mm;
  background: #159CAE;
}
.cov-eyebrow {
  font-family: "JetBrains Mono", Menlo, monospace;
  font-size: 9.5pt;
  font-weight: 700;
  letter-spacing: 0.14em;
  color: #159CAE;
  margin-bottom: 10mm;
}
.cov-title {
  font-size: 30pt;
  font-weight: 900;
  line-height: 1.2;
  color: #3E352D;
  margin: 0 0 6mm;
}
.cov-title span { color: #159CAE; }
.cov-sub {
  font-size: 13pt;
  line-height: 1.65;
  color: #6E655E;
  margin: 0 0 12mm;
}
.cov-pills {
  display: flex;
  flex-wrap: wrap;
  gap: 6px;
  margin-bottom: 14mm;
}
.cov-pill {
  font-size: 9pt;
  font-weight: 700;
  padding: 4px 11px;
  border-radius: 999px;
  background: #FFFFFF;
  border: 1px solid #ACA39C;
  color: #3E352D;
}
.cov-pill.primary {
  background: #159CAE;
  border-color: #159CAE;
  color: #FFFFFF;
}
.cov-toc {
  background: #FFFFFF;
  border: 1px solid #DED8D5;
  border-radius: 10px;
  padding: 14px 18px;
}
.cov-toc-title {
  font-size: 10pt;
  font-weight: 800;
  color: #159CAE;
  margin: 0 0 8px;
  letter-spacing: 0.04em;
}
.cov-toc-list {
  list-style: none;
  margin: 0;
  padding: 0;
}
.cov-toc-list li {
  display: flex;
  justify-content: space-between;
  align-items: baseline;
  padding: 5px 0;
  border-bottom: 1px dashed #DED8D5;
  font-size: 9.6pt;
}
.cov-toc-list li:last-child { border-bottom: none; }
.cov-toc-badge {
  display: inline-block;
  min-width: 52px;
  font-weight: 700;
  color: #0C6C7A;
}
.cov-toc-dur {
  font-size: 8.6pt;
  color: #6E655E;
}
.cov-footer {
  border-top: 1px solid #ACA39C;
  padding-top: 8mm;
  display: flex;
  justify-content: space-between;
  font-size: 8.8pt;
  color: #6E655E;
}

/* Unit Panels */
.unit-panel {
  display: block !important;
  max-width: none !important;
  margin: 0 !important;
  padding: 0 !important;
  border: none !important;
  box-shadow: none !important;
  background: transparent !important;
  page-break-after: always;
  break-after: page;
}
.unit-panel:last-child {
  page-break-after: auto;
  break-after: auto;
}

/* Blueprint Download Summary Box */
.bp-section {
  background: #E8F8FA;
  border: 1px solid #9CE4ED;
  border-radius: 8px;
  padding: 12px 14px;
  margin-bottom: 16px;
  break-inside: avoid;
}
.bp-header h2 {
  margin: 0 0 4px !important;
  font-size: 12pt !important;
  color: #0C6C7A !important;
  border: none !important;
  padding: 0 !important;
}
.bp-sub {
  margin: 0 0 10px;
  font-size: 8.8pt;
  color: #6E655E;
}
.bp-grid {
  display: grid;
  grid-template-columns: repeat(2, 1fr);
  gap: 8px;
}
.bp-card {
  background: #FFFFFF;
  border: 1px solid #DED8D5;
  border-radius: 6px;
  padding: 8px 10px;
  break-inside: avoid;
}
.bp-tag { font-size: 7.8pt; font-weight: 700; color: #159CAE; }
.bp-title { font-size: 9.2pt; font-weight: 700; color: #3E352D; margin: 2px 0; }
.bp-desc { font-size: 8.2pt; line-height: 1.45; color: #6E655E; margin: 0 0 4px; }
.bp-file-note {
  font-family: "JetBrains Mono", Menlo, monospace;
  font-size: 7.0pt;
  color: #0C6C7A;
  background: #E8F8FA;
  padding: 2px 6px;
  border-radius: 4px;
  display: inline-block;
  word-break: break-word;
}

/* Prose Typography */
.prose h1 {
  font-size: 17pt;
  line-height: 1.3;
  margin: 0 0 10px;
  padding-bottom: 6px;
  border-bottom: 2px solid #159CAE;
  color: #3E352D;
  break-after: avoid;
}
.prose h2 {
  font-size: 12.8pt;
  line-height: 1.35;
  margin: 18px 0 8px;
  padding-bottom: 4px;
  border-bottom: 1.5px solid #9CE4ED;
  color: #3E352D;
  break-after: avoid;
}
.prose h3 {
  font-size: 10.8pt;
  line-height: 1.4;
  margin: 13px 0 6px;
  color: #0C6C7A;
  break-after: avoid;
}
.prose h4 {
  font-size: 10pt;
  line-height: 1.4;
  margin: 10px 0 4px;
  color: #3E352D;
  break-after: avoid;
}
.prose p { margin: 0 0 8px; }
.prose ul, .prose ol { margin: 0 0 10px; padding-left: 20px; }
.prose li { margin-bottom: 3px; }
.prose hr { border: none; border-top: 1px solid #DED8D5; margin: 14px 0; }
.prose code {
  font-family: "JetBrains Mono", Menlo, Consolas, monospace;
  font-size: 8.4pt;
  background: #EDE9E9;
  color: #0C6C7A;
  padding: 1px 4px;
  border-radius: 3px;
  word-break: break-word;
}
.prose strong { color: #3E352D; }

/* Callouts */
.callout {
  margin: 10px 0;
  padding: 9px 12px;
  border-radius: 6px;
  border-left: 3.5px solid #159CAE;
  background: #E8F8FA;
  font-size: 9.2pt;
  break-inside: avoid;
}
.callout.warn {
  border-left-color: #B45309;
  background: #FDF7EA;
}
.callout p:last-child { margin-bottom: 0; }

/* Tables - zero overflow */
.table-wrap {
  width: 100%;
  overflow: visible !important;
  margin: 10px 0 12px;
  border: 1px solid #ACA39C;
  border-radius: 6px;
}
.prose table {
  width: 100% !important;
  min-width: 0 !important;
  border-collapse: collapse;
  font-size: 8.6pt;
  line-height: 1.48;
  table-layout: auto;
}
.prose thead { display: table-header-group; }
.prose tr { break-inside: avoid; }
.prose thead th {
  background: #EDE9E9;
  color: #3E352D;
  font-weight: 700;
  padding: 6px 8px;
  border-bottom: 1px solid #ACA39C;
  text-align: left;
  white-space: normal !important;
  word-break: break-word;
}
.prose tbody td {
  padding: 6px 8px;
  border-bottom: 1px solid #EDE9E9;
  vertical-align: top;
  word-break: break-word;
  overflow-wrap: anywhere;
}
.prose th:first-child,
.prose td:first-child {
  min-width: 68px;
}
.prose tbody tr:last-child td { border-bottom: none; }
.prose tbody tr:nth-child(even) { background: #FAF8F8; }

/* Code Cards - crisp light print theme, wrap cleanly */
.code-card {
  margin: 10px 0 12px;
  border-radius: 6px;
  border: 1px solid #ACA39C;
  background: #FAF8F8;
  overflow: visible;
}
.code-card.short-card { break-inside: avoid; }
.code-card-head {
  padding: 4px 10px;
  background: #EDE9E9;
  border-bottom: 1px solid #ACA39C;
  font-size: 8pt;
  font-weight: 700;
  color: #5A4F45;
  break-after: avoid;
}
.code-card pre {
  margin: 0;
  padding: 8px 10px;
  overflow: visible !important;
  line-height: 1.5;
  white-space: pre-wrap;
  word-break: break-word;
}
.code-card pre code {
  background: transparent;
  color: #3E352D;
  padding: 0;
  font-size: 8.1pt;
  white-space: pre-wrap !important;
  word-break: break-word !important;
}
.code-card.is-diagram pre code {
  font-size: 7.4pt;
  line-height: 1.38;
}

/* Vector SVG Diagram Cards */
.svg-diagram-card {
  margin: 10px 0 12px;
  border-radius: 6px;
  border: 1px solid #ACA39C;
  background: #FAF8F8;
  overflow: hidden;
  break-inside: avoid;
}
.svg-diagram-head {
  padding: 4px 10px;
  background: #EDE9E9;
  border-bottom: 1px solid #ACA39C;
  font-size: 8pt;
  font-weight: 700;
  color: #5A4F45;
}
.svg-diagram-body {
  padding: 8px 8px;
  background: #FAF8F8;
}
.svg-diagram-body svg {
  display: block;
  width: 100%;
  height: auto;
  min-width: 0 !important;
  font-family: "Noto Sans TC", "PingFang TC", "Microsoft JhengHei", sans-serif;
}

/* Checklists */
.prose ul.task-list {
  list-style: none;
  padding-left: 0;
}
.task-item {
  margin-bottom: 5px;
  background: #FAF8F8;
  border: 1px solid #DED8D5;
  border-radius: 6px;
  padding: 6px 10px;
  break-inside: avoid;
}
.task-print-row {
  display: flex;
  align-items: flex-start;
  gap: 8px;
}
.task-box {
  display: inline-block;
  width: 11px;
  height: 11px;
  border: 1.4px solid #159CAE;
  border-radius: 2px;
  margin-top: 3px;
  flex-shrink: 0;
  background: #FFFFFF;
}
.task-text { flex: 1; }
"""


def build_print_html(toc_pages: dict | None = None):
    src = SRC_HTML.read_text(encoding="utf-8")
    soup = BeautifulSoup(src, "html.parser")

    # Collect TOC entries from nav buttons
    toc_items = []
    for btn in soup.select(".nav-btn"):
        sec_id = btn.get("data-target", "")
        badge = btn.select_one(".nav-badge")
        title = btn.select_one(".nav-text")
        dur = btn.select_one(".nav-dur")
        toc_items.append((
            sec_id,
            badge.get_text(strip=True) if badge else "",
            title.get_text(strip=True) if title else "",
            dur.get_text(strip=True) if dur else "",
        ))

    # Extract all unit panels verbatim, transforming only interactive UI chrome
    panels_html = []
    for panel in soup.select(".unit-panel"):
        # Remove copy buttons, unit pagers, and web-only rescue/modal UI
        for el in panel.select(".copy-btn, .unit-pager, .web-only"):
            el.decompose()

        # Update blueprint section wording for static print PDF (include online download URL)
        bp_sec = panel.select_one(".bp-section")
        if bp_sec:
            bp_h2 = bp_sec.select_one("#bp-heading")
            if bp_h2:
                bp_h2.string = "課堂 4 套範例藍圖清單（已去敏，匯入 Make 補綁連線即用）"
            bp_sub = bp_sec.select_one(".bp-sub")
            if bp_sub:
                bp_sub.clear()
                bp_sub.append("請至線上互動講義 ")
                a_site = soup.new_tag(
                    "a",
                    href="https://skypai0326.github.io/Make-6hrs/",
                    target="_blank",
                    rel="noopener",
                )
                a_site.string = "https://skypai0326.github.io/Make-6hrs/"
                bp_sub.append(a_site)
                bp_sub.append(" 點擊「⬇ 下載 JSON 藍圖」下載對應檔案，再於 Make 空白畫布點底部 ")
                c_imp = soup.new_tag("code")
                c_imp.string = "... → Import Blueprint"
                bp_sub.append(c_imp)
                bp_sub.append(" 匯入並補綁連線。")

        # Replace download button inside bp-card with explicit filename badge
        for card in panel.select(".bp-card"):
            btn = card.select_one(".bp-btn")
            if btn:
                fname = btn.get("download") or btn.get("href", "")
                note = soup.new_tag("div", attrs={"class": "bp-file-note"})
                note.string = f"檔案：blueprints/{fname}"
                btn.replace_with(note)

        # Replace checkbox inputs with print boxes while preserving 100% of text
        for li in panel.select(".task-item"):
            text_span = li.select_one(".task-text")
            if text_span:
                row = soup.new_tag("div", attrs={"class": "task-print-row"})
                box = soup.new_tag("span", attrs={"class": "task-box"})
                row.append(box)
                row.append(text_span.extract())
                li.clear()
                li.append(row)

        # Mark short code cards (< 14 lines) with break-inside: avoid; leave long ones breakable
        for cc in panel.select(".code-card"):
            code_el = cc.select_one("code")
            if code_el:
                lines = code_el.get_text().splitlines()
                if len(lines) <= 14:
                    existing = cc.get("class", [])
                    cc["class"] = existing + ["short-card"]

        panels_html.append(str(panel))

    toc_li_html = "".join(
        f'<li><span><span class="cov-toc-badge">{html.escape(b)}</span>{html.escape(t)}</span>'
        f'<span class="cov-toc-dur">{html.escape(d)}'
        f'{f"　·　<strong>p.{toc_pages[sid]}</strong>" if toc_pages and sid in toc_pages else ""}</span></li>'
        for sid, b, t, d in toc_items
    )

    cover_html = f"""
    <section class="pdf-cover">
      <div>
        <div class="cov-eyebrow">MAKE 6H HANDS-ON WORKSHOP · 完整學員列印講義</div>
        <h1 class="cov-title">Make 6 小時實戰班<br><span>AI 行政自動化工作流</span></h1>
        <p class="cov-sub">從零基礎手刻單筆三路中樞，進階到「母版驅動 × LLM 改裝 JSON」，<br>收錄全套 6 大單元、實戰提示詞、資安紅綠燈與 4 套去敏藍圖操作手冊。</p>
        <div class="cov-pills">
          <span class="cov-pill primary">Make.com</span>
          <span class="cov-pill">Gemini 3.5 Flash-Lite</span>
          <span class="cov-pill">Google AI Studio</span>
          <span class="cov-pill">Gmail V4 直接授權</span>
          <span class="cov-pill">Google Sheets &amp; Docs</span>
        </div>
        <div class="cov-toc">
          <div class="cov-toc-title">本講義完整目錄（全課 6 小時＋工具附錄）</div>
          <ul class="cov-toc-list">
            {toc_li_html}
          </ul>
        </div>
      </div>
      <div class="cov-footer">
        <span>版本：2026-12-02 定稿版（模型對齊 gemini-3.5-flash-lite）</span>
        <span>來源：Make-6hrs 完整學員互動講義（100% 原文忠實轉製）</span>
      </div>
    </section>
    """

    cover_doc = f"""<!DOCTYPE html>
<html lang="zh-Hant">
<head>
  <meta charset="UTF-8">
  <title>Make 6 小時實戰班：完整學員講義封面</title>
  <style>{PRINT_CSS}
  @page {{ size: A4; margin: 0; }}
  </style>
</head>
<body>
  {cover_html}
</body>
</html>
"""

    combined_doc = f"""<!DOCTYPE html>
<html lang="zh-Hant">
<head>
  <meta charset="UTF-8">
  <title>Make 6 小時實戰班：完整學員講義</title>
  <style>{PRINT_CSS}
  .pdf-cover {{
    width: 100%;
    height: 250mm;
    page-break-after: always;
    break-after: page;
  }}
  </style>
</head>
<body>
  {cover_html}
  {"".join(panels_html)}
</body>
</html>
"""
    return cover_doc, combined_doc


def detect_section_start_pages(pdf_path: Path) -> dict:
    """Scan generated PDF to find the exact 1-based physical page number for each section."""
    r = PdfReader(str(pdf_path))
    markers = {
        "unit-1": "單元 1：工作流架構解析",
        "unit-2": "單元 2：資料契約與欄位設計",
        "unit-3": "單元 3：實作範例流程",
        "unit-4": "單元 4：AI 協同設計",
        "unit-5": "單元 5：JSON 修改與除錯",
        "unit-6": "單元 6：流程變體與交接",
        "appendix": "附錄：課前準備與補充速查",
    }
    found = {}
    for pno, pg in enumerate(r.pages, start=1):
        if pno == 1:
            continue
        txt = re.sub(r"\s+", "", unicodedata.normalize("NFKC", pg.extract_text() or ""))
        for sid, marker in markers.items():
            norm_m = re.sub(r"\s+", "", unicodedata.normalize("NFKC", marker))
            if sid not in found and norm_m in txt:
                found[sid] = pno
    return found


def main():
    _, combined_doc = build_print_html()
    with tempfile.TemporaryDirectory() as td:
        tdir = Path(td)
        cov_html = tdir / "cover.html"
        all_html = tdir / "combined.html"
        cov_pdf = tdir / "cover.pdf"
        all_pdf = tdir / "combined.pdf"
        all_html.write_text(combined_doc, encoding="utf-8")

        header_tpl = """
        <div style="width:100%; font-size:7.5pt; color:#6E655E; padding:0 14mm; display:flex; justify-content:space-between; font-family:'Noto Sans TC','PingFang TC',sans-serif;">
          <span>Make 6 小時實戰班｜AI 行政自動化工作流學員講義</span>
          <span>Make × Gemini 3.5 Flash-Lite × Google Workspace</span>
        </div>
        """
        footer_tpl = """
        <div style="width:100%; font-size:7.5pt; color:#6E655E; padding:0 14mm; display:flex; justify-content:space-between; font-family:'Noto Sans TC','PingFang TC',sans-serif;">
          <span>免費版練習・商用上線綁 Paid Tier・機密個資不亂餵</span>
          <span>第 <span class="pageNumber"></span> 頁 / 共 <span class="totalPages"></span> 頁</span>
        </div>
        """

        with sync_playwright() as p:
            browser = p.chromium.launch()
            page = browser.new_page()

            # 1. Render combined PDF so page numbers match exact physical PDF pages (2..N)
            page.goto(all_html.as_uri(), wait_until="networkidle")
            page.emulate_media(media="print")
            page.pdf(
                path=str(all_pdf),
                format="A4",
                print_background=True,
                display_header_footer=True,
                header_template=header_tpl,
                footer_template=footer_tpl,
                margin={"top": "18mm", "bottom": "18mm", "left": "14mm", "right": "14mm"},
            )

            # 2. Detect exact starting physical page for each section & render clean Cover Page with TOC page numbers
            toc_pages = detect_section_start_pages(all_pdf)
            cover_doc, _ = build_print_html(toc_pages=toc_pages)
            cov_html.write_text(cover_doc, encoding="utf-8")

            page.goto(cov_html.as_uri(), wait_until="networkidle")
            page.emulate_media(media="print")
            page.pdf(
                path=str(cov_pdf),
                format="A4",
                print_background=True,
                display_header_footer=False,
                margin={"top": "0mm", "bottom": "0mm", "left": "0mm", "right": "0mm"},
            )
            browser.close()

        # Merge clean Cover (page 1) + numbered Body pages (pages 2..N)
        writer = PdfWriter()
        cov_reader = PdfReader(str(cov_pdf))
        all_reader = PdfReader(str(all_pdf))
        writer.add_page(cov_reader.pages[0])
        for pg in all_reader.pages[1:]:
            writer.add_page(pg)

        OUT_PDF.parent.mkdir(parents=True, exist_ok=True)
        with open(OUT_PDF, "wb") as fh:
            writer.write(fh)

    reader = PdfReader(str(OUT_PDF))
    print(f"Built {OUT_PDF} ({OUT_PDF.stat().st_size:,} bytes, {len(reader.pages)} pages, TOC={toc_pages})")


if __name__ == "__main__":
    main()
