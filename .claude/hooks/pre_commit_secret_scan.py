#!/usr/bin/env python3
"""Block commits that leak secrets. Install as a git pre-commit hook:

    git config core.hooksPath .githooks   # .githooks/pre-commit calls this

Scans staged content per-file for the Substack post email, SMTP creds, or .env
contents. Template files (*.example) and this scanner itself are allowlisted, since
they legitimately contain the *pattern* of a secret (placeholders), not a real one.
"""
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]

PATTERNS = [
    re.compile(r"[a-z0-9.\-]+@substack\.com", re.I),      # substack post address
    re.compile(r"SMTP_(USER|PASS|APP_PASSWORD)\s*=", re.I),
    re.compile(r"SUBSTACK_POST_EMAIL\s*=", re.I),
    re.compile(r"-----BEGIN [A-Z ]*PRIVATE KEY-----"),
    re.compile(r"sk-ant-[a-zA-Z0-9\-_]{20,}"),            # Anthropic API key
    re.compile(r"ANTHROPIC_API_KEY\s*=\s*sk-"),            # key assignment with value
]

ALLOWLIST_SUFFIXES = (".example",)
ALLOWLIST_PATHS = {".claude/hooks/pre_commit_secret_scan.py"}


def staged_files() -> list[str]:
    result = subprocess.run(
        ["git", "diff", "--cached", "--name-only"],
        cwd=ROOT, capture_output=True, check=False,
    )
    out = result.stdout.decode("utf-8", errors="replace")
    return [l.strip() for l in out.splitlines() if l.strip()]


def staged_added(path: str) -> str:
    result = subprocess.run(
        ["git", "diff", "--cached", "-U0", "--", path],
        cwd=ROOT, capture_output=True, check=False,
    )
    out = result.stdout.decode("utf-8", errors="replace")
    return "\n".join(l for l in out.splitlines()
                     if l.startswith("+") and not l.startswith("+++"))


def main() -> None:
    hits: list[str] = []
    for path in staged_files():
        # Never allow a real secrets file (only the .example template).
        if path.startswith("secrets/") and not path.endswith(".example"):
            hits.append(f"file under secrets/ staged: {path}")
            continue
        if path.endswith(ALLOWLIST_SUFFIXES) or path in ALLOWLIST_PATHS:
            continue
        added = staged_added(path)
        for p in PATTERNS:
            if p.search(added):
                hits.append(f"{path}: matches /{p.pattern}/")
    if hits:
        print("[pre_commit_secret_scan] BLOCKED — possible secret(s):",
              file=sys.stderr)
        for h in hits:
            print(f"  - {h}", file=sys.stderr)
        sys.exit(1)
    sys.exit(0)


if __name__ == "__main__":
    main()
