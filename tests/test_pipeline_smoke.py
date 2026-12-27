import contextlib
import hashlib
import io
import tempfile
import unittest
import zipfile
from pathlib import Path

from stockline.tools.package import SOURCE, build, main


def write_app(root, content):
    (root / "app").mkdir(parents=True, exist_ok=True)
    (root / "app" / "server.py").write_bytes(content)


class BuildTests(unittest.TestCase):
    def test_line_endings_do_not_change_the_package(self):
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            results = []
            for name, ending in (("unix", b"\n"), ("windows", b"\r\n")):
                write_app(root / name, b"def main():" + ending + b"    pass" + ending)
                results.append(build(root / name, root / (name + ".pyz")))
            self.assertEqual(results[0], results[1])

    def test_a_source_change_changes_the_package(self):
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            write_app(root, b"x = 1\n")
            before = build(root, root / "a.pyz")
            write_app(root, b"x = 2\n")
            self.assertNotEqual(before, build(root, root / "b.pyz"))

    def test_only_the_app_enters_the_package(self):
        with tempfile.TemporaryDirectory() as folder:
            target = Path(folder) / "a.pyz"
            build(SOURCE, target)
            with zipfile.ZipFile(target) as archive:
                names = archive.namelist()
            self.assertEqual(names, ["__main__.py", "app/__init__.py", "app/server.py", "app/stock.py"])

    def test_the_command_writes_the_package_and_its_checksum(self):
        with tempfile.TemporaryDirectory() as folder:
            with contextlib.redirect_stdout(io.StringIO()) as output:
                main([str(Path(folder) / "dist")])
            sums = (Path(folder) / "dist" / "SHA256SUMS").read_text(encoding="utf-8")
            package = (Path(folder) / "dist" / "stockline.pyz").read_bytes()
        self.assertEqual(sums, hashlib.sha256(package).hexdigest() + "  stockline.pyz\n")
        self.assertEqual(output.getvalue(), sums)

    def test_an_empty_source_is_refused(self):
        with tempfile.TemporaryDirectory() as folder, self.assertRaises(ValueError):
            build(Path(folder), Path(folder) / "a.pyz")


if __name__ == "__main__":
    unittest.main()
