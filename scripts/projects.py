"""Check the pages of the projects: sections, code equal to the files of the answer, and links. Standard library only."""
import re

from practice.check import PRACTICE, ROOT, exercise_files, read_exercise
from scripts.assessments import LOCALES

SECTIONS = {
    "en": ("Context", "Requirements", "Start", "What the checker sees", "Rubric", "Extensions"),
    "pt-BR": ("Contexto", "Requisitos", "Início", "O que o verificador vê", "Rubrica", "Extensões"),
    "es": ("Contexto", "Requisitos", "Inicio", "Qué ve el verificador", "Rúbrica", "Extensiones"),
}
SOLUTION = {
    "en": ("Files", "Verification", "Decisions", "What was left out", "Extensions"),
    "pt-BR": ("Arquivos", "Verificação", "Decisões", "O que ficou de fora", "Extensões"),
    "es": ("Archivos", "Verificación", "Decisiones", "Lo que quedó fuera", "Extensiones"),
}
FENCE = re.compile(r"^```([a-z]*)\n(.*?)^```$", re.MULTILINE | re.DOTALL)


def headings(text):
    return tuple(re.findall(r"^## (.+)$", FENCE.sub("", text), re.MULTILINE))


def project_errors(slug, read=lambda path: (ROOT / path).read_text(encoding="utf-8")):
    """List the problems of one project in the three languages."""
    errors, name = [], "m09/" + slug
    exercise = read_exercise(name)
    codes = {}
    for locale, suffix in LOCALES.items():
        statement, solution = ("projects/%s/%sREADME%s.md" % (slug, folder, suffix) for folder in ("", "solution/"))
        for path, sections in ((statement, SECTIONS[locale]), (solution, SOLUTION[locale])):
            if headings(read(path)) != sections:
                errors.append("%s: expected the sections %s" % (path, ", ".join(sections)))
            codes.setdefault(path.replace(suffix + ".md", ".md"), []).append(FENCE.findall(read(path)))
        if "python practice/check.py %s\n" % name not in read(statement):
            errors.append(statement + ": does not show the command of the checker")
        if "](solution/README%s.md)" % suffix not in read(statement) or "](../README%s.md)" % suffix not in read(solution):
            errors.append(statement + ": the statement and the solution need links to each other")
        if read(statement).count("\n| ") < 5:
            errors.append(statement + ": the rubric needs a table")
        shown = [code for _, code in FENCE.findall(read(solution))]
        for file, _ in exercise_files(exercise):
            if (PRACTICE / name / "answer" / file).read_text(encoding="utf-8") not in shown:
                errors.append("%s: %s is not equal to the file of the answer" % (solution, file))
    errors.extend(path + ": the code differs between languages" for path, found in codes.items() if found.count(found[0]) != 3)
    return errors
