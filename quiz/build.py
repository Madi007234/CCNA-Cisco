"""Build a standalone quiz from the repository's original assessment banks."""
import json
from pathlib import Path

QUIZ = Path(__file__).resolve().parent
ROOT = QUIZ.parent


def build():
    banks = []
    for path in sorted((ROOT / "course" / "assessments").glob("*.json")):
        bank = json.loads(path.read_text(encoding="utf-8"))
        questions = bank["questions"]
        if not questions:
            raise ValueError(f"Empty question bank: {path.name}")
        if any(type(q["correct"]) is not int or not 0 <= q["correct"] < len(q["choices"])
               or len(q["choices"]) < 2 for q in questions):
            raise ValueError(f"Invalid choices or answer: {path.name}")
        banks.append({"id": path.stem, "title": bank["title"], "questions": questions})
    if not banks:
        raise ValueError("No assessment banks found")
    data = json.dumps(banks, ensure_ascii=True, separators=(",", ":"))
    for char in "<>&":
        data = data.replace(char, f"\\u{ord(char):04x}")
    template = (QUIZ / "template.html").read_text(encoding="utf-8")
    if template.count("__ASSESSMENT_DATA__") != 1:
        raise ValueError("Expected one assessment placeholder")
    return template.replace("__ASSESSMENT_DATA__", data)


if __name__ == "__main__":
    (QUIZ / "index.html").write_text(build(), encoding="utf-8", newline="\n")
