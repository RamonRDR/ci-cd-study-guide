# Controlled Deployment

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

Deliver one artifact to staging and production with approval, checks and a tested rollback.

**Level:** Senior · **Time:** 4-6 hours · **Before:** [Urgent Fixes](../../modules/m07/urgent-fixes/README.md)

## Context

On a Friday at 18:00 someone deployed version 0.2.1. The container was healthy and answered the right version. On Saturday morning the shop could not sell its last bolt: every withdrawal of the last unit was refused. The rollback button existed, but nobody had ever pressed it. It failed too, and Saturday was lost.

You receive the two workflows of that weekend. Your deployment must refuse a strange request, try the new version and the way back before production, and return by itself when production is not good. The button must work for a tired person at night.

## Requirements

1. `request` accepts only a complete digest, `sha256:` and 64 characters from 0 to 9 or a to f, and a version of three numbers. It refuses everything else before any other job starts.
2. `staging` starts the version of today, records a delivery of 10 bolts, puts the new version and checks it from outside.
3. `staging` then really goes back to the version of today, checks that one too, and proves that the 10 bolts are still there. The number counts, not only the name.
4. `production` waits for `staging` and for the approval of a person. Two runs, of any workflow, never change production at the same time.
5. If anything fails after the new version was touched, `production` goes back by itself, checks the old version and stays red. The summary says what is really running.
6. The rollback button asks only for a reason. The image comes from the settings, with a digest, and a value without one is refused in the first step. The reason is text from outside.

## Start

Read [deploy.yml](../../practice/m09/controlled-deployment/start/deploy.yml) and [rollback.yml](../../practice/m09/controlled-deployment/start/rollback.yml). `rollback.yml` is vulnerable on purpose: whoever writes the reason can run a command in the job. Repair the two files here first. Only then they go in `.github/workflows/` of your practice repository, with these same names. If the lessons of module 7 left files with other names that also change production, turn them off in the Actions page while you do this project.

The two environments need variables. `CURRENT_IMAGE` and `CURRENT_VERSION` go in `staging` and `production`; `PREVIOUS_IMAGE` and `PREVIOUS_VERSION` only in `production`. An image is written as `ghcr.io/owner/repository@sha256:...`. As in module 7, the machine of the job plays the server, and it disappears at the end.

Keep the steps of `deploy.yml` and their order. In `rollback.yml`, add one step at the start. Then build the bad version of that Friday on your computer, as `stockline:bad`: write `0.2.1` in `app/__init__.py`, and change `if quantity < 0:` to `if quantity <= 0:` in `app/stock.py`. Never commit it. Write first which step of `production` will stop it, and then play those steps by hand with Compose. On GitHub, run a good digest with a version that it does not have.

## What the checker sees

```bash
python practice/check.py m09/controlled-deployment
```

It reads the two files together: the form of the request, the way back, the groups, the environments and the condition of the return. The start gives 12 problems. It compares some commands letter by letter, so a different one can also be right: read what it expected and decide.

It cannot see if `production` has a reviewer, or if the variables exist and are true. An environment without a rule approves everybody. Passing the checker does not prove that a workflow is secure.

## Rubric

| Criterion | Needs work | Good | Excellent |
|---|---|---|---|
| Before production | Staging only starts the new version | It tries a real operation and the way back | A wrong version was stopped there, and the step was predicted |
| Return by itself | Only when the container does not start | After any failure of the new version, with a check | Measured in seconds, and the run stays red |
| Rollback button | Uses a name that moves, or asks for a digest | One sentence is enough, and the image is exact | Another person used it with only the README |
| One at a time | Each run or workflow has its own group | The two workflows share the group of production | Explains who waits when the two start together |
| Truth of the summary | Repeats what was asked | Says what is running, also after a failure | Another person can answer "what is running?" in a minute |

## Extensions

1. After a good deployment, a person must update the four variables. What happens in the next rollback if that person forgets? How do you notice?
2. A new version changes a table, and the old code cannot read it. Which step finds it, and what do you do with the deployment?
3. Should the approval come before or after staging? Defend your choice to a manager who wants fewer clicks.

Compare with the [solution](solution/README.md).

---

[Guide](../../README.md) · [Solution](solution/README.md) · [Previous: Tagged Release](../tagged-release/README.md) · [Next: Pipeline Security Review](../pipeline-security-review/README.md)
