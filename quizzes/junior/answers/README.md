# Junior Quiz: answers

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Question 1

**Answer:** C. A red step, because the exit code is not zero

A pipeline reads the exit code, and any number other than zero is a failure. The code 2 often means a wrong use of the command, but for the step it is as red as 1. The text that the program prints is for people: it can be polite and still come with a failure, or look alarming and come with zero.

**Lessons:** [The Stockline Project](../../../modules/m00/the-stockline-project/README.md)

## Question 2

**Answer:** A. Remove the button, so each change that passes goes to production

What separates delivery from continuous deployment is who decides. Today a person decides, so this is continuous delivery, and a good one. Without the button, each change that passes the checks reaches the users. Building again would make production receive a file that nobody tested, and tests on more branches improve integration, not the last step. A daily schedule changes the hour of the delivery, but groups changes instead of sending each one.

**Lessons:** [Integration, Delivery and Deployment](../../../modules/m00/integration-delivery-deployment/README.md)

## Question 3

**Answer:** D. The token of the job has no permission for one of the steps

Local tools read the file or run its commands with your own access. Neither uses the token of the job, so only a real run shows a permission that is missing. A misspelled key is found by actionlint, a missing time limit by the checker of the guide, and a wrong folder when you run the command.

**Lessons:** [Checking Workflows Locally](../../../modules/m00/checking-workflows-locally/README.md)

## Question 4

**Answer:** B. Two: one for the pull request, and one for the later commit

In `push`, the filter looks at the branch that received the commit. That branch is `add-report`, so neither push matches. In `pull_request`, it looks at the branch that will receive the change, which is `main`. Opening the pull request starts one run, and the new commit starts another, because the default types include `synchronize`. A new run does not erase the previous one.

**Lessons:** [Events and Filters](../../../modules/m01/events-and-filters/README.md)

## Question 5

**Answer:** True

Two things are easy to mix here. The shell is new in each step, so variables and `cd` are lost. The machine is the same until the job ends, so files and installed programs stay. Another job is the case in which the program would be missing.

**Lessons:** [Jobs and Runners](../../../modules/m01/jobs-and-runners/README.md), [Steps and Shells](../../../modules/m01/steps-and-shells/README.md)

## Question 6

**Answer:** D. The commit after `@` is shortened, and it must be complete

After `@` there are only seven characters of the commit. GitHub does not accept a shortened commit, and the checker asks for the 40 characters. The comment informs people and decides nothing. The workflow already declares `permissions`, and the only job of the file does not need a `needs`. `persist-credentials: false` is right for a job that only reads the code once.

**Lessons:** [Using Actions](../../../modules/m01/using-actions/README.md)

## Question 7

**Answer:** `5`

Two systems and three versions give six combinations. The item of `exclude` has both values, so it removes exactly one: Windows with 3.14. If it had only `python: "3.14"`, it would remove that version on both systems, and four jobs would be left.

**Lessons:** [Matrix Builds](../../../modules/m02/matrix-builds/README.md)

## Question 8

**Answer:** C. After 2 minutes the step fails, `Show the log` runs, and the job is red

The limit of the step is reached first, and it turns a stuck step into a failed one. From there the usual rules apply: the steps without a condition are skipped, the one with `failure()` runs, and the job is red. The limit of the job would only matter if the sum of the steps reached 10 minutes. A limit is not a `continue-on-error`, so nothing is forgiven.

**Lessons:** [Timeouts and Failures](../../../modules/m02/timeouts-and-failures/README.md), [Status Functions and Cleanup](../../../modules/m02/status-functions-and-cleanup/README.md)

## Question 9

**Answer:** False

The first test calculates a comparison and does nothing with the answer. Without an assertion, a test passes when no error appears, so both pass and the exit code is 0. The pipeline cannot notice this: it runs the questions that someone wrote, and here one of them was never asked. The repair is `self.assertLessEqual(5, 4)`, which fails as it should.

**Lessons:** [Tests in the Pipeline](../../../modules/m03/tests-in-the-pipeline/README.md)

## Question 10

**Answer:** A. Nothing: the result is good, and the next run should be fast again

A cache may disappear at any time, and a healthy job is only slower without it. This one did all its work and probably saved a new cache at the end. A second run would show a green that you already have. A job that fails without the cache turns something optional into a dependency. Skipping the installation would test with packages that may not exist.

**Lessons:** [Caching Dependencies](../../../modules/m03/caching-dependencies/README.md)

## Question 11

**Answer:** B. `pull-requests: write`, only in the job `comment`

The job needs one thing, so its own list has one line. The list of a job replaces the general one, and here that is good: the job does not need the code. At the top of the file, the same line would also reach the job that runs the tests. `contents: write` is about files, branches and releases, not about comments, and `write-all` gives everything in order to avoid reading one error message.

**Lessons:** [Token Permissions](../../../modules/m04/token-permissions/README.md)

## Question 12

**Answer:** `True False`

A checksum is calculated from the content and does not know the name of the file. The copy has the same bytes under another name, so the first comparison is true. Then one line break is added at the end. Nobody sees it on the screen, but the content is different and so is the checksum.

**Lessons:** [Sharing Artifacts Between Jobs](../../../modules/m05/sharing-artifacts/README.md)

---

[Guide](../../../README.md) · [Back to the statements](../../../quizzes/junior/README.md)
