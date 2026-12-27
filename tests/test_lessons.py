"""Checks across the published lessons that the curriculum contract does not make."""
import re
import unittest

from scripts.assessments import from_disk
from scripts.pages import FENCE, SUFFIX, answers_path, format_errors, lesson_page_errors, published
from scripts.practice_contract import names, read_exercise
from scripts.validate import unpinned_actions
from scripts.validate_curriculum import LOCALES, MANIFEST, parse_json
from scripts.workflow import workflow_errors


class LessonTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.manifest = parse_json(from_disk(MANIFEST))
        cls.lessons = published(cls.manifest, "lesson")

    def test_the_pages_of_every_lesson(self):
        self.assertEqual(lesson_page_errors(self.manifest, from_disk), [])

    def test_a_changed_page_is_found(self):
        path = self.lessons[0]["localizedPaths"]["es"]
        for old, new, expected in (("\n```\n", "\n# more\n```\n", "the code differs"), ("../answers/", "../other/", "its own answer")):
            with self.subTest(expected=expected):
                def read(name):
                    return from_disk(name).replace(old, new, 1) if name == path else from_disk(name)
                self.assertIn(old, from_disk(path))
                self.assertIn(expected, "\n".join(lesson_page_errors(self.manifest, read)))

    def test_code_in_another_format_is_found(self):
        for code in ("~~~bash\nls\n~~~", "````bash\nls\n````", "``` bash\nls\n```", "- ```bash\n  ls\n  ```",
                     "> ~~~\n> ls\n> ~~~", "    ls", "\tls", "  \tls", "<pre>ls</pre>", "Run <code>ls</code>.", "```bash\nls"):
            with self.subTest(code=code):
                self.assertTrue(format_errors("page", lambda _: "Text.\n\n" + code + "\n"))
        self.assertEqual(format_errors("page", lambda _: "Text.\n\n```bash\n    ls <a ~~~\n```\n\n- `ls`\n"), [])

    def test_shown_workflows_follow_the_rules_of_the_guide(self):
        # ADR-0004: a complete workflow in a lesson is a correct example; a fragment still pins its actions.
        complete = 0
        for path in {p for e in self.lessons for p in (e["localizedPaths"]["en"], answers_path(e, "en"))}:
            for language, block in FENCE.findall(from_disk(path)):
                if language != "yaml":
                    continue
                with self.subTest(path=path, block=block[:60]):
                    self.assertEqual(unpinned_actions(block), [])
                    if re.search(r"^jobs:", block, re.MULTILINE):
                        complete += 1
                        self.assertEqual(workflow_errors(block), [])
        self.assertTrue(complete)

    def test_lessons_show_the_real_problems_of_each_exercise(self):
        # The projects and the challenges have their own pages and tests.
        for name in (name for name in names() if not name.startswith(("m09/", "m11/"))):
            for locale in LOCALES:
                content = from_disk("modules/%s/README%s.md" % (name, SUFFIX[locale]))
                for error in read_exercise(name)["startErrors"]:
                    with self.subTest(name=name, locale=locale, error=error):
                        self.assertIn("\nproblem: %s\n" % error, content)


if __name__ == "__main__":
    unittest.main()
