# GEMINI.md — Antigravity / Gemini Entry Point

Follow [AGENTS.md](./AGENTS.md) as the shared operating contract for this repository.

## Quick Start
1. Read [SESSION-HANDOFF.md](./SESSION-HANDOFF.md), [WORKLOG.md](./WORKLOG.md), and [Exam-Blueprint.md](./Exam-Blueprint.md) before making changes.
2. Load [.agents/skills/ccdvp-authoring/SKILL.md](./.agents/skills/ccdvp-authoring/SKILL.md) when authoring or revising study guides, scenarios, questions, mock exams, or Python diagnostics.
3. Follow the format templates in [TEMPLATES/](./TEMPLATES/).

## Delegation Rules
- **Read-only checks & reviews:** Use the built-in `research` subagent or `define_subagent` with `EnableWriteTools: false`.
- **Scoped edits:** Assign single-file ownership when invoking writer subagents (`EnableWriteTools: true`).
- **Verify before finishing:** Run `python -m unittest discover -s tests -t . -v` and `python scripts/validate_repo.py`.
