import hashlib
import io
import re
import tarfile
import tempfile
import unittest
import zipfile
from contextlib import redirect_stdout
from pathlib import Path

from practice.check import PRACTICE, ROOT, exercise_errors, exercise_files, main, read_exercise
from scripts.external_checkers import DOWNLOADS, extract
from scripts.practice_contract import contract_errors, fill, names
from scripts.workflow import Unreadable, load, step_errors, workflow_errors

GOOD = (PRACTICE / "m00/first-workflow/answer/tests.yml").read_text(encoding="utf-8")


class ReaderTests(unittest.TestCase):
    def test_structures(self):
        text = """on: [push, pull_request]   # two triggers
env: {}
jobs:
  a:
    needs:
    - x
    - y
    if: "a # b"
    runs-on: ["x", 'y', z]
    steps:
      - run: |
          one   # part of the text

            two
        name: First
      -
        run: |-
          other
          text
      - plain
"""
        self.assertEqual(load(text), {
            "on": ["push", "pull_request"], "env": {},
            "jobs": {"a": {"needs": ["x", "y"], "if": "a # b", "runs-on": ["x", "y", "z"], "steps": [
                {"run": "one   # part of the text\n\n  two", "name": "First"}, {"run": "other\ntext"}, "plain"]}}})

    def test_unreadable(self):
        for text, line in (("", 1), ("# only a comment\n", 1), ("  on: push\n", 1), ("- a\n", 1), ("on: push\n\tjobs: x\n", 2),
                           ("on: push\n   jobs: x\n", 2), ("a: 1\na: 2\n", 2), ("a:\n  - x\n  b: 1\n", 3),
                           ("a: 'x\n", 1), ("a: {b: 1}\n", 1), ("a: &x y\n", 1), ("a: [b, [c]]\n", 1), ("a: b: c\n", 1), ("a: ['b, c']\n", 1),
                           ("a: >\n  b\n\n  c\n", 1), ("a: |2\n  b\n", 1), ("just text\n", 1)):
            with self.subTest(text=text), self.assertRaisesRegex(Unreadable, "^line %d: " % line):
                load(text)


class RuleTests(unittest.TestCase):
    def test_general_rules_accept_named_permissions(self):
        self.assertEqual(workflow_errors(GOOD), [])
        self.assertEqual(workflow_errors(GOOD.replace("contents: read", "packages: write")), [])
        self.assertEqual(workflow_errors(GOOD.replace("permissions:\n  contents: read", "permissions: read-all")),
                         ["permission not needed: read-all"])

    def test_permissions_of_a_job(self):
        text = GOOD.replace("    timeout-minutes: 5\n", "    timeout-minutes: 5\n    permissions:\n      issues: write\n")
        self.assertEqual(workflow_errors(text), [])
        self.assertEqual(workflow_errors(text, {"permissions": {"contents": "read"}}),
                         ["job test: permission not needed: issues: write"])

    def test_malformed_parts_are_reported(self):
        for old, new, expected in (
                ("on:\n  push:\n    branches: [main]\n  pull_request:\n", "", "no trigger: on"),
                ("timeout-minutes: 5", "timeout-minutes: soon", "job test: timeout-minutes must be a whole number of minutes"),
                ("run: python", "uses: ./local\n        run: python", "job test, step 3: use exactly one of uses and run")):
            with self.subTest(new=new):
                self.assertIn(old, GOOD)
                self.assertEqual(workflow_errors(GOOD.replace(old, new)), [expected])
        head = GOOD.split("jobs:")[0]
        for jobs, expected in (("", "no jobs"), ("jobs:\n", "no jobs"), ("jobs:\n  a: text\n", "job a: a job must be a mapping")):
            with self.subTest(jobs=jobs):
                self.assertEqual(workflow_errors(head + jobs), [expected])
        self.assertIn("job a: no steps", workflow_errors(head + "jobs:\n  a:\n    steps: text\n"))
        self.assertIn("job a, step 1: a step must be a mapping",
                      workflow_errors(head + "jobs:\n  a:\n    steps:\n      - text\n", {"commands": ["x"]}))

    def test_checkout_must_be_in_the_same_job(self):
        text = GOOD + "  other:\n    runs-on: ubuntu-latest\n    timeout-minutes: 5\n    steps:\n      - run: make\n"
        self.assertEqual(workflow_errors(text, {"commands": ["make"]}),
                         ["job other, step 1: the code is not on the runner yet"])

    def test_values(self):
        for path, value, expected in (
                ("on.push.branches", ["main"], []),
                ("jobs.test.steps.2.name", "Run the tests", []),
                ("jobs.test.if", None, []),
                ("jobs.test.needs", "lint", ["jobs.test.needs: expected lint, found (nothing)"]),
                ("on.push.branches", None, ['on.push.branches: expected (nothing), found ["main"]']),
                ("jobs.test.steps.9.run", "x", ["jobs.test.steps.9.run: expected x, found (nothing)"])):
            with self.subTest(path=path, value=value):
                self.assertEqual(workflow_errors(GOOD, {"values": {path: value}}), expected)

    def test_images_need_a_tag_and_a_digest(self):
        digest = "@sha256:" + "a" * 64
        text = GOOD.replace("    timeout-minutes: 5\n", "    timeout-minutes: 5\n    container: %s\n    services:\n      db:\n        image: %s\n")
        self.assertEqual(workflow_errors(text % (("python:3.12" + digest,) * 2)), [])
        self.assertEqual(workflow_errors(text % ("python:3.12", "postgres" + digest)),
                         ["job test: image without a tag and a digest: db: postgres" + digest,
                          "job test: image without a tag and a digest: container: python:3.12"])

    def test_a_failure_may_be_allowed_by_an_expression_only(self):
        text = GOOD.replace("    timeout-minutes: 5\n", "    timeout-minutes: 5\n    continue-on-error: %s\n")
        self.assertEqual(workflow_errors(text % "${{ matrix.experimental }}"), [])
        self.assertEqual(workflow_errors(text % "true"), ["job test: continue-on-error hides a failure"])

    def test_text_from_outside_never_enters_a_command(self):
        for value, problem in (("github.event.issue.title", "text from outside"), ("github.head_ref", "text from outside"),
                               ("github.ref_name", "text from outside"), ("secrets.KEY", "secret")):
            with self.subTest(value=value):
                step = {"run": 'echo "${{ %s }}"' % value}
                self.assertEqual(step_errors(step, "here"), ["here: %s inside the command: %s" % (problem, value)])
                self.assertEqual(step_errors({"run": 'echo "$VALUE"', "env": {"VALUE": "${{ %s }}" % value}}, "here"), [])

    def test_inputs_and_reusable_workflows(self):
        text = ("on: push\npermissions: {}\njobs:\n  check:\n    uses: %s\n    with:\n      system: ubuntu-latest\n%s"
                "  after:\n    needs: check\n    runs-on: ubuntu-latest\n    timeout-minutes: 5\n    steps:\n      - run: %s\n")
        fixed = "ana/shared/.github/workflows/check.yml@" + "a" * 40
        for called in ("./.github/workflows/check.yml", fixed):
            self.assertEqual(workflow_errors(text % (called, "", "echo done")), [])
        self.assertEqual(workflow_errors(text % ("ana/shared/.github/workflows/check.yml@v1", "    secrets: inherit\n    timeout-minutes: 5\n",
                                                 "echo ${{ inputs.a-name }}")),
                         ["job check: this key does not work together with uses: timeout-minutes",
                          "job check: reusable workflow without a full commit SHA: ana/shared/.github/workflows/check.yml@v1",
                          "job check: secrets: inherit gives every secret",
                          "job after, step 1: text from outside inside the command: inputs.a-name"])

    def test_composite_actions(self):
        text = ("name: Check\ndescription: One check\nruns:\n  using: composite\n  steps:\n    - shell: bash\n"
                "      env:\n        NAME: ${{ inputs.name }}\n      run: echo \"$NAME\"\n")
        self.assertEqual(workflow_errors(text, {"commands": ['echo "$NAME"']}), [])
        self.assertEqual(workflow_errors(text.replace("description: One check", "on: push").replace("shell: bash", "id: check")
                                         .replace('"$NAME"', "${{ inputs.name }}"), {"commands": ["ls"]}),
                         ["unknown key: on", "missing key: description",
                          "action, step 1: text from outside inside the command: inputs.name",
                          "action, step 1: a run of an action needs a shell", "missing command: ls"])
        self.assertEqual(workflow_errors("name: A\ndescription: B\nruns:\n  using: node24\n"),
                         ["runs: expected using: composite and a list of steps"])

    def test_a_trusted_trigger_does_not_download_the_code_of_a_pull_request(self):
        text = ("on: %s\npermissions: {}\njobs:\n  one:\n    runs-on: ubuntu-latest\n    timeout-minutes: 5\n    steps:\n"
                "      - uses: actions/checkout@" + "a" * 40 + "\n        with:\n          ref: ${{ %s }}\n")
        head = "github.event.pull_request.head.sha"
        self.assertEqual(workflow_errors(text % ("pull_request_target", head)),
                         ["pull_request_target downloads the code of a pull request: job one, step 1"])
        self.assertEqual(workflow_errors(text % ("pull_request", head)), [])
        self.assertEqual(workflow_errors(text % ("pull_request_target", "github.sha")), [])

    def test_expressions_need_a_value(self):
        self.assertEqual(fill("a ${{ matrix.os }} ${{x}}", {"matrix.os": "b", "x": "c"}), "a b c")
        with self.assertRaisesRegex(ValueError, "secrets.X"):
            fill("${{ secrets.X }}", {})

    def test_exercises(self):
        self.assertTrue(names())
        for name in names():
            with self.subTest(name=name):
                self.assertEqual(contract_errors(name), [])


class VulnerableExampleTests(unittest.TestCase):
    """AGENTS.md: a vulnerable example is marked in the file and in the page that links it."""
    ERRORS = re.compile("inside the command|downloads the code of a pull request")
    FILE = re.compile("vulnerable|bad example", re.IGNORECASE)
    PAGE = {"": "vulnerable|bad example", ".pt-BR": "vulnerável|exemplo ruim", ".es": "vulnerable|mal ejemplo"}

    def test_vulnerable_starts_are_marked(self):
        found = []
        for name in names():
            exercise, (module, slug) = read_exercise(name), name.split("/")
            for file, expected in exercise_files(exercise):
                text = (PRACTICE / name / "start" / file).read_text(encoding="utf-8")
                if not self.ERRORS.search("\n".join(workflow_errors(text, expected))):
                    continue
                found.append(name)
                with self.subTest(name=name, file=file):
                    self.assertRegex(text.split("\n")[0], self.FILE)
                folder = {"m09": "projects/" + slug, "m11": "challenges"}.get(module, "modules/" + name)
                for language, mark in self.PAGE.items():
                    page = (ROOT / folder / ("README%s.md" % language)).read_text(encoding="utf-8")
                    start = page.index("practice/check.py " + name)
                    with self.subTest(name=name, page=language or "en"):
                        self.assertRegex(page[max(0, start - 1500):start].lower(), mark)
        self.assertGreater(len(found), 8)


class CommandTests(unittest.TestCase):
    def run_main(self, *arguments):
        output = io.StringIO()
        with redirect_stdout(output):
            failed = main(list(arguments))
        return failed, output.getvalue()

    def test_unknown_exercises_are_refused(self):
        for name in ("m00/unknown", "../stockline", "m00", "m00/first-workflow/"):
            with self.subTest(name=name), self.assertRaises(ValueError):
                read_exercise(name)

    def test_start_is_reported_as_broken(self):
        failed, output = self.run_main("m00/first-workflow")
        self.assertTrue(failed)
        self.assertIn("Result: 3 problem(s).", output)

    def test_other_files(self):
        answer = str(PRACTICE / "m00/first-workflow/answer/tests.yml")
        self.assertFalse(self.run_main("m00/first-workflow", "--file", answer)[0])
        self.assertFalse(self.run_main("--file", str(ROOT / ".github/workflows/quality.yml"))[0])
        failed, output = self.run_main("--file", "no-such-file.yml")
        self.assertTrue(failed)
        self.assertIn("Result: 1 problem(s).", output)


class SeveralFilesTests(unittest.TestCase):
    exercise = {"file": "a.yml", "kind": "data", "values": {"version": "2"},
                "also": {"b.yml": {"values": {"jobs.a.steps.0.run": "ls"}}}}
    workflow = ("on: push\npermissions: {}\njobs:\n  a:\n    runs-on: ubuntu-latest\n    timeout-minutes: 5\n"
                "    steps:\n      - run: ls\n")

    def test_each_file_has_its_own_rules(self):
        with tempfile.TemporaryDirectory() as folder:
            Path(folder, "a.yml").write_text("version: 2\n", encoding="utf-8")
            Path(folder, "b.yml").write_text(self.workflow, encoding="utf-8")
            self.assertEqual(exercise_errors(Path(folder), self.exercise), [])
            changed = {"a.yml": "version: 1\n", "b.yml": self.workflow.replace("run: ls", "run: pwd")}
            self.assertEqual(exercise_errors(Path(folder), self.exercise, changed),
                             ["version: expected 2, found 1", "b.yml: jobs.a.steps.0.run: expected ls, found pwd"])

    def test_the_published_answer(self):
        failed, output = CommandTests.run_main(self, "m00/first-workflow", "--answer")
        self.assertFalse(failed)
        self.assertIn("m00/first-workflow/answer/tests.yml", output)


class ExternalCheckerTests(unittest.TestCase):
    def archives(self):
        packed = io.BytesIO()
        with zipfile.ZipFile(packed, "w") as archive:
            archive.writestr("a/LICENSE", b"text")
            archive.writestr("a/tool.exe", b"program")
        yield packed.getvalue(), "tool.exe"
        packed = io.BytesIO()
        with tarfile.open(fileobj=packed, mode="w:gz") as archive:
            info = tarfile.TarInfo("tool")
            info.size = 7
            archive.addfile(info, io.BytesIO(b"program"))
        yield packed.getvalue(), "tool"

    def test_only_the_expected_archive_is_extracted(self):
        for data, name in self.archives():
            with self.subTest(name=name), tempfile.TemporaryDirectory() as folder:
                with self.assertRaisesRegex(ValueError, "expected SHA-256"):
                    extract("tool", data, "0" * 64, folder)
                self.assertEqual(list(Path(folder).iterdir()), [])
                path = extract("tool", data, hashlib.sha256(data).hexdigest(), folder)
                self.assertEqual((path.name, path.read_bytes()), (name, b"program"))

    def test_every_download_is_https_with_a_version_and_a_hash(self):
        for tools in DOWNLOADS.values():
            self.assertEqual(set(tools), {"actionlint", "zizmor"})
            for address, sha256 in tools.values():
                self.assertRegex(address, r"^https://.*[0-9]+\.[0-9]+\.[0-9]+")
                self.assertRegex(sha256, r"^[0-9a-f]{64}$")


if __name__ == "__main__":
    unittest.main()
