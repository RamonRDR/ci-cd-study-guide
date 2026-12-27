# First Stockline Pipeline: solution

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Files

[`checks.yml`](../../../practice/m09/first-stockline-pipeline/answer/checks.yml)

```yaml
name: Checks
on:
  pull_request:
  push:
    branches: [main]
  workflow_dispatch:

permissions:
  contents: read

jobs:
  checks:
    runs-on: ubuntu-latest
    timeout-minutes: 5
    steps:
      - uses: actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1 # v7.0.1
        with:
          persist-credentials: false
      - uses: actions/setup-python@6d4fd22b20465ccc0f7354476588e8df7c9ca0e0 # v7.1.0
        with:
          python-version: "3.12"
      - name: Start the program and show its version
        run: python -m app.server --version >> "$GITHUB_STEP_SUMMARY"
      - name: Run the tests and name each one
        run: python -m unittest discover -s tests -v
```

## Verification

```bash
python practice/check.py m09/first-stockline-pipeline --answer
```

```text
Checking practice/m09/first-stockline-pipeline/answer/checks.yml
Result: no problem found.
```

The file ran with act on a copy of Stockline, as a pull request, and was green with 9 tests. With the planted error it was red. The log, shortened, names the rule twice, in the test and in the message:

```text
FAIL: test_refused_withdrawal_changes_nothing (test_stock.StockTests.test_refused_withdrawal_changes_nothing)
AssertionError: NotEnoughStock not raised
Ran 9 tests in 1.143s
FAILED (failures=3)
```

The step of the version had already ended, so the summary said `stockline 0.2.0` in the red run too. act does not show the button, the pull request page or the token permission: those come from the documentation, and your own run is the proof.

## Decisions

- **Three events.** `pull_request` answers "before the merge", `push` with `branches: [main]` answers "after", and `workflow_dispatch` is the button. The branch filter also avoids two runs for each commit of a pull request.
- **No `paths`.** Lia said "whatever file I changed". A filter would save seconds and leave some changes without an answer.
- **The version before the tests.** It proves that the program starts, in less than a second, and it is in the summary even when a test fails later. Putting it at the end would need a condition, which is one more thing to explain.
- **`-v` and no report.** One option gives the names that Lia wants. A report action would be another program to trust.

A good answer to Caio: "A check that can be ignored protects nobody: Friday's change would have passed. If the robot has a problem, we run it again and write down the cause. If that happens often, we repair the pipeline first."

## What was left out

The red check informs, but it does not block the merge yet: that needs a rule in the repository, and [Required Checks](../../../modules/m03/required-checks/README.md) builds it. There is no style check, no PostgreSQL and no package. Nobody asked for them, and each one has its own module.

## Extensions

1. One change renames the function `move`, in `app/stock.py`, and every place that uses it. Another one, made at the same time, adds a new file that calls `move`. Each branch is complete alone. The `pull_request` run may have tested an older `main`, so the sure answer comes from `push` on `main`.
2. GitHub notifies the person who caused the run, according to the settings of that person. What is missing is an agreement: who looks at a red `main`, and in how much time. A name in the README costs less than another tool.

---

[Guide](../../../README.md) · [Back to the project](../README.md)
