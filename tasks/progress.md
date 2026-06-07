# Progress log

## 2026-06-08
- Wrote Post 1 (inaugural introduction): `drafts/2026-06-07/draft.md`
- Added Policy desk to `config/desks.md` and memes policy to `config/editorial.md`
- Generated Gru's Plan meme via `scripts/make_gru_meme.py` (Pillow + imgflip template)
- Wrote Post 2 (architecture deep dive): `drafts/2026-06-08/draft.md`
- Generated three Post 2 visuals via `scripts/make_post2_visuals.py`:
  `diagram_pipeline.png`, `diagram_prediction.png`, `chart_brier.png`
- Fixed voice violations in both drafts (em dashes ×11 total, "X not Y" mirrors,
  first-person "I" replaced with "Shaurya/He")
- Added Anthropic API key patterns to `.claude/hooks/pre_commit_secret_scan.py`
- Built Phase 3 RL feedback loop (complete):
  - `scripts/resolve_prediction.py` (resolve + Brier + lesson scaffold + calibration recompute)
  - `scorecard/improvement_log.json` (typed lesson schema)
  - `scorecard/calibration_summary.md` (auto-generated, prompt-injected)
  - `.claude/skills/post-mortem/SKILL.md` (qualitative lesson completion skill)
  - `prompts/ideate.md` — calibration injection (angle scoring + adjustment rules)
  - `prompts/draft.md` — calibration injection (confidence estimation)
  - `prompts/council-argument-rubric.md` — calibration honesty dimension (soft gate)
- Updated `tasks/lessons.md` with [FRAMING] and [VOICE] lessons
- Status: Phase 3 complete. Remaining open items: Phase 0 (fill secrets, restricted-list,
  empirical Substack check), Phase 1 (live ideate + fact-check), Phase 2 (first real prediction).

## 2026-06-07
- Scaffolded the project via /code-setup from a 5-member llm-council design pass.
- Created: CLAUDE.md + rules (pipeline, compliance, planning, git, session); project
  skills (ideate, fact-check, publish, scorecard, plan); hooks (pre_publish_gate,
  pre_commit_secret_scan, citation_binding_check); config (editorial, desks,
  restricted-list, publishing, schedule); prompts; sub-agents (researcher,
  council-argument-reviewer, publisher); orchestrator.py + scripts (send_post,
  render_html); scorecard + state seeds; .gitignore; secrets/.env.example.
- Corrected context: Shaurya is an independent GTM consultant (ex-VC), not a startup
  employee — cyber role was 2022. Reframed blocklist to client/NDA; "employer
  pre-clearance" blocker dropped. Project now positioned as an AI-portfolio piece.
- Made the repo PUBLIC: git init, MIT LICENSE, secret-scan wired as an enforced
  git pre-commit hook (verified it blocks a real secret), initial commit pushed to
  https://github.com/Shaurya3001/open-source-capitalist (45 files, no secrets tracked).
- Status: structure complete + public. Next = Phase 0 (client/NDA review → fill
  secrets → dry-run → empirical Substack check → 2-week shadow mode).
- Nothing can publish: agent has no email tool; held-by-default; send is human-only.
