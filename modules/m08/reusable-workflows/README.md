# Reusable Workflows

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Reuse a whole job and limit the secrets and permissions that it receives

## Prerequisites

[Composite Actions](../composite-actions/README.md). The invented secret `WAREHOUSE_KEY` comes from [Secrets](../../m04/secrets/README.md).

## Concepts

A composite action groups steps inside a job. Sometimes the whole job repeats: the machine, the time limit, the permissions and the steps. A reusable workflow is a normal file in `.github/workflows` with the event `workflow_call`. Another workflow calls it in the place of a job.

| | Composite action | Reusable workflow |
|---|---|---|
| Takes the place of | One step | One job |
| Chooses the machine | No, it uses the one of the job | Yes, and it can have several jobs |
| Log | One step | Each job and step |
| Secrets | Only as an input | Declared, and passed by name |

The called file receives only what crosses the border:

- **Values** go by `with`. The `env` of the caller does not arrive.
- **Secrets** go one by one, by `secrets`. `secrets: inherit` gives all of them.
- **Permissions** can only stay equal or go down. The called file never has more than the caller gave.
- **Outputs** come back by `needs`, as in a normal job.

In December 2026, the [limits](https://docs.github.com/en/actions/reference/workflows-and-actions/reusing-workflow-configurations) are ten levels of calls and 50 different files in one run.

## Examples

On a new branch, create `.github/workflows/stockline-tests.yml`:

```yaml
name: Stockline tests
on:
  workflow_call:
    inputs:
      python-version:
        description: Python that runs the tests
        type: string
        default: "3.12"
    outputs:
      python-version:
        description: Exact version that was used
        value: ${{ jobs.unit.outputs.python-version }}

permissions:
  contents: read

jobs:
  unit:
    runs-on: ubuntu-latest
    timeout-minutes: 5
    outputs:
      python-version: ${{ steps.python.outputs.python-version }}
    steps:
      - uses: actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1 # v7.0.1
        with:
          persist-credentials: false
      - uses: actions/setup-python@6d4fd22b20465ccc0f7354476588e8df7c9ca0e0 # v7.1.0
        id: python
        with:
          python-version: ${{ inputs.python-version }}
      - name: Run the tests
        run: python -W error -m unittest discover -s tests
```

In `tests.yml`, this replaces the whole job `test`:

```yaml
  test:
    uses: ./.github/workflows/stockline-tests.yml
    with:
      python-version: "3.12"
```

And a second file, `.github/workflows/next-python.yml`, uses the same job to look at the future every Monday:

```yaml
name: Next Python
on:
  workflow_dispatch:
  schedule:
    - cron: "23 6 * * 1"

permissions:
  contents: read

jobs:
  test:
    strategy:
      fail-fast: false
      matrix:
        python: ["3.13", "3.14"]
    uses: ./.github/workflows/stockline-tests.yml
    with:
      python-version: ${{ matrix.python }}
```

## Expected results

Both callers were run with act, the second one with 3.12 in the matrix, because our image has only that version:

```text
[test/Stockline tests/unit]   | Ran 9 tests in 1.120s
[test/Stockline tests/unit] 🏁  Job succeeded
[Tests/result  ] 🏁  Job succeeded
```

On GitHub, the name of the check becomes `test / unit`. The ruleset is not affected, because it requires `result`, and `needs.test.result` still works. If it required `test`, each pull request would now wait forever.

## Common errors

Writing `runs-on`, `steps` or `timeout-minutes` in the job that calls: they belong to the called file. Putting the file in a subfolder of `workflows`: GitHub does not look there. Making everything reusable: with one caller, two files are only harder to read than one.

## Safety

A workflow of another repository is code of other people with your token and the secrets that you pass. Call it by full SHA, never by `@main`. For a file of the same repository, `./` always takes the one of the same commit, so a pull request tests its own change.

## Guided activity

The team has a reusable workflow, `warehouse-check.yml`, that asks a fictional warehouse for data. It begins like this:

```yaml
on:
  workflow_call:
    inputs:
      python-version:
        type: string
        required: true
    secrets:
      WAREHOUSE_KEY:
        required: true
    outputs:
      python-version:
        value: ${{ jobs.check.outputs.python-version }}
```

Ana wrote the caller, `practice/m08/reusable-workflows/start/warehouse.yml`. In the folder of the guide:

```bash
python practice/check.py m08/reusable-workflows
```

```text
Checking practice/m08/reusable-workflows/start/warehouse.yml
problem: permission not needed: contents: write
problem: job warehouse: this key does not work together with uses: timeout-minutes
problem: job warehouse: reusable workflow without a full commit SHA: ana/stockline-practice/.github/workflows/warehouse-check.yml@main
problem: job warehouse: secrets: inherit gives every secret
problem: jobs.warehouse.uses: expected ./.github/workflows/warehouse-check.yml, found ana/stockline-practice/.github/workflows/warehouse-check.yml@main
problem: jobs.warehouse.with: expected {"python-version": "3.12"}, found (nothing)
problem: jobs.warehouse.secrets: expected {"WAREHOUSE_KEY": "${{ secrets.WAREHOUSE_KEY }}"}, found inherit
problem: jobs.report.steps.0.env.VERSION: expected ${{ needs.warehouse.outputs.python-version }}, found (nothing)
Result: 8 problem(s).
```

1. The repository also has the secret `OTHER_KEY`. Can the called file read it, although it does not declare it?
2. You are asked to change `warehouse-check.yml` in a branch and start this caller there. Which version runs?
3. `PYTHON_VERSION: "3.12"` is in the `env` of the caller. What does the summary say if the called file used another version?

Repair the file and compare with the [answer](../answers/README.md#reusable-workflows).

## Summary

Use a composite action for repeated steps and a reusable workflow for a repeated job. Pass values by `with` and each secret by name, give few permissions, and take the file from the same commit or from a full SHA.

## Navigation

[Guide](../../../README.md) · [Previous: Composite Actions](../composite-actions/README.md) · [Next: Usage and Cost](../usage-and-cost/README.md)
