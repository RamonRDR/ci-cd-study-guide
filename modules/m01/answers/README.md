# M01: Answers

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Anatomy of a Workflow

1. Always. They are steps of the same job.
2. Sometimes. The two jobs start together, and nothing decides which one is faster.
3. Never. `three` needs `one`, and B is part of `one`.
4. Sometimes. It is rare, because D waits for a whole job, but `two` can take long to receive a machine. Never depend on it.
5. Always, if a machine is available. `two` does not know that `one` exists.
6. Never. B does not run, `one` fails, and `three` is skipped.

One run with act gave the order A, C, B, D. Yours may be different in the position of C. When you finish, delete `order.yml`: it would run at each push.

[Back to the lesson](../anatomy-of-a-workflow/README.md)

## Events and Filters

1. `branches: [master]`. The repository has no branch with this name, so the filter of `push` never matches.
2. `paths` has only `app/**`. Add `tests/**` and the path of the workflow file.
3. `types: [opened]`. It replaces the default list, so `synchronize` is gone. Remove the line, and the default returns.

actionlint knows the language of the file, and each of these lines is valid. It does not know the name of your branch, your folders or your intention. The repaired file is [here](../../../practice/m01/events-and-filters/answer/tests.yml). Notice that `pull_request` has no `paths`: every pull request is tested, and the filter saves time only on `main`.

[Back to the lesson](../events-and-filters/README.md)

## Jobs and Runners

Part one. This is the output of a run with act, shortened:

```text
[Two machines/write]   | 10 units
[Two machines/write]   | NOTE is:
[Two machines/write]   Job succeeded
[Two machines/read ]   | cat: report.txt: No such file or directory
[Two machines/read ]   Job failed
```

The file stays on the disk of the first machine, so the second step reads it. The variable died with the shell of the first step. The job `read` has another machine, where the file never existed; `needs` gives the order, not the files.

The simplest repair is to move the step "Look from another job" to the end of `write` and delete `read`. If the work depends on the same files, it is usually one job. Artifacts can carry a file between jobs, and a later module uses them.

Part two:

1. `ubuntu-latest`. The version that matters is fixed, and the image stays supported without work.
2. `ubuntu-24.04`, with a note of why and a plan to leave it, because this image will also be retired.
3. `windows-latest`. Only Windows can prove it. Keep the other checks on Ubuntu.

[Back to the lesson](../jobs-and-runners/README.md)

## Steps and Shells

Both jobs are green, and both are wrong:

- **Ubuntu:** the tests come before `| tee result.txt`. `tee` copies the text to the screen and to a file, and it ends with zero. Without `pipefail`, only `tee` counts.
- **Windows:** `shell: cmd` does not stop at a line that fails. The version command comes last and works, so the step ends with zero. Removing `cmd` alone would give PowerShell, with the same result.

The block in `defaults` repairs Ubuntu. The Windows step has its own `shell`, and the most specific value wins, so you must also remove that line. Then both jobs use Bash with `pipefail`. The repaired file is [here](../../../practice/m01/steps-and-shells/answer/shells.yml).

The Ubuntu job of the answer ran with act and was green with correct tests. The Windows job was only read, because act has no Windows machine.

[Back to the lesson](../steps-and-shells/README.md)

## Using Actions

1. The one that the image has. The input is written `python_version`, with an underscore, so the action receives no version. In a run with act, it said:

```text
The `python-version` input is not set.  The version of Python currently in `PATH` will be used.
```

The step was still green. On the image of December 2026, that would be Python 3.14, not 3.12. actionlint does not find this error either, because it does not know the inputs of an action pinned by SHA.

2. The default of `persist-credentials` is `true`: it leaves the key configured for the Git commands of the next steps. This job only reads the code once, so it does not need that.

3. No. It is one line, it works on your machine, and an action would only add code to trust.

The repaired file is [here](../../../practice/m01/using-actions/answer/tests.yml). The third problem of the checker is the misspelled input: change the underscore to a hyphen.

[Back to the lesson](../using-actions/README.md)

## Manual and Scheduled Runs

The start file runs every day at 03:17 UTC, which is 00:17 in Brasilia. The comment in the file says another thing, and nobody checks comments. The five repairs:

- `cron: "17 6 * * 1"`: add three hours to reach UTC, and 1 in the last field is Monday.
- `type: choice` with `options`. As free text, someone could write `3,12` and discover it only in a red run. The versions need quotes.
- `inputs.python || '3.12'`: without it, the scheduled run gives an empty version, and the tests use the Python of the image.
- `REASON` in `env`, with `scheduled run` as the value when there is no input.
- `echo "Reason: $REASON"`: the text of a person arrives as data. Written directly inside `run`, it would become part of the script.

The repaired file is [here](../../../practice/m01/manual-and-scheduled-runs/answer/python-check.yml). With act, it showed `Reason: scheduled run` for the schedule. Only version 3.12 was tried.

[Back to the lesson](../manual-and-scheduled-runs/README.md)

## Summaries and Annotations

1 and 2. The step is green and the title is lost. This is the real output:

```text
::error::Wrong version
0
stockline 0.2.0
```

3. The three errors:

- The second `>` erased the title. Use `>>` in every line.
- `::error` does not fail the step. Add `exit 1`.
- The annotation has no file, no line and no found value.

```yaml
      - name: Check the version
        run: |
          version=$(python -m app.server --version)
          echo "### Stockline" >> "$GITHUB_STEP_SUMMARY"
          echo "Found: $version" >> "$GITHUB_STEP_SUMMARY"
          if [ "$version" != "stockline 9.9.9" ]; then
            echo "::error file=app/__init__.py,line=3,title=Wrong version::Expected stockline 9.9.9, found $version"
            exit 1
          fi
```

Now the same three commands show:

```text
::error file=app/__init__.py,line=3,title=Wrong version::Expected stockline 9.9.9, found stockline 0.2.0
1
### Stockline
Found: stockline 0.2.0
```

[Back to the lesson](../summaries-and-annotations/README.md)

## Reviewing a Workflow

1 and 3. The findings, in the order of the table:

- **Event:** there is no `pull_request`, and `push` has no branch. A pull request from a fork would not be tested before the merge.
- **Permissions:** `write-all` gives every permission to a job that only reads.
- **Versions:** `checkout@main` runs whatever is on that branch today. `3.x` means any Python 3. `ubuntu-22.04` loses support [on April 17, 2027](https://github.com/actions/runner-images/issues/14254).
- **Time limit:** no job has one.
- **Result:** the pipe hides a failing test, and the job `report` looks for a file that stayed on another machine.

The two errors of the result are easy to see in a run. A copy of the file, with only the versions corrected, ran with act on a Stockline that had a planted error. The output is shortened:

```text
[Stockline checks/test]   | FAILED (failures=1)
[Stockline checks/test]   Job succeeded
[Stockline checks/report]   | tail: cannot open 'result.txt' for reading: No such file or directory
[Stockline checks/report]   Job failed
```

The job with the broken test is green, and the one that is red gives a reason that has nothing to do with it. With the repaired file and the same planted error, the job `test` failed, as it should.

2. A good choice is `write-all` with `checkout@main`, the missing `pull_request` and the hidden failure. For example: "In the step `Run the tests`, the result of the tests is lost in the pipe, so a failing test gives a green check. Add `shell: bash` to the step. This should change before the merge." The old image can be a suggestion.

4. The comment beside `setup-python` says `v6.0.0`, but that commit is version 7.1.0, as you saw in [Using Actions](../using-actions/README.md). The code that runs is fine; the information for people is false.

5. The repaired file is [here](../../../practice/m01/reviewing-a-workflow/answer/checks.yml). The job `report` disappeared, and its step moved to the end of `test`. When a test fails, that last step does not run; the next module shows how to keep it. Passing the checker does not prove that a workflow is secure.

[Back to the lesson](../reviewing-a-workflow/README.md)
