"""Prove that the exercise checker accepts each answer and rejects the start and every planted defect.

    python -m scripts.practice_contract          only reads the files
    python -m scripts.practice_contract --run    also runs the commands of each answer on a copy of Stockline
"""
import os
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

from practice.check import PRACTICE, ROOT, file_errors, read_exercise
from scripts.workflow import load, workflow_errors


def names():
    return sorted(path.parent.relative_to(PRACTICE).as_posix() for path in PRACTICE.glob("*/*/exercise.json"))


def contract_errors(name):
    exercise = read_exercise(name)
    folder = PRACTICE / name
    answer = folder / "answer" / exercise["file"]
    problems = []

    def compare(label, actual, expected):
        if actual != expected:
            problems.append("%s: %s: expected %r, got %r" % (name, label, expected, actual))

    compare("answer", file_errors(answer, exercise), [])
    compare("answer, general rules", file_errors(answer), [])
    if not exercise["startErrors"] or not exercise["defects"]:
        problems.append(name + ": the start or the planted defects are missing")
    compare("start", file_errors(folder / "start" / exercise["file"], exercise), exercise["startErrors"])
    text = answer.read_text(encoding="utf-8")
    for defect in exercise["defects"]:
        if text.count(defect["find"]) != 1 or not defect["errors"]:
            problems.append("%s: %s: invalid planted defect" % (name, defect["name"]))
            continue
        compare(defect["name"], workflow_errors(text.replace(defect["find"], defect["replace"]), exercise),
                defect["errors"])
    return problems


def run_errors(name):
    """Run each command of the answer, as its job would, with the shell that the runner uses by default."""
    shell = ["pwsh", "-NoProfile", "-Command"] if os.name == "nt" else ["bash", "-e", "-c"]
    workflow = load((PRACTICE / name / "answer" / read_exercise(name)["file"]).read_text(encoding="utf-8"))
    for job in workflow["jobs"].values():
        with tempfile.TemporaryDirectory() as folder:
            # Every job starts on a clean machine.
            copy = shutil.copytree(ROOT / "stockline", Path(folder) / "stockline",
                                   ignore=shutil.ignore_patterns("__pycache__", "*.db"))
            for step in job["steps"]:
                if "run" not in step:
                    continue
                result = subprocess.run(shell + [step["run"]], cwd=copy, capture_output=True, text=True,
                                        encoding="utf-8", errors="replace", timeout=120)
                if result.returncode:
                    return ["%s: %r failed:\n%s" % (name, step["run"], (result.stdout + result.stderr)[-2000:])]
    return []


def main():
    problems = []
    for name in names():
        found = contract_errors(name)
        if "--run" in sys.argv[1:] and not found:
            found = run_errors(name)
        print(("ok  " if not found else "FAILED  ") + name)
        problems.extend(found)
    for problem in problems:
        print(problem, file=sys.stderr)
    print("Practice contract: %d exercises, %d errors." % (len(names()), len(problems)))
    return bool(problems)


if __name__ == "__main__":
    raise SystemExit(main())
