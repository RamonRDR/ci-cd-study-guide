# What a Pipeline Can Reach

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

List what an attacker gains by controlling each part of a pipeline

## Prerequisites

[A Faster Pipeline](../../m03/a-faster-pipeline/README.md), with the workflow `tests.yml` on the branch `main`.

## Concepts

A pipeline runs code by itself, many times a day, with access that a visitor of the repository does not have. That makes it a target. Before any protection, make a map: what can this pipeline reach, and who can change each part?

| Part | Who can change or receive it | What an attacker gains |
|---|---|---|
| Code and tests | The author of a pull request | Commands that run in the job |
| Workflow file | Who can write to a branch, or propose a change | A choice of events, permissions and secrets |
| Actions and packages | Their owners, outside your team | The same access as your own steps |
| `GITHUB_TOKEN` | Every action of the job, and every step that receives it | Whatever `permissions` allows in this repository |
| Secrets | The steps that receive them | Access to another system, until someone changes the key |
| Cache and artifacts | The runs that save them | A file that a later job trusts |

Two borders help you. Each job on a machine of GitHub starts on a new machine, so what it breaks disappears with it. Inside one job there is no border: all the steps share the same disk and the same user.

## Examples

See the missing border with a harmless change. These steps come after the checkout of a job. The first one plays the part of a tool that changes a file which is not its own:

```yaml
      - name: A tool changes a file
        run: echo '__version__ = "9.9.9"' > app/__init__.py
      - name: Another step uses it
        run: python -m app.server --version
```

A second job, with `needs` on the first, brings the code again and runs only the last command.

## Expected results

Both jobs were run with act. This is the answer of the first one, and then of the second:

```text
stockline 9.9.9
```

```text
stockline 0.2.0
```

Everything is green, and the first job worked with a file that nobody reviewed. The second job is not affected. It would be if the first one had passed the file on, as an artifact or a cache.

## Common errors

Thinking only about secrets: a job without any secret can still change what you publish. Thinking that a small project is not interesting: many attacks are automatic and do not choose. Protecting everything equally: start with the job that can write or publish.

## Safety

Put work that runs code from other people, such as tests, in one job, and work that writes or publishes in another. Then an error in the first does not have the power of the second. The [security page](https://docs.github.com/en/actions/reference/security/secure-use) of GitHub is the reference for this module.

## Guided activity

Open your `tests.yml`, with the jobs `lint`, `test`, `postgres` and `result`. Imagine each situation below. Write three things: which part of the map changed, what the attacker can reach in your repository today, and one thing that limits the damage.

1. A new version of a package that `lint` installs contains bad code.
2. A stranger opens a pull request whose test reads all the variables of the machine.
3. Someone obtains the password of a collaborator who can write to branches.
4. The owner of an action moves its tag to other code.

Which of the four becomes much worse on the day when this workflow also publishes a package? Compare with the [answer](../answers/README.md#what-a-pipeline-can-reach).

## Summary

List what the pipeline reaches and who can change each part. Steps of the same job trust each other completely, so the job is the unit that you protect. Separate the jobs that only check from those that write.

## Navigation

[Guide](../../../README.md) · [Next: Token Permissions](../token-permissions/README.md)
