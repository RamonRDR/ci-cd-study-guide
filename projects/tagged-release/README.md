# Tagged Release

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

Publish a release from a tag and stop it when version, notes or files disagree.

**Level:** Mid-level · **Time:** 3-4 hours · **Before:** [Correcting a Release](../../modules/m06/correcting-a-release/README.md)

## Context

The repair shop sells its version of Stockline to three other shops. They download it from the page of releases and write down the checksum. In November one shop called: the file of v0.2.0 had changed, although nobody had announced anything. Someone had run an old workflow again.

The customers also ask for a file that says from which commit and from which run each package came. That small file changes a rule that you know: now two runs of the same tag never produce equal files, so "compare and accept" no longer works.

## Requirements

1. Only a tag starts the release, and only if its commit is in the history of `main`.
2. The tag, the code and the changelog agree, the tests pass, and the finished package itself answers the version of the tag.
3. The release has three files: `stockline.pyz`, `BUILD.txt` with the commit and the run, and `SHA256SUMS`, which covers the other two.
4. The pipeline creates a draft with the notes of the changelog. A person reads it and publishes.
5. Before it ends, it downloads the draft and compares it with what it built.
6. A second run of the same tag throws away a draft that nobody published and makes it again. If the release is public, it stops in red and touches nothing.
7. No run is cut halfway by another one.

## Start

[release.yml](../../practice/m09/tagged-release/start/release.yml) is the file that the shop uses. Before you repair it, write a table with three states of the page: nothing, a draft, a public release. For each one, write what a run does today, and what it should do. One of these answers explains the call of November.

The job `draft` already has its eight steps in the right order. In `candidate`, you add steps. `git merge-base --is-ancestor` ends with zero when the first commit is in the history of the second. It needs the whole history, and checkout brings only one commit unless you give it another `fetch-depth`; its README has the value.

This file takes the place of `.github/workflows/release.yml` in your practice repository, by pull request. Try it with the next version number that is free, never by moving a tag that exists.

## What the checker sees

```bash
python practice/check.py m09/tagged-release
```

It reads the commands of `candidate`, wherever you put them after the checkout, and the exact text of most steps of `draft`. The start gives 12 problems. It does not read the order of your new steps, the quality of the notes or the page of GitHub, and it cannot publish anything. Passing it does not prove that a workflow is secure.

## Rubric

| Criterion | Needs work | Good | Excellent |
|---|---|---|---|
| Agreement | A disagreement is found after the build or never | Tag, history, notes and package are compared before the draft | Each disagreement was provoked once on a machine |
| Second run | Can change a public release | The three states have three different answers | Explains why comparing was a good answer before and is not now |
| Files | One file is outside the list | The list covers both, and is checked on arrival and on the draft | Shows a changed byte being refused |
| Permissions | The job that runs the tests can write | Only `draft` can write | Says what code runs in `draft`, and that none of it is from the project |

## Extensions

1. The run is red with "Already published", and the package really has an error. What do you do?
2. Could `BUILD.txt` exist without breaking the comparison between two runs? What would you lose?

Compare with the [solution](solution/README.md).

---

[Guide](../../README.md) · [Solution](solution/README.md) · [Previous: Versioned Image](../versioned-image/README.md) · [Next: Controlled Deployment](../controlled-deployment/README.md)
