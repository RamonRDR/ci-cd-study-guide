# Short-Lived Credentials

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Explain how a job proves its identity with OIDC and why that replaces a stored key

## Prerequisites

[Updating Dependencies](../updating-dependencies/README.md). No cloud account is necessary.

## Concepts

A stored key has a problem that masking does not solve: it works for months, from any machine, for whoever has a copy. OpenID Connect, or OIDC, removes the key. The job proves who it is, and the other system gives it an access that lasts a short time.

1. The job asks GitHub for an identity token. It can do that only with `id-token: write`.
2. GitHub signs a small text with facts about the run, called claims.
3. The other system, for example a cloud, checks the signature and compares the claims with a condition that you wrote there before.
4. If they match, it gives a temporary access. If not, it refuses.

Two claims matter most. `aud` says for whom the token was made, so a token for one system does not work in another. `sub` says who the job is: the repository, and then the branch, the environment or the word `pull_request`. The [reference](https://docs.github.com/en/actions/reference/security/oidc) lists all of them.

`id-token: write` sounds stronger than it is. It lets the job ask for its identity, and it does not let it write anything in the repository.

## Examples

This workflow asks for its identity and shows three claims. It never prints the token, because until it expires anyone could present it. Save it as `.github/workflows/identity.yml`:

```yaml
name: Identity
on:
  workflow_dispatch:

permissions: {}

jobs:
  show:
    runs-on: ubuntu-latest
    timeout-minutes: 2
    permissions:
      id-token: write
    steps:
      - name: Show three claims
        shell: python
        run: |
          import base64, json, os, urllib.request

          url = os.environ["ACTIONS_ID_TOKEN_REQUEST_URL"] + "&audience=stock-warehouse"
          key = os.environ["ACTIONS_ID_TOKEN_REQUEST_TOKEN"]
          request = urllib.request.Request(url, headers={"Authorization": "Bearer " + key})
          with urllib.request.urlopen(request, timeout=10) as answer:
              token = json.load(answer)["value"]
          body = token.split(".")[1]
          claims = json.loads(base64.urlsafe_b64decode(body + "=" * (-len(body) % 4)))
          for name in ("aud", "sub", "event_name"):
              print(name, "=", claims[name])
```

In a real deployment you do not write this code: the action or the command of the cloud asks for the token.

## Expected results

act has no identity service. The workflow ran here with a small local server that imitates the answer of GitHub, with invented numbers:

```text
aud = stock-warehouse
sub = repo:YOUR-USER@1001/stockline-practice@2002:ref:refs/heads/main
event_name = workflow_dispatch
```

The numbers after `@` identify the owner and the repository. Repositories created [after July 15, 2026](https://github.blog/changelog/2026-04-23-immutable-subject-claims-for-github-actions-oidc-tokens) have them. In older ones, `sub` has only the names, unless the owner changes the setting or renames the repository. With the numbers, a person who later takes your old name does not receive your access.

## Common errors

"KeyError: 'ACTIONS_ID_TOKEN_REQUEST_URL'": the job has no `id-token: write`. The cloud refuses a job that worked before: someone added an `environment`, and the end of `sub` changed from the branch to the environment. Copying a condition from an old tutorial: it may not have the numbers.

## Safety

The security is in the condition, not in the token. GitHub gives a valid token to any repository that asks, also to one of a stranger. A condition that does not name your repository opens the door to all of them. Give `id-token: write` only to the job that needs it.

## Guided activity

Part one. You are the cloud. Four jobs arrive with a valid signature and the right `aud`. These are their `sub`, with invented names and numbers:

```text
1. repo:ana@1001/stockline-practice@2002:ref:refs/heads/main
2. repo:ana@1001/stockline-practice@2002:pull_request
3. repo:ana@1001/stockline-practice@2002:environment:production
4. repo:eva@3003/stockline-practice@4004:ref:refs/heads/main
```

Each condition below accepts a `sub` that has this form, and `*` accepts any text:

```text
A. repo:ana@1001/stockline-practice@2002:environment:production
B. repo:ana@1001/stockline-practice@2002:*
C. *:ref:refs/heads/main
```

Which jobs does each condition accept? Which one do you choose for a production access, and what is the danger of the other two?

Part two. Bring `identity.yml` to `main` by a pull request. Before you press "Run workflow", write the `sub` that you expect. Then create a branch `try-identity`, run the workflow on it, and predict again what changes. Compare with the [answer](../answers/README.md#short-lived-credentials).

## Summary

With OIDC nothing is stored: the job shows a signed identity and receives an access that ends soon. Write a condition with the exact repository and the exact branch or environment, and check `aud` too.

## Navigation

[Guide](../../../README.md) · [Previous: Updating Dependencies](../updating-dependencies/README.md)
