# Reviewing a Workflow

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Review a workflow by its event, permissions, versions, time limit and result

## Prerequisites

[Summaries and Annotations](../summaries-and-annotations/README.md).

## Concepts

Tools find a misspelled key. They do not know what your team wants, so a person still has to read. A fixed order helps you not to stop at the first small detail:

| Look at | Ask |
|---|---|
| 1. Event | Does it start when it should, and before the merge? |
| 2. Permissions | Does each job have only what it uses? |
| 3. Versions | Are the actions fixed by SHA? Which image and which language version? |
| 4. Time limit | Does every job have one? |
| 5. Result | If the work fails, does it become red? Can a person find the cause? |

The last question is the most valuable. A red workflow gets attention; a workflow that is green for the wrong reason can stay for years.

A useful comment has three parts: the place, the effect and a proposal. Separate what must change before the merge from what is only a suggestion.

## Examples

A colleague sends this fragment, in a workflow whose only job runs the tests:

```yaml
# Bad example: the job only runs the tests.
permissions:
  contents: write
```

Compare two comments about it:

- Weak: "The permissions are wrong."
- Useful: "In `permissions`, `contents: write` lets this job change the code of the repository. The job only runs tests, so an action with a problem could push a commit for no benefit to us. Please use `contents: read`. This should change before the merge."

## Expected results

The author of the useful comment gets a small change and a reason that serves for the next file too:

```yaml
permissions:
  contents: read
```

This example was read, not run. A run would not show the difference: with `write`, the tests are green too. That is why the permissions are read by a person.

## Common errors

Commenting ten details about names and missing `write-all`: start with the event and the permissions. Approving because the checks are green: here the check is the thing under review. Trusting the comment beside a SHA: it is only text, so compare it with `git ls-remote`.

## Safety

A pull request that changes a workflow asks for more care than one that changes a page of text, because the new file can run before anybody approves it. Read the change before you allow a run from a person that you do not know.

## Guided activity

Review `practice/m01/reviewing-a-workflow/start/checks.yml` as if it came in a pull request. The team wants one job that tests each pull request and each change on `main`, with Python 3.12 and a short result in the summary.

1. Without the checker, go through the five rows of the table and write what you find.
2. Write a useful comment for the three findings that you consider most serious.
3. Now ask the checker. Which of its lines did you miss?

```bash
python practice/check.py m01/reviewing-a-workflow
```

```text
Checking practice/m01/reviewing-a-workflow/start/checks.yml
problem: missing trigger: pull_request
problem: permission not needed: write-all
problem: job test: no timeout-minutes
problem: job test, step 1: action without a full commit SHA: actions/checkout@main
problem: job report: no timeout-minutes
problem: on.push.branches: expected ["main"], found (nothing)
problem: jobs.test.runs-on: expected ubuntu-latest, found ubuntu-22.04
problem: jobs.test.steps.1.with.python-version: expected 3.12, found 3.x
problem: jobs.test.steps.2.shell: expected bash, found (nothing)
problem: jobs.test.steps.3.run: expected tail -n 3 result.txt >> "$GITHUB_STEP_SUMMARY", found (nothing)
Result: 10 problem(s).
```

4. The file has one more error, which the checker does not see. Find it.
5. Repair everything.

Compare with the [answer](../answers/README.md#reviewing-a-workflow).

## Summary

Read in a fixed order: event, permissions, versions, time limit and result. Say where, what happens and what to do instead. Tools help, but a green result and a comment in the file prove nothing by themselves.

## Navigation

[Guide](../../../README.md) · [Previous: Summaries and Annotations](../summaries-and-annotations/README.md)
