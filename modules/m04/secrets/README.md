# Secrets

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Pass a fictional secret to one step only and explain why masking is not protection

## Prerequisites

[Token Permissions](../token-permissions/README.md).

## Concepts

The `GITHUB_TOKEN` opens only your repository. To talk to another system, a job may need a password or a key. It cannot be in the file, which everyone reads, so GitHub stores it as a secret, and the workflow asks for it by name.

- **Repository secret:** any workflow of the repository can ask for it, from any branch.
- **Environment secret:** only a job that declares that `environment` receives it, after the rules of the environment, such as the approval of a person. A later module uses environments.

In the log, GitHub replaces the value by `***`. This is called masking, and it is a safety net, not a protection. It searches for the exact text and some known variations of it. A value that was cut, reversed or joined with something else is a different text, and it passes.

The real protection is to give the secret to few steps. Pass it by `env`, in the one step that uses it.

## Examples

Two steps of a job. Only the first one receives `WAREHOUSE_KEY`. Its commands are a bad example on purpose: never print a secret, not even a part of it.

```yaml
      # Bad example: the value is invented and only shows the limits of masking.
      - name: Look at the masking
        env:
          WAREHOUSE_KEY: ${{ secrets.WAREHOUSE_KEY }}
        run: |
          echo "As it is: $WAREHOUSE_KEY"
          echo "Backwards: $(echo "$WAREHOUSE_KEY" | rev)"
          echo "First half: ${WAREHOUSE_KEY:0:8}"
      - name: Another step
        run: |
          echo "Value here: [$WAREHOUSE_KEY]"
```

The correct step uses the value without showing it. This one only checks that it exists:

```yaml
      - name: Look for the key
        env:
          WAREHOUSE_KEY: ${{ secrets.WAREHOUSE_KEY }}
        run: |
          if [ -z "$WAREHOUSE_KEY" ]; then
            echo "::error::The secret WAREHOUSE_KEY does not exist"
            exit 1
          fi
          echo "The key arrived"
```

## Expected results

Run with act, with the invented value `invented-key-123`. First the bad example:

```text
As it is: ***
Backwards: 321-yek-detnevni
First half: invented
Value here: []
```

Then the correct step, first with the secret and then without it:

```text
The key arrived
```

```text
::error::The secret WAREHOUSE_KEY does not exist
```

A name that does not exist is not an error for GitHub. The value arrives empty, so the step must check it. act masks less than GitHub, which also knows variations such as base64. The [documentation](https://docs.github.com/en/actions/concepts/security/secrets) still says that masking is not guaranteed.

## Common errors

Putting the secret in the `env` of the workflow or of the job: every action and every package that runs there receives it too. Storing a whole JSON file as one secret: masking works badly with pieces of it. Reading a secret to see if it is right: GitHub does not show it again, so save a new value.

## Safety

If a secret appears in a log or in a commit, replace it in the system that created it, and then update it on GitHub. This is called rotation. Deleting the log is not enough, because someone may have read it. Rotate from time to time even without an accident, and use one key for each purpose, with the least access.

## Guided activity

The workflow `practice/m04/secrets/start/warehouse.yml` shows a secret and gives it to too many steps. The file is vulnerable on purpose: do not copy it to a repository before you repair it. In the folder of the guide:

```bash
python practice/check.py m04/secrets
```

```text
Checking practice/m04/secrets/start/warehouse.yml
problem: job check, step 4: secret inside the command: secrets.WAREHOUSE_KEY
problem: missing command: echo "The key arrived"
problem: env: expected (nothing), found {"WAREHOUSE_KEY": "${{ secrets.WAREHOUSE_KEY }}"}
problem: jobs.check.steps.3.env: expected {"WAREHOUSE_KEY": "${{ secrets.WAREHOUSE_KEY }}"}, found (nothing)
Result: 4 problem(s).
```

1. Which steps can read the secret in the start file? Which of them needs it?
2. Which of its two `echo` lines would show the value in the log?
3. Repair the file, with the last step of the example. Then bring it to `main` by a pull request, press "Run workflow" and predict the color before you create any secret.
4. In Settings, Secrets and variables, Actions, create `WAREHOUSE_KEY` with an invented value, and run again.

Compare with the [answer](../answers/README.md#secrets).

## Summary

Store the key as a secret, give it by `env` to one step, and check that it is not empty. Masking helps with accidents and stops nobody who runs code in that step. A key that leaked must be replaced.

## Navigation

[Guide](../../../README.md) · [Previous: Token Permissions](../token-permissions/README.md) · [Next: Script Injection](../script-injection/README.md)
