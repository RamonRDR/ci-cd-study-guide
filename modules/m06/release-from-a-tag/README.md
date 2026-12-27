# A Release from a Tag

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Publish a release from a tag with the files that the pipeline tested

## Prerequisites

[Changelog and Release Notes](../changelog-and-notes/README.md), with `tools/check_release.py` and `CHANGELOG.md` on the `main` of your practice repository. The Git guide shows [a release made by hand](https://github.com/RamonRDR/git-study-guide/blob/v1.0.0/github/07-tags-and-releases/README.md).

## Concepts

A release made by hand depends on what is on the laptop of one person: a file that was not committed, an old package in `dist`, a test that was skipped. In this lesson, a person only decides the moment, with a tag. The pipeline does the rest from that commit.

The workflow has two jobs, because they need different permissions:

- **`package`** runs the code of the project: the check of the version, the tests and the build. It can only read.
- **`release`** has `contents: write`, which is needed to create a release. It does not download the code and does not run it. It receives the finished files and publishes those.

The release starts as a draft, which only people with write access see. Someone reads the page, and then publishes it.

## Examples

On a new branch of `stockline-practice`, create `.github/workflows/release.yml`:

```yaml
name: Release
on:
  push:
    tags: ["v*"]

permissions:
  contents: read

jobs:
  package:
    runs-on: ubuntu-latest
    timeout-minutes: 5
    steps:
      - uses: actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1 # v7.0.1
        with:
          persist-credentials: false
      - uses: actions/setup-python@6d4fd22b20465ccc0f7354476588e8df7c9ca0e0 # v7.1.0
        with:
          python-version: "3.12"
      - name: The tag, the code and the changelog must agree
        env:
          TAG: ${{ github.ref_name }}
        run: python tools/check_release.py "$TAG" --notes dist/notes.md
      - name: Run the tests
        run: python -W error -m unittest discover -s tests
      - name: Build the package once
        run: python tools/package.py
      - uses: actions/upload-artifact@cf430e030ddbb5b0abf93d22962f4752f3646cd9 # v7.0.2
        with:
          name: release
          path: dist
          if-no-files-found: error

  release:
    needs: package
    runs-on: ubuntu-latest
    timeout-minutes: 5
    permissions:
      contents: write
    steps:
      - uses: actions/download-artifact@9000827ccba6bdab643e8b6fd33ac0654aef8333 # v8.0.2
        with:
          name: release
          path: dist
      - name: Check the files that arrived
        working-directory: dist
        run: sha256sum --check SHA256SUMS
      - name: Create the draft with every file
        env:
          GH_TOKEN: ${{ github.token }}
          GH_REPO: ${{ github.repository }}
          TAG: ${{ github.ref_name }}
        run: gh release create "$TAG" --verify-tag --draft --title "Stockline $TAG" --notes-file dist/notes.md dist/stockline.pyz dist/SHA256SUMS
```

`gh` is the command of GitHub, and it is already on the runner. It reads the token and the repository from `GH_TOKEN` and `GH_REPO`. With `--verify-tag`, it stops if the tag does not exist; without it, `gh` creates a missing tag by itself, on the last commit of `main`.

Join the file to `main` by pull request. Then make your first release:

```bash
git switch main
git pull
python tools/check_release.py v0.2.0
git tag -a v0.2.0 -m "Stockline 0.2.0"
git push origin v0.2.0
```

When the run is green, open Releases in the page of the repository, read the draft, edit it and choose "Publish release".

## Expected results

The commands were run with act and a tag v0.2.0. Two things were replaced: the upload and the download of the artifact, by a copy to a folder, and `gh`, by a small script of ours that keeps the "release" in a folder. So this proves the order and the files, not the permission or the page of GitHub:

```text
[Release/package]   | v0.2.0: the tag, the code and the changelog agree
[Release/package]   | Ran 9 tests in 1.088s
[Release/package]   | c4caab741ccfe5b319589ee22222fa821d540c83846e9d3880aab6cd028b0390  stockline.pyz
[Release/release]   | stockline.pyz: OK
[Release/release]   Success - Main Create the draft with every file
```

If your code is Stockline 0.2.0 without changes, your `SHA256SUMS` has the same number. Compare it on the page of the release.

## Common errors

Sending all the local tags with `git push --tags`: old ones go too, and with more than three at once GitHub [starts nothing](https://docs.github.com/en/actions/reference/workflows-and-actions/events-that-trigger-workflows#push). Creating the tag on your branch, before the merge: the released commit is not the one of `main`. Expecting that a release published by the workflow starts another workflow: what is done with `GITHUB_TOKEN` starts no run, with few exceptions.

## Safety

A tag can point to a commit that nobody reviewed. That is why the tests run again here, and why the job that can write runs no code of the project. Whoever can push a tag can start a release, so the last lesson of this module protects the tags.

## Guided activity

Another team wrote `practice/m06/release-from-a-tag/start/release.yml`. It also creates a release with the package. In the folder of the guide:

```bash
python practice/check.py m06/release-from-a-tag
```

```text
Checking practice/m06/release-from-a-tag/start/release.yml
problem: permissions: expected {"contents": "read"}, found {"contents": "write"}
problem: jobs.release.permissions: expected {"contents": "write"}, found (nothing)
problem: jobs.release.needs: expected package, found (nothing)
problem: jobs.release.steps.0.uses: expected actions/download-artifact@9000827ccba6bdab643e8b6fd33ac0654aef8333, found actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1
problem: jobs.release.steps.1.run: expected sha256sum --check SHA256SUMS, found (nothing)
problem: jobs.release.steps.2.run: expected gh release create "$TAG" --verify-tag --draft --title "Stockline $TAG" --notes-file dist/notes.md dist/stockline.pyz dist/SHA256SUMS, found python tools/package.py
Result: 6 problem(s).
```

Predict what the users receive in each case, with the start file:

1. The tag points to a commit with a failing test.
2. The tag is v0.3.0, and the code still says 0.2.0.
3. Everything is right. Is the published file the one that the job `package` stored?

Repair the file and compare with the [answer](../answers/README.md#a-release-from-a-tag).

## Summary

A person pushes the tag. One job checks, tests and builds with read access. Another receives those files, with permission to write, and leaves a draft for a person to publish.

## Navigation

[Guide](../../../README.md) · [Previous: Changelog and Release Notes](../changelog-and-notes/README.md) · [Next: Promoting the Same Artifact](../promoting-the-same-artifact/README.md)
