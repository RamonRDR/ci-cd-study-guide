# Required Checks

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Require the right checks before a merge and avoid the ones that never report

## Prerequisites

[Coverage and Reports](../coverage-and-reports/README.md), with the jobs `lint`, `test` and `postgres` in `tests.yml`.

## Concepts

Until now, a red check is only information: the merge button still works. A ruleset changes that. It is a list of rules for a branch, and one of them requires that some checks pass before a change enters. In December 2026, rulesets are [available in the free plan for public repositories](https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-rulesets/available-rules-for-rulesets).

The rule knows a check only by its name: the `name` of the job or, without it, its key, such as `test`. In a matrix, the name includes the values. GitHub then compares names and results, [with these effects](https://docs.github.com/en/pull-requests/how-tos/merge-and-close-pull-requests/troubleshooting-required-status-checks):

| Situation | The required check | Merge |
|---|---|---|
| The job failed | Failure | Blocked |
| A filter of `paths` or `branches` stopped the workflow | Never reports, stays pending | Blocked, with no end |
| The job was renamed | The old name never reports | Blocked, with no end |
| An `if` skipped the job | Counts as success | Allowed |
| A job in `needs` failed, so this one was skipped | Skipped, may not block | Can be allowed |

The last two rows are the dangerous ones: nothing ran, and the door is open.

## Examples

Instead of requiring three names, add one job that waits for the others and judges them. Then the ruleset has one name that never changes:

```yaml
  result:
    needs: [lint, test, postgres]
    if: ${{ always() }}
    runs-on: ubuntu-latest
    timeout-minutes: 2
    steps:
      - name: Every job must have passed
        env:
          RESULTS: ${{ join(needs.*.result, ' ') }}
        run: test "$RESULTS" = "success success success"
```

`always()` makes it run even after a failure, and the comparison accepts only three successes. Push it on a branch and wait for one run, because GitHub offers only checks that completed in the last seven days. Then [create the ruleset](https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-rulesets/creating-rulesets-for-a-repository):

1. In Settings, open Rulesets, choose "New ruleset" and then "New branch ruleset".
2. Give it a name, keep it Active, leave the bypass list empty and add the default branch as the target.
3. Select the rule that requires a pull request, with zero approvals, because GitHub does not let you approve your own change.
4. Select the rule that requires status checks, add `result`, and create the ruleset.

## Expected results

The workflow was run with act after planting an error in `app/stock.py`. The job `result` ran and failed. Without `always()`, it did not run at all:

```text
[Tests/lint    ] Job succeeded
[Tests/test    ] Job failed
[Tests/postgres] Job failed
[Tests/result  ] Failure - Main Every job must have passed
[Tests/result  ] Job failed
```

act does not imitate a ruleset. The steps and the table come from the documentation, read in December 2026. After you create the ruleset, a direct push to `main` is refused, and changes enter by pull request. To go back, change the ruleset to Disabled.

## Common errors

Renaming a job and discovering that every pull request waits forever: change the ruleset and the name together. Requiring a check that calls an unstable external service: one bad day of that service stops the whole team. Adding a job and forgetting it in `needs` of `result`: nobody requires it.

## Safety

A pull request can also change the workflow, and the changed version is the one that runs. A required check does not replace reading the diff of `.github/workflows`. A person in the bypass list can ignore all of this, so keep that list short.

## Guided activity

The ruleset requires `result`, and the workflow is `practice/m03/required-checks/start/tests.yml`. In the folder of the guide:

```bash
python practice/check.py m03/required-checks
```

```text
Checking practice/m03/required-checks/start/tests.yml
problem: on.pull_request.paths: expected (nothing), found ["app/**", "tests/**"]
problem: jobs.result.needs: expected ["lint", "test", "postgres"], found ["lint", "test"]
problem: jobs.result.if: expected ${{ always() }}, found (nothing)
problem: jobs.result.steps.0.run: expected test "$RESULTS" = "success success success", found test "$RESULTS" = "success success"
Result: 4 problem(s).
```

With the start file, predict if each pull request can be merged, and why:

1. It changes only `README.md`.
2. It breaks a test of the folder `tests`.
3. It breaks only the PostgreSQL tests.

Repair the file and predict again. Compare with the [answer](../answers/README.md#required-checks).

## Summary

Require one job that always runs, waits for the others and accepts only success. Never put a filter on the workflow of a required check, and treat its name as part of the contract.

## Navigation

[Guide](../../../README.md) · [Previous: Coverage and Reports](../coverage-and-reports/README.md) · [Next: A Faster Pipeline](../a-faster-pipeline/README.md)
