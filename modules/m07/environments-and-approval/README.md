# Environments and Approval

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Protect an environment with an approval and limit which branch or tag reaches it

## Prerequisites

[What a Deployment Changes](../what-a-deployment-changes/README.md).

## Concepts

Until now, whoever joins a change to `main` also decides everything that comes after. For production you want one more question, asked just before it happens: can this go now? In GitHub, that question belongs to an environment. It is a name with rules, and a job enters it with the key `environment`.

The job does not start before every rule is satisfied. In December 2026, public repositories have [all of these](https://docs.github.com/en/actions/reference/workflows-and-actions/deployments-and-environments) in the free plan:

| Rule | What it does |
|---|---|
| Required reviewers | Up to six people or teams are listed, and one approval is enough |
| Prevent self-review | Who started the deployment cannot approve it |
| Wait timer | Waits a number of minutes, up to 30 days |
| Deployment branches and tags | Only the names that you list can enter |

An environment also has its own variables and secrets. The same name, for example `WAREHOUSE`, can have one value in `staging` and another in `production`, and a secret reaches the job only after the approval. A job that nobody approves [fails after 30 days](https://docs.github.com/en/actions/how-tos/deploy/configure-and-manage-deployments/control-deployments).

## Examples

In Settings, open Environments and create two, `staging` and `production`:

1. In both, under "Deployment branches and tags", choose "Selected branches and tags" and add the branch `main`.
2. In `production`, select "Required reviewers" and add yourself. You work alone here, so leave "Prevent self-review" off, or nobody could approve. In a team, turn it on.
3. In both, add the environment variable `WAREHOUSE`, with the value `test` in one and `main` in the other.

Then bring `.github/workflows/approval.yml` to `main` by pull request and press "Run workflow":

```yaml
name: Approval
on:
  workflow_dispatch:

permissions: {}

jobs:
  staging:
    runs-on: ubuntu-latest
    timeout-minutes: 2
    environment: staging
    steps:
      - name: Show the value of this environment
        env:
          WAREHOUSE: ${{ vars.WAREHOUSE }}
        run: echo "This job works with the $WAREHOUSE warehouse"

  production:
    needs: staging
    runs-on: ubuntu-latest
    timeout-minutes: 2
    environment: production
    concurrency:
      group: stockline-production
      cancel-in-progress: false
    steps:
      - name: Show the value of this environment
        env:
          WAREHOUSE: ${{ vars.WAREHOUSE }}
        run: echo "This job works with the $WAREHOUSE warehouse"
```

## Expected results

By the documentation, `staging` runs at once, and `production` shows "Waiting". Open the run, press "Review deployments", select the environment and choose "Approve and deploy" or "Reject". A rejection makes the run fail.

act knows nothing about environments: here it ran both jobs without asking, with one value of `WAREHOUSE` for the two. So this lesson was read in the documentation, and only you can see the rules work.

## Common errors

Writing the name with an error: GitHub [creates the missing environment](https://docs.github.com/en/actions/how-tos/deploy/configure-and-manage-deployments/manage-environments), without any rule, and the job runs. Expecting that an environment makes deployments wait for each other: that is the work of `concurrency`, and the two [are not connected](https://docs.github.com/en/actions/how-tos/deploy/configure-and-manage-deployments/control-deployments). Approving an old run that was forgotten: production goes back to an older version. Reject it.

## Safety

By default, an administrator can skip the rules. Turn off "Allow administrators to bypass configured protection rules" in `production`. The approval is also only as good as the reading: before you press the button, look at the commit, the result of staging and the list of the previous lesson.

## Guided activity

`practice/m07/environments-and-approval/start/approval.yml` was written in a hurry. In the folder of the guide:

```bash
python practice/check.py m07/environments-and-approval
```

```text
Checking practice/m07/environments-and-approval/start/approval.yml
problem: jobs.staging.environment: expected staging, found (nothing)
problem: jobs.production.needs: expected staging, found (nothing)
problem: jobs.production.environment: expected production, found prod
problem: jobs.production.concurrency.cancel-in-progress: expected false, found true
Result: 4 problem(s).
```

1. With the start file and your two environments, does anybody ask for an approval? What do you find later in Settings?
2. What does the job `staging` print?
3. Repair the file. In your repository, create a branch `try-approval` from `main`, push it, and run the workflow on that branch. Predict the result first.

Delete the branch and compare with the [answer](../answers/README.md#environments-and-approval).

## Summary

An environment holds a job until its rules are satisfied, and only then gives it the secrets. List who approves and which branches can enter, write the name exactly, and use `concurrency` for the order.

## Navigation

[Guide](../../../README.md) · [Previous: What a Deployment Changes](../what-a-deployment-changes/README.md) · [Next: Deploying to Staging](../deploying-to-staging/README.md)
