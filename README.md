# 🎓 Claude Certified Developer – Professional (`CCDV-P`) Exam Prep

**Active Blueprint:** `v1.0` (Effective Nov 2026) · **Practice Bank:** **`312` items** · **Official Guide:** [CCDV-P v1.0 PDF](./official-guides/Claude_Certified_Developer-Professional_Exam_Guide.pdf)

A standalone Python 3.12+ preparation suite for **`CCDV-P`**, pairing production scenarios, cross-domain deep dives, OpenTelemetry (`OTel`)/Zero Data Retention (`ZDR`)/guardrail diagnostics, Jupyter labs, and timed simulations.

---

## 🧭 Start Here: Pick Your Track

| Your Goal | Start Here | Next Step |
|---|---|---|
| **⚡ Exam-Week Refresh** *(1–2 hours)* | [One-Doc Master Notes](./Refreshers/CCDV-P-One-Doc-Master-Notes.md) | [Exam-Distractors-and-Lookalikes.md](./Cheat-Sheets/Exam-Distractors-and-Lookalikes.md) → [Pre-Exam-Refresher.md](./Refreshers/Pre-Exam-Refresher.md) ([Printable PDF](./Refreshers/CCDV-P-Pre-Exam-Refresher-Printable.pdf)) |
| **🎯 Timed Practice** *(Production trade-offs & stamina)* | [Mock-Exam-7 (Full 70Q / 120m)](./Mock-Exams/Mock-Exam-7-Full-Length.md) | [Mock-Exam-1](./Mock-Exams/Mock-Exam-1.md)–[6](./Mock-Exams/Mock-Exam-6.md) → [Artifact Diagnostics `AD01`–`AD10`](./Artifact-Diagnostics/Diagnostics.md) |
| **📚 Full Guided Study** *(Deep production mastery)* | [LEARNING-ACTION-PLAN.md](./LEARNING-ACTION-PLAN.md) | Study top domains (`72%`): [D2 (20%)](./Domain-Study-Guides/D2-Production-Integration-Reliability.md) → [D1 (17%)](./Domain-Study-Guides/D1-Advanced-Agent-Architecture.md) → [D3 (12%)](./Domain-Study-Guides/D3-Observability-Production-Monitoring.md) → [D5 (12%)](./Domain-Study-Guides/D5-Evaluation-Engineering-QA.md) → [D7 (11%)](./Domain-Study-Guides/D7-Runtime-Guardrails-Security.md) |

- **Interactive Practice:** [Start Exam Simulator →](#simulator) to drill all `312` items timed or by domain (or run `python -m http.server 8001 --directory docs` locally; see [docs/README.md](./docs/README.md)).

---

## 📋 Exam at a Glance (`v1.0`, Nov 2026)

| Attribute | Verified Specification |
|---|---|
| **Items & Time** | **70 items** (`60` scored, `10` unscored pretest) in **120 minutes** (~1.7 min/item) |
| **Format** | Scenario-based multiple-choice and multiple-response (Pearson VUE OnVUE or test center) |
| **Passing Score** | **720** scaled (`100`–`1,000`) · Fee **`$175 USD`** · Valid **12 months** (free on-time renewal) |
| **Retake & Cancel** | **14 / 30 / 90 days** after fails (max 4/year) · **1h** OnVUE / **48h** test center |
| **Top 5 Domains (`72%`)** | `D2` Integration (`20%`) · `D1` Agents (`17%`) · `D3` Observability (`12%`) · `D5` Evals (`12%`) · `D7` Guardrails (`11%`) |
| **Remaining (`28%`)** | `D4` Debugging (`10%`) · `D8` Fleet Ops (`10%`) · `D6` Cost & Latency (`8%`) |

Full objective map: [Exam-Blueprint.md](./Exam-Blueprint.md) · Skill-by-skill coverage: [Coverage-Matrix.md](./Coverage-Matrix.md).

---

## 🧠 5 Builder Rules & 8 Memory Lines

1. **Isolate fault boundaries first** (`stop_reason`, `OTel` spans, retrieval, tools) before editing prompts.
2. **Enforce safety in code** (break the exfiltration triad and deduplicate mutations outside the model).
3. **Design for crash & cache invariants** (durable checkpoints + append delta turns).
4. **Route by cloud feature parity** (`Managed Agents`, `Files API`, `Skills`, `PTC` differ across `1P`/Bedrock/Vertex/Foundry).
5. **Calibrate before gating** (`κ >= 0.70`, swapped pairs, shadow mode, stratified audits).

| Domain | One-Line Memory Cue |
|---|---|
| **D1 Architecture (`17%`)** | Workflow when `90%+` fixed; hub-and-spoke isolated `[]` workers; durable checkpoints; `compact-2026-09-04`. |
| **D2 Integration (`20%`)** | Read `message_stop`; branch on `stop_reason`/error code; gateway idempotency; Hybrid RAG vs. Agentic Search. |
| **D3 Observability (`12%`)** | One `OTel` source (`anthropic>=2.14.0` or contrib); `NO_CONTENT` under `ZDR`; multi-window SLO burn-rate alerts. |
| **D4 Debugging (`10%`)** | Data -> Tool -> Harness -> Model; display conflicting figures side by side; outage traces -> regression evals. |
| **D5 Evals (`12%`)** | `pass^k` for automation; swap `(A,B)/(B,A)`; `κ >= 0.70`; stratified audits; `ragas>=0.4.0` `ascore()`. |
| **D6 Cost/Latency (`8%`)** | Immutable `Tools -> System -> Messages` cache; floors `512`/`1024`/`2048`/`4096`; Haiku `5.5` `>100K` cliff; `TTFT` vs. total. |
| **D7 Guardrails (`11%`)** | Break exfiltration triad deterministically (`PreToolUse`, allowlists, `HITL`); workload identity federation. |
| **D8 Fleet Ops (`10%`)** | `git --worktree` isolation; fresh-context shadow review; `managed-settings.json` (`deny > ask > allow`); `context: fork`. |

---

## 🗂️ Directory & Navigation Guide

| Folder / Area | What It Contains | Best Starting File |
|---|---|---|
| **[Domain-Study-Guides/](./Domain-Study-Guides/D2-Production-Integration-Reliability.md)** | `8` canonical study guides (`D1`–`D8`, `100%` weight). | [D2](./Domain-Study-Guides/D2-Production-Integration-Reliability.md) · [D1](./Domain-Study-Guides/D1-Advanced-Agent-Architecture.md) · [D3](./Domain-Study-Guides/D3-Observability-Production-Monitoring.md) · [D5](./Domain-Study-Guides/D5-Evaluation-Engineering-QA.md) · [D7](./Domain-Study-Guides/D7-Runtime-Guardrails-Security.md) · [D4](./Domain-Study-Guides/D4-Advanced-Debugging-Incident-Response.md) · [D8](./Domain-Study-Guides/D8-Agent-Fleet-Operations.md) · [D6](./Domain-Study-Guides/D6-Cost-Latency-Optimization.md) |
| **[Scenario-Bank/](./Scenario-Bank/Scenarios.md)** | `20` production case studies (`S01`–`S20`) + `8` cross-domain Deep-Dive guides. | [Scenarios.md](./Scenario-Bank/Scenarios.md) · [Reliability/MCP](./Scenario-Bank/Reliability-Cloud-Parity-MCP-Deep-Dive.md) · [Multi-Agent](./Scenario-Bank/Multi-Agent-Durable-Execution-Deep-Dive.md) · [Observability/ZDR](./Scenario-Bank/Observability-ZDR-SLO-Deep-Dive.md) |
| **[Artifact-Diagnostics/](./Artifact-Diagnostics/Diagnostics.md)** | `10` OTel, retry, judge, guardrail & git-worktree cases (`AD01`–`AD10`). | [Diagnostics.md](./Artifact-Diagnostics/Diagnostics.md) |
| **[Cheat-Sheets/](./Cheat-Sheets/Quick-Reference.md)** | Quick reference sheet + canonical look-alike distractor eliminator. | [Quick-Reference.md](./Cheat-Sheets/Quick-Reference.md) · [Exam-Distractors-and-Lookalikes.md](./Cheat-Sheets/Exam-Distractors-and-Lookalikes.md) |
| **[Refreshers/](./Refreshers/CCDV-P-One-Doc-Master-Notes.md)** | Single-doc master notes, 15–30 min rapid refresher, and printable HTML/PDF. | [One-Doc Master Notes](./Refreshers/CCDV-P-One-Doc-Master-Notes.md) · [Pre-Exam-Refresher.md](./Refreshers/Pre-Exam-Refresher.md) · [Printable HTML](./Refreshers/CCDV-P-Pre-Exam-Refresher-Printable.html) |
| **[Question-Bank/](./Question-Bank/Questions.md) & [Mock-Exams/](./Mock-Exams/Mock-Exam-7-Full-Length.md)** | `32` standalone items + `6` × 35-item sprints + `1` × 70-item full simulation (`312` total). | [Questions.md](./Question-Bank/Questions.md) · [Mock-1](./Mock-Exams/Mock-Exam-1.md)–[6](./Mock-Exams/Mock-Exam-6.md) · [Mock-7 (70Q)](./Mock-Exams/Mock-Exam-7-Full-Length.md) |
| **[Notebooks/](./Notebooks/README.md) & Labs** | `8` domain Jupyter notebooks (`$0` offline + Live API) + `cert_diagnostics.py` (`unittest`). | [Notebooks/README.md](./Notebooks/README.md) · [cert_diagnostics.py](./cert_diagnostics.py) · [Error-Notebook.md](./Error-Notebook.md) |
| **[docs/](./docs/README.md)** | Browser Study Wiki (`36` pages + per-page notes) & Timed Exam Simulator (`312` items). | [docs/README.md](./docs/README.md) |

---

## 🚀 Quick Start (Local Labs & Tests)

```powershell
# 1. Run diagnostics & build unit tests (Python 3.12+, stdlib unittest)
python -m unittest discover -s tests -t . -v

# 2. Validate links & required files
python scripts/validate_repo.py

# 3. Launch the interactive Study Wiki & Exam Simulator locally
python -m http.server 8001 --directory docs
```

---

## 📝 Notes & Maintenance
- **Agentic setup:** Rules in [AGENTS.md](./AGENTS.md), [GEMINI.md](./GEMINI.md), [CLAUDE.md](./CLAUDE.md), [SESSION-HANDOFF.md](./SESSION-HANDOFF.md), and [WORKLOG.md](./WORKLOG.md); templates in [TEMPLATES/](./TEMPLATES/); skills in [.agents/skills/](./.agents/skills/ccdvp-authoring/SKILL.md) and [.claude/skills/](./.claude/skills/ccdvp-authoring/SKILL.md); Claude Code subagents in `.claude/agents/`.
- **Attribution:** Official exam content, weights, and policies belong to Anthropic; verify any updates in Anthropic Partner Academy before booking your exam.
