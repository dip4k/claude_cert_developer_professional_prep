# Production Scenario Format Template (`CCDV-P`)

Use this format when adding new scenarios to `Scenario-Bank/Scenarios.md`.

---

## `SXX` — `<Descriptive Production Scenario Title>` (`DX.Y`, `<Secondary Skill IDs>`)

### Context & Constraints
Describe the live system, traffic pattern, latency/cost SLA, observability signals, security boundary, or agent fleet topology.

### Failure Mode / Binding Constraint
Name the root cause or single constraint driving the solution (for example: retry storm, judge position bias, exfiltration triad, or worktree merge conflict).

### Recommended Solution
Explain the production-ready fix in plain, full sentences, including a short Python 3.12+ snippet or configuration example when helpful.

### Rejected Alternatives
- **Rejected Approach 1:** Explain why it looks tempting and what concrete failure mode or blind spot remains.
- **Rejected Approach 2:** Explain the hidden operational, cost, or security risk.

### Follow-Up Twister
Change one production constraint (for example: strict ZDR, 10x traffic spike, or silent tool failure) and state how the fix changes.
