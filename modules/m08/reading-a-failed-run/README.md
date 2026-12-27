# Reading a Failed Run

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Separate the first error from its consequences and name the evidence for the cause

## Prerequisites

[Urgent Fixes](../../m07/urgent-fixes/README.md), and the path from a red check to a fix of [From a Failing Check to a Fix](../../m00/a-failing-check/README.md).

## Concepts

With one job, the red step is usually the place of the error. With several jobs, one error can turn many things red. Most of them are consequences: they failed because something before them failed. If you repair a consequence, the cause stays.

Read from the widest view to the smallest one:

1. **The run:** which jobs failed, and which of them wait for another with `needs`? Leave those for last.
2. **The annotations:** they are a short list, but only of what the tools announced.
3. **The step:** find its first error, and read down to the exact message.
4. **"Set up job":** the first step of each job, written by GitHub. It shows the image and the permissions. Compare it with the last green run when nobody changed the code.

At the end, write one sentence: "the cause is X, and the evidence is line Y". Without the line, it is still a guess.

## Examples

Someone changed one word in `app/server.py`:

```text
- from app.stock import InvalidMovement, NotEnoughStock, Stock, check_movement
+ from app.stock import InvalidMovement, NotEnoughStock, Stock, check_movment
```

To read the logs of a run without the browser, `gh` finds the number of the run and shows only the steps that failed. Put the number in place of `RUN-ID`:

```bash
gh run list --workflow tests.yml --limit 5
gh run view RUN-ID --log-failed
```

## Expected results

The workflow `tests.yml` was run with act and this change. All four jobs became red. These are the lines that matter in each one:

```text
[Tests/lint    ]   | F401 [*] `app.stock.check_movment` imported but unused
[Tests/lint    ]   | help: Remove unused import: `app.stock.check_movment`
[Tests/lint    ]   | F821 Undefined name `check_movement`
[Tests/lint    ]   |   --> app/server.py:45:27
[Tests/test    ]   | ImportError: Failed to import test module: test_server
[Tests/test    ]   | ImportError: cannot import name 'check_movment' from 'app.stock'
[Tests/test    ]   | Ran 7 tests in 0.051s
[Tests/postgres]   | ImportError: cannot import name 'check_movment' from 'app.stock'
[Tests/result  ]   ❌  Failure - Main Every job must have passed
```

One cause, four red jobs. `result` only counts the others. `lint` points to line 45, which is correct, and its help suggests removing the import, which would make things worse. The line that explains everything is "cannot import name 'check_movment'": it has the wrong word and the place where it does not exist. Notice also "Ran 7 tests": it is not 9, because a whole file did not load.

## Common errors

Repairing each red job as a separate problem: look first for one word that appears in several logs. Opening the last red job because it is at the bottom: here it is the one that knows least. Searching the page before opening the steps: the search of GitHub [covers only the expanded steps](https://docs.github.com/en/actions/how-tos/monitor-workflows/use-workflow-run-logs).

## Safety

When the log is not enough, repeat the run with [debug logging](https://docs.github.com/en/actions/how-tos/monitor-workflows/enable-debug-logging): the option appears when you re-run, or use `gh run rerun RUN-ID --debug`. It writes many more details, and in a public repository any signed-in person can read them. Use it for one run, not always.

## Guided activity

A job starts the API of Stockline and asks for its version. The job has `STOCKLINE_DB: data/stock.db` and `STOCKLINE_PORT: "8097"` in `env`, and these are the steps after the checkout and Python:

```yaml
      - name: Start the API
        run: python -m app.server > server.txt 2>&1 &
      - name: Ask for the version
        run: curl -sS -f --retry 3 --retry-delay 1 --retry-connrefused --output version.json "http://127.0.0.1:$STOCKLINE_PORT/version"
      - name: Write the summary
        if: ${{ !cancelled() }}
        run: cat version.json >> "$GITHUB_STEP_SUMMARY"
```

This is the log of a run with act, shortened:

```text
[Start/api]   ✅  Success - Main Start the API
[Start/api]   | curl: (7) Failed to connect to 127.0.0.1 port 8097 after 0 ms: Couldn't connect to server
[Start/api]   ❌  Failure - Main Ask for the version
[Start/api]   | cat: version.json: No such file or directory
[Start/api]   ❌  Failure - Main Write the summary
[Start/api] 🏁  Job failed
```

1. Put the two errors in order and say which one is a consequence of the other.
2. Is the cause in one of the red steps? Why is "Start the API" green?
3. Which evidence is missing from the log, and which step would show it?
4. Discover the cause on your machine, in the folder `stockline` of the guide, without the workflow.

Compare with the [answer](../answers/README.md#reading-a-failed-run).

## Summary

Leave the jobs that wait for others for last, look for the first error with an exact message, and name the line that proves the cause. If no line proves it, the next change is a step that shows more.

## Navigation

[Guide](../../../README.md) · [Next: Works Locally, Fails in CI](../works-locally-fails-in-ci/README.md)
