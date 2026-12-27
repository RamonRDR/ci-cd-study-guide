"""What the PostgreSQL smoke test promises, checked without Docker."""
import re
import subprocess
import unittest
from unittest import mock

from scripts import postgres_smoke
from scripts.workflow import IMAGE


class Docker:
    """Answer the docker commands and remember them."""

    def __init__(self, failing=()):
        self.calls, self.failing = [], failing

    def __call__(self, command, **options):
        self.calls.append(command)
        if command[1] in self.failing:
            raise subprocess.CalledProcessError(1, command)
        return subprocess.CompletedProcess(command, 0, "127.0.0.1:49153\n", "")


class PostgresSmokeTests(unittest.TestCase):
    def start(self, docker, action):
        with mock.patch.object(subprocess, "run", docker), mock.patch.object(postgres_smoke.time, "sleep"):
            return postgres_smoke.with_database(action)

    def check_removed(self, docker):
        name = docker.calls[0][docker.calls[0].index("--name") + 1]
        self.assertEqual(docker.calls[-1], ["docker", "rm", "--force", "--volumes", name])

    def test_the_action_receives_the_address_and_the_container_is_removed(self):
        docker = Docker()
        address = self.start(docker, lambda value: value)
        self.assertRegex(address, r"^postgresql://postgres:[0-9a-f]{32}@127\.0\.0\.1:49153/postgres$")
        self.assertIn("127.0.0.1::5432", docker.calls[0])
        self.assertNotIn(address.split(":")[2].split("@")[0], " ".join(docker.calls[0]))
        self.check_removed(docker)

    def test_the_container_is_removed_after_any_failure(self):
        def broken(address):
            raise ValueError("the tests could not start")

        for docker, action, error in ((Docker(["run"]), str, subprocess.CalledProcessError),
                                      (Docker(["exec"]), str, RuntimeError), (Docker(), broken, ValueError)):
            with self.subTest(error=error), self.assertRaises(error):
                self.start(docker, action)
            self.check_removed(docker)

    def test_images_and_packages_are_fixed(self):
        self.assertRegex(postgres_smoke.IMAGE, IMAGE)
        for name in ("dev", "postgres"):
            folder = postgres_smoke.STOCKLINE / "requirements"
            text = (folder / (name + ".txt")).read_text(encoding="utf-8")
            packages = re.split(r"\n(?=[a-z])", re.sub(r"^#.*\n", "", text, flags=re.MULTILINE))
            for package in packages:
                with self.subTest(package=package[:40]):
                    self.assertRegex(package, r"^[a-z-]+==[0-9.]+ [^\n]*\\\n    --hash=sha256:[0-9a-f]{64}")
            for wanted in (folder / (name + ".in")).read_text(encoding="utf-8").split():
                self.assertIn(wanted.replace("[binary]", "") + " ", text)


if __name__ == "__main__":
    unittest.main()
