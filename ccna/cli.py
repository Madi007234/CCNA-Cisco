"""Console entry points for the CCNA Cisco study kit."""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path
from .grade import load_lab, read_text, read_json, safe_key, score_device, score_lab, validate_quiz
from .ios import parse

PACKAGE_DIR = Path(__file__).resolve().parent
ROOT = PACKAGE_DIR / "data" if (PACKAGE_DIR / "data" / "labs").is_dir() else PACKAGE_DIR.parent

def print_report(result: dict) -> None:
    print(f'{result["title"]}: {result["earned"]}/{result["possible"]}')
    for device in result["devices"]:
        print(f'  {device["device"]}: {device["earned"]}/{device["possible"]}')
        if device["missing"]:
            print("    Device configuration file is missing.")
        for check in device["checks"]:
            mark = "OK" if check["passed"] else "FIX"
            msg = "" if check["passed"] else " - " + check["hint"]
            print(f'    [{mark}] {check["id"]}{msg}')
        for note in device["notes"]:
            print(f'    Line {note["line"]}: {note["message"]}')

def run_console(labname: str, device: str, output: Path) -> int:
    rubric = load_lab(ROOT, labname)
    device = safe_key(device)
    if device not in rubric["devices"]:
        raise ValueError("This lab does not contain that device.")
    if output.is_symlink():
        raise ValueError("The output directory must not be a symbolic link.")
    outpath = output / f"{device}.cfg"
    starter = ROOT / "labs" / labname / "starter" / f"{device}.cfg"
    cfg = parse(read_text(outpath if outpath.is_file() else starter))
    if cfg.issues:
        print(f"Unsupported lines in the starting configuration: {len(cfg.issues)}.")
    cfg.level, cfg.mode = ">", "global"
    print(f'{rubric["title"]} / {device}. :grade to score, :save to save, :quit to exit.')
    while True:
        try:
            command = input(cfg.prompt + " ")
        except (EOFError, KeyboardInterrupt):
            print()
            return 0
        if command.strip() == ":quit":
            return 0
        if command.strip() == ":grade":
            result = score_device(device, rubric["devices"][device]["checks"], cfg)
            print_report({"title":rubric["title"],"earned":result["earned"],"possible":result["possible"],"devices":[result]})
        elif command.strip() == ":save":
            if outpath.is_symlink():
                raise ValueError("The output file must not be a symbolic link.")
            output.mkdir(parents=True, exist_ok=True)
            outpath.write_text(cfg.render(),encoding="utf-8")
            print(f"Saved: {outpath}")
        elif command.strip():
            reply = cfg.line(command)
            if reply:
                print(reply)

def quiz(name: str, answer_file: Path | None) -> int:
    data = read_json(ROOT / "course" / "assessments" / (safe_key(name) + ".json"))
    questions = validate_quiz(data)
    answers = read_json(answer_file) if answer_file else None
    bad = set(answers or {}) - {q["id"] for q in questions}
    if bad:
        raise ValueError("The answer file contains unknown question IDs.")
    total=0
    for q in questions:
        if answers is None:
            print(q["prompt"])
            for n, choice in enumerate(q["choices"], 1):
                print(f"  {n}. {choice}")
            try:
                answer=int(input("Choice: "))
            except ValueError:
                answer=None
        else:
            answer=answers.get(q["id"])
        ok=type(answer) is int and answer==q["correct"]+1
        total+=int(ok)
        print(f'{q["id"]}: {"correct" if ok else "incorrect"}. {q["explanation"]}')
    print(f'{data["title"]}: {total}/{len(questions)}')
    return int(total!=len(questions))

def main(argv: list[str] | None = None) -> int:
    parser=argparse.ArgumentParser(prog="ccna",description="Cisco IOS practice console, configuration grading, and quizzes.")
    commands=parser.add_subparsers(dest="action",required=True)
    commands.add_parser("list",help="list labs and quizzes")
    g=commands.add_parser("grade",help="grade *.cfg files")
    g.add_argument("lab")
    g.add_argument("folder",type=Path)
    g.add_argument("--json",type=Path,help="new JSON report file")
    console=commands.add_parser("console",help="enter IOS commands")
    console.add_argument("lab")
    console.add_argument("device")
    console.add_argument("--output",type=Path,default=Path("submissions"))
    q=commands.add_parser("quiz",help="take a practice quiz")
    q.add_argument("name")
    q.add_argument("--answers",type=Path)
    args=parser.parse_args(argv)
    try:
        if args.action=="list":
            for path in sorted((ROOT/"labs").glob("*/lab.json")):
                print(f'lab  {path.parent.name:<24} {read_json(path)["title"]}')
            for path in sorted((ROOT/"course"/"assessments").glob("*.json")):
                print(f'quiz {path.stem:<24} {read_json(path)["title"]}')
            return 0
        if args.action=="console":
            return run_console(args.lab,args.device,args.output)
        if args.action=="quiz":
            return quiz(args.name,args.answers)
        result=score_lab(load_lab(ROOT,args.lab),args.folder)
        print_report(result)
        if args.json:
            with args.json.open("x",encoding="utf-8") as stream:
                json.dump(result,stream,ensure_ascii=False,indent=2)
                stream.write("\n")
        return int(result["earned"]!=result["possible"])
    except (ValueError, OSError, EOFError) as exc:
        print(f"Error: {exc}",file=sys.stderr)
        return 2

if __name__=="__main__":
    raise SystemExit(main())
