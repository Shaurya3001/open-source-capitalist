#!/usr/bin/env python3
"""Citation-binding check. PostToolUse(Write|Edit) hook.

When a drafts/<date>/draft*.md is written, verify every inline [Sn] marker resolves
to a source in that day's claims-ledger.json. Warns (does not hard-block at draft
time) so the writer can iterate; the HARD block is the pre-publish gate.

HONEST LIMITATION: this proves a marker is *bound* to a source, NOT that the cited
value actually appears in the source. Deterministic numeric re-extraction lives in
the fact-check skill; prose claims stay trust-the-model and are surfaced at the gate.
"""
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def main() -> None:
    try:
        payload = json.load(sys.stdin)
    except Exception:
        sys.exit(0)

    path = (payload.get("tool_input", {}) or {}).get("file_path", "")
    if "drafts" not in path or not re.search(r"draft.*\.md$", path):
        sys.exit(0)

    p = Path(path)
    m = re.search(r"drafts[/\\](\d{4}-\d{2}-\d{2})", path)
    if not m:
        sys.exit(0)
    ledger_path = ROOT / "drafts" / m.group(1) / "claims-ledger.json"

    body = p.read_text(encoding="utf-8") if p.exists() else ""
    markers = set(re.findall(r"\[(S\d+|C\d+)\]", body))
    if not markers:
        sys.exit(0)

    if not ledger_path.exists():
        print(f"[citation_binding] WARN: {len(markers)} markers but no ledger yet "
              f"({ledger_path.name}). Run fact-check.", file=sys.stderr)
        sys.exit(0)

    ledger = json.loads(ledger_path.read_text(encoding="utf-8"))
    known = {c.get("id") for c in ledger.get("claims", [])}
    orphans = sorted(markers - known)
    if orphans:
        print(f"[citation_binding] WARN: markers not in ledger: {orphans}",
              file=sys.stderr)
    sys.exit(0)


if __name__ == "__main__":
    main()
