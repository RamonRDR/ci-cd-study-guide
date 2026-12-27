# Environment Files and Commands

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

Files, variables and special lines that a step uses to talk to GitHub.

## GITHUB_OUTPUT

Has the path of the file where a step writes its outputs, one `name=value` per line.

**Syntax**

```bash
echo "NAME=VALUE" >> "$GITHUB_OUTPUT"
```

**Example**

```yaml
- name: Make the name
  id: make
  run: echo "name=stockline-${GITHUB_SHA::7}" >> "$GITHUB_OUTPUT"
```

**Caution:** Use `>>`; a single `>` erases what the step already wrote. In PowerShell, the path is `$env:GITHUB_OUTPUT`. Never put a password in an output.

**Learn:** [Step and Job Outputs](../../modules/m02/step-and-job-outputs/README.md) · [Documentation](https://docs.github.com/en/actions/reference/workflows-and-actions/workflow-commands#setting-an-output-parameter)

## GITHUB_ENV

Has the path of the file that sets environment variables for the next steps of the job.

**Syntax**

```bash
echo "NAME=VALUE" >> "$GITHUB_ENV"
```

**Example**

```yaml
- name: Change the port
  run: echo "STOCKLINE_PORT=8092" >> "$GITHUB_ENV"
```

**Caution:** The step that writes the value does not see it; only the next ones do. Never write text from outside in this file.

**Learn:** [Variables and Contexts](../../modules/m02/variables-and-contexts/README.md) · [Documentation](https://docs.github.com/en/actions/reference/workflows-and-actions/workflow-commands#setting-an-environment-variable)

## GITHUB_STEP_SUMMARY

Has the path of the file whose Markdown appears on the page of the run.

**Syntax**

```bash
echo "MARKDOWN" >> "$GITHUB_STEP_SUMMARY"
```

**Example**

```yaml
- name: Show the version
  run: |
    echo "### Stockline" >> "$GITHUB_STEP_SUMMARY"
    python3 -m app.server --version >> "$GITHUB_STEP_SUMMARY"
```

**Caution:** Write it before the step can fail. Each step has a limit of 1 MiB, and everyone can read the summary in a public repository.

**Learn:** [Summaries and Annotations](../../modules/m01/summaries-and-annotations/README.md) · [Documentation](https://docs.github.com/en/actions/reference/workflows-and-actions/workflow-commands#adding-a-job-summary)

## GITHUB_SHA

Has the full commit of the run, for example to write it in an image or in the name of a file.

**Syntax**

```bash
echo "$GITHUB_SHA"
```

**Example**

```yaml
- name: Build the image
  run: docker build --tag stockline:test --build-arg REVISION="$GITHUB_SHA" .
```

**Caution:** In a pull request, it is the temporary merge commit, which is not in your branch. In PowerShell, write `$env:GITHUB_SHA`.

**Learn:** [Building the Image](../../modules/m05/building-the-image/README.md) · [Documentation](https://docs.github.com/en/actions/reference/workflows-and-actions/variables#default-environment-variables)

## ::error::

Creates a red annotation, tied to a file and a line if you give them.

**Syntax**

```text
::error file=FILE,line=NUMBER,title=TITLE::MESSAGE
```

**Example**

```yaml
- name: Look for the changelog
  run: |
    if ! test -f CHANGELOG.md; then
      echo "::error title=No changelog::Create CHANGELOG.md"
      exit 1
    fi
```

**Caution:** The message does not make the step fail. Print it and then end with `exit 1`.

**Learn:** [Summaries and Annotations](../../modules/m01/summaries-and-annotations/README.md) · [Documentation](https://docs.github.com/en/actions/reference/workflows-and-actions/workflow-commands#setting-an-error-message)

## ::warning::

Creates a yellow annotation, for something that a person must see and that does not stop the pipeline.

**Syntax**

```text
::warning file=FILE,line=NUMBER,title=TITLE::MESSAGE
```

**Example**

```yaml
- name: Warn
  if: steps.changelog.outcome == 'failure'
  run: echo "::warning::No CHANGELOG.md"
```

**Caution:** A warning that appears in every run is soon ignored. Give it a date to become an error or remove it.

**Learn:** [Timeouts and Failures](../../modules/m02/timeouts-and-failures/README.md) · [Documentation](https://docs.github.com/en/actions/reference/workflows-and-actions/workflow-commands#setting-a-warning-message)

## ::notice::

Creates an annotation that only informs, such as the version that was tested.

**Syntax**

```text
::notice file=FILE,line=NUMBER,title=TITLE::MESSAGE
```

**Example**

```yaml
- name: Show the version
  run: echo "::notice title=Tested version::$(python3 -m app.server --version)"
```

**Caution:** GitHub keeps 10 annotations of each level per step and 50 per job. For a list, use the summary.

**Learn:** [Summaries and Annotations](../../modules/m01/summaries-and-annotations/README.md) · [Documentation](https://docs.github.com/en/actions/reference/workflows-and-actions/workflow-commands#setting-a-notice-message)

## ACTIONS_STEP_DEBUG

Shows more detail in the log of every step when a variable or secret with this name is `true`.

**Syntax**

```text
ACTIONS_STEP_DEBUG=true
```

**Example**

```bash
gh variable set ACTIONS_STEP_DEBUG --body true
```

**Caution:** It is valid for all the workflows of the repository until you delete it. For one run only, use `gh run rerun RUN_ID --debug`.

**Learn:** [Reading a Failed Run](../../modules/m08/reading-a-failed-run/README.md) · [Documentation](https://docs.github.com/en/actions/how-tos/monitor-workflows/enable-debug-logging#enabling-step-debug-logging)

---

[Guide](../../README.md) · [Reference](../README.md) · [Previous: Expressions and Functions](../expressions-and-functions/README.md) · [Next: Permissions](../permissions/README.md)
