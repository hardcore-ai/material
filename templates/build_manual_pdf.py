#!/usr/bin/env python3
"""
Convert a student manual markdown to a print-ready PDF via Chrome headless.

Usage:
    python build_manual_pdf.py <input.md> [--cohort N] [--station N]

Examples:
    python build_manual_pdf.py /path/to/hcai-c2-e2-manual-estudiante.md
    python build_manual_pdf.py manual.md --cohort 2 --station 4

The output PDF is written next to the input .md, with same name but .pdf extension.
The Hardcore AI brand styling (paleta lima + negro, Helvetica Neue) is built in.
"""

import argparse
import re
import subprocess
import sys
from pathlib import Path

try:
    import markdown
except ImportError:
    print("ERROR: install python-markdown first: pip install markdown")
    sys.exit(1)

CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"


def make_css(cohort: int, station: int) -> str:
    return f"""
@page {{
    size: letter;
    margin: 0.9in 0.85in 1.0in 0.85in;
    @bottom-left {{
        content: "Hardcore AI · Cohorte {cohort} · Estación {station}";
        font-family: 'Helvetica Neue', Arial, sans-serif;
        font-size: 8.5pt;
        color: #888;
    }}
    @bottom-right {{
        content: counter(page) " / " counter(pages);
        font-family: 'Helvetica Neue', Arial, sans-serif;
        font-size: 8.5pt;
        color: #888;
    }}
}}

body {{
    font-family: 'Helvetica Neue', Arial, sans-serif;
    font-size: 11pt;
    line-height: 1.55;
    color: #222;
    margin: 0;
    padding: 0;
}}

h1 {{
    font-size: 24pt;
    font-weight: 700;
    border-left: 6px solid #E4F063;
    padding-left: 14px;
    margin-top: 28pt;
    margin-bottom: 14pt;
    page-break-after: avoid;
}}

h2 {{
    font-size: 18pt;
    font-weight: 700;
    border-left: 5px solid #E4F063;
    padding-left: 12px;
    margin-top: 24pt;
    margin-bottom: 10pt;
    page-break-after: avoid;
}}

h3 {{
    font-size: 14pt;
    font-weight: 700;
    margin-top: 18pt;
    margin-bottom: 8pt;
    color: #333;
    page-break-after: avoid;
}}

h4 {{
    font-size: 12pt;
    font-weight: 700;
    margin-top: 14pt;
    margin-bottom: 6pt;
    color: #555;
}}

p, ul, ol {{
    margin-top: 6pt;
    margin-bottom: 10pt;
}}

li {{
    margin-bottom: 4pt;
}}

strong {{
    color: #111;
    font-weight: 700;
}}

em {{
    color: #555;
}}

code {{
    font-family: 'SF Mono', 'Monaco', 'Courier New', monospace;
    background: #f4f4f0;
    color: #444;
    padding: 1.5pt 5pt;
    border-radius: 3pt;
    font-size: 9.5pt;
}}

pre {{
    background: #1a1a1a;
    color: #e4f063;
    padding: 14pt;
    border-radius: 5pt;
    overflow-x: auto;
    font-family: 'SF Mono', 'Monaco', 'Courier New', monospace;
    font-size: 9pt;
    line-height: 1.45;
    page-break-inside: avoid;
}}

pre code {{
    background: transparent;
    color: inherit;
    padding: 0;
    border-radius: 0;
    font-size: inherit;
}}

blockquote {{
    border-left: 4px solid #E4F063;
    background: #fafaf0;
    padding: 10pt 14pt;
    margin: 14pt 0;
    color: #333;
    font-style: normal;
    page-break-inside: avoid;
}}

table {{
    width: 100%;
    border-collapse: collapse;
    margin: 12pt 0;
    font-size: 10pt;
    page-break-inside: avoid;
}}

th {{
    background: #1a1a1a;
    color: #fff;
    text-align: left;
    padding: 8pt 10pt;
    border: 1px solid #1a1a1a;
}}

td {{
    border: 1px solid #ddd;
    padding: 7pt 10pt;
    vertical-align: top;
}}

tr:nth-child(even) td {{
    background: #fafafa;
}}

hr {{
    border: none;
    border-top: 1px solid #ddd;
    margin: 20pt 0;
}}

a {{
    color: #4a5d1a;
    text-decoration: none;
    border-bottom: 1px dotted #4a5d1a;
}}

.page-break {{
    page-break-before: always;
}}
"""


def parse_args():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", help="Path to input .md file")
    parser.add_argument("--cohort", type=int, default=2, help="Cohort number (default: 2)")
    parser.add_argument("--station", type=int, default=None,
                        help="Station number (default: auto-detect from filename like hcai-c2-eN-...)")
    parser.add_argument("--keep-html", action="store_true",
                        help="Don't delete the intermediate .html file")
    return parser.parse_args()


def detect_station(filename: str) -> int | None:
    m = re.search(r"-e(\d+)-", filename)
    return int(m.group(1)) if m else None


def main():
    args = parse_args()

    md_path = Path(args.input).resolve()
    if not md_path.exists():
        print(f"ERROR: file not found: {md_path}")
        sys.exit(1)

    station = args.station or detect_station(md_path.name)
    if station is None:
        print("ERROR: could not detect station number from filename. Pass --station N explicitly.")
        sys.exit(1)

    html_path = md_path.with_suffix(".html")
    pdf_path = md_path.with_suffix(".pdf")

    md_content = md_path.read_text(encoding="utf-8")
    html_body = markdown.markdown(
        md_content,
        extensions=["tables", "fenced_code", "nl2br", "sane_lists"],
    )

    css = make_css(args.cohort, station)
    html_doc = f"""<!DOCTYPE html>
<html lang="es">
<head>
<meta charset="utf-8">
<title>{md_path.stem}</title>
<style>{css}</style>
</head>
<body>
{html_body}
</body>
</html>
"""
    html_path.write_text(html_doc, encoding="utf-8")
    print(f"HTML generated: {html_path} ({html_path.stat().st_size // 1024} KB)")

    subprocess.run(
        [
            CHROME,
            "--headless",
            "--disable-gpu",
            "--no-sandbox",
            f"--print-to-pdf={pdf_path}",
            "--print-to-pdf-no-header",
            "--no-pdf-header-footer",
            html_path.as_uri(),
        ],
        check=True,
        capture_output=True,
    )
    print(f"PDF generated: {pdf_path} ({pdf_path.stat().st_size / 1024 / 1024:.2f} MB)")

    if not args.keep_html:
        html_path.unlink()


if __name__ == "__main__":
    main()
