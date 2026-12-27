# M07: Answers

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## What a Deployment Changes

Part one:

1. A release only. Nothing changes for who uses production.
2. A deployment only. The image changes. The configuration may need to change too, and the data written by 0.2.1 stays.
3. Neither. An image became easier to find. It would be a surprise deployment if a server used `:main` and restarted today.
4. A deployment, and the release may have happened before. The image and the data change. A later lesson shows why the column makes the way back harder.

Part two. On 8095, the same version and the same 10 bolts: the container is a new one, and the volume is the same. On 8090, nobody answers:

```text
{"version": "0.2.0"}
{"BOLT-M8": 10}
curl: (7) Failed to connect to 127.0.0.1 port 8090 after 0 ms: Couldn't connect to server
```

No code changed, no release happened, and still every client with the old address stopped working. A deployment of configuration deserves the same care as one of code.

[Back to the lesson](../what-a-deployment-changes/README.md)

## Environments and Approval

1. Nobody asks. `prod` is not `production`, so GitHub creates a third environment, empty and without rules. In Settings you find it beside the other two. The file looks protected, and that is worse than a file with no `environment`.
2. `This job works with the  warehouse`. Without `environment`, the job does not receive the variables of the environment, and a name that does not exist is an empty text. The job `production` has the same problem, because `prod` has no variables.
3. By the documentation, both environments accept only `main`, so `staging` is refused and `production` does not start. A person with write access can change the workflow on a branch, but not the rules in Settings.

The missing `needs` lets production ask for approval before staging finishes. `cancel-in-progress: true` cuts a deployment that is halfway. After an approval, a job can still wait for its concurrency group, and a newer one can take its place, as you saw in [Concurrency](../../m02/concurrency/README.md). The documentation does not say whether a job that waits for an approval already holds the group, so do not build a plan on it. The repaired file is [here](../../../practice/m07/environments-and-approval/answer/approval.yml). Delete `approval.yml` from your repository by pull request, and keep the two environments.

[Back to the lesson](../environments-and-approval/README.md)

## Deploying to Staging

1. The first run publishes and moves `main`. Before its staging starts, the second run also publishes and moves `main`. Now `:main` is the second image, and the first run tests it. Its page shows the first commit in green. The label `revision` in the summary tells the truth, but only to someone who compares.
2. "Record what is running", at the line of `curl`: the step asks before the program listens. On a fast day the same file is green. An image that never becomes healthy gives the same message as one that is only slow.
3. In the page Deployments, because the job has no `environment`. For the same reason, the rule that accepts only `main` is not asked.

The file also gives the job permission to write packages, which it never needs, and forgets the container after a failure. The repaired file is [here](../../../practice/m07/deploying-to-staging/answer/image.yml).

[Back to the lesson](../deploying-to-staging/README.md)

## Checks After Deployment

1. The second question. The service is good, and it is not the one that you wanted:

```text
ok  healthy
deployment refused: expected version 0.2.1, found {'version': '0.2.0'}
```

2. The first one. In fact, Compose already stops before, with code 1, because the program ended. The step of the check would not even run in the pipeline:

```text
container stockline-api-1 exited (1)
deployment refused: not healthy after 5 seconds: <urlopen error [Errno 111] Connection refused>
```

The text after "5 seconds" depends on your system.

3. None. We built this image, and the check said "The deployment works." It looks at the quantities that `/movements` returns, and never asks `/stock`. The missing question is: after the movement of one unit, does `/stock` show `DEPLOY-CHECK` with that unit?

Do not add every question that you can imagine. A check after a deployment must end in seconds, because people wait for it to decide whether to go back. An error in one answer is the work of the tests; this check is for what only the running service can show.

[Back to the lesson](../checks-after-deployment/README.md)

## Rolling Back

Part one. The bad version is healthy, and it even answers the right quantity, 15, because it calculates before it writes. The check finds the lie:

```text
{"sku": "BOLT-M8", "quantity": 15}
ok  healthy
ok  version 0.2.1
deployment refused: the two movements gave the quantities [1, 1]
```

After the rollback the service works, and the stock is still wrong:

```text
The deployment works.
{"BOLT-M8": 20, "DEPLOY-CHECK": 0}
```

There are 15 bolts on the shelf. The bad version wrote 10 for a delivery of 5, and the volume kept it. Correct it with a new movement of -5, which leaves a trace, and not by editing the table. In a real case you first find every movement recorded between the two deployments. That is one more reason to write down the time of each one.

The tests of Stockline also find this error, with 4 failures. You built the image by hand, without them, and that is how such a version arrives.

Part two:

- The input goes straight into the command and nobody checks its form. A digest with a missing character is discovered only later, when the download fails. A text with quotes becomes part of the script.
- Without `environment`, anyone with write access changes production with no approval. An emergency door without a lock is used every day.
- With the group `rollback`, a deployment that is still running can finish after the rollback and put the bad version back.
- Without the check, the run is green when the container starts, even if you copied the digest of the bad version.

The repaired file is [here](../../../practice/m07/rolling-back/answer/rollback.yml).

[Back to the lesson](../rolling-back/README.md)

## Database Changes

1. Everything that names the old column stops, even 0.4.0, which only writes it:

```text
contract  error  error  error  ok
```

2. After `migrate`, to 0.3.0 without any care: it writes both columns. Also to 0.2.0, but its new rows leave `units` empty, so fill again before 0.4.0 returns. After `contract`, to none. The only way is forward, with a corrected 0.5.1, or a backup and the loss of what came after it.
3. `change INTEGER NOT NULL`. Version 0.5.0 no longer writes `change`, and the table refuses a row without it: `NOT NULL constraint failed: movements.change`.
4. Let the old column be empty. In PostgreSQL it is one command, which we ran on a disposable database; the insertion that failed before it worked after it:

```sql
ALTER TABLE movements ALTER COLUMN change DROP NOT NULL;
```

Then 0.4.0 and 0.5.0 work together, and you remove the column when 0.5.0 has proved itself. Until then you can return to 0.4.0, but the rows of 0.5.0 have no `change`, so not to 0.3.0. SQLite accepts the same command only [since version 3.53](https://www.sqlite.org/releaselog/3_53_0.html), of 2026: it worked on 3.55 and gave a syntax error in the Python 3.12 image of Stockline. In an older one, the table must be copied to a new one, or the service stops for a moment while the column is removed. With one small server, a short and announced stop may be the simplest honest plan.

[Back to the lesson](../database-changes/README.md)

## Deployment Strategies

Part one. Green does not know the bolts:

```text
{"BOLT-M8": 10}
{"DEPLOY-CHECK": 0}
```

The first line is blue and the second is green, which has only the trace of the check. Each project has its own volume, so after the switch the stock seems to have disappeared. The data must be outside the two copies, for example in one PostgreSQL that both use. Then both versions must understand the same tables.

Part two. Other answers can be good if the reasons are:

1. Recreate, after 18. Nobody is there during the stop, and it costs nothing. The way back is to recreate with the previous digest.
2. Rolling. The copies already exist, and there is no stop. The way back is slow, but each change is small. Blue-green also works, if the shop accepts to pay for twelve copies during the change.
3. Canary, because the doubt is about people, and no test answers that. It needs a number decided before, for example the orders per hour, and who decides to stop.
4. None of the four solves it. With any strategy that has two versions together, the old one breaks, and with recreation you cannot go back. First divide the change in steps, as in the previous lesson. Then any of them works.

[Back to the lesson](../deployment-strategies/README.md)

## Urgent Fixes

Part one:

1. Only `stock.txt`. The screen is not in this branch, because it started from production. The diff has one file:

```text
 stock.txt | 2 +-
 1 file changed, 1 insertion(+), 1 deletion(-)
```

2. `main` still has `limit = 100`, so the next normal deployment would bring the error back. After the merge, `main` has the two files, the unfinished screen and `limit = 1000`.

Part two. The option skips the tests and the check of staging. Here with act, the 9 tests took about one second and the check less than one. The team gave away both proofs for almost nothing. In a project where the tests take an hour, make them faster on a calm day.

Production no longer waits for staging, and that saves the most, about the time of one deployment. It is also the only rehearsal of the image. Without `environment`, there is no approval at all.

The missing `if` of `publish` is the open door. A manual run on any branch, or a pull request from a branch of the same repository, publishes and goes on to production. The other missing `if` moves the tag `main` to an image that did not come from `main`. The repaired file is [here](../../../practice/m07/urgent-fixes/answer/image.yml), and it is also the complete `image.yml` of this module.

[Back to the lesson](../urgent-fixes/README.md)
