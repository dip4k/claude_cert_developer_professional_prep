# 🎓 Claude Certified Developer – Professional (`CCDV-P`)

> **Pass the `CCDV-P` (`v1.0`) exam with zero local setup.** Read all `36` study pages, explore production case studies, and drill **`312` exam-style questions** in the live **Study Wiki & Exam Simulator** on GitHub Pages.

[![Open Study Wiki](https://img.shields.io/badge/Live_Study_Wiki-36_Pages-2563eb?style=for-the-badge)](https://dip4k.github.io/claude_cert_developer_professional_prep/)
[![Launch Exam Simulator](https://img.shields.io/badge/Exam_Simulator-312_Questions-059669?style=for-the-badge)](https://dip4k.github.io/claude_cert_developer_professional_prep/#simulator)
[![Blueprint v1.0](https://img.shields.io/badge/Blueprint-v1.0_(Nov_2026)-6d28d9?style=for-the-badge)](https://dip4k.github.io/claude_cert_developer_professional_prep/#wiki/Exam-Blueprint.md)

**Active Blueprint:** `v1.0` (Effective Nov 2026) · **Official Guide:** [CCDV-P v1.0 PDF](./official-guides/Claude_Certified_Developer-Professional_Exam_Guide.pdf)

A standalone Python 3.12+ preparation suite for **`CCDV-P`**, pairing production scenarios, cross-domain deep dives, OpenTelemetry (`OTel`) / Zero Data Retention (`ZDR`) / guardrail diagnostics, Jupyter labs, and timed simulations.

---

## 🌐 Study Online via GitHub Pages (Recommended)

You do **not** need to clone this repository or read raw Markdown files one by one on GitHub. Everything in this repository is published as an interactive web app:

- **📚 [Open the Interactive Study Wiki](https://dip4k.github.io/claude_cert_developer_professional_prep/)** — Browse all `36` pages, interactive Mermaid diagrams, full-text search (`Ctrl+K` or `/`), reading progress tracking, and per-page **`📝 My Notes`** saved in your browser.
- **📝 [Launch the 312-Item Exam Simulator](https://dip4k.github.io/claude_cert_developer_professional_prep/#simulator)** — Practice in **Timed Exam Mode** (`70` questions in `120` minutes, `720` scaled passing score) or **Study / Practice Mode** with instant checking, full rationales, and domain drills.
- **📘 [Jump Straight to One-Doc Master Notes](https://dip4k.github.io/claude_cert_developer_professional_prep/#wiki/Refreshers%2FCCDV-P-One-Doc-Master-Notes.md)** — Want one single plain-English summary covering all `8` domains? Start here.

---

## 🧭 Start Here: Choose Your Path in 10 Seconds

| If you have... | Start with | Then do this |
|---|---|---|
| **⚡ 1–2 Hours** *(Exam-week refresh)* | [One-Doc Master Notes (Wiki)](https://dip4k.github.io/claude_cert_developer_professional_prep/#wiki/Refreshers%2FCCDV-P-One-Doc-Master-Notes.md) | Review [Exam Distractors (Wiki)](https://dip4k.github.io/claude_cert_developer_professional_prep/#wiki/Cheat-Sheets%2FExam-Distractors-and-Lookalikes.md) → [Pre-Exam Refresher (Wiki)](https://dip4k.github.io/claude_cert_developer_professional_prep/#wiki/Refreshers%2FPre-Exam-Refresher.md) ([Printable PDF](./Refreshers/CCDV-P-Pre-Exam-Refresher-Printable.pdf)) |
| **🎯 A Few Days** *(Production trade-offs & stamina)* | [Exam Simulator (`312` items)](https://dip4k.github.io/claude_cert_developer_professional_prep/#simulator) | Sit `Mock-Exam-7` (`70Q / 120m`) and `Mock-Exam-1`–`6` → Debug [Diagnostics `AD01`–`AD10` (Wiki)](https://dip4k.github.io/claude_cert_developer_professional_prep/#wiki/Artifact-Diagnostics%2FDiagnostics.md) |
| **📚 1–2 Weeks** *(Deep production mastery)* | [Learning Action Plan (Wiki)](https://dip4k.github.io/claude_cert_developer_professional_prep/#wiki/LEARNING-ACTION-PLAN.md) | Study top domains (`72%` of score): [D2 (20%)](https://dip4k.github.io/claude_cert_developer_professional_prep/#wiki/Domain-Study-Guides%2FD2-Production-Integration-Reliability.md) → [D1 (17%)](https://dip4k.github.io/claude_cert_developer_professional_prep/#wiki/Domain-Study-Guides%2FD1-Advanced-Agent-Architecture.md) → [D3 (12%)](https://dip4k.github.io/claude_cert_developer_professional_prep/#wiki/Domain-Study-Guides%2FD3-Observability-Production-Monitoring.md) → [D5 (12%)](https://dip4k.github.io/claude_cert_developer_professional_prep/#wiki/Domain-Study-Guides%2FD5-Evaluation-Engineering-QA.md) → [D7 (11%)](https://dip4k.github.io/claude_cert_developer_professional_prep/#wiki/Domain-Study-Guides%2FD7-Runtime-Guardrails-Security.md) |

---

## 📋 Exam at a Glance (`v1.0`, Nov 2026)

| Exam Detail | Verified Specification |
|---|---|
| **Questions & Time** | **70 items** (`60` scored, `10` unscored pretest) in **120 minutes** (~1.7 min/item) |
| **Format** | Scenario-based multiple-choice and multiple-response (Pearson VUE OnVUE or test center) |
| **Passing Score & Fee** | **720** scaled score (`100`–`1,000`) · **`$175 USD`** · Valid **12 months** (free on-time renewal) |
| **Retake & Cancel** | **14 / 30 / 90 days** after fails (max 4/year) · **1h** OnVUE / **48h** test center |
| **Top 5 Domains (`72%`)** | `D2` Integration (`20%`) · `D1` Agents (`17%`) · `D3` Observability (`12%`) · `D5` Evals (`12%`) · `D7` Guardrails (`11%`) |
| **Remaining Domains (`28%`)** | `D4` Debugging (`10%`) · `D8` Fleet Ops (`10%`) · `D6` Cost & Latency (`8%`) |

Full objective map: [Exam Blueprint (Wiki)](https://dip4k.github.io/claude_cert_developer_professional_prep/#wiki/Exam-Blueprint.md) · Skill-by-skill coverage: [Coverage Matrix (Wiki)](https://dip4k.github.io/claude_cert_developer_professional_prep/#wiki/Coverage-Matrix.md).

---

## 🧠 5 Builder Rules & 8 One-Line Memory Cues

1. **Isolate fault boundaries first** (`stop_reason`, `OTel` spans, retrieval, tools) before editing prompts.
2. **Enforce safety in code** (break the exfiltration triad and deduplicate mutations outside the model).
3. **Design for crash and cache invariants** (durable checkpoints + append delta turns).
4. **Route by cloud feature parity** (`Managed Agents`, `Files API`, `Skills`, Programmatic Tool Calling (`PTC`) differ across First-Party (`1P`), Amazon Bedrock, Google Vertex AI, and Microsoft Foundry).
5. **Calibrate before gating** (`κ >= 0.70`, swapped pairs, shadow mode, stratified audits).

| Domain | Weight | One-Line Memory Cue |
|---|---:|---|
| **D1 Architecture** | `17%` | Workflow when `90%+` fixed; hub-and-spoke isolated `[]` workers; durable checkpoints; `compact-2026-09-04`. |
| **D2 Integration** | `20%` | Read `message_stop`; branch on `stop_reason` or error code; gateway idempotency; Hybrid RAG vs. Agentic Search. |
| **D3 Observability** | `12%` | One `OTel` source (`anthropic>=2.14.0` or contrib); `NO_CONTENT` under `ZDR`; multi-window Service Level Objective (`SLO`) burn-rate alerts. |
| **D4 Debugging** | `10%` | Data → Tool → Harness → Model; display conflicting figures side by side; outage traces → regression evals. |
| **D5 Evals** | `12%` | `pass^k` for automation; swap `(A,B)/(B,A)`; `κ >= 0.70`; stratified audits; `ragas>=0.4.0` `ascore()`. |
| **D6 Cost & Latency** | `8%` | Immutable `Tools -> System -> Messages` cache; floors `512`/`1024`/`2048`/`4096`; Haiku `5.5` `>100K` cliff; Time to First Token (`TTFT`) vs. total. |
| **D7 Guardrails** | `11%` | Break exfiltration triad deterministically (`PreToolUse`, allowlists, Human-in-the-Loop (`HITL`)); workload identity federation. |
| **D8 Fleet Ops** | `10%` | `git --worktree` isolation; fresh-context shadow review; `managed-settings.json` (`deny > ask > allow`); `context: fork`. |

---

## 🗂️ Study Wiki & Repository Map

| Area | What You Get | Quick Links |
|---|---|---|
| **Domain Study Guides (`D1`–`D8`)** | `8` canonical study guides (`D1`–`D8`, `100%` weight, opens in **Study Wiki**). | [D2](https://dip4k.github.io/claude_cert_developer_professional_prep/#wiki/Domain-Study-Guides%2FD2-Production-Integration-Reliability.md) · [D1](https://dip4k.github.io/claude_cert_developer_professional_prep/#wiki/Domain-Study-Guides%2FD1-Advanced-Agent-Architecture.md) · [D3](https://dip4k.github.io/claude_cert_developer_professional_prep/#wiki/Domain-Study-Guides%2FD3-Observability-Production-Monitoring.md) · [D5](https://dip4k.github.io/claude_cert_developer_professional_prep/#wiki/Domain-Study-Guides%2FD5-Evaluation-Engineering-QA.md) · [D7](https://dip4k.github.io/claude_cert_developer_professional_prep/#wiki/Domain-Study-Guides%2FD7-Runtime-Guardrails-Security.md) · [D4](https://dip4k.github.io/claude_cert_developer_professional_prep/#wiki/Domain-Study-Guides%2FD4-Advanced-Debugging-Incident-Response.md) · [D8](https://dip4k.github.io/claude_cert_developer_professional_prep/#wiki/Domain-Study-Guides%2FD8-Agent-Fleet-Operations.md) · [D6](https://dip4k.github.io/claude_cert_developer_professional_prep/#wiki/Domain-Study-Guides%2FD6-Cost-Latency-Optimization.md) |
| **Scenario Bank & Deep Dives** | `20` production case studies (`S01`–`S20`) + `8` cross-domain Deep-Dive guides. | [Scenarios (Wiki)](https://dip4k.github.io/claude_cert_developer_professional_prep/#wiki/Scenario-Bank%2FScenarios.md) · [Reliability/MCP (Wiki)](https://dip4k.github.io/claude_cert_developer_professional_prep/#wiki/Scenario-Bank%2FReliability-Cloud-Parity-MCP-Deep-Dive.md) · [Multi-Agent (Wiki)](https://dip4k.github.io/claude_cert_developer_professional_prep/#wiki/Scenario-Bank%2FMulti-Agent-Durable-Execution-Deep-Dive.md) · [Observability/ZDR (Wiki)](https://dip4k.github.io/claude_cert_developer_professional_prep/#wiki/Scenario-Bank%2FObservability-ZDR-SLO-Deep-Dive.md) |
| **Artifact Diagnostics (`AD01`–`AD10`)** | `10` OTel, retry, judge, guardrail & git-worktree diagnostic cases. | [Diagnostics (Wiki)](https://dip4k.github.io/claude_cert_developer_professional_prep/#wiki/Artifact-Diagnostics%2FDiagnostics.md) |
| **Cheat Sheets & Refreshers** | One-doc master notes, quick reference, distractor eliminator, and printable sheets. | [One-Doc Master Notes (Wiki)](https://dip4k.github.io/claude_cert_developer_professional_prep/#wiki/Refreshers%2FCCDV-P-One-Doc-Master-Notes.md) · [Quick Reference (Wiki)](https://dip4k.github.io/claude_cert_developer_professional_prep/#wiki/Cheat-Sheets%2FQuick-Reference.md) · [Distractors (Wiki)](https://dip4k.github.io/claude_cert_developer_professional_prep/#wiki/Cheat-Sheets%2FExam-Distractors-and-Lookalikes.md) · [Pre-Exam Refresher (Wiki)](https://dip4k.github.io/claude_cert_developer_professional_prep/#wiki/Refreshers%2FPre-Exam-Refresher.md) |
| **Question Bank & Mock Exams (`312`)** | `32` standalone items + `6` × 35-item sprints + `1` × 70-item full simulation. | [Open Exam Simulator](https://dip4k.github.io/claude_cert_developer_professional_prep/#simulator) · [Questions.md](./Question-Bank/Questions.md) · [Mock-7.md](./Mock-Exams/Mock-Exam-7-Full-Length.md) |
| **Notebooks & Source Docs** | `8` domain Jupyter notebooks (`$0` offline + Live API), `cert_diagnostics.py`, and simulator docs. | [Notebooks (Wiki)](https://dip4k.github.io/claude_cert_developer_professional_prep/#wiki/Notebooks%2FREADME.md) · [Error Notebook (Wiki)](https://dip4k.github.io/claude_cert_developer_professional_prep/#wiki/Error-Notebook.md) · [docs/README.md](./docs/README.md) |

---

## 💻 Optional: Run Locally (Python 3.12+)

```powershell
# 1. Run diagnostics & build unit tests (Python 3.12+, stdlib unittest)
python -m unittest discover -s tests -t . -v

# 2. Validate links & required files
python scripts/validate_repo.py

# 3. Launch the interactive Study Wiki & Exam Simulator locally
python -m http.server 8001 --directory docs
```

---

## 🎓 Other Claude Certification Prep Suites

| Certification Track | Focus | Live GitHub Pages (Wiki & Simulator) | Source Repo |
|---|---|---|---|
| **Claude Certified Developer – Professional (`CCDV-P`)** | Production integration, `OTel`, `ZDR`, guardrails, fleet ops (`312` items) *(this repo)* | [Open `CCDV-P` Wiki & Simulator](https://dip4k.github.io/claude_cert_developer_professional_prep/) | [`dip4k/claude_cert_developer_professional_prep`](https://github.com/dip4k/claude_cert_developer_professional_prep) |
| **Claude Certified Developer – Foundations (`CCDV-F`)** | Core API, agents, Claude Code, evals, security, MCP (`627` items) | [Open `CCDV-F` Wiki & Simulator](https://dip4k.github.io/claude_cert_developer_foundation_prep/) | [`dip4k/claude_cert_developer_foundation_prep`](https://github.com/dip4k/claude_cert_developer_foundation_prep) |
| **Claude Certified Architect – Foundations (`CCAR-F`)** | Systems architecture, 5 exam domains, 6 production scenarios (`400` items) | [Open `CCAR-F` Wiki & Simulator](https://dip4k.github.io/claude_cert_architect_foundation_prep/) | [`dip4k/claude_cert_architect_foundation_prep`](https://github.com/dip4k/claude_cert_architect_foundation_prep) |
| **Claude Certified Architect – Professional (`CCAR-P`)** | Enterprise design, cloud residency, governance, Architecture Decision Records (`ADR`s) (`310` items) | [Open `CCAR-P` Wiki & Simulator](https://dip4k.github.io/claude_cert_architect_professional_prep/) | [`dip4k/claude_cert_architect_professional_prep`](https://github.com/dip4k/claude_cert_architect_professional_prep) |

---

## 📝 Notes & Maintenance
- **Agentic setup:** Rules in [AGENTS.md](./AGENTS.md), [GEMINI.md](./GEMINI.md), [CLAUDE.md](./CLAUDE.md), [SESSION-HANDOFF.md](./SESSION-HANDOFF.md), and [WORKLOG.md](./WORKLOG.md); templates in [TEMPLATES/](./TEMPLATES/); skills in [.agents/skills/](./.agents/skills/ccdvp-authoring/SKILL.md) and [.claude/skills/](./.claude/skills/ccdvp-authoring/SKILL.md); Claude Code subagents in `.claude/agents/`.
- **Attribution:** Official exam content, weights, and policies belong to Anthropic; verify any updates in Anthropic Partner Academy before booking your exam.
