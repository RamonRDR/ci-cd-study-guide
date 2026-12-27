# M02: Answers

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Variables and Contexts

Part one, as act printed it:

```text
1: test.db 9000
2: main.db 8090
3: late.db 8090
```

- Line 1: the command changed `STOCKLINE_DB` only inside its own shell, and the port of the step wins over the one of the job.
- Line 2: a new shell starts, so the change of step One is gone. The new value in `GITHUB_ENV` does not serve the step that writes it.
- Line 3: `late.db` arrived. `BRNCH` does not exist, so nothing is printed after the port, and the step is green.

Part two:

1. `env` of that step. No other step can use it by mistake.
2. A variable of the repository, read with `vars`. The change is made on the page, without a commit.
3. Also `vars`. The `if` of a job cannot read `env`, and actionlint says so: "context "env" is not allowed here".

[Back to the lesson](../variables-and-contexts/README.md)

## Expressions and Conditions

With act, a push to `main` and `SHOW_VERSION` equal to `false`, the start file did the opposite of what the team wants in all three:

- "Show the version" ran. The text `false` is not empty, so it counts as true. Compare it: `vars.SHOW_VERSION == 'true'`.
- "Greet the pull request" ran on a push. Only the event name was inside the marks, so the condition became the text `push == 'pull_request'`. This is the only error that actionlint finds.
- "Announce main" did not run. `github.ref` has the full name, `refs/heads/main`.

The run was green, so nothing would warn the team. With the [repaired file](../../../practice/m02/expressions-and-conditions/answer/checks.yml), only "Announce main" ran on the push; on a pull request with `SHOW_VERSION` equal to `true`, only the other two ran.

[Back to the lesson](../expressions-and-conditions/README.md)

## Step and Job Outputs

With act, the start file printed this, and both jobs were green:

```text
Stockline has  tests
```

- Move 1 is broken twice: the step has no `id`, and the line only goes to the log. Add `id: tests` and `>> "$GITHUB_OUTPUT"`.
- Move 3 is missing. Without `needs: count`, the two jobs start together, and `report` cannot see the other one.
- Move 4 reads the wrong place. `steps` contains only the steps of `report`; the value of another job is in `needs.count.outputs.total`.

Only move 2 was right. With the [repaired file](../../../practice/m02/step-and-job-outputs/answer/count.yml), act printed "Stockline has 9 tests". actionlint also finds the two readings that lead nowhere, but not the missing `>>`: for it, a command is only text.

[Back to the lesson](../step-and-job-outputs/README.md)

## Job Dependencies

These results come from three runs with act:

| Case | package | smoke | notify | Whole run |
|---|---|---|---|---|
| 1 | success | success | skipped | success |
| 2 | skipped | skipped | success | failure |
| 3 | skipped | skipped | skipped | success |

- In case 2, `notify` does not need `lint` directly, and it runs all the same: `failure()` looks at every job before it in the chain.
- In case 3, nobody is warned. Skipped is not failed, so `failure()` is false and the run is green.

If the absence of the package matters, `notify` can ask for it: `${{ !cancelled() && needs.package.result != 'success' }}`.

[Back to the lesson](../job-dependencies/README.md)

## Matrix Builds

1. Five jobs. act created five, and all of them were green.
2. Only one: Ubuntu with Python 3.12, five times. `runs-on` and `python-version` had fixed values, so the matrix changed nothing but the number of jobs.

The item of `include` had only `python: "3.14"`. It cannot join the existing combinations, because it would replace their Python version, so it becomes a combination of its own, without `os`. While `runs-on` was fixed, nobody noticed. With `runs-on: ${{ matrix.os }}`, that job would ask for a runner with an empty name. It needs `os: ubuntu-latest`.

The repaired file is [here](../../../practice/m02/matrix-builds/answer/matrix.yml). With act, only its combinations with Python 3.12 were run. A quick way to find this problem in your own project: open one job and look for the version in the log, instead of trusting its name.

[Back to the lesson](../matrix-builds/README.md)

## Timeouts and Failures

Part one. act printed only "two", and the job ended red.

- "one" does not appear: the failure of `Optional` was allowed, so at that moment nothing has failed for `failure()`.
- "two" appears: `outcome` keeps the real result.
- "three" does not appear: `conclusion` is `success`.
- "four" does not appear: `Required` failed without permission, and the default is to stop.

Part two. 12 is twice the slowest normal run. With 4, a slow network makes a good change fail. With 120, a stuck job holds the team for two hours before anyone sees a red check.

Part three. The tests and the build must stop it: without them there is nothing safe to deliver. The spelling check can start as a warning, with a condition and a date to become mandatory.

[Back to the lesson](../timeouts-and-failures/README.md)

## Concurrency

1. The run of pull request 7 is cancelled, although it has nothing to do with number 8. Its author sees a check that did not finish.
2. The deployment is interrupted in the middle by a pull request that only wanted to run tests. This is the most serious problem of the file.

The [repaired file](../../../practice/m02/concurrency/answer/delivery.yml) has a group for each pull request, a group for each run on `main` and one group for the deployments. With it, the three runs of `main` test in parallel. The first deployment starts, the second waits, and the third takes the place of the second. So two deployments run, the first and the last, if the tests take about the same time.

That is usually what you want, because the last version contains the changes of the second. If each version must be deployed, for example to apply its own step, use `queue: max` in place of `cancel-in-progress: false`. This answer comes from the documented rules, not from a run.

[Back to the lesson](../concurrency/README.md)

## Status Functions and Cleanup

None of the three. To see it, a copy of each file asked for `/healthz`, an address that does not exist. In act, the last line of the start file was the error of `curl`:

```text
curl: (22) The requested URL returned error: 404
```

The API also stayed alive in the background and kept the port busy for the next program. On a runner of GitHub, the machine is discarded and the problem goes with it. On your own machine, or with something created outside the runner, it stays.

With the [repaired file](../../../practice/m02/status-functions-and-cleanup/answer/smoke.yml), the three steps started and the job was still red. The API stopped. The upload itself could not be completed in act. Run on a Linux machine, the same request leaves this line in `server.log`, which explains the failure:

```text
127.0.0.1 "GET /healthz HTTP/1.1" 404 -
```

- "Explain the failure" had a correct question and no `failure()`, so the hidden `success()` stopped it.
- "Keep the log" had no condition, so it kept the log only when nobody needed it.
- "Stop the API" ran only after success, and `|| true` would hide a cleanup that does not work.
- `steps.start.outcome == 'success'` avoids a second error: if the code never arrived, the API never started and `server.pid` does not exist.

[Back to the lesson](../status-functions-and-cleanup/README.md)
