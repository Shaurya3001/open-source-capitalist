#!/usr/bin/env python3
"""Pre-publish gate. Blocks any send_post.py invocation that is not fully cleared.

Wired as a PreToolUse(Bash) hook. Reads the proposed command from stdin (Claude Code
hook payload). If the command invokes scripts/send_post.py, it must satisfy ALL of:
  1. --live present (a human flag)
  2. drafts/<date>/APPROVED.token exists
  3. disclaimer present in the rendered post
  4. claims-ledger has no open (unbound/mismatch) flag
  5. no scope-blocklist hit
Otherwise exit non-zero to block. This is the architectural seatbelt: the agent has
no email tool at all, and even the human send script is gated here.
"""
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def fail(msg: str) -> None:
    print(f"[pre_publish_gate] BLOCKED: {msg}", file=sys.stderr)
    sys.exit(2)  # non-zero blocks the tool call


def main() -> None:
    try:
        payload = json.load(sys.stdin)
    except Exception:
        sys.exit(0)  # not our event; let it through

    cmd = (payload.get("tool_input", {}) or {}).get("command", "")
    if "send_post.py" not in cmd:
        sys.exit(0)  # only gate the publish command

    if "--live" not in cmd:
        fail("send_post.py requires an explicit human --live flag.")

    m = re.search(r"--date\s+(\d{4}-\d{2}-\d{2})", cmd)
    if not m:
        fail("send requires --date YYYY-MM-DD.")
    date = m.group(1)
    draft_dir = ROOT / "drafts" / date

    if not (draft_dir / "APPROVED.token").exists():
        fail(f"no APPROVED.token for {date} — held by default.")

    ledger_path = draft_dir / "claims-ledger.json"
    if not ledger_path.exists():
        fail("claims-ledger.json missing.")
    ledger = json.loads(ledger_path.read_text(encoding="utf-8"))
    open_flags = [c for c in ledger.get("claims", [])
                  if c.get("status") in ("unbound", "mismatch")]
    if open_flags:
        fail(f"{len(open_flags)} unresolved claim(s) — cite-or-cut not satisfied.")

    final = draft_dir / "draft.final.md"
    body = final.read_text(encoding="utf-8") if final.exists() else ""
    if "Not investment advice" not in body:
        fail("standing disclaimer missing from draft.final.md.")

    blocklist_path = ROOT / "config" / "restricted-list.md"
    if blocklist_path.exists():
        terms = [ln.strip("- ").strip().lower()
                 for ln in blocklist_path.read_text(encoding="utf-8").splitlines()
                 if ln.strip().startswith("- ")]
        low = body.lower()
        hit = [t for t in terms if t and t in low]
        if hit:
            fail(f"scope-blocklist hit: {hit}")

    sys.exit(0)  # cleared


if __name__ == "__main__":
    main()
