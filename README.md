# Claude Certified Developer – Professional (`CCDV-P`) Exam Prep

**Official Blueprint:** `Version 1.0` · Effective November 2026 ([Official Exam Guide PDF](./official-guides/Claude_Certified_Developer-Professional_Exam_Guide.pdf))  
**Default Stack:** Python 3.12+ (`anthropic>=2.14.0`, `claude-agent-sdk`, `mcp>=2.0.0`, `ragas>=0.4.0`, `langgraph`, `temporalio`, OpenTelemetry, stdlib `unittest`)

This standalone repository prepares you to operate Claude-powered applications, tool-using agents, and coding-agent fleets in production at scale for the **Claude Certified Developer – Professional (`CCDV-P`)** credential. It pairs plain-language domain study guides with 20 production scenarios, 8 cross-domain deep dives, 10 artifact diagnostics, 8 Jupyter practice notebooks, runnable Python 3.12+ `unittest` checks, refreshers, a 32-item question bank, six 35-item sprints, and a full-length 70-item / 120-minute simulation (`312` total practice items).

> 🌐 **Interactive Study Wiki & Exam Simulator (Live):** [https://dip4k.github.io/claude_cert_developer_professional_prep/](https://dip4k.github.io/claude_cert_developer_professional_prep/)  
> **Run Locally:** `python -m http.server 8001 --directory docs` (then open `http://localhost:8001`; see [docs/README.md](./docs/README.md))  
> **All Certification Wikis:** [CCDV-F](https://dip4k.github.io/claude_cert_developer_foundation_prep/) · **CCDV-P** (`claude_cert_developer_professional_prep`) · [CCAR-F](https://dip4k.github.io/claude_cert_architect_foundation_prep/) · [CCAR-P](https://dip4k.github.io/claude_cert_architect_professional_prep/)

---

## Quick Start

1. **Follow the step-by-step study plan:** Open [LEARNING-ACTION-PLAN.md](./LEARNING-ACTION-PLAN.md) for the 14-day standard track or 4-day sprint.
2. **Run the verification suites (Python 3.12+, stdlib `unittest`):**
   ```powershell
   # Diagnostics unit tests
   python -m unittest discover -s tests -t . -v

   # Repo structure & link validator
   python scripts/validate_repo.py
   ```
3. **Practice hands-on in Jupyter:** See [Notebooks/README.md](./Notebooks/README.md) for the 8 domain-aligned notebooks (`D1`–`D8`) with both **Offline Simulation Mode** (`$0` spend) and **Live API Mode** (via `.env`).

---

## 1. Exam Logistics at a Glance

Whereas Foundations focuses on building and integrating single-app workflows, **Professional** tests whether you can keep live systems reliable, observable, calibrated, cost-controlled, and secure under real traffic and adversarial inputs.

| Attribute | Verified Value (`v1.0`, Nov 2026) |
|---|---|
| **Exam Code** | `CCDV-P` |
| **Items & Scoring** | **70 items** (60 scored + 10 unidentified unscored pretest items) |
| **Item Format** | Scenario-based multiple-choice and multiple-response (each item states how many responses to select) |
| **Time Limit** | **120 minutes** (~1.7 minutes per item) |
| **Passing Standard** | Scaled score **720** on a **100–1,000** scale (criterion-referenced) |
| **Delivery** | Proctored via Pearson VUE (OnVUE online proctored or test center) |
| **Prerequisites** | None required (`CCDV-F` is recommended preparation) |
| **Exam Fee** | **$175 USD** |
| **Validity & Renewal** | **12 months**; free non-proctored on-time renewal assessment on Anthropic Partner Academy |
| **Retake Policy** | 14 days (1st fail) / 30 days (2nd) / 90 days (3rd); max 4 attempts per rolling 12 months |

---

## 2. Readiness Map & Study Workflow

```mermaid
---
config:
  fontFamily: "Arial, sans-serif"
  flowchart:
    padding: 16
---
flowchart TD
    B["Exam Blueprint &\nCoverage Matrix"] --> D1["Domain Guides (D1-D8)"]
    D1 --> S["20 Production Scenarios,\n8 Deep Dives & 10 Cases"]
    S --> P["cert_diagnostics.py &\nD1-D8 Notebooks"]
    P --> Q["32-Item Question Bank &\nError Notebook"]
    Q --> M["Mock Exams 1-7 &\nRefreshers"]
```

---

## 3. Complete Suite Navigation

### Blueprint, Mapping & Tracking
- [LEARNING-ACTION-PLAN.md](./LEARNING-ACTION-PLAN.md) — Course content review plus exact file-by-file 14-day and 4-day study sequences.
- [Exam-Blueprint.md](./Exam-Blueprint.md) — All 8 domains, exact weights, and all 25 verified named skills from `v1.0`.
- [Coverage-Matrix.md](./Coverage-Matrix.md) — Maps every `CCDV-P` skill to domain guides, scenarios, diagnostics, questions, and mocks.
- [Error-Notebook.md](./Error-Notebook.md) — Mistake-tracking template plus 8 pre-populated high-yield Professional exam traps.

### Domain Study Guides (8 Guides — 100% Weight)
1. [D1 — Advanced Agent Architecture and Orchestration (`17%`)](./Domain-Study-Guides/D1-Advanced-Agent-Architecture.md)
2. [D2 — Production Integration, Reliability, and Knowledge Grounding (`20%`)](./Domain-Study-Guides/D2-Production-Integration-Reliability.md)
3. [D3 — Observability and Production Monitoring (`12%`)](./Domain-Study-Guides/D3-Observability-Production-Monitoring.md)
4. [D4 — Advanced Debugging and Incident Response (`10%`)](./Domain-Study-Guides/D4-Advanced-Debugging-Incident-Response.md)
5. [D5 — Evaluation Engineering and Quality Assurance (`12%`)](./Domain-Study-Guides/D5-Evaluation-Engineering-QA.md)
6. [D6 — Cost and Latency Optimization at Scale (`8%`)](./Domain-Study-Guides/D6-Cost-Latency-Optimization.md)
7. [D7 — Runtime Guardrails and Production Security (`11%`)](./Domain-Study-Guides/D7-Runtime-Guardrails-Security.md)
8. [D8 — Agent Fleet Operations for Software Delivery (`10%`)](./Domain-Study-Guides/D8-Agent-Fleet-Operations.md)

### Practice, Cross-Domain Deep-Dives, Diagnostics & Timed Simulation
- [Production Scenario Bank (`20` Scenarios)](./Scenario-Bank/Scenarios.md) — Multi-constraint production-ops case studies (`S01`–`S20`) with 4-option distractor breakdowns and follow-up twisters, plus **8 Cross-Domain Deep-Dive Learning Guides**:
  1. [Multi-Agent Orchestration, Durable Execution & Context Policies](./Scenario-Bank/Multi-Agent-Durable-Execution-Deep-Dive.md) (`D1.1`–`D1.4`)
  2. [Production Reliability, Cloud Parity, Throughput & Remote MCP](./Scenario-Bank/Reliability-Cloud-Parity-MCP-Deep-Dive.md) (`D2.1`–`D2.3`)
  3. [Retrieval & Knowledge Grounding at Scale (RAG vs. Agentic Search)](./Scenario-Bank/Retrieval-Grounding-Scale-Deep-Dive.md) (`D2.4`, `D4.1`, `D5.1`)
  4. [Observability, Zero Data Retention (`ZDR`), SLOs & Incident Loops](./Scenario-Bank/Observability-ZDR-SLO-Deep-Dive.md) (`D3.1`–`D3.3`, `D4.1`–`D4.2`)
  5. [Evaluation Systems, LLM-as-Judge Calibration & Online Quality](./Scenario-Bank/Eval-Judge-Calibration-Deep-Dive.md) (`D5.1`–`D5.3`)
  6. [Cost Architecture, Prompt Caching & Latency Engineering at Scale](./Scenario-Bank/Cost-Latency-Caching-Deep-Dive.md) (`D6.1`–`D6.2`, `D1.4`, `D2.2`)
  7. [Runtime Guardrails, Exfiltration Triad & Enterprise Identity](./Scenario-Bank/Guardrails-Exfiltration-Identity-Deep-Dive.md) (`D7.1`–`D7.3`)
  8. [Coding-Agent Fleet Operations, Worktrees & Org Governance](./Scenario-Bank/Agent-Fleet-Worktree-Governance-Deep-Dive.md) (`D8.1`–`D8.4`)
- [Artifact Diagnostics (`10` Cases)](./Artifact-Diagnostics/Diagnostics.md) — OpenTelemetry (`OTel`), retry, judge-calibration, guardrail, and git-worktree failure investigations (`AD01`–`AD10`).
- [Quick-Reference Cheat Sheet](./Cheat-Sheets/Quick-Reference.md) — Printable API, retry, caching, OTel/`ZDR`, evaluation, security, and fleet-ops reference sheet.
- [Exam Distractors & Look-Alikes](./Cheat-Sheets/Exam-Distractors-and-Lookalikes.md) — Canonical look-alike pairs, incompatible-parameter / HTTP error matrix, and red-flag elimination rules.
- [Complete Exam Refresher](./Refreshers/CCDV-P-Complete-Exam-Refresher.md) — Full study refresher with pacing, decision flows, and 50/50 tie-breakers ([Printable HTML](./Refreshers/CCDV-P-Pre-Exam-Refresher-Printable.html)).
- [Pre-Exam Refresher](./Refreshers/Pre-Exam-Refresher.md) — 15–30 minute exam-day rapid drill and weak-area flashcards.
- [Question Bank (`32` Items)](./Question-Bank/Questions.md) — Weighted scenario-driven items with full A/B/C/D rationales.
- **Mock Exams (`6` 35-Item Timed Sprints + `1` Full-Length 70-Item Simulation):**
  - [Mock Exam 1](./Mock-Exams/Mock-Exam-1.md) · [Mock Exam 2](./Mock-Exams/Mock-Exam-2.md) · [Mock Exam 3](./Mock-Exams/Mock-Exam-3.md) · [Mock Exam 4](./Mock-Exams/Mock-Exam-4.md) · [Mock Exam 5](./Mock-Exams/Mock-Exam-5.md) · [Mock Exam 6](./Mock-Exams/Mock-Exam-6.md)
  - [Mock Exam 7 — Full-Length (70 Items / 120 Min)](./Mock-Exams/Mock-Exam-7-Full-Length.md)

### Runnable Python 3.12+ Diagnostics & Practice Notebooks (`unittest`)
- [Notebooks/README.md](./Notebooks/README.md) — 8 domain-aligned Jupyter practice notebooks (`D1`–`D8`) with Offline Simulation Mode (`$0` spend) and Live API Mode (`.env`).
- [cert_diagnostics.py](./cert_diagnostics.py) and [tests/test_cert_diagnostics.py](./tests/test_cert_diagnostics.py) — 12 offline `unittest` cases covering stop conditions, Cohen's kappa, position-bias auditing, exfiltration-triad guardrails, OTel duplicate spans, and git-worktree merge gates.

---

## 4. Repository Layout

```text
claude_cert_developer_professional_prep/
├── README.md
├── LEARNING-ACTION-PLAN.md
├── Exam-Blueprint.md
├── Coverage-Matrix.md
├── Error-Notebook.md
├── cert_diagnostics.py
├── official-guides/          # Archived CCDV-P v1.0 PDF exam guide
├── TEMPLATES/                # Authoring formats (question, scenario, guide, mock)
├── scripts/                  # Stdlib repo validator (validate_repo.py)
├── .agents/skills/           # Antigravity / Gemini skills
├── .claude/                  # Claude Code skills & specialized subagents
├── AGENTS.md / GEMINI.md / CLAUDE.md
├── SESSION-HANDOFF.md / WORKLOG.md
├── Domain-Study-Guides/      # D1–D8 study guides (100% blueprint weight)
├── Scenario-Bank/            # 20 scenarios + 8 cross-domain deep dives
├── Artifact-Diagnostics/     # 10 OTel, retry, judge, guardrail & worktree cases
├── Cheat-Sheets/             # Quick reference + distractors & look-alikes
├── Refreshers/               # Complete refresher + printable HTML + rapid drill
├── Question-Bank/            # 32 weighted items with full A/B/C/D rationales
├── Mock-Exams/               # 6x 35-item sprints + 1x 70-item full-length sim
├── Notebooks/                # D1–D8 Jupyter practice notebooks (.env.example)
└── tests/                    # unittest suite for cert_diagnostics.py
```

---

## 5. Agentic Development Setup

This repository is pre-configured for **Antigravity (Gemini)** and **Claude Code**:
- **Shared rules & context:** [AGENTS.md](./AGENTS.md), [GEMINI.md](./GEMINI.md), [CLAUDE.md](./CLAUDE.md), [SESSION-HANDOFF.md](./SESSION-HANDOFF.md), and [WORKLOG.md](./WORKLOG.md)
- **Format templates:** [TEMPLATES/](./TEMPLATES/) (question, scenario, study guide, mock exam)
- **Authoring skill:** [.agents/skills/ccdvp-authoring/SKILL.md](./.agents/skills/ccdvp-authoring/SKILL.md) and [.claude/skills/ccdvp-authoring/SKILL.md](./.claude/skills/ccdvp-authoring/SKILL.md)
- **Claude Code subagents:** `.claude/agents/` (`exam-content-author`, `technical-reviewer`, `pedagogy-reviewer`, `blueprint-auditor`)
- **Validation script:** `python scripts/validate_repo.py`

## 6. Notes
- This prep hub is extracted from the [AI Engineer Unified Master Roadmap V2](https://github.com/dip4k/AI-Engineer-Unified-Master-Roadmap-V2) repository so you can clone, study, and track progress for `CCDV-P` independently. Some headers and `Coverage-Matrix.md` still mention core module IDs (`M00`–`M14`) as optional background study references from that roadmap.
- Official exam content, weights, and policies belong to Anthropic; verify any updates in Anthropic Partner Academy before booking your exam.
