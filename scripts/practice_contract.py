"""Prove that the exercise checker accepts each answer and rejects the start and every planted defect.

    python -m scripts.practice_contract          only reads the files
    python -m scripts.practice_contract --run    also runs the commands of each answer on a copy of Stockline
"""
import os
import platform
import re
import shutil
import subprocess
import sys
import tempfile
import venv
from pathlib import Path

from practice.check import PRACTICE, ROOT, exercise_errors, exercise_files, file_errors, read_exercise
from scripts.workflow import load



def bash():
    """The Bash of a runner. On Windows, plain "bash" would start the one of WSL, so take the one of Git."""
    git = shutil.which("git") if os.name == "nt" else None
    found = [folder / "bin" / "bash.exe" for folder in Path(git).parents] if git else []
    return next((str(path) for path in found if path.is_file()), "bash")


SHELLS = {"bash": [bash(), "--noprofile", "--norc", "-e", "-o", "pipefail", "-c"],
          "pwsh": ["pwsh", "-NoProfile", "-Command"]}


def names():
    return sorted(path.parent.relative_to(PRACTICE).as_posix() for path in PRACTICE.glob("*/*/exercise.json"))


def contract_errors(name):
    exercise = read_exercise(name)
    answer, problems = PRACTICE / name / "answer", []

    def compare(label, actual, expected):
        if actual != expected:
            problems.append("%s: %s: expected %r, got %r" % (name, label, expected, actual))

    compare("answer", exercise_errors(answer, exercise), [])
    for file, expected in exercise_files(exercise):
        if expected.get("kind") != "data":
            compare(file + ", general rules", file_errors(answer / file), [])
    if not exercise["startErrors"] or not exercise["defects"]:
        problems.append(name + ": the start or the planted defects are missing")
    compare("start", exercise_errors(PRACTICE / name / "start", exercise), exercise["startErrors"])
    for defect in exercise["defects"]:
        file = defect.get("file", exercise["file"])
        text = (answer / file).read_text(encoding="utf-8")
        if text.count(defect["find"]) != 1 or not defect["errors"]:
            problems.append("%s: %s: invalid planted defect" % (name, defect["name"]))
            continue
        changed = {file: text.replace(defect["find"], defect["replace"])}
        compare(defect["name"], exercise_errors(answer, exercise, changed), defect["errors"])
    return problems


def fill(text, expressions):
    """Replace each ${{ expression }} by the value that the exercise gives for it."""
    def value(match):
        if match[1] not in expressions:
            raise ValueError("exercise.json gives no value for the expression: " + match[1])
        return expressions[match[1]]
    return re.sub(r"\$\{\{\s*(.*?)\s*\}\}", value, text)


def run_errors(name):
    """Run the commands of each file of the answer."""
    return [error for file, expected in exercise_files(read_exercise(name)) if expected.get("kind") != "data"
            for error in run_file(name, file, expected)]


def run_file(name, file, exercise):
    """Run the commands of one file as its jobs would, in order, on a clean copy of Stockline for each job.

    exercise.json decides what can run here: "systems" (Linux by default), "expressions" (values for
    ${{ }}) and "notRun" (job or job.position of the steps that only GitHub can run, with the reason).
    """
    if platform.system() not in exercise.get("systems", ["Linux"]):
        return []
    default = "pwsh" if os.name == "nt" else "bash"
    skipped = exercise.get("notRun", {})
    workflow = load((PRACTICE / name / "answer" / file).read_text(encoding="utf-8"))
    # The steps of a composite action run like those of a job, which exercise.json calls "action".
    jobs = {"action": workflow["runs"]} if "runs" in workflow else workflow["jobs"]
    for job_name, job in jobs.items():
        if "steps" not in job:
            continue
        with tempfile.TemporaryDirectory() as folder:
            copy = shutil.copytree(ROOT / "stockline", Path(folder) / "stockline",
                                   ignore=shutil.ignore_patterns("__pycache__", "*.db"))
            environment = dict(os.environ)
            for variable in ("GITHUB_OUTPUT", "GITHUB_ENV", "GITHUB_STEP_SUMMARY"):
                environment[variable] = str(Path(folder) / variable)
                Path(environment[variable]).touch()
            environment["RUNNER_TEMP"] = folder
            if any("pip install" in step.get("run", "") for step in job["steps"]):
                # The packages of an exercise never go to the Python that runs this script.
                venv.create(Path(folder) / "venv", with_pip=True)
                programs = Path(folder) / "venv" / ("Scripts" if os.name == "nt" else "bin")
                environment["PATH"] = str(programs) + os.pathsep + environment["PATH"]
            for number, step in enumerate(job["steps"], 1):
                if "run" not in step or job_name in skipped or "%s.%d" % (job_name, number) in skipped:
                    continue
                expressions = exercise.get("expressions", {})
                for scope in (workflow, job, step):
                    environment.update({key: fill(value, expressions) for key, value in scope.get("env", {}).items()})
                script = fill(step["run"], expressions)
                result = subprocess.run(SHELLS[step.get("shell", default)] + [script],
                                        cwd=copy / step.get("working-directory", "."), env=environment,
                                        capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=300)
                if result.returncode:
                    return ["%s: %r failed:\n%s" % (name, script, (result.stdout + result.stderr)[-2000:])]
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
