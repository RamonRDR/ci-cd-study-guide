# Pipeline with PostgreSQL

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

Test the API against a disposable database, with a cache and required checks.

**Level:** Mid-level · **Time:** 3-4 hours · **Before:** [A Faster Pipeline](../../modules/m03/a-faster-pipeline/README.md)

## Context

The stock of the repair shop now lives in PostgreSQL, with two years of movements. Last month a change renamed a column. Every test passed, because each test creates an empty database with the new code. In production the table already existed, with the old name, and the API stopped.

A colleague answered with `database.yml`: a job called `old-data` and another called `upgrade`. It has been green ever since. You are asked to review it before the team makes it required.

## Requirements

1. `tests` runs the PostgreSQL tests on a disposable database.
2. `old-data` runs the code that is already accepted, not the proposal: in a pull request, the target branch; in a push to `main`, the commit that was there before. It records three movements and keeps the content of the database in a file.
3. `upgrade` puts that file in another empty database. An error of SQL must stop the step. Then the code of the proposal reads the old stock, compares it and records one more movement.
4. If there is no file to send, the job that had to make it is red. The file is kept for one day.
5. Every job that installs packages uses exact packages and a cache, and every image has a tag and a digest.
6. `database` is the only name that the ruleset will require. It is green only when the three jobs are a success. A job that did not run is not a success.

## Start

Read [database.yml](../../practice/m09/pipeline-with-postgresql/start/database.yml) and answer in writing: which code writes the "old" data in a pull request? What does `database` say when `old-data` fails?

Three things here are new. `${{ job.services.db.id }}` is the container of the service `db`, so a step can run `pg_dump` or `psql` inside it, with the same version as the server. By default, `psql` continues after an error and ends with zero; its variable `ON_ERROR_STOP` changes that, and the option `--set` gives it a value. And `actions/download-artifact` brings a file that another job sent: here it needs only the name, and [Sharing Artifacts Between Jobs](../../modules/m05/sharing-artifacts/README.md) tells the rest.

Keep the jobs and the order of their steps. The file goes in `.github/workflows/database.yml` of your practice repository, beside `tests.yml`. Then rename the column `change` to `units` in the four places of SQL of `app/stock.py`, on a branch that you will not merge, and look at which job notices.

## What the checker sees

```bash
python practice/check.py m09/pipeline-with-postgresql
```

It reads the versions, the cache, the conditions, the dependencies and the commands. The start gives 9 problems, and none of them turns the run red today.

It does not know if three movements represent your real data, and it cannot see if `database` is required in the ruleset. Passing it does not prove that a workflow is secure.

## Rubric

| Criterion | Needs work | Good | Excellent |
|---|---|---|---|
| Old data | The proposal writes and reads it | The accepted code writes it, in both events | Shows the renamed column stopped by `upgrade` |
| Failures that hide | An error of SQL or a missing file passes | Each one stops its own step | Each one was tried once and shown |
| Required check | Accepts a skipped job | Only three successes are green | Explains why a list of bad values is not enough |
| Time | Everything in one line, or no cache | Independent jobs in parallel, with a cache | Measured, and says what the extra jobs cost |

## Extensions

1. A change really needs the new name `units`. Which pull requests do you make, so that `upgrade` is green in each one?
2. Somebody proposes to use a copy of the production data, "to be more realistic". What do you answer?
3. `upgrade` proves that the new code reads old data. Which question about a rollback does it leave open?

Compare with the [solution](solution/README.md).

---

[Guide](../../README.md) · [Solution](solution/README.md) · [Previous: Broken Workflow Repair](../broken-workflow-repair/README.md) · [Next: Versioned Image](../versioned-image/README.md)
