# Variables and Contexts

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Choose the right scope for a value and tell a shell variable from a workflow context

## Prerequisites

[Reviewing a Workflow](../../m01/reviewing-a-workflow/README.md). It also helps to know what an environment variable is; the Terminal guide has [a lesson about it](https://github.com/RamonRDR/terminal-cli-study-guide/blob/v1.1.0/modules/m03/environment/README.md).

## Concepts

A value that is repeated in five steps will be wrong in one of them some day. `env` gives it a name, at three levels: the whole workflow, one job or one step. If the same name exists at more than one level, the closest one to the step wins.

There are two ways to read a value, and they happen at different moments:

| You write | Who replaces it | Where it works |
|---|---|---|
| `$NAME` in Bash, `$env:NAME` in PowerShell | The shell, while the command runs | Only inside `run` |
| `${{ env.NAME }}` | GitHub Actions, before the shell starts | In many keys, such as `if`, `with` and `env` of a step |

`env` in the last line is a context: a group of values that GitHub Actions knows. Others are `github` (event, branch, commit), `runner` (the machine) and `vars`. The values of `vars` are created on the page of the repository, in Settings, Secrets and variables, Actions, tab Variables. They change without a commit. One that was not created is an empty text, not an error.

Not every key can read every context. For example, `if` of a job is decided before any machine exists, so it cannot read `env`; it can read `github`, `needs`, `vars` and `inputs`. The [official table](https://docs.github.com/en/actions/reference/workflows-and-actions/contexts#context-availability), read in December 2026, lists each key.

## Examples

This workflow only prints values. Read it and look for the level of each one:

```yaml
name: Variables
on: push

permissions:
  contents: read

env:
  STOCKLINE_DB: shared.db

jobs:
  show:
    runs-on: ubuntu-latest
    timeout-minutes: 5
    env:
      STOCKLINE_PORT: "8091"
    steps:
      - name: First
        env:
          STOCKLINE_DB: step.db
          BRANCH: ${{ github.ref_name }}
        run: |
          echo "1: db=$STOCKLINE_DB port=$STOCKLINE_PORT branch=$BRANCH"
      - name: Second
        run: |
          echo "2: db=$STOCKLINE_DB port=$STOCKLINE_PORT branch=$BRANCH"
      - name: Third
        env:
          WAREHOUSE: ${{ vars.WAREHOUSE || 'north' }}
        run: |
          echo "STOCKLINE_PORT=8092" >> "$GITHUB_ENV"
          echo "3: port=$STOCKLINE_PORT warehouse=$WAREHOUSE"
      - name: Fourth
        run: |
          echo "4: port=$STOCKLINE_PORT"
```

## Expected results

This is the output with act, a program that imitates GitHub Actions in containers on your own machine. The variable `WAREHOUSE` did not exist:

```text
1: db=step.db port=8091 branch=main
2: db=shared.db port=8091 branch=
3: port=8091 warehouse=north
4: port=8092
```

In line 2, the value of the step disappeared with it, and `BRANCH` became an empty text without any warning. In line 3, `||` gave a default to the missing variable. Writing to the file `GITHUB_ENV` changes the value only for the next steps, so line 3 still shows 8091.

## Common errors

Writing `$STOCKLINE_PORT` in a PowerShell step: the result is empty, because PowerShell needs `$env:STOCKLINE_PORT`. Writing `$NAME` in `if` or in `with`: no shell reads those keys, so use a context. Defining a value in one step and reading it in another: move it to the job. Putting everything at the top of the file: then nobody knows which job uses what.

## Safety

`env` and `vars` are not secret: anyone who can read the file or the log can see them. Passwords have another place, taught in a later module. Also notice that the example passes the branch name by `env`, and never writes `${{ }}` inside `run`: text that other people choose could become a command.

## Guided activity

Part one. Write the three lines that this workflow prints after a push to `main`. One name has a spelling error; what happens to it?

```yaml
name: Predict
on: push

permissions:
  contents: read

env:
  STOCKLINE_DB: main.db

jobs:
  show:
    runs-on: ubuntu-latest
    timeout-minutes: 5
    env:
      STOCKLINE_PORT: "8090"
    steps:
      - name: One
        env:
          STOCKLINE_PORT: "9000"
        run: |
          STOCKLINE_DB=test.db
          echo "1: $STOCKLINE_DB $STOCKLINE_PORT"
      - name: Two
        run: |
          echo "STOCKLINE_DB=late.db" >> "$GITHUB_ENV"
          echo "2: $STOCKLINE_DB $STOCKLINE_PORT"
      - name: Three
        env:
          BRANCH: ${{ github.ref_name }}
        run: |
          echo "3: $STOCKLINE_DB $STOCKLINE_PORT $BRNCH"
```

Part two. Say where each value should live, and why:

1. The name of a temporary database that a single step uses.
2. The name of the warehouse shown in a report. The team changes it every month and does not want a commit for that.
3. A switch, on or off, that the `if` of a job must read.

Compare with the [answer](../answers/README.md#variables-and-contexts).

## Summary

Put each value at the smallest level that serves all its readers. Inside `run`, the shell reads variables; in the other keys, GitHub Actions reads contexts. A wrong name gives an empty text, not an error.

## Navigation

[Guide](../../../README.md) · [Next: Expressions and Conditions](../expressions-and-conditions/README.md)
