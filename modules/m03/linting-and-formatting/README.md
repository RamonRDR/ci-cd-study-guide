# Linting and Formatting

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Add a style check with a fixed version that fails without changing the code

## Prerequisites

[Tests in the Pipeline](../tests-in-the-pipeline/README.md), with the whole Stockline 0.2.0 committed in your practice repository.

## Concepts

People should review what a change does, not where a space goes. Two programs can answer the small questions first:

- **Linter:** reads the code without running it and points to probable errors, such as an import that nobody uses.
- **Formatter:** rewrites the code in one fixed style, so nobody discusses style again.

[Ruff](https://docs.astral.sh/ruff/) does both. Each command has a mode that changes files and a mode that only answers:

| On your machine, to repair | In the pipeline, to judge |
|---|---|
| `ruff check --fix` | `ruff check` |
| `ruff format` | `ruff format --check` |

The version must be fixed too. In July 2026, [Ruff 0.16](https://astral.sh/blog/ruff-v0.16.0) went from 59 to 413 rules active by default. A pipeline that installs "the newest one" can become red on a day like that, without any change in the code of the project.

## Examples

Create a virtual environment in `stockline-practice` and install the tools with the versions of the project. The next lesson explains the last command. In Bash:

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install --require-hashes -r requirements/dev.txt
```

In PowerShell, only the activation is different:

```powershell
.venv/Scripts/Activate.ps1
```

Then add this job to `tests.yml`, under `jobs` and beside `test`:

```yaml
  lint:
    runs-on: ubuntu-latest
    timeout-minutes: 5
    steps:
      - uses: actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1 # v7.0.1
        with:
          persist-credentials: false
      - uses: actions/setup-python@6d4fd22b20465ccc0f7354476588e8df7c9ca0e0 # v7.1.0
        with:
          python-version: "3.12"
      - name: Install the exact packages
        run: python -m pip install --require-hashes -r requirements/dev.txt
      - name: Look for errors
        run: ruff check
      - name: Compare the format
        run: ruff format --check
```

The configuration of Stockline is one line, in `ruff.toml`: `line-length = 120`. Everything else is the default of the fixed version.

## Expected results

The job was run with act. The two last steps show:

```text
All checks passed!
10 files already formatted
```

## Common errors

Letting the pipeline repair the code: the repair stays on a machine that is discarded, and the run is green while the branch is still wrong. Starting with a long list of rules in an old project: begin with few, or nobody reads the result. Silencing a rule for the whole project because of one line: Ruff accepts `# noqa: F401` on that line, with the reason beside it.

## Safety

A job that only judges needs only to read. If the pipeline pushed its repairs, it would need permission to write to the repository, and any code that runs in that job would have it too.

## Guided activity

Part one. Create the file `app/report.py` with this content, which works but has two problems:

```python
import os


def total( values ):
    return sum(values)
```

Predict which command finds each problem: `ruff check` or `ruff format --check`. Run both, then repair with the two commands of the left column and delete the file.

Part two. The job in `practice/m03/linting-and-formatting/start/tests.yml` was always green, even with that file. In the folder of the guide:

```bash
python practice/check.py m03/linting-and-formatting
```

```text
Checking practice/m03/linting-and-formatting/start/tests.yml
problem: missing command: python -m pip install --require-hashes -r requirements/dev.txt
problem: missing command: ruff check
problem: missing command: ruff format --check
Result: 3 problem(s).
```

Repair the file and explain why it was green. Compare with the [answer](../answers/README.md#linting-and-formatting).

## Summary

The linter looks for errors, and the formatter fixes the style. On your machine they may change files. In the pipeline they only answer, with a fixed version, and the answer is the exit code.

## Navigation

[Guide](../../../README.md) · [Previous: Tests in the Pipeline](../tests-in-the-pipeline/README.md) · [Next: Installing Dependencies](../installing-dependencies/README.md)
