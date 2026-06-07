# Lessons

## Format
Each entry: `[CATEGORY] Pattern — Rule`

## Entries (seeded from the design council)
- [VERIFICATION] An all-Claude council shares blind spots — rule: never use the
  council to fact-check; facts bind to live primary sources, council checks argument.
- [SAFETY] Substack email-to-post publishes immediately, not as a draft — rule: the
  human gate sits before the email; the agent has no send capability.
- [SCOPE] A daily forced post manufactures slop the council can't catch — rule:
  "no post today" is valid; novelty is a blocking score.
- [LEGAL] Named-entity factual claims are a defamation/securities surface — rule:
  cite-or-cut, scope blocklist, disclaimer, public-sources-only, no MNPI.
- [CREDIBILITY] Confident machine takes erode trust with a finance audience — rule:
  ship falsifiable predictions and a public scorecard that shows misses.
- [VERIFICATION] The citation hook proves a source exists, not that the number is in
  it — rule: deterministic re-extraction for structured data; flag prose claims for
  human eyes at the gate.
- [CONTEXT] The design pass assumed Shaurya was employed at a cyber startup and made
  "employer pre-clearance" the top blocker — he's actually an independent GTM consultant
  (ex-VC), cyber role ended 2022 — rule: the live confidentiality risk is client/NDA,
  not an employer comms policy; this project is also an AI-portfolio artifact.
- [VOICE] Draft shipped with em dashes and "X, not Y" mirrors despite the voice skill
  explicitly banning both — violations found: "human, not malicious", "Claude — an AI —",
  "argument — logic...", "(not 'I'm bullish')", "action — tariffs..." — rule: before
  finalising ANY draft, run a dedicated pass scanning only for (a) em dashes and
  (b) second-clause-mirrors-first-clause constructions; do not trust the general write
  pass to catch them.
- [FRAMING] Used first-person "I" throughout drafts — the newsletter is Claude's;
  Shaurya is the human approver and performance tracker, not the author. Rule: always
  write about the human gate in third person ("Shaurya reads / approves / runs").
  The byline "— Shaurya" and the sign-off are fine; in-body references to the human
  role use his name.
- [VOICE] Post-2 draft had 8 em dashes despite the fix in post-1 — pattern: em dashes
  reappear most often at clause joins ("X — Y" to connect a setup to its consequence)
  and in definition lists ("**term** — meaning"). Fix: always use a period or colon
  at clause joins; use "**term:**" colon style in definition lists. Run a final
  grep for " — " (space-dash-dash-space) before handing any draft for review.
