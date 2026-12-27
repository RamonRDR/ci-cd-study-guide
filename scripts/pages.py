"""Checks of the published lessons and of the reference in the three languages. Standard library only.

"read" returns the text of a path: from the disk in the tests, or from a snapshot in the consumer.
"""
import re

from scripts.validate_curriculum import LOCALES
from scripts.workflow import PINNED, load, step_errors

SUFFIX = {"en": "", "pt-BR": ".pt-BR", "es": ".es"}
FENCE = re.compile(r"^```(\w*)\n(.*?)^```$", re.MULTILINE | re.DOTALL)
# Other ways to write code in Markdown: other fences, indented lines and HTML.
OTHER_CODE = re.compile(r"```|~~~|^(?: {4}| {0,3}\t)|^\s*<|<(?:pre|code)\b", re.MULTILINE | re.IGNORECASE)
ANSWER = re.compile(r"\(\.\./answers/(README[^)#]*)#([^)]+)\)")
LABELS = {"en": ("Syntax", "Example", "Caution", "Learn", "Documentation"),
          "pt-BR": ("Sintaxe", "Exemplo", "Cuidado", "Aprenda", "Documentação"),
          "es": ("Sintaxis", "Ejemplo", "Cuidado", "Aprende", "Documentación")}
LANGUAGES = {"yaml", "bash", "powershell", "text"}
DOCUMENTATION = re.compile(r"https://(?:docs\.github\.com/en/|cli\.github\.com/manual/|github\.com/[\w.-]+/[\w.-]+(?:$|[/#]))")


def format_errors(path, read):
    """Accept one format of code block, so the comparison between languages sees all the code."""
    if OTHER_CODE.search(FENCE.sub("", read(path))):
        return [path + ": code blocks need three backticks at the start of the line"]
    return []


def published(manifest, kind):
    return [entry for module in manifest["modules"] for entry in module["entries"]
            if entry["type"] == kind and entry["status"] == "published"]


def slug(title):
    return re.sub(r"[^\w\- ]", "", title.lower()).replace(" ", "-")


def answers_path(entry, locale):
    return "modules/%s/answers/README%s.md" % (entry["moduleId"].lower(), SUFFIX[locale])


def lesson_page_errors(manifest, read):
    """Require the same code in every language, and in each lesson a link to its own answer."""
    errors = []
    for entry in published(manifest, "lesson"):
        for paths in (entry["localizedPaths"], {locale: answers_path(entry, locale) for locale in LOCALES}):
            errors += [error for path in paths.values() for error in format_errors(path, read)]
            english = FENCE.findall(read(paths["en"]))
            errors += [paths[locale] + ": the code differs from the English page" for locale in LOCALES[1:]
                       if FENCE.findall(read(paths[locale])) != english]
        for locale in LOCALES:
            path, title = entry["localizedPaths"][locale], entry["titles"][locale]
            if (set(ANSWER.findall(read(path))) != {("README%s.md" % SUFFIX[locale], slug(title))}
                    or "\n## %s\n" % title not in read(answers_path(entry, locale))):
                errors.append(path + ": a link to its own answer is required")
    return errors


def reference_entries(text):
    """Return each entry of a page as (heading, body)."""
    hidden = FENCE.sub(lambda match: match[0].replace("\n## ", "\n\0"), text)
    parts = re.split(r"^## (.+)$", hidden, flags=re.MULTILINE)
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


def entry_errors(body, locale, lessons):
    """Require the fields of one entry, in order, with its lesson and its official page."""
    syntax, example, caution, learn, documentation = LABELS[locale]
    fences = FENCE.findall(body)
    prose = [part.strip() for part in FENCE.sub("\0", body).split("\0")]
    if len(fences) != 2 or not {language for language, _ in fences} <= LANGUAGES:
        return ["two code blocks, in a known language, are required"]
    last = prose[2].split("\n\n---\n\n")[0].split("\n\n")
    if (not re.fullmatch(r"(?s)\w.+\.\n\n\*\*%s\*\*" % syntax, prose[0]) or prose[1] != "**%s**" % example
            or len(last) != 2 or not last[0].startswith("**%s:** " % caution)):
        return ["missing field, or fields out of order"]
    links = re.fullmatch(r"\*\*%s:\*\* \[[^\]]+\]\(\.\./\.\./modules/(m[0-9]{2}/[a-z0-9-]+)/README%s\.md\) · \[%s\]\(([^)\s]+)\)"
                         % (learn, re.escape(SUFFIX[locale]), documentation), last[1])
    if links is None or links[1] not in lessons or not DOCUMENTATION.match(links[2]):
        return ["a published lesson and the official page are required"]
    return example_errors(*fences[1])


def reference_errors(manifest, read):
    """Require the planned number of entries, each one complete, unique and equal in every language."""
    lessons = {entry["id"].replace(".", "/") for entry in published(manifest, "lesson")}
    errors, seen = [], set()
    for category in published(manifest, "reference-category"):
        codes = {}
        for locale in LOCALES:
            path = category["localizedPaths"][locale]
            errors += format_errors(path, read)
            found = reference_entries(read(path))
            if len(found) != category["targetEntries"]:
                errors.append(path + ": wrong number of entries")
            for heading, body in found:
                errors += ["%s %s: %s" % (path, heading, error) for error in entry_errors(body, locale, lessons)]
            codes[locale] = [(heading, FENCE.findall(body), re.findall(r"\]\((https:[^)]+)\)", body)) for heading, body in found]
        errors += [category["localizedPaths"][locale] + ": the entries differ from the English page"
                   for locale in LOCALES[1:] if codes[locale] != codes["en"]]
        headings = [heading for heading, _, _ in codes["en"]]
        if len(set(headings)) != len(headings) or seen & set(headings):
            errors.append(category["id"] + ": repeated entry")
        seen |= set(headings)
    return errors
