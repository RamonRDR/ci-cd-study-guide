# Step Keys

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

Keys of one step: what it runs, where, with which values and when.

## steps

Lists the steps of a job. They run from top to bottom on the same machine.

**Syntax**

```yaml
steps:
  - uses: ACTION@SHA
  - run: COMMAND
```

**Example**

```yaml
steps:
  - uses: actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1 # v7.0.1
    with:
      persist-credentials: false
  - run: python3 -m app.server --version
```

**Caution:** The machine starts without your code: a command that comes before the checkout finds no files. After a failure, the next steps normally do not run.

**Learn:** [Anatomy of a Workflow](../../modules/m01/anatomy-of-a-workflow/README.md) · [Documentation](https://docs.github.com/en/actions/reference/workflows-and-actions/workflow-syntax#jobsjob_idsteps)

## uses

Runs an action, a ready program that someone published, as a step.

**Syntax**

```yaml
- uses: OWNER/REPOSITORY@SHA
```

**Example**

```yaml
- uses: actions/setup-python@6d4fd22b20465ccc0f7354476588e8df7c9ca0e0 # v7.1.0
  with:
    python-version: "3.12"
```

**Caution:** A tag such as `v7` can move to other code. Use the full commit SHA, taken from the repository of the action, and keep the version in a comment.

**Learn:** [Using Actions](../../modules/m01/using-actions/README.md) · [Documentation](https://docs.github.com/en/actions/reference/workflows-and-actions/workflow-syntax#jobsjob_idstepsuses)

## run

Runs one or more commands in a new shell. The step is red when that shell ends with a code other than zero.

**Syntax**

```yaml
- run: COMMAND
```

**Example**

```yaml
- name: Run the tests
  run: python -W error -m unittest discover -s tests
```

**Caution:** A shell variable or a `cd` of one step does not reach the next one. Never write text from outside with `${{ }}` inside `run`; pass it by `env`.

**Learn:** [Steps and Shells](../../modules/m01/steps-and-shells/README.md) · [Documentation](https://docs.github.com/en/actions/reference/workflows-and-actions/workflow-syntax#jobsjob_idstepsrun)

## with

Gives values to the inputs of an action. The valid names are in its `action.yml`.

**Syntax**

```yaml
- uses: OWNER/REPOSITORY@SHA
  with:
    INPUT: VALUE
```

**Example**

```yaml
- uses: actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1 # v7.0.1
  with:
    persist-credentials: false
```

**Caution:** A misspelled input gives only a warning, and the action uses its default. Look for the warning when a value seems to be ignored.

**Learn:** [Using Actions](../../modules/m01/using-actions/README.md) · [Documentation](https://docs.github.com/en/actions/reference/workflows-and-actions/workflow-syntax#jobsjob_idstepswith)

## id

Gives a step an identifier, so that later steps can read its outputs and its result.

**Syntax**

```yaml
- id: ID
  run: COMMAND
```

**Example**

```yaml
- name: Read the version
  id: source
  run: echo "version=$(python3 -c 'import app; print(app.__version__)')" >> "$GITHUB_OUTPUT"
```

**Caution:** `name` is not an identifier. Without `id`, `steps.source.outputs.version` is an empty text, with no error.

**Learn:** [Step and Job Outputs](../../modules/m02/step-and-job-outputs/README.md) · [Documentation](https://docs.github.com/en/actions/reference/workflows-and-actions/workflow-syntax#jobsjob_idstepsid)

## if

Runs a step, or a job, only when the expression is true. Otherwise it is skipped, which is not a failure.

**Syntax**

```yaml
if: EXPRESSION
```

**Example**

```yaml
if: github.event_name == 'push' && github.ref == 'refs/heads/main'
```

**Caution:** Put the whole comparison inside the same expression. `${{ github.event_name }} == 'push'` is a text that is never empty, so it is always true.

**Learn:** [Expressions and Conditions](../../modules/m02/expressions-and-conditions/README.md) · [Documentation](https://docs.github.com/en/actions/reference/workflows-and-actions/workflow-syntax#jobsjob_idstepsif)

## shell

Chooses the program that runs the commands of the step, such as `bash`, `pwsh` or `python`.

**Syntax**

```yaml
- shell: SHELL
  run: COMMAND
```

**Example**

```yaml
- name: Run the tests and keep the result
  shell: bash
  run: python -m unittest discover -s tests 2>&1 | tee result.txt
```

**Caution:** The default of Ubuntu does not include `pipefail`: without `shell: bash`, a failure before the `|` is lost and the step is green.

**Learn:** [Steps and Shells](../../modules/m01/steps-and-shells/README.md) · [Documentation](https://docs.github.com/en/actions/reference/workflows-and-actions/workflow-syntax#jobsjob_idstepsshell)

## working-directory

Chooses the folder where the commands of the step run.

**Syntax**

```yaml
- working-directory: FOLDER
  run: COMMAND
```

**Example**

```yaml
- name: Compare the checksum
  working-directory: dist
  run: sha256sum --check SHA256SUMS
```

**Caution:** It works only with `run`; an action has its own inputs for paths. The path starts at the root of the workspace, not at the folder of the previous step.

**Learn:** [Sharing Artifacts Between Jobs](../../modules/m05/sharing-artifacts/README.md) · [Documentation](https://docs.github.com/en/actions/reference/workflows-and-actions/workflow-syntax#jobsjob_idstepsworking-directory)

## continue-on-error

Lets the job go on when this step fails. In a job, it lets the run pass even if the job fails.

**Syntax**

```yaml
continue-on-error: ${{ CONDITION }}
```

**Example**

```yaml
- name: Look for the changelog
  id: changelog
  continue-on-error: ${{ github.event_name == 'pull_request' }}
  run: test -f CHANGELOG.md
```

**Caution:** A fixed `true` hides the failure forever. After an allowed failure, `steps.changelog.outcome` says `failure`, but `conclusion` says `success`.

**Learn:** [Timeouts and Failures](../../modules/m02/timeouts-and-failures/README.md) · [Documentation](https://docs.github.com/en/actions/reference/workflows-and-actions/workflow-syntax#jobsjob_idstepscontinue-on-error)

---

[Guide](../../README.md) · [Reference](../README.md) · [Previous: Workflow and Job Keys](../workflow-and-job-keys/README.md) · [Next: Contexts](../contexts/README.md)
