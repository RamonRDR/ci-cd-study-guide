# Step and Job Outputs

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Pass a small value from one step to another and from one job to another

## Prerequisites

[Expressions and Conditions](../expressions-and-conditions/README.md).

## Concepts

Each step starts a new shell, and each job starts on a new machine. A value calculated in one of them is lost at the end, unless you hand it over. An output is a small text with a name that a step or a job delivers to those who come later.

A value goes from one job to another in four moves. If one is missing, the reader receives an empty text:

1. The step has an `id` and writes a line `name=value` at the end of the file whose path is in `GITHUB_OUTPUT`.
2. The job publishes it in its key `outputs`, reading `steps.ID.outputs.NAME`.
3. The other job declares `needs`, so it waits and can see the first one.
4. It reads `needs.JOB.outputs.NAME`.

Between two steps of the same job, move 1 and `steps.ID.outputs.NAME` are enough. In December 2026, the outputs of a job can have [up to 1 MB](https://docs.github.com/en/actions/reference/workflows-and-actions/workflow-syntax#jobsjob_idoutputs). In practice, use them for a name, a number or a yes and no. Files travel as artifacts, which you will meet at the end of this module.

## Examples

The first job makes a name from the commit, and the second one uses it:

```yaml
name: Label
on:
  push:
    branches: [main]

permissions:
  contents: read

jobs:
  label:
    runs-on: ubuntu-latest
    timeout-minutes: 5
    outputs:
      name: ${{ steps.make.outputs.name }}
    steps:
      - name: Make the name
        id: make
        run: echo "name=stockline-${GITHUB_SHA::7}" >> "$GITHUB_OUTPUT"
      - name: Read it in the same job
        env:
          NAME: ${{ steps.make.outputs.name }}
        run: echo "same job, $NAME"

  use:
    needs: label
    runs-on: ubuntu-latest
    timeout-minutes: 5
    steps:
      - name: Read it in another job
        env:
          NAME: ${{ needs.label.outputs.name }}
        run: echo "other job, $NAME"
```

`${GITHUB_SHA::7}` is Bash for the first seven characters of the commit. In a PowerShell step, the line that writes an output looks like this:

```powershell
"name=stockline-$($env:GITHUB_SHA.Substring(0, 7))" >> $env:GITHUB_OUTPUT
```

## Expected results

With act, the two jobs show the same name. The characters at the end depend on your commit:

```text
same job, stockline-92c5a33
other job, stockline-92c5a33
```

The PowerShell line was run separately, with PowerShell 7 on Linux, and wrote the same text.

## Common errors

Printing the value and expecting it to travel: `echo` without `>> "$GITHUB_OUTPUT"` only writes in the log. Writing with one `>`: it erases what the step had already written. Reading `steps` of another job: a job sees only its own steps. Copying `::set-output` from an old tutorial: GitHub marked that command as deprecated in 2022.

## Safety

Never use an output to carry a password. GitHub drops a job output that seems to contain a secret, with the warning "Skip output", but it can recognize only the secrets that it knows. The other job should receive the secret by itself.

## Guided activity

`practice/m02/step-and-job-outputs/start/count.yml` should count the tests of Stockline in one job and show the number in another. Three of the four moves are broken. Read the file and predict the text that the job `report` prints, and the color of the run. Then:

```bash
python practice/check.py m02/step-and-job-outputs
```

```text
Checking practice/m02/step-and-job-outputs/start/count.yml
problem: missing command: echo "total=$total" >> "$GITHUB_OUTPUT"
problem: jobs.count.steps.1.id: expected tests, found (nothing)
problem: jobs.report.needs: expected count, found (nothing)
problem: jobs.report.steps.0.env.TOTAL: expected ${{ needs.count.outputs.total }}, found ${{ steps.tests.outputs.total }}
Result: 4 problem(s).
```

Say which move each problem belongs to, repair the file and compare with the [answer](../answers/README.md#step-and-job-outputs).

## Summary

A step writes to `GITHUB_OUTPUT` and has an `id`, the job publishes the value, the other job declares `needs` and reads it. Keep outputs small and never secret. An empty value usually means that one of the four moves is missing.

## Navigation

[Guide](../../../README.md) · [Previous: Expressions and Conditions](../expressions-and-conditions/README.md) · [Next: Job Dependencies](../job-dependencies/README.md)
