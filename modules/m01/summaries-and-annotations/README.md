# Summaries and Annotations

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Publish a short summary and annotations that show the cause of a failure without opening the log

## Prerequisites

[Manual and Scheduled Runs](../manual-and-scheduled-runs/README.md).

## Concepts

A log answers "what happened, line by line". A person with a red pull request has a shorter question: what is wrong, and where? Two tools [answer it](https://docs.github.com/en/actions/reference/workflows-and-actions/workflow-commands) without opening the log.

- **Summary:** a text in Markdown on the page of the run. The variable `GITHUB_STEP_SUMMARY` has the path of a file, and what a step writes in that file appears there. Use `>>`, which adds a line; a single `>` erases what the step wrote before.
- **Annotation:** a message tied to a file and a line. A step prints one line in a special format, and GitHub shows it on the page of the run and beside that line in the pull request. There are three levels: `error`, `warning` and `notice`.

```text
::error file=app/stock.py,line=6,title=Wrong limit::Use 1_000_000
```

An annotation is only a message. Even `::error` does not make the step fail; the exit code does. Write the message and then end with `exit 1`.

## Examples

The first lesson of this guide had a typing error, `100_000`, that no test noticed. This step guards that line. It goes in `tests.yml`, after the checkout:

```yaml
      - name: Check the limit
        run: |
          echo "### Limit of a movement" >> "$GITHUB_STEP_SUMMARY"
          grep "^LIMIT = " app/stock.py >> "$GITHUB_STEP_SUMMARY"
          if ! grep -q "^LIMIT = 1_000_000$" app/stock.py; then
            line=$(grep -n "^LIMIT = " app/stock.py | cut -d: -f1)
            echo "::error file=app/stock.py,line=$line,title=Wrong limit::Use 1_000_000"
            exit 1
          fi
```

`grep` finds a line, and `grep -n` also gives its number. The summary is written before the check, so it exists even when the step fails. In PowerShell, the path is `$env:GITHUB_STEP_SUMMARY`:

```powershell
"### Limit of a movement" >> $env:GITHUB_STEP_SUMMARY
```

## Expected results

With `LIMIT = 100_000` in the code, act showed the annotation, the red step and the summary:

```text
::error file=app/stock.py,line=6,title=Wrong limit::Use 1_000_000
Failure - Main Check the limit
Summary - ### Limit of a movement
LIMIT = 100_000
```

The lines are shortened. How GitHub draws them on the page comes from the documentation, because act has no pages.

## Common errors

Copying the whole log into the summary: nobody reads it, and each step has a limit of 1 MiB. Creating an annotation for each small thing: GitHub keeps [10 of each level per step and 50 per job](https://github.com/actions/toolkit/blob/main/docs/problem-matchers.md#limitations). Forgetting `file` and `line`: the message appears, but does not lead to the code.

## Safety

In a public repository, everyone can read summaries and annotations, just like the log. Never write a password, a token or a whole environment there "to investigate".

## Guided activity

This step should publish the version and fail when it is not 9.9.9, an invented number. It has three errors:

```yaml
# Bad example: find three errors.
      - name: Check the version
        run: |
          echo "### Stockline" > "$GITHUB_STEP_SUMMARY"
          python -m app.server --version > "$GITHUB_STEP_SUMMARY"
          if python -m app.server --version | grep -q "9.9.9"; then
            echo "Version is right" >> "$GITHUB_STEP_SUMMARY"
          else
            echo "::error::Wrong version"
          fi
```

1. Predict the content of the summary and the color of the step.
2. Copy the lines of `run` to a file named `check.sh`, in the folder `stockline` of the guide, and run it in Bash (on Windows, in Git Bash). The variable is yours this time:

```bash
GITHUB_STEP_SUMMARY=summary.md bash -e check.sh
echo $?
cat summary.md
```

3. Repair the three errors, so that a person finds the wrong line without the log. The version is on line 3 of `app/__init__.py`. Delete `summary.md` and repeat; at the end, delete both files.

Compare with the [answer](../answers/README.md#summaries-and-annotations).

## Summary

The summary says what was found, the annotation says where, and the exit code decides the color. Write a few lines that a person can use, and write them before the step can fail.

## Navigation

[Guide](../../../README.md) · [Previous: Manual and Scheduled Runs](../manual-and-scheduled-runs/README.md) · [Next: Reviewing a Workflow](../reviewing-a-workflow/README.md)
