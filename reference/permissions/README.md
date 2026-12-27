# Permissions

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

What the token of a job can do. Start with `contents: read` and add one scope in the one job that uses it.

## GITHUB_TOKEN

Is the key that GitHub creates for each job. It works in this repository and stops working when the job ends.

**Syntax**

```yaml
env:
  GH_TOKEN: ${{ github.token }}
```

**Example**

```yaml
- name: Open an issue
  env:
    GH_TOKEN: ${{ github.token }}
  run: gh issue create --repo "$GITHUB_REPOSITORY" --title "The weekly tests failed" --body "See the last run"
```

**Caution:** A command such as `gh` does not receive it by itself, but every action of the job can read it. What it does starts no other workflow, with few exceptions.

**Learn:** [Token Permissions](../../modules/m04/token-permissions/README.md) · [Documentation](https://docs.github.com/en/actions/concepts/security/github_token)

## contents: read

Lets the job read the repository, which is what the checkout needs.

**Syntax**

```yaml
permissions:
  contents: read
```

**Example**

```yaml
permissions:
  contents: read
  packages: write
```

**Caution:** If a job has its own list and you forget this line, the checkout of a private repository stops working.

**Learn:** [Token Permissions](../../modules/m04/token-permissions/README.md) · [Documentation](https://docs.github.com/en/actions/reference/workflows-and-actions/workflow-syntax#defining-access-for-the-github_token-scopes)

## contents: write

Lets the job change the repository, for example to create a release or push a commit.

**Syntax**

```yaml
permissions:
  contents: write
```

**Example**

```yaml
release:
  needs: package
  runs-on: ubuntu-latest
  timeout-minutes: 5
  permissions:
    contents: write
```

**Caution:** Give it only to the job that publishes, and run no code of the project there. A job that runs tests needs only `read`.

**Learn:** [A Release from a Tag](../../modules/m06/release-from-a-tag/README.md) · [Documentation](https://docs.github.com/en/actions/reference/workflows-and-actions/workflow-syntax#jobsjob_idpermissions)

## packages: write

Lets the job publish an image or another package in the registry of GitHub.

**Syntax**

```yaml
permissions:
  packages: write
```

**Example**

```yaml
publish:
  needs: image
  if: github.ref == 'refs/heads/main'
  runs-on: ubuntu-latest
  timeout-minutes: 10
  permissions:
    packages: write
```

**Caution:** At the top of the file, it also reaches the job that runs code of pull requests. Keep it in the job that publishes.

**Learn:** [Publishing to a Registry](../../modules/m05/publishing-to-a-registry/README.md) · [Documentation](https://docs.github.com/en/packages/managing-github-packages-using-github-actions-workflows/publishing-and-installing-a-package-with-github-actions)

## issues: write

Lets the job create, change and comment on issues.

**Syntax**

```yaml
permissions:
  issues: write
```

**Example**

```yaml
report:
  needs: test
  if: ${{ failure() }}
  runs-on: ubuntu-latest
  timeout-minutes: 2
  permissions:
    issues: write
```

**Caution:** This list replaces the general one, so this job no longer has `contents: read`. If it also does a checkout, write both.

**Learn:** [Token Permissions](../../modules/m04/token-permissions/README.md) · [Documentation](https://docs.github.com/en/actions/tutorials/authenticate-with-github_token#modifying-the-permissions-for-the-github_token)

## id-token: write

Lets the job ask GitHub for a signed identity, to receive a temporary access in another system.

**Syntax**

```yaml
permissions:
  id-token: write
```

**Example**

```yaml
attest:
  runs-on: ubuntu-latest
  timeout-minutes: 5
  permissions:
    contents: read
    id-token: write
    attestations: write
```

**Caution:** It does not let the job write in the repository. The protection is the condition in the other system, which must name your repository and the branch or environment.

**Learn:** [Short-Lived Credentials](../../modules/m04/short-lived-credentials/README.md) · [Documentation](https://docs.github.com/en/actions/reference/security/oidc#workflow-permissions-for-the-requesting-the-oidc-token)

## attestations: write

Lets the job store a signed statement about where a file or an image was built.

**Syntax**

```yaml
permissions:
  id-token: write
  attestations: write
```

**Example**

```yaml
permissions:
  contents: read
  id-token: write
  attestations: write
```

**Caution:** It needs `id-token: write` beside it, for the signature. Do not give the two to a job that runs code of a pull request.

**Learn:** [Provenance Attestations](../../modules/m05/provenance-attestations/README.md) · [Documentation](https://docs.github.com/en/actions/how-tos/secure-your-work/use-artifact-attestations/use-artifact-attestations#generating-build-provenance-for-binaries)

## permissions: {}

Gives the token nothing. It is right for a job that does not read the repository and does not talk to GitHub.

**Syntax**

```yaml
permissions: {}
```

**Example**

```yaml
name: Title
on:
  pull_request:

permissions: {}
```

**Caution:** The opposite, `write-all`, gives everything and should not appear in a workflow. When a permission is missing, add that one, not all.

**Learn:** [Script Injection](../../modules/m04/script-injection/README.md) · [Documentation](https://docs.github.com/en/actions/reference/workflows-and-actions/workflow-syntax#permissions)

---

[Guide](../../README.md) · [Reference](../README.md) · [Previous: Environment Files and Commands](../environment-files-and-commands/README.md) · [Next: Common Actions](../common-actions/README.md)
