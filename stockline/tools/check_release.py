"""Stop a release whose names disagree: python tools/check_release.py v0.2.0 [--notes FILE]

The tag, the version in app/__init__.py and the top version of CHANGELOG.md must be the same.
With --notes, the changelog section of that version is written to FILE, without its title.
"""

import argparse
import re
import sys
from pathlib import Path

SOURCE = Path(__file__).resolve().parents[1]
TAG = re.compile(r"v(?:0|[1-9][0-9]*)(?:\.(?:0|[1-9][0-9]*)){2}")
VERSION = re.compile(r'^__version__ = "([^"]+)"$', re.MULTILINE)
SECTION = re.compile(r"^## (.*)$", re.MULTILINE)
TITLE = re.compile(r"(\S+) - [0-9]{4}-[0-9]{2}-[0-9]{2}")


def code_version(source):
    """Read the version as text: a release check does not need to run the program."""
    found = VERSION.search((source / "app" / "__init__.py").read_text(encoding="utf-8"))
    if not found:
        raise ValueError("app/__init__.py has no __version__")
    return found[1]


def top_section(source):
    """Return the version and the notes of the first section of the changelog."""
    parts = SECTION.split((source / "CHANGELOG.md").read_text(encoding="utf-8"))
    if len(parts) < 3:
        raise ValueError("CHANGELOG.md has no section")
    title = TITLE.fullmatch(parts[1].strip())
    if not title:
        raise ValueError(f"CHANGELOG.md: the top section must be like '0.2.0 - 2026-12-27', found '{parts[1].strip()}'")
    return title[1], parts[2].strip()


def check(tag, source=SOURCE):
    """Return the notes of the release, or raise ValueError with everything that disagrees."""
    if not TAG.fullmatch(tag):
        raise ValueError(f"the tag must be like v0.2.0, found '{tag}'")
    expected, (written, notes) = tag[1:], top_section(source)
    versions = {"app/__init__.py": code_version(source), "the top of CHANGELOG.md": written}
    problems = [f"{place} says {found}" for place, found in versions.items() if found != expected]
    if problems:
        raise ValueError(f"the tag says {expected}, but " + " and ".join(problems))
    if not notes:
        raise ValueError(f"CHANGELOG.md says nothing about {expected}")
    return notes


def main(arguments=None, source=SOURCE):
    parser = argparse.ArgumentParser(description="Check that a tag, the code and the changelog agree.")
    parser.add_argument("tag", help="for example: v0.2.0")
    parser.add_argument("--notes", type=Path, help="write the notes of this version to a file")
    options = parser.parse_args(arguments)
    try:
        notes = check(options.tag, source)
    except (OSError, ValueError) as error:
        print(f"release stopped: {error}", file=sys.stderr)
        return 1
    if options.notes:
        options.notes.parent.mkdir(parents=True, exist_ok=True)
        options.notes.write_bytes((notes + "\n").encode())
    print(f"{options.tag}: the tag, the code and the changelog agree")
    return 0


if __name__ == "__main__":
    sys.exit(main())
