# Reruns and Flaky Checks

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Decide when to run again and treat an unstable check without hiding it

## Prerequisites

[Works Locally, Fails in CI](../works-locally-fails-in-ci/README.md). The causes of an unstable test, and how to repair it, are in the [Testing guide](https://github.com/RamonRDR/software-testing-study-guide/blob/v1.0.0/modules/m07/flaky-tests/README.md).

## Concepts

GitHub lets you run again all the jobs, one job or only the failed ones. The [rules](https://docs.github.com/en/actions/how-tos/manage-workflow-runs/re-run-workflows-and-jobs), in December 2026:

- **What stays:** the commit, the branch or tag, the number of the run and the permissions of who started the first one.
- **What changes:** the machine is new, and the attempt number goes up. The old attempts stay in the page.
- **Only the failed ones:** the jobs that depend on them run too. The others keep their outputs.
- **Limits:** 30 days after the first run, and 50 times.

So a re-run is an experiment: same commit, another machine and another moment. Before you press the button, write what you expect:

| The log says | Run again? |
|---|---|
| A download failed, a service outside was unavailable | Yes, once. If it repeats, it is not bad luck |
| A test compared two values and they are different | No. First read which values |
| Green on the second attempt, with the same commit | It proves that the check is unstable, not that the code is right |

## Examples

Python stores a set of texts in an order that can change each time the program starts. In `stockline-practice`, on a new branch, save this bad example as `tests/test_order.py`:

```python
# Bad example: a set has no fixed order.
import unittest


class OrderTests(unittest.TestCase):
    def test_first_code(self):
        codes = {"BOLT-M8", "NUT-M8"}
        self.assertEqual(list(codes)[0], "BOLT-M8")
```

One result says nothing about an unstable test. Run it ten times and look at the exit codes:

```bash
python -c "import subprocess, sys; print([subprocess.run([sys.executable, '-m', 'unittest', 'discover', '-s', 'tests', '-p', 'test_order.py'], capture_output=True).returncode for _ in range(10)])"
```

## Expected results

Two measurements on a Linux machine. Yours will be different:

```text
[0, 1, 1, 0, 1, 0, 0, 0, 1, 0]
[1, 1, 0, 0, 0, 1, 1, 0, 1, 0]
```

About half fails, without any change in the code. The variable `PYTHONHASHSEED` chooses the order. With the value 7, all ten failed. In Bash, put `PYTHONHASHSEED=7` before the command; in PowerShell, run `$env:PYTHONHASHSEED = "7"` first. Now the failure repeats when you want, and you can repair it: `sorted(codes)[0]` always gives the same first code.

## Common errors

Pressing the button until it is green and joining the change: the next person receives the same problem. Re-running to test a fix: the attempt uses the old commit. Re-running all the jobs when one failed: it repeats work that already has a result.

## Safety

An unstable check that people learned to ignore also hides a real failure, and even an attack, among the others. If you cannot repair it today, open an issue with the log, an owner and a date. If you must take it out of the required checks, do that in a pull request that says which protection was lost.

## Guided activity

To "solve" the unstable test, someone wrote `practice/m08/reruns-and-flaky-checks/start/tests.yml`, which tries up to three times. In the folder of the guide:

```bash
python practice/check.py m08/reruns-and-flaky-checks
```

```text
Checking practice/m08/reruns-and-flaky-checks/start/tests.yml
problem: missing command: python -W error -m unittest discover -s tests
problem: jobs.test.steps.2.if: expected github.run_attempt > 1, found (nothing)
problem: jobs.test.steps.3.env.PYTHONHASHSEED: expected ${{ github.run_number }}, found (nothing)
Result: 3 problem(s).
```

1. A test fails half of the time. How often does this file end red? What does a person see when the first try fails and the second passes?
2. `github.run_number` is new in each run and stays the same in a re-run. `github.run_attempt` goes up in each re-run. Why does the order of the tests use the first one and not the second?
3. Repair the file: one try, the order chosen by the number of the run and printed in the log, and a step before the tests, only from the second attempt on, that writes a warning.

Compare with the [answer](../answers/README.md#reruns-and-flaky-checks), and delete the branch.

## Summary

Run again when the log points to something outside, once, and write what you expect. Two results for one commit are a finding: measure it, fix what changes between attempts, and give the repair an owner.

## Navigation

[Guide](../../../README.md) · [Previous: Works Locally, Fails in CI](../works-locally-fails-in-ci/README.md) · [Next: Composite Actions](../composite-actions/README.md)
