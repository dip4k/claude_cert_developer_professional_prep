"""Parse CCDV-P Markdown question bank and mock exams into static web data."""

from __future__ import annotations

import json
import re
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parent.parent
DOCS_DIR = ROOT / "docs"

DOMAIN_NAMES: dict[str, str] = {
    "D1": "Advanced Agent Architecture",
    "D2": "Production Integration and Reliability",
    "D3": "Observability and Production Monitoring",
    "D4": "Advanced Debugging and Incident Response",
    "D5": "Evaluation Engineering and QA",
    "D6": "Cost and Latency Optimization",
    "D7": "Runtime Guardrails and Security",
    "D8": "Agent Fleet Operations",
}

DOMAIN_HEADING_RE = re.compile(r"^#{2,3}\s+Domain\s+(\d+)\b")
QUESTION_START_RE = re.compile(
    r"^(?:###\s+`?(?P<id2>[MQ]\d+)`?(?:\s*\(`?(?P<domain2>D\d+)(?:\.\d+)?[^)]*`?\))?|\*\*(?P<id>[MQ]\d+)(?:\s*\((?P<domain>D\d+)\))?\.\*\*)\s*(?P<rest>.*)$"
)
OPTION_RE = re.compile(r"^-\s+(?:\*\*)?(?P<letter>[A-E])\.(?:\*\*)?\s+(?P<text>.+)$")
ANSWER_HEADER_RE = re.compile(
    r"^(?:-\s+)?\*\*(?P<id>[MQ]\d+)(?::\s*|\s*—\s*Answer:\s*`?)(?P<ans>[A-E](?:\s*,\s*[A-E])*)[`.]*\*\*(?:\s*(?:—|-)\s*(?P<topic>.+))?.*$"
)
INCORRECT_ITEM_RE = re.compile(
    r"^\s*-\s+(?:\*\*(?P<letter>[A-E]):\*\*|`(?P<letter2>[A-E])`)\s*(?P<text>.+)$"
)


def _clean_title(raw_heading: str) -> str:
    title = raw_heading.lstrip("#").strip()
    title = re.sub(r"^[^\w`]+", "", title).strip()
    return title.replace("`", "")


def _infer_time_limit(item_count: int, title: str) -> int:
    match = re.search(r"(\d+)\s*Minutes?", title, re.IGNORECASE)
    if match:
        return int(match.group(1))
    if item_count >= 65:
        return 120
    if item_count >= 30:
        return 60
    return 55


def parse_exam_markdown(md_path: Path, exam_id: str) -> dict[str, Any]:
    """Parse a single Question-Bank or Mock-Exam Markdown file."""
    text = md_path.read_text(encoding="utf-8")
    lines = text.splitlines()

    title = md_path.stem
    for line in lines:
        if line.startswith("# "):
            title = _clean_title(line)
            break

    questions: list[dict[str, Any]] = []
    answers_meta: dict[str, dict[str, Any]] = {}

    current_domain = "Unknown"
    current_q: dict[str, Any] | None = None
    in_answer_section = False
    in_fence = False
    current_ans_id: str | None = None
    current_ans_sub: str | None = None

    def flush_question() -> None:
        nonlocal current_q
        if current_q is not None:
            current_q["prompt"] = "\n".join(current_q.pop("_prompt_lines")).strip()
            questions.append(current_q)
            current_q = None

    for line in lines:
        stripped = line.strip()

        if not in_answer_section and stripped.startswith("```"):
            in_fence = not in_fence
            if current_q is not None and not current_q["options"]:
                current_q["_prompt_lines"].append(line)
            continue

        if not in_fence and re.match(r"^##\s+.*Answer Key\b", stripped):
            flush_question()
            in_answer_section = True
            continue

        if in_answer_section and stripped.startswith("## "):
            break

        if not in_answer_section:
            if not in_fence:
                dom_match = DOMAIN_HEADING_RE.match(stripped)
                if dom_match:
                    current_domain = f"D{dom_match.group(1)}"
                    continue

                q_match = QUESTION_START_RE.match(stripped)
                if q_match:
                    flush_question()
                    q_id = q_match.group("id") or q_match.group("id2")
                    dom = q_match.group("domain") or q_match.group("domain2") or current_domain
                    rest = q_match.group("rest").strip()
                    multi = bool(re.search(r"\*\(Select TWO\.?\)\*", rest, re.IGNORECASE))
                    rest = re.sub(r"\s*\*\(Select TWO\.?\)\*\s*", " ", rest, flags=re.IGNORECASE).strip()
                    current_q = {
                        "id": q_id,
                        "domain": dom,
                        "domainName": DOMAIN_NAMES.get(dom, dom),
                        "multiSelect": multi,
                        "_prompt_lines": [rest] if rest else [],
                        "options": {},
                    }
                    continue

                opt_match = OPTION_RE.match(stripped)
                if opt_match and current_q is not None:
                    letter = opt_match.group("letter")
                    current_q["options"][letter] = opt_match.group("text").strip()
                    continue

                if stripped == "---" and current_q is not None:
                    flush_question()
                    continue

            if current_q is not None:
                if current_q["options"]:
                    if stripped:
                        last_key = list(current_q["options"].keys())[-1]
                        current_q["options"][last_key] += " " + stripped
                else:
                    if re.search(r"\*\(Select TWO\.?\)\*", line, re.IGNORECASE):
                        current_q["multiSelect"] = True
                        line_clean = re.sub(r"\s*\*\(Select TWO\.?\)\*\s*", " ", line, flags=re.IGNORECASE).strip()
                        if line_clean:
                            current_q["_prompt_lines"].append(line_clean)
                    else:
                        current_q["_prompt_lines"].append(line)
        else:
            ans_match = ANSWER_HEADER_RE.match(stripped)
            if ans_match:
                current_ans_id = ans_match.group("id")
                ans_letters = [a.strip() for a in ans_match.group("ans").split(",")]
                topic = (ans_match.group("topic") or "").strip().strip("*")
                answers_meta[current_ans_id] = {
                    "answer": sorted(ans_letters),
                    "topic": topic,
                    "whyCorrect": "",
                    "whyIncorrect": {},
                    "examHint": "",
                }
                current_ans_sub = None
                continue

            if current_ans_id is None:
                continue

            meta = answers_meta[current_ans_id]
            if "**Domain & Main Topic:**" in stripped:
                meta["topic"] = stripped.split("**Domain & Main Topic:**", 1)[1].strip()
            elif "**Why Correct:**" in stripped:
                current_ans_sub = "why_correct"
                meta["whyCorrect"] = stripped.split("**Why Correct:**", 1)[1].strip()
            elif "**Why Other Options Are Incorrect:**" in stripped:
                current_ans_sub = "why_incorrect"
            elif "**When to Pick Which (Exam Hint):**" in stripped:
                current_ans_sub = "hint"
                meta["examHint"] = stripped.split("**When to Pick Which (Exam Hint):**", 1)[1].strip()
            elif current_ans_sub == "why_incorrect":
                inc_match = INCORRECT_ITEM_RE.match(line)
                if inc_match:
                    ltr = inc_match.group("letter") or inc_match.group("letter2")
                    txt = inc_match.group("text").strip()
                    if inc_match.group("letter2"):
                        txt = f"`{ltr}` {txt}"
                    meta["whyIncorrect"][ltr] = txt
                elif stripped.startswith("- ") or stripped:
                    if meta["whyIncorrect"]:
                        last_letter = list(meta["whyIncorrect"].keys())[-1]
                        meta["whyIncorrect"][last_letter] += " " + stripped.lstrip("- ").strip()
            elif current_ans_sub == "why_correct" and stripped:
                meta["whyCorrect"] = (meta["whyCorrect"] + " " + stripped).strip()
            elif current_ans_sub == "hint" and stripped:
                line_clean = stripped.lstrip("- ").strip()
                meta["examHint"] = (meta["examHint"] + "\n" + line_clean).strip()

    flush_question()

    for q in questions:
        qid = q["id"]
        if qid not in answers_meta:
            raise ValueError(f"{md_path.name}: Missing answer key entry for {qid}")
        if len(q["options"]) < 4:
            raise ValueError(f"{md_path.name}: {qid} has fewer than 4 options ({len(q['options'])})")
        meta = answers_meta[qid]
        if q["multiSelect"] and len(meta["answer"]) != 2:
            raise ValueError(f"{md_path.name}: {qid} is Select TWO but answer has {meta['answer']}")
        q.update(meta)

    return {
        "id": exam_id,
        "source": md_path.relative_to(ROOT).as_posix(),
        "title": title,
        "timeLimitMinutes": _infer_time_limit(len(questions), title),
        "questionCount": len(questions),
        "questions": questions,
    }


def build_all_exams() -> dict[str, Any]:
    """Build the full dataset from Question-Bank and Mock-Exams."""
    sources: list[tuple[str, Path]] = [
        ("question-bank", ROOT / "Question-Bank" / "Questions.md"),
        ("mock-1", ROOT / "Mock-Exams" / "Mock-Exam-1.md"),
        ("mock-2", ROOT / "Mock-Exams" / "Mock-Exam-2.md"),
        ("mock-3", ROOT / "Mock-Exams" / "Mock-Exam-3.md"),
        ("mock-4", ROOT / "Mock-Exams" / "Mock-Exam-4.md"),
        ("mock-5", ROOT / "Mock-Exams" / "Mock-Exam-5.md"),
        ("mock-6", ROOT / "Mock-Exams" / "Mock-Exam-6.md"),
        ("mock-7", ROOT / "Mock-Exams" / "Mock-Exam-7-Full-Length.md"),
    ]

    exams = [parse_exam_markdown(path, eid) for eid, path in sources]
    total_questions = sum(e["questionCount"] for e in exams)
    return {
        "version": "CCDV-P Dec 2026",
        "passingScore": 720,
        "scaleMin": 100,
        "scaleMax": 1000,
        "domains": DOMAIN_NAMES,
        "totalQuestions": total_questions,
        "exams": exams,
    }


def main() -> None:
    DOCS_DIR.mkdir(parents=True, exist_ok=True)
    data = build_all_exams()

    json_path = DOCS_DIR / "exams-data.json"
    js_path = DOCS_DIR / "exams-data.js"

    json_text = json.dumps(data, indent=2, ensure_ascii=False)
    json_path.write_text(json_text + "\n", encoding="utf-8")
    js_path.write_text(f"window.CCDVF_EXAMS_DATA = {json_text};\n", encoding="utf-8")

    print(f"Generated {len(data['exams'])} exams ({data['totalQuestions']} total questions):")
    for exam in data["exams"]:
        print(f"  - {exam['id']}: {exam['questionCount']} items ({exam['timeLimitMinutes']} min) -> {exam['source']}")


if __name__ == "__main__":
    main()
