# Status Functions and Cleanup

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Keep evidence and clean up after a failure without hiding the failure

## Prerequisites

[Concurrency](../concurrency/README.md).

## Concepts

When a step fails, the next ones do not run. That is right for a deployment, and bad for two kinds of step: the one that keeps the evidence and the one that cleans up. They are most useful exactly when something broke.

The reason is a hidden rule. An `if` without a status function, or no `if` at all, includes `success()`. To change that, name the function that you want:

| Function | Runs after success | Runs after a failure | Runs after a cancellation |
|---|---|---|---|
| `success()`, the default | Yes | No | No |
| `failure()` | No | Yes | No |
| `${{ !cancelled() }}` | Yes | Yes | No |
| `always()` | Yes | Yes | Yes |

Prefer `!cancelled()` for reports and evidence, as GitHub [recommends](https://docs.github.com/en/actions/reference/workflows-and-actions/expressions#status-check-functions). Keep `always()` for a short cleanup that must happen even then. After a cancellation, what is still running is stopped by force [after 5 minutes](https://docs.github.com/en/actions/reference/workflows-and-actions/workflow-cancellation).

The machine disappears at the end of the job, with every file. To read a file later, send it as an artifact, a file kept with the run on GitHub.

## Examples

The first step of this workflow fails on purpose, and the others ask about it in different ways:

```yaml
name: Status
on: push

permissions:
  contents: read

jobs:
  show:
    runs-on: ubuntu-latest
    timeout-minutes: 5
    steps:
      - name: Break on purpose
        id: broken
        run: test -f missing.txt
      - name: A
        run: echo "A, no condition"
      - name: B
        if: steps.broken.outcome == 'failure'
        run: echo "B, only the outcome"
      - name: C
        if: failure() && steps.broken.outcome == 'failure'
        run: echo "C, failure() and the outcome"
      - name: D
        if: ${{ !cancelled() }}
        run: echo "D, not cancelled()"
      - name: E
        if: always()
        run: echo "E, always()"
```

This fragment is a step that keeps a log with `actions/upload-artifact`. It goes in the list `steps`:

```yaml
- name: Keep the log
  if: ${{ !cancelled() }}
  uses: actions/upload-artifact@cf430e030ddbb5b0abf93d22962f4752f3646cd9 # v7.0.2
  with:
    name: server-log
    path: server.log
    retention-days: 5
```

## Expected results

With act, three steps ran after the failure, and the job still ended as failed:

```text
C, failure() and the outcome
D, not cancelled()
E, always()
```

Step B is the surprise: its question has the answer yes, but the hidden `success()` says no. The fragment of the artifact was only checked against the documentation of the action, because act 0.2.99 does not accept the upload of this version.

## Common errors

Using `continue-on-error` so that the cleanup can run: the cleanup runs, and the failure disappears. Writing `if: !cancelled()` without the marks: YAML gives another meaning to `!`. Uploading a file that was never created: by default the action only warns; use `if-no-files-found: error` when the file must exist.

## Safety

In a public repository, other people can download an artifact. Before you send a log, think about what the program writes in it: addresses, names, tokens. Send one file and not the whole folder, and use a short `retention-days`.

## Guided activity

`practice/m02/status-functions-and-cleanup/start/smoke.yml` starts the Stockline API in the background, writes its log and its process number to files, and asks for `/health`. The last three steps explain a failure, keep the log and stop the API. Suppose that the question to the API fails. Which of these three steps run? Then:

```bash
python practice/check.py m02/status-functions-and-cleanup
```

```text
Checking practice/m02/status-functions-and-cleanup/start/smoke.yml
problem: job smoke, step 7: the command ignores its own failure
problem: missing command: kill "$(cat server.pid)"
problem: jobs.smoke.steps.4.if: expected failure() && steps.health.outcome == 'failure', found steps.health.outcome == 'failure'
problem: jobs.smoke.steps.5.if: expected ${{ !cancelled() }}, found (nothing)
problem: jobs.smoke.steps.6.if: expected always() && steps.start.outcome == 'success', found success()
Result: 5 problem(s).
```

Repair the file and explain why the last step also asks for `steps.start.outcome`. Compare with the [answer](../answers/README.md#status-functions-and-cleanup).

## Summary

Without a status function, a condition includes `success()`. Use `failure()` to explain, `!cancelled()` to keep evidence and `always()` for a short cleanup. The job stays red, and now it says why.

## Navigation

[Guide](../../../README.md) · [Previous: Concurrency](../concurrency/README.md)
