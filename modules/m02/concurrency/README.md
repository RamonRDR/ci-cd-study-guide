# Concurrency

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Cancel replaced runs of a pull request without interrupting a deployment

## Prerequisites

[Timeouts and Failures](../timeouts-and-failures/README.md).

## Concepts

You push three commits to a pull request in five minutes. Three runs start, and only the last one matters. At the same time, two deployments that run together can leave the server with half of each version. The key `concurrency` solves both: it gives a name to a group, and only one run or job of the group runs at a time.

What happens to the others depends on two keys. These are the rules of the [official page](https://docs.github.com/en/actions/reference/workflows-and-actions/workflow-syntax#concurrency), read in December 2026:

| You write | The one that is running | The ones that wait |
|---|---|---|
| Only `group` | Continues | Only the newest waits; the older one is cancelled |
| `cancel-in-progress: true` | Is cancelled | The newest starts |
| `queue: max` | Continues | Up to 100 wait in a queue |

`queue` [arrived in May 2026](https://github.blog/changelog/2026-05-07-github-actions-concurrency-groups-now-allow-larger-queues) and cannot be used together with `cancel-in-progress: true`. actionlint 1.7.12 does not know the key yet and reports it as an error.

The name of the group decides who competes with whom. It is shared by the whole repository, so two workflows with the same name disturb each other. Start it with `github.workflow`.

## Examples

For a workflow that only runs tests on pull requests, put this fragment at the level of `on` and `jobs`:

```yaml
concurrency:
  group: ${{ github.workflow }}-${{ github.ref }}
  cancel-in-progress: true
```

`github.ref` is different in each pull request, so a new commit cancels only the previous run of the same one. When the same workflow also runs on `main`, cancelling is no longer good: each commit of `main` deserves its result. An expression separates the two cases:

```yaml
concurrency:
  group: ${{ github.workflow }}-${{ github.event_name == 'pull_request' && github.ref || github.run_id }}
  cancel-in-progress: ${{ github.event_name == 'pull_request' }}
```

Read `A && B || C` as "if A, then B, else C". `github.run_id` is unique, so each run on `main` is alone in its group. A deployment has its own fragment, inside the job:

```yaml
concurrency:
  group: stockline-production
  cancel-in-progress: false
```

## Expected results

On GitHub, you should see the older run of the pull request as cancelled, and a second deployment as pending while the first one runs. This lesson was not run: act does not imitate groups. The rules come from the documentation, and the fragments were checked with actionlint inside complete workflows.

## Common errors

One fixed name for everything: pull requests of different people cancel each other. Using `github.run_id` in the group of a deployment: every run has its own group, so nothing waits. Expecting that every deployment will happen: without `queue: max`, a newer one replaces the one that was waiting. Counting on the exact order of the queue: GitHub does not guarantee it.

## Safety

Cancel only what can be repeated without damage, such as tests. A deployment, a migration of a database or a publication that stops in the middle can leave a state that nobody planned. Notice that a rule at the level of the workflow also cancels the deployment job inside it.

## Guided activity

`practice/m02/concurrency/start/delivery.yml` tests pull requests and `main`, and has a job that stands for the deployment. Its group is the fixed text `stockline`, with `cancel-in-progress: true`. Predict what happens in each case:

1. Pull request 7 is being tested, and someone sends a commit to pull request 8.
2. The deployment of `main` is halfway, and someone opens a pull request.

```bash
python practice/check.py m02/concurrency
```

```text
Checking practice/m02/concurrency/start/delivery.yml
problem: concurrency.group: expected ${{ github.workflow }}-${{ github.event_name == 'pull_request' && github.ref || github.run_id }}, found stockline
problem: concurrency.cancel-in-progress: expected ${{ github.event_name == 'pull_request' }}, found true
problem: jobs.deploy.concurrency.group: expected stockline-production, found (nothing)
problem: jobs.deploy.concurrency.cancel-in-progress: expected false, found (nothing)
Result: 4 problem(s).
```

Repair the file. Then predict again, with the repaired file: three commits reach `main`, one minute apart, and each deployment takes ten minutes. How many deployments run? Compare with the [answer](../answers/README.md#concurrency).

## Summary

The group says who competes, and `cancel-in-progress` says whether the running one dies. Cancel old tests of the same pull request, keep each run of `main`, and make deployments wait in a group of their own.

## Navigation

[Guide](../../../README.md) · [Previous: Timeouts and Failures](../timeouts-and-failures/README.md) · [Next: Status Functions and Cleanup](../status-functions-and-cleanup/README.md)
