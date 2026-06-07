# Draft prompt (stage 4)

Write the post from `claims-ledger.json` + the thesis seed. Invoke the `voice` skill
to render — it runs LAST on any text change.

Rules:
- Use ONLY ledger-backed facts. Tag each factual sentence with its `[Cn]` marker.
- State the consensus, then your deviation. Take a clear stance.
- Include a falsifiable prediction with a date, a confidence number, and explicit
  "what would prove me wrong."
- As-of timestamp every price/figure.
- Hedge any prose-sourced (unverifiable) claim explicitly.
- Front-matter: `title`, `subtitle`, `format: flagship|log`, `tickers: []`.
- Do NOT write the disclaimer — `publish` injects it. But leave the prediction block
  so `scorecard` can extract it.
