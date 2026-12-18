"""Validate trusted rubrics and score local text files."""
from __future__ import annotations

import json
import re
from pathlib import Path
from .ios import MAX_BYTES, MODE, Config, norm, allowed, parse

KEY = re.compile(r"[A-Za-z0-9][A-Za-z0-9_-]{0,48}")

def safe_key(name: str) -> str:
    if not isinstance(name, str) or not KEY.fullmatch(name):
        raise ValueError("Имя содержит неподдерживаемые символы.")
    return name

def read_text(path: Path) -> str:
    with path.open("rb") as stream:
        raw = stream.read(MAX_BYTES + 1)
    if len(raw) > MAX_BYTES:
        raise ValueError("Файл больше 256 КиБ.")
    return raw.decode("utf-8-sig")

def read_json(path: Path) -> dict:
    data = json.loads(read_text(path))
    if not isinstance(data, dict):
        raise ValueError("Ожидается объект JSON.")
    return data

def load_lab(course: Path, name: str) -> dict:
    return validate_lab(read_json(course / "labs" / safe_key(name) / "lab.json"))

def validate_lab(data: dict) -> dict:
    if not isinstance(data.get("title"), str) or not data["title"].strip():
        raise ValueError("В задании нет заголовка.")
    devices = data.get("devices")
    if not isinstance(devices, dict) or not 1 <= len(devices) <= 24:
        raise ValueError("В задании должно быть от 1 до 24 устройств.")
    for device, entry in devices.items():
        safe_key(device)
        checks = entry.get("checks") if isinstance(entry, dict) else None
        if not isinstance(checks, list) or not 1 <= len(checks) <= 100:
            raise ValueError("У устройства должен быть список проверок.")
        seen = set()
        for check in checks:
            if not isinstance(check, dict):
                raise ValueError("Некорректное правило проверки.")
            key = safe_key(check.get("id"))
            if key in seen:
                raise ValueError("ID проверки повторяется.")
            seen.add(key)
            if not all(isinstance(check.get(f), str) and check[f].strip() for f in ("mode", "command", "hint")):
                raise ValueError("У каждой проверки нужны режим, команда и подсказка.")
            mode, command = norm(check["mode"]), norm(check["command"])
            if (mode != "global" and not MODE.fullmatch(mode)) or not allowed(mode, command):
                raise ValueError(f"Рубрика использует неподдерживаемую команду или режим: {device}/{key}.")
            if "before" in check and (not isinstance(check["before"], str) or not allowed(mode, norm(check["before"]))):
                raise ValueError("Некорректная ссылка на следующую команду.")
            points = check.get("points")
            if type(points) is not int or not 1 <= points <= 100:
                raise ValueError("Вес проверки должен быть целым числом от 1 до 100.")
    return data

def score_device(device: str, checks: list[dict], config: Config, missing: bool = False) -> dict:
    rows = []
    for check in checks:
        passed = not missing and config.has(check["mode"], check["command"])
        if passed and "before" in check:
            passed = config.before(check["mode"], check["command"], check["before"])
        rows.append({"id":check["id"], "passed":passed, "points":check["points"], "hint":check["hint"]})
    return {
        "device":device, "earned":sum(row["points"] for row in rows if row["passed"]),
        "possible":sum(row["points"] for row in rows), "missing":missing,
        "checks":rows, "notes":[{"line":n,"message":msg} for n,msg in config.issues[:20]]
    }

def score_lab(data: dict, folder: Path) -> dict:
    results = []
    for device, entry in data["devices"].items():
        path = folder / (device + ".cfg")
        if path.is_symlink():
            raise ValueError("Конфигурации должны быть обычными файлами, не ссылками.")
        exists = path.is_file()
        config = parse(read_text(path)) if exists else Config()
        results.append(score_device(device, entry["checks"], config, missing=not exists))
    return {"title":data["title"],
            "earned":sum(row["earned"] for row in results),
            "possible":sum(row["possible"] for row in results), "devices":results}

def validate_quiz(data: dict) -> list:
    questions = data.get("questions")
    if not isinstance(data.get("title"), str) or not isinstance(questions, list) or not 1<=len(questions)<=150:
        raise ValueError("Некорректный тест.")
    ids=set()
    for q in questions:
        if not isinstance(q, dict) or not all(isinstance(q.get(k),str) and q[k].strip()
                                              for k in ("id","prompt","explanation")):
            raise ValueError("Некорректный вопрос.")
        key=safe_key(q["id"])
        opts=q.get("choices")
        correct=q.get("correct")
        if key in ids or not isinstance(opts,list) or not 2<=len(opts)<=8 or not all(
            isinstance(x,str) and x.strip() for x in opts
        ) or len(set(opts)) != len(opts) or type(correct) is not int or not 0<=correct<len(opts):
            raise ValueError("Некорректные варианты или повторяющийся вопрос.")
        ids.add(key)
    return questions
