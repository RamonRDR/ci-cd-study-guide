# Script Injection

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Recognize text from outside that becomes a command and pass it safely

## Prerequisites

[Secrets](../secrets/README.md).

## Concepts

Before a step runs, GitHub replaces each `${{ }}` by its value and writes the result in a script. Only then the shell reads it. So the shell cannot know which part you wrote and which part came from outside.

If the value is a text that another person chose, that person can write a piece of your script. This is a script injection. The usual sources are:

- the title and the body of a pull request or an issue, comments and commit messages;
- the name of a branch: Git accepts names with `$`, parentheses and quotes;
- an input of `workflow_dispatch`, when it is free text;
- an output of a step that read one of these.

The solution has two halves. Pass the text by `env`, so it never enters the script. Then use the variable of the shell between double quotes, `"$TITLE"`, so it stays one value.

## Examples

This step accepts only titles that start with a word such as `fix:`. The first form is a bad example, and the second is its correction:

```yaml
      # Bad example: the title becomes a part of the script.
      - name: Check the title
        run: echo "${{ github.event.pull_request.title }}" | grep -E "^(feat|fix|docs|refactor|test|ci):."
```

```yaml
      # Fixed: the script never changes, and the title is only a value.
      - name: Check the title
        env:
          TITLE: ${{ github.event.pull_request.title }}
        run: echo "$TITLE" | grep -E "^(feat|fix|docs|refactor|test|ci):."
```

You can see the difference on your machine with a harmless title. Save this as `title.sh`, outside the repository, and run `bash title.sh`. On Windows, use Git Bash, which comes with Git:

```bash
title='fix: typo"; echo "This line was a command'

# Bad: the text becomes a part of the script.
bash -c 'echo "Title: '"$title"'"'

# Good: the script is fixed, and the text is only a value.
TITLE="$title" bash -c 'echo "Title: $TITLE"'
```

## Expected results

The real output on Linux:

```text
Title: fix: typo
This line was a command
Title: fix: typo"; echo "This line was a command
```

In the bad form, the quote inside the title closed the text, and the rest ran as a second command. In the good form, the same characters are printed. The same happened in act, with a pull request event that had this title: the bad step ran two commands, and the fixed one showed the whole title.

## Common errors

Putting quotes around `${{ }}` and feeling safe: the text brings its own quote. Writing `${{ env.TITLE }}` inside `run`: it is replaced before the shell too, so nothing changed. Using `$TITLE` without quotes: it does not become a command, but it is cut at the spaces and `*` becomes a list of files.

## Safety

The injected text has everything that the step has: the token, the secrets of the job and its disk. The correction closes the door, and few permissions reduce the damage if you forget one. actionlint and the checker of this guide find the best known sources, but not every one. The GitHub page about [script injections](https://docs.github.com/en/actions/concepts/security/script-injections) lists more.

## Guided activity

The team requires the check of the title in `practice/m04/script-injection/start/title.yml`. The file is a bad example. In the folder of the guide:

```bash
python practice/check.py m04/script-injection
```

```text
Checking practice/m04/script-injection/start/title.yml
problem: permission not needed: contents: read
problem: job title, step 1: text from outside inside the command: github.head_ref
problem: job title, step 2: text from outside inside the command: github.event.pull_request.title
problem: jobs.title.steps.0.env.BRANCH: expected ${{ github.head_ref }}, found (nothing)
problem: jobs.title.steps.0.run: expected echo "Branch - $BRANCH", found echo "Branch - ${{ github.head_ref }}"
problem: jobs.title.steps.1.env.TITLE: expected ${{ github.event.pull_request.title }}, found (nothing)
problem: jobs.title.steps.1.run: expected echo "$TITLE" | grep -E "^(feat|fix|docs|refactor|test|ci):.", found echo "${{ github.event.pull_request.title }}" | grep -E "^(feat|fix|docs|refactor|test|ci):."
Result: 7 problem(s).
```

1. A pull request has this title: `anything"; echo "fix: ok`. Write the script that the shell receives in the bad file. Does the check pass?
2. Repair the file. What does the check say about the same title now?
3. Which of these need `env` in a `run`: `github.sha`, `github.head_ref`, an input with `type: choice`, an input with `type: string`, the message of the last commit?

Compare with the [answer](../answers/README.md#script-injection).

## Summary

`${{ }}` inside `run` writes the script; it does not pass a value. For any text that someone else can choose, use `env` and then `"$NAME"`, with quotes.

## Navigation

[Guide](../../../README.md) · [Previous: Secrets](../secrets/README.md) · [Next: Pull Requests from Forks](../pull-requests-from-forks/README.md)
