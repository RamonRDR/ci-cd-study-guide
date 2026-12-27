# Workflow and Job Keys

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

Keys at the level of the workflow and of the job, from the name of a check to the machine that runs it.

## name

Gives a readable name to a workflow, a job or a step. The name of the job is also the name of its check in the pull request.

**Syntax**

```yaml
name: TEXT
```

**Example**

```yaml
name: Tests
on:
  pull_request:
```

**Caution:** If a ruleset requires a check and you rename its job, the old name never reports and every pull request waits. Change both together.

**Learn:** [Required Checks](../../modules/m03/required-checks/README.md) · [Documentation](https://docs.github.com/en/actions/reference/workflows-and-actions/workflow-syntax#jobsjob_idname)

## permissions

Decides what the `GITHUB_TOKEN` can do, for the whole workflow or for one job.

**Syntax**

```yaml
permissions:
  SCOPE: read
```

**Example**

```yaml
permissions:
  contents: read
```

**Caution:** The list of a job replaces the list of the workflow; the two are not added. A scope that you do not write becomes `none`.

**Learn:** [Token Permissions](../../modules/m04/token-permissions/README.md) · [Documentation](https://docs.github.com/en/actions/reference/workflows-and-actions/workflow-syntax#permissions)

## env

Sets environment variables for the workflow, one job or one step. The closest level to the step wins.

**Syntax**

```yaml
env:
  NAME: VALUE
```

**Example**

```yaml
- name: Run the tests
  env:
    STOCKLINE_DB: step.db
  run: python -m unittest discover -s tests
```

**Caution:** The values are not secret. Pass a secret by the `env` of the one step that uses it, never by the `env` of the workflow.

**Learn:** [Variables and Contexts](../../modules/m02/variables-and-contexts/README.md) · [Documentation](https://docs.github.com/en/actions/reference/workflows-and-actions/workflow-syntax#env)

## defaults

Chooses the shell and the folder of every `run` step at once, for the workflow or for one job.

**Syntax**

```yaml
defaults:
  run:
    shell: SHELL
    working-directory: FOLDER
```

**Example**

```yaml
defaults:
  run:
    shell: bash
```

**Caution:** A step with its own `shell` ignores the default. Steps with `uses` are not affected.

**Learn:** [Steps and Shells](../../modules/m01/steps-and-shells/README.md) · [Documentation](https://docs.github.com/en/actions/reference/workflows-and-actions/workflow-syntax#defaultsrun)

## concurrency

Puts runs or jobs in a group where only one runs at a time.

**Syntax**

```yaml
concurrency:
  group: NAME
  cancel-in-progress: false
```

**Example**

```yaml
concurrency:
  group: ${{ github.workflow }}-${{ github.ref }}
  cancel-in-progress: true
```

**Caution:** The group is shared by the whole repository, so a fixed name makes different pull requests cancel each other. Never cancel a deployment that is halfway.

**Learn:** [Concurrency](../../modules/m02/concurrency/README.md) · [Documentation](https://docs.github.com/en/actions/reference/workflows-and-actions/workflow-syntax#concurrency)

## jobs

Contains the jobs of the workflow. Each key under it is the identifier of a job, and jobs start together by default.

**Syntax**

```text
jobs:
  JOB:
    runs-on: LABEL
    timeout-minutes: NUMBER
    steps:
      - run: COMMAND
```

**Example**

```yaml
name: Version
on:
  push:
    branches: [main]

permissions:
  contents: read

jobs:
  version:
    runs-on: ubuntu-latest
    timeout-minutes: 5
    steps:
      - uses: actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1 # v7.0.1
        with:
          persist-credentials: false
      - run: python3 -m app.server --version
```

**Caution:** The position in the file gives no order. Each job has its own machine, so files do not pass from one to another.

**Learn:** [Anatomy of a Workflow](../../modules/m01/anatomy-of-a-workflow/README.md) · [Documentation](https://docs.github.com/en/actions/reference/workflows-and-actions/workflow-syntax#jobs)

## runs-on

Chooses the machine of the job by a label.

**Syntax**

```yaml
runs-on: LABEL
```

**Example**

```yaml
runs-on: ubuntu-latest
```

**Caution:** A label that ends in `latest` moves to a newer system one day. Fix the version of the tools that matter, such as Python.

**Learn:** [Jobs and Runners](../../modules/m01/jobs-and-runners/README.md) · [Documentation](https://docs.github.com/en/actions/reference/workflows-and-actions/workflow-syntax#jobsjob_idruns-on)

## needs

Names the jobs that must succeed before this one starts, and gives access to their outputs.

**Syntax**

```yaml
needs: [JOB, JOB]
```

**Example**

```yaml
needs: [lint, test]
```

**Caution:** If a job in the list fails or is skipped, this one is skipped too. It carries order and outputs, not files.

**Learn:** [Job Dependencies](../../modules/m02/job-dependencies/README.md) · [Documentation](https://docs.github.com/en/actions/reference/workflows-and-actions/workflow-syntax#jobsjob_idneeds)

## timeout-minutes

Stops a job, or a step, that takes longer than this number of minutes.

**Syntax**

```yaml
timeout-minutes: NUMBER
```

**Example**

```yaml
timeout-minutes: 5
```

**Caution:** Without it, a stuck job can run for 360 minutes. Take the slowest normal run and leave some room, for example twice that time.

**Learn:** [Timeouts and Failures](../../modules/m02/timeouts-and-failures/README.md) · [Documentation](https://docs.github.com/en/actions/reference/workflows-and-actions/workflow-syntax#jobsjob_idtimeout-minutes)

## matrix

Creates one job for each combination of the listed values. It goes inside `strategy`.

**Syntax**

```yaml
strategy:
  matrix:
    NAME: [VALUE, VALUE]
```

**Example**

```yaml
runs-on: ${{ matrix.os }}
strategy:
  matrix:
    os: [ubuntu-latest, windows-latest]
    python: ["3.12", "3.13"]
```

**Caution:** The list changes nothing by itself: the job must use each value, as `runs-on` does here. Write versions in quotes, because `3.10` becomes 3.1.

**Learn:** [Matrix Builds](../../modules/m02/matrix-builds/README.md) · [Documentation](https://docs.github.com/en/actions/reference/workflows-and-actions/workflow-syntax#jobsjob_idstrategymatrix)

## fail-fast

Decides if a failure in one job of the matrix cancels the others. It is on by default.

**Syntax**

```yaml
strategy:
  fail-fast: false
  matrix:
    NAME: [VALUE, VALUE]
```

**Example**

```yaml
strategy:
  fail-fast: false
  matrix:
    python: ["3.12", "3.13", "3.14"]
```

**Caution:** With the default, a failure in Python 3.12 hides whether 3.13 also fails. For tests, `false` usually gives a better diagnosis.

**Learn:** [Matrix Builds](../../modules/m02/matrix-builds/README.md) · [Documentation](https://docs.github.com/en/actions/reference/workflows-and-actions/workflow-syntax#jobsjob_idstrategyfail-fast)

## services

Starts containers beside the job, such as a database, and removes them at the end.

**Syntax**

```yaml
services:
  NAME:
    image: IMAGE:TAG@sha256:DIGEST
    ports:
      - "PORT:PORT"
```

**Example**

```yaml
services:
  db:
    image: postgres:17-alpine@sha256:84962f84a57fd2e6333de040999ad81cb6497e10bbf428579955fec06c5db325
    env:
      POSTGRES_PASSWORD: only-for-this-test
    ports:
      - "5432:5432"
    options: --health-cmd "pg_isready -h 127.0.0.1 -U postgres" --health-interval 2s --health-timeout 5s --health-retries 15
```

**Caution:** A container that started may not answer yet, so keep the health check. The steps reach it by `127.0.0.1` and the port, not by the name `db`.

**Learn:** [Service Containers](../../modules/m03/service-containers/README.md) · [Documentation](https://docs.github.com/en/actions/reference/workflows-and-actions/workflow-syntax#jobsjob_idservices)

## outputs

Publishes small texts of a job, so that the jobs that need it can read them.

**Syntax**

```yaml
outputs:
  NAME: ${{ steps.ID.outputs.NAME }}
```

**Example**

```yaml
outputs:
  checksum: ${{ steps.build.outputs.checksum }}
```

**Caution:** The step needs an `id`, and the other job needs `needs`. If one is missing, the value arrives empty and nothing turns red.

**Learn:** [Step and Job Outputs](../../modules/m02/step-and-job-outputs/README.md) · [Documentation](https://docs.github.com/en/actions/reference/workflows-and-actions/workflow-syntax#jobsjob_idoutputs)

## jobs.JOB.uses

Runs a whole reusable workflow as one job, in place of `runs-on` and `steps`.

**Syntax**

```text
JOB:
  uses: ./.github/workflows/FILE.yml
  with:
    INPUT: VALUE
```

**Example**

```yaml
test:
  permissions:
    contents: read
  uses: ./.github/workflows/stockline-tests.yml
  with:
    python-version: "3.12"
```

**Caution:** The called workflow can only reduce the permissions of the caller. Pass each secret by its name; `secrets: inherit` gives all of them.

**Learn:** [Reusable Workflows](../../modules/m08/reusable-workflows/README.md) · [Documentation](https://docs.github.com/en/actions/reference/workflows-and-actions/workflow-syntax#jobsjob_iduses)

---

[Guide](../../README.md) · [Reference](../README.md) · [Previous: Workflow Triggers](../workflow-triggers/README.md) · [Next: Step Keys](../step-keys/README.md)
