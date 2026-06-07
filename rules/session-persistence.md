# Session persistence

- At session start: read `tasks/lessons.md`, `tasks/todo.md`, and the last 50 lines
  of `tasks/progress.md`.
- At session end: update `tasks/todo.md` phase status, append actions to
  `tasks/progress.md`, add any corrections to `tasks/lessons.md`.
- Never leave a stage `in_progress` across sessions without a handoff note.
- A new session with stale context costs more than a 90-second re-read ritual.
