# A Faster Pipeline

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Measure where a pipeline spends time and shorten it without removing a check

## Prerequisites

[Required Checks](../required-checks/README.md), with the job `result` in `tests.yml`.

## Concepts

A slow pipeline changes how people work: they join larger changes and stop waiting for the answer. But guessing what is slow wastes effort. Measure first, in this order:

1. **The run:** which job ends last? The page of the run shows [the time of each job](https://docs.github.com/en/actions/how-tos/monitor-workflows/view-job-execution-time).
2. **The job:** which step takes the most time? Often it is the preparation, not the tests.
3. **The step:** which test? In Python 3.12, `unittest` answers with `--durations`.

People wait for the longest path, not for the sum. Jobs without `needs` run at the same time, so three independent jobs take the time of the slowest one. Use `needs` only when a job uses the result of another.

Splitting has a cost. Each job prepares its own machine again, and GitHub [rounds the minutes of each job up](https://docs.github.com/en/billing/reference/actions-runner-pricing) when it charges a private repository. Ten jobs of five seconds are not a good trade.

## Examples

The same three jobs of Stockline were run with act in two forms. In the first, `test` had `needs: lint` and `postgres` had `needs: test`. In the second, none of the three had `needs`. The job `result` came last in both.

To see the slowest tests on your machine:

```bash
python -m unittest discover -s tests --durations 3
```

## Expected results

Time from the start to the end of the run, twice for each form:

```text
one after the other: 16.8 s and 16.9 s
at the same time:     9.5 s and 9.2 s
```

The checks are the same, and the wait is a little more than half. These numbers come from one Linux machine that already had the images. On GitHub each job also waits for its runner, so measure your own runs.

The command of the tests shows, shortened:

```text
Slowest test durations
0.512s     test_flow (test_server.ServerTests.test_flow)
0.508s     test_errors (test_server.ServerTests.test_errors)
0.026s     test_simultaneous_withdrawals_never_go_below_zero
Ran 9 tests in 1.058s
```

## Common errors

Measuring only once: a single run can be slow by chance. Making a fast step faster: half of 0.1 second changes nothing. Joining everything in one job to save machines: the first failure then hides the others, because the next steps do not run.

## Safety

Some time is there for a reason. Do not cut the hashes of the packages, the health check of the database, the time limit or a slow test that protects an important rule. If a test is slow, make it fast or run it in another job, but keep it required.

## Guided activity

Part one. Two tests take half a second each, and both stop a server at the end. In `tests/test_server.py`, the server is started by this line:

```python
thread = threading.Thread(target=self.server.serve_forever)
```

By default, `serve_forever` looks every 0.5 seconds if it was asked to stop. Its first argument changes that interval. Make the two tests faster without removing any check, and measure before and after.

Part two. `practice/m03/a-faster-pipeline/start/tests.yml` received a "speed improvement". In the folder of the guide:

```bash
python practice/check.py m03/a-faster-pipeline
```

```text
Checking practice/m03/a-faster-pipeline/start/tests.yml
problem: missing command: python -W error -m unittest discover -s tests
problem: jobs.test.needs: expected (nothing), found lint
problem: jobs.postgres.needs: expected (nothing), found test
problem: jobs.lint.steps.1.with.cache: expected pip, found (nothing)
Result: 4 problem(s).
```

Say which problem removed a check and which ones only cost time. Repair the file and compare with the [answer](../answers/README.md#a-faster-pipeline).

## Summary

Measure the run, the job and the step. Run independent jobs at the same time, fix the slow part, and count the tests before and after: a pipeline that checks less is not a faster pipeline.

## Navigation

[Guide](../../../README.md) · [Previous: Required Checks](../required-checks/README.md)
