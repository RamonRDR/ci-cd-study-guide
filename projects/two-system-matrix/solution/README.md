# Two-System Matrix: solution

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Files

[`systems.yml`](../../../practice/m09/two-system-matrix/answer/systems.yml)

```yaml
name: Systems
on:
  push:
    branches: [main]
  pull_request:

permissions:
  contents: read

jobs:
  tests:
    runs-on: ${{ matrix.os }}
    timeout-minutes: 10
    strategy:
      fail-fast: false
      matrix:
        os: [ubuntu-latest, windows-latest]
        python: ["3.12", "3.13", "3.14"]
        exclude:
          - os: windows-latest
            python: "3.14"
    steps:
      - uses: actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1 # v7.0.1
        with:
          persist-credentials: false
      - uses: actions/setup-python@6d4fd22b20465ccc0f7354476588e8df7c9ca0e0 # v7.1.0
        with:
          python-version: ${{ matrix.python }}
      - name: Run the tests
        run: python -m unittest discover -s tests
      - name: Record one delivery in a file
        env:
          STOCKLINE_DB: ${{ runner.temp }}/systems.db
        run: python -c "import os; from app.stock import Stock; print(Stock(os.environ['STOCKLINE_DB']).move('BOLT-M8', 10))"

  systems:
    needs: tests
    if: ${{ always() }}
    runs-on: ubuntu-latest
    timeout-minutes: 2
    steps:
      - name: Every combination must have passed
        env:
          RESULT: ${{ needs.tests.result }}
        run: test "$RESULT" = "success"
```

## Verification

```bash
python practice/check.py m09/two-system-matrix --answer
```

```text
Checking practice/m09/two-system-matrix/answer/systems.yml
Result: no problem found.
```

act created five jobs, three on Ubuntu and two on Windows. It has no Windows machine, so it skipped those two. Our laboratory has only Python 3.12, so the two other Ubuntu jobs failed when they installed Python. That gave a useful test: the first combination finished green, and `systems` was red.

```text
[Systems/tests-1] 🏁  Job succeeded
[Systems/tests-3] 🏁  Job failed
[Systems/tests-5] 🏁  Job failed
[Systems/systems]   ❌  Failure - Main Every combination must have passed
```

The command about the path answers `D:\tmp\systems.db`. The pipeline of this guide runs the two commands of the answer on Ubuntu and Windows, with a file in the current folder. The real `runner.temp` on Windows is for your own run to prove.

## Decisions

- **The path.** On Windows, `/tmp` is the folder `tmp` at the root of the current drive, and nobody created it. SQLite creates a file, never a folder. `runner.temp` is a folder that exists on every runner and is cleaned for each job. Creating `/tmp` first would hide the misunderstanding.
- **`exclude` instead of a list of five pairs.** The two lists say the rule, all systems and all versions, and `exclude` says the exception. Five pairs in `include` also work, but nobody would see that one is missing on purpose.
- **`success`, and not "different from `failure`".** The result of a matrix can also be `cancelled` or `skipped`. Comparing with the only good value closes all those doors.
- **What the copy had lost.** The Windows job had `-p "test_stock.py"`, so the tests of the server never ran there. Someone probably added it while looking for the red step. In the matrix, a change of a command reaches both systems.

## What was left out

The label program itself is not tested: it belongs to a supplier, and a fictional one. macOS is absent because no user has it. The service containers of later modules need Linux, so they stay out of this matrix.

## Extensions

1. Remove `exclude`, in a pull request that does only that. If the new combination is red, the pull request shows it and `main` stays as it was. Update the computers of the counter only after the merge.
2. You win some time in each pull request. You lose the warning before the merge: an error that exists only on Windows is discovered on `main`, when everybody already has it. It is a fair choice if Windows errors are rare and somebody really looks at `main`. Here they were red for months, so keep both.

---

[Guide](../../../README.md) · [Back to the project](../README.md)
