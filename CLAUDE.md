# Open Source Capitalist

An autonomous research-and-drafting pipeline that produces daily investment takes
(public + private markets) for a Substack published under Shaurya's real name.
Claude researches, forms falsifiable opinions, and drafts in his voice. A human
approves every post before it goes out. All takes are tracked on a public scorecard.

## The one rule that explains everything: two-track verification
- **Facts** are verified by *live primary-source retrieval*, bound into
  `claims-ledger.json`. Every number, name, date, and quote maps to a URL fetched
  **this run** — never recalled from model memory. **Cite-or-cut**: an unsourced
  factual claim is stripped or softened to hedged opinion.
- **Reasoning** is verified by the `llm-council` skill, scoped to **argument QA
  only** (logic, originality/non-slop, voice fidelity, legal landmines, and whether
  each claim resolves to the ledger). The council is **NOT** the fact-checker —
  five Claudes share blind spots and have no live data.

## The pipeline (resumable; one folder + state file per day)
`ideate → research → claims-ledger → draft(voice) → council(argument QA) → revise
→ compliance hooks → queue → HUMAN GATE → human-triggered send`

Stages through `queue` are autonomous. The gate and the send are human.
See `@rules/pipeline.md` for stage I/O contracts.

## Hard safety invariants (non-negotiable)
- **Agent cannot publish.** Substack email-to-publish *publishes immediately* — it
  does NOT create a draft. So the approval gate sits *before* the email, and the
  agent is architecturally unable to send. Sending is a separate human step
  requiring `--live` AND a matching approval token.
- **Held by default.** No approval token → nothing sends. A missed day = no post,
  never an unreviewed one. "No post today, here's why" is a valid outcome.
- **Guardrails live in hooks, not prose.** A pre-publish hook hard-fails on: missing
  disclaimer, any open claims-ledger flag, no approval token, or a scope-blocklist
  hit. See `@rules/compliance.md`.
- **Scope blocklist is a hard topic filter** — current consulting clients (NDA) and
  former VC/PE portfolio companies where Shaurya still holds non-public info — see
  `config/restricted-list.md`. Public sources only; no MNPI. (No employer comms policy
  to clear: he's an independent consultant, not a startup employee.)
- **Standing disclaimer + COI block** on every post, injected by `publish`, never
  hand-written, never omittable.

## Do's and don'ts
- Reuse the global `voice`, `llm-council`, `research`/`research-deep` skills — do not
  reimplement them. Project skills are thin wrappers.
- `voice` runs LAST on any text change, so compliance edits never get un-done.
- Never write a secret (Substack post email, SMTP creds) into a tracked file.
- Never claim a post "published" until the send receipt is confirmed.
- Before any new dependency or new external call: ask.

## Workflow orchestration
1. Plan mode for any 3+ step task → `tasks/todo.md`. Re-plan when stuck.
2. Use sub-agents (researcher, council-argument-reviewer) to keep context clean.
3. After ANY correction, add a line to `tasks/lessons.md`.
4. Never mark a stage done without showing its output artifact.

## Core principles
Simplicity first. Credibility is the whole asset — track misses honestly.
The scorecard, not the volume of takes, is the differentiator.

## Linked rules
- @rules/pipeline.md
- @rules/compliance.md
- @rules/planning.md
- @rules/git-practices.md
- @rules/session-persistence.md

## Adversarial framing
Lead with the strongest counterargument. Calibrated confidence only
(e.g. "7/10, risk is the prose-claim verification gap"). Never claim a draft is
sourced without showing the ledger binding.
