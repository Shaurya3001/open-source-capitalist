---
name: post-mortem
description: Analyse a resolved prediction, extract a structured lesson, update the improvement log and calibration summary. Triggers on "/post-mortem <lesson_id>" or after resolve_prediction.py runs. This is the feedback signal of the RL loop — every resolution becomes a typed lesson that shapes future drafts.
---

# post-mortem — feedback loop stage

## Goal
Turn a resolved prediction into a typed lesson that improves every future post.
This is the RL signal: outcome → lesson → prompt adjustment → better calibration.

## Inputs
- `lesson_id` passed as argument (e.g. `L-2026-07-07-001`)
- `scorecard/improvement_log.json` — find the stub lesson to fill in
- `scorecard/predictions.json` — get the original prediction object
- `drafts/<post-date>/draft.md` — what was actually written and claimed
- `research/<post-date>/notes.md` + `sources.json` — what signals were available

## Steps

### 1. Reconstruct the call
Read the original prediction object. Understand:
- What exactly was predicted (the `prediction` field)
- What confidence was stated
- What kill_criteria were set
- What the consensus view (`prior`) was at the time

### 2. Read the research that backed it
Open `research/<post-date>/notes.md`. List every signal that was present at draft time.
Categorise each signal: was it weighted correctly? Over-weighted? Ignored?

### 3. Analyse the outcome
For a **HIT**:
- What signal or reasoning was most predictive?
- Was the confidence appropriate or too low (leaving calibration gains on the table)?
- Would the same reasoning work again, or was this a one-off?

For a **MISS**:
- What signal was present but ignored or under-weighted?
- What was over-weighted or misread?
- Was the miss a model failure (bad reasoning) or a data failure (missing source)?
- Would additional research sources have caught it?

For a **VOID** (kill_criteria triggered):
- Was the kill_criteria well-specified? Too broad? Too narrow?
- What does this teach about how to write future kill_criteria?

### 4. Tag the lesson
Add domain-specific tags beyond the base domain tag. Examples:
- `["macro", "fed", "rates", "90-day"]`
- `["vc", "deeptech", "series-b", "sector-ai"]`
- `["policy", "export-control", "semiconductor"]`

Tags drive the calibration-by-tag table — be specific so patterns emerge over ≥3 lessons.

### 5. Write the adjustment rule
One sentence, forward-looking, specific. Format:
> "When [condition], [adjust confidence by / avoid / require] [specific action]."

Examples:
- "When the yield curve inverts and the fed-rate prediction horizon is ≤90 days, cap confidence at 0.60."
- "When a private-round size comes only from press (no EDGAR Form D), hedge the figure and drop confidence to 0.55."
- "When policy angle involves bipartisan bill with >60 Senate votes cited, confidence in passage can go to 0.80."

Bad adjustment rules:
- "Be more careful with macro calls." (too vague)
- "Always check FRED." (already a pipeline requirement)

### 6. Assess confidence bias
- **over**: stated confidence >> actual hit rate for this type of call
- **under**: stated confidence << actual hit rate (leaving calibration on the table)
- **calibrated**: within ±0.10 of historical hit rate for similar calls

### 7. Update improvement_log.json
Fill ALL of these fields in the existing lesson stub:
- `what_worked`
- `what_failed`
- `signal_missed` (null if none)
- `confidence_bias`
- `adjustment_rule`
- `tags` (replace the base tags with the full specific set)

Do NOT change: `lesson_id`, `prediction_id`, `outcome`, `stated_confidence`,
`brier_contribution`, `date_resolved`, `domain`, `horizon_days`.

### 8. Recompute calibration_summary.md
Run: `python scripts/resolve_prediction.py` recomputes it automatically.
If running manually, call `recompute_calibration()` in the script, or regenerate
the markdown table by aggregating `improvement_log.json` by domain and tag.

## Kill switch
If the original research folder (`research/<date>/`) is missing, note this in
`what_failed` as "research notes unavailable — post-mortem is partial." Still
complete all other fields from the draft and prediction object alone.

## Output
Updated `scorecard/improvement_log.json` with all fields filled.
Updated `scorecard/calibration_summary.md` via the script.

The lesson is now live: the next run of ideate/draft/council will read it.
