# 🎓 Claude Certified Developer – Professional (`CCDV-P`)

Welcome to the interactive **Study Wiki & Exam Simulator** for **`CCDV-P` (Blueprint `v1.0`, Nov 2026)**. Explore all `8` production domains, `20` case studies, and **`312` practice items** right in your browser.

> **🚀 Fastest Start:** Open [**📘 One-Doc Master Notes**](./Refreshers/CCDV-P-One-Doc-Master-Notes.md) for the complete `8`-domain summary, or jump straight into [**📝 Exam Simulator (`312` items)**](#simulator).

---

## 🧭 Choose Your Path

| If you have... | Start Here | Next Step |
|---|---|---|
| **⚡ 1–2 Hours** *(Exam-week refresh)* | [**One-Doc Master Notes**](./Refreshers/CCDV-P-One-Doc-Master-Notes.md) | [Exam Distractors](./Cheat-Sheets/Exam-Distractors-and-Lookalikes.md) → [Pre-Exam Refresher](./Refreshers/Pre-Exam-Refresher.md) |
| **🎯 A Few Days** *(Production trade-offs)* | [**Exam Simulator (`312` items)**](#simulator) | Sit `Mock-Exam-7` (`70Q / 120m`) → [Diagnostics (`AD01`–`AD10`)](./Artifact-Diagnostics/Diagnostics.md) |
| **📚 1–2 Weeks** *(Full mastery)* | [**Learning Action Plan**](./LEARNING-ACTION-PLAN.md) | Top domains (`72%`): [D2 (20%)](./Domain-Study-Guides/D2-Production-Integration-Reliability.md) → [D1 (17%)](./Domain-Study-Guides/D1-Advanced-Agent-Architecture.md) → [D3 (12%)](./Domain-Study-Guides/D3-Observability-Production-Monitoring.md) → [D5 (12%)](./Domain-Study-Guides/D5-Evaluation-Engineering-QA.md) → [D7 (11%)](./Domain-Study-Guides/D7-Runtime-Guardrails-Security.md) |

---

## 📋 Exam at a Glance (`v1.0`)

| Detail | Specification |
|---|---|
| **Questions & Time** | **70 items** (`60` scored, `10` unscored pretest) in **120 minutes** |
| **Passing Score & Fee** | **720** scaled (`100`–`1,000`) · **`$175 USD`** · Valid **12 months** |
| **Retakes & Cancel** | **14 / 30 / 90 days** after fails (max 4/year) · **1h** OnVUE / **48h** test center |
| **Domain Weights** | `D2` (`20%`) · `D1` (`17%`) · `D3` (`12%`) · `D5` (`12%`) · `D7` (`11%`) · `D4` (`10%`) · `D8` (`10%`) · `D6` (`8%`) |

---

## 🧠 5 Builder Rules & 8 Memory Cues

1. **Isolate fault boundaries first** (`stop_reason`, `OTel` spans, retrieval, tools) before editing prompts.
2. **Enforce safety in code** (break the exfiltration triad and deduplicate mutations outside the model).
3. **Design for crash and cache invariants** (durable checkpoints + append delta turns).
4. **Route by cloud feature parity** (`Managed Agents`, `Files API`, `Skills`, `PTC` differ across `1P`, Bedrock, Vertex, and Foundry).
5. **Calibrate before gating** (`κ >= 0.70`, swapped pairs, shadow mode, stratified audits).

| Domain | Weight | One-Line Memory Cue |
|---|---:|---|
| [**D1 Architecture**](./Domain-Study-Guides/D1-Advanced-Agent-Architecture.md) | `17%` | Workflow when `90%+` fixed; hub-and-spoke isolated `[]` workers; durable checkpoints; `compact-2026-09-04`. |
| [**D2 Integration**](./Domain-Study-Guides/D2-Production-Integration-Reliability.md) | `20%` | Read `message_stop`; branch on `stop_reason` or error code; gateway idempotency; Hybrid RAG vs. Agentic Search. |
| [**D3 Observability**](./Domain-Study-Guides/D3-Observability-Production-Monitoring.md) | `12%` | One `OTel` source (`anthropic>=2.14.0` or contrib); `NO_CONTENT` under `ZDR`; multi-window `SLO` burn-rate alerts. |
| [**D4 Debugging**](./Domain-Study-Guides/D4-Advanced-Debugging-Incident-Response.md) | `10%` | Data → Tool → Harness → Model; display conflicting figures side by side; outage traces → regression evals. |
| [**D5 Evals**](./Domain-Study-Guides/D5-Evaluation-Engineering-QA.md) | `12%` | `pass^k` for automation; swap `(A,B)/(B,A)`; `κ >= 0.70`; stratified audits; `ragas>=0.4.0` `ascore()`. |
| [**D6 Cost & Latency**](./Domain-Study-Guides/D6-Cost-Latency-Optimization.md) | `8%` | Immutable `Tools -> System -> Messages` cache; floors `512`/`1024`/`2048`/`4096`; Haiku `5.5` `>100K` cliff; `TTFT` vs. total. |
| [**D7 Guardrails**](./Domain-Study-Guides/D7-Runtime-Guardrails-Security.md) | `11%` | Break exfiltration triad deterministically (`PreToolUse`, allowlists, `HITL`); workload identity federation. |
| [**D8 Fleet Ops**](./Domain-Study-Guides/D8-Agent-Fleet-Operations.md) | `10%` | `git --worktree` isolation; fresh-context shadow review; `managed-settings.json` (`deny > ask > allow`); `context: fork`. |

---

## 🗂️ Quick Wiki Navigation

- **Guides & Blueprint:** [Exam Blueprint](./Exam-Blueprint.md) · [Coverage Matrix](./Coverage-Matrix.md) · [Error Notebook](./Error-Notebook.md)
- **Scenarios & Diagnostics:** [20 Case Studies](./Scenario-Bank/Scenarios.md) · [10 Diagnostics (`AD01`–`AD10`)](./Artifact-Diagnostics/Diagnostics.md)
- **Cheat Sheets & Labs:** [One-Doc Master Notes](./Refreshers/CCDV-P-One-Doc-Master-Notes.md) · [Quick Reference](./Cheat-Sheets/Quick-Reference.md) · [Practice Notebooks](./Notebooks/README.md) · [Exam Simulator (`312` Items)](#simulator)

---

## 🎓 Other Claude Certification Prep Suites

| Track | Focus | Open Wiki & Simulator |
|---|---|---|
| **Claude Certified Developer – Foundations (`CCDV-F`)** | Core API, agents, Claude Code, evals, security, MCP (`627` items) | [Open `CCDV-F`](https://dip4k.github.io/claude_cert_developer_foundation_prep/) |
| **Claude Certified Architect – Foundations (`CCAR-F`)** | Systems architecture, 5 domains, 6 production scenarios (`400` items) | [Open `CCAR-F`](https://dip4k.github.io/claude_cert_architect_foundation_prep/) |
| **Claude Certified Architect – Professional (`CCAR-P`)** | Enterprise design, cloud residency, governance, `ADR`s (`310` items) | [Open `CCAR-P`](https://dip4k.github.io/claude_cert_architect_professional_prep/) |
