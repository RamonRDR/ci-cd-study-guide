# Mid-level Quiz: answers

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Question 1

**Answer:** `0`

`grep` finds nothing and ends with code 1, while `wc` receives an empty text and prints 0. With `shell: bash`, `pipefail` is on, so the failure of `grep` becomes the failure of the whole chain, and `-e` stops the step before `checked`. Without the key `shell`, Ubuntu uses only `bash -e`: the code of `wc` would count, `checked` would appear, and the step would be green.

**Lessons:** [Steps and Shells](../../../modules/m01/steps-and-shells/README.md)

## Question 2

**Answer:** B. The job runs, because the name of the branch has that text inside

`github.ref` has the full name, `refs/heads/fix-release-notes`, and `contains` looks for the text in any position. So the announcement goes out for a branch, and it would not go out for the tag `v0.3.0`, which does not have that word. The condition that says what the team wants is `startsWith(github.ref, 'refs/tags/v')`.

**Lessons:** [Expressions and Conditions](../../../modules/m02/expressions-and-conditions/README.md)

## Question 3

**Answer:** D. The merge is blocked, waiting for a check that will never report

The rule knows only a name. The job now reports as `test (3.13)`, and nobody reports the old name, so the pull request waits without any red check. Nothing moves the rule to the new name, and a check that never reports does not count as skipped. This is why it is better to require one job with a stable name that needs all the others.

**Lessons:** [Required Checks](../../../modules/m03/required-checks/README.md), [Matrix Builds](../../../modules/m02/matrix-builds/README.md)

## Question 4

**Answer:** A. `127.0.0.1:5544`

In `ports`, the first number is the door of the runner and the second is the one of the container. The tests run on the runner, so they knock on the first, at `127.0.0.1`. The name `db` exists only in the network of the containers, and it would be right, with port 5432, if the job itself had `container`.

**Lessons:** [Service Containers](../../../modules/m03/service-containers/README.md)

## Question 5

**Answer:** `Title: fix $(date) in reports`

The shell replaces `$TITLE` by its value and does not read that value again as code, so `$(date)` stays as text. This is the reason to use `env`. With `${{ }}` inside `run`, the title would be part of the script before the shell starts, and the date would appear in its place. In that case the author of the title chooses a command of your job.

**Lessons:** [Script Injection](../../../modules/m04/script-injection/README.md)

## Question 6

**Answer:** D. Nothing: the same code runs, and the comment is now wrong

The two lines have the same commit, and only the commit decides what runs. The comment is a note for people, and now it is false: the next reader will believe that the update was made. Green checks say nothing here, because they tested the old version again. The right pull request changes the SHA and the comment together, and you compare both with `git ls-remote`.

**Lessons:** [Updating Dependencies](../../../modules/m04/updating-dependencies/README.md), [Pinning Actions](../../../modules/m04/pinning-actions/README.md)

## Question 7

**Answer:** A. Put the system in the name: `report-${{ matrix.os }}`

Inside one run, each artifact has its own name, and the second job that asks for `report` is refused. The value of the matrix gives two names, and you keep both reports. With `overwrite: true`, the last job deletes the report of the other. `continue-on-error` hides this problem and any other one of the upload. Running the job again finds the same name taken.

**Lessons:** [What to Keep from a Run](../../../modules/m05/what-to-keep/README.md), [Sharing Artifacts Between Jobs](../../../modules/m05/sharing-artifacts/README.md)

## Question 8

**Answer:** `same`

The only change was in `tests`, and the tests do not enter the package. The input of the build is equal, and a reproducible build then gives equal bytes, although it ran twice. If the build wrote the current date in the file, the answer would normally be the other one, and the checksum would no longer say whether the program changed.

**Lessons:** [Reproducible Builds](../../../modules/m05/reproducible-builds/README.md)

## Question 9

**Answer:** C. Merge the change that raises the version, delete the tag and create it on that commit

The check says that the tag points to a commit from before the version was raised. The commit cannot change, so the tag must be made again on the right one. Deleting it is acceptable only because nothing was published with it; after a publication, the answer would be a new version. A re-run uses the same commit and gives the same message. Making the number come from the tag, or skipping the check, delivers a program that answers 0.2.0.

**Lessons:** [One Source for the Version](../../../modules/m06/one-source-of-version/README.md), [A Release from a Tag](../../../modules/m06/release-from-a-tag/README.md)

## Question 10

**Answer:** D. 2.0.0, because a request that works today will be refused

One release has one number, and the change with the strongest effect decides it. The first change is a fix and the second is an addition, but the third breaks every client that sends movements today. The size of the work does not matter, and adding a field is not harmless when it is mandatory. If `reason` were optional, 1.5.0 would be right.

**Lessons:** [Choosing a Version](../../../modules/m06/choosing-a-version/README.md)

## Question 11

**Answer:** False

The approval protects a job that declares the environment, not a server. `migrate` has no `environment`, so it changes the production database as soon as the tests pass, and the question arrives when half of the deployment is done. Put `environment: production` in `migrate` too. Its password should be a secret of that environment, so that no job can use it without passing the door.

**Lessons:** [Environments and Approval](../../../modules/m07/environments-and-approval/README.md), [Database Changes](../../../modules/m07/database-changes/README.md)

## Question 12

**Answer:** B. The command writes the name with a capital letter

The two facts are in the log: the folder has `dev.txt`, and the command asks for `Dev.txt`. Windows treats both names as the same file, and Linux does not. The list also discards the other ideas. The code arrived and the folder is right, because the files appear, and Git did not ignore the file. Correct the name in the command, not the runner.

**Lessons:** [Works Locally, Fails in CI](../../../modules/m08/works-locally-fails-in-ci/README.md)

---

[Guide](../../../README.md) · [Back to the statements](../../../quizzes/mid/README.md)
