"""The reference: 12 categories, 100 entries, the same fields and the same code in three languages."""
import json
import re
import unittest
from pathlib import Path

from scripts.workflow import PINNED, load, step_errors

ROOT = Path(__file__).resolve().parents[1]
MODULE = next(module for module in json.loads((ROOT / "curriculum/manifest.json").read_text(encoding="utf-8"))["modules"]
              if module["id"] == "M10")
FENCE = re.compile(r"^```(\w*)\n(.*?)\n```$", re.MULTILINE | re.DOTALL)
LABELS = {"en": ("Syntax", "Example", "Caution", "Learn", "Documentation"),
          "pt-BR": ("Sintaxe", "Exemplo", "Cuidado", "Aprenda", "Documentação"),
          "es": ("Sintaxis", "Ejemplo", "Cuidado", "Aprende", "Documentación")}
LANGUAGES = {"yaml", "bash", "powershell", "text"}
DOCUMENTATION = re.compile(r"https://(?:docs\.github\.com/en/|cli\.github\.com/manual/|github\.com/[\w.-]+/[\w.-]+(?:$|[/#]))")


def entries(text):
    """Return each entry as (heading, body)."""
    parts = re.split(r"^## (.+)$", FENCE.sub(lambda match: match[0].replace("\n## ", "\n\0"), text), flags=re.MULTILINE)
    return [(parts[i], parts[i + 1].replace("\0", "## ")) for i in range(1, len(parts), 2)]


def example_errors(language, code):
    """A YAML example is a fragment: it must be readable, and its steps follow the rules of the guide."""
    if language != "yaml":
        return []
    # The reader wants a key at the start, so a list of steps receives one.
    data = load("steps:\n" + re.sub("^(?=.)", "  ", code, flags=re.MULTILINE) if code.startswith("- ") else code)
    found, errors = [data], []
    while found:
        value = found.pop()
        if isinstance(value, list):
            found.extend(value)
        elif isinstance(value, dict):
            found.extend(value.values())
            called = value.get("uses", "./")
            if not (called.startswith("./") or PINNED.fullmatch(called)):
                errors.append("not pinned: " + called)
            if "steps" in value and isinstance(value["steps"], list):
                errors.extend(error for step in value["steps"] for error in step_errors(step, "step"))
    return errors


class ReferenceTests(unittest.TestCase):
    def test_every_category(self):
        headings = []
        for category in MODULE["entries"]:
            if category["status"] != "published":
                continue
            codes = {}
            for locale, path in category["localizedPaths"].items():
                with self.subTest(path=path):
                    text = (ROOT / path).read_text(encoding="utf-8")
                    self.assertTrue(text.startswith("# " + category["titles"][locale] + "\n"))
                    found = entries(text)
                    self.assertEqual(len(found), category["targetEntries"])
                    syntax, example, caution, learn, documentation = LABELS[locale]
                    codes[locale] = []
                    for heading, body in found:
                        fences = FENCE.findall(body)
                        prose = [part.strip() for part in FENCE.sub("\0", body).split("\0")]
                        self.assertEqual(len(fences), 2, heading)
                        self.assertRegex(prose[0], r"(?s)^\w.+\.\n\n\*\*%s\*\*$" % syntax, heading)
                        self.assertEqual(prose[1], "**%s**" % example, heading)
                        last = prose[2].split("\n\n---\n\n")[0].split("\n\n")
                        self.assertEqual(len(last), 2, heading)
                        self.assertTrue(last[0].startswith("**%s:** " % caution), heading)
                        links = re.fullmatch(r"\*\*%s:\*\* \[[^\]]+\]\((\.\./\.\./modules/m0\d/[a-z0-9-]+/README(?:\.pt-BR|\.es)?\.md)\)"
                                             r" · \[%s\]\(([^)\s]+)\)" % (learn, documentation), last[1])
                        self.assertIsNotNone(links, heading)
                        self.assertRegex(links[2], DOCUMENTATION, heading)
                        self.assertLessEqual({language for language, _ in fences}, LANGUAGES, heading)
                        self.assertEqual(example_errors(*fences[1]), [], heading)
                        codes[locale].append((heading, fences, links[2]))
            self.assertEqual(codes["en"], codes["pt-BR"], category["id"])
            self.assertEqual(codes["en"], codes["es"], category["id"])
            headings += [heading for heading, _, _ in codes["en"]]
        self.assertEqual(len(headings), len(set(headings)), "a heading is repeated")

    def test_the_rules_of_the_examples(self):
        self.assertEqual(example_errors("yaml", "steps:\n  - run: echo ${{ github.head_ref }}\n"),
                         ["step: text from outside inside the command: github.head_ref"])
        self.assertIn("not pinned: actions/checkout@v7", example_errors("yaml", "- uses: actions/checkout@v7\n"))


if __name__ == "__main__":
    unittest.main()
