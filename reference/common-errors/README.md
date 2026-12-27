# Common Errors

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

Messages that you will meet, what causes them and what to write instead.

## Invalid workflow file

GitHub could not read the file, so no job started. The usual cause is the indentation, a tab or a key at the wrong level.

**Syntax**

```text
Invalid workflow file: .github/workflows/FILE.yml
```

**Example**

```bash
actionlint .github/workflows/tests.yml
```

**Caution:** While the file is invalid, each new commit gives a failed run. Check the file on your machine before you push.

**Learn:** [Checking Workflows Locally](../../modules/m00/checking-workflows-locally/README.md) · [Documentation](https://docs.github.com/en/actions/how-tos/monitor-workflows/use-workflow-run-logs)

## Resource not accessible by integration

The token of the job does not have a permission that the command needs. "Integration" is the token.

**Syntax**

```text
Resource not accessible by integration (HTTP 403)
```

**Example**

```yaml
permissions:
  issues: write
```

**Caution:** The message does not say which permission is missing; the page of the API operation does. Add that one, in that job, and never `write-all`.

**Learn:** [Token Permissions](../../modules/m04/token-permissions/README.md) · [Documentation](https://docs.github.com/en/rest/using-the-rest-api/troubleshooting-the-rest-api#resource-not-accessible)

## Start directory is not importable

Python did not find the folder of the tests. In a job, the step that brings the code is usually missing or comes later.

**Syntax**

```text
ImportError: Start directory is not importable: 'FOLDER'
```

**Example**

```yaml
steps:
  - uses: actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1 # v7.0.1
    with:
      persist-credentials: false
  - run: python3 -m unittest discover -s tests
```

**Caution:** If the code is there, look at the name in the command: `test` and `tests` are different folders.

**Learn:** [Your First Workflow](../../modules/m00/first-workflow/README.md) · [Documentation](https://github.com/actions/checkout/blob/v7.0.1/README.md#usage)

## Connection refused

Nothing listens at that address and port. With a service container, the port was not opened or the program is not ready yet.

**Syntax**

```text
connection to server at "127.0.0.1", port 5432 failed: Connection refused
```

**Example**

```yaml
ports:
  - "5432:5432"
options: --health-cmd "pg_isready -h 127.0.0.1 -U postgres" --health-interval 2s --health-timeout 5s --health-retries 15
```

**Caution:** A `sleep` hides the problem on a good day and fails on a slow one. Open the port and wait for the health check.

**Learn:** [Service Containers](../../modules/m03/service-containers/README.md) · [Documentation](https://docs.github.com/en/actions/tutorials/use-containerized-services/create-postgresql-service-containers#running-jobs-directly-on-the-runner-machine)

## repository name must be lowercase

The name of an image has a capital letter, usually from the name of the account or of the repository.

**Syntax**

```text
invalid reference format: repository name (NAME) must be lowercase
```

**Example**

```yaml
- name: Choose the name
  id: name
  run: echo "image=ghcr.io/${GITHUB_REPOSITORY,,}:$GITHUB_SHA" >> "$GITHUB_OUTPUT"
```

**Caution:** `${GITHUB_REPOSITORY,,}` gives small letters, but only in Bash. In PowerShell, use `$env:GITHUB_REPOSITORY.ToLower()`.

**Learn:** [Publishing to a Registry](../../modules/m05/publishing-to-a-registry/README.md) · [Documentation](https://docs.github.com/en/packages/working-with-a-github-packages-registry/working-with-the-container-registry#pushing-container-images)

## KeyError: 'ACTIONS_ID_TOKEN_REQUEST_URL'

The job asked for its signed identity without the permission `id-token: write`, so GitHub did not create this variable.

**Syntax**

```text
KeyError: 'ACTIONS_ID_TOKEN_REQUEST_URL'
```

**Example**

```yaml
permissions:
  id-token: write
```

**Caution:** Other languages and actions show other words with the same cause: look for the name of the variable. A pull request from a fork does not receive this permission.

**Learn:** [Short-Lived Credentials](../../modules/m04/short-lived-credentials/README.md) · [Documentation](https://docs.github.com/en/actions/reference/security/oidc#workflow-permissions-for-the-requesting-the-oidc-token)

---

[Guide](../../README.md) · [Reference](../README.md) · [Previous: Actions on the Command Line](../actions-command-line/README.md)
