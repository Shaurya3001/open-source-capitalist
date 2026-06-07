#!/usr/bin/env python3
"""Render post markdown to a Substack-safe HTML subset.

Substack's email-to-post strips style/classes/scripts/tables/most inline CSS and
renders only a small tag set. This keeps output within that set and appends the
standing disclaimer. A real implementation should use a markdown lib + an allowlist
sanitizer (e.g. `markdown` + `bleach`); this stub documents the contract.
"""
import re
from typing import Tuple


def to_substack_html(body_md: str, cfg: dict) -> Tuple[str, str]:
    # title = first front-matter `title:` or first H1
    title = "Untitled"
    m = re.search(r"^title:\s*(.+)$", body_md, re.M)
    if m:
        title = m.group(1).strip().strip('"')
    else:
        h1 = re.search(r"^#\s+(.+)$", body_md, re.M)
        if h1:
            title = h1.group(1).strip()

    # strip front-matter block
    body = re.sub(r"^---.*?---\s*", "", body_md, count=1, flags=re.S)

    # minimal md -> allowed HTML (replace with markdown+bleach in production)
    html_lines = []
    for line in body.splitlines():
        if re.match(r"^#\s", line):
            html_lines.append(f"<h1>{line[2:].strip()}</h1>")
        elif re.match(r"^##\s", line):
            html_lines.append(f"<h2>{line[3:].strip()}</h2>")
        elif re.match(r"^>\s", line):
            html_lines.append(f"<blockquote>{line[2:].strip()}</blockquote>")
        elif line.strip():
            html_lines.append(f"<p>{line.strip()}</p>")
    html_lines.append(f"<hr><p><em>{cfg['disclaimer']}</em></p>")
    allowed = ", ".join(cfg.get("html_allowed_tags", []))
    html = (f"<!-- allowed tags: {allowed} -->\n" + "\n".join(html_lines))
    return title, html


if __name__ == "__main__":
    import json
    import sys
    from pathlib import Path
    cfg = json.loads((Path(__file__).resolve().parent.parent /
                      "config" / "publishing.json").read_text(encoding="utf-8"))
    t, h = to_substack_html(Path(sys.argv[1]).read_text(encoding="utf-8"), cfg)
    print(f"TITLE: {t}\n\n{h}")
