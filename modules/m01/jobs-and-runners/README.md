# Jobs and Runners

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Explain what a job shares with another job and choose the runner of each one

## Prerequisites

[Events and Filters](../events-and-filters/README.md).

## Concepts

Each job receives its own machine, new and clean, and the machine is discarded at the end. This is good for trust: nothing left by an old run can change the result. It also has a price, because two jobs share nothing by default.

| You create in a step | Next step of the same job | Another job |
|---|---|---|
| A file | Sees it | Does not see it |
| An installed program | Sees it | Does not see it |
| A shell variable | Does not see it | Does not see it |

`runs-on` chooses the machine by a label. Some labels are fixed, such as `ubuntu-24.04` or `windows-2025`. Others move: `ubuntu-latest` is a name for the newest stable image, and one day it points to another system. It moved from Ubuntu 24.04 to 26.04 [between October 19 and November 19, 2026](https://github.com/actions/runner-images/issues/14748).

Neither choice is free. A fixed label avoids a surprise, but the image is retired one day and you must change it. A moving label needs no care until the day it breaks something. This guide uses `ubuntu-latest` and fixes the tools that matter, such as Python.

## Examples

These two jobs ask the same question to two images. This fragment goes under `jobs:`:

```yaml
  fixed:
    runs-on: ubuntu-24.04
    timeout-minutes: 5
    steps:
      - run: python3 --version
  moving:
    runs-on: ubuntu-latest
    timeout-minutes: 5
    steps:
      - run: python3 --version
```

## Expected results

Neither job installs Python, so the answer is whatever the image has. The lists of installed software, [for 24.04](https://github.com/actions/runner-images/blob/main/images/ubuntu/Ubuntu2404-Readme.md) and [for 26.04](https://github.com/actions/runner-images/blob/main/images/ubuntu/Ubuntu2604-Readme.md), said this in December 2026. The jobs were not started:

| Tool | `ubuntu-24.04` | `ubuntu-latest` (26.04) |
|---|---|---|
| Python of the system | 3.12.3 | 3.14.4 |
| Docker | 28.0.4 | 29.4.2 |

A workflow without `setup-python` changed from Python 3.12 to 3.14 in those weeks, with no commit from anybody. With `python-version: "3.12"`, both jobs would use 3.12.

## Common errors

Installing in one job and using in another: the second machine never had it. Choosing Windows "to be safe": use it when your users run on Windows, not for every job. Writing a label with a small error: the job has no machine that matches. actionlint finds this, but version 1.7.12 also complains about `ubuntu-26.04`, which is newer than it.

## Safety

A step can use `sudo` without a password on Ubuntu, and is an administrator on Windows. So a command from a stranger controls the whole machine and everything that the job received. The clean machine protects the next job, not this one.

## Guided activity

Part one. Predict what each step prints, and which one becomes red:

```yaml
name: Two machines
on: push

permissions:
  contents: read

jobs:
  write:
    runs-on: ubuntu-latest
    timeout-minutes: 5
    steps:
      - name: Write a file and a variable
        run: |
          NOTE="from the first step"
          echo "10 units" > report.txt
      - name: Look again in the same job
        run: |
          cat report.txt
          echo "NOTE is: $NOTE"
  read:
    needs: write
    runs-on: ubuntu-latest
    timeout-minutes: 5
    steps:
      - name: Look from another job
        run: cat report.txt
```

Save it as `.github/workflows/two-machines.yml` in your practice repository, push it and compare. Then change it so that everything is green, without a new action. Delete it at the end.

Part two. Choose a label for each case and give one reason:

1. The Stockline tests, with Python fixed by `setup-python`.
2. A job that uses a system library that exists only in Ubuntu 24.04.
3. A check that a script for Windows users works.

Compare with the [answer](../answers/README.md#jobs-and-runners).

## Summary

Steps share a machine; jobs do not. A label chooses the image, and `latest` moves. Fix the version of what your program needs, and change a fixed image before it is retired.

## Navigation

[Guide](../../../README.md) · [Previous: Events and Filters](../events-and-filters/README.md) · [Next: Steps and Shells](../steps-and-shells/README.md)
