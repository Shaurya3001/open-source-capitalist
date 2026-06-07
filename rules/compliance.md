# Compliance — enforced, not advisory

These are enforced by hooks (`.claude/hooks/`), because prose in CLAUDE.md is
advisory and the model drifts. A hook does not.

## Pre-publish gate (`pre_publish_gate.py`) — hard-fails the send if ANY of:
1. The standing disclaimer + COI block is missing from the post body.
2. The `claims-ledger.json` has any open/unbound flag (cite-or-cut not satisfied).
3. There is no matching `APPROVED.token` for this date.
4. The draft hits the scope blocklist (`config/restricted-list.md`).
5. `--live` was not explicitly passed by a human.

## Pre-commit secret scan (`pre_commit_secret_scan.py`)
Blocks any commit whose diff contains the Substack post email, SMTP creds, or the
contents of `secrets/.env`.

## Citation-binding check (`citation_binding_check.py`)
On any write to a draft: every inline `[Sn]` marker must resolve to a source in the
ledger, and every numeric claim must trace to a `sources.json` entry.
**Known gap (be honest):** this proves a source *exists* and a number *is bound* —
it does NOT prove the cited number actually appears in the source or is represented
faithfully. Structured numeric claims (FRED/stooq/EDGAR) get deterministic
re-extraction in `fact-check`; **prose claims (e.g. "Acme raised a Series B") remain
trust-the-model and must be flagged for explicit human attention at the gate.**

## Standing rules
- **Public sources only. No MNPI.** Research never uses non-public information.
- **Scope blocklist** = current consulting clients (NDA), former VC/PE portfolio
  companies Shaurya still holds non-public info on, and anything else under a surviving
  NDA. Hard topic filter, not a footnote. (He's an independent consultant — no
  employer comms policy applies.)
- **Disclaimer text** lives in `config/publishing.json` and is injected by `publish`.
- **Holdings disclosure** is mandatory whenever a named security is discussed.
- A statement of *opinion* about a named entity is allowed; a statement of *fact*
  must be sourced or it does not ship (defamation surface).
