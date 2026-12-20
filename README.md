# Claude Certified Developer – Professional (`CCDV-P`) Exam Prep

**Official Blueprint:** `Version 1.0` · Effective November 2026 ([Official Exam Guide PDF](./official-guides/Claude_Certified_Developer-Professional_Exam_Guide.pdf))  
**Default Stack:** Python 3.12+ (`anthropic>=2.14.0`, `claude-agent-sdk`, `mcp>=2.0.0`, `ragas>=0.4.0`, `langgraph`, `temporalio`, OpenTelemetry, stdlib `unittest`)

This standalone repository prepares you to operate Claude-powered applications, tool-using agents, and coding-agent fleets in production at scale for the **Claude Certified Developer – Professional (`CCDV-P`)** credential.

---

## Quick Start

1. **Map your gaps:** Start with [Exam-Blueprint.md](./Exam-Blueprint.md) and [Coverage-Matrix.md](./Coverage-Matrix.md).
2. **Run the verification suites (Python 3.12+, stdlib `unittest`):**
   ```powershell
   # Diagnostics unit tests
   python -m unittest discover -s tests -t . -v

   # Repo structure & link validator
   python scripts/validate_repo.py
   ```
3. **Drill by domain weight:** Start with `D2` (20%), `D1` (17%), `D3` (12%), `D5` (12%), and `D7` (11%), then work through the scenarios, artifact diagnostics, question bank, and six 35-item timed mock exams.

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

Follow the four-stage readiness loop below: map your core gaps first, drill the eight domain guides in weight order, practice with the production scenarios and artifact diagnostics, and validate your readiness with the timed mock exams and runnable Python diagnostics.

```mermaid
---
config:
  htmlLabels: false
  fontFamily: "Arial, sans-serif"
  flowchart:
    padding: 16
---
flowchart TD
    B["Exam Blueprint &\nCoverage Matrix"] --> D1["Domain Guides (D1-D8)"]
    D1 --> S["20 Production Scenarios\n& 10 Diagnostics"]
    S --> P["cert_diagnostics.py\n(12 unittest checks)"]
    P --> Q["32-Item Question Bank &\n6x 35-Item Mock Exams"]
    Q -->|"Score < 80% or\nweak domain"| E["Error Notebook &\nPre-Exam Refresher"]
    E --> D1
```

---

## 3. Complete Study Suite Index

### Core Reference & Tracking
- [Exam Blueprint](./Exam-Blueprint.md) — All 8 domains, exact weights, and all 25 verified named skills from `v1.0`.
- [Coverage Matrix](./Coverage-Matrix.md) — Maps every `CCDV-P` skill to domain guides, scenarios, diagnostics, questions, and mocks.
- [Error Notebook](./Error-Notebook.md) — Mistake-tracking template plus 8 pre-populated high-yield Professional exam traps.

### Domain Study Guides (8 Guides — 100% Weight)
1. [D1 — Advanced Agent Architecture and Orchestration (`17%`)](./Domain-Study-Guides/D1-Advanced-Agent-Architecture.md)
2. [D2 — Production Integration, Reliability, and Knowledge Grounding (`20%`)](./Domain-Study-Guides/D2-Production-Integration-Reliability.md)
3. [D3 — Observability and Production Monitoring (`12%`)](./Domain-Study-Guides/D3-Observability-Production-Monitoring.md)
4. [D4 — Advanced Debugging and Incident Response (`10%`)](./Domain-Study-Guides/D4-Advanced-Debugging-Incident-Response.md)
5. [D5 — Evaluation Engineering and Quality Assurance (`12%`)](./Domain-Study-Guides/D5-Evaluation-Engineering-QA.md)
6. [D6 — Cost and Latency Optimization at Scale (`8%`)](./Domain-Study-Guides/D6-Cost-Latency-Optimization.md)
7. [D7 — Runtime Guardrails and Production Security (`11%`)](./Domain-Study-Guides/D7-Runtime-Guardrails-Security.md)
8. [D8 — Agent Fleet Operations for Software Delivery (`10%`)](./Domain-Study-Guides/D8-Agent-Fleet-Operations.md)

### Practice, Diagnostics & Rapid Revision
- [Production Scenario Bank (`20` Scenarios)](./Scenario-Bank/Scenarios.md) — Multi-constraint production-ops scenarios across Domains 1–8.
- [Artifact Diagnostics (`10` Cases)](./Artifact-Diagnostics/Diagnostics.md) — Realistic OpenTelemetry (`OTel`), retry, judge-calibration, guardrail, and git-worktree failure investigations.
- [Quick-Reference Cheat Sheet](./Cheat-Sheets/Quick-Reference.md) — Printable retry/stop-reason, judge-calibration, Zero Data Retention (`ZDR`), and worktree merge tables.
- [Pre-Exam Refresher](./Refreshers/Pre-Exam-Refresher.md) — 15–30 minute final review and weak-area flashcards.
- [Question Bank (`32` Items)](./Question-Bank/Questions.md) — Weighted scenario-driven items with full A/B/C/D rationales.
- **Mock Exams (`6` Full 35-Item Timed Simulations):** [Mock Exam 1](./Mock-Exams/Mock-Exam-1.md) · [Mock Exam 2](./Mock-Exams/Mock-Exam-2.md) · [Mock Exam 3](./Mock-Exams/Mock-Exam-3.md) · [Mock Exam 4](./Mock-Exams/Mock-Exam-4.md) · [Mock Exam 5](./Mock-Exams/Mock-Exam-5.md) · [Mock Exam 6](./Mock-Exams/Mock-Exam-6.md) — Each 60-minute weighted simulation includes `score_mock_exam()` scoring and full A/B/C/D rationales.

### Runnable Python Diagnostics (`unittest`)
- [cert_diagnostics.py](./cert_diagnostics.py) and [tests/test_cert_diagnostics.py](./tests/test_cert_diagnostics.py) — Python 3.12+ standard-library diagnostics covering stop-condition classification, Cohen's kappa and position-bias auditing, exfiltration triad guardrails, OTel duplicate-span detection, and worktree merge gates.

---

## 4. Repository Layout

```text
claude_cert_developer_professional_prep/
├── README.md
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
├── Scenario-Bank/            # 20 multi-constraint production scenarios
├── Artifact-Diagnostics/     # 10 OTel, retry, judge, guardrail & worktree cases
├── Cheat-Sheets/             # Printable Quick-Reference cheat sheet
├── Refreshers/               # 15–30 minute Pre-Exam Refresher
├── Question-Bank/            # 32 weighted items with full A/B/C/D rationales
├── Mock-Exams/               # 6x 35-item timed mock exams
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
