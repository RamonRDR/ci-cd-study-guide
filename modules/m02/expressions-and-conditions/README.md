# Expressions and Conditions

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Write conditions that run a step only when it should and predict their result

## Prerequisites

[Variables and Contexts](../variables-and-contexts/README.md).

## Concepts

Some steps should not run every time: a message for pull requests, an announcement only for `main`. The key `if` receives an expression, and the step or the job runs only when the result is true. A step that does not run is marked as skipped, and that is not a failure.

An expression compares with `==` and `!=`, and joins with `&&` (and), `||` (or) and `!` (not). Texts use single quotes. In `if`, the marks `${{ }}` are optional, except when the expression starts with `!`, which has another meaning in YAML.

Three rules explain most surprises:

- A text is false only when it is empty. Values of `env`, `vars` and outputs are always text, so `'false'` is true.
- A text compared with a boolean is changed to a number first. `'false'` is not a number, so it is different from `false` and also from `true`.
- Two texts are compared without looking at upper and lower case.

So compare texts with texts: `vars.SHOW_VERSION == 'true'`. The [reference of expressions](https://docs.github.com/en/actions/reference/workflows-and-actions/expressions), read in December 2026, also lists functions such as `contains` and `startsWith`.

## Examples

The value is `"false"`, and six steps ask about it in different ways:

```yaml
name: Conditions
on: [push, pull_request]

permissions:
  contents: read

env:
  PUBLISH: "false"

jobs:
  show:
    runs-on: ubuntu-latest
    timeout-minutes: 5
    steps:
      - name: A
        if: env.PUBLISH
        run: echo "A runs"
      - name: B
        if: env.PUBLISH == 'true'
        run: echo "B runs"
      - name: C
        if: env.PUBLISH == false
        run: echo "C runs"
      - name: D
        if: env.PUBLISH == 'FALSE'
        run: echo "D runs"
      - name: E
        if: vars.NOT_CREATED == ''
        run: echo "E runs"
      - name: F
        if: github.event_name == 'push' && github.ref == 'refs/heads/main'
        run: echo "F runs"
```

## Expected results

With act and a push to `main`, four steps ran:

```text
A runs
D runs
E runs
F runs
```

Step A is the trap: the value says "false", and the step runs. Only B asks the right question. Step C looks correct, and it runs neither with "false" nor with "true".

## Common errors

Leaving text outside the marks, as in `if: ${{ env.PUBLISH }} == 'true'`: the result is one long text, which is never empty, so the step always runs. Comparing `github.ref` with `main`: the value is `refs/heads/main`, and the short name is in `github.ref_name`. Using double quotes inside an expression: it is an error.

## Safety

A wrong condition does not turn the run red. It publishes when it should not, or skips a check that everyone believes in. When a condition protects something important, test both sides: one case that must run and one that must not.

## Guided activity

In `practice/m02/expressions-and-conditions/start/checks.yml`, three steps have a condition with an error. The team wants this: show the version only when the variable `SHOW_VERSION` of the repository is `true`; greet only pull requests; announce only a push to `main`. Before you use the checker, write for each step: with a push to `main` and the variable `SHOW_VERSION` with the text `false`, does it run?

```bash
python practice/check.py m02/expressions-and-conditions
```

```text
Checking practice/m02/expressions-and-conditions/start/checks.yml
problem: jobs.test.steps.3.if: expected vars.SHOW_VERSION == 'true', found vars.SHOW_VERSION
problem: jobs.test.steps.4.if: expected github.event_name == 'pull_request', found ${{ github.event_name }} == 'pull_request'
problem: jobs.test.steps.5.if: expected github.event_name == 'push' && github.ref == 'refs/heads/main', found github.event_name == 'push' && github.ref == 'main'
Result: 3 problem(s).
```

The checker counts positions from 0, so `steps.3` is the fourth step. In this exercise it accepts only the exact text that it asks for. Repair the file and compare with the [answer](../answers/README.md#expressions-and-conditions).

## Summary

`if` decides whether a step or a job runs. Values from outside are text, any text that is not empty is true, and the whole comparison must be inside the same expression. Test the case that must not run too.

## Navigation

[Guide](../../../README.md) · [Previous: Variables and Contexts](../variables-and-contexts/README.md) · [Next: Step and Job Outputs](../step-and-job-outputs/README.md)
