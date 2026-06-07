# Open Source Capitalist

An autonomous research-and-drafting pipeline that produces daily investment takes
(public + private markets) for a Substack published under a real byline. Claude
researches, forms falsifiable opinions, drafts in the owner's voice, and a council of
agents stress-tests the *argument*. A human approves every post before it ships. Every
flagship take is logged to a public, self-grading scorecard — misses included.

The differentiator isn't the takes. It's the transparent, auditable machine that
produces and grades them, and a track record that doesn't hide its losses.

## How it works (two-track verification)
- **Facts** bind to live primary sources (`claims-ledger.json`, cite-or-cut). FRED,
  SEC EDGAR Form D, stooq/issuer IR, curated RSS. No fact from model memory.
- **Reasoning** is vetted by the `llm-council` skill (argument QA only — logic,
  originality, voice, legal). The council is *not* the fact-checker.

## Pipeline
`ideate → research → claims-ledger → draft(voice) → council → revise → queue →
HUMAN GATE → human-triggered send`. Resumable; one folder + state file per day.

## Safety invariants
- The agent **cannot publish** — it has no email tool. Sending is `scripts/send_post.py
  --live`, human-only, gated by a pre-publish hook.
- Substack email-to-post **publishes immediately** — the gate is *before* the email.
- Held by default. "No post today" is valid. Scope blocklist is a hard topic filter.

## Start here
Read `tasks/todo.md` — **Phase 0 first-run ritual** must be done before going public
(employer pre-clearance → fill blocklist + secrets → dry-run → empirically verify
your Substack behavior → two-week shadow mode). Doctrine lives in `CLAUDE.md`.

## Layout
```
CLAUDE.md  rules/  config/  prompts/  scripts/  orchestrator.py
.claude/{skills,hooks,agents,settings.json}
research/  drafts/  queue/        # working state (gitignored)
published/  scorecard/            # public, auditable record (tracked)
state/  secrets/  tasks/
```
