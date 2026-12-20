# Question Format Template (`CCDV-P`)

Use this format for every new item in `Question-Bank/Questions.md` and `Mock-Exams/*.md`.

- Single-choice items use **4 options (`A`–`D`)**.
- **`Select TWO`** items use **5 options (`A`–`E`)**.
- Every distractor gets its own explicit per-letter explanation—never lump wrong options together.
- Write full, plain-English sentences (no telegraphic `=` / `;` / `+` shorthand outside code blocks).

---

## Single-Choice Item Template

**QXX (DX — `<Skill ID>`).** `<Production-operations scenario stating the incident, trace, metric, guardrail, or fleet constraint.>` Which fix best resolves this?
- A. `<Option A>`
- B. `<Option B>`
- C. `<Option C>`
- D. `<Option D>`

<details>
<summary>Answer & Rationale</summary>

- **Correct Answer:** **`B`**
- **Domain & Main Topic:** `DX` — `<Domain Name>` / `<Skill ID>: <Skill Name>`
- **Why Correct:** `<Plain-language explanation of the production mechanism and why option B resolves the root cause.>`
- **Why Other Options Are Incorrect:**
  - **A:** `<Specific technical reason option A fails or masks the symptom.>`
  - **C:** `<Specific technical reason option C fails or introduces risk.>`
  - **D:** `<Specific technical reason option D fails or violates the constraint.>`
- **When to Pick Which (Exam Hint):** `<Concise decision rule separating B from the closest look-alike option.>`

</details>

---

## Multiple-Response (`Select TWO`) Item Template

**QXX (DX — `<Skill ID>`).** `<Production scenario requiring two complementary reliability, observability, evaluation, or security controls.>` Which **TWO** actions should the team take? *(Select TWO.)*
- A. `<Option A>`
- B. `<Option B>`
- C. `<Option C>`
- D. `<Option D>`
- E. `<Option E>`

<details>
<summary>Answer & Rationale</summary>

- **Correct Answers:** **`A`, `D`**
- **Domain & Main Topic:** `DX` — `<Domain Name>` / `<Skill ID>: <Skill Name>`
- **Why Correct:** `<Explain why A and D together solve the production issue without duplicating effort.>`
- **Why Other Options Are Incorrect:**
  - **B:** `<Specific reason option B is wrong.>`
  - **C:** `<Specific reason option C is wrong.>`
  - **E:** `<Specific reason option E is wrong.>`
- **When to Pick Which (Exam Hint):** `<Decision cue separating the two required controls from plausible distractors.>`

</details>
