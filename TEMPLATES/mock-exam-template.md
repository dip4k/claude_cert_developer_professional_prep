# Mock Exam Template (`CCDV-P v1.0`)

Use this blueprint distribution when authoring a new mock exam under `Mock-Exams/`.

## Target Distributions

| Domain | Weight | 35-Item Sprint | Full 70-Item (60 Scored + 10 Unscored) |
|---|---:|---:|---:|
| **D1** Advanced Agent Architecture | 17% | 6 | 10 scored + 2 pretest (`12`) |
| **D2** Production Integration & Reliability | 20% | 7 | 12 scored + 2 pretest (`14`) |
| **D3** Observability & Production Monitoring | 12% | 4 | 7 scored + 1 pretest (`8`) |
| **D4** Advanced Debugging & Incident Response | 10% | 3–4 | 6 scored + 1 pretest (`7`) |
| **D5** Evaluation Engineering & QA | 12% | 4 | 7 scored + 1 pretest (`8`) |
| **D6** Cost & Latency Optimization | 8% | 3 | 5 scored + 1 pretest (`6`) |
| **D7** Runtime Guardrails & Security | 11% | 4 | 7 scored + 1 pretest (`8`) |
| **D8** Agent Fleet Operations | 10% | 3–4 | 6 scored + 1 pretest (`7`) |
| **Total** | **100%** | **35 (60 min)** | **70 (120 min)** |

## Required Header & Quality Checklist
- State target blueprint (`v1.0`, effective Nov 2026), time limit, and passing benchmark (`>= 720` scaled via `score_mock_exam()` in `cert_diagnostics.py`).
- Every item follows [question-template.md](./question-template.md) with Domain & Main Topic, Why Correct, per-letter Why Other Options Are Incorrect, and Exam Hint.
- All `Select TWO` items include 5 options (`A`–`E`).
- Update `README.md`, `Coverage-Matrix.md`, `SESSION-HANDOFF.md`, and `WORKLOG.md` after adding a mock exam.
