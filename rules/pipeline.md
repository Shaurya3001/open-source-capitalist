# Pipeline — stage I/O contracts

The pipeline is a **resumable state machine**. Each day gets a folder and a state
file (`state/run-<date>.json`) that records the current stage and pass/fail. Every
stage reads state first and skips completed work, so a crashed run resumes cleanly.

| # | Stage | Consumes | Produces | Skill |
|---|-------|----------|----------|-------|
| 0 | trigger | — | `state/run-<date>.json` | scheduler |
| 1 | ideate | `state/coverage.json` (anti-repeat, last ~14d), `scorecard/`, live "what moved today" | `queue/<date>/angles.md` then `brief.md` (1 public + 1 private, or a bridge) | `ideate` |
| 2 | research | `brief.md` | `research/<date>/notes.md` + `sources.json` (claim ↔ URL ↔ retrieved quote) | `research` / `research-deep` |
| 3 | claims-ledger | research notes | `drafts/<date>/claims-ledger.json` — every prospective fact bound to a source; unbindable claims flagged | `fact-check` |
| 4 | draft | ledger + thesis | `drafts/<date>/draft.md` (front-matter: title, subtitle, format=flagship\|log, tickers) | `voice` |
| 5 | council | draft + ledger | `drafts/<date>/council.json` (per-dim scores + blocking flags + fix list) | `llm-council` |
| 6 | revise | draft + council.json | `drafts/<date>/draft.final.md`; re-run fact-check on changed claims | `voice` (last) |
| 7 | queue | draft.final.md | append to `queue/pending.json`; notify owner | `ideate`/orchestrator |
| 8 | **human gate** | owner review | `drafts/<date>/APPROVED.token` (or rejection + reason) | human |
| 9 | send | approved final + token | email sent; move to `published/<date>/`; log prediction to scorecard | `publish` (`--live`) |

## Gating rules
- **Hard-fail council dimensions** (factual support, internal consistency, legal):
  any blocking flag → route back to stage 6 (max 2 loops), then to the human queue
  marked `council-flagged` — never silently dropped.
- **Soft dimensions** (take-strength/novelty, voice): low score annotates and feeds
  the revise prompt. Novelty below threshold is *blocking* — it triggers the kill
  switch ("no post today, here's why") rather than shipping filler.
- The council judges whether the take is honestly argued and sourced — **never the
  conclusion itself.** That is what keeps the opinion unfiltered.

## Formats
- **flagship** — a deep, thesis-driven take with a falsifiable prediction.
- **log** — a lightweight daily link-with-one-line-take. Lower stakes, clearly
  labeled, no named-entity factual accusations, no number without a source.
Daily cadence is satisfied by attention, not by forcing a flagship every day.
