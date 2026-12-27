# Usage and Cost

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Estimate what a pipeline uses and remove waste before removing checks

## Prerequisites

[Reusable Workflows](../reusable-workflows/README.md), and the measurements of [A Faster Pipeline](../../m03/a-faster-pipeline/README.md).

## Concepts

In December 2026, the standard machines of GitHub are free for public repositories, so your practice repository costs nothing. In a private one, the owner of the repository pays for time and storage. These are the [prices](https://docs.github.com/en/billing/reference/actions-runner-pricing) of that month, in US dollars. They change, so read the page before you decide:

| Machine | One minute |
|---|---|
| Linux, 2 cores | $0.006 |
| Windows, 2 cores | $0.010 |
| macOS, 3 or 4 cores | $0.062 |

The free plan [includes](https://docs.github.com/en/billing/concepts/product-billing/github-actions) $12 per month, the value of 2,000 Linux minutes, and 500 MB for artifacts and packages. Without a payment method, the jobs stop when it ends. Older texts speak of "multipliers" for Windows and macOS; the different prices now do that work.

Time is counted per job, and each one is rounded up to a whole minute. So the estimate is a multiplication: runs per month, times the rounded minutes of the jobs, times the price. Even when it is free, the same number says how long people wait.

Cut in this order, because the first items remove no check:

1. Runs that repeat another one: the same commit by `push` and by `pull_request`, a schedule without changes.
2. Runs that nobody will read: old commits of a pull request, with `concurrency`.
3. Files that nobody will download: `retention-days`.
4. Work done twice: cache, and very small jobs that could be one.
5. Only then, combinations of a matrix. Move them to a weekly run before you delete them.

## Examples

Estimate `tests.yml` as if the repository were private. It has four Linux jobs, and we suppose that each one takes less than a minute:

```python
import math

LINUX = 0.006
seconds = [25, 20, 40, 5]  # lint, test, postgres, result: invented times
minutes = sum(math.ceil(value / 60) for value in seconds)
print(minutes, "minutes per run,", sum(seconds), "seconds of work")
print("300 runs per month: $%.2f" % (300 * minutes * LINUX))
```

To use your own numbers, open a run and look at the time of each job. In a private repository, ["Usage"](https://docs.github.com/en/actions/how-tos/monitor-workflows/view-job-execution-time) on the same page shows the minutes that count.

## Expected results

The program, run on a Linux machine, says:

```text
4 minutes per run, 90 seconds of work
300 runs per month: $7.20
```

Four minutes for 90 seconds: the difference is the rounding. The job `result` takes 5 seconds and costs as much as `postgres`. It is still worth it, because it is what protects `main`. This is the kind of decision that a number helps to make.

## Common errors

Removing Windows from the matrix before looking at the schedule: you lose a check and keep the largest waste. Adding a filter of `paths` to a workflow with a required check: it never reports, as you saw in [Required Checks](../../m03/required-checks/README.md). Forgetting the re-runs: each attempt counts again.

## Safety

A sudden rise in usage is also a sign of an attack: someone may be using your runners for their own work. Keep the time limits and the approval of forks. If you add a payment method, create a budget that stops the usage, not only one that sends an e-mail.

## Guided activity

`practice/m08/usage-and-cost/start/compatibility.yml` tests Stockline in six combinations. No ruleset requires it. Suppose a private repository and one month of 30 days with:

- 100 commits sent to branches with an open pull request, and 20 merges to `main`;
- 40 seconds for each Linux job, and 80 for each Windows job;
- a package of 2 MB in each job.

```bash
python practice/check.py m08/usage-and-cost
```

```text
Checking practice/m08/usage-and-cost/start/compatibility.yml
problem: on.push.branches: expected ["main"], found (nothing)
problem: on.schedule.0.cron: expected 17 6 * * 1, found 0 * * * *
problem: concurrency.group: expected ${{ github.workflow }}-${{ github.event_name == 'pull_request' && github.ref || github.run_id }}, found (nothing)
problem: concurrency.cancel-in-progress: expected ${{ github.event_name == 'pull_request' }}, found (nothing)
problem: jobs.test.steps.4.with.retention-days: expected 7, found 90
Result: 5 problem(s).
```

1. Without the checker, count the runs of the month by origin: branches, `main` and schedule.
2. How much does one run cost, and the month? Which origin is the largest?
3. Repair the file without removing a combination, and calculate again. Do the packages fit in 500 MB?

Compare with the [answer](../answers/README.md#usage-and-cost).

## Summary

Count runs, round each job up, multiply by the price of its machine. Then remove what is repeated or unread, and only at the end discuss a check. The prices have a date; the method does not.

## Navigation

[Guide](../../../README.md) · [Previous: Reusable Workflows](../reusable-workflows/README.md) · [Next: Keeping a Pipeline Alive](../keeping-a-pipeline-alive/README.md)
