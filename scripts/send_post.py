#!/usr/bin/env python3
"""THE ONLY PUBLISHING ACTION. Human-only. Gated by pre_publish_gate.py.

Sends an approved post to Substack's secret email-to-post address via SMTP.
Substack publishes email posts IMMEDIATELY — there is no undo. Requires --live.

    python scripts/send_post.py --date 2026-06-07            # dry-run: writes .eml
    python scripts/send_post.py --date 2026-06-07 --live     # actually sends

Refuses unless: --live present, APPROVED.token exists, disclaimer present, no open
claims-ledger flag. Secrets come from env (secrets/.env), never the repo.
"""
import argparse
import json
import os
import smtplib
import sys
from email.message import EmailMessage
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CFG = json.loads((ROOT / "config" / "publishing.json").read_text(encoding="utf-8"))


def die(msg: str) -> None:
    print(f"[send_post] REFUSED: {msg}", file=sys.stderr)
    sys.exit(1)


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--date", required=True)
    ap.add_argument("--live", action="store_true")
    args = ap.parse_args()

    ddir = ROOT / "drafts" / args.date
    final = ddir / "draft.final.md"
    if not final.exists():
        die("draft.final.md missing.")
    if not (ddir / "APPROVED.token").exists():
        die("no APPROVED.token — held by default.")

    body_md = final.read_text(encoding="utf-8")
    if CFG["disclaimer"][:24] not in body_md and "Not investment advice" not in body_md:
        die("disclaimer not present.")

    ledger = json.loads((ddir / "claims-ledger.json").read_text(encoding="utf-8"))
    if any(c.get("status") in ("unbound", "mismatch") for c in ledger.get("claims", [])):
        die("open claims-ledger flag — cite-or-cut not satisfied.")

    # Render via render_html (kept simple here; real render in scripts/render_html.py)
    from render_html import to_substack_html  # noqa: E402
    title, html = to_substack_html(body_md, CFG)

    out_eml = ROOT / "published" / args.date / "outbox.eml"
    out_eml.parent.mkdir(parents=True, exist_ok=True)
    msg = EmailMessage()
    msg["Subject"] = title
    msg.set_content("This post requires an HTML-capable client.")
    msg.add_alternative(html, subtype="html")
    out_eml.write_bytes(bytes(msg))

    dry = CFG.get("dry_run", True) or not args.live
    if dry:
        print(f"[send_post] DRY-RUN. Wrote {out_eml}. Re-run with --live "
              "(and dry_run:false in publishing.json) to actually publish.")
        return

    to_addr = os.environ.get(CFG["substack_post_email_env"])
    user = os.environ.get(CFG["smtp"]["user_env"])
    pw = os.environ.get(CFG["smtp"]["password_env"])
    if not all([to_addr, user, pw]):
        die("missing SMTP/Substack env vars (see secrets/.env.example).")
    msg["From"] = user
    msg["To"] = to_addr

    s = CFG["smtp"]
    with smtplib.SMTP(s["host"], s["port"]) as server:
        if s.get("starttls"):
            server.starttls()
        server.login(user, pw)
        server.send_message(msg)

    receipt = ROOT / "published" / args.date / "sent-receipt.json"
    receipt.write_text(json.dumps(
        {"date": args.date, "to": "<redacted>", "title": title, "sent": True},
        indent=2), encoding="utf-8")
    print(f"[send_post] SENT. Receipt: {receipt}. Remember: this is now LIVE on "
          "Substack. Log the prediction via the scorecard skill.")


if __name__ == "__main__":
    main()
