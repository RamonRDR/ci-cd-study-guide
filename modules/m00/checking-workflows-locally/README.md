# Checking Workflows Locally

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Check a workflow on your own machine and state what a local check cannot prove

## Prerequisites

[Your First Workflow](../first-workflow/README.md), with a green run in your practice repository.

## Concepts

Sending a commit to discover a spelling error takes minutes and fills the history with "fix ci" messages. Many errors can be found before that, on your machine. There are three kinds of local check:

- **Reading the rules of a team:** the checker of this guide asks for permissions, a time limit and pinned actions. GitHub does not oblige you to have them.
- **Reading the language of GitHub Actions:** [actionlint](https://github.com/rhysd/actionlint/blob/main/docs/install.md) is a free program that knows the valid keys, values and expressions.
- **Running the commands:** execute each `run` line yourself, in the same folder.

None of them starts the workflow, so none can prove that the event happens, that the runner has the tools or that the permissions are enough. Only a run on GitHub proves that.

## Examples

Install actionlint by the official page, for example with `winget install actionlint` on Windows or `brew install actionlint` on macOS. The examples use version 1.7.12. In your practice repository, it finds the workflows alone:

```bash
actionlint
```

From the folder of the guide, the checker reads any workflow by its path:

```bash
python practice/check.py --file ../stockline-practice/.github/workflows/tests.yml
```

## Expected results

actionlint shows nothing when it finds nothing, and its exit code is 0. The checker says:

```text
Checking ../stockline-practice/.github/workflows/tests.yml
Result: no problem found.
```

In CI, this guide runs both on its own workflows and on every answer.

## Common errors

Trusting only one tool: each one knows a different part. Installing a tool by copying a command from a forum: use the official page. Expecting a local check to find a wrong branch name in `on`: `branches: [master]` is valid, and simply never starts in a repository whose branch is `main`.

## Safety

Reading a workflow is safe. Running its commands is not always: before you run a line of a file that you did not write, understand what it does. Steps that publish or delete something should not be tried on your machine.

## Guided activity

The file `practice/m00/checking-workflows-locally/start/tests.yml` has two jobs and three mistakes. This is what each tool says about it, with the lines of actionlint shortened:

```bash
actionlint -oneline practice/m00/checking-workflows-locally/start/tests.yml
python practice/check.py m00/checking-workflows-locally
```

```text
tests.yml:14:5: unexpected key "timeout-minute" for "job" section. expected one of ...
tests.yml:25:3: job "version" needs job "tests" which does not exist in this workflow
```

```text
Checking practice/m00/checking-workflows-locally/start/tests.yml
problem: job test: unknown key: timeout-minute
problem: job test: no timeout-minutes
problem: job version: needs a job that does not exist: tests
problem: missing command: python -m unittest discover -s tests
Result: 4 problem(s).
```

1. Which mistake did actionlint not see, and why?
2. Which kind of local check finds that mistake without the checker of the guide?
3. Repair the file until both are silent about it. Write two things that are still not proven.

Compare with the [answer](../answers/README.md#checking-workflows-locally).

## Summary

Check the rules, the language and the commands on your machine, because it is fast. Then say what is left: a local check proves that the file is well written, not that it runs on GitHub.

## Navigation

[Guide](../../../README.md) · [Previous: Your First Workflow](../first-workflow/README.md) · [Next: From a Failing Check to a Fix](../a-failing-check/README.md)
