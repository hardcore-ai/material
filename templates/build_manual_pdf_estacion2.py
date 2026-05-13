#!/usr/bin/env python3
"""Convert the student manual markdown to a print-ready PDF via Chrome headless."""

import subprocess
from pathlib import Path

import markdown

BASE_DIR = Path("/Users/dannybravo/proyectos/hcai/c2/Estación 2")
MD_FILE = BASE_DIR / "hcai-c2-e2-manual-estudiante.md"
HTML_FILE = BASE_DIR / "hcai-c2-e2-manual-estudiante.html"
PDF_FILE = BASE_DIR / "hcai-c2-e2-manual-estudiante.pdf"
CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"

CSS = """
@page {
    size: letter;
    margin: 0.9in 0.85in 1.0in 0.85in;
    @bottom-left {
        content: "Hardcore AI · Cohorte 2 · Estación 2";
        font-family: 'Helvetica Neue', Arial, sans-serif;
        font-size: 8.5pt;
        color: #888;
    }
    @bottom-right {
        content: counter(page) " / " counter(pages);
        font-family: 'Helvetica Neue', Arial, sans-serif;
        font-size: 8.5pt;
        color: #888;
    }
}

* {
    box-sizing: border-box;
}

html, body {
    font-family: 'Helvetica Neue', 'Helvetica', Arial, sans-serif;
    font-size: 10.5pt;
    line-height: 1.55;
    color: #1a1a1a;
    margin: 0;
    padding: 0;
    -webkit-print-color-adjust: exact;
    print-color-adjust: exact;
}

h1, h2, h3, h4, h5 {
    font-family: 'Helvetica Neue', Helvetica, Arial, sans-serif;
    line-height: 1.25;
    color: #1a1a1a;
    margin-top: 1.4em;
    margin-bottom: 0.5em;
    page-break-after: avoid;
}

h1 {
    font-size: 22pt;
    font-weight: 700;
    border-bottom: 3px solid #1a1a1a;
    padding-bottom: 0.3em;
    margin-top: 0;
    page-break-before: always;
}

h1:first-child {
    page-break-before: auto;
}

h2 {
    font-size: 17pt;
    font-weight: 700;
    color: #1a1a1a;
    margin-top: 1.6em;
    padding-left: 0.5em;
    border-left: 5px solid #c4d63d;
}

h3 {
    font-size: 13.5pt;
    font-weight: 600;
    color: #1a1a1a;
    margin-top: 1.4em;
}

h4 {
    font-size: 11.5pt;
    font-weight: 600;
    color: #1a1a1a;
    margin-top: 1.2em;
}

p {
    margin: 0.6em 0;
    text-align: left;
    orphans: 3;
    widows: 3;
}

strong {
    font-weight: 700;
    color: #1a1a1a;
}

em {
    font-style: italic;
    color: #333;
}

ul, ol {
    margin: 0.7em 0;
    padding-left: 1.5em;
}

li {
    margin-bottom: 0.3em;
}

li > p {
    margin: 0.3em 0;
}

blockquote {
    margin: 1em 0;
    padding: 0.9em 1.2em;
    background: #f8f9e8;
    border-left: 4px solid #c4d63d;
    page-break-inside: avoid;
}

blockquote p {
    margin: 0.3em 0;
    font-size: 11pt;
    font-weight: 500;
}

blockquote strong {
    color: #1a1a1a;
}

code {
    font-family: 'SF Mono', Menlo, Monaco, Consolas, monospace;
    font-size: 9.5pt;
    background: #f0f0f0;
    padding: 1px 5px;
    border-radius: 3px;
    color: #1a1a1a;
}

pre {
    background: #1a1a1a;
    color: #e6e6e6;
    padding: 1em;
    border-radius: 6px;
    overflow-x: auto;
    font-size: 9pt;
    line-height: 1.4;
    page-break-inside: avoid;
    margin: 1em 0;
}

pre code {
    background: transparent;
    color: #e6e6e6;
    padding: 0;
    font-size: 9pt;
}

/* Inside pre, highlight key elements */
pre {
    white-space: pre-wrap;
    word-wrap: break-word;
}

table {
    border-collapse: collapse;
    width: 100%;
    margin: 1em 0;
    font-size: 10pt;
    page-break-inside: avoid;
}

th, td {
    border: 1px solid #d0d0d0;
    padding: 7px 10px;
    text-align: left;
    vertical-align: top;
}

th {
    background: #1a1a1a;
    color: #ffffff;
    font-weight: 600;
    text-transform: none;
    font-size: 9.5pt;
}

tr:nth-child(even) td {
    background: #fafaf2;
}

a {
    color: #5a6b1a;
    text-decoration: none;
    border-bottom: 1px dotted #5a6b1a;
}

hr {
    border: none;
    border-top: 1px solid #d0d0d0;
    margin: 2em 0;
}

/* Cover styling */
.cover {
    page-break-after: always;
    text-align: center;
    padding-top: 2.5in;
    height: 9in;
}

.cover h1 {
    font-size: 34pt;
    border-bottom: none;
    margin-bottom: 0.3em;
    padding-bottom: 0;
}

.cover .subtitle {
    font-size: 18pt;
    color: #555;
    font-weight: 300;
    margin-bottom: 4em;
}

.cover .meta {
    font-size: 11pt;
    color: #888;
}

.cover-accent {
    width: 80px;
    height: 4px;
    background: #c4d63d;
    margin: 1.5em auto;
}

/* Callout boxes */
.callout {
    margin: 1em 0;
    padding: 1em 1.2em;
    background: #f8f9e8;
    border-left: 4px solid #c4d63d;
    page-break-inside: avoid;
}

/* Avoid breaking tables and lists across pages when possible */
table, pre, blockquote {
    page-break-inside: avoid;
}

/* Make first-level lists more compact */
ul li, ol li {
    page-break-inside: avoid;
}
"""


def build_html():
    md_text = MD_FILE.read_text(encoding="utf-8")

    # Extract the first H1 (title) and subtitle for cover
    lines = md_text.split("\n")
    title = lines[0].lstrip("# ").strip() if lines else "Manual"
    subtitle = ""
    meta = ""
    for line in lines[1:8]:
        stripped = line.strip()
        if stripped.startswith("## "):
            subtitle = stripped.lstrip("# ").strip()
        elif stripped.startswith("**") and stripped.endswith("**"):
            meta = stripped.strip("*")

    # Build the cover HTML
    cover_html = f"""
<div class="cover">
    <h1>{title}</h1>
    <div class="cover-accent"></div>
    <div class="subtitle">{subtitle}</div>
    <div class="cover-accent"></div>
    <div class="meta">{meta}</div>
    <div class="meta" style="margin-top: 3em;">Manual del Estudiante</div>
</div>
"""

    # Convert markdown to HTML (skip the first 4 lines which are cover content)
    body_md = "\n".join(lines[5:])
    body_html = markdown.markdown(
        body_md,
        extensions=["tables", "fenced_code", "attr_list", "toc", "sane_lists"],
    )

    full_html = f"""<!DOCTYPE html>
<html lang="es">
<head>
<meta charset="utf-8">
<title>{title}</title>
<style>{CSS}</style>
</head>
<body>
{cover_html}
{body_html}
</body>
</html>
"""

    HTML_FILE.write_text(full_html, encoding="utf-8")
    print(f"HTML generated: {HTML_FILE} ({HTML_FILE.stat().st_size / 1024:.1f} KB)")


def html_to_pdf():
    # Use Chrome headless to print to PDF
    cmd = [
        CHROME,
        "--headless=new",
        "--disable-gpu",
        "--no-margins",
        "--no-pdf-header-footer",
        f"--print-to-pdf={PDF_FILE}",
        f"file://{HTML_FILE}",
    ]
    result = subprocess.run(cmd, capture_output=True, text=True, timeout=120)
    if result.returncode != 0:
        print("Chrome stderr:", result.stderr[-500:])
        raise RuntimeError("Chrome PDF generation failed")
    print(f"PDF generated: {PDF_FILE} ({PDF_FILE.stat().st_size / 1024 / 1024:.2f} MB)")


def main():
    build_html()
    html_to_pdf()


if __name__ == "__main__":
    main()
