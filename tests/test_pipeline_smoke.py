import tempfile
import unittest
from pathlib import Path

from scripts.pipeline_smoke import build


class BuildTests(unittest.TestCase):
    def test_line_endings_do_not_change_the_package(self):
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            results = []
            for name, ending in (("unix", b"\n"), ("windows", b"\r\n")):
                (root / name).mkdir()
                (root / name / "app.py").write_bytes(b"def main():" + ending + b"    pass" + ending)
                results.append(build(root / name, root / (name + ".pyz")))
            self.assertEqual(results[0], results[1])

    def test_a_source_change_changes_the_package(self):
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            (root / "app.py").write_text("x = 1\n", encoding="utf-8")
            before = build(root, root / "a.pyz")
            (root / "app.py").write_text("x = 2\n", encoding="utf-8")
            self.assertNotEqual(before, build(root, root / "b.pyz"))


if __name__ == "__main__":
    unittest.main()
