# M08: Answers

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Reading a Failed Run

1. The first is the one of `curl`. The one of `cat` is a consequence: the file does not exist because `curl` received no answer.
2. No. `curl` only says that nobody listens on the port. With `&`, the shell starts the program in the background and ends with code 0 at once, so the step is green even if the program stops a moment later.
3. What the API wrote. It went to `server.txt`, and the file disappears with the machine. This step, after `curl`, shows it:

```yaml
      - name: Show what the API wrote
        if: failure()
        run: cat server.txt
```

With it, the same run had the line that proves the cause:

```text
[Start/api]   | sqlite3.OperationalError: unable to open database file
```

4. In Bash, `STOCKLINE_DB=data/stock.db python -m app.server`. In PowerShell, `$env:STOCKLINE_DB = "data/stock.db"` and then `python -m app.server`; remove the variable at the end with `Remove-Item Env:STOCKLINE_DB`. It stops with the same message, because SQLite creates the file but not the folder `data`. The correction is `mkdir -p data` before the API, in the same step. With it, act ended green and the summary had `{"version": "0.2.0"}`. Keep the new step: the next failure will need it.

[Back to the lesson](../reading-a-failed-run/README.md)

## Works Locally, Fails in CI

1. The version of Python and the time zone. The message has the next day, so the time zone explains it: 22:30 in Brasilia is 01:30 of the 27th in UTC. `fromtimestamp` without a zone uses the one of the machine. The version is a real difference, but it does not explain one day more.

2. Change only the zone. In the machine with Python 3.13, the first command passed and the second failed with the message of the pipeline:

```bash
TZ=America/Sao_Paulo python -m unittest discover -s tests -p test_day.py
TZ=UTC python -m unittest discover -s tests -p test_day.py
```

The version did not change and the result did, so the version is innocent.

3. The test would be green, and the program would still give another day on any server in UTC. The zone is a rule of the business, so it belongs in the code:

```python
from datetime import datetime, timedelta, timezone

BRASILIA = timezone(timedelta(hours=-3))


def day_of(moment):
    """Return the day of a movement, from its number of seconds."""
    return datetime.fromtimestamp(moment, BRASILIA).strftime("%Y-%m-%d")
```

With this function, the test passed with the zones of Brasilia, UTC and Tokyo. The fixed three hours are enough for this example. A program that needs other cities or old dates uses `zoneinfo`.

[Back to the lesson](../works-locally-fails-in-ci/README.md)

## Reruns and Flaky Checks

1. Red only when the three tries fail: one in eight. In the other cases the job is green, and nobody opens the log of a green job. This is a real one, with act:

```text
[Retry/test]   | AssertionError: 'NUT-M8' != 'BOLT-M8'
[Retry/test]   | FAILED (failures=1)
[Retry/test]   | Ran 10 tests in 1.140s
[Retry/test]   | OK
[Retry/test] 🏁  Job succeeded
```

The same loop also hides an error of the program that appears half of the time.

2. With the number of the run, a re-run repeats the same order, so the same failure comes back and the button cannot hide it. Another commit receives another order, so the problem still has a chance to appear. With `run_attempt`, every first attempt would use the order 1, and a new attempt would change exactly what caused the failure.

3. The two steps that replace the loop:

```yaml
      - name: Show that this is a repetition
        if: github.run_attempt > 1
        run: echo "::warning title=Attempt $GITHUB_RUN_ATTEMPT::The same commit failed before. Write the cause in the pull request."
      - name: Run the tests once
        env:
          PYTHONHASHSEED: ${{ github.run_number }}
        run: |
          echo "PYTHONHASHSEED=$PYTHONHASHSEED"
          python -W error -m unittest discover -s tests
```

We gave act the attempt 2 and the run number 7. The warning appeared, the log showed `PYTHONHASHSEED=7`, and the job failed, as on our machine. act has no button to run again, so what stays between attempts comes from the documentation. The repaired file is [here](../../../practice/m08/reruns-and-flaky-checks/answer/tests.yml). It makes the problem visible; the repair of the test is still `sorted`.

[Back to the lesson](../reruns-and-flaky-checks/README.md)

## Composite Actions

1. The one of the image, because the input arrives empty and `setup-python` receives no version. Nothing becomes red: `required: true` is only information. With `default: "3.12"`, a job that says nothing gets a known version.
2. An empty text. The output of a step stays inside the action until `outputs.checksum.value` carries it out. The declared name without a `value` promises something that never arrives.
3. In the job that uses it. `permissions` is not a key of `action.yml`, and the checker reports it. The steps of the action use the token of the job.

With the repaired action, a job in act received `c4caab74...` as the checksum. Without the `value`, it received an empty text and was still green. The repaired file is [here](../../../practice/m08/composite-actions/answer/action.yml).

[Back to the lesson](../composite-actions/README.md)

## Reusable Workflows

1. Yes. We wrote a test version of `warehouse-check.yml` that shows only the length of the two values, and ran it with act and invented secrets. First with `inherit`, then with the one name:

```text
[warehouse/Warehouse check/check]   | warehouse 16 other 14
[warehouse/Warehouse check/check]   | warehouse 16 other 0
```

The [documentation](https://docs.github.com/en/actions/how-tos/reuse-automations/reuse-workflows) says the same: an inherited secret can be used without being declared.

2. The one of `main`, because the caller asks for `@main`. Your change is not tested, and the result is about another file. With `./`, both come from the same commit.

3. It says 3.12, whatever happened. The variable never reaches the called file, and the job `report` repeats what someone typed. The output brings the version that was really installed; with the repaired file, act wrote `Checked with Python 3.12.3`.

Two more repairs: `contents: write` would be the ceiling of the called file, which only reads, and the time limit moves to the job inside `warehouse-check.yml`. The repaired file is [here](../../../practice/m08/reusable-workflows/answer/warehouse.yml). Its comment `zizmor: ignore` silences only the advice to use `$/`, which actionlint does not accept yet.

[Back to the lesson](../reusable-workflows/README.md)

## Usage and Cost

1. Branches: 200, because each commit starts one run by `push` and another by `pull_request`. `main`: 20. Schedule: 24 per day, 720. Total: 940.

2. Three Linux jobs of 1 minute and three Windows jobs of 2 minutes: 3 x 0.006 + 6 x 0.010 = $0.078.

| Origin | Start file | Repaired file |
|---|---|---|
| Branches | 200 runs, $15.60 | up to 100 runs, $7.80 |
| `main` | 20 runs, $1.56 | 20 runs, $1.56 |
| Schedule | 720 runs, $56.16 | 4 runs, $0.31 |
| Month | $73.32 | up to $9.67 |

The schedule was three quarters of the cost, and it tested the same commit again and again. The month now fits in the $12 of the free plan, with the same six combinations. `concurrency` saves a little more, which depends on how quickly people push.

3. Each run keeps 12 MB. The start file makes about 31 runs per day and keeps them for 90 days: about 34 GB. The repaired one makes about 4 per day and keeps them for 7 days: about 350 MB, so they fit, if nothing else uses the space.

The numbers are invented and the prices are the ones of December 2026. In your public repository, the bill is zero in both cases, but 720 useless runs still hide the useful ones. The repaired file is [here](../../../practice/m08/usage-and-cost/answer/compatibility.yml). It was not run on GitHub; its commands ran on a copy of Stockline.

[Back to the lesson](../usage-and-cost/README.md)

## Keeping a Pipeline Alive

The order that we suggest is 3, 2, 1, 4:

- **3, the schedule.** It is probably turned off since October, because more than 60 days passed without activity. No failure appears because nothing runs, and people believe that they are protected. Look at the date of the last run, turn it on in the Actions tab or with `gh workflow enable`, and start it by hand.
- **2, the action.** Node 20 is already gone. The announcement says that the runner uses Node 24 for JavaScript actions, so this one runs, if it runs, on a version that its author never tested. With no commit for three years, no update will come. Replace it with a command or with a maintained action.
- **1, the image.** It ends on April 17, 2027. The danger is that this job runs so little: the team may discover it on the day of an urgent release. Change the label in a pull request now, and test the same steps without publishing.
- **4, Python.** There is time until October 2028. Write the date, and let a weekly run test the next versions.

Items 2 and 1 can change places if a release is planned for this week. What matters is the reason that you wrote.

The last case is a planned interruption. The announcement lists March 23 and 30 and April 6 and 13, from 14:00 UTC to 00:00 UTC, as periods in which the jobs of this image fail, so that people notice. The night run was after the period. Its green means "not today", and on April 17 the job stops for good. Nobody has to investigate the code: change the image.

These dates were read in December 2026. Read the announcement again before you plan.

[Back to the lesson](../keeping-a-pipeline-alive/README.md)
