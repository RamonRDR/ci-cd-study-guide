# Expressions and Functions

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

How to compare values, and the functions that decide if a step or job runs.

## ${{ }}

Marks an expression. GitHub Actions replaces it by its value before the shell starts.

**Syntax**

```text
${{ EXPRESSION }}
```

**Example**

```yaml
- name: Show the branch
  env:
    BRANCH: ${{ github.ref_name }}
  run: echo "$BRANCH"
```

**Caution:** In `if` the marks are optional, except when the expression starts with `!`. Inside `run`, they write the script itself, so use `env` for text from outside.

**Learn:** [Variables and Contexts](../../modules/m02/variables-and-contexts/README.md) · [Documentation](https://docs.github.com/en/actions/reference/workflows-and-actions/expressions)

## ==

Compares two values. The opposite is `!=`. Texts go in single quotes, and capital letters make no difference.

**Syntax**

```text
VALUE == 'TEXT'
VALUE != 'TEXT'
```

**Example**

```yaml
if: vars.SHOW_VERSION == 'true'
```

**Caution:** Values of `env`, `vars` and outputs are text, so compare them with `'true'`, never with `true`. Alone, the text `'false'` counts as true.

**Learn:** [Expressions and Conditions](../../modules/m02/expressions-and-conditions/README.md) · [Documentation](https://docs.github.com/en/actions/reference/workflows-and-actions/expressions#operators)

## A && B || C

Works as "if A, then B, else C", to choose between two values in one line.

**Syntax**

```text
${{ CONDITION && VALUE || OTHER_VALUE }}
```

**Example**

```yaml
concurrency:
  group: ${{ github.workflow }}-${{ github.event_name == 'pull_request' && github.ref || github.run_id }}
```

**Caution:** If B is empty, `false` or 0, the result is C even when A is true.

**Learn:** [Concurrency](../../modules/m02/concurrency/README.md) · [Documentation](https://docs.github.com/en/actions/reference/workflows-and-actions/expressions#operators)

## startsWith()

Is true when a text starts with another one, for example to recognize a version tag.

**Syntax**

```text
startsWith(TEXT, START)
```

**Example**

```yaml
if: startsWith(github.ref, 'refs/tags/v')
```

**Caution:** `github.ref` has the full name, so `startsWith(github.ref, 'v')` is always false.

**Learn:** [Publishing to a Registry](../../modules/m05/publishing-to-a-registry/README.md) · [Documentation](https://docs.github.com/en/actions/reference/workflows-and-actions/expressions#startswith)

## contains()

Is true when a list has a value, or when a text has another one inside it.

**Syntax**

```text
contains(LIST_OR_TEXT, VALUE)
```

**Example**

```yaml
if: ${{ !cancelled() && contains(needs.*.result, 'failure') }}
```

**Caution:** In a text, it accepts any part: `contains(github.ref, 'main')` is also true for the branch `maintenance`. To ask for one branch, use `==`.

**Learn:** [Expressions and Conditions](../../modules/m02/expressions-and-conditions/README.md) · [Documentation](https://docs.github.com/en/actions/reference/workflows-and-actions/expressions#contains)

## join()

Puts the values of a list in one text, for example the results of all the jobs in `needs`.

**Syntax**

```text
join(LIST, 'SEPARATOR')
```

**Example**

```yaml
- name: Every job must have passed
  env:
    RESULTS: ${{ join(needs.*.result, ' ') }}
  run: test "$RESULTS" = "success success success"
```

**Caution:** Without a separator, it uses a comma. When you add a job to `needs`, the expected text also needs one more `success`.

**Learn:** [Required Checks](../../modules/m03/required-checks/README.md) · [Documentation](https://docs.github.com/en/actions/reference/workflows-and-actions/expressions#join)

## failure()

Is true when an earlier step failed or, in a job, when a job before it in the chain failed.

**Syntax**

```yaml
if: failure()
```

**Example**

```yaml
- name: Show the log of the container
  if: failure()
  run: docker logs stockline
```

**Caution:** A skipped job is not a failed job, and a failure allowed by `continue-on-error` does not count.

**Learn:** [Status Functions and Cleanup](../../modules/m02/status-functions-and-cleanup/README.md) · [Documentation](https://docs.github.com/en/actions/reference/workflows-and-actions/expressions#failure)

## always()

Runs the step or job in every case, also after a failure or a cancellation. Keep it for a short cleanup.

**Syntax**

```yaml
if: always()
```

**Example**

```yaml
- name: Remove the container
  if: always()
  run: docker rm --force --volumes stockline
```

**Caution:** Never use it in a job that publishes or deploys: it ignores the result of the tests.

**Learn:** [Status Functions and Cleanup](../../modules/m02/status-functions-and-cleanup/README.md) · [Documentation](https://docs.github.com/en/actions/reference/workflows-and-actions/expressions#always)

## !cancelled()

Runs the step or job after success or failure, but not after a cancellation. It is the right choice to keep evidence.

**Syntax**

```yaml
if: ${{ !cancelled() }}
```

**Example**

```yaml
- name: Write the report
  if: ${{ !cancelled() }}
  run: coverage report --format=markdown >> "$GITHUB_STEP_SUMMARY"
```

**Caution:** Here the marks `${{ }}` are not optional: in YAML, a value that starts with `!` has another meaning.

**Learn:** [Status Functions and Cleanup](../../modules/m02/status-functions-and-cleanup/README.md) · [Documentation](https://docs.github.com/en/actions/reference/workflows-and-actions/expressions#status-check-functions)

---

[Guide](../../README.md) · [Reference](../README.md) · [Previous: Contexts](../contexts/README.md) · [Next: Environment Files and Commands](../environment-files-and-commands/README.md)
