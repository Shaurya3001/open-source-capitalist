# Council argument-QA rubric (stage 5)

The council receives `draft.final.md` + `claims-ledger.json`. It judges the
**argument**, never the conclusion. It is NOT the fact-checker. Reframe the draft as
an answer to: "Is this take honestly argued, sourced, original, and legally safe?"

Each reviewer scores 0–5 with line-level evidence:

| Dimension | Checks | Gate |
|---|---|---|
| Factual support | every `[Sn]/[Cn]` resolves to the ledger; no number unbound; nothing labeled fact that's actually opinion | **HARD — blocks** |
| Internal consistency | no claim contradicts another; opinion doesn't contradict a sourced fact; percentages/deltas recompute from cited values | **HARD — blocks** |
| Legal landmines | investment-advice framing, unhedged price target, defamation re: named entity, MNPI smell, missing disclaimer/COI | **HARD — any flag blocks** |
| Take strength / novelty | a real, non-consensus thesis vs. a rehash; states consensus + deviation | **BLOCKING below threshold → kill switch** |
| Voice fidelity | matches the voice skill checklist (no em-dashes, no "not just X but Y", no hype/preamble/recap) | soft — annotate + auto-fix in revise |

Output `council.json`: `{passed: bool, scores: {...}, blocking_flags: [...],
fixes: [...]}`. Hard-fail → revise (max 2 loops) → human queue marked
`council-flagged`. Low novelty → `no-post` (kill switch). Use default 5-Claude mode
daily; reserve cross-vendor mode for weekly flagships.
