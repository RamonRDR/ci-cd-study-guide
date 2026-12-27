# Your First Workflow

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Write a workflow that runs the Stockline tests and find its result on GitHub

## Prerequisites

[Your Practice Repository](../practice-repository/README.md), with Stockline already sent to GitHub.

## Concepts

In GitHub Actions, a pipeline file is called a workflow. It is a YAML file inside the folder `.github/workflows`; if YAML is new to you, the Git guide has [a short lesson](https://github.com/RamonRDR/git-study-guide/blob/v1.0.0/ci-cd/02-yaml-fundamentals/README.md). Five words are enough to read one:

- **Event:** what starts it, for example a push. It is under `on`.
- **Job:** a group of steps that run on one machine.
- **Runner:** that machine. GitHub gives a new one to each job and discards it at the end.
- **Step:** one command (`run`) or one action (`uses`).
- **Action:** a ready program that someone published to be used as a step.

## Examples

In `stockline-practice`, create the file `.github/workflows/tests.yml`:

```yaml
name: Tests
on:
  push:
    branches: [main]
  pull_request:

# The job only reads the code.
permissions:
  contents: read

jobs:
  test:
    runs-on: ubuntu-latest
    timeout-minutes: 5
    steps:
      - uses: actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1 # v7.0.1
        with:
          persist-credentials: false
      - uses: actions/setup-python@6d4fd22b20465ccc0f7354476588e8df7c9ca0e0 # v7.1.0
        with:
          python-version: "3.12"
      - name: Run the tests
        run: python -m unittest discover -s tests
```

The runner starts empty. The first step brings the code, the second one installs the Python version, and only then the tests can run. The long number after `@` is the exact commit of the action, so nobody can change what runs. `permissions` limits the job to reading, and `persist-credentials: false` leaves no access key in the folder.

```bash
git add .github
git commit -m "ci: run the tests"
git push
```

## Expected results

Open the Actions tab, then the run, the job `test` and the step "Run the tests". A green run contains these lines, among others:

```text
Contents: read
Image: ubuntu-26.04
Ran 9 tests in 1.101s
OK
```

These lines come from the pipeline of this guide, which ran the same three steps on GitHub on December 27, 2026. The example file itself was checked, but not started on GitHub. `ubuntu-latest` is a name that moves, so your image may be another one.

## Common errors

Nothing appears in the Actions tab: check the folder name, `.github/workflows`, and the branch name in `on`. "Invalid workflow file": YAML depends on indentation, with spaces and never tabs. The tests are not found: the step that brings the code is missing or comes later.

## Safety

An action runs on the same machine as your code, with the same access. Use few, from publishers that you know, and always with the full commit. Always set `timeout-minutes`: without it, a stuck job can run for [up to 6 hours](https://docs.github.com/en/actions/reference/limits).

## Guided activity

The file `practice/m00/first-workflow/start/tests.yml`, in the folder of the guide, looks almost the same. It has three problems. Compare it with the example without running anything, and write what each problem would cause. Then ask the checker of the guide, which only reads the file:

```bash
python practice/check.py m00/first-workflow
```

Its first answer is:

```text
Checking practice/m00/first-workflow/start/tests.yml
problem: missing trigger: pull_request
problem: permissions are not declared
problem: job test, step 2: the code is not on the runner yet
Result: 3 problem(s).
```

Repair the file until no problem is left. Compare with the [answer](../answers/README.md#your-first-workflow).

## Summary

An event starts a workflow, each job gets a new machine, and the steps run in order. A good first workflow brings the code, fixes the versions, reads only what it needs and has a time limit.

## Navigation

[Guide](../../../README.md) · [Previous: Your Practice Repository](../practice-repository/README.md) · [Next: Checking Workflows Locally](../checking-workflows-locally/README.md)
