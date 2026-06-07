# Ideate prompt (stage 1)

Produce `angles.md` (5–8 candidates) then `brief.md` (the pick), or `no-post`.

For each candidate: one-line thesis, why-now (today's catalyst), format
(flagship|log), and which desk (public|private|bridge).

Hard rules:
- Exclude anything in `state/coverage.json` from the last ~14 days (no repeats).
- Screen every candidate against `config/restricted-list.md` — drop hits silently.
- Prefer angles that revisit an aging scorecard prediction; those are high-value.
- If nothing clears the novelty bar, return `decision: no-post` with a one-paragraph
  reason. Do not manufacture filler.

`brief.md` ends with an `[OWNER THESIS:]` line — Shaurya's conviction enters here.
