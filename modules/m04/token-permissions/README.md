# Token Permissions

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Give each job only the permissions that it uses and read the error of a missing one

## Prerequisites

[What a Pipeline Can Reach](../what-a-pipeline-can-reach/README.md).

## Concepts

Each job receives a key made only for it, the `GITHUB_TOKEN`. It works in one repository and [expires when the job ends](https://docs.github.com/en/actions/concepts/security/github_token). You do not create it or store it. What you decide is what it can do, with `permissions`.

Four rules explain [this key](https://docs.github.com/en/actions/reference/workflows-and-actions/workflow-syntax#permissions):

- **A list closes the rest.** If you write one permission, every other one that you did not write becomes `none`.
- **The job replaces the workflow.** A list inside a job is not added to the general one. It takes its place.
- **`write` includes `read`.** You never need both for the same name.
- **`permissions: {}` gives nothing.** It is right for a job that neither reads the repository nor talks to GitHub.

## Examples

The team wants an issue when the weekly tests fail. The workflow keeps `contents: read` for everyone, and only the job that opens the issue changes it:

```yaml
  report:
    needs: test
    if: ${{ failure() }}
    runs-on: ubuntu-latest
    timeout-minutes: 2
    # This list replaces the general one: here, only issues.
    permissions:
      issues: write
    steps:
      - name: Open an issue
        env:
          GH_TOKEN: ${{ github.token }}
          RUN: ${{ github.server_url }}/${{ github.repository }}/actions/runs/${{ github.run_id }}
        run: gh issue create --repo "$GITHUB_REPOSITORY" --title "The weekly tests failed" --body "$RUN"
```

`gh` is the command line of GitHub, already installed on the runner. A command does not receive the token by itself, so the step gives it in `GH_TOKEN`. The [complete file](../../../practice/m04/token-permissions/answer/weekly.yml) has the job `test`, a schedule and a button.

## Expected results

With an error planted in `app/stock.py`, act ran `test`, which failed, and then `report`. Without the error, `report` did not run. act has no real token, so no issue was opened here. When a permission is missing, GitHub answers with code 403 and this text:

```text
Resource not accessible by integration
```

"Integration" is the token of the job. The message means that the token [does not have the permission](https://docs.github.com/en/rest/using-the-rest-api/troubleshooting-the-rest-api), and it does not say which one. The page of the API operation says it, and so does the header `X-Accepted-GitHub-Permissions` of the answer. In the log, open "Set up job" and compare with the list "GITHUB_TOKEN Permissions".

## Common errors

Answering the 403 with `write-all`: add the one permission that is missing, in the one job that needs it. Adding `issues: write` to a job that also does a checkout and forgetting `contents: read`: in a private repository, the checkout stops working. Giving `contents: write` "to read better": reading needs only `read`.

## Safety

An action can read the token of its job even if you do not pass it. So do not put an action that you hardly know in the job that writes. The job `report` has no action and no code from the repository, only one command.

## Guided activity

Part one. The general list of a workflow is `contents: read`. For each job, say what its token can do:

1. It has no `permissions`.
2. It has `permissions` with `packages: write`.
3. It has `permissions: {}`.

Part two. The file `practice/m04/token-permissions/start/weekly.yml` gives many permissions, and even so it cannot open the issue. In the folder of the guide:

```bash
python practice/check.py m04/token-permissions
```

```text
Checking practice/m04/token-permissions/start/weekly.yml
problem: permission not needed: contents: write
problem: permission not needed: packages: write
problem: permissions: expected {"contents": "read"}, found {"contents": "write", "issues": "write", "packages": "write"}
problem: jobs.report.permissions: expected {"issues": "write"}, found {"contents": "read"}
Result: 4 problem(s).
```

Explain why it fails, and which job has too much power. Then repair the file. Compare with the [answer](../answers/README.md#token-permissions).

## Summary

Start with `contents: read` for the workflow, and give a write permission only inside the job that uses it. The list of a job replaces the general one. "Resource not accessible by integration" asks for one permission, not for all.

## Navigation

[Guide](../../../README.md) · [Previous: What a Pipeline Can Reach](../what-a-pipeline-can-reach/README.md) · [Next: Secrets](../secrets/README.md)
