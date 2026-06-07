---
name: plan
description: Plan a feature, pipeline stage, or investigation for Open Source Capitalist. Triggers on "plan", "let's plan", or any task with 3+ steps. Writes persistent tasks/todo.md, tasks/findings.md, tasks/progress.md that survive context resets.
---

# plan — the keystone skill

## When
Any task touching more than one pipeline stage or with 3+ steps. Plan before code.

## Steps
1. Restate the goal in one sentence.
2. Break into phases. Each phase gets a **concrete success criterion** — observable
   output, not "build X." e.g. "fact-check halts the run when a number mismatches
   its source file."
3. Write the plan to `tasks/todo.md` with checkboxes and phase status
   (`pending|in_progress|done`).
4. Log research/decisions to `tasks/findings.md`. Log session actions to
   `tasks/progress.md`.
5. Confirm the plan with Shaurya before writing code for anything non-trivial.
6. If the plan changes mid-flight, update `tasks/todo.md` the same turn.

## Success
A `tasks/todo.md` exists with phased checkboxes and per-phase success criteria, and
nothing is marked done without its output shown.
