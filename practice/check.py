"""Check a workflow file. Standard library only.

    python practice/check.py m00/first-workflow
    python practice/check.py --file ../stockline-practice/.github/workflows/tests.yml
    python practice/check.py m09/first-stockline-pipeline --answer

The first form checks the file you repaired in the start folder of an exercise. The second one checks
any workflow with the general rules. With --answer, the published answer is checked. The file is only read: nothing runs, here or on GitHub.
Passing does not prove that a pipeline works or that it is secure.
"""
import argparse
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from scripts.workflow import workflow_errors  # noqa: E402

PRACTICE = ROOT / "practice"
EXERCISE_ID = re.compile(r"m[0-9]{2}/[a-z0-9]+(?:-[a-z0-9]+)*")


def read_exercise(name):
    if not EXERCISE_ID.fullmatch(name) or not (PRACTICE / name / "exercise.json").is_file():
        raise ValueError("unknown exercise: " + name)
    return json.loads((PRACTICE / name / "exercise.json").read_text(encoding="utf-8"))


def file_errors(path, exercise=None):
    return workflow_errors(path.read_text(encoding="utf-8"), exercise)


def exercise_files(exercise):
    """Yield each file that the learner edits, with what is expected from it: the main one, then "also"."""
    yield exercise["file"], exercise
    yield from exercise.get("also", {}).items()


def exercise_errors(folder, exercise, changed=None):
    """Check every file of the folder. "changed" gives another text to some of them."""
    errors = []
    for name, expected in exercise_files(exercise):
        text = (changed or {}).get(name) or (folder / name).read_text(encoding="utf-8")
        prefix = "" if name == exercise["file"] else name + ": "
        errors.extend(prefix + error for error in workflow_errors(text, expected))
    return errors


def main(arguments=None):
    parser = argparse.ArgumentParser(description="Check a workflow file without running it.")
    parser.add_argument("exercise", nargs="?", help="for example: m00/first-workflow")
    parser.add_argument("--file", type=Path, help="a workflow outside the start folder")
    parser.add_argument("--answer", action="store_true", help="check the published answer of the exercise")
    options = parser.parse_args(arguments)
    if not options.exercise and not options.file:
        parser.error("give an exercise, a --file or both")
    try:
        exercise = read_exercise(options.exercise) if options.exercise else None
        if options.file:
            print("Checking " + options.file.as_posix())
            errors = file_errors(options.file, exercise)
        else:
            folder = Path("practice", options.exercise, "answer" if options.answer else "start")
            print("Checking " + ", ".join((folder / name).as_posix() for name, _ in exercise_files(exercise)))
            errors = exercise_errors(ROOT / folder, exercise)
    except (OSError, ValueError) as error:
        errors = [str(error)]
    for error in errors:
        print("problem: " + error)
    print("Result: %d problem(s)." % len(errors) if errors else "Result: no problem found.")
    return bool(errors)


if __name__ == "__main__":
    raise SystemExit(main())
