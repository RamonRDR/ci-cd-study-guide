# Contexts

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

Groups of values that GitHub Actions knows about the run and that you read with `${{ }}`.

## github.event_name

Says which event started the run, such as `push` or `pull_request`.

**Syntax**

```text
github.event_name == 'EVENT'
```

**Example**

```yaml
- name: Greet the pull request
  if: github.event_name == 'pull_request'
  run: echo "Thank you for the change"
```

**Caution:** In a reusable workflow, it is the event of the caller, never `workflow_call`.

**Learn:** [Expressions and Conditions](../../modules/m02/expressions-and-conditions/README.md) · [Documentation](https://docs.github.com/en/actions/reference/workflows-and-actions/contexts#github-context)

## github.ref

Has the full name of the branch or tag of the run. The short name is in `github.ref_name`.

**Syntax**

```text
refs/heads/BRANCH
refs/tags/TAG
refs/pull/NUMBER/merge
```

**Example**

```yaml
if: github.ref == 'refs/heads/main'
```

**Caution:** Comparing it with `main` is always false. The short name is text that someone chose, so in a `run` it must arrive by `env`.

**Learn:** [Expressions and Conditions](../../modules/m02/expressions-and-conditions/README.md) · [Documentation](https://docs.github.com/en/actions/reference/workflows-and-actions/contexts#github-context)

## github.event

Has all the data of the event, such as the title of the pull request. Its fields change with each event.

**Syntax**

```text
github.event.OBJECT.FIELD
```

**Example**

```yaml
- name: Check the title
  env:
    TITLE: ${{ github.event.pull_request.title }}
  run: echo "$TITLE" | grep -E "^(feat|fix|docs|refactor|test|ci):."
```

**Caution:** Titles, comments and commit messages are written by other people. Inside `run`, they could become a command, so pass them by `env` and use quotes.

**Learn:** [Script Injection](../../modules/m04/script-injection/README.md) · [Documentation](https://docs.github.com/en/actions/reference/workflows-and-actions/contexts#github-context)

## vars.NAME

Reads a configuration variable created in the settings of the repository. It changes without a commit.

**Syntax**

```text
vars.NAME
```

**Example**

```yaml
- name: Show the warehouse
  env:
    WAREHOUSE: ${{ vars.WAREHOUSE || 'north' }}
  run: echo "$WAREHOUSE"
```

**Caution:** A variable that was not created is an empty text, not an error. The value is not secret: never keep a password in it.

**Learn:** [Variables and Contexts](../../modules/m02/variables-and-contexts/README.md) · [Documentation](https://docs.github.com/en/actions/reference/workflows-and-actions/contexts#vars-context)

## secrets.NAME

Reads a secret of the repository or of the environment of the job. GitHub replaces its value by `***` in the log.

**Syntax**

```text
secrets.NAME
```

**Example**

```yaml
- name: Look for the key
  env:
    WAREHOUSE_KEY: ${{ secrets.WAREHOUSE_KEY }}
  run: test -n "$WAREHOUSE_KEY"
```

**Caution:** A name that does not exist arrives empty, and so does every secret that you created, in a pull request from a fork. Masking misses a value that was cut or changed.

**Learn:** [Secrets](../../modules/m04/secrets/README.md) · [Documentation](https://docs.github.com/en/actions/reference/workflows-and-actions/contexts#secrets-context)

## inputs.NAME

Reads a value given by the person who started the workflow by hand, or by the workflow that called it.

**Syntax**

```text
inputs.NAME
```

**Example**

```yaml
- name: Show the detail
  env:
    DETAIL: ${{ inputs.detail || 'short' }}
  run: echo "$DETAIL"
```

**Caution:** In a scheduled run nobody fills the inputs, and `default` is not used. Give the value for that case with `||`.

**Learn:** [Manual and Scheduled Runs](../../modules/m01/manual-and-scheduled-runs/README.md) · [Documentation](https://docs.github.com/en/actions/reference/workflows-and-actions/contexts#inputs-context)

## matrix.NAME

Reads the value that this job received from the matrix.

**Syntax**

```text
matrix.NAME
```

**Example**

```yaml
- uses: actions/setup-python@6d4fd22b20465ccc0f7354476588e8df7c9ca0e0 # v7.1.0
  with:
    python-version: ${{ matrix.python }}
```

**Caution:** A combination that comes from `include` has only the names written there. The others are empty.

**Learn:** [Matrix Builds](../../modules/m02/matrix-builds/README.md) · [Documentation](https://docs.github.com/en/actions/reference/workflows-and-actions/contexts#matrix-context)

## steps.ID.outputs.NAME

Reads an output of an earlier step of the same job. The result of that step is in `steps.ID.outcome`.

**Syntax**

```text
steps.ID.outputs.NAME
```

**Example**

```yaml
- name: Show the version
  env:
    VERSION: ${{ steps.source.outputs.version }}
  run: echo "$VERSION"
```

**Caution:** A job sees only its own steps. For the value of another job, use `outputs`, `needs` and `needs.JOB.outputs.NAME`.

**Learn:** [Step and Job Outputs](../../modules/m02/step-and-job-outputs/README.md) · [Documentation](https://docs.github.com/en/actions/reference/workflows-and-actions/contexts#steps-context)

## needs.JOB.result

Gives the result of a job in `needs`: `success`, `failure`, `cancelled` or `skipped`.

**Syntax**

```text
needs.JOB.result
```

**Example**

```yaml
if: ${{ !cancelled() && needs.package.result != 'success' }}
```

**Caution:** Without a function such as `failure()` or `!cancelled()`, the job is skipped before the comparison matters. Only the jobs listed in `needs` appear here.

**Learn:** [Job Dependencies](../../modules/m02/job-dependencies/README.md) · [Documentation](https://docs.github.com/en/actions/reference/workflows-and-actions/contexts#needs-context)

---

[Guide](../../README.md) · [Reference](../README.md) · [Previous: Step Keys](../step-keys/README.md) · [Next: Expressions and Functions](../expressions-and-functions/README.md)
