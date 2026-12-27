# Matrix Builds

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Run the same checks on several systems and versions without repeating the job

## Prerequisites

[Job Dependencies](../job-dependencies/README.md).

## Concepts

A program can work on Ubuntu with Python 3.12 and break on Windows or in the next version. Copying the job for each case works until someone changes one copy and forgets the others. A matrix is a list of values from which GitHub creates one job for each combination.

| Key in `strategy` | What it does |
|---|---|
| `matrix` | Lists the values; two systems and three versions give six jobs |
| `exclude`, inside `matrix` | Removes combinations |
| `include`, inside `matrix` | Adds a combination, or adds a value to the existing ones |
| `fail-fast` | When one job fails, cancels the others. It is on by default |

Each job reads its own values in the context `matrix`, for example `${{ matrix.os }}`. The list alone changes nothing: the job must use each value somewhere.

`fail-fast` saves time, but hides information: with a failure on Windows, you do not learn whether Ubuntu fails too. For tests, `fail-fast: false` usually gives a better diagnosis. In December 2026, the [limit](https://docs.github.com/en/actions/reference/limits) is 256 jobs per matrix in one run. Your patience ends much earlier.

## Examples

This matrix starts with four combinations, loses one and gains another. The job only prints its values:

```yaml
name: Matrix
on: push

permissions:
  contents: read

jobs:
  test:
    runs-on: ${{ matrix.os }}
    timeout-minutes: 5
    strategy:
      fail-fast: false
      matrix:
        os: [ubuntu-latest, windows-latest]
        python: ["3.12", "3.13"]
        exclude:
          - os: windows-latest
            python: "3.13"
        include:
          - os: ubuntu-latest
            python: "3.14"
    steps:
      - name: Show the combination
        shell: bash
        env:
          OS: ${{ matrix.os }}
          PYTHON: ${{ matrix.python }}
        run: echo "os=$OS python=$PYTHON"
```

In a real job, `matrix.python` goes to `python-version` of `actions/setup-python`, and the tests come next.

## Expected results

act created four jobs. Here they are in order, because they run at the same time and the log mixes them:

```text
os=ubuntu-latest python=3.12
os=ubuntu-latest python=3.13
os=windows-latest python=3.12
os=ubuntu-latest python=3.14
```

For this test, both labels pointed to the same Linux container. It proves the list of combinations, not that anything works on Windows.

## Common errors

Writing a version without quotes: YAML reads `3.10` as the number 3.1. Declaring `os` and leaving `runs-on: ubuntu-latest`: every job runs on Ubuntu. Expecting an output for each combination: all of them write to the same name, and the last one wins. Testing every combination of everything: choose the ones that your users have.

## Safety

A matrix multiplies everything in the job, including mistakes. A step that publishes a package would run once per combination. Keep publishing in a separate job that `needs` the matrix; it waits for all the combinations.

## Guided activity

`practice/m02/matrix-builds/start/matrix.yml` should test Stockline on Ubuntu and Windows with Python 3.12 and 3.13, and on Ubuntu also with 3.14. A failure must not cancel the other jobs. Someone wrote it, saw everything green and closed the task. Read the file and answer before you use the checker:

1. How many jobs does it create?
2. How many different combinations does it really test?

```bash
python practice/check.py m02/matrix-builds
```

```text
Checking practice/m02/matrix-builds/start/matrix.yml
problem: jobs.test.runs-on: expected ${{ matrix.os }}, found ubuntu-latest
problem: jobs.test.strategy.fail-fast: expected false, found (nothing)
problem: jobs.test.strategy.matrix.include.0.os: expected ubuntu-latest, found (nothing)
problem: jobs.test.steps.1.with.python-version: expected ${{ matrix.python }}, found 3.12
Result: 4 problem(s).
```

Repair the file. Then explain what would happen if you corrected `runs-on` and forgot `include`. Compare with the [answer](../answers/README.md#matrix-builds).

## Summary

A matrix creates one job per combination, `exclude` removes and `include` adds. The values matter only where the job uses them. Choose `fail-fast: false` when you want to see every failure.

## Navigation

[Guide](../../../README.md) · [Previous: Job Dependencies](../job-dependencies/README.md) · [Next: Timeouts and Failures](../timeouts-and-failures/README.md)
