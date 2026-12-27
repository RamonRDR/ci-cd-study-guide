# Composite Actions

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Turn repeated steps into a local action with clear inputs and outputs

## Prerequisites

[Reruns and Flaky Checks](../reruns-and-flaky-checks/README.md), and [Using Actions](../../m01/using-actions/README.md) for the parts of an `action.yml`.

## Concepts

In `tests.yml`, the jobs `lint` and `postgres` prepare Python and the packages with the same lines. Only the name of the list changes. When you update Python in one and forget the other, the two jobs test different things. A composite action gives a name to a group of steps, and the jobs use it as one step.

It is a folder with a file `action.yml`. The [rules](https://docs.github.com/en/actions/reference/workflows-and-actions/metadata-syntax) that surprise people:

- **`shell`** is mandatory in each `run`. The `defaults` of the workflow do not arrive here.
- **`required: true`** does not stop anything. Without the input, GitHub gives an empty text, so the action must check it.
- **Outputs** need a `value` that points to the output of one of its steps.
- **Permissions, secrets and the time limit** belong to the job. An action cannot read `secrets`; the job passes the value as an input.

With `uses: ./` and a path, the runner reads the folder of the job, so the checkout comes first. In December 2026, GitHub also has the form `$/`, which takes the action from the commit of the run and [needs no checkout](https://docs.github.com/en/actions/how-tos/write-workflows/choose-what-workflows-do/find-and-customize-actions). GitHub recommends it. This guide uses `./` because actionlint 1.7.12 and act 0.2.99 refuse the new form.

## Examples

On a new branch, create `.github/actions/python-packages/action.yml`:

```yaml
name: Python packages
description: Install Python 3.12 and the exact packages of one list
inputs:
  requirements:
    description: Path of the list, for example requirements/dev.txt
    required: true
outputs:
  python-version:
    description: The version that was installed
    value: ${{ steps.python.outputs.python-version }}
runs:
  using: composite
  steps:
    - name: The list must exist
      shell: bash
      env:
        REQUIREMENTS: ${{ inputs.requirements }}
      run: |
        if [ ! -f "$REQUIREMENTS" ]; then
          echo "::error::The input requirements is not a file: '$REQUIREMENTS'"
          exit 1
        fi
    - name: Install Python
      id: python
      uses: actions/setup-python@6d4fd22b20465ccc0f7354476588e8df7c9ca0e0 # v7.1.0
      with:
        python-version: "3.12"
        cache: pip
        cache-dependency-path: ${{ inputs.requirements }}
    - name: Install the exact packages
      shell: bash
      env:
        REQUIREMENTS: ${{ inputs.requirements }}
      run: python -m pip install --require-hashes -r "$REQUIREMENTS"
```

In the job `lint` of `tests.yml`, after the checkout, these steps replace `setup-python` and the installation:

```yaml
      - uses: ./.github/actions/python-packages
        id: packages
        with:
          requirements: requirements/dev.txt
      - name: Show the version
        env:
          VERSION: ${{ steps.packages.outputs.python-version }}
        run: echo "Python $VERSION"
```

In `postgres`, only the first step is needed, with `requirements/postgres.txt`.

## Expected results

The workflow was run with act, shortened:

```text
[Tests/lint    ]   | Successfully installed coverage-7.18.0 ruff-0.17.7
[Tests/lint    ]   ✅  Success - Main ./.github/actions/python-packages
[Tests/lint    ]   | Python 3.12.3
[Tests/postgres]   | Successfully installed psycopg-3.3.10 psycopg-binary-3.3.10 typing-extensions-4.16.0
[Tests/postgres]   | Ran 5 tests in 0.869s
[Tests/result  ] 🏁  Job succeeded
```

Then we wrote `requirement`, without the final `s`, in the job. actionlint finds this in a local action, and act showed the message of our first step:

```text
::error::The input requirements is not a file: ''
```

## Common errors

"Did you forget to run actions/checkout before running your local action?": the step comes before the checkout. Putting the checkout inside the action: with `./`, the action only exists after it. Making an action of a single command: one more file to open, and nothing is saved.

## Safety

An input is text from outside. Inside the action, `${{ inputs.requirements }}` written in a `run` becomes part of the script, as you saw with the title of a pull request. Pass it by `env`. The actions inside your action also need the full SHA.

## Guided activity

`practice/m08/composite-actions/start/action.yml` builds the package of Stockline and should give its checksum to the job. The file is vulnerable on purpose: do not copy it to a repository before you repair it. In the folder of the guide:

```bash
python practice/check.py m08/composite-actions
```

```text
Checking practice/m08/composite-actions/start/action.yml
problem: action, step 1: action without a full commit SHA: actions/setup-python@v7
problem: action, step 2: a run of an action needs a shell
problem: action, step 3: text from outside inside the command: inputs.python-version
problem: inputs.python-version.default: expected 3.12, found (nothing)
problem: outputs.checksum.value: expected ${{ steps.build.outputs.checksum }}, found (nothing)
problem: runs.steps.2.env.ASKED: expected ${{ inputs.python-version }}, found (nothing)
Result: 6 problem(s).
```

1. A job uses this action without `with`, and the first two problems are already repaired. Which Python builds the package? Is the step red?
2. The step `build` writes the checksum. What does the job receive, and why?
3. Where would you write `permissions` for this action?

Repair the file and compare with the [answer](../answers/README.md#composite-actions).

## Summary

A composite action groups steps of one job behind a name. Check its inputs, pass them by `env`, write a `shell` in each `run`, and give each output a `value`. The job keeps the machine, the permissions and the time limit.

## Navigation

[Guide](../../../README.md) · [Previous: Reruns and Flaky Checks](../reruns-and-flaky-checks/README.md) · [Next: Reusable Workflows](../reusable-workflows/README.md)
