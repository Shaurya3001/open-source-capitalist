# Progress log

## 2026-06-07
- Scaffolded the project via /code-setup from a 5-member llm-council design pass.
- Created: CLAUDE.md + rules (pipeline, compliance, planning, git, session); project
  skills (ideate, fact-check, publish, scorecard, plan); hooks (pre_publish_gate,
  pre_commit_secret_scan, citation_binding_check); config (editorial, desks,
  restricted-list, publishing, schedule); prompts; sub-agents (researcher,
  council-argument-reviewer, publisher); orchestrator.py + scripts (send_post,
  render_html); scorecard + state seeds; .gitignore; secrets/.env.example.
- Status: structure complete. Next = Phase 0 first-run ritual (employer clearance →
  fill blocklist + secrets → dry-run → empirical Substack check → 2-week shadow mode).
- Nothing can publish: agent has no email tool; held-by-default; send is human-only.
