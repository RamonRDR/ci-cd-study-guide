# Timeouts and Failures

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Limit the time of a job and decide which failures stop the pipeline

## Prerequisites

[Matrix Builds](../matrix-builds/README.md).

## Concepts

A command that waits for an answer that never comes does not fail. It just stays there, holds the pull request and uses machine time. A limit turns "stuck" into "failed", which someone can see and fix.

`timeout-minutes` exists for the job and for each step, in whole minutes. Without it, a job can last [360 minutes](https://docs.github.com/en/actions/reference/workflows-and-actions/workflow-syntax#jobsjob_idtimeout-minutes). Choose the number by looking at real runs: take the slowest normal one and leave some room, for example twice that time. A limit on one step tells you which command was stuck.

The other decision is which failures stop the pipeline. The default is good: a failed step stops the job, and a failed job makes the run fail. `continue-on-error` changes that. In a step, the job goes on as if the step had passed. In a job, the run can pass even if that job fails.

So a step has two results:

- `steps.ID.outcome` is what happened.
- `steps.ID.conclusion` is what counts, after `continue-on-error` is applied.

## Examples

The team wants a changelog, but not everybody writes it yet. On a pull request, its absence only gives a warning. On `main`, it stops the pipeline:

```yaml
name: Failures
on:
  push:
    branches: [main]
  pull_request:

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
      - name: Look for the changelog
        id: changelog
        continue-on-error: ${{ github.event_name == 'pull_request' }}
        run: test -f CHANGELOG.md
      - name: Warn
        if: steps.changelog.outcome == 'failure'
        env:
          OUTCOME: ${{ steps.changelog.outcome }}
          CONCLUSION: ${{ steps.changelog.conclusion }}
        run: echo "::warning::No CHANGELOG.md (outcome $OUTCOME, conclusion $CONCLUSION)"
      - name: Run the tests
        timeout-minutes: 2
        run: python3 -m unittest discover -s tests
```

## Expected results

With act and without the file, the pull request showed this and ended green:

```text
::warning::No CHANGELOG.md (outcome failure, conclusion success)
Ran 9 tests in 1.083s
OK
```

On a push, the same missing file stopped the job at the second step, and the tests did not run. In a separate test, a step with `timeout-minutes: 1` and a command of 90 seconds was stopped after one minute, and the job failed.

## Common errors

Reading `conclusion` to discover a failure that was allowed: it says `success`; read `outcome`. Raising the limit every time that it is reached: first find what became slow. Choosing a limit equal to the normal time: one slow day makes a good change fail.

## Safety

`continue-on-error: true`, written as a fixed value, hides the failure forever, and the checker of this guide refuses it. If a check may fail for now, write the condition, show a warning as in the example, and set a date to make it mandatory. Never allow failures in tests or in security checks.

## Guided activity

Part one. These are the steps of a job that runs on a push. Write which of the texts one, two, three and four are printed, and whether the job ends green or red:

```yaml
steps:
  - name: Optional
    id: optional
    continue-on-error: ${{ github.event_name == 'push' }}
    run: exit 3
  - name: One
    if: failure()
    run: echo "one"
  - name: Two
    if: steps.optional.outcome == 'failure'
    run: echo "two"
  - name: Three
    if: steps.optional.conclusion == 'failure'
    run: echo "three"
  - name: Required
    run: exit 4
  - name: Four
    run: echo "four"
```

Part two. The last 20 runs of a job took between 3 and 4 minutes, except one that took 6 because the network was slow. It has no limit. Which `timeout-minutes` do you choose: 4, 12 or 120? What does each of the other two cause?

Part three. Say which failures should stop the pipeline, and which can be only a warning for now: the unit tests, a new spelling check of the documentation, the build of the package.

Compare with the [answer](../answers/README.md#timeouts-and-failures).

## Summary

Give each job a limit based on its real time. Leave failures to stop the pipeline, and allow one only by a written condition and with a visible warning. `outcome` tells what happened, and `conclusion` tells what counts.

## Navigation

[Guide](../../../README.md) · [Previous: Matrix Builds](../matrix-builds/README.md) · [Next: Concurrency](../concurrency/README.md)
