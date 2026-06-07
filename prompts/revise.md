# Revise prompt (stage 6)

Apply `council.json` fixes to produce `draft.final.md`.

- Address every blocking flag (factual, consistency, legal) — these are non-negotiable.
- Apply voice fixes via the `voice` skill (runs LAST).
- If any claim text changed, re-run `fact-check` on the changed claims; an edit can
  break a binding.
- Max 2 revise loops. If still failing after 2, route to the human queue marked
  `council-flagged` — never silently drop or force through.
