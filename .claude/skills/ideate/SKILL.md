---
name: ideate
description: Pick today's angle(s) for Open Source Capitalist. Triggers on "ideate", "what should I write today", or as pipeline stage 1. Scans live "what moved today", excludes recent coverage, and revisits aging scorecard calls. May return "no post today" — that is a valid, expected outcome.
---

# ideate — stage 1

Goal: produce ONE committed angle (or one public + one private, or a bridge), or an
honest "no post today, here's why."

## Steps
1. Read `state/coverage.json` (titles/theses/tickers from the last ~14 days) — do NOT
   repeat. Read `scorecard/predictions.json` for calls aging toward their horizon
   (revisiting your own resolved/resolving calls is high-value content).
2. Scan live "what moved today" with WebSearch (markets, macro prints, notable
   funding rounds). Capture candidate catalysts.
3. Screen every candidate against `config/restricted-list.md`. Drop blocklist hits
   immediately — no exceptions.
4. Write `queue/<date>/angles.md`: 5–8 candidate angles, each a one-line thesis +
   why-now + format (flagship | log).
5. Pick. Write `queue/<date>/brief.md`: the chosen angle(s) framed as a research
   question, plus a one-sentence thesis seed. **The thesis seed is where Shaurya's
   conviction enters — leave a `[OWNER THESIS:]` line for him to fill or confirm.**

## Kill switch
If nothing clears the novelty/significance bar, write `brief.md` with
`decision: no-post` and a one-paragraph reason, set `state/run-<date>.json` to
`halted-no-post`, and stop. Do not manufacture a flagship to fill the day.

## Hand-off
Next stage = `research` against `brief.md`.
