"""The reference: 12 categories, 100 entries, the same fields and the same code in three languages."""
import unittest

from scripts.assessments import from_disk
from scripts.pages import example_errors, published, reference_errors
from scripts.validate_curriculum import MANIFEST, parse_json


class ReferenceTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.manifest = parse_json(from_disk(MANIFEST))

    def test_every_category(self):
        self.assertEqual(sum(category["targetEntries"] for category in published(self.manifest, "reference-category")), 100)
        self.assertEqual(reference_errors(self.manifest, from_disk), [])

    def test_a_changed_page_is_found(self):
        path = published(self.manifest, "reference-category")[0]["localizedPaths"]["en"]
        for old, new, expected in (("**Caution:** ", "", "missing field"),
                                   ("\n```\n", "\n# more\n```\n", "the entries differ"),
                                   ("https://docs.github.com/en/", "https://example.com/", "official page"),
                                   ("\n## ", "\n### ", "wrong number of entries")):
            with self.subTest(expected=expected):
                def read(name):
                    text = from_disk(name)
                    return text.replace(old, new, 1) if name == path else text
                self.assertIn(old, from_disk(path))
                self.assertIn(expected, "\n".join(reference_errors(self.manifest, read)))

    def test_the_rules_of_the_examples(self):
        self.assertEqual(example_errors("yaml", "steps:\n  - run: echo ${{ github.head_ref }}\n"),
                         ["step: text from outside inside the command: github.head_ref"])
        self.assertIn("not pinned: actions/checkout@v7", example_errors("yaml", "- uses: actions/checkout@v7\n"))


if __name__ == "__main__":
    unittest.main()
