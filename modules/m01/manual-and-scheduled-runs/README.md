# Manual and Scheduled Runs

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Start a workflow by hand with validated inputs and schedule one knowing the limits of the schedule

## Prerequisites

[Using Actions](../using-actions/README.md).

## Concepts

Not every run answers a commit. Sometimes a person wants to start one now, or a check must repeat every week even if nobody changes the code. Two events do that, and both need the workflow file on the default branch, normally `main`.

`workflow_dispatch` adds the button "Run workflow" in the Actions tab. It can ask for inputs. With `type: choice`, the person picks from a list instead of writing free text, so a wrong value is not even offered. Use `type: string` only for real text, and pass it to a command through `env`, never directly inside `run`.

`schedule` uses five fields: minute, hour, day of the month, month and day of the week (0 is Sunday). It has [limits](https://docs.github.com/en/actions/reference/workflows-and-actions/events-that-trigger-workflows#schedule) that surprise people:

- The time is UTC, unless you add the key `timezone` below `cron`.
- It is not punctual. At busy times, mainly at the start of an hour, a run can be late or not happen. Choose a minute such as 17 or 43.
- The shortest interval is 5 minutes.
- It always uses the last commit of the default branch.
- In a public repository, it is turned off after 60 days without activity.

## Examples

Save this file as `.github/workflows/daily.yml` in your practice repository and send it to `main`:

```yaml
name: Daily tests
on:
  workflow_dispatch:
    inputs:
      detail:
        description: How much to show
        type: choice
        options: [short, full]
        default: short
  schedule:
    # Monday to Friday, 09:43 UTC
    - cron: "43 9 * * 1-5"

permissions:
  contents: read

jobs:
  test:
    runs-on: ubuntu-latest
    timeout-minutes: 5
    steps:
      - uses: actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1 # v7.0.1
        with:
          persist-credentials: false
      - uses: actions/setup-python@6d4fd22b20465ccc0f7354476588e8df7c9ca0e0 # v7.1.0
        with:
          python-version: "3.12"
      - name: Run the tests
        env:
          DETAIL: ${{ inputs.detail || 'short' }}
        run: |
          echo "Detail: $DETAIL"
          if [ "$DETAIL" = "full" ]; then
            python -m unittest discover -s tests -v
          else
            python -m unittest discover -s tests
          fi
```

In the Actions tab, choose "Daily tests", then "Run workflow", and pick `full`.

## Expected results

act imitated both events with this file. First the manual one with `full`, then the scheduled one, both shortened:

```text
Detail: full
test_version_and_usage (test_server.CommandLineTests.test_version_and_usage) ... ok
Ran 9 tests in 1.089s
```

```text
Detail: short
Ran 9 tests in 1.055s
```

In a scheduled run nobody fills the inputs, and `default` is not used. The part `|| 'short'` gives the value for that case. The button, the delay and the 60 days come from the documentation; act cannot show them.

## Common errors

Looking for the button while the file is only on a branch: it appears after the file reaches `main`. Exchanging the first two fields: `9 43` is not a valid time, but `6 17` is, and it means 17:06. Testing a schedule by waiting: add `workflow_dispatch` to the same file and start it by hand.

## Safety

Anyone with write access can press the button and choose the branch, so an input is not an approval. And a schedule runs with nobody watching: give it only the permissions that it needs, and do not trust it for work that must happen at an exact time.

## Guided activity

The workflow `practice/m01/manual-and-scheduled-runs/start/python-check.yml` tests Stockline with another version of Python. The file is vulnerable on purpose: do not copy it to a repository before you repair it. The team wants:

1. By hand, a choice between 3.12, 3.13 and 3.14, and a text with the reason.
2. By itself, once a week, on Monday at 03:17 in Brasilia (UTC-3), without `timezone`.
3. In the scheduled run, version 3.12 and the reason `scheduled run`.

Write first on which days and at which time, in Brasilia, the start file runs. Then:

```bash
python practice/check.py m01/manual-and-scheduled-runs
```

```text
Checking practice/m01/manual-and-scheduled-runs/start/python-check.yml
problem: job test, step 3: text from outside inside the command: inputs.reason
problem: missing command: echo "Reason: $REASON"
problem: on.workflow_dispatch.inputs.python.type: expected choice, found string
problem: on.workflow_dispatch.inputs.python.options: expected ["3.12", "3.13", "3.14"], found (nothing)
problem: on.schedule.0.cron: expected 17 6 * * 1, found 17 3 * * *
problem: jobs.test.steps.1.with.python-version: expected ${{ inputs.python || '3.12' }}, found ${{ inputs.python }}
problem: jobs.test.steps.2.env.REASON: expected ${{ inputs.reason || 'scheduled run' }}, found (nothing)
Result: 7 problem(s).
```

Repair it. Compare with the [answer](../answers/README.md#manual-and-scheduled-runs).

## Summary

A manual run asks for inputs, and a list is safer than free text. A schedule is in UTC, can be late, uses only the default branch and has no inputs. Put both events in one file to be able to test the schedule.

## Navigation

[Guide](../../../README.md) · [Previous: Using Actions](../using-actions/README.md) · [Next: Summaries and Annotations](../summaries-and-annotations/README.md)
