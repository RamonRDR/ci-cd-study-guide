"""Package the sample program the way a pipeline does and check what the guide promises.

Standard library only. The same source must give the same bytes on every system.
"""
import hashlib
import subprocess
import sys
import tempfile
import zipfile
from pathlib import Path

SOURCE = Path(__file__).resolve().parents[1] / "sample"
# A fixed date and system make the archive reproducible.
STAMP = (2026, 1, 1, 0, 0, 0)


def build(source, target):
    """Write a reproducible, runnable zip and return its SHA-256."""
    files = {"__main__.py": b"from app import main\n\nmain()\n"}
    for path in source.glob("*.py"):
        files[path.name] = path.read_bytes().replace(b"\r\n", b"\n")
    with zipfile.ZipFile(target, "w", zipfile.ZIP_STORED) as archive:
        for name in sorted(files):
            info = zipfile.ZipInfo(name, STAMP)
            info.create_system = 3
            info.external_attr = 0o644 << 16
            archive.writestr(info, files[name])
    return digest(target)


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def expect(label, actual, expected):
    if actual != expected:
        raise AssertionError("%s: expected %r, got %r" % (label, expected, actual))
    print("ok  " + label)


def run():
    with tempfile.TemporaryDirectory() as folder:
        first, second = Path(folder) / "a.pyz", Path(folder) / "b.pyz"
        checksum = build(SOURCE, first)
        expect("two builds of the same source are identical", build(SOURCE, second), checksum)
        result = subprocess.run([sys.executable, "-I", str(first)], capture_output=True, text=True,
                                timeout=30, check=True)
        expect("the packaged program runs", result.stdout.strip(), "sample 0.1.0")
        with first.open("ab") as handle:
            handle.write(b"changed")
        expect("a changed package no longer matches its checksum", digest(first) != checksum, True)
        print("sha256 " + checksum)


if __name__ == "__main__":
    run()
    print("Pipeline smoke: 3 checks passed.")
