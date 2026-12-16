"""Build learning/site/index.html from the course Markdown files.

Usage:  python learning/site/build_site.py
Markdown is rendered here with markdown-it-py (no runtime library), and the SVG charts are inlined.
"""
import json
import re
from pathlib import Path

from markdown_it import MarkdownIt

MD = MarkdownIt("commonmark", {"html": True}).enable("table")

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "site" / "index.html"

# (id, file, nav label, group)
PAGES = [
    ("start", "00_start_here.md", "Start here", "Begin"),
    ("evidence", "evidence_map.md", "Evidence map", "Begin"),
    ("m1", "core/01_concepts.md", "1 · Concepts", "Core"),
    ("m2", "core/02_chart_reading.md", "2 · Chart reading", "Core"),
    ("m3", "core/03_technicals.md", "3 · Technicals", "Core"),
    ("n0", "nse/N0_nse_market.md", "N0 · The NSE market", "NSE track"),
    ("n4", "nse/N4_setups.md", "N4 · NSE setups", "NSE track"),
    ("n5", "nse/N5_execution.md", "N5 · NSE execution", "NSE track"),
    ("g0", "gold/G0_gold_market.md", "G0 · The gold market", "Gold track"),
    ("g4", "gold/G4_setups.md", "G4 · Gold setups", "Gold track"),
    ("g5", "gold/G5_execution.md", "G5 · Gold execution", "Gold track"),
    ("m6", "core/06_risk.md", "6 · Risk", "Core, part 2"),
    ("m7", "core/07_review.md", "7 · Review and psychology", "Core, part 2"),
    ("m8", "core/08_practice_plan.md", "8 · Practice plan", "Core, part 2"),
    ("p1", "part2/P1_desk_workflow.md", "P1 · Using the desk to find trades", "Part 2: Finding trades"),
    ("p2", "part2/P2_reading_like_a_pro.md", "P2 · Reading a chart like a pro", "Part 2: Finding trades"),
    ("p3", "part2/P3_pattern_atlas.md", "P3 · Chart pattern atlas", "Part 2: Finding trades"),
    ("p4", "part2/P4_nse_swing_playbook.md", "P4 · NSE swing playbook", "Part 2: Finding trades"),
    ("p5", "part2/P5_nse_intraday_selection.md", "P5 · NSE intraday stock selection", "Part 2: Finding trades"),
    ("p6", "part2/P6_gold_swing_and_intraday.md", "P6 · Gold swing and intraday", "Part 2: Finding trades"),
    ("glossary", "glossary.md", "Glossary", "Reference"),
    ("index", "README.md", "About these files", "Reference"),
]
FILE_TO_ID = {Path(f).name: pid for pid, f, _, _ in PAGES}


def inline_charts(md: str) -> str:
    def repl(m):
        alt, src = m.group(1), m.group(2)
        svg = (ROOT / "charts" / Path(src).name).read_text(encoding="utf-8")
        return f'\n<figure class="chart"><div class="chart-scroll">{svg}</div><figcaption>{alt}</figcaption></figure>\n'
    return re.sub(r"!\[([^\]]*)\]\(([^)]*charts/[^)]+\.svg)\)", repl, md)


def relink(md: str) -> str:
    def repl(m):
        text, href = m.group(1), m.group(2)
        name = Path(href.split("#")[0]).name
        if name in FILE_TO_ID:
            return f"[{text}](#{FILE_TO_ID[name]})"
        return m.group(0)
    md = re.sub(r"\[([^\]]+)\]\(([^)]+\.md)\)", repl, md)
    # bare `core/01_concepts.md` style mentions in tables -> links
    def repl2(m):
        name = Path(m.group(1)).name
        return f"[`{m.group(1)}`](#{FILE_TO_ID[name]})" if name in FILE_TO_ID else m.group(0)
    return re.sub(r"`((?:core|nse|gold|part2)/[\w]+\.md|[\w]+\.md)`", repl2, md)


pages = []
for pid, f, label, group in PAGES:
    md = (ROOT / f).read_text(encoding="utf-8")
    pages.append(dict(id=pid, label=label, group=group, html=MD.render(relink(inline_charts(md)))))

template = (ROOT / "site" / "template.html").read_text(encoding="utf-8")
payload = json.dumps(pages, ensure_ascii=False).replace("</", "<\\/")
OUT.write_text(template.replace("__PAGES_JSON__", payload), encoding="utf-8")
print(f"wrote {OUT} ({OUT.stat().st_size / 1024:.0f} KB, {len(pages)} pages)")

# Standalone page for GitHub Pages (repo root index.html): same content inside a full HTML document.
frag = OUT.read_text(encoding="utf-8")
cut = frag.index("</style>") + len("</style>")
head, body = frag[:cut], frag[cut:]
STANDALONE = ROOT / "index.html"
NL = chr(10)
doc = NL.join([
    "<!doctype html>",
    '<html lang="en">',
    "<head>",
    '<meta charset="utf-8">',
    '<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">',
    head,
    "<style>body{margin:0}</style>",
    "</head>",
    "<body>",
    body,
    "</body>",
    "</html>",
    "",
])
STANDALONE.write_text(doc, encoding="utf-8")
print(f"wrote {STANDALONE}")
