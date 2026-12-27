"""Pack Stockline into one file that Python runs: python tools/package.py [folder]

The same source gives the same bytes on every system. The folder (dist by default) receives
stockline.pyz and SHA256SUMS, in the format that `sha256sum --check` reads.
"""

import hashlib
import sys
import zipfile
from pathlib import Path

SOURCE = Path(__file__).resolve().parents[1]
# A fixed date and system make the archive reproducible.
STAMP = (2026, 1, 1, 0, 0, 0)
ENTRY_POINT = b"import sys\n\nfrom app.server import main\n\nsys.exit(main())\n"


def build(source, target):
    """Write a reproducible, runnable zip of the app package and return its SHA-256."""
    files = {"__main__.py": ENTRY_POINT}
    for path in (source / "app").glob("*.py"):
        files["app/" + path.name] = path.read_bytes().replace(b"\r\n", b"\n")
    if len(files) == 1:
        raise ValueError(f"no app package in {source}")
    with zipfile.ZipFile(target, "w", zipfile.ZIP_STORED) as archive:
        for name in sorted(files):
            info = zipfile.ZipInfo(name, STAMP)
            info.create_system = 3
            info.external_attr = 0o644 << 16
            archive.writestr(info, files[name])
    return digest(target)


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main(arguments):
    folder = Path(arguments[0] if arguments else "dist")
    folder.mkdir(parents=True, exist_ok=True)
    line = f"{build(SOURCE, folder / 'stockline.pyz')}  stockline.pyz\n"
    (folder / "SHA256SUMS").write_bytes(line.encode())
    print(line, end="")


if __name__ == "__main__":
    main(sys.argv[1:])
