# Ideate prompt (stage 1)

Produce `angles.md` (5–8 candidates) then `brief.md` (the pick), or `no-post`.

For each candidate: one-line thesis, why-now (today's catalyst), format
(flagship|log), and which desk (public|private|bridge).

## Calibration context (read before scoring candidates)

Read `scorecard/calibration_summary.md` before producing angles.

Apply the contents as prior adjustments:
- **Adjustment rules in effect**: apply each one-sentence rule to any candidate
  that matches the described condition. Flag the rule in the candidate's notes.
- **Known confidence biases by domain/tag**: if a candidate falls into a domain or
  tag cluster where mean Brier > 0.20, lower the proposed confidence by one notch
  and note why. If mean Brier < 0.05, you may raise confidence slightly.
- **Systematic signals missed**: if a repeatedly-missed signal type (e.g. "Form D
  not checked") is relevant to a candidate, note it so research knows to look.
- **Low n** (< 3): insufficient data — apply no adjustment, note "no calibration
  data for this tag yet."

If calibration_summary.md shows no resolved predictions yet, proceed normally —
note "calibration baseline: no data" in angles.md.

## Hard rules
- Exclude anything in `state/coverage.json` from the last ~14 days (no repeats).
- Screen every candidate against `config/restricted-list.md` — drop hits silently.
- Prefer angles that revisit an aging scorecard prediction; those are high-value.
- Prefer candidates in domains/tags where calibration is solid over those where
  the track record is thin or biased — all else being equal.
- If nothing clears the novelty bar, return `decision: no-post` with a one-paragraph
  reason. Do not manufacture filler.

`brief.md` ends with an `[OWNER THESIS:]` line — Shaurya's conviction enters here.
