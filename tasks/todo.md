# Open Source Capitalist — TODO

## Phase 0 — First-run ritual (DO THIS BEFORE ANYTHING GOES PUBLIC)
Each item has a success criterion. Do not skip.

- [ ] **0.1 Client-confidentiality / NDA review.** You're an independent GTM consultant
      (ex-VC/PE), not a startup employee — so there's NO employer comms policy to clear,
      and the "potentially project-killing" blocker from the design pass is gone. The
      residual check is lighter: list any current client or former VC/PE portfolio
      company you're under NDA about, so a take never leaks confidential info. *Success:
      `config/restricted-list.md` reflects your real client/NDA set (or is confirmed
      empty).*
- [ ] **0.2 Fill the scope blocklist.** Put real names in `config/restricted-list.md`
      (employer, competitors, customers, partners, NDA'd portfolio cos).
      *Success: zero `[PLACEHOLDER]` lines remain.*
- [ ] **0.3 Fill secrets.** Copy `secrets/.env.example` → `secrets/.env`, add the
      Substack post email + SMTP app password. *Success: `.env` exists, is gitignored,
      and the pre-commit secret scan blocks a test commit that contains it.*
- [ ] **0.4 Install the git pre-commit hook.** Point `core.hooksPath` at a hook that
      runs `.claude/hooks/pre_commit_secret_scan.py`. *Success: committing a file with
      a fake `@substack.com` address is blocked.*
- [ ] **0.5 Dry-run end-to-end.** Hand-write one draft + ledger for a test date, run
      `python scripts/send_post.py --date <date>` (no --live). *Success: an
      `outbox.eml` is produced and renders cleanly in an email client.*
- [ ] **0.6 EMPIRICALLY verify Substack behavior.** Send ONE real test post to your
      own publication and confirm whether it publishes live or lands as a draft.
      *Success: you know, for YOUR setup, exactly what the email does. Update
      `publish` SKILL + this todo with the finding.*
- [ ] **0.7 Two-week shadow mode.** Run the full pipeline daily with `dry_run:true`;
      grade every draft yourself; do NOT publish. *Success: 10+ drafts you'd have been
      comfortable shipping under your name, with the council + ledger catching the
      misses. Only then flip `dry_run:false`.*

## Phase 1 — Make the autonomous track real (after Phase 0)
- [ ] 1.1 `ideate`: live "what moved today" scan + anti-repeat works on real data.
      *Success: angles.md with 5 non-repeating, blocklist-clean candidates.*
- [ ] 1.2 `fact-check`: deterministic numeric re-extraction for FRED/stooq/EDGAR.
      *Success: a deliberately wrong number (4.41 vs 4.38) is flagged `mismatch`.*
- [ ] 1.3 `research` sub-agent wired to primary sources with saved raw files.
- [ ] 1.4 Council argument-QA returns a parseable `council.json` that gates queueing.

## Phase 2 — Scorecard loop
- [ ] 2.1 `scorecard` logs a prediction on publish and resolves it at horizon.
      *Success: one prediction goes pending → hit/miss with evidence; scorecard.md
      recomputes hit rate + Brier.*

## Notes
Held-by-default is the law. The agent has no email tool; only you can send.
