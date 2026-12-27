# Pull Requests from Forks

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Test a contribution from a fork without giving it secrets or a write token

## Prerequisites

[Script Injection](../script-injection/README.md).

## Concepts

A fork is a copy of your repository in the account of another person. That person changes the copy and proposes the change by a pull request. You want to test it before you read every line, and the tests run the code of a stranger.

`pull_request` was made for this. When the change comes from a fork, GitHub gives a token that only reads and [does not give the secrets](https://docs.github.com/en/actions/reference/workflows-and-actions/events-that-trigger-workflows#pull_request). Two other events are different, because they work for the repository and not for the change:

| Event | Workflow file used | Secrets and write token, from a fork |
|---|---|---|
| `pull_request` | The one of the proposed change | No |
| `pull_request_target` | The one of the default branch | Possible |
| `workflow_run`, after another workflow | The one of the default branch | Possible |

The last two exist to label or comment on a contribution. They are safe only while they do not run its code. If such a workflow downloads the pull request and runs its tests, a stranger's code runs with your secrets.

## Examples

This is a bad example, in two fragments of one file. The event is trusted, and the checkout asks for the code of the pull request:

```yaml
# Bad example: a trusted event with the code of a stranger.
on:
  pull_request_target:
```

```yaml
      # Bad example, same file: this downloads the proposed change.
      - uses: actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1 # v7.0.1
        with:
          persist-credentials: false
          ref: ${{ github.event.pull_request.head.sha }}
```

The correction is shorter. Your `tests.yml` already has it:

```yaml
on:
  pull_request:

permissions:
  contents: read
```

```yaml
      - uses: actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1 # v7.0.1
        with:
          persist-credentials: false
```

## Expected results

GitHub closed several of these doors by default, as read in its pages in December 2026:

- [December 8, 2025](https://github.blog/changelog/2025-11-07-actions-pull_request_target-and-environment-branch-protections-changes/): `pull_request_target` always uses the workflow of the default branch. An old and vulnerable file, forgotten on another branch, no longer runs.
- [June 18, 2026](https://github.blog/changelog/2026-06-18-safer-pull_request_target-defaults-for-github-actions-checkout): `actions/checkout` version 7 refuses the code of a fork in these two events. A `git` command inside `run` can still download it.
- [December 2, 2026](https://github.blog/changelog/2026-11-02-pull_request_target-blocked-by-default-december-2): in public repositories, `pull_request_target` is blocked unless a policy of the repository or organization allows it.

This lesson was read in the documentation, not run: act does not imitate forks, their token or these blocks.

## Common errors

Changing to `pull_request_target` because the secret arrives empty in a fork: it is empty to protect you. Turning on `allow-unsafe-pr-checkout` to make a red checkout green: the name of the option is the warning. Trusting a file that the untrusted run saved as an artifact: a `workflow_run` that executes it has the same problem.

## Safety

By default, a public repository asks for your approval before it runs the workflows of a person who [contributes for the first time](https://docs.github.com/en/actions/how-tos/manage-workflow-runs/approve-runs-from-forks). Before you press the button, read the diff, first of all `.github/workflows` and the tests. This approval [does not cover](https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/enabling-features-for-your-repository/managing-github-actions-settings-for-a-repository) `pull_request_target`, which runs without asking when it is allowed.

## Guided activity

Someone wrote `practice/m04/pull-requests-from-forks/start/tests.yml` so that the tests of a fork could use a key. The file is a bad example: read it, and do not copy it to a repository. In the folder of the guide:

```bash
python practice/check.py m04/pull-requests-from-forks
```

```text
Checking practice/m04/pull-requests-from-forks/start/tests.yml
problem: missing trigger: pull_request
problem: permission not needed: contents: write
problem: pull_request_target downloads the code of a pull request: job test, step 1
problem: on.pull_request_target: expected (nothing), found {"types": ["opened", "synchronize"]}
problem: jobs.test.steps.0.with: expected {"persist-credentials": "false"}, found {"persist-credentials": "false", "ref": "${{ github.event.pull_request.head.sha }}", "allow-unsafe-pr-checkout": "true"}
problem: jobs.test.steps.2.env: expected (nothing), found {"WAREHOUSE_KEY": "${{ secrets.WAREHOUSE_KEY }}"}
Result: 6 problem(s).
```

1. Which three things together make this file dangerous? What changes if you remove only one of them?
2. In your public repository, would this workflow run today? Is that a reason to leave it there?
3. Repair it. If one test really needs the key, when can it run?

Compare with the [answer](../answers/README.md#pull-requests-from-forks).

## Summary

Test contributions with `pull_request`, a token that reads and no secrets. Never join a trusted event and the code of the pull request. The new blocks of GitHub help, but the rule is yours to keep.

## Navigation

[Guide](../../../README.md) · [Previous: Script Injection](../script-injection/README.md) · [Next: Pinning Actions](../pinning-actions/README.md)
