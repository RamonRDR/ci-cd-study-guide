# From a Failing Check to a Fix

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Follow a failing check from the pull request to its cause and prove the fix with a new run

## Prerequisites

[Checking Workflows Locally](../checking-workflows-locally/README.md), with the workflow `tests.yml` on the branch `main` of your practice repository.

## Concepts

A check is the result of a job shown beside a commit or a pull request. Red is not a disaster. It is a question that arrived before the change did: what is different from what we expected?

Follow always the same path:

1. From the pull request, open the failed check, and in it the step that failed.
2. Read the first error, not only the last line.
3. Run the same command on your machine and see the same failure.
4. Fix the cause, see it pass, and send a new commit to the same branch.
5. Confirm that the new run belongs to the new commit.

The button "Re-run jobs" repeats [the same commit](https://docs.github.com/en/actions/how-tos/manage-workflow-runs/re-run-workflows-and-jobs). It helps when the network failed. It cannot test a fix that you have not sent.

## Examples

Create a branch and plant an error. In `app/stock.py`, change `if quantity < 0:` to `if quantity <= 0:`. It looks harmless. Then send it and open a pull request on GitHub:

```bash
git switch -c change-limit
git commit -am "refactor: change the stock limit"
git push -u origin change-limit
```

## Expected results

The check `test` becomes red. The step "Run the tests" shows, in a shorter form:

```text
FAIL: test_simultaneous_withdrawals_never_go_below_zero
AssertionError: Tuples differ: ({'BOLT-M8': 1}, 4) != ({'BOLT-M8': 0}, 3)
Ran 9 tests in 1.054s
FAILED (failures=1)
```

Read it: there were 5 units and 8 withdrawals of one unit. The test expected 0 units and 3 refusals, and got 1 unit and 4 refusals. The API now refuses to sell the last unit. This output comes from the same command on a Linux machine; the failing pull request was not opened on GitHub for this lesson.

Return the line to `if quantity < 0:`, run the tests on your machine, commit and push. The pull request receives a new run, and it is green.

## Common errors

Pressing "Re-run jobs" again and again: the same commit gives the same answer. Changing the test to accept the new number: first decide which of the two is wrong. Searching only the last line of the log: it says that the step failed, not why.

## Safety

Do not turn a check green by silencing it. Two lines do that: `continue-on-error: true` and `|| true` at the end of a command. The run continues to exist, and nobody is warned any more.

## Guided activity

Part one. On a new branch, plant another error: in `app/stock.py`, remove ` or change == 0` from the condition. Before you run anything, write which rule of the API disappears. Then run the tests on your machine. How many failures appear, and do they have one cause or several?

Part two. Someone in a hurry changed the workflow in `practice/m00/a-failing-check/start/tests.yml`, and since then it is always green. In the folder of the guide:

```bash
python practice/check.py m00/a-failing-check
```

```text
Checking practice/m00/a-failing-check/start/tests.yml
problem: job test: continue-on-error hides a failure
problem: job test, step 3: the command ignores its own failure
problem: missing command: python -m unittest discover -s tests
Result: 3 problem(s).
```

Repair it, and explain why one change is not enough. Compare with the [answer](../answers/README.md#from-a-failing-check-to-a-fix).

## Summary

Go from the check to the step, from the step to the first error, and from there to the same failure on your machine. The fix is proven by a new run on the new commit, never by hiding the red one.

## Navigation

[Guide](../../../README.md) · [Previous: Checking Workflows Locally](../checking-workflows-locally/README.md)
