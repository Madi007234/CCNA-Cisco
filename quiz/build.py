"""Build the offline quiz from the one user-provided question bank."""
import json
import re
from pathlib import Path


QUIZ = Path(__file__).resolve().parent


# Match only generated wrappers at the beginning of a source prompt.
PREFIX = re.compile(
    r"^(?:(?:Review|Variant)\s+[0-9]+(?:\s*\((?:week|module)\s+[0-9]+\))?"
    r"|(?:Week|Module)\s+[0-9]+"
    r"|Window TCP-[0-9]+|OSPF OSPF-[0-9]+|Route RT-[0-9]+|Flow TCP-[0-9]+"
    r"|Trunk VLAN-[0-9]+|Address IPv[46]-[0-9]+|STP STP-[0-9]+|Design IP[46]-[0-9]+"
    r"|Wildcard ACL-[0-9]+|Bundle EC-[0-9]+|ARP ARP-[0-9]+|Plan IPv[46]-[0-9]+"
    r"|Static RT-[0-9]+|Console CLI-[0-9]+|Case APP-[0-9]+|IPv[46] IP[46]-[0-9]+"
    r"|NAT pool-[0-9]+|SVI VLAN-[0-9]+|Ticket NF-[0-9]+|Frame ETH-[0-9]+"
    r"|Topology NF-[0-9]+|ACL (?:trace|interface)-[0-9]+):[ \t]*",
    re.IGNORECASE,
)


def display_prompt(prompt):
    cleaned = prompt
    while (match := PREFIX.match(cleaned)) is not None:
        cleaned = cleaned[match.end():]
    return cleaned if cleaned.strip() else prompt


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
    display_questions = []
    for question in questions:
        projected = {key: question[key] for key in ("id", "prompt", "choices", "correct", "explanation")}
        projected["prompt"] = display_prompt(question["prompt"])
        display_questions.append(projected)
    data = json.dumps({"questions": display_questions}, ensure_ascii=True, separators=(",", ":"))
    for char in "<>&":
        data = data.replace(char, f"\\u{ord(char):04x}")
    template = (QUIZ / "template.html").read_text(encoding="utf-8")
    if template.count("__ASSESSMENT_DATA__") != 1:
        raise ValueError("Expected one question bank placeholder")
    return template.replace("__ASSESSMENT_DATA__", data)


if __name__ == "__main__":
    (QUIZ / "index.html").write_text(build(), encoding="utf-8", newline="\n")
