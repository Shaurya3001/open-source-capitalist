---
name: fact-check
description: Build and verify the claims-ledger for a draft — Open Source Capitalist stage 3 and the re-check in stage 6. Triggers on "fact-check", "build the ledger", "verify claims". This is the FACT track; it is separate from the llm-council (which only checks the argument). Binds every number/name/date/quote to a live source via cite-or-cut.
---

# fact-check — the fact track (stage 3 / re-check in stage 6)

The council does NOT verify facts. This does. Every factual claim must bind to a
source fetched **this run**, not recalled from memory.

## Build the ledger
1. Read `research/<date>/notes.md` + `sources.json`.
2. Extract every prospective factual claim (numbers, names, dates, quotes,
   valuations, round sizes) into `drafts/<date>/claims-ledger.json`:
   ```json
   {"id":"C1","claim":"10Y yield 4.41% on 2026-06-06","type":"numeric",
    "source_url":"https://fred.stlouisfed.org/series/DGS10","retrieved":"2026-06-07",
    "raw_path":"research/2026-06-07/sources/fred_DGS10.json","status":"bound"}
   ```
3. **Cite-or-cut.** A claim with no live source → `status:"unbound"`. Unbound claims
   are either cut or demoted to clearly-hedged speculation ("if the rumored round is
   real…"). The pipeline cannot reach `queue` with any `unbound` claim.

## Verify (deterministic where possible)
- **Structured numeric** (FRED, stooq, EDGAR Form D): re-extract the value from
  `raw_path` and string-compare to the claim. Mismatch → flag `status:"mismatch"`.
- **Prose claims** ("Acme raised a Series B"): cannot be verified deterministically.
  Mark `status:"prose-trust"` and add to the gate's "needs human eyes" list. Be
  honest that this is the residual risk surface.

## Output
`claims-ledger.json` with every claim `bound` (and numeric ones `verified`), or the
run halts with the unbound/mismatch list. Prefer EDGAR Form D over scraped sources
for private rounds — it's machine-verifiable.
