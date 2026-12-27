# Tests in the Pipeline

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Run the same test command locally and in the pipeline, and read a result that is not ambiguous

## Prerequisites

[Status Functions and Cleanup](../../m02/status-functions-and-cleanup/README.md), and the practice repository with the workflow `tests.yml`.

## Concepts

The pipeline reads only the exit code of the test command. So the first question is not "is it green?", but "what does green mean for this command?". With `unittest` and Python 3.12, these are the cases:

| What happened | Last line | Exit code |
|---|---|---|
| Every test passed | `OK` | 0 |
| One test failed | `FAILED (failures=1)` | 1 |
| No test was found | `NO TESTS RAN` | 5 |
| All 9 tests were skipped | `OK (skipped=9)` | 0 |

The third case depends on the version: Python 3.11 says `OK` and gives 0 when it finds nothing. The fourth is green in every version. That is why you read two things: the color and the number of tests that ran.

Warnings are another silent case. A call that a future Python will remove still works today and only prints a line that nobody reads. The option `-W error` turns the warning into an error, so you fix it before the update.

## Examples

This module uses the whole Stockline project, version 0.2.0: now also the PostgreSQL tests, the lists of packages and the configuration of Ruff. Copy everything over yours, from the folder that contains the two repositories. In Bash:

```bash
cp -R ci-cd-study-guide/stockline/. stockline-practice
```

In PowerShell:

```powershell
Copy-Item -Recurse -Force ci-cd-study-guide/stockline/* stockline-practice
```

In `stockline-practice`, change the last step of the job `test`, in `.github/workflows/tests.yml`:

```yaml
      - name: Run the tests
        run: python -W error -m unittest discover -s tests
```

Run the same line on your machine first. Then commit everything on a new branch, push it and open a pull request.

## Expected results

The command gives the same lines on a Linux machine and in the job, run here with act, a program that imitates GitHub Actions. Only the time changes:

```text
Ran 9 tests in 1.071s

OK
```

Read it as "nine tests ran, and none failed". If tomorrow it says eight and nobody removed a test, the green is wrong.

## Common errors

Using one command on your machine and another in the workflow: when the results differ, you do not know which one to believe. Writing `python -m unittest` alone: from the root of Stockline it finds nothing. Joining several test commands in one step: the log mixes them, and it is harder to see which one failed.

## Safety

Tests run code from the branch, with the access of the job. Keep `contents: read`, and never use real data in a test: its values appear in a public log when it fails.

## Guided activity

In `stockline-practice`, before you run each command, write how many tests will run and the exit code. Then check with `echo $?` in Bash or `$LASTEXITCODE` in PowerShell:

```bash
python -m unittest discover -s tests -p "*_test.py"
python -m unittest discover -s tests -k simultaneous
python -m unittest discover -s tests_postgres
python -m unittest
```

Which of them is the most dangerous in a pipeline, and why? Compare with the [answer](../answers/README.md#tests-in-the-pipeline).

## Summary

Use the same command in both places, turn warnings into errors, and read the number of tests beside the color. A green run with fewer tests is not a success.

## Navigation

[Guide](../../../README.md) · [Next: Linting and Formatting](../linting-and-formatting/README.md)
