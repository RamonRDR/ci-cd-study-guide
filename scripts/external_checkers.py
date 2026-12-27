"""Run actionlint and zizmor, which know more rules than this guide's own checker.

Both are downloaded as fixed versions, and a file whose SHA-256 is not the expected one never runs.
They must accept this repository's workflows and every answer, and actionlint must find the problems
that an exercise says it finds. Neither of them runs a workflow.
"""
import hashlib
import io
import json
import platform
import subprocess
import sys
import tarfile
import tempfile
import urllib.request
import zipfile
from pathlib import Path

from practice.check import exercise_files

ROOT = Path(__file__).resolve().parents[1]
ACTIONLINT = "https://github.com/rhysd/actionlint/releases/download/v1.7.12/actionlint_1.7.12_"
ZIZMOR = "https://files.pythonhosted.org/packages/"
# (system, machine): one (address, SHA-256) for each tool.
DOWNLOADS = {
    ("Linux", "x86_64"): {
        "actionlint": (ACTIONLINT + "linux_amd64.tar.gz",
                       "8aca8db96f1b94770f1b0d72b6dddcb1ebb8123cb3712530b08cc387b349a3d8"),
        "zizmor": (ZIZMOR + "49/bf/89961bcb9034e7c25af39f6e9d65d37eff9314b49034c2e2bb70ae42d818/"
                   "zizmor-1.33.1-py3-none-manylinux_2_28_x86_64.whl",
                   "49eb92a95347e7da58c3123e4d5b297dbb6fe8ecc328e9db68df14c08e25e151")},
    ("Windows", "AMD64"): {
        "actionlint": (ACTIONLINT + "windows_amd64.zip",
                       "6e7241b51e6817ea6a047693d8e6fed13b31819c9a0dd6c5a726e1592d22f6e9"),
        "zizmor": (ZIZMOR + "35/ee/24f1d8f12ea4df22658978dfbe3d6cdfb01b5420f17a56c1735130f6342f/"
                   "zizmor-1.33.1-py3-none-win_amd64.whl",
                   "1ebbb1111f5d98e6d0a3643afed1d808f880c7b7cbe671b0d08f37a26f0b7b0b")},
}


def extract(name, data, sha256, folder):
    """Check the archive, then write only the program into the folder and return its path."""
    actual = hashlib.sha256(data).hexdigest()
    if actual != sha256:
        raise ValueError("%s: expected SHA-256 %s, got %s" % (name, sha256, actual))
    if data[:2] == b"PK":
        with zipfile.ZipFile(io.BytesIO(data)) as archive:
            member = next(m for m in archive.namelist() if m.rsplit("/", 1)[-1] in (name, name + ".exe"))
            program = archive.read(member)
    else:
        with tarfile.open(fileobj=io.BytesIO(data)) as archive:
            member = name
            program = archive.extractfile(name).read()
    path = Path(folder) / member.rsplit("/", 1)[-1]
    path.write_bytes(program)
    path.chmod(0o755)
    return path


def download(name, folder):
    system = (platform.system(), platform.machine())
    if system not in DOWNLOADS:
        raise ValueError("no pinned %s for %s %s" % ((name,) + system))
    address, sha256 = DOWNLOADS[system][name]
    with urllib.request.urlopen(address, timeout=60) as response:
        return extract(name, response.read(), sha256, folder)


def call(command):
    result = subprocess.run([str(part) for part in command], cwd=ROOT, capture_output=True, text=True,
                            encoding="utf-8", errors="replace", timeout=120)
    return result.returncode, result.stdout + result.stderr


def check(actionlint, zizmor):
    # Without shellcheck and pyflakes, the result does not depend on what the machine has installed.
    lint = [actionlint, "-no-color", "-shellcheck=", "-pyflakes=",
            # An exercise is one file: the workflow or the action that it calls is in the lesson, not beside it.
            "-ignore", "could not read reusable workflow file", "-ignore", "neither action.yaml nor action.yml"]
    exercises = {path.parent: json.loads(path.read_text(encoding="utf-8"))
                 for path in sorted((ROOT / "practice").glob("*/*/exercise.json"))}
    data = {folder / "answer" / name for folder, exercise in exercises.items()
            for name, expected in exercise_files(exercise) if expected.get("kind") == "data"}
    correct = sorted((ROOT / ".github/workflows").glob("*.yml")) + sorted((ROOT / "practice").glob("*/*/answer/*.yml"))
    # actionlint reads workflows; zizmor also reads composite actions.
    workflows = [path for path in correct if path.name != "action.yml" and path not in data]
    problems = []
    for name, command, files in (("actionlint", lint, workflows), ("zizmor", [zizmor, "--offline", "--no-progress"], correct)):
        code, output = call(command + files)
        print("%s: %d correct files, exit code %d" % (name, len(files), code))
        if code:
            problems.append(output)
    for folder, exercise in exercises.items():
        expected = exercise.get("actionlint", [])
        if expected:
            code, output = call(lint + [folder / "start" / exercise["file"]])
            found = code == 1 and all(message in output for message in expected)
            print("%s  actionlint finds the problems of %s" % ("ok" if found else "FAILED", folder.name))
            if not found:
                problems.append(output)
    return problems


def main():
    with tempfile.TemporaryDirectory() as folder:
        problems = check(download("actionlint", folder), download("zizmor", folder))
    for problem in problems:
        print(problem, file=sys.stderr)
    print("External checkers: %d errors." % len(problems))
    return bool(problems)


if __name__ == "__main__":
    raise SystemExit(main())
