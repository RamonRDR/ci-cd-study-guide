# Installing Dependencies

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Install exact versions with hashes so that every run tests the same packages

## Prerequisites

[Linting and Formatting](../linting-and-formatting/README.md), with the virtual environment active in `stockline-practice`.

## Concepts

Each job starts without your packages and installs them again. If the list only says `psycopg`, today's run and next month's run can test different code. A failure then appears in a pull request that has nothing to do with it.

There are three levels of precision:

- **A name:** you receive the newest version of the moment.
- **A version, `==3.3.10`:** you fix that package, but not the ones that it installs with it.
- **A version and a hash for every package:** pip refuses a file whose content is not one that you recorded.

Stockline uses the third level, with two files for each group. You write the short one, `requirements/postgres.in`, with one line. A tool resolves the rest and writes `requirements/postgres.txt`. Both go into the repository, and the pipeline installs only from the second.

## Examples

This is the only line of `postgres.in`, and then the first lines of `postgres.txt`:

```text
psycopg[binary]==3.3.10
```

```text
psycopg==3.3.10 \
    --hash=sha256:29583a16c32c3472839df753e4297ce1b02511b3b0204d7f8e90c53de6a1d972 \
    --hash=sha256:a0c6910e905c0bf28ece8a5c6374ecacdb21c32938dc376090add4b59b433440
```

The long file was written by [uv](https://docs.astral.sh/uv/). You need this command only to change a version. The option `--universal` keeps the packages of Linux and of Windows in the same file:

```bash
uv pip compile --universal --python-version 3.12 --generate-hashes requirements/postgres.in -o requirements/postgres.txt
```

Everyone installs in the same way, on a laptop and in the job:

```bash
python -m pip install --require-hashes -r requirements/postgres.txt
```

## Expected results

In a job run with act, with Python 3.12, the step shows, among other lines:

```text
Ignoring tzdata: markers 'sys_platform == "win32"' don't match your environment
Successfully installed psycopg-3.3.10 psycopg-binary-3.3.10 typing-extensions-4.16.0
```

You asked for one package and received three. On Windows there is a fourth, `tzdata`. All four are in the file.

## Common errors

Generating the file with `pip freeze`: it records what your machine has, including things that the project does not use, and it writes no hashes. Editing the long file by hand: change the short one and generate again. Installing one more package in a separate command, without a hash: that package escapes the rule.

## Safety

A hash proves that the file is the one you recorded. It does not prove that the file was good on that day. Before you accept a new version, read what changed. The [pip documentation](https://pip.pypa.io/en/stable/topics/secure-installs/) explains this mode and its limits.

## Guided activity

This command checks everything and installs nothing:

```bash
python -m pip install --dry-run --ignore-installed --require-hashes -r requirements/postgres.txt
```

Make each change below in `requirements/postgres.txt`, alone. Predict if pip accepts it, run the command, and undo the change with `git restore requirements`:

1. Change `psycopg==3.3.10` to `psycopg==3.3.9` and keep the hashes.
2. Add the line `idna==3.10` at the end of the file.
3. Delete the first hash of `psycopg`, the line that contains `29583a16`.

Compare with the [answer](../answers/README.md#installing-dependencies).

## Summary

Write the few packages that you want, let a tool record every version and hash, and install only from that record. Then two runs of the same commit test the same packages.

## Navigation

[Guide](../../../README.md) · [Previous: Linting and Formatting](../linting-and-formatting/README.md) · [Next: Caching Dependencies](../caching-dependencies/README.md)
