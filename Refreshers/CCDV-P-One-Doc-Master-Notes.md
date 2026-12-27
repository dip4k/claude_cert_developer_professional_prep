# 📘 `CCDV-P` One-Document Master Notes (`v1.0`, Simplified Edition)

Everything you need to pass **Claude Certified Developer – Professional (`CCDV-P`, Blueprint `v1.0`, Effective November 2026)** in one clean, plain-English master document. Read this first, then drill [Scenarios.md](../Scenario-Bank/Scenarios.md), [Diagnostics.md](../Artifact-Diagnostics/Diagnostics.md), and [Mock-Exam-7-Full-Length.md](../Mock-Exams/Mock-Exam-7-Full-Length.md).

---

## 0. Exam at a Glance & The 5 Production Builder Rules

**Logistics:** `70` items (`60` scored + `10` unscored) · **`120` minutes** (`~1.7` min/item) · Passing score **`720`** (`100`–`1,000`) · Fee `$175 USD` · Valid `12` months · Retakes `14 / 30 / 90` days (max 4/year) · Reschedule `1h` online (`OnVUE`) / `48h` test center.

**Domain Weights:** `D2` Production Integration & Reliability **`20%`** · `D1` Advanced Agent Architecture **`17%`** *(top 2 = `37%`)* · `D3` Observability **`12%`** · `D5` Evaluation Engineering **`12%`** · `D7` Runtime Guardrails **`11%`** *(top 5 = `72%`)* · `D4` Advanced Debugging **`10%`** · `D8` Agent Fleet Operations **`10%`** · `D6` Cost & Latency **`8%`**.

**5 Production Builder Rules** *(when two options look reasonable, pick the one that satisfies these)*:
1. **Isolate the fault boundary first:** Inspect traces (`stop_reason`, `OTel` spans, retrieval results, tool errors) before touching the prompt.
2. **Enforce safety & side effects in code:** Prompts are probabilistic; break the **exfiltration triad** and deduplicate writes in hooks, gateways, and allowlists.
3. **Design for crash & cache invariants:** Persist durable checkpoints (`model_id`, `harness_version`) and append mid-session updates instead of mutating `Tools -> System -> Messages`.
4. **Never fail over blindly across clouds:** Route by destination feature parity (`Managed Agents`, `Files API`, `Skills`, `PTC`).
5. **Calibrate before gating:** Require swapped-order agreement (`Cohen's κ >= 0.70`) and shadow mode before blocking merges or releases.

| Domain | One-Line Memory Cue |
|---|---|
| **D1 Architecture (`17%`)** | Workflow when `90%+` predictable; hub-and-spoke isolated `[]` workers; durable checkpoints; `compact-2026-09-04` with tool pruning. |
| **D2 Integration (`20%`)** | Wait for `message_stop`; branch on `stop_reason` & error code; gateway `idempotency_key`; Hybrid RAG (huge + ACLs) vs. Agentic Search (live). |
| **D3 Observability (`12%`)** | Strictly ONE `OTel` source (`anthropic>=2.14.0` built-in OR contrib); `NO_CONTENT` under `ZDR`; multi-window SLO burn-rate alerts. |
| **D4 Debugging (`10%`)** | Walk Data -> Tool -> Harness -> Model; show conflicting authoritative figures side by side; turn outages into permanent eval regressions. |
| **D5 Evals (`12%`)** | `pass^k` for unattended pipelines; swap `(A,B)/(B,A)` judge pairs; `κ >= 0.70`; stratified audits beat Simpson's Paradox; `ragas>=0.4.0` `ascore()`. |
| **D6 Cost/Latency (`8%`)** | Immutable `Tools -> System -> Messages` cache; enforce floors (`512`/`1024`/`2048`/`4096`); watch Haiku `5.5` `>100K` (`5x`) cliff; separate `TTFT` vs. total. |
| **D7 Guardrails (`11%`)** | Break exfiltration triad (Private + Untrusted + Outbound) via `PreToolUse` / allowlists / HITL; `ToolAnnotations` are hints only; workload identity federation. |
| **D8 Fleet Ops (`10%`)** | `git --worktree` isolation; fresh-context shadow-mode AI review first; `managed-settings.json` (`deny > ask > allow`); `context: fork` for noisy skills. |

---

## 1. Domain 1 — Advanced Agent Architecture (`17%`)

```mermaid
---
config:
  fontFamily: "Arial, sans-serif"
  flowchart:
    padding: 16
---
flowchart LR
  subgraph C["Coordinator & State"]
    direction TB
    S["Supervisor\n(Owns Plan & Cap)"] --> CK["Durable Checkpoint\nmodel_id + pinned_facts"]
  end
  subgraph W["Isolated Workers"]
    direction TB
    W1["Worker A (empty [])"] --> J1["Typed JSON Result"]
    W2["Worker B (empty [])"] --> J2["Typed JSON Result"]
  end
  CK --> W1
  CK --> W2
```

- **Workflow vs. Bounded Agent (`D1.3`):** Compile predictable `90%+` paths into deterministic Python workflows; reserve bounded agents (`max_turns`) for genuine exceptions.
- **Hub-and-Spoke Isolation (`D1.1`):** Every subagent starts with empty memory (`[]`) and returns typed structured output. Never allow peer-to-peer mesh chatter. Pause irreversible actions durably for explicit `HITL` approval.
- **Durable Checkpointing (`D1.2`):** SDK `max_retries` dies with the pod. Persist completed steps, **`model_id`**, and **`harness_version`** to a WAL/DB/Temporal so restarts resume cleanly without hitting `4.7+`/`5.x` parameter errors (`thinking={"type": "adaptive"}` + `output_config={"effort": ...}`; `budget_tokens`, `temperature`, `top_p`, `top_k`, and trailing prefill return `HTTP 400`).
- **Context & Memory (`D1.4`):** Pin exact IDs and dollar amounts outside rolling summaries. Never pair `compact-2026-01-12` with `clear_tool_uses_20250919` (`HTTP 400`)—use **`compact-2026-09-04`**. Append mid-session updates as `user`/`tool` turns to protect prompt caches.

---

## 2. Domain 2 — Production Integration, Reliability & Grounding (`20%`)

```mermaid
---
config:
  fontFamily: "Arial, sans-serif"
  flowchart:
    padding: 16
---
flowchart LR
  subgraph R["Retryable (Jitter Backoff)"]
    direction TB
    R1["429 rate_limit_error\n529 overloaded_error"] --> R2["Missing message_stop\n(SSE mid-stream error)"]
  end
  subgraph B["Branch / Circuit-Break"]
    direction TB
    B1["429 spend cap / 400 / 404"] --> B2["max_tokens / refusal\n(pause_turn -> replay verbatim)"]
  end
```

- **Stop Conditions & SSE (`D2.1`):** Wait for terminal **`message_stop`** (`HTTP 200` on SSE only confirms stream start). Retry only transient errors (`429 rate_limit_error`, `529 overloaded_error`) with full jitter. Never retry `429 enforced_spend_limit_reached` (trip breaker + alert billing), `400`, `404` (retired model), `max_tokens` (raise limit or chunk), or `refusal` (safety fallback). Replay `pause_turn` assistant content **unchanged** with no new user text.
- **Gateway Idempotency (`D2.1`):** `/v1/messages` does **not** accept `Idempotency-Key`; deduplicate side effects inside your **tool gateway or downstream service**.
- **Cloud Feature Parity & Batches (`D2.2`):** **Managed Agents (`managed-agents-2026-04-01`)** is GA on `1P`, Public Preview on Bedrock AgentCore, and **unavailable on Vertex/Foundry**. **Microsoft Foundry** returns `HTTP 400` on **Files API, Agent Skills, Dynamic Filtering, and Programmatic Tool Calling (`PTC`)**. Message Batches cut cost **`50%`** (`24h` window, `29d` retention, **no `ZDR`**); re-submit only failed **`custom_id`** items.
- **MCP v2 (`mcp>=2.0.0`, `D2.3`):** `from mcp.server import MCPServer` and `streamable_http_client`; protect remote servers with **OAuth 2.1 (`RFC 8707`/`9207`)**, `Origin` checks, and schema hash pinning. MCP uses **`isError`** (camelCase); Messages API uses **`is_error`** (snake_case).
- **Retrieval & Grounding (`D2.4`):** **Hybrid RAG** (`BM25` + vectors + rerank + pre-filter `ACL`s) for huge permissioned corpora; **Agentic Search** (`max_turns` + truncation) for live/small repos. Never average conflicting authoritative numbers—show both with dates/citations. Return `isError: false` on `0` healthy search matches; return `isError: true` + a **Coverage Note** on outages. Never combine `output_config.format` with Citations (`HTTP 400`)—split into 2 calls.

---

## 3. Domains 3 & 4 — Observability (`12%`) & Debugging (`10%`)

- **Single-Source `OTel` (`D3.1`):** `anthropic>=2.14.0` includes built-in OTel tracing—running `opentelemetry-instrumentation-genai-anthropic` simultaneously emits duplicate spans and doubles storage cost. Enable **strictly one**.
- **`ZDR` Privacy (`D3.1`):** Set `OTEL_INSTRUMENTATION_GENAI_CAPTURE_MESSAGE_CONTENT=NO_CONTENT` so message bodies never leave the `ZDR` boundary while retaining `gen_ai.request.id`, token counts, latency, model ID, and `stop_reason`.
- **Alerting & Sampling (`D3.2`–`D3.3`):** Replace noisy static threshold pages with **multi-window SLO burn-rate alerts** (`5m` fast + `1h` slow windows). Use **tail-based sampling** (`100%` of errors/refusals/slow traces + healthy baseline) and slice dashboards by **cohort**.
- **Fault Isolation & Postmortems (`D4.1`–`D4.2`):** Debug from inside out (**Data/Retrieval -> Tool/MCP -> Harness -> Model Output**) before editing prompts. During incidents, stabilize first (rollback pin/flag), then convert the trace into a permanent golden regression test and monitor alert.

---

## 4. Domains 5 & 6 — Evaluations (`12%`) & Cost/Latency (`8%`)

- **Reliability Metrics (`D5.1`):** Use **`pass@k`** (`1 - (1 - p)^k`) when humans pick one winning draft, and **`pass^k`** (`p^k`) when unattended automation must succeed on every attempt. Never trust model self-reported confidence (`"How confident are you?"`).
- **Judge Calibration & Cohort Audits (`D5.2`–`D5.3`):** Swap `(A, B)` and `(B, A)` pairs to catch position bias, validate **`Cohen's κ >= 0.70`** against held-out human labels before gating CI, and run `5–10%` stratified cohort audits to defeat **Simpson's Paradox**. For `ragas>=0.4.0`, use `ragas.metrics.collections` + `llm_factory` + `await scorer.ascore(...)`.
- **Prompt Caching & Cliffs (`D6.1`–`D6.2`):** Keep prefix immutable in **`Tools -> System -> Messages`** order and hit model floors (**`512`** on `5.2`/`5.5`, **`1,024`** on `sonnet-4-6`/`4.8`/`sonnet-5`, **`2,048`** on `opus-4-7`, **`4,096`** on `opus-4-5`/`4-6`/`haiku-4-5`). Keep `claude-haiku-5-5` inputs `<= 100K` tokens to avoid the **`5x`** price cliff. Improve **`TTFT`** via streaming, cache hits, shorter prefixes, and lower `effort`; improve **total latency** via parallel tool calls and concise outputs.

---

## 5. Domains 7 & 8 — Guardrails (`11%`) & Coding Fleet Ops (`10%`)

```mermaid
---
config:
  fontFamily: "Arial, sans-serif"
  flowchart:
    padding: 16
---
flowchart LR
  subgraph T["Exfiltration Triad (Must Break >= 1 Leg)"]
    direction TB
    P["Private Data + Untrusted Input"] --> E["Outbound Comms"]
  end
  T --> G["PreToolUse Hook /\nAllowlist / HITL"]
  subgraph F["Fleet Isolation & Governance"]
    direction TB
    WK["git --worktree +\nShadow Reviewer"] --> MS["managed-settings.json\n(deny > ask > allow)"]
  end
```

- **Runtime Guardrails (`D7.1`–`D7.3`):** Break the exfiltration triad deterministically outside the model (`PreToolUse` hooks, recipient allowlists, tenant scoping, `HITL` gates). Treat MCP `ToolAnnotations` as untrusted hints only. Replace static API keys with **workload identity federation** and short-lived scoped tokens mapped to `OWASP LLM/Agentic/MCP` and `NIST AI RMF`.
- **Coding Fleet & Enterprise Governance (`D8.1`–`D8.4`):** Isolate parallel coding agents in separate **`git --worktree`** directories and block merges on cross-worktree file overlaps or failing tests. Roll out AI code review in **shadow mode** first using a **fresh reviewer context** (no self-review). Enforce org policy via **`managed-settings.json`** (`deny > ask > allow`), share team MCP servers via `.mcp.json` with `${ENV_VAR}` secrets, keep personal servers in `~/.claude.json`, isolate noisy skills with **`context: fork`**, and distinguish `--allowedTools` (auto-approve) from `--tools` (restrict built-ins).

---

## 6. 50/50 Tie-Breakers & Printable Exam-Day Checklist

| Hard 50/50 Choice | Pick This Option | Why |
|---|---|---|
| Retry `rate_limit_error` vs. `enforced_spend_limit_reached` | **Retry only `rate_limit_error`** | Spend limit is a hard billing cap—trip a circuit breaker instead. |
| SDK `max_retries` vs. Durable checkpoints | **Durable checkpoints** | Checkpoints survive restarts and pin `model_id` + `harness_version`. |
| Edit `system` vs. Append delta turn | **Append delta `user`/`tool` turn** | Preserves `Tools -> System -> Messages` cache prefix. |
| `compact-2026-01-12` vs. `compact-2026-09-04` w/ tool pruning | **`compact-2026-09-04`** | `2026-01-12` returns `HTTP 400` with `clear_tool_uses_20250919`. |
| Fail over Managed Agents/Files to Foundry vs. Route by parity | **Route by destination parity** | Foundry rejects Files/Skills/dynamic filtering/PTC (`400`); Vertex/Foundry lack Managed Agents. |
| Built-in `anthropic>=2.14.0` OTel vs. Both built-in + contrib | **Strictly ONE source** | Running both emits duplicate spans and doubles storage cost. |
| Static error alert vs. Multi-window burn-rate alert | **Multi-window burn-rate** | Prevents noisy paging during brief self-healing spikes. |
| `pass@k` vs. `pass^k` for unattended pipelines | **`pass^k` + `κ >= 0.70`** | Unattended automation needs all `k` runs to pass and calibrated judges. |
| Day-one AI merge block vs. `worktree` + shadow mode | **Worktree + shadow mode** | Prevents diff collisions and validates precision/recall before blocking teams. |

- [ ] Circle the single binding constraint (`ZDR`, Foundry/Vertex, `< 3s` SLA, `idempotency`, `HITL`) first.
- [ ] Practice with [Scenarios.md](../Scenario-Bank/Scenarios.md), [Diagnostics.md](../Artifact-Diagnostics/Diagnostics.md), [Pre-Exam-Refresher.md](./Pre-Exam-Refresher.md), and [Mock-Exam-7-Full-Length.md](../Mock-Exams/Mock-Exam-7-Full-Length.md).
