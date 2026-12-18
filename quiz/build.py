"""Build the offline quiz from the one user-provided question bank."""
import json
from pathlib import Path


QUIZ = Path(__file__).resolve().parent


def build():
    bank = json.loads((QUIZ / "drive-bank.json").read_text(encoding="utf-8"))
    questions = bank["questions"]
    if not isinstance(bank["title"], str) or not questions:
        raise ValueError("Expected a named question bank")
    if any(not isinstance(q["id"], str) or not q["id"] or
           not isinstance(q["prompt"], str) or not isinstance(q["explanation"], str) or
           not isinstance(q["choices"], list) or
           any(not isinstance(choice, str) for choice in q["choices"]) or len(q["choices"]) < 2 or
           type(q["correct"]) is not int or not 0 <= q["correct"] < len(q["choices"])
           for q in questions):
        raise ValueError("Invalid question, choices, or answer")
    if len({q["id"] for q in questions}) != len(questions):
        raise ValueError("Duplicate question IDs")
    data = json.dumps({"questions": [{key: q[key] for key in
                       ("id", "prompt", "choices", "correct", "explanation")}
                       for q in questions]}, ensure_ascii=True, separators=(",", ":"))
    for char in "<>&":
        data = data.replace(char, f"\\u{ord(char):04x}")
    template = (QUIZ / "template.html").read_text(encoding="utf-8")
    if template.count("__ASSESSMENT_DATA__") != 1:
        raise ValueError("Expected one question bank placeholder")
    return template.replace("__ASSESSMENT_DATA__", data)


if __name__ == "__main__":
    (QUIZ / "index.html").write_text(build(), encoding="utf-8", newline="\n")
