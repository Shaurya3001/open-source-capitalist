---
name: publish
description: Compose and (only on explicit human action) send an approved Open Source Capitalist post to Substack via email-to-publish. Triggers on "publish", "send the approved post", pipeline stage 9. This is the ONLY component that touches the outside world, and the agent CANNOT trigger the live send — that is a human-only step.
---

# publish — stage 9 (the only outside-world component)

## Critical fact
Substack email-to-publish **publishes immediately** — it does not create a draft.
So there is no "undo." The human approval gate is the ONLY safety, and it sits
BEFORE this step. Verify your own publication's behavior empirically on first use
(some setups may differ); design as if approval = publish.

## What the agent MAY do
1. Render `drafts/<date>/draft.final.md` → Substack-safe HTML via
   `scripts/render_html.py` (allowed tags only: h1–h3, p, b/i, a, ul/ol/li,
   blockquote, img with pre-hosted URL; everything else stripped).
2. Inject the standing disclaimer + COI block from `config/publishing.json`.
3. Compose the email payload (subject = title) and write it to
   `published/<date>/outbox.eml` for inspection. **Stop here.**

## What ONLY a human may do
4. Review the .eml, then run `python scripts/send_post.py --date <date> --live`.
   The send script refuses unless: `--live` is present, `drafts/<date>/APPROVED.token`
   exists and matches, the pre-publish gate passes (disclaimer, no open ledger flag,
   no blocklist hit). On success it writes `published/<date>/sent-receipt.json`,
   moves the post to `published/`, updates `state/coverage.json`, and logs the
   prediction to `scorecard/`.

The agent has **no email/SMTP tool**. There is no path for autonomous publishing.
