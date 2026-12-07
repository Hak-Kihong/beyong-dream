#!/usr/bin/env python3
"""Build the whole toolkit as one branded PDF.

Usage (from the toolkit folder):
    python3 source/build.py        # regenerate deliverables 5-11 first
    python3 source/build_pdf.py    # -> Performance-Management-Video-Toolkit.pdf

Needs: Python 3, `markdown` (pip install markdown) and Node.js with Playwright + Chromium.
"""
import datetime
import glob
import html
import os
import re

import markdown
from pypdf import PdfReader, PdfWriter
import json
import subprocess

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "Performance-Management-Video-Toolkit.pdf")

PARTS = [
    ("Part 1 · Understand the system", [
        "01-performance-management-overview.md",
        "02-kpi-setting-guide.md",
        "03-rating-guide.md",
        "04-manager-approval-guide.md",
    ]),
    ("Part 2 · The video library", [
        "05-employee-video-series.md",
        "06-line-manager-video-series.md",
        "07-hr-administrator-video-series.md",
    ]),
    ("Part 3 · Storyboards", ["08-storyboards/README.md"] + sorted(
        glob.glob(os.path.join(ROOT, "08-storyboards", "[EMHT]*.md")),
        key=lambda p: ("EMHT".index(os.path.basename(p)[0]), os.path.basename(p)))),
    ("Part 4 · Production", [
        "09-voice-over-scripts.md",
        "10-screen-recording-instructions.md",
        "11-ai-video-generation-prompts.md",
        "12-video-branding-guidelines.md",
        "15-video-production-templates.md",
        "13-video-production-checklist.md",
        "14-testing-and-qa-checklist.md",
    ]),
]

FLOW = [
    ("Employee", "Adds KPIs to draft → Submit to manager"),
    ("Manager", "Approve / Reject (with comment)"),
    ("Employee", "Mid-Year self-assessment → Submit"),
    ("Manager", "Mid-Year review → Submit review"),
    ("Employee", "Acknowledge feedback"),
    ("Both", "End-Year: same three steps"),
    ("Manager", "Rate team (Saved)"),
    ("—", "Rating finalised → My Rating"),
    ("HR", "Rating Analytics · calibration"),
]


def sec_id(path):
    base = os.path.basename(path)
    if base == "README.md":
        base = os.path.basename(os.path.dirname(path)) or "readme"
    return "sec-" + re.sub(r"[^a-z0-9]+", "-", base.lower().replace(".md", "")).strip("-")


def fix_links(text):
    # Links to other toolkit files -> internal anchors; caption/source files -> plain text.
    def repl(m):
        label, target = m.group(1), m.group(2)
        if target.startswith("http"):
            return m.group(0)
        path, _, anchor = target.partition("#")
        if path.endswith(".md"):
            if anchor:
                return f"[{label}](#{anchor})"
            return f"[{label}](#{sec_id(path)})"
        if path.endswith("/") and "storyboards" in path:
            return f"[{label}](#sec-08-storyboards)"
        return label
    return re.sub(r"\[([^\]]+)\]\(([^)]+)\)", repl, text)


def flow_html():
    cells = "".join(
        f'<div class="fl"><span class="who">{html.escape(w)}</span>{html.escape(t)}</div>'
        + ('<div class="arr">→</div>' if i < len(FLOW) - 1 else "")
        for i, (w, t) in enumerate(FLOW))
    return f'<div class="flow">{cells}</div>'


KEEP_TAGS = {"br", "b", "i", "sub", "sup", "em", "strong"}


def escape_placeholders(text):
    """Escape <placeholder> text (e.g. <name>) outside code so it is not swallowed as HTML."""
    out, in_fence = [], False
    for line in text.split("\n"):
        if line.lstrip().startswith("```"):
            in_fence = not in_fence
            out.append(line)
            continue
        if in_fence:
            out.append(line)
            continue
        parts = re.split(r"(`[^`]*`)", line)
        for i in range(0, len(parts), 2):
            parts[i] = re.sub(r"<(/?)([A-Za-z][^<>]*)>",
                              lambda m: m.group(0) if m.group(2).split()[0].lower() in KEEP_TAGS
                              else "&lt;" + m.group(1) + m.group(2) + "&gt;", parts[i])
        out.append("".join(parts))
    return "\n".join(out)


def md_to_html(path):
    text = escape_placeholders(open(path, encoding="utf-8").read())
    text = re.sub(r"```mermaid.*?```", "@@FLOW@@", text, flags=re.S)
    text = fix_links(text)
    body = markdown.markdown(text, extensions=["tables", "fenced_code", "sane_lists", "attr_list"])
    return body.replace("<p>@@FLOW@@</p>", flow_html())


CSS = """
@page { size: A4; margin: 16mm 15mm 18mm 15mm; }
@page wide { size: A4 landscape; margin: 10mm 10mm 14mm 10mm; }
@page cover { size: A4; margin: 0; }
:root { --p:#1746FF; --bg:#F5F7FB; --card:#FFFFFF; --t:#172033; --ok:#16A36A; --mut:#66758A; --line:#E3E8F0; }
* { box-sizing: border-box; }
html { -webkit-print-color-adjust: exact; print-color-adjust: exact; }
body { font-family: Inter, "Noto Color Emoji", sans-serif; color: var(--t); font-size: 9.6pt; line-height: 1.45; margin: 0; background: #fff; }
.cover { page: cover; height: 296.5mm; background: var(--bg); position: relative; padding: 34mm 22mm; overflow: hidden; }
.cover .band { position:absolute; inset:0 0 auto 0; height: 9mm; background: var(--p); }
.cover .orb { position:absolute; right:-60mm; top:-40mm; width:190mm; height:190mm; border-radius:50%;
  background: radial-gradient(circle at 30% 30%, rgba(23,70,255,.20), rgba(23,70,255,0) 65%); }
.cover .eyebrow { color: var(--p); font-weight: 700; letter-spacing: .14em; font-size: 10pt; }
.cover h1 { font-size: 38pt; line-height: 1.08; margin: 6mm 0 4mm; letter-spacing: -.01em; border: 0; }
.cover .sub { font-size: 14pt; color: var(--mut); max-width: 140mm; }
.cover .modules { display:flex; gap: 4mm; margin-top: 14mm; }
.cover .modules div { background: var(--card); border-radius: 4mm; padding: 6mm; flex:1; box-shadow: 0 2mm 6mm rgba(23,32,51,.08); }
.cover .modules b { display:block; color: var(--p); font-size: 12pt; margin-bottom: 1.5mm; }
.cover .modules span { color: var(--mut); font-size: 9pt; }
.cover .stats { display:flex; gap: 10mm; margin-top: 16mm; }
.cover .stats div b { display:block; font-size: 26pt; color: var(--t); }
.cover .stats div span { color: var(--mut); font-size: 9pt; text-transform: uppercase; letter-spacing: .08em; }
.cover .foot { position:absolute; left:22mm; right:22mm; bottom:20mm; display:flex; justify-content:space-between; color: var(--mut); font-size: 9pt; border-top: .3mm solid var(--line); padding-top: 4mm; }
.cover .check { color: var(--ok); font-weight: 700; }
.toc { break-before: page; }
.toc.first { break-before: auto; }
.toc h2 { border:0; }
.toc .part { margin-top: 5mm; font-weight: 700; color: var(--p); font-size: 10.5pt; }
.toc a { display:block; color: var(--t); text-decoration:none; padding: 1.2mm 0; border-bottom: .2mm dotted var(--line); }
.toc a.sb { display:inline-block; border:0; padding: .6mm 3mm .6mm 0; color: var(--mut); font-size: 8.5pt; }
.partcard { break-before: page; height: 240mm; display:flex; flex-direction:column; justify-content:center; }
.partcard .n { color: var(--p); font-weight:700; letter-spacing:.14em; }
.partcard h1 { font-size: 30pt; border:0; margin: 3mm 0; }
.partcard p { color: var(--mut); max-width: 130mm; }
section.doc { break-before: page; }
section.wide { page: wide; font-size: 7.6pt; }
section.wide table { font-size: 7.2pt; }
section.wide td:nth-child(8) { min-width: 46mm; }
section.wide td:nth-child(1), section.wide td:nth-child(2) { white-space: nowrap; }
h1 { font-size: 19pt; margin: 0 0 4mm; padding-bottom: 2.5mm; border-bottom: .8mm solid var(--p); line-height: 1.2; }
h2 { font-size: 13pt; margin: 7mm 0 2.5mm; color: var(--t); break-after: avoid; }
h3 { font-size: 11pt; margin: 5mm 0 2mm; color: var(--p); break-after: avoid; }
h4 { font-size: 10pt; margin: 4mm 0 1.5mm; break-after: avoid; }
p { margin: 1.6mm 0; }
a { color: var(--p); text-decoration: none; }
ul, ol { margin: 1.5mm 0 2mm; padding-left: 6mm; }
li { margin: .6mm 0; }
table { border-collapse: collapse; width: 100%; margin: 2.5mm 0 4mm; font-size: 8.4pt; }
thead { display: table-header-group; }
tr { break-inside: avoid; }
th { background: var(--p); color: #fff; text-align: left; font-weight: 600; padding: 1.6mm 2mm; }
td { padding: 1.4mm 2mm; border-bottom: .25mm solid var(--line); vertical-align: top; }
tbody tr:nth-child(even) td { background: #F8FAFD; }
code { font-family: "DejaVu Sans Mono", monospace; font-size: 8pt; background: var(--bg); padding: .2mm 1mm; border-radius: 1mm; }
pre { background: var(--bg); border-left: 1mm solid var(--p); padding: 3mm; border-radius: 1.5mm; white-space: pre-wrap; word-break: break-word; font-size: 7.8pt; break-inside: auto; }
pre code { background: none; padding: 0; }
blockquote { margin: 3mm 0; padding: 2.5mm 4mm; background: #FFF6E8; border-left: 1.2mm solid #E99A32; border-radius: 1.5mm; }
blockquote p { margin: .5mm 0; }
hr { border: 0; border-top: .3mm solid var(--line); margin: 5mm 0; }
.flow { display:flex; flex-wrap:wrap; align-items:center; gap: 1.5mm; margin: 3mm 0 4mm; }
.flow .fl { background: var(--bg); border: .3mm solid var(--line); border-radius: 2mm; padding: 2mm 2.5mm; font-size: 8pt; width: 34mm; }
.flow .who { display:block; color: var(--p); font-weight: 700; font-size: 7pt; text-transform: uppercase; letter-spacing: .06em; }
.flow .arr { color: var(--p); font-weight: 700; }
"""


def main():
    vids = len(glob.glob(os.path.join(ROOT, "08-storyboards", "[EMHT]*.md")))
    lib = open(os.path.join(ROOT, "video-library.md"), encoding="utf-8").read()
    m = re.search(r"\((\d+) minutes\)", lib)
    minutes = m.group(1) if m else "—"
    today = datetime.date.today().strftime("%d %B %Y")

    cover = f"""
<div class="cover"><div class="band"></div><div class="orb"></div>
  <div class="eyebrow">YOUR HR PARTNER · PERFORMANCE MANAGEMENT</div>
  <h1>Video Tutorial<br>Toolkit</h1>
  <div class="sub">Everything the HR team needs to record, edit and publish training videos for employees, line managers and HR administrators.</div>
  <div class="modules">
    <div><b>KPI Setting</b><span>Create, weight, submit and track KPIs</span></div>
    <div><b>Rating</b><span>Mid-year and end-year assessment, performance rating, analytics</span></div>
    <div><b>Manager Approval</b><span>Approve KPIs, review assessments, monitor the team</span></div>
  </div>
  <div class="stats">
    <div><b>{vids}</b><span>Videos</span></div>
    <div><b>~{minutes}</b><span>Minutes</span></div>
    <div><b>3</b><span>Audiences</span></div>
    <div><b>21</b><span>QA findings</span></div>
  </div>
  <div class="foot"><span>Cross-checked against the Power Apps YAML source <span class="check">✓</span></span><span>{today}</span></div>
</div>"""

    toc = ['<div class="toc"><h1>Contents</h1>']
    body = []
    readme = md_to_html(os.path.join(ROOT, "README.md"))
    body.append(f'<section class="doc" id="sec-readme">{readme}</section>')
    toc.append('<a href="#sec-readme">How to use this toolkit</a>')
    blurbs = {
        "Part 1": "How the app works: the performance cycle, statuses, roles, and a feature-by-feature guide to each module.",
        "Part 2": "The 16 tutorials organised by audience, with objectives, prerequisites, steps, outcomes and common mistakes.",
        "Part 3": "Scene-by-scene storyboards, ready for the person recording and editing each video.",
        "Part 4": "Narration scripts, recording instructions, AI prompts, branding, templates, and the production and QA checklists.",
    }
    for pi, (part, files) in enumerate(PARTS, 1):
        pid = f"part-{pi}"
        num, name = part.split(" · ")
        body.append(f'<div class="partcard" id="{pid}"><div class="n">{num.upper()}</div><h1>{name}</h1>'
                    f'<p>{blurbs[num]}</p></div>')
        toc.append(f'<div class="part"><a href="#{pid}" style="border:0;color:var(--p)">{part}</a></div>')
        for f in files:
            path = f if os.path.isabs(f) else os.path.join(ROOT, f)
            sid = sec_id(path)
            h = md_to_html(path)
            title = re.search(r"<h1[^>]*>(.*?)</h1>", h)
            title = re.sub("<[^>]+>", "", title.group(1)) if title else os.path.basename(path)
            wide = "/08-storyboards/" in path.replace("\\", "/") and not path.endswith("README.md")
            body.append(f'<section class="doc{" wide" if wide else ""}" id="{sid}">{h}</section>')
            if wide:
                toc.append(f'<a class="sb" href="#{sid}">{html.escape(title.split(" · ")[0])}</a>')
            else:
                toc.append(f'<a href="#{sid}">{html.escape(title)}</a>')
    toc.append("<p style='margin-top:6mm;color:var(--mut)'>Caption files (SRT) and the editable source files are "
               "in the repository folder <code>performance-management-video-toolkit/</code>.</p></div>")

    head = ('<!doctype html><html><head><meta charset="utf-8"><title>Performance Management Video Tutorial Toolkit</title>'
            f'<style>{CSS}</style></head><body>')
    cover_path = os.path.join(ROOT, "source", ".cover-print.html")
    html_path = os.path.join(ROOT, "source", ".toolkit-print.html")
    open(cover_path, "w", encoding="utf-8").write(head + cover + "</body></html>")
    open(html_path, "w", encoding="utf-8").write(head + "".join(toc).replace('class="toc"', 'class="toc first"')
                                                 + "".join(body) + "</body></html>")
    cover_pdf, body_pdf = OUT + ".cover.tmp", OUT + ".body.tmp"

    footer = ('<div style="width:100%;font-family:Inter,sans-serif;font-size:7pt;color:#66758A;padding:0 12mm;'
              'display:flex;justify-content:space-between"><span>Your HR Partner · Performance Management · '
              'Video Tutorial Toolkit</span><span><span class="pageNumber"></span> / <span class="totalPages"></span></span></div>')
    js = """
const { chromium } = require('playwright');
const [cover, coverOut, html, out, footer] = JSON.parse(process.argv[1]);
(async () => {
  const b = await chromium.launch();
  const pc = await b.newPage();
  await pc.goto('file://' + cover, { waitUntil: 'networkidle' });
  await pc.evaluate(() => document.fonts.ready);
  await pc.pdf({ path: coverOut, preferCSSPageSize: true, printBackground: true });
  const pg = await b.newPage();
  await pg.goto('file://' + html, { waitUntil: 'networkidle' });
  await pg.evaluate(() => document.fonts.ready);
  await pg.pdf({ path: out, preferCSSPageSize: true, printBackground: true, displayHeaderFooter: true,
    headerTemplate: '<span></span>', footerTemplate: footer, outline: true, tagged: true });
  await b.close();
})().catch(e => { console.error(e); process.exit(1); });
"""
    subprocess.run(["node", "-e", js, json.dumps([cover_path, cover_pdf, html_path, body_pdf, footer])], check=True)
    w = PdfWriter()
    for f in (cover_pdf, body_pdf):
        w.append(PdfReader(f))
    w.add_metadata({"/Title": "Performance Management Video Tutorial Toolkit",
                    "/Subject": "Your HR Partner - KPI Setting, Rating, Manager Approval"})
    with open(OUT, "wb") as fh:
        w.write(fh)
    for f in (html_path, cover_path, cover_pdf, body_pdf):
        os.remove(f)
    print("Wrote", OUT)


if __name__ == "__main__":
    main()
