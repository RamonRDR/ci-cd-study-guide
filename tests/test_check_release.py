"""The release check of Stockline accepts one agreement and names each disagreement."""

import contextlib
import io
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

from stockline.tools import check_release

ROOT = Path(__file__).resolve().parents[1]
CHANGELOG = "# Changelog\n\n## 0.3.0 - 2027-01-10\n\n### Fixed\n\n- One thing.\n\n## 0.2.0 - 2026-12-27\n\n- Older.\n"


class CheckReleaseTests(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.source = Path(folder.name)
        (self.source / "app").mkdir()
        self.write("0.3.0", CHANGELOG)

    def write(self, version, changelog):
        (self.source / "app/__init__.py").write_bytes(f'"""Doc."""\n\n__version__ = "{version}"\n'.encode())
        (self.source / "CHANGELOG.md").write_bytes(changelog.encode())

    def stopped(self, tag="v0.3.0"):
        errors = io.StringIO()
        notes = self.source / "notes.md"
        with contextlib.redirect_stderr(errors), contextlib.redirect_stdout(io.StringIO()):
            self.assertEqual(check_release.main([tag, "--notes", str(notes)], self.source), 1)
        self.assertFalse(notes.exists())
        return errors.getvalue().strip()

    def test_the_real_changelog_and_code_agree(self):
        tag = "v" + check_release.code_version(ROOT / "stockline")
        self.assertIn("### ", check_release.check(tag))

    def test_notes_have_only_the_section_of_the_version(self):
        notes = self.source / "dist/notes.md"
        with contextlib.redirect_stdout(io.StringIO()):
            self.assertEqual(check_release.main(["v0.3.0", "--notes", str(notes)], self.source), 0)
        self.assertEqual(notes.read_bytes(), b"### Fixed\n\n- One thing.\n")

    def test_windows_line_endings(self):
        self.write("0.3.0", CHANGELOG.replace("\n", "\r\n"))
        self.assertEqual(check_release.check("v0.3.0", self.source), "### Fixed\n\n- One thing.")

    def test_each_disagreement_is_named(self):
        self.assertEqual(
            self.stopped("v0.2.0"),
            "release stopped: the tag says 0.2.0, but app/__init__.py says 0.3.0 "
            "and the top of CHANGELOG.md says 0.3.0",
        )
        self.write("0.2.0", CHANGELOG)
        self.assertEqual(self.stopped(), "release stopped: the tag says 0.3.0, but app/__init__.py says 0.2.0")
        self.write("0.4.0", CHANGELOG)
        self.assertEqual(
            self.stopped("v0.4.0"), "release stopped: the tag says 0.4.0, but the top of CHANGELOG.md says 0.3.0"
        )

    def test_a_tag_has_one_form(self):
        for tag in ("0.3.0", "v0.3", "v0.3.0-rc.1", "v00.3.0", "v0.3.0\n", "", "refs/tags/v0.3.0"):
            with self.subTest(tag=tag):
                self.assertIn("the tag must be like v0.2.0", self.stopped(tag))

    def test_an_unfinished_changelog_stops_the_release(self):
        for changelog, message in (
            ("# Changelog\n", "has no section"),
            ("## Unreleased\n\n- Soon.\n\n" + CHANGELOG, "found 'Unreleased'"),
            ("## 0.3.0\n\n- No date.\n", "found '0.3.0'"),
            ("## 0.3.0 - 2027-01-10\n\n## 0.2.0 - 2026-12-27\n\n- Older.\n", "says nothing about 0.3.0"),
        ):
            with self.subTest(message=message):
                self.write("0.3.0", changelog)
                self.assertIn(message, self.stopped())

    def test_missing_files_and_version(self):
        (self.source / "app/__init__.py").write_bytes(b"")
        self.assertIn("has no __version__", self.stopped())
        (self.source / "CHANGELOG.md").unlink()
        self.assertIn("CHANGELOG.md", self.stopped())

    def test_the_command_runs_from_another_folder(self):
        result = subprocess.run(
            [sys.executable, str(ROOT / "stockline/tools/check_release.py"), "v9.9.9"],
            cwd=self.source,
            check=False,
            capture_output=True,
            text=True,
        )
        self.assertEqual((result.returncode, result.stdout), (1, ""))
        self.assertIn("the tag says 9.9.9", result.stderr)


if __name__ == "__main__":
    unittest.main()
