# Events and Filters

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Choose the events, branches and paths that start a workflow and explain a run that did not start

## Prerequisites

[Anatomy of a Workflow](../anatomy-of-a-workflow/README.md).

## Concepts

"I pushed and nothing happened" is one of the most common problems, and it gives no error message. To solve it, follow the path that GitHub follows. Something happens in the repository, GitHub [looks for workflow files](https://docs.github.com/en/actions/concepts/workflows-and-actions/workflows) in the commit of that event, and each file decides by its `on` key.

- **The file must be in that commit.** A workflow that exists only on `main` does not run for a push to an old branch that does not have it.
- **`branches`** filters by name. In `push`, it is the branch that received the commit. In `pull_request`, it is the branch that will receive the change.
- **`paths`** asks for at least one changed file that matches. The pattern starts at the root of the repository: `*` stops at a `/`, and `**` passes through folders.
- **`types`** chooses the activity of a pull request. Without it, the workflow runs when the pull request is [opened, reopened or receives commits](https://docs.github.com/en/actions/reference/workflows-and-actions/events-that-trigger-workflows#pull_request) (`synchronize`).

If one event has both `branches` and `paths`, both must match. Two more things stop a run: a commit message with [`[skip ci]`](https://docs.github.com/en/actions/how-tos/manage-workflow-runs/skip-workflow-runs), and a pull request with a merge conflict.

## Examples

This is only the `on` part of a workflow:

```yaml
on:
  push:
    branches: [main, "release/**"]
  pull_request:
    paths: ["app/**", "*.md"]
```

## Expected results

The results come from reading the [rules of GitHub](https://docs.github.com/en/actions/reference/workflows-and-actions/workflow-syntax) in December 2026, not from a run:

| What happened | Does it run? | Why |
|---|---|---|
| Push to `release/1.0` | Yes | The name matches `release/**` |
| Push to `fix-limit`, without a pull request | No | No pattern has this name |
| Pull request that changes `app/stock.py` | Yes | One changed file is enough |
| Pull request that changes only `docs/notes.md` | No | `*.md` is only for the root folder |
| Pull request that changes only `tests/test_stock.py` | No | The tests were forgotten in `paths` |

## Common errors

Leaving the pattern `*.md` without quotes: in YAML, a value cannot start with `*`. Forgetting the workflow file itself in `paths`: you change the pipeline and nothing tests the change. Using `paths` on a check that is required before the merge: a run that never starts leaves the check pending, and a later module solves this.

## Safety

A filter saves time, but it is not a protection. Anyone who can write a commit message can write `[skip ci]`. Do not treat "no red check" as "the change was tested": look for the run.

## Guided activity

A team uses the workflow in `practice/m01/events-and-filters/start/tests.yml`, in a repository whose main branch is `main`. Three people complain:

1. "I joined a change to main, and no run appeared."
2. "Even after we fix that, a change in the tests or in this workflow would not start it."
3. "My pull request was green. I sent one more commit, and it was never tested."

For each complaint, find the line that explains it. Then ask the checker, from the folder of the guide:

```bash
python practice/check.py m01/events-and-filters
```

```text
Checking practice/m01/events-and-filters/start/tests.yml
problem: on.push.branches: expected ["main"], found ["master"]
problem: on.push.paths: expected ["app/**", "tests/**", ".github/workflows/tests.yml"], found ["app/**"]
problem: on.pull_request.types: expected (nothing), found ["opened"]
Result: 3 problem(s).
```

Repair the file. Then say why actionlint, from the previous module, finds nothing wrong in the start file. Compare with the [answer](../answers/README.md#events-and-filters).

## Summary

A run starts when the file is in the commit, the event is listed and every filter of that event matches. When nothing starts, check these three in this order, then the commit message and a merge conflict.

## Navigation

[Guide](../../../README.md) · [Previous: Anatomy of a Workflow](../anatomy-of-a-workflow/README.md) · [Next: Jobs and Runners](../jobs-and-runners/README.md)
