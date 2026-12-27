# Broken Workflow Repair: solution

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Files

[`morning.yml`](../../../practice/m09/broken-workflow-repair/answer/morning.yml)

```yaml
name: Morning check
on:
  push:
    branches: [main]
  pull_request:

permissions:
  contents: read

jobs:
  tests:
    runs-on: ubuntu-latest
    timeout-minutes: 5
    outputs:
      version: ${{ steps.version.outputs.version }}
    steps:
      - uses: actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1 # v7.0.1
        with:
          persist-credentials: false
      - uses: actions/setup-python@6d4fd22b20465ccc0f7354476588e8df7c9ca0e0 # v7.1.0
        with:
          python-version: "3.12"
      - name: Run the tests
        run: python -m unittest discover -s tests
      - name: Read the version of the code
        id: version
        run: echo "version=$(python -c 'import app; print(app.__version__)')" >> "$GITHUB_OUTPUT"

  api:
    needs: tests
    runs-on: ubuntu-latest
    timeout-minutes: 5
    env:
      STOCKLINE_PORT: "8097"
      STOCKLINE_DB: morning.db
    steps:
      - uses: actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1 # v7.0.1
        with:
          persist-credentials: false
      - uses: actions/setup-python@6d4fd22b20465ccc0f7354476588e8df7c9ca0e0 # v7.1.0
        with:
          python-version: "3.12"
      - name: Start the API
        run: |
          python -m app.server > server.log 2>&1 &
          echo $! > server.pid
      - name: Wait until it answers
        run: curl -sS -f --retry 10 --retry-delay 1 --retry-connrefused "http://127.0.0.1:$STOCKLINE_PORT/health"
      - name: It must have the version of the code
        env:
          VERSION: ${{ needs.tests.outputs.version }}
        run: curl -sS -f "http://127.0.0.1:$STOCKLINE_PORT/version" | grep -F "\"$VERSION\""
      - name: Ten bolts enter and four leave
        run: |
          curl -sS -f "http://127.0.0.1:$STOCKLINE_PORT/movements" -d '{"sku": "BOLT-M8", "change": 10}'
          curl -sS -f "http://127.0.0.1:$STOCKLINE_PORT/movements" -d '{"sku": "BOLT-M8", "change": -4}'
          test "$(curl -sS -f "http://127.0.0.1:$STOCKLINE_PORT/stock")" = '{"BOLT-M8": 6}'
      - name: Show what the API wrote
        if: failure()
        run: cat server.log
      - name: Stop the API
        if: always()
        run: kill "$(cat server.pid)"

  report:
    needs: [tests, api]
    if: ${{ always() }}
    runs-on: ubuntu-latest
    timeout-minutes: 2
    env:
      TESTS: ${{ needs.tests.result }}
      API: ${{ needs.api.result }}
    steps:
      - name: Write the table that the team reads
        run: |
          echo "| Job | Result |" >> "$GITHUB_STEP_SUMMARY"
          echo "|---|---|" >> "$GITHUB_STEP_SUMMARY"
          echo "| tests | $TESTS |" >> "$GITHUB_STEP_SUMMARY"
          echo "| api | $API |" >> "$GITHUB_STEP_SUMMARY"
      - name: Both must have passed
        run: test "$TESTS $API" = "success success"
```

## Verification

```bash
python practice/check.py m09/broken-workflow-repair --answer
```

```text
Checking practice/m09/broken-workflow-repair/answer/morning.yml
Result: no problem found.
```

With act, the three jobs of the repaired file were green. Then we broke the same rule of the stock as in the third log. Now `tests` fails, `api` does not start, and the table still arrives, from a red `report`:

```text
[Morning check/tests] 🏁  Job failed
| tests | failure |
| api | skipped |
[Morning check/report]   ❌  Failure - Main Both must have passed
```

## Decisions

The order in which the defects appear is more useful than a list of lines:

| Group | Defect | What it causes |
|---|---|---|
| Stops the file | `[main` without the final bracket | Nothing can be read, so nothing runs |
| Stops the file | `timeout-minutes: 5m` | The key accepts only a number |
| Stops the file | `needs: [test, api]` | The job is called `tests` |
| Red step | `STOCKLINE_PORT: "8090"` in one step | It wins over the job, so the API listens on another port |
| Red step | The version goes to `GITHUB_ENV` | It stays in the first job, and the second one compares with an empty text |
| Green and wrong | The tests inside `echo "$( )"` | The step ends with the code of `echo`, which is zero |
| Green and wrong | A message after the comparison of the stock | The wrong stock becomes only a line in the log |
| Green and wrong | One success is enough in `report` | A broken half is announced as good |
| Wrong moment | `report` without `always()` | No table on the days when it matters |
| Wrong moment | The log of the API without `failure()` | It is shown only when nobody needs it |
| Wrong moment | `failure()` in "Stop the API" | After a success, the API stays alive |

We did not rewrite the file, although a shorter one is possible. A repair is reviewed against the old version, and a small diff lets the four people see which line was theirs. A new design is another pull request, on a calm day.

## What was left out

The table does not say why something failed: the logs do. The person at the counter still has to open the page of the run, because nobody sends the table to them. The same checks could live in one job, but then the first failure would hide the second.

## Extensions

1. actionlint finds the group that stops the file, and at first only its first defect. The three of the group "Green and wrong" are valid lines, so neither the tool nor the color shows them. Only a broken Stockline does.
2. For example: every change of a workflow arrives by pull request, with a green run and a red run that proves the check still works. It costs some minutes for each change. It would have stopped the first group at once, and the third when somebody tried to produce the red run.

---

[Guide](../../../README.md) · [Back to the project](../README.md)
