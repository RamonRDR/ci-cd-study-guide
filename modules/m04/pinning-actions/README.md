# Pinning Actions

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Fix the exact commit of each action by SHA or lockfile and say what stays outside

## Prerequisites

[Pull Requests from Forks](../pull-requests-from-forks/README.md), and [Using Actions](../../m01/using-actions/README.md), where you pinned the first action.

## Concepts

You already write the full commit of each action. That fixes the code of that repository, and only that. An action can bring other code when it runs, and this code has its own versions:

| What runs | Fixed by the SHA in your file? | What fixes it |
|---|---|---|
| The action itself | Yes | The SHA or the lockfile |
| An action used inside it | Only if its author used a SHA | The lockfile |
| A program that it downloads | No | An exact version in `with`, if it checks the file |
| A container image | No | The digest `@sha256:` |
| The runner image | No | Nothing: `ubuntu-latest` moves |

The lockfile, `.github/workflows/actions.lock`, solves the second row. The program that writes it follows the actions inside the actions and [records a commit for each](https://docs.github.com/en/actions/concepts/security/workflow-dependency-lockfiles). GitHub runs only what is recorded. It does not cover images, downloads or a reusable workflow of another repository.

## Examples

First, the row that surprises people. The action `upload-pages-artifact` is made of steps, and one of them uses another action. These are the lines in two of its versions, read on December 27, 2026:

```text
v3.0.1: uses: actions/upload-artifact@v4
v5.0.1: uses: actions/upload-artifact@043fb46d1a93c77aae656e7c1c64a875d1fc6a0a # v7.0.1
```

To check a commit, ask the repository of the action. The `*` also shows a second line that some tags have:

```bash
git ls-remote https://github.com/actions/checkout "refs/tags/v6.0.3*"
```

To use a lockfile, you need the [GitHub CLI](https://cli.github.com/) with your login. The [extension](https://github.com/github/gh-actions-lock) reads the workflows, writes the lockfile and can check it later without changing anything:

```bash
gh extension install github/gh-actions-lock
gh actions-lock
gh actions-lock --verify
```

## Expected results

`git ls-remote` gave this:

```text
9f698171ed81b15d1823a05fc7211befd50c8ae0	refs/tags/v6.0.3
df4cb1c069e1874edd31b4311f1884172cec0e10	refs/tags/v6.0.3^{}
```

Two lines mean that the tag is an object with its own message. The commit is the one with `^{}`, and that is the SHA to use. A tag with one line points directly to the commit.

The lockfile was not generated for this lesson, because it needs a login on GitHub. This is a part of the one that the extension uses in its own repository, read in December 2026:

```text
workflows:
    '.github/workflows/verify-lockfile.yml':
        - 'actions/checkout@v7.0.1'
dependencies:
    'actions/checkout@v7.0.1':
        ref: 'v7.0.1'
        commit: 'sha1-3d3c42e5aac5ba805825da76410c181273ba90b1'
        owner_id: 44036562
        repo_id: 197814629
```

It is the same commit that you use. The two numbers identify the owner and the repository, so another person who takes an abandoned name does not take its place. An action that uses others also has a list `uses`.

## Common errors

Editing the lockfile by hand: run the extension again and review the difference. Changing `uses` and forgetting to run it: the action is not in the lockfile, and the run is refused. Deleting the lockfile to make an error disappear: you also delete the versions that you had reviewed.

## Safety

Take a SHA from the repository of the action, never from a fork: GitHub can show a commit of a fork [under the address of the original](https://docs.github.com/en/actions/reference/security/secure-use). `git ls-remote` with the tag avoids that error. And a fixed version is not a good version: someone still has to read it.

## Guided activity

The workflow `practice/m04/pinning-actions/start/tests.yml` runs the tests twice, once on the runner and once inside a container. Three things are not fixed or are false. In the folder of the guide:

```bash
python practice/check.py m04/pinning-actions
```

```text
Checking practice/m04/pinning-actions/start/tests.yml
problem: job test, step 1: action without a full commit SHA: actions/checkout@v7
problem: job in-container: image without a tag and a digest: container: python:3.12-slim
problem: jobs.test.steps.1.uses: expected actions/setup-python@6d4fd22b20465ccc0f7354476588e8df7c9ca0e0, found actions/setup-python@5fda3b95a4ea91299a34e894583c3862153e4b97
problem: jobs.in-container.container: expected python:3.12-slim@sha256:df5f432ededef71dda688441d1e57f631b2427541ac6cce5cf65da41745d3f76, found python:3.12-slim
Result: 4 problem(s).
```

1. The line of setup-python has a full SHA. Use `git ls-remote` to discover what is false in it.
2. Repair the file. The digest of the image is in the first line of `stockline/Dockerfile`.
3. A colleague pins `upload-pages-artifact` version 3.0.1 by its SHA and says that everything is fixed. What do you answer?

Compare with the [answer](../answers/README.md#pinning-actions).

## Summary

A SHA fixes one action. For the actions inside it, use the lockfile or read its `action.yml`. For images, use the digest. Check the SHA against the tag in the original repository, because the comment proves nothing.

## Navigation

[Guide](../../../README.md) · [Previous: Pull Requests from Forks](../pull-requests-from-forks/README.md) · [Next: Updating Dependencies](../updating-dependencies/README.md)
