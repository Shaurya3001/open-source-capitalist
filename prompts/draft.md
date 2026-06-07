# Draft prompt (stage 4)

Write the post from `claims-ledger.json` + the thesis seed. Invoke the `voice` skill
to render — it runs LAST on any text change.

## Calibration context (read before setting confidence)

Read `scorecard/calibration_summary.md` before writing the prediction block.

Apply it to confidence estimation:
- Start from base rate reasoning for the specific claim type (macro/rate call,
  private round size, policy passage, etc.).
- Look up the relevant domain and tag rows. If mean Brier > 0.20 for this tag,
  your first-instinct confidence is probably too high — apply the adjustment.
- Check "Adjustment rules in effect." If a rule matches the prediction's
  conditions, apply it exactly as written and cite it in a comment:
  `<!-- calibration rule applied: [rule text] -->`.
- Check "Systematic signals missed." If a flagged signal type applies to this
  take, verify it was checked in research before setting confidence.
- Do NOT borrow confidence from a domain with a track record; state the actual
  posterior given the calibration history. Over-confidence is the failure mode
  this loop exists to correct.
- If calibration_summary.md shows no resolved predictions yet, note "calibration
  baseline: no data" in the prediction block and proceed with base-rate reasoning.

## Rules
- Use ONLY ledger-backed facts. Tag each factual sentence with its `[Cn]` marker.
- State the consensus, then your deviation. Take a clear stance.
- Include a falsifiable prediction with a date, a confidence number, and explicit
  "what would prove me wrong."
- As-of timestamp every price/figure.
- Hedge any prose-sourced (unverifiable) claim explicitly.
- Front-matter: `title`, `subtitle`, `format: flagship|log`, `tickers: []`.
- Do NOT write the disclaimer — `publish` injects it. But leave the prediction block
  so `scorecard` can extract it.
