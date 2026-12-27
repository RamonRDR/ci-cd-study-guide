# Using Actions

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Decide between an action and a command, and read the inputs and the source of an action

## Prerequisites

[Steps and Shells](../steps-and-shells/README.md).

## Concepts

An action is a program that someone else wrote, and it runs with the same access as your job. So first ask if you need it.

| Use a command when | Use an action when |
|---|---|
| One or two lines do the work | The work talks to GitHub, such as checkout or cache |
| You want to run the same line on your machine | It hides real differences between systems, such as installing Python |

Each action has a file named `action.yml` at the root of its repository. Read three parts: `inputs` are the names that you can write under `with`, `default` is what happens when you write nothing, and `runs` says what is executed.

After `@` comes the version. A tag such as `v7` is a name that its owner can move to other code at any time. A full commit SHA is the code itself, and the comment beside it is only for people. GitHub calls the SHA of a released version [the safest choice](https://docs.github.com/en/actions/reference/workflows-and-actions/workflow-syntax#jobsjob_idstepsuses) after `@`.

Since [October 28, 2026](https://github.blog/changelog/2026-10-28-github-actions-workflow-lockfiles-are-generally-available), there is another way: a lockfile, `.github/workflows/actions.lock`, records the commit of each action, and the workflow keeps a readable tag. It is optional and also covers the actions used inside other actions. In December 2026, the [security page](https://docs.github.com/en/actions/reference/security/secure-use) of GitHub recommends the lockfile first, and the SHA where a lockfile is not possible. This guide pins by SHA in the workflow itself, so that you see what runs in the file you are reading.

## Examples

Before you use an action, check which commit its version has. This command only reads:

```bash
git ls-remote https://github.com/actions/setup-python "refs/tags/v7*"
```

Then open the file `action.yml` [at that commit](https://github.com/actions/setup-python/blob/6d4fd22b20465ccc0f7354476588e8df7c9ca0e0/action.yml). This is a part of it, with short descriptions:

```yaml
inputs:
  python-version:
    description: "Version range or exact version"
  check-latest:
    description: "Look for the latest version"
    default: false
runs:
  using: 'node24'
  main: 'dist/setup/index.js'
```

## Expected results

The first command gave this on December 27, 2026:

```text
6d4fd22b20465ccc0f7354476588e8df7c9ca0e0	refs/tags/v7
5fda3b95a4ea91299a34e894583c3862153e4b97	refs/tags/v7.0.0
6d4fd22b20465ccc0f7354476588e8df7c9ca0e0	refs/tags/v7.1.0
```

`v7` and `v7.1.0` are the same commit today. When version 7.2.0 appears, `v7` will probably move to it, and a workflow that uses `@v7` will change without a commit in your repository.

## Common errors

Writing an input that does not exist: GitHub gives only a warning, and the action works as if you wrote nothing. Writing `python-version: 3.10` without quotes: YAML reads the number 3.1. Copying a SHA from a forum: take it from the repository of the action.

## Safety

A fixed SHA stops surprises, not bad code: you still trust what that commit does. It also stays old. Review the versions from time to time, read what changed, and update the SHA and the comment together.

## Guided activity

In `practice/m01/using-actions/start/tests.yml`, three things about the actions are wrong. A repository that does not require SHAs would still show a green run. Open the `action.yml` of [checkout](https://github.com/actions/checkout/blob/3d3c42e5aac5ba805825da76410c181273ba90b1/action.yml) and the one of setup-python above, and answer:

1. Which version of Python runs the tests?
2. What does checkout do with the access key when nobody says anything?
3. Is `python -m unittest discover -s tests` a good candidate for an action?

Then ask the checker and repair the file:

```bash
python practice/check.py m01/using-actions
```

```text
Checking practice/m01/using-actions/start/tests.yml
problem: job test, step 1: action without a full commit SHA: actions/checkout@v7
problem: jobs.test.steps.0.with.persist-credentials: expected false, found (nothing)
problem: jobs.test.steps.1.with.python-version: expected 3.12, found (nothing)
Result: 3 problem(s).
```

Compare with the [answer](../answers/README.md#using-actions).

## Summary

Prefer a command when it is short. When you use an action, read its inputs and defaults, find the commit of the version, and pin that commit with the version in a comment.

## Navigation

[Guide](../../../README.md) · [Previous: Steps and Shells](../steps-and-shells/README.md) · [Next: Manual and Scheduled Runs](../manual-and-scheduled-runs/README.md)
