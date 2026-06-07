---
name: scorecard
description: Log, resolve, and grade falsifiable predictions for Open Source Capitalist. Triggers on "scorecard", "grade my calls", "resolve predictions", or runs after publish. Maintains the public track record (hit rate + Brier/calibration) including misses — this is the credibility engine, not an afterthought.
---

# scorecard — the credibility engine

A machine has no P&L, so "Claude's take" is only credible if it is **falsifiable and
auditable**. Every flagship post ships a typed prediction; the scorecard grades them
honestly, misses included. A 55% hit rate tracked beats a 90% hit rate claimed.

## Log (after publish)
Extract the post's prediction into `scorecard/predictions.json`:
```json
{"id":"P-2026-06-07-1","claim":"...","domain":"public|private",
 "prior":"base rate + source","prediction":"ONE falsifiable proposition",
 "horizon":"2026-09-30","confidence":0.65,
 "kill_criteria":"what would make this wrong","resolution":"pending"}
```

## Resolve (scheduled)
For each prediction past its horizon, fetch the outcome from a primary source, set
`resolution` to `hit | miss | void`, and record the evidence URL.

## Grade
Recompute and regenerate `scorecard/scorecard.md`: overall + by-domain hit rate,
Brier score, and a calibration table (predicted confidence vs. realized frequency).
Surface misses prominently — hiding them is the one thing that destroys credibility.
`scorecard/` is committed and public; it is the portfolio artifact.
