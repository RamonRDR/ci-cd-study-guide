# What to Keep from a Run

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Separate artifact, cache and output, and choose how long to keep each file

## Prerequisites

[Short-Lived Credentials](../../m04/short-lived-credentials/README.md), and the practice repository with the whole Stockline 0.2.0.

## Concepts

The machine of a job disappears at the end, with every file on it. There are three ways to save something, and each one answers a different need. To choose, ask what you lose if it disappears:

| | Output | Cache | Artifact |
|---|---|---|---|
| Carries | A short text | Files that can be downloaded or made again | Files that this run produced |
| Who uses it | The next steps and jobs | Later runs | The next jobs, and people |
| If it disappears | You run the job again | The next run is slower | The file is lost |

Three inputs of `actions/upload-artifact` decide what really happens:

- **`path`:** what to send. Point to the folder of the result, not to the whole project.
- **`if-no-files-found`:** the default is `warn`, so a run that kept nothing is still green. Use `error` when the file is the purpose of the job.
- **`retention-days`:** when GitHub deletes it. Without this input, the setting of the repository decides, normally 90 days.

In a public repository, [90 days is also the maximum](https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/enabling-features-for-your-repository/managing-github-actions-settings-for-a-repository). Since [October 2026](https://github.blog/changelog/2026-08-27-actions-retention-will-cover-checks-workflow-runs-and-statuses/), the runs and their checks are deleted by the same setting. So an artifact is not an archive. What users will need next year goes to a release or a registry, which come later.

## Examples

Stockline has a command that packs the whole program into one file, `dist/stockline.pyz`, which Python runs directly. In `stockline-practice`, try it on your machine:

```bash
python tools/package.py
python dist/stockline.pyz --version
```

Then create `.github/workflows/package.yml` on a new branch, push it and open a pull request:

```yaml
name: Package
on:
  push:
    branches: [main]
  pull_request:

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
      - name: Build the package
        run: python tools/package.py
      - name: Keep the package
        uses: actions/upload-artifact@cf430e030ddbb5b0abf93d22962f4752f3646cd9 # v7.0.2
        with:
          name: stockline
          path: dist
          if-no-files-found: error
          retention-days: 7
```

## Expected results

The two commands show this on a Linux machine. The long number is a checksum, and the third lesson of this module explains why yours should be the same:

```text
c4caab741ccfe5b319589ee22222fa821d540c83846e9d3880aab6cd028b0390  stockline.pyz
stockline 0.2.0
```

The job was run with act and printed the same checksum. act 0.2.99 does not complete the upload of this version, so that step was replaced by a copy to a folder, and its behavior comes from the documentation of the action. On GitHub, the artifact `stockline` appears at the bottom of the page of the run.

## Common errors

Using a cache to deliver a file: GitHub may remove it at any time, and then the next job has nothing. Expecting a program to stay executable: the artifact travels as a zip, which [loses the file permissions](https://github.com/actions/upload-artifact/blob/v7.0.2/README.md#permission-loss). Sending two artifacts with the same name in one run: the second one fails.

## Safety

In a public repository, [anyone signed in to GitHub](https://docs.github.com/en/actions/how-tos/manage-workflow-runs/download-workflow-artifacts) can download an artifact. The action leaves hidden files out by default, and that protects you from sending `.env` or the folder `.git`, which holds the whole history. Name the folder that you want, and never turn on `include-hidden-files` for the root of the project.

## Guided activity

Part one. For each item, choose output, cache, artifact or none of them, and say what is lost if it disappears:

1. The number of tests that ran, which another job shows.
2. The packages that pip downloaded.
3. The log of the API in a run that failed.
4. The version that customers will still download in two years.
5. The password of a database, which the next job needs.

Part two. Someone wanted to "keep everything, just in case". In the folder of the guide:

```bash
python practice/check.py m05/what-to-keep
```

```text
Checking practice/m05/what-to-keep/start/package.yml
problem: jobs.package.steps.3.with.path: expected dist, found .
problem: jobs.package.steps.3.with.include-hidden-files: expected (nothing), found true
problem: jobs.package.steps.3.with.if-no-files-found: expected error, found (nothing)
problem: jobs.package.steps.3.with.retention-days: expected 7, found 90
Result: 4 problem(s).
```

Say which problem leaks something, which one only wastes space, and which one can hide that no package exists. Repair the file and compare with the [answer](../answers/README.md#what-to-keep-from-a-run).

## Summary

An output carries a text, a cache saves time, and an artifact keeps what the run produced. Send one folder, fail when it is empty, keep it for a few days, and assume that strangers can read it.

## Navigation

[Guide](../../../README.md) · [Next: Sharing Artifacts Between Jobs](../sharing-artifacts/README.md)
