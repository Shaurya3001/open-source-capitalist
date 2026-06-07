# Council argument-QA rubric (stage 5)

The council receives `draft.final.md` + `claims-ledger.json`. It judges the
**argument**, never the conclusion. It is NOT the fact-checker. Reframe the draft as
an answer to: "Is this take honestly argued, sourced, original, and legally safe?"

## Calibration context (read before scoring)

Each council reviewer must read `scorecard/calibration_summary.md` before scoring.

Use it to assess one specific question: **is the stated confidence calibrated?**
- Compare the draft's confidence number against the relevant domain/tag mean Brier.
- If the draft states a confidence that is inconsistent with the track record for
  that tag (e.g. 0.80 when the tag's mean Brier implies 0.55 is the historical
  hit zone), flag it in the calibration dimension.
- Check whether the applicable "Adjustment rules in effect" were applied in the
  draft. If a matching rule exists and was not applied, flag it.
- This is an argument check, not a fact check. The council is not judging whether
  the call is right — it is judging whether the confidence is honestly set given
  the disclosed track record.

## Scoring dimensions (0–5 per reviewer, with line-level evidence)

| Dimension | Checks | Gate |
|---|---|---|
| Factual support | every `[Sn]/[Cn]` resolves to the ledger; no number unbound; nothing labeled fact that's actually opinion | **HARD — blocks** |
| Internal consistency | no claim contradicts another; opinion doesn't contradict a sourced fact; percentages/deltas recompute from cited values | **HARD — blocks** |
| Legal landmines | investment-advice framing, unhedged price target, defamation re: named entity, MNPI smell, missing disclaimer/COI | **HARD — any flag blocks** |
| Take strength / novelty | a real, non-consensus thesis vs. a rehash; states consensus + deviation | **BLOCKING below threshold → kill switch** |
| **Calibration honesty** | stated confidence matches historical Brier for this tag/domain; applicable adjustment rules are applied; if no track record, base-rate reasoning is shown | **soft — flag + revise; do NOT auto-kill** |
| Voice fidelity | matches the voice skill checklist (no em-dashes, no "not just X but Y", no hype/preamble/recap) | soft — annotate + auto-fix in revise |

### Calibration honesty: scoring guide
- **5**: confidence is consistent with track record; any relevant adjustment rule is
  cited; or "no data" baseline is explicitly noted.
- **3–4**: minor over/under-confidence (±0.10) relative to track record; no rule
  applied but the deviation is small.
- **1–2**: material over-confidence (>0.15 above track record for this tag); a
  clearly applicable adjustment rule is ignored; or confidence stated as a round
  number with no reasoning.
- **0**: confidence is fabricated (no track record, no base-rate reasoning, no
  acknowledgment of uncertainty).

## Output

`council.json`: `{passed: bool, scores: {...}, blocking_flags: [...], fixes: [...]}`.

Hard-fail → revise (max 2 loops) → human queue marked `council-flagged`.
Low novelty → `no-post` (kill switch).
Calibration flag → revise with specific instruction to re-read calibration_summary.md
and apply the relevant adjustment rule.

Use default 5-Claude mode daily; reserve cross-vendor mode for weekly flagships.
