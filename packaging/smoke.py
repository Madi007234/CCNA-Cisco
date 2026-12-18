"""Run against the installed wheel, outside the checkout."""
from pathlib import Path
from subprocess import run
from sys import executable
from tempfile import TemporaryDirectory
import json

from ccna.cli import ROOT


def cli(*args, **kwargs):
    return run([executable, "-X", "utf8", "-m", "ccna", *args], check=True,
               capture_output=True, text=True, encoding="utf-8", **kwargs)


with TemporaryDirectory() as tmp:
    work = Path(tmp)
    assert ROOT.name == "data", ROOT
    listing = cli("list", cwd=work).stdout.splitlines()
    assert sum(line.startswith("lab ") for line in listing) == 6, listing
    assert sum(line.startswith("quiz ") for line in listing) == 18, listing
    result = cli("console", "router-dual-stack", "R1", "--output",
                 str(work), input=":save\n:quit\n", cwd=work)
    assert "Saved:" in result.stdout and (work / "R1.cfg").is_file()
    quiz = ROOT / "course" / "assessments" / "itn-midterm.json"
    answers = {q["id"]: q["correct"] + 1
               for q in json.loads(quiz.read_text(encoding="utf-8"))["questions"]}
    (work / "answers.json").write_text(json.dumps(answers), encoding="utf-8")
    assert "10/10" in cli("quiz", "itn-midterm", "--answers", "answers.json", cwd=work).stdout
