# Git practices

- The pre-commit secret scan must pass before every commit.
- Commit message format: `<type>(<scope>): <subject>` — e.g.
  `feat(ideate): add anti-repeat coverage check`.
- One concern per commit. Never bundle a feature and a fix.
- Never commit anything under `secrets/`, `research/`, `drafts/`, or `queue/`
  (they are gitignored — working state, not source).
- `published/` and `scorecard/` ARE tracked — they are the public, auditable record.
- Branch naming: `feat/<stage>`, `fix/<short-desc>`, `chore/<desc>`.
