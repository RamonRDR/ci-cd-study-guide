"""Checks across the published lessons that the curriculum contract does not make."""
import re
import unittest

from scripts.practice_contract import names, read_exercise
from scripts.validate import ROOT, unpinned_actions
from scripts.validate_curriculum import LOCALES, MANIFEST, parse_json
from scripts.workflow import workflow_errors

SUFFIX = {"en": "", "pt-BR": ".pt-BR", "es": ".es"}
FENCE = re.compile(r"^```([a-z]*)\n(.*?)^```$", re.MULTILINE | re.DOTALL)
ANSWER = re.compile(r"\(\.\./answers/(README[^)#]*)#([^)]+)\)")


def slug(title):
    return re.sub(r"[^\w\- ]", "", title.lower()).replace(" ", "-")


def read(path):
    return (ROOT / path).read_text(encoding="utf-8")


class LessonTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        entries = [e for m in parse_json(read(MANIFEST))["modules"] for e in m["entries"]]
        cls.lessons = [e for e in entries if e["type"] == "lesson" and e["status"] == "published"]

    def answers(self, entry, locale):
        return "modules/%s/answers/README%s.md" % (entry["moduleId"].lower(), SUFFIX[locale])

    def test_code_is_the_same_in_every_language(self):
        self.assertTrue(self.lessons)
        for entry in self.lessons:
            for paths in (entry["localizedPaths"], {k: self.answers(entry, k) for k in LOCALES}):
                english = FENCE.findall(read(paths["en"]))
                for locale in LOCALES[1:]:
                    with self.subTest(path=paths[locale]):
                        self.assertEqual(FENCE.findall(read(paths[locale])), english)

    def test_shown_workflows_follow_the_rules_of_the_guide(self):
        # ADR-0004: a complete workflow in a lesson is a correct example; a fragment still pins its actions.
        complete = 0
        for path in {p for e in self.lessons for p in (e["localizedPaths"]["en"], self.answers(e, "en"))}:
            for language, block in FENCE.findall(read(path)):
                if language != "yaml":
                    continue
                with self.subTest(path=path, block=block[:60]):
                    self.assertEqual(unpinned_actions(block), [])
                    if re.search(r"^jobs:", block, re.MULTILINE):
                        complete += 1
                        self.assertEqual(workflow_errors(block), [])
        self.assertTrue(complete)

    def test_each_lesson_links_its_own_answer(self):
        for entry in self.lessons:
            for locale in LOCALES:
                with self.subTest(path=entry["localizedPaths"][locale]):
                    title = entry["titles"][locale]
                    self.assertEqual(set(ANSWER.findall(read(entry["localizedPaths"][locale]))),
                                     {("README%s.md" % SUFFIX[locale], slug(title))})
                    self.assertIn("\n## %s\n" % title, read(self.answers(entry, locale)))

    def test_lessons_show_the_real_problems_of_each_exercise(self):
        # The projects and the challenges have their own pages and tests.
        for name in (name for name in names() if not name.startswith(("m09/", "m11/"))):
            for locale in LOCALES:
                content = read("modules/%s/README%s.md" % (name, SUFFIX[locale]))
                for error in read_exercise(name)["startErrors"]:
                    with self.subTest(name=name, locale=locale, error=error):
                        self.assertIn("\nproblem: %s\n" % error, content)


if __name__ == "__main__":
    unittest.main()
