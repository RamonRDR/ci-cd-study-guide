# Anatomy of a Workflow

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Name the parts of a workflow file and predict the order in which they run

## Prerequisites

[From a Failing Check to a Fix](../../m00/a-failing-check/README.md), with the workflow `tests.yml` in your practice repository.

## Concepts

A workflow file has three levels, and the indentation says which level a key belongs to. When you know the level, you know what the key can change.

| Level | Common keys | Question that it answers |
|---|---|---|
| Workflow | `name`, `on`, `permissions`, `jobs` | When does it run, and what may it touch? |
| Job | `runs-on`, `timeout-minutes`, `needs`, `steps` | On which machine, for how long, after which job? |
| Step | `name`, `uses` or `run`, `with` | What is done now? |

The order has two rules:

- **Steps** of one job run from top to bottom, one at a time. If one fails, the next ones normally do not run.
- **Jobs** run [in parallel by default](https://docs.github.com/en/actions/get-started/understand-github-actions). Their position in the file means nothing. A job waits for another one only if it says so with `needs`, which the next module studies.

The name that you give to a job, such as `test`, is its identifier. If the job has no `name`, this identifier is what you see in the pull request.

## Examples

This workflow has two jobs. Before you read on, decide which one ends first:

```yaml
name: Anatomy
on:
  push:
    branches: [main]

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
  version:
    runs-on: ubuntu-latest
    timeout-minutes: 5
    steps:
      - uses: actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1 # v7.0.1
        with:
          persist-credentials: false
      - uses: actions/setup-python@6d4fd22b20465ccc0f7354476588e8df7c9ca0e0 # v7.1.0
        with:
          python-version: "3.12"
      - name: Show the version
        run: python -m app.server --version
```

## Expected results

These lines come from one run with [act](https://github.com/nektos/act), a program that imitates GitHub Actions in containers. They are shortened, and nothing ran on GitHub:

```text
[Anatomy/version]   | stockline 0.2.0
[Anatomy/version]   Job succeeded
[Anatomy/test   ]   | Ran 9 tests in 1.124s
[Anatomy/test   ]   Job succeeded
```

`version` is second in the file and ended first, because its command is faster. Another run may give another order. Each job repeats the checkout, because each one has its own machine.

## Common errors

Putting a "deploy" job at the end of the file and thinking that it waits: without `needs`, it starts together with the tests. Writing `timeout-minutes` at the level of the workflow: the key exists only in a job or a step, and GitHub refuses the file. Joining `uses` and `run` in one step: each step does one of them.

## Safety

Look for `permissions` at two levels. At the level of the workflow it is valid for every job, and a job can have its own. A review that reads only the top of the file can miss a job that asks for more.

## Guided activity

Read this workflow. Each letter is one line in a log:

```yaml
name: Order
on: push

permissions:
  contents: read

jobs:
  one:
    runs-on: ubuntu-latest
    timeout-minutes: 5
    steps:
      - run: echo "A"
      - run: echo "B"
  two:
    runs-on: ubuntu-latest
    timeout-minutes: 5
    steps:
      - run: echo "C"
  three:
    needs: one
    runs-on: ubuntu-latest
    timeout-minutes: 5
    steps:
      - run: echo "D"
```

For each sentence, answer always, sometimes or never:

1. A appears before B.
2. C appears before A.
3. D appears before B.
4. D appears before C.
5. If the step of A fails, C still appears.
6. If the step of A fails, D still appears.

Then save it as `.github/workflows/order.yml` in your practice repository, push it and look at the start time of each job. Compare with the [answer](../answers/README.md#anatomy-of-a-workflow).

## Summary

Workflow, job and step are three levels, each with its own keys. Steps follow the order of the file. Jobs start together, except when one of them declares that it needs another.

## Navigation

[Guide](../../../README.md) · [Next: Events and Filters](../events-and-filters/README.md)
