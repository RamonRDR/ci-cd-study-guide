# Two-System Matrix

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

Prove that Stockline works on Ubuntu and Windows without repeating the job.

**Level:** Junior · **Time:** 2-3 hours · **Before:** [Matrix Builds](../../modules/m02/matrix-builds/README.md)

## Context

The repair shop has two kinds of machine: the server is Linux, and the three computers of the counter are Windows. The team copied the job of Linux, changed the runner and called it `windows`. The copy has been red since then, and people learned to ignore it.

The red step is "Record one delivery in a file", and its last line is this one. We produced it on Linux, with a folder that does not exist, because we have no Windows machine here:

```text
sqlite3.OperationalError: unable to open database file
```

Next year they want to try Python 3.13 and 3.14. The counter prints labels with a program whose supplier supports Windows only up to Python 3.13.

## Requirements

1. One job, `tests`, runs on `ubuntu-latest` and `windows-latest` with Python 3.12, 3.13 and 3.14. No step is written twice.
2. Windows with Python 3.14 does not run, and the file shows that this is a decision.
3. A failure in one combination lets the others finish.
4. Every combination runs all the tests and records one delivery in a database file. Find why the current path fails, and use a folder that GitHub promises on every system.
5. A second job, `systems`, gives one answer for the whole matrix, also when a combination fails. Only a success of all of them is a success.
6. The two copies are not equal any more. In the pull request, say what one of them had stopped testing.

## Start

Read [systems.yml](../../practice/m09/two-system-matrix/start/systems.yml) and compare the two jobs line by line, before you delete one. Then ask Python how Windows reads the path. This works on any system:

```bash
python -c "from pathlib import PureWindowsPath as P; print(P('D:/work') / '/tmp/systems.db')"
```

Keep the four steps in their order. The database file is `systems.db`, and the second job has one step, which receives the result in the variable `RESULT`. The conditions that you need are in [Matrix Builds](../../modules/m02/matrix-builds/README.md) and [Status Functions and Cleanup](../../modules/m02/status-functions-and-cleanup/README.md). The file goes in `.github/workflows/systems.yml` of your practice repository, by pull request.

## What the checker sees

```bash
python practice/check.py m09/two-system-matrix
```

It reads the matrix, the excluded combination, the path, the commands and the exact text of the two jobs. The start gives 12 problems, and most of them say only that something does not exist yet.

It cannot prove that Stockline works on Windows. Only the run of your pull request does that: open one Windows job and read its log. Passing the checker does not prove that a workflow is secure.

## Rubric

| Criterion | Needs work | Good | Excellent |
|---|---|---|---|
| Matrix | Steps are repeated, or a value is not used | Five combinations, and the log proves each one | The excluded one has its reason and a date to look again |
| Diagnosis of the path | The step was removed or limited to Linux | The path works on both systems | Explains which folder Windows looked for |
| Result | It can be green or absent after a failure | One name, red when any combination is not a success | A red example is shown in the pull request |
| Explanation | Says only "fixed Windows" | Says what the copy had stopped testing | Says how the new form prevents it from happening again |

## Extensions

1. The supplier announces support for Python 3.14 on Windows. What changes in the file, and in which order do you do it?
2. The team wants to run Windows only on `main`, to have an answer sooner in pull requests. What do you win and what do you lose?

Compare with the [solution](solution/README.md).

---

[Guide](../../README.md) · [Solution](solution/README.md) · [Previous: First Stockline Pipeline](../first-stockline-pipeline/README.md) · [Next: Broken Workflow Repair](../broken-workflow-repair/README.md)
