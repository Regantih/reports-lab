#!/usr/bin/env python3
"""Build the Finance Modeling Course Library study site.

Reads the six courses' markdown modules, PDFs, workbooks and diagram PNGs,
plus build/learn_data.py, and writes:

  index.html                         cover (six courses as parts)
  chapters/c<N>-<module>.html        one page per teaching module
  chapters/c<N>-<module>-drills.html drill page with SRS banner
  chapters/c<N>-<module>-drills.tsv  Anki export
  chapters/c<N>-guide|workbook|glossary|sources.html
  chapters/glossary.html             reference hub
  chapters/me.html, chapters/notes.html
  lab/index.html                     placeholder (only if missing)
  downloads/                         course PDFs and workbooks
  img/c<N>/                          diagrams and charts
  visuals/                           copied from the visuals manifest, if present
  search-index.json, build/paragraph_ids.json

Re-runnable. Run from anywhere:  python3 build/build.py
Environment overrides:
  FML_COURSES  path to the courses folder   (default: <project>/courses)
  FML_VISUALS  path to the visuals folder   (default: <project>/studylab/visuals)
"""
import hashlib
import html as _html
import json
import math
import os
import re
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent          # finance-modeling-course-library/
REPO = ROOT.parent                                      # reports-lab/
PROJECT = REPO.parent.parent                            # project root (studylab/..)
COURSES_DIR = Path(os.environ.get("FML_COURSES", PROJECT / "courses"))
VISUALS_DIR = Path(os.environ.get("FML_VISUALS", PROJECT / "studylab" / "visuals"))
RESOURCES_JSON = Path(os.environ.get("FML_RESOURCES", PROJECT / "studylab" / "data" / "resources.json"))

sys.path.insert(0, str(Path(__file__).resolve().parent))
from learn_data import L as LEARN  # noqa: E402
import importlib as _il, glob as _gl, os as _os
for _f in sorted(_gl.glob(_os.path.join(_os.path.dirname(_os.path.abspath(__file__)), 'learn_add_c*.py'))):
    LEARN.update(_il.import_module(_os.path.basename(_f)[:-3]).L)

PREFIX = "fml"
TITLE = "Finance Modeling Course Library"
SUB = "six self-study courses"
DISCLAIMER = "Teaching material, not investment advice."
BANNED = ["essentially", "fundamentally", "ultimately", "moreover", "furthermore",
          "indeed", "notably", "interestingly", "importantly"]

COURSES = [
    dict(n=1, dir="01-distressed-investing", title="Restructuring & Distressed Investing",
         case="Hertz Corporation, Chapter 11 (2020-05-22 to 2021-06-30)",
         kicker="Claims, recoveries, the fulcrum and returns on a distressed purchase",
         pdf="Restructuring_Distressed_Investing_Hertz.pdf", xlsx=["HTZ_Distressed_Investing.xlsx"]),
    dict(n=2, dir="02-private-equity", title="Private Equity Masterclass",
         case="Syneos Health take-private by Elliott, Patient Square and Veritas (2023)",
         kicker="Fund economics, the sale process, the take-private contract and a full LBO",
         pdf="Private_Equity_Masterclass_Syneos.pdf", xlsx=["Syneos_LBO.xlsx"]),
    dict(n=3, dir="03-premium-core", title="Investment Banking Modeling: Premium Core",
         case="Colgate-Palmolive (NYSE: CL)",
         kicker="Three statements, WACC, DCF, comps, precedents, M&A, LBO check, football field",
         pdf="Premium_Core_IB_Modeling_Colgate.pdf", xlsx=["CL_Premium_Core.xlsx"]),
    dict(n=4, dir="04-buy-side-modeling", title="Buy-Side Financial Modeling",
         case="Airbnb, Inc. (NASDAQ: ABNB)",
         kicker="KPI-first models, guidance, scenarios, price targets and position sizing",
         pdf="Buy_Side_Financial_Modeling_Course_Airbnb.pdf", xlsx=["ABNB_BuySide_Model.xlsx"]),
    dict(n=5, dir="05-venture-capital", title="Venture Capital Masterclass",
         case="Kestrel Analytics, Inc. (fictional company; public NVCA and YC documents)",
         kicker="Fund model, term sheets, SAFEs, cap tables, waterfalls, valuation, metrics",
         pdf="VC_Masterclass_Course.pdf", xlsx=["VC_Masterclass.xlsx"]),
    dict(n=6, dir="06-project-finance", title="Project Finance Modeling",
         case="ERCOT Benchmark Solar, 200 MWac (benchmark project, not a real asset)",
         kicker="Construction, CFADS, tax credits, sculpted debt, reserves, covenants, returns",
         pdf="Project_Finance_Modeling_Course_Solar_ERCOT.pdf", xlsx=["PF_Solar_ERCOT.xlsx"]),
]
ROMAN = ["I", "II", "III", "IV", "V", "VI"]


# ----------------------------------------------------------------- helpers
def esc(s):
    return _html.escape(str(s), quote=True)


def strip_tags(s):
    s = re.sub(r"<[^>]+>", " ", s or "")
    return re.sub(r"\s+", " ", _html.unescape(s)).strip()


def inline_md(s):
    """Small inline-markdown renderer for quiz text (escape first)."""
    s = esc(s.strip())
    s = re.sub(r"`([^`]+)`", r"<code>\1</code>", s)
    s = re.sub(r"\*\*([^*]+)\*\*", r"<strong>\1</strong>", s)
    s = re.sub(r"(?<![\w*])\*([^*]+)\*(?!\w)", r"<em>\1</em>", s)
    return s


def plain(s):
    s = re.sub(r"\*\*([^*]+)\*\*", r"\1", s)
    s = re.sub(r"`([^`]+)`", r"\1", s)
    s = re.sub(r"(?<![\w*])\*([^*]+)\*(?!\w)", r"\1", s)
    return re.sub(r"\s+", " ", s).strip()


def drop_sunoco(md):
    out = []
    for line in md.split("\n"):
        if re.search(r"sunoco", line, re.I):
            # remove the sentence that names it; drop the line if nothing is left
            parts = re.split(r"(?<=[.!?])\s+", line)
            parts = [p for p in parts if not re.search(r"sunoco", p, re.I)]
            line = " ".join(parts)
            if not line.strip() or re.fullmatch(r"\s*[-*]\s*", line):
                continue
        out.append(line)
    return "\n".join(out)


def drop_branding(md):
    return "\n".join(l for l in md.split("\n") if not re.search(r"\bhark\b", l, re.I))


def pandoc(md):
    r = subprocess.run(["pandoc", "-f", "markdown-tex_math_dollars-implicit_figures+pipe_tables",
                        "-t", "html5", "--wrap=none"],
                       input=md.encode(), capture_output=True, check=True)
    return r.stdout.decode()


PARA_IDS = {}


def add_para_ids(html_s, page):
    seen = {}

    def rep(m):
        attrs, inner = m.group(1) or "", m.group(2)
        if "id=" in attrs:
            return m.group(0)
        norm = re.sub(r"\s+", " ", strip_tags(inner).lower()).strip()
        if not norm:
            return m.group(0)
        pid = "p-" + hashlib.sha1(norm.encode()).hexdigest()[:8]
        seen[pid] = seen.get(pid, 0) + 1
        if seen[pid] > 1:
            pid = f"{pid}-{seen[pid]}"
        PARA_IDS.setdefault(page, []).append(pid)
        return f'<p id="{pid}"{attrs}>{inner}</p>'
    return re.sub(r"<p(\s[^>]*)?>(.*?)</p>", rep, html_s, flags=re.S)


# ----------------------------------------------------------- course parsing
def prepare_md(md, course):
    """Mermaid blocks -> rendered PNG; image paths -> ../img/c<N>/<file>."""
    n = course["n"]
    cdir = COURSES_DIR / course["dir"]
    img_src = cdir / "build" / "img"
    out_img = ROOT / "img" / f"c{n}"
    out_img.mkdir(parents=True, exist_ok=True)

    def mer(m):
        code = m.group(1)
        # course 03 hashed the code after adding an %%{init}%% line; try both
        init = '%%{init: {"themeVariables": {"fontSize": "18px"}, "flowchart": {"wrappingWidth": 330, "nodeSpacing": 30, "rankSpacing": 35}}}%%\n'
        names = []
        for variant in (code, init + code):
            h = hashlib.md5(variant.encode()).hexdigest()[:10]
            names += [f"{h}.png", f"mm_{h}.png"]
        for name in names:
            p = img_src / name
            if p.exists():
                shutil.copy2(p, out_img / name)
                return f"\n![]({name})\n"
        STATS["mermaid_missing"] += 1
        return "```\n" + code + "```"
    md = re.sub(r"```mermaid\n(.*?)```", mer, md, flags=re.S)

    def img(m):
        alt, path = m.group(1), m.group(2)
        base = os.path.basename(path)
        src = img_src / base
        if src.exists():
            shutil.copy2(src, out_img / base)
            return f"![{alt}](../img/c{n}/{base})"
        STATS["img_missing"].append(path)
        return f"*[{alt or 'image'} not available]*"
    md = re.sub(r"!\[([^\]]*)\]\(([^)\s]+)\)", img, md)
    return md


def split_quiz(md):
    m = re.search(r"^## Quiz[^\n]*\n", md, re.M)
    if not m:
        return md, [], []
    body = md[:m.start()].rstrip().rstrip("-").rstrip()
    quiz = md[m.end():]
    parts = re.split(r"^###\s+Answers?[^\n]*\n", quiz, flags=re.M)
    qs = parse_numbered(parts[0])
    ans = parse_numbered(parts[1]) if len(parts) > 1 else []
    return body, qs, ans


def parse_numbered(text):
    items, cur = [], None
    for line in text.split("\n"):
        mm = re.match(r"^\s*(\d+)\.\s+(.*)$", line)
        if mm:
            if cur is not None:
                items.append(cur)
            cur = mm.group(2).strip()
        elif cur is not None and line.strip() and not line.startswith("#"):
            cur += " " + line.strip()
        elif line.startswith("#") and cur is not None:
            items.append(cur)
            cur = None
    if cur is not None:
        items.append(cur)
    return items


def learn_list(md):
    m = re.search(r"^## [^\n]*[Ww]hat you will learn[^\n]*\n(.*?)(?=^## )", md, re.M | re.S)
    if not m:
        return []
    return [plain(x) for x in parse_numbered(m.group(1))]


def kind_of(q):
    ql = q.lower()
    if re.match(r"(why|explain|how does|how do|what happens|what would|what does .* teach)", ql):
        return "explain"
    if re.search(r"\d", q) or re.match(r"(compute|calculate|what is the .*(value|price|rate|irr|moic)|how much|how many|price|size)", ql):
        return "apply"
    return "recall"


def title_of(md):
    first = md.strip().split("\n", 1)[0]
    t = re.sub(r"^#\s*", "", first)
    t = re.sub(r"^Module\s+\d+\s*[–-]\s*", "", t)
    return t.strip()


def course_modules(course):
    cdir = COURSES_DIR / course["dir"] / "modules"
    files = sorted(cdir.glob("*.md"))
    teach, ref = [], {}
    for f in files:
        stem = f.stem
        raw = drop_branding(drop_sunoco(f.read_text(encoding="utf-8")))
        num = stem.split("-", 1)[0]
        if "## Quiz" in raw and num != "00":
            teach.append((stem, raw))
        elif num == "00":
            ref["guide"] = (stem, raw)
        elif "workbook" in stem:
            ref["workbook"] = (stem, raw)
        elif "glossary" in stem and "sources" in stem:
            g, s = re.split(r"^## 12\.2", raw, maxsplit=1, flags=re.M)
            ref["glossary"] = (stem, g)
            ref["sources"] = (stem, "# Sources and Unverified Items\n\n## 12.2" + s)
        elif "glossary" in stem:
            ref["glossary"] = (stem, raw)
        elif "sources" in stem:
            ref["sources"] = (stem, raw)
    return teach, ref


# ----------------------------------------------------------- visuals
def load_visuals():
    out = ROOT / "visuals"
    if out.exists():
        shutil.rmtree(out)
    man = VISUALS_DIR / "manifest.json"
    if not man.exists():
        return []
    try:
        entries = json.loads(man.read_text(encoding="utf-8"))
    except Exception as e:  # noqa: BLE001
        print("WARN visuals manifest unreadable:", e)
        return []
    if isinstance(entries, dict):
        entries = entries.get("items") or entries.get("visuals") or []
    good = []
    for e in entries:
        f = e.get("file")
        if not f:
            continue
        src = VISUALS_DIR / f
        if not src.exists():
            STATS["visuals_missing"].append(f)
            continue
        dst = out / f
        dst.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(src, dst)
        good.append(e)
    return good


def course_matches(val, course):
    v = str(val or "").strip().lower()
    if not v:
        return False
    if v == course["dir"] or course["dir"].endswith(v) or v.endswith(course["dir"]):
        return True
    m = re.match(r"c?0*(\d+)", v)
    return bool(m) and int(m.group(1)) == course["n"] and (len(v) <= 3 or v.startswith(f"{course['n']:02d}") or v.startswith(f"c{course['n']}"))


def module_matches(val, stem):
    v = re.sub(r"\.md$", "", str(val or "").strip().lower())
    if not v:
        return False
    if v == stem or stem.startswith(v + "-") or v.endswith(stem):
        return True
    m = re.match(r"(?:m|module\s*)?0*(\d+)$", v)
    return bool(m) and int(m.group(1)) == int(stem.split("-")[0])


def render_visuals(slug, course, stem, visuals):
    items = [v for v in visuals if course_matches(v.get("course"), course) and module_matches(v.get("module"), stem)]
    if not items:
        return f'<section id="visuals" class="visuals" data-chapter="{esc(slug)}"></section>'
    figs = []
    for v in items:
        f = v["file"]
        title, cap, alt = v.get("title", ""), v.get("caption", ""), v.get("alt", v.get("title", ""))
        kind = (v.get("kind") or "").lower()
        src = "../visuals/" + f
        if kind == "animation" or f.lower().endswith((".html", ".htm")):
            media = f'<iframe src="{esc(src)}" title="{esc(title or alt)}" data-autoheight loading="lazy"></iframe>'
        else:
            media = f'<img src="{esc(src)}" alt="{esc(alt)}" loading="lazy">'
        capt = " · ".join(x for x in [f"<strong>{esc(title)}</strong>" if title else "", esc(cap)] if x)
        figs.append(f'<figure class="visuals__item" data-kind="{esc(kind)}">{media}' +
                    (f"<figcaption>{capt}</figcaption>" if capt else "") + "</figure>")
        STATS["visuals_used"] += 1
    return (f'<section id="visuals" class="visuals" data-chapter="{esc(slug)}">'
            f'<div class="visuals__eyebrow">See it move</div>{"".join(figs)}</section>')


# ----------------------------------------------------------- page chrome
ICON_BRAND = '<svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" aria-hidden="true"><circle cx="12" cy="12" r="9" /><circle cx="12" cy="12" r="3" fill="currentColor" /><path d="M12 3 L12 6 M12 18 L12 21 M3 12 L6 12 M18 12 L21 12" stroke-width="1" /></svg>'
ICON_SEARCH = '<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6"><circle cx="11" cy="11" r="7"/><path d="M16.5 16.5L21 21"/></svg>'


def head(title, desc, b, body_attrs="", extra_css=""):
    css2 = f'<link rel="stylesheet" href="{b}css/dashboard.css">' if extra_css == "dash" else ""
    return f"""<!doctype html>
<html lang="en" data-theme="light">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title>
<meta name="description" content="{esc(desc)}">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Fraunces:ital,opsz,wght@0,9..144,400;0,9..144,500;0,9..144,600;1,9..144,400;1,9..144,500&family=Inter:wght@400;500;600;700&family=JetBrains+Mono:wght@400;500&display=swap">
<link rel="stylesheet" href="{b}css/base.css">
<link rel="stylesheet" href="{b}css/style.css">{css2}
<link rel="icon" type="image/svg+xml" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24'%3E%3Ccircle cx='12' cy='12' r='9' fill='none' stroke='%231f4a6b' stroke-width='1.5'/%3E%3Ccircle cx='12' cy='12' r='3' fill='%23a04a1a'/%3E%3C/svg%3E">
</head>
<body{body_attrs}>
<script>window.__CHAPTERS_META__ = {META_JSON};</script>
<div class="progress-bar"><div class="progress-bar__fill" data-progress-fill></div></div>"""


def header(b, active=""):
    def a(name):
        return " nav-link--active" if active == name else ""
    return f"""<header class="site-header" data-header>
  <div class="site-header__inner">
    <a class="brand" href="{b}index.html">{ICON_BRAND}<span>{TITLE}<span class="brand__sub"> — {SUB}</span></span></a>
    <span class="nav-spacer"></span>
    <a class="nav-link" href="{b}../index.html">Reports Lab</a>
    <a class="nav-link{a('chapters')}" href="{b}index.html#chapters">Chapters</a>
    <a class="nav-link{a('lab')}" href="{b}lab/index.html">Lab</a>
    <a class="nav-link{a('ref')}" href="{b}chapters/glossary.html">Reference</a>
    <a class="nav-link{a('me')}" href="{b}chapters/me.html">My study</a>
    <button class="icon-btn" data-search-open aria-label="Search the library (⌘K)">{ICON_SEARCH}</button>
    <button class="icon-btn" data-theme-toggle aria-label="Toggle dark mode"></button>
  </div>
</header>"""


def footer(b, scripts):
    tags = "\n".join(f'<script src="{b}js/{s}" defer></script>' for s in scripts)
    return f"""<div class="search-modal" data-search aria-hidden="true" data-base="{b}">
  <div class="search__panel" role="dialog" aria-label="Search">
    <div class="search__head">{ICON_SEARCH}
      <input class="search__input" data-search-input type="search" placeholder="Search the library…" aria-label="Search">
      <button class="search__close" data-search-close type="button">Esc</button>
    </div>
    <div class="search__results" data-search-results>
      <div class="search__hint">Type to search all six courses, the glossaries and the sources. Try <em>fulcrum</em>, <em>cash sweep</em>, <em>WACC</em>, <em>take rate</em>, <em>SAFE</em> or <em>DSCR</em>.</div>
    </div>
  </div>
</div>
<div class="tutor-modal" data-tutor aria-hidden="true" data-api="https://text.pollinations.ai/openai">
  <div class="tutor__panel" role="dialog" aria-label="AI Tutor">
    <div class="tutor__head">
      <div><div class="tutor__head-title">Tutor</div><div class="tutor__head-sub">Ask about any course in the library</div></div>
      <button class="tutor__close" data-tutor-close type="button">Close</button>
    </div>
    <div class="tutor__log" data-tutor-log></div>
    <form class="tutor__form" data-tutor-form>
      <button class="tutor__mic" data-tutor-mic type="button" aria-label="Talk: ask by voice" title="Talk (ask by voice)"><svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8"><rect x="9" y="3" width="6" height="11" rx="3"/><path d="M5 11a7 7 0 0 0 14 0M12 18v3"/></svg></button>
      <input class="tutor__input" data-tutor-input type="text" placeholder="Type, or tap the mic to talk" autocomplete="off">
      <button class="tutor__send" type="submit">Ask</button>
    </form>
    <label class="tutor__speak"><input type="checkbox" data-tutor-speak> Read answers aloud</label>
  </div>
</div>
<button class="tutor-launcher" data-tutor-open type="button" aria-label="Open AI Tutor"><svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7"><path d="M21 11.5a8.4 8.4 0 0 1-12.1 7.5L3 20l1-4.6A8.4 8.4 0 1 1 21 11.5z"/></svg><span>Ask the tutor</span></button>
<footer class="site-footer">
  <div class="site-footer__inner">
    <div>
      <strong style="color:var(--color-text);font-family:var(--font-display);font-style:italic;font-weight:500;">{TITLE}</strong><br>
      Six case-based modeling courses built from public sources.
      <div class="disclaimer">{DISCLAIMER}</div>
    </div>
    <div style="font-family:var(--font-mono);font-size:var(--text-xs);letter-spacing:0.08em;text-transform:uppercase;">
      <a href="{b}index.html" style="color:var(--color-text-muted);text-decoration:none;">Return to cover →</a>
    </div>
  </div>
</footer>
{tags}
</body></html>
"""


TOOLBAR = """<div class="toolbar reveal">
      <div class="toolbar__audio" data-audio-wrap>
        <button class="toolbar__btn" data-audio-toggle type="button" aria-haspopup="dialog" aria-expanded="false"><svg width="16" height="16" viewBox="0 0 24 24" fill="currentColor"><path d="M7 5v14l12-7z"/></svg> <span>Listen</span></button>
        <div class="audio-popover" data-audio-popover hidden role="dialog" aria-label="Choose narration voice">
          <div class="audio-popover__head"><div class="audio-popover__title">Pick a voice</div><button class="audio-popover__close" data-audio-close type="button" aria-label="Close">×</button></div>
          <div class="audio-popover__group" data-audio-voices role="radiogroup" aria-label="Voice"></div>
          <div class="audio-popover__row"><label class="audio-popover__label" for="audio-rate">Speed</label><input class="audio-popover__rate" id="audio-rate" data-audio-rate type="range" min="0.7" max="1.3" step="0.05" value="1"><span class="audio-popover__rate-val" data-audio-rate-val>1.00×</span></div>
          <div class="audio-popover__actions"><button class="audio-popover__sample" data-audio-sample type="button">Hear a sample</button><button class="audio-popover__start" data-audio-start type="button">Start listening</button></div>
          <div class="audio-popover__hint" data-audio-hint></div>
        </div>
      </div>
      <button class="toolbar__btn" data-bookmark type="button" aria-pressed="false"><svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5"><path d="M6 3h12v18l-6-4-6 4z"/></svg> <span>Bookmark</span></button>
      <button class="toolbar__btn" data-tutor-open type="button"><svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6"><path d="M21 11.5a8.4 8.4 0 0 1-12.1 7.5L3 20l1-4.6A8.4 8.4 0 1 1 21 11.5z"/></svg> <span>Ask tutor</span></button>
      <button class="toolbar__btn toolbar__btn--accent" data-quiz-open type="button"><svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6"><path d="M9 9a3 3 0 1 1 4 2.8c-.6.3-1 .9-1 1.6V15"/><circle cx="12" cy="18.5" r=".8" fill="currentColor"/></svg> <span>Quiz me</span></button>
      <button class="toolbar__btn" onclick="window.print()" type="button"><svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5"><path d="M6 3h12v6H6zM6 14h12v7H6zM4 9h16v6H4z"/></svg> <span>Save PDF</span></button>
    </div>"""

LADDER_NAMES = ["Curious", "Practitioner", "Expert", "Research-grade"]


# ----------------------------------------------------------- learn blocks
def blk_memory_map(nodes):
    sp = '<span class="memory-map__arrow" aria-hidden="true">→</span>'.join(
        f'<span class="memory-map__node">{esc(x)}</span>' for x in nodes)
    return f'<aside class="learn memory-map reveal" data-memory-map>\n  <div class="memory-map__eyebrow">Memory map</div>\n  <div class="memory-map__spine">{sp}</div>\n</aside>'


def blk_predict(slug, p):
    q, hint, choices, key, ans = p
    labels = "abcd"
    ch = "".join(f'<label class="predict__choice"><input type="radio" name="predict-{slug}" value="{labels[i]}"><span>{esc(c)}</span></label>' for i, c in enumerate(choices))
    return f"""<section class="learn predict reveal" data-predict data-slug="{slug}" data-answer-key="{key}">
  <div class="learn__eyebrow">Predict before you read</div>
  <h2 class="learn__title">{esc(q)}</h2>
  <p class="learn__hint">{esc(hint)}</p>
  <form class="predict__choices" data-predict-form>{ch}</form>
  <div class="learn__actions"><button type="button" class="learn__btn learn__btn--primary" data-predict-reveal disabled>Reveal answer</button><span class="learn__status" data-predict-status></span></div>
  <div class="learn__answer" data-predict-answer hidden>
    <div class="learn__answer-body">{esc(ans)}</div>
    <div class="learn__rate"><span class="learn__rate-label">How close were you?</span><button type="button" class="learn__rate-btn" data-rate="within">Got it</button><button type="button" class="learn__rate-btn" data-rate="off">Off</button><button type="button" class="learn__rate-btn" data-rate="way">Way off</button></div>
  </div>
</section>"""


def blk_objectives(obj):
    li = "".join(f"<li>{esc(o)}</li>" for o in obj)
    return f'<aside class="learn objectives reveal" data-objectives>\n  <div class="objectives__eyebrow">After this chapter, you can:</div>\n  <ul class="objectives__list">{li}</ul>\n</aside>'


def blk_ladder(slug, checks):
    dots = "".join(f'<button type="button" class="ladder__dot" data-ladder-set="{i+1}" aria-label="Set self-rating to level {i+1}: {n}"><span class="ladder__dot-num">{i+1}</span><span class="ladder__dot-name">{n}</span></button>' for i, n in enumerate(LADDER_NAMES))
    rows = "".join(f'<label class="ladder__row" data-passed="false"><input type="checkbox" data-ladder-check="{i+1}"><span class="ladder__row-num">L{i+1} · {LADDER_NAMES[i]}</span><span class="ladder__row-text">{esc(c)}</span></label>' for i, c in enumerate(checks))
    return f"""<section class="learn ladder reveal" data-ladder data-slug="{slug}">
  <div class="ladder__bar">
    <div class="ladder__bar-head"><span class="ladder__bar-label">Maturity ladder · L0 until you rate yourself</span><button type="button" class="ladder__bar-toggle" data-ladder-toggle aria-expanded="false"><span>Show checks</span><span class="ladder__bar-caret">▾</span></button></div>
    <div class="ladder__dots">{dots}</div>
  </div>
  <div class="ladder__panel" data-ladder-panel hidden>
    <p class="ladder__panel-hint">Tick a check only when you can do it on demand. Self-rating is anchored in behavior, not feeling.</p>
    <div class="ladder__rows">{rows}</div>
  </div>
</section>"""


def blk_retrieval(slug, items):
    out = []
    for i, (q, a) in enumerate(items, 1):
        k = kind_of(plain(q))
        out.append(f"""<details class="retrieval__item" data-retrieval-item data-id="q{i}">
      <summary class="retrieval__summary"><span class="retrieval__num">Q{i}</span><span class="retrieval__kind">{k.capitalize()}</span><span class="retrieval__q">{inline_md(q)}</span></summary>
      <div class="retrieval__body">
        <button type="button" class="learn__btn learn__btn--ghost" data-retrieval-reveal>Reveal answer</button>
        <div class="learn__answer" data-retrieval-answer hidden>
          <div class="learn__answer-body">{inline_md(a)}</div>
          <div class="learn__rate"><span class="learn__rate-label">Self-rate</span><button type="button" class="learn__rate-btn" data-rate="got-it">I had it</button><button type="button" class="learn__rate-btn" data-rate="partial">Partial</button><button type="button" class="learn__rate-btn" data-rate="missed">Missed</button></div>
        </div>
      </div>
    </details>""")
    return f"""<section class="learn retrieval reveal" data-retrieval data-slug="{slug}">
  <div class="learn__eyebrow">Retrieve before you continue</div>
  <h2 class="learn__title">{len(items)} questions from the module quiz</h2>
  <div class="retrieval__list">{''.join(out)}</div>
  <div class="learn__footer-strip"><a class="learn__link" href="{slug}-drills.html">Drill cards →</a></div>
</section>"""


def blk_one(s):
    return f'<aside class="learn one-sentence reveal" data-one-sentence>\n  <div class="one-sentence__eyebrow">In one sentence</div>\n  <p class="one-sentence__body">{esc(s)}</p>\n</aside>'


def blk_limits(items):
    li = "".join(f"<li>{esc(x)}</li>" for x in items)
    return f'<aside class="learn limits reveal" data-limits>\n  <div class="limits__eyebrow">What this chapter does NOT tell you</div>\n  <ul class="limits__list">{li}</ul>\n</aside>'


def blk_heur(s):
    return f'<aside class="learn heuristic reveal" data-heuristic>\n  <div class="heuristic__eyebrow">Rule of thumb</div>\n  <p class="heuristic__body">{esc(s)}</p>\n</aside>'


# ----------------------------------------------------------- build
STATS = dict(mermaid_missing=0, img_missing=[], visuals_missing=[], visuals_used=0, warnings=[])
META = []
META_JSON = "[]"


def collect():
    chapters, refs = [], {}
    for c in COURSES:
        teach, ref = course_modules(c)
        refs[c["n"]] = ref
        for stem, raw in teach:
            num = stem.split("-")[0]
            key = f"{c['n']}-{num}"
            ld = LEARN.get(key)
            if not ld:
                STATS["warnings"].append(f"no learn data for {key}")
                ld = {}
            title = title_of(raw)
            slug = f"c{c['n']}-{stem}"
            case_m = re.search(r"^\*\*Case[^*]*:\*\*\s*(.+)$", raw, re.M)
            tab_m = re.search(r"^\*\*Workbook tab[^*]*:\*\*\s*(.+)$", raw, re.M)
            body_md, qs, ans = split_quiz(raw)
            if len(qs) != len(ans):
                STATS["warnings"].append(f"{slug}: {len(qs)} questions vs {len(ans)} answers")
            pairs = list(zip(qs, ans))
            obj = ld.get("obj") or learn_list(raw)[:3]
            chapters.append(dict(course=c, stem=stem, num=num, slug=slug, title=title, raw=raw,
                                 body_md=body_md, pairs=pairs, obj=obj, ld=ld,
                                 dek=plain(case_m.group(1)) if case_m else c["case"],
                                 tab=plain(tab_m.group(1)) if tab_m else ""))
    return chapters, refs


def ladder_checks(ch):
    ld = ch["ld"]
    nodes = ld.get("map", [])
    k = len(ch["pairs"])
    tab = f" (workbook: {ch['tab']})" if ch["tab"] else " in the course workbook"
    obj2 = ch["obj"][1] if len(ch["obj"]) > 1 else ch["obj"][0]
    return [
        f"Without notes, write the {len(nodes)} memory-map steps in order and say one sentence about each.",
        f"Answer {math.ceil(0.7 * k)} of the {k} retrieval questions correctly without notes.",
        f"With the chapter closed, do this on demand and match the course's numbers{tab}: {obj2[0].lower() + obj2[1:]}",
        "Apply the method to a different public company or deal. Source each input from a primary filing and state where the course case does not carry over.",
    ]


def check_voice(slug, texts):
    for t in texts:
        for w in BANNED:
            if re.search(rf"\b{w}\b", t, re.I):
                STATS["warnings"].append(f"{slug}: banned adverb '{w}'")
    for o in texts[:0]:
        pass


def render_chapter(ch, prev_ch, next_ch, visuals):
    slug, c, ld = ch["slug"], ch["course"], ch["ld"]
    body_md = ch["body_md"]
    body_md = re.sub(r"\A#\s[^\n]*\n", "", body_md.lstrip())          # drop H1 (shown in header)
    body_md = prepare_md(body_md, c)
    body_html = add_para_ids(pandoc(body_md), slug)
    h2s = re.findall(r'<h2 id="([^"]+)"[^>]*>(.*?)</h2>', body_html, re.S)
    toc = '<aside class="ch-toc"><div class="ch-toc__title">In this chapter</div><ul>' + \
        "".join(f'<li><a href="#{esc(i)}">{strip_tags(t)}</a></li>' for i, t in h2s) + "</ul></aside>"
    obj = ch["obj"]
    if any(re.search(r"\b(understand|appreciate)\b", o, re.I) for o in obj):
        STATS["warnings"].append(f"{slug}: objective uses a feeling verb")
    if len(obj) != 3:
        STATS["warnings"].append(f"{slug}: {len(obj)} objectives")
    check_voice(slug, [ld.get("one", ""), ld.get("heur", "")] + ld.get("limits", []) + obj)
    total = len(META)
    idx = next(i for i, m in enumerate(META) if m["slug"] == slug) + 1
    b = "../"
    nav = []
    if prev_ch:
        nav.append(f'<a class="ch-nav-link" data-dir="prev" href="{prev_ch["slug"]}.html"><span class="ch-nav-link__label">← Course {prev_ch["course"]["n"]} · Module {prev_ch["num"]}</span><span class="ch-nav-link__title">{esc(prev_ch["title"])}</span></a>')
    else:
        nav.append(f'<a class="ch-nav-link" data-dir="prev" href="../index.html"><span class="ch-nav-link__label">← Cover</span><span class="ch-nav-link__title">{TITLE}</span></a>')
    if next_ch:
        nav.append(f'<a class="ch-nav-link" data-dir="next" href="{next_ch["slug"]}.html"><span class="ch-nav-link__label">Course {next_ch["course"]["n"]} · Module {next_ch["num"]} →</span><span class="ch-nav-link__title">{esc(next_ch["title"])}</span></a>')
    else:
        nav.append('<a class="ch-nav-link" data-dir="next" href="glossary.html"><span class="ch-nav-link__label">Reference →</span><span class="ch-nav-link__title">Glossaries and sources</span></a>')

    parts = [head(f"Course {c['n']} · Module {ch['num']} · {ch['title']} — {TITLE}", ch["dek"], b,
                  f' data-chapter-slug="{slug}" data-chapter-title="{esc(ch["title"])}"'),
             header(b, "chapters"),
             f'<main class="page" data-learn-root="{slug}">']
    if ld.get("map"):
        parts.append(blk_memory_map(ld["map"]))
    if ld.get("predict"):
        parts.append(blk_predict(slug, ld["predict"]))
    parts.append(f"""  <header class="ch-header reveal">
    <div class="ch-header__crumb"><a href="../index.html">{TITLE}</a> &nbsp;·&nbsp; <a href="c{c['n']}-guide.html">Course {c['n']}: {esc(c['title'])}</a> &nbsp;·&nbsp; Chapter {idx} of {total}</div>
    <div class="ch-header__num">Course {c['n']} · Module {ch['num']}</div>
    <h1 class="ch-header__title">{esc(ch['title'])}</h1>
    <p class="ch-header__dek">{esc(ch['dek'])}</p>
    {blk_objectives(obj)}
    {blk_ladder(slug, ladder_checks(ch))}
    {TOOLBAR}
  </header>
  <div class="ch-layout">
    {toc}
    <article class="prose">
{body_html}
{render_visuals(slug, c, ch['stem'], visuals)}
{blk_heur(ld['heur']) if ld.get('heur') else ''}
{blk_limits(ld['limits']) if ld.get('limits') else ''}
{blk_one(ld['one']) if ld.get('one') else ''}
{blk_retrieval(slug, ch['pairs'])}
<section id="free-resources" data-chapter="{slug}" data-key="{c['dir']}/{ch['stem']}" data-base="../"></section>
<p class="lab-link"><a href="../lab/index.html">Open the interactive lab →</a> &nbsp;·&nbsp; <a href="../downloads/{c['pdf']}">Course PDF</a> &nbsp;·&nbsp; <a href="../downloads/{c['xlsx'][0]}">Workbook (.xlsx)</a></p>
    </article>
  </div>
  <footer class="ch-footer"><div class="ch-nav-links">{''.join(nav)}</div></footer>
</main>""")
    parts.append(footer(b, ["app.js", "srs.js", "notes.js", "extras.js"]))
    return "\n".join(parts), body_html


def tsv_clean(s):
    s = plain(re.sub(r"\s*\[S\d+\](,\s*\[S\d+\])*", "", s))
    return s.replace("\t", " ").replace("\n", " ")


def render_drills(ch):
    slug, c = ch["slug"], ch["course"]
    cards = [{"q": tsv_clean(q), "a": tsv_clean(a)} for q, a in ch["pairs"]]
    rows = "".join(f'<tr><td class="drill__front">{esc(x["q"])}</td><td class="drill__back">{esc(x["a"])}</td></tr>' for x in cards)
    js = json.dumps(cards, ensure_ascii=False).replace("</", "<\\/")
    b = "../"
    html_s = "\n".join([
        head(f"Drill cards · Course {c['n']} · Module {ch['num']} — {TITLE}", f"{len(cards)} recall cards for {ch['title']}.", b),
        header(b, "chapters"),
        f"""<main class="page">
  <script id="srs-drills-{slug}" type="application/json">{js}</script>
  <header class="ch-header reveal">
    <div class="ch-header__crumb"><a href="../index.html">{TITLE}</a> &nbsp;·&nbsp; Drill cards · Course {c['n']} · Module {ch['num']}</div>
    <div class="ch-header__num">Drills</div>
    <h1 class="ch-header__title">{esc(ch['title'])}</h1>
    <p class="ch-header__dek">{len(cards)} recall cards from the module quiz. Review them here or export to Anki.</p>
  </header>
  <div class="drills__wrap">
    <div class="srs-banner" data-srs-banner><span class="srs-banner__label"><span class="srs-banner__count" data-srs-count>{len(cards)}</span> cards due for review</span><button type="button" class="srs-banner__btn" data-srs-open="{slug}">Review now</button></div>
    <div class="drills__actions">
      <a class="learn__btn learn__btn--primary" href="{slug}-drills.tsv" download>Download Anki TSV</a>
      <a class="learn__btn learn__btn--ghost" href="{slug}.html">← Back to chapter</a>
    </div>
    <p class="drills__hint">In Anki: <em>File → Import</em>, choose this TSV, set field separator to <em>Tab</em>, deck = <em>Finance Modeling · C{c['n']} M{ch['num']}</em>, note type = <em>Basic</em>.</p>
    <table class="drills__table"><thead><tr><th>Front</th><th>Back</th></tr></thead><tbody>{rows}</tbody></table>
  </div>
  <footer class="ch-footer"><div class="ch-nav-links"><a class="ch-nav-link" data-dir="prev" href="{slug}.html"><span class="ch-nav-link__label">← Course {c['n']} · Module {ch['num']}</span><span class="ch-nav-link__title">{esc(ch['title'])}</span></a></div></footer>
</main>""",
        footer(b, ["app.js", "srs.js", "notes.js"])])
    tsv = "\n".join(f"{x['q']}\t{x['a']}" for x in cards) + "\n"
    return html_s, tsv, len(cards)


REF_LABEL = {"guide": "Course guide", "workbook": "Workbook guide", "glossary": "Glossary", "sources": "Sources and unverified items"}


def render_ref(c, kind, stem, raw):
    b = "../"
    md = re.sub(r"\A#\s[^\n]*\n", "", raw.lstrip())
    md = prepare_md(md, c)
    body = pandoc(md)
    # keep links to other modules from breaking: module .md references are plain text in source
    label = REF_LABEL[kind]
    title = f"{label} — Course {c['n']}: {c['title']}"
    return "\n".join([
        head(f"{title} — {TITLE}", c["case"], b),
        header(b, "ref"),
        f"""<main class="page">
  <header class="ch-header reveal">
    <div class="ch-header__crumb"><a href="../index.html">{TITLE}</a> &nbsp;·&nbsp; Course {c['n']}: {esc(c['title'])} &nbsp;·&nbsp; Reference</div>
    <div class="ch-header__num">Course {c['n']} · {label}</div>
    <h1 class="ch-header__title">{esc(label)}</h1>
    <p class="ch-header__dek">{esc(c['title'])} · Case: {esc(c['case'])}</p>
    <div class="course-dl"><a href="../downloads/{c['pdf']}">Course PDF</a>{''.join(f'<a href="../downloads/{x}">Workbook .xlsx</a>' for x in c['xlsx'])}<a class="ghost" href="c{c['n']}-guide.html">Guide</a><a class="ghost" href="c{c['n']}-workbook.html">Workbook guide</a><a class="ghost" href="c{c['n']}-glossary.html">Glossary</a><a class="ghost" href="c{c['n']}-sources.html">Sources</a></div>
  </header>
  <article class="prose">
{body}
  </article>
</main>""",
        footer(b, ["app.js"])]), strip_tags(body)


def render_ref_hub():
    b = "../"
    rows = []
    for c in COURSES:
        rows.append(f"""<section class="ref-cluster"><h2>Course {c['n']} · {esc(c['title'])}</h2>
<p class="course-meta">Case: {esc(c['case'])}</p>
<ul>
<li><a href="c{c['n']}-guide.html">Course guide</a></li>
<li><a href="c{c['n']}-glossary.html">Glossary</a></li>
<li><a href="c{c['n']}-sources.html">Sources and unverified items</a></li>
<li><a href="c{c['n']}-workbook.html">Workbook guide</a></li>
<li><a href="../downloads/{c['pdf']}">Course PDF</a> · {' · '.join(f'<a href="../downloads/{x}">{esc(x)}</a>' for x in c['xlsx'])}</li>
</ul></section>""")
    return "\n".join([
        head(f"Reference — {TITLE}", "Glossaries, sources and unverified items for all six courses.", b),
        header(b, "ref"),
        f"""<main class="page">
  <header class="ch-header reveal">
    <div class="ch-header__crumb"><a href="../index.html">{TITLE}</a> &nbsp;·&nbsp; Reference</div>
    <div class="ch-header__num">Reference</div>
    <h1 class="ch-header__title">Glossaries and sources</h1>
    <p class="ch-header__dek">Each course keeps its own glossary, its source list with URLs, and a list of items not confirmed from a fetched primary source. Your own study pages: <a href="me.html">My study</a> · <a href="notes.html">My margin notes</a>.</p>
  </header>
  <article class="prose">{''.join(rows)}</article>
</main>""",
        footer(b, ["app.js"])])


def render_me():
    b = "../"
    n = len(META)
    legend = "".join(f'<span class="dash-legend__swatch"><span class="dash-legend__chip" style="background:{bg}"></span> {lab}</span>' for bg, lab in [
        ("var(--color-surface)", "L0 · not started"),
        ("color-mix(in oklab, var(--color-accent-copper) 12%, var(--color-surface))", "L1 · curious"),
        ("color-mix(in oklab, var(--color-accent-copper) 28%, var(--color-surface))", "L2 · practitioner"),
        ("color-mix(in oklab, var(--color-accent-copper) 55%, var(--color-surface))", "L3 · expert"),
        ("var(--color-accent-copper)", "L4 · research-grade")])
    return "\n".join([
        head(f"My study — {TITLE}", f"Your study map across all {n} chapters.", b, ' data-page="me"', "dash"),
        header(b, "me"),
        f"""<main class="dash">
  <div class="dash__eyebrow">Your study map</div>
  <h1 class="dash__title">Where you are in the library</h1>
  <p class="dash__dek">One map of all {n} teaching chapters across the six courses, colored by your ladder level, with what is due, what is stuck and where to go next. Margin notes: <a href="notes.html">open the index</a>.</p>
  <section class="dash-nudge" data-dash-nudge aria-live="polite"><div class="dash-nudge__label">Next step</div><div class="dash-nudge__body">Loading…</div></section>
  <section class="dash-kpis" data-dash-kpis aria-label="Study statistics"></section>
  <section class="dash-section" aria-labelledby="dash-heat-title">
    <div class="dash-section__head"><h2 class="dash-section__title" id="dash-heat-title">Chapter heatmap</h2><span class="dash-section__hint">Color = ladder level · Click a cell to open</span></div>
    <div class="dash-heatmap" data-dash-heatmap role="list"></div>
    <div class="dash-legend" aria-hidden="true">{legend}</div>
  </section>
  <section class="dash-section" aria-labelledby="dash-drills-title"><div class="dash-section__head"><h2 class="dash-section__title" id="dash-drills-title">Drills due today</h2><span class="dash-section__hint">Spaced-repetition cards ready for review</span></div><div data-dash-drills></div></section>
  <section class="dash-section" aria-labelledby="dash-stuck-title"><div class="dash-section__head"><h2 class="dash-section__title" id="dash-stuck-title">Stuck on</h2><span class="dash-section__hint">Margin notes you flagged as unresolved</span></div><div data-dash-stuck></div></section>
</main>""",
        footer(b, ["app.js", "srs.js", "notes.js", "dashboard.js"])])


def render_notes():
    b = "../"
    return "\n".join([
        head(f"My margin notes — {TITLE}", "All your margin notes across the library.", b),
        header(b, "me"),
        f"""<main class="notes-page" id="notes-main">
  <header class="notes-header">
    <div class="notes-header__crumb"><a href="../index.html">{TITLE}</a> &nbsp;·&nbsp; My notes</div>
    <h1 class="notes-header__title">My Margin Notes</h1>
    <p class="notes-header__dek">All notes you left across the {len(META)} chapters. Click a note to jump to its paragraph.</p>
  </header>
  <div class="notes-toolbar">
    <div class="notes-filters">
      <button class="notes-filter notes-filter--active" data-filter="all" type="button">All</button>
      <button class="notes-filter" data-filter="question" type="button">❓ Question</button>
      <button class="notes-filter" data-filter="analogy" type="button">💡 Analogy</button>
      <button class="notes-filter" data-filter="stuck" type="button">😩 Stuck-on</button>
      <button class="notes-filter" data-filter="got-it" type="button">✅ Got-it</button>
    </div>
    <div style="display:flex;align-items:center;gap:var(--space-4);">
      <span class="notes-count" id="notes-count"></span>
      <button class="notes-export" id="notes-export-btn" type="button">Export markdown</button>
    </div>
  </div>
  <div id="notes-content"><div class="notes-empty" id="notes-loading"><div class="notes-empty__icon">📝</div><p class="notes-empty__title">Loading notes…</p></div></div>
</main>""",
        footer(b, ["app.js", "notes-page.js"])])


def pdf_pages(p):
    try:
        out = subprocess.run(["pdfinfo", str(p)], capture_output=True, text=True).stdout
        return int(re.search(r"Pages:\s+(\d+)", out).group(1))
    except Exception:  # noqa: BLE001
        return None


def render_index(chapters, pages):
    b = ""
    tones = ["copper", "primary", "plasma", "euv"]
    tracks, sections = [], []
    for i, c in enumerate(COURSES):
        chs = [x for x in chapters if x["course"]["n"] == c["n"]]
        tone = tones[i % 4]
        nodes = "".join(f'<a class="arc__node" href="chapters/{x["slug"]}.html" data-tone="{tone}" aria-label="Course {c["n"]} module {x["num"]}: {esc(x["title"])}"><span class="arc__node-dot"></span><span class="arc__node-num">{x["num"]}</span><span class="arc__node-tip"><span class="arc__node-tip-label">C{c["n"]} · M{x["num"]}</span><span class="arc__node-tip-title">{esc(x["title"])}</span></span></a>' for x in chs)
        tracks.append(f'<div class="arc__track"><div class="arc__track-meta"><span class="arc__track-label">Part {ROMAN[i]}</span><span class="arc__track-sub">{esc(c["title"])}</span></div><div class="arc__track-line"><div class="arc__track-rail"></div><div class="arc__track-nodes">{nodes}</div></div></div>')
        cards = "".join(f'''<a class="lens-card reveal" data-tone="{tone}" href="chapters/{x["slug"]}.html">
        <div class="lens-card__index"><span class="ch-num">{x["num"]}</span></div>
        <h3 class="lens-card__title">{esc(x["title"])}</h3>
        <p class="lens-card__desc">{esc(x["ld"].get("one", x["dek"]))}</p>
      </a>''' for x in chs)
        anchor = "chapters" if i == 0 else f"course-{c['n']}"
        margin = "" if i == 0 else ' style="margin-top:var(--space-16);"'
        pg = pages.get(c["n"])
        xl = "".join(f'<a href="downloads/{x}" download>Excel workbook ↓</a>' for x in c["xlsx"])
        sections.append(f'''<section class="section-head reveal" id="{anchor}"{margin}>
    <div class="section-head__num">§ Part {ROMAN[i]} · Course {c["n"]}</div>
    <h2 class="section-head__title">{esc(c["title"])}</h2>
    <p class="course-meta">Case: {esc(c["case"])} · {len(chs)} teaching modules · {pg if pg else "?"}-page PDF</p>
    <p>{esc(c["kicker"])}.</p>
    <div class="course-dl"><a href="downloads/{c["pdf"]}" download>Course PDF ↓</a>{xl}<a class="ghost" href="chapters/c{c["n"]}-guide.html">Course guide</a><a class="ghost" href="chapters/c{c["n"]}-workbook.html">Workbook guide</a><a class="ghost" href="chapters/c{c["n"]}-glossary.html">Glossary</a><a class="ghost" href="chapters/c{c["n"]}-sources.html">Sources &amp; unverified items</a></div>
  </section>
  <div class="lens-grid">{cards}</div>''')
    n = len(chapters)
    total_pages = sum(v for v in pages.values() if v)
    first = chapters[0]["slug"]
    return "\n".join([
        head(f"{TITLE}: six case-based modeling courses", f"{n} study chapters across six finance modeling courses: distressed investing, private equity, investment banking, buy-side, venture capital and project finance.", b),
        header(b, ""),
        f"""<main class="page">
  <section class="hero reveal">
    <div class="hero__text">
      <div class="hero__eyebrow">Study library · six courses · {n} chapters · {total_pages} PDF pages</div>
      <h1 class="hero__title">Finance Modeling <em>Course</em> Library</h1>
      <p class="hero__lede">Six self-study courses, each built around one public case and one live-formula workbook: Hertz in Chapter 11, the Syneos Health take-private, Colgate-Palmolive, Airbnb, a fictional venture-backed startup, and a 200 MWac solar project in ERCOT. Each chapter has a memory map, a predict question, the module quiz as retrieval practice, a maturity ladder and drill cards with spaced repetition.</p>
      <div class="hero__meta"><span><strong>6</strong> courses</span><span><strong>{n}</strong> chapters</span><span><strong>{STATS.get('cards', 0)}</strong> drill cards</span><span><strong>6</strong> workbooks</span></div>
      <div class="hero__cta">
        <a class="hero__cta-link" href="#chapters">Begin reading</a>
        <a class="hero__cta-secondary" href="chapters/me.html">Open my study map</a>
      </div>
      <p class="disclaimer">{DISCLAIMER} Built from public filings and documents. Assumptions are labelled in each workbook.</p>
    </div>
  </section>
  <div data-continue></div>
  <section class="arc reveal" aria-label="Chapter map">
    <div class="arc__header"><div class="arc__title">The library at a glance</div><div class="arc__hint">Hover or tap any module — click to open</div></div>
    <div class="arc__tracks">{''.join(tracks)}</div>
  </section>
  {''.join(sections)}
  <section class="section-head reveal" style="margin-top:var(--space-16);">
    <div class="section-head__num">¶</div>
    <h2 class="section-head__title">How to use the library</h2>
    <p style="max-width:62ch;">Read the course guide first. Then take each chapter in order: answer the predict question, read, run the retrieval questions, and rate yourself on the ladder. Open the workbook beside the chapter and rebuild the numbers. Review due drill cards on <a href="chapters/me.html">My study</a>. Definitions and sources sit in the <a href="chapters/glossary.html">reference</a> pages.</p>
    <p style="margin-top:var(--space-4);"><a href="chapters/{first}.html" style="color:var(--color-primary);text-decoration:none;font-family:var(--font-mono);font-size:var(--text-sm);text-transform:uppercase;letter-spacing:0.1em;">Start chapter 1 — {esc(chapters[0]['title'])} →</a></p>
  </section>
</main>""",
        footer(b, ["app.js", "srs.js"])])


LAB_PLACEHOLDER = """<!doctype html>
<html lang="en" data-theme="light">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Interactive lab — Finance Modeling Course Library</title>
<link rel="stylesheet" href="../css/base.css">
<link rel="stylesheet" href="../css/style.css">
</head>
<body>
<main class="page">
  <header class="ch-header">
    <div class="ch-header__crumb"><a href="../index.html">Finance Modeling Course Library</a> &nbsp;·&nbsp; Lab</div>
    <div class="ch-header__num">Interactive lab</div>
    <h1 class="ch-header__title">Interactive lab</h1>
    <p class="ch-header__dek">No tools are listed yet.</p>
  </header>
  <article class="prose">
    <ul class="lab-tools" data-lab-tools></ul>
    <p><a href="../index.html">← Back to the cover</a></p>
    <p class="disclaimer">Teaching material, not investment advice.</p>
  </article>
</main>
</body></html>
"""


def main():
    global META, META_JSON
    if not COURSES_DIR.exists():
        sys.exit(f"courses folder not found: {COURSES_DIR}")
    for d in ("chapters", "img", "downloads"):
        p = ROOT / d
        if p.exists():
            shutil.rmtree(p)
        p.mkdir(parents=True)
    visuals = load_visuals()
    chapters, refs = collect()
    META = [{"num": f"{x['course']['n']}.{x['num']}", "slug": x["slug"], "title": x["title"], "subtitle": x["dek"]} for x in chapters]
    META_JSON = json.dumps(META, ensure_ascii=False)
    STATS["cards"] = sum(len(x["pairs"]) for x in chapters)

    out = ROOT / "chapters"
    search = []
    cards = 0
    for i, ch in enumerate(chapters):
        prev_ch = chapters[i - 1] if i > 0 else None
        next_ch = chapters[i + 1] if i + 1 < len(chapters) else None
        page, body_html = render_chapter(ch, prev_ch, next_ch, visuals)
        (out / f"{ch['slug']}.html").write_text(page, encoding="utf-8")
        dh, tsv, nc = render_drills(ch)
        cards += nc
        (out / f"{ch['slug']}-drills.html").write_text(dh, encoding="utf-8")
        (out / f"{ch['slug']}-drills.tsv").write_text(tsv, encoding="utf-8")
        search.append({"type": "chapter", "num": f"{ch['course']['n']}.{ch['num']}", "slug": ch["slug"],
                       "title": ch["title"], "subtitle": f"Course {ch['course']['n']} · {ch['course']['title']}",
                       "url": f"chapters/{ch['slug']}.html", "text": strip_tags(body_html)})

    for c in COURSES:
        for kind in ("guide", "workbook", "glossary", "sources"):
            if kind not in refs[c["n"]]:
                STATS["warnings"].append(f"course {c['n']}: no {kind} module")
                continue
            stem, raw = refs[c["n"]][kind]
            page, text = render_ref(c, kind, stem, raw)
            name = f"c{c['n']}-{kind}"
            (out / f"{name}.html").write_text(page, encoding="utf-8")
            search.append({"type": "reference", "num": f"C{c['n']}", "slug": name,
                           "title": f"{REF_LABEL[kind]} · Course {c['n']}", "subtitle": c["title"],
                           "url": f"chapters/{name}.html", "text": text})

    (out / "glossary.html").write_text(render_ref_hub(), encoding="utf-8")
    (out / "me.html").write_text(render_me(), encoding="utf-8")
    (out / "notes.html").write_text(render_notes(), encoding="utf-8")

    pages = {}
    for c in COURSES:
        cdir = COURSES_DIR / c["dir"]
        pdf = cdir / "build" / c["pdf"]
        shutil.copy2(pdf, ROOT / "downloads" / c["pdf"])
        pages[c["n"]] = pdf_pages(pdf)
        for x in c["xlsx"]:
            shutil.copy2(cdir / "models" / x, ROOT / "downloads" / x)
    (ROOT / "index.html").write_text(render_index(chapters, pages), encoding="utf-8")

    lab = ROOT / "lab" / "index.html"
    if not lab.exists():
        lab.parent.mkdir(parents=True, exist_ok=True)
        lab.write_text(LAB_PLACEHOLDER, encoding="utf-8")
    (ROOT / "data").mkdir(exist_ok=True)
    if RESOURCES_JSON.exists():
        try:
            json.loads(RESOURCES_JSON.read_text(encoding="utf-8"))
            shutil.copy2(RESOURCES_JSON, ROOT / "data" / "resources.json")
            print("resources.json copied from", RESOURCES_JSON)
        except Exception as e:  # noqa: BLE001
            print("WARN resources.json unreadable, not copied:", e)
    (ROOT / "search-index.json").write_text(json.dumps(search, ensure_ascii=False), encoding="utf-8")
    (ROOT / "build" / "paragraph_ids.json").write_text(json.dumps(PARA_IDS, indent=0), encoding="utf-8")
    (ROOT / "build" / "course_pages.json").write_text(json.dumps(pages), encoding="utf-8")

    print(f"chapters: {len(chapters)}  drill cards: {cards}  visuals used: {STATS['visuals_used']}")
    print(f"pdf pages: {pages}")
    print(f"mermaid without image: {STATS['mermaid_missing']}  images missing: {STATS['img_missing']}")
    if STATS["visuals_missing"]:
        print("visual files missing:", STATS["visuals_missing"])
    for w in STATS["warnings"]:
        print("WARN", w)


if __name__ == "__main__":
    main()
