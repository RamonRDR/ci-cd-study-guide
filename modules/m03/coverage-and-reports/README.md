# Coverage and Reports

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Publish the coverage of a run and explain what a minimum percentage does not prove

## Prerequisites

[Service Containers](../service-containers/README.md), with the virtual environment active and `requirements/dev.txt` installed.

## Concepts

Coverage says which lines ran while the tests ran. It is useful in one direction: a line that never ran was certainly not tested. The opposite is not true. A line that ran may have a wrong result that no test looked at.

In the pipeline, separate two things:

- **The report** is for people. Put the table in the summary of the run, and keep the detailed pages as an artifact.
- **The minimum** is for the exit code. `coverage report --fail-under=80` ends with code 2 when the total is lower. It notices that a large piece of code arrived without tests, and little more.

Write the report before you require the minimum. When the minimum fails, the report is what explains it. How to design tests that look at results is the subject of the [Software Testing guide](https://github.com/RamonRDR/software-testing-study-guide/blob/v1.0.0/modules/m07/what-coverage-misses/README.md).

## Examples

Create `.github/workflows/coverage.yml` in your practice repository:

```yaml
name: Coverage
on:
  pull_request:

permissions:
  contents: read

jobs:
  coverage:
    runs-on: ubuntu-latest
    timeout-minutes: 5
    steps:
      - uses: actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1 # v7.0.1
        with:
          persist-credentials: false
      - uses: actions/setup-python@6d4fd22b20465ccc0f7354476588e8df7c9ca0e0 # v7.1.0
        with:
          python-version: "3.12"
          cache: pip
          cache-dependency-path: requirements/dev.txt
      - name: Install the exact packages
        run: python -m pip install --require-hashes -r requirements/dev.txt
      - name: Run the tests and measure
        run: python -W error -m coverage run --source app -m unittest discover -s tests
      - name: Write the reports
        if: ${{ !cancelled() }}
        run: |
          coverage report --format=markdown >> "$GITHUB_STEP_SUMMARY"
          coverage html
      - name: Keep the detailed pages
        if: ${{ !cancelled() }}
        uses: actions/upload-artifact@cf430e030ddbb5b0abf93d22962f4752f3646cd9 # v7.0.2
        with:
          name: coverage
          path: htmlcov
      - name: Require the minimum
        run: coverage report --fail-under=80
```

`--source app` leaves the tests out of the count, because they always run and would raise the number. The condition `!cancelled()`, from the previous module, writes the report also when a test fails.

## Expected results

`coverage report -m` shows on your machine the same numbers as the summary, and also the lines that did not run:

```text
Name              Stmts   Miss  Cover   Missing
-----------------------------------------------
app/__init__.py       1      0   100%
app/server.py        69     13    81%   56, 72-89, 93
app/stock.py         42      3    93%   39, 47-49
-----------------------------------------------
TOTAL               112     16    86%
```

The list is more useful than the percentage. Lines 47 to 49 of `stock.py` open PostgreSQL, and the job `postgres` tests them in another run. Lines 72 to 89 of `server.py` start the real server, and no test of this folder does that. The job was run with act without the upload step, which was only checked in the documentation of the action.

## Common errors

Requiring 100%: people write tests that run lines and check nothing. Raising the minimum in the same pull request that removes code: the number moves without any new test. Comparing the percentage of two projects: each one counts different things.

## Safety

The detailed pages contain your source code, and in a public repository a signed-in person can download the artifact. You also do not need an external service or its token to have a report: the summary of the run is enough to start.

## Guided activity

In `stockline-practice`, on a clean branch, measure once and write down the total:

```bash
coverage run --source app -m unittest discover -s tests
coverage report
```

1. In `tests/test_stock.py`, delete the test `test_simultaneous_withdrawals_never_go_below_zero`. In `app/stock.py`, delete the line that starts with `connection.execute("LOCK TABLE`, which holds the lock for both databases.
2. Predict the new total and the color of the job. Then measure again.
3. Bring back only the test with `git restore tests`, and run the tests five times. What does it show that the percentage did not?

Finish with `git restore .` and compare with the [answer](../answers/README.md#coverage-and-reports).

## Summary

Publish the report where people look, use the minimum only as an alarm, and read the lines that never ran. The percentage counts lines that ran, not promises that were checked.

## Navigation

[Guide](../../../README.md) · [Previous: Service Containers](../service-containers/README.md) · [Next: Required Checks](../required-checks/README.md)
