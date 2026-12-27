# Job Dependencies

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Order jobs by what they need and explain what happens after a failed or skipped job

## Prerequisites

[Step and Job Outputs](../step-and-job-outputs/README.md).

## Concepts

Jobs start together unless you say otherwise. That is good for speed and bad for a package that is built before the tests end. `needs` names the jobs that must finish first, and by default they must also succeed.

A finished job has one of four results: `success`, `failure`, `cancelled` or `skipped`. A job is skipped when its own `if` is false, or when a job that it needs failed or was skipped. The effect continues along the chain, as the [reference](https://docs.github.com/en/actions/reference/workflows-and-actions/workflow-syntax#jobsjob_idneeds) says.

Sometimes a job must run even so, for example to report what happened. Its `if` then needs a status function. `${{ !cancelled() }}` means "run with success or failure, but not if someone cancelled". `failure()` means "run only if some job before me failed". Inside that job, `needs.JOB.result` tells the result of each one. The last lesson of this module returns to these functions.

## Examples

`package` needs two jobs, and `publish` needs `package`. The two switches let you break or skip the tests on purpose when you start the workflow by hand:

```yaml
name: Dependencies
on:
  workflow_dispatch:
    inputs:
      break:
        type: boolean
        default: false
      skip:
        type: boolean
        default: false

permissions:
  contents: read

jobs:
  test:
    if: ${{ !inputs.skip }}
    runs-on: ubuntu-latest
    timeout-minutes: 5
    steps:
      - name: Stand-in for the tests
        env:
          BREAK: ${{ inputs.break }}
        run: test "$BREAK" != "true"

  docs:
    runs-on: ubuntu-latest
    timeout-minutes: 5
    steps:
      - run: echo "docs runs"

  package:
    needs: [test, docs]
    runs-on: ubuntu-latest
    timeout-minutes: 5
    steps:
      - run: echo "package runs"

  publish:
    needs: package
    runs-on: ubuntu-latest
    timeout-minutes: 5
    steps:
      - run: echo "publish runs"

  report:
    needs: [test, docs, package]
    if: ${{ !cancelled() }}
    runs-on: ubuntu-latest
    timeout-minutes: 5
    steps:
      - env:
          TEST: ${{ needs.test.result }}
          DOCS: ${{ needs.docs.result }}
          PACKAGE: ${{ needs.package.result }}
        run: echo "test=$TEST docs=$DOCS package=$PACKAGE"
```

## Expected results

These are the lines of `report` in three runs with act: normal, with `break` and with `skip`:

```text
test=success docs=success package=success
test=failure docs=success package=skipped
test=skipped docs=success package=skipped
```

In the second and third runs, `publish` did not run either. The second run ended as failed, although `report` was green. The third one ended as successful, although nothing was tested or packaged.

## Common errors

Expecting files to pass through `needs`: it gives order and outputs, and each job still has its own machine. Writing `if: needs.test.result == 'failure'` without a status function: the default rule also asks for success, so the job never runs. Linking every job to the previous one: a chain that nobody needs only makes people wait.

## Safety

Never put `always()` or `!cancelled()` on a job that publishes or deploys. Its purpose is to ignore the result of the jobs before it, so a version whose tests failed would go out. Those functions are for reports and cleanup.

## Guided activity

This is the plan of another workflow, with one line per job:

```text
lint:    no needs
test:    no needs
package: needs lint and test, runs if inputs.case != 'package'
smoke:   needs package
notify:  needs package and smoke, runs if failure()
```

Copy the table and fill it with success, failure or skipped. Do not run anything yet:

| Case | package | smoke | notify | Whole run |
|---|---|---|---|---|
| 1. Everything passes | ? | ? | ? | ? |
| 2. `lint` fails | ? | ? | ? | ? |
| 3. The `if` of `package` is false | ? | ? | ? | ? |

Then answer: in case 3, does somebody receive a warning that no package exists? Compare with the [answer](../answers/README.md#job-dependencies).

## Summary

`needs` creates the order and blocks what depends on a failed or skipped job. A status function in `if` changes that, for reports only. A skipped job does not make the run fail, so a green run can mean that nothing was done.

## Navigation

[Guide](../../../README.md) · [Previous: Step and Job Outputs](../step-and-job-outputs/README.md) · [Next: Matrix Builds](../matrix-builds/README.md)
