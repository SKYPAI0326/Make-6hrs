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
        "desc": "7 顆球單筆三路分流黃金母版（Gmail → Gemini 8 欄 JSON → Parse JSON → Router → Sheets／Gmail／Docs），可作為單元 4～5 改裝與課後延伸起點。",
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
        "desc": "9 顆球高量批次進階版（Array Aggregator → Filter → Gemini 陣列 JSON → Parse JSON → Iterator → Router）。",
    },
]

md = MarkdownIt("gfm-like", {"html": True, "breaks": False, "linkify": False})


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
            label = "架構圖／目錄示意"
            copy_btn = ""
            extra_cls = " is-diagram"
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
  <a class="bp-btn" href="{html.escape(href)}" download="{html.escape(bp["file"])}">
    <span aria-hidden="true">⬇</span> 下載 .blueprint.json
  </a>
</div>'''
        )
    return (
        '<section class="bp-section" id="blueprint-downloads" aria-labelledby="bp-heading">'
        '<div class="bp-header">'
        '<h2 id="bp-heading">課堂 4 套黃金藍圖直接下載（已去敏，匯入 Make 補綁連線即用）</h2>'
        '<p class="bp-sub">課堂對照成品或課後延伸複用時，直接點下方下載，在 Make 空白畫布點底部 <code>... → Import Blueprint</code> 匯入，補綁自己的連線與分頁即可執行。</p>'
        '</div>'
        f'<div class="bp-grid">{"".join(cards)}</div>'
        '</section>'
    )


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
        panels.append(
            f'''<article class="unit-panel{" active" if idx == 0 else ""}" id="panel-{sec["id"]}" data-sec="{sec["id"]}">
  {bp_block}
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
  <meta property="og:description" content="從零基礎到母版驅動 × LLM 改裝 JSON，一次帶走 3 條可跑流程、2 份黃金母版與職場交接包。">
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
      overflow-y: auto;
      padding: 16px 12px 32px;
      z-index: 900;
    }}
    .sidebar-label {{
      font-size: 12px;
      font-weight: 700;
      color: var(--ink-muted);
      letter-spacing: 0.06em;
      padding: 4px 10px 10px;
      text-transform: uppercase;
    }}
    .nav-list {{
      list-style: none;
      margin: 0;
      padding: 0;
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
    @media (max-width: 960px) {{
      .menu-toggle {{ display: inline-flex; }}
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
      .bp-grid {{ grid-template-columns: 1fr; }}
      .progress-pill {{ display: none; }}
    }}

    @media print {{
      .topbar, .sidebar, .backdrop, .unit-pager, .copy-btn {{ display: none !important; }}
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
      <a class="top-action" href="./Make-6hrs-學員講義.pdf" download="Make-6hrs-學員講義.pdf">下載 PDF</a>
      <button type="button" class="top-action" id="jumpBlueprints">⬇ 4 套藍圖</button>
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
    </aside>

    <main id="main" class="main">
      {"".join(panels)}
    </main>
  </div>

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

      document.getElementById("jumpBlueprints").addEventListener("click", () => {{
        showSection("appendix", "blueprint-downloads");
      }});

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
        btn.addEventListener("click", () => {{
          const card = btn.closest(".code-card");
          const code = card ? card.querySelector("pre code") : null;
          if (!code) return;
          const raw = code.textContent.replace(/\\n$/, "");
          copyText(raw).then(() => {{
            btn.classList.add("copied");
            btn.querySelector(".copy-label").textContent = "✓ 已複製";
            setTimeout(() => {{
              btn.classList.remove("copied");
              btn.querySelector(".copy-label").textContent = "一鍵複製";
            }}, 1800);
          }}).catch(() => {{
            btn.querySelector(".copy-label").textContent = "請手動 Ctrl+C";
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
