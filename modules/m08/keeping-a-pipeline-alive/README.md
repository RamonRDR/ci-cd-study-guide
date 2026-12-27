# Keeping a Pipeline Alive

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Prepare for changes of runner, action and platform before they break the pipeline

## Prerequisites

[Usage and Cost](../usage-and-cost/README.md), and the `dependabot.yml` of [Updating Dependencies](../../m04/updating-dependencies/README.md).

## Concepts

A pipeline that nobody touches can still break, because it stands on things that belong to others. They almost always warn first. The problem is that nobody is reading.

| What moves | What happened or will happen |
|---|---|
| A label such as `ubuntu-latest` | It goes to the new image [over one or two months](https://github.com/actions/runner-images), so two runs of the same day can differ |
| A fixed image, such as `ubuntu-22.04` | It [ends on April 17, 2027](https://github.com/actions/runner-images/issues/14254). Before that, its jobs fail on purpose for some hours on announced days |
| The program that runs the actions | Node 20 [left the runners on September 23, 2026](https://github.blog/changelog/2026-09-23-node-20-is-no-longer-available-in-github-actions). Actions made for it need a version for Node 24 |
| Your language | Python 3.12 receives security fixes [until October 2028](https://devguide.python.org/versions/) |
| A quiet public repository | After 60 days without activity, GitHub [turns off its schedules](https://docs.github.com/en/actions/how-tos/manage-workflow-runs/disable-and-enable-workflows) |

Pinning does not avoid this. An action pinned by SHA has the same bytes, but the runner under it changes. Pinning chooses when you change; it does not free you from changing.

## Examples

First know what you depend on. In `stockline-practice`, this lists every action, image and version of the workflows. In Bash:

```bash
grep -rhoE "(uses|runs-on|python-version|image): .*" .github | sort | uniq -c
```

In PowerShell:

```powershell
Get-ChildItem .github -Recurse -Include *.yml | Select-String "(uses|runs-on|python-version|image): .*" | ForEach-Object { $_.Matches.Value } | Group-Object -CaseSensitive | Sort-Object Name | Format-Table Count, Name -Wrap
```

Then write a page in the repository, for example `docs/pipeline.md`, with one line for each thing: what it is, who looks at it, where the news appears and the next date.

## Expected results

With only the `tests.yml` of [A Faster Pipeline](../../m03/a-faster-pipeline/README.md), on a Linux machine, with the long numbers shortened. Your list is longer:

```text
      1 image: postgres:17-alpine@sha256:84962f84...
      3 python-version: "3.12"
      4 runs-on: ubuntu-latest
      3 uses: actions/checkout@3d3c42e5... # v7.0.1
      3 uses: actions/setup-python@6d4fd22b... # v7.1.0
```

Five things to watch, and the `dependabot.yml` of this guide asks only for actions and packages of Python. The other three need a person or a test. A small calendar is enough:

| When | What |
|---|---|
| Each week | Review the updates of Dependabot and the result of `next-python.yml` |
| Each month | Read the warnings of a green run and the [news of Actions](https://blog.github.com/changelog/?label=actions) |
| Every three months | Check the dates of the page, and that each owner is still in the team |

## Common errors

Reading only red runs: the notice that something will end appears in green ones. Fixing `ubuntu-24.04` to "solve" a problem of the new image, without a date to leave: the problem returns when that image ends. Writing "the team" as the owner: nobody opens the page.

## Safety

Near a date, someone will find a variable or a setting that keeps the old version working. It buys days, and it usually keeps a version without security fixes. The one of Node 20 had "unsecure" in its name, and it stopped working on the day of the removal. If you use one, write the date to remove it in the same commit.

## Guided activity

Today is December 27, 2026, and you receive the pipeline of another team. This is what you find:

1. A release job uses `runs-on: ubuntu-22.04`. It runs only when there is a tag, about twice a year.
2. An action pinned by SHA has `using: node20` in its `action.yml`. Its repository has had no commit for three years.
3. A weekly security check, by `schedule`, in a public repository whose last commit was in August. The Actions tab shows no failure.
4. The tests use Python 3.12.

For each one, say what is happening now or on which date it will break, and the next step. Then put the four in the order in which you would work.

One more case: it is March 30, 2027, at 15:00 UTC. A job on `ubuntu-22.04` fails before its first step. After 00:00 UTC, someone runs it again and it is green. What happened, and what does the green mean? The announcement of the image, in the table above, has the days. Compare with the [answer](../answers/README.md#keeping-a-pipeline-alive).

## Summary

List what the pipeline depends on, give each item an owner, a source of news and a date, and test the next version before it is mandatory. The notice almost always exists; the work is to have someone who reads it.

## Navigation

[Guide](../../../README.md) · [Previous: Usage and Cost](../usage-and-cost/README.md)
