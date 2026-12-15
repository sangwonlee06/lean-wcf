# AI use log

## 2026-12-14 — project setup (unnumbered prompt)

- **Tool:** Claude Code (Claude desktop app, Code tab)
- **Model:** Claude Opus 5.5 (`claude-opus-5-5`)
- **Files changed:**
  - `CLAUDE.md` (created)
  - `logs/ai-use.md` (created)
- **Generated:** `CLAUDE.md` holds the project rules supplied by the project
  owner. Two first-person phrases ("Only I change them", "what needs my
  decision") were reworded to "the project owner" so the file reads correctly
  when an agent loads it. No other change in meaning. `git init` run (branch
  `main`). Committed afterwards at the owner's request as
  `P0: Project setup`.
- **Rules not followed:**
  - This prompt was not numbered, so it was committed as `P0` to keep the
    `P<n>: <summary>` format.
  - `docs/protocol.pdf`, which `CLAUDE.md` refers to, is not in the repository
    yet. It was not opened.
