# Broken Workflow Repair

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

Find and fix every planted defect in a workflow.

**Level:** Junior · **Time:** 2-3 hours · **Before:** [Status Functions and Cleanup](../../modules/m02/status-functions-and-cleanup/README.md)

## Context

Every morning, the person at the counter of the repair shop looks at one table: did the tests pass, and does the API work? The workflow that writes it was changed by four people in one week. Now there is no table at all, and each person says that their own change was correct.

The file has 11 defects. Some stop the whole file, some hide others, and some leave everything green. These are three real logs of act, shortened. The first comes from the file as it is:

```text
Error: workflow is not valid. 'morning.yml': yaml: line 4: did not find expected ',' or ']'
```

The second one appeared after the three defects that stop the file were repaired:

```text
[Morning check/tests] 🏁  Job succeeded
[Morning check/api  ]   ✅  Success - Main Start the API
[Morning check/api  ]   | curl: (7) Failed to connect to 127.0.0.1 port 8097 after 0 ms: Couldn't connect to server
[Morning check/api  ]   ❌  Failure - Main Wait until it answers
[Morning check/api  ] 🏁  Job failed
```

For the third, two more were repaired, and somebody broke a rule of the stock on purpose:

```text
[Morning check/tests]   | FAILED (failures=3)
[Morning check/tests]   ✅  Success - Main Run the tests
[Morning check/tests] 🏁  Job succeeded
```

## Requirements

1. The three jobs run in every pull request and in every push to `main`.
2. `tests` is red when a test fails, and gives the version of the code to the next job.
3. `api` starts Stockline on port 8097, compares the version, records two movements and compares the stock. It shows the log of the API only after a failure, and always stops the API.
4. `report` always writes the table, and is green only when both jobs are a success.
5. Repair, do not rewrite: keep the jobs, the steps and their order, so that a reviewer can read a small diff.
6. Keep a diary with one line per defect: the evidence, the cause, the repair, and what became visible after it.

## Start

Open [morning.yml](../../practice/m09/broken-workflow-repair/start/morning.yml). Read it once from top to bottom and mark what you suspect, without the checker. Then repair in the order of a real case: first what stops the file, then the first red step, and last the steps that are green for the wrong reason.

The repaired file goes in `.github/workflows/morning.yml` of your practice repository, by pull request. To find the last group, break Stockline on a branch and see which jobs notice.

## What the checker sees

```bash
python practice/check.py m09/broken-workflow-repair
```

```text
Checking practice/m09/broken-workflow-repair/start/morning.yml
problem: line 5: this list is not supported: [main
Result: 1 problem(s).
```

One problem, not 11: a file that cannot be read has no jobs to check. After you repair that line, the checker gives the rest, and a number that grows is progress. It accepts one repair for each defect, the simplest one. It does not read your diary, and passing it does not prove that a workflow is secure.

## Rubric

| Criterion | Needs work | Good | Excellent |
|---|---|---|---|
| Reading before the tool | Started with the checker | Found at least five defects alone | Found the ones that leave the run green |
| Order | Repaired from top to bottom | Followed the evidence, one group at a time | Says which defect hid which |
| Size of the repair | Rewrote jobs or removed a check | One small change per defect | Each change has its reason in the pull request |
| Proof | A green run | A green run, and a red one with Stockline broken | A red example for the tests, the API and the table |

## Extensions

1. Which of the 11 would actionlint find, and which ones would nobody find by reading only the color of the run?
2. Four people changed the file in one week. Propose one rule for the team that would have stopped most of this, and say what it costs.

Compare with the [solution](solution/README.md).

---

[Guide](../../README.md) · [Solution](solution/README.md) · [Previous: Two-System Matrix](../two-system-matrix/README.md) · [Next: Pipeline with PostgreSQL](../pipeline-with-postgresql/README.md)
