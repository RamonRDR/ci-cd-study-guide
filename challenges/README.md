# Challenges

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

Repair the files in the folder `start`, run the checker and only then open the solution. Passing the checker does not prove that a pipeline works or that it is secure.

## 1. The Forgotten Release Branch

**Junior** · **Difficulty:** foundational · 15 minutes

The team corrects old versions of Stockline in branches such as `release/0.2`. Last week a correction broke the program, and nobody was warned: no run appeared for the push or for the pull request. On `main`, no push starts this workflow either. In the runs of pull requests to `main`, the last step is always red.

At the end, a push to `main` or to any branch that starts with `release/` starts the workflow, except when it changes only Markdown files. A pull request to one of these branches always starts it, because its check will be required. The package is built and answers with its version, and it runs from the folder `dist`. Keep the order of the branches and of the steps.

**Files to repair:** [`release-branches.yml`](../practice/m11/a-forgotten-release-branch/start/release-branches.yml)

```bash
python practice/check.py m11/a-forgotten-release-branch
```

**Lessons:** [Events and Filters](../modules/m01/events-and-filters/README.md), [Steps and Shells](../modules/m01/steps-and-shells/README.md), [Required Checks](../modules/m03/required-checks/README.md)

## 2. The Numbers That Disappear

**Junior** · **Difficulty:** foundational · 20 minutes

This workflow should tell the reviewer how many lines the program has, and warn when it passes 150. Stockline has 165 lines today. Every run is green, the summary says `Stockline has  lines, and the limit is 150`, and no warning has ever appeared.

At the end, one run on a pull request writes the real number in the summary and shows the warning. The limit is written in one place of the job and every step can read it. The steps keep their order, and the second one gives two outputs, `total` and `big`. Numbers go from one step to another as outputs and enter the script by `env`.

**Files to repair:** [`size.yml`](../practice/m11/numbers-that-disappear/start/size.yml)

```bash
python practice/check.py m11/numbers-that-disappear
```

**Lessons:** [Variables and Contexts](../modules/m02/variables-and-contexts/README.md), [Step and Job Outputs](../modules/m02/step-and-job-outputs/README.md), [Expressions and Conditions](../modules/m02/expressions-and-conditions/README.md)

## 3. Jobs Out of Order

**Junior** · **Difficulty:** intermediate · 20 minutes

After each merge, this workflow prepares a candidate for the next release. Yesterday a test failed on `main`. The job `package` was green, and the job `warn`, which exists for days like that, did not run. Someone also changed a name in the job `version`, and the comparison of the version never complained.

At the end, `package` starts only after `version` and `test` have passed, and it refuses a package whose answer is not exactly `stockline` and the version of the code. The job `warn` runs only when something failed, whichever job it was, and writes the result of the three jobs in the summary. A green run does not show it. Write the lists of jobs in the order of the file.

**Files to repair:** [`candidate.yml`](../practice/m11/jobs-out-of-order/start/candidate.yml)

```bash
python practice/check.py m11/jobs-out-of-order
```

**Lessons:** [Job Dependencies](../modules/m02/job-dependencies/README.md), [Status Functions and Cleanup](../modules/m02/status-functions-and-cleanup/README.md), [Step and Job Outputs](../modules/m02/step-and-job-outputs/README.md)

## 4. Coverage in the Wrong Order

**Junior** · **Difficulty:** foundational · 20 minutes

A colleague wrote a new workflow for the coverage of Stockline. On their machine it says 98%, and the team knows that the real number is near 86%. On GitHub it fails with `No module named coverage`, although the step that installs it is green.

At the end, the percentage is about the program in `app`. The job uses Python 3.12 and the same packages, with recorded hashes, as the other workflows. When the coverage is below 80%, the job is red and the table is still in the summary, because that is the day when people need it. Use six steps, and no `if`.

**Files to repair:** [`coverage.yml`](../practice/m11/coverage-in-the-wrong-order/start/coverage.yml)

```bash
python practice/check.py m11/coverage-in-the-wrong-order
```

**Lessons:** [Coverage and Reports](../modules/m03/coverage-and-reports/README.md), [Installing Dependencies](../modules/m03/installing-dependencies/README.md), [Using Actions](../modules/m01/using-actions/README.md)

## 5. One Name for Three Artifacts

**Mid-level** · **Difficulty:** intermediate · 25 minutes

The team wants a table with the result of the tests on three versions of Python. With this file, one job of the matrix sends its artifact and the other two become red in the upload, with tests that passed. When a test really fails on one version, the other versions are cancelled and there is no table.

At the end, each version runs to its end and sends its own text, named `result-` and the version, also when its tests fail. Inside, the file is called `python-` and the version, with the extension `.txt`. The job `table` brings all of them into the folder `results`, without one folder for each, and shows one line per version even when one of them failed. Nothing runs after a cancellation. A failing test still makes the run red.

**Files to repair:** [`versions.yml`](../practice/m11/one-name-for-three-artifacts/start/versions.yml)

```bash
python practice/check.py m11/one-name-for-three-artifacts
```

**Lessons:** [Matrix Builds](../modules/m02/matrix-builds/README.md), [Sharing Artifacts Between Jobs](../modules/m05/sharing-artifacts/README.md), [Status Functions and Cleanup](../modules/m02/status-functions-and-cleanup/README.md)

## 6. The Cache That Is Never Ready

**Mid-level** · **Difficulty:** intermediate · 30 minutes

This job should download the packages of `requirements/postgres.txt` once, keep them in a cache and install them without the network. The first run on a new branch fails with `No matching distribution found for psycopg`. A colleague ran it again several times, on several commits, and the cache was never found.

At the end, the cache keeps the folder `wheels`, and its key has the system, the version of Python and the content of the list. The download runs whenever the exact list was not found. The installation uses only the folder and accepts only files whose hashes are recorded, wherever they came from. The names of the steps, and the `id` `wheels`, stay.

**Files to repair:** [`wheels.yml`](../practice/m11/a-cache-that-is-never-ready/start/wheels.yml)

```bash
python practice/check.py m11/a-cache-that-is-never-ready
```

**Lessons:** [Caching Dependencies](../modules/m03/caching-dependencies/README.md), [Installing Dependencies](../modules/m03/installing-dependencies/README.md), [Expressions and Conditions](../modules/m02/expressions-and-conditions/README.md)

## 7. Updates Nobody Reads

**Mid-level** · **Difficulty:** intermediate · 20 minutes

This is the `dependabot.yml` of the practice repository, where the lists of packages are in the folder `requirements` and the `Dockerfile` is in the root. Every morning brings new pull requests for actions, one for each, and people close them without reading. In six months there was no pull request for a Python package or for the base image.

At the end, Dependabot looks at three things, in this order: the actions, the Python packages and the image of the `Dockerfile`. It looks on Mondays, and each new version waits 7 days. All the actions come together, in the group `actions`. `ruff` and `coverage` come together, in the group `tools`, and the database driver comes alone. At most two pull requests for packages are open at the same time.

**Files to repair:** [`dependabot.yml`](../practice/m11/updates-nobody-reads/start/dependabot.yml)

```bash
python practice/check.py m11/updates-nobody-reads
```

**Lessons:** [Updating Dependencies](../modules/m04/updating-dependencies/README.md), [Pinning Actions](../modules/m04/pinning-actions/README.md)

## 8. An Action and Its Caller

**Mid-level** · **Difficulty:** intermediate · 30 minutes

Two jobs prepare Python in the same way, so someone moved the steps to a composite action, in `.github/actions/packages/action.yml`. Now both jobs are red, and each one gives a different message. One of them shows `There is no list '' in the folder requirements` in an annotation, and then goes on.

At the end, the action receives the name of a list, `dev` or `postgres`, stops with code 1 when that file does not exist, prepares Python 3.12 with a cache that belongs to that list, and installs it. It has three steps, and its scripts read the name from the variable `LIST`. The job `lint` uses it with `dev`, and `driver` with `postgres`. Change the two files.

**Files to repair:** [`action.yml`](../practice/m11/an-action-and-its-caller/start/action.yml), [`quality.yml`](../practice/m11/an-action-and-its-caller/start/quality.yml)

```bash
python practice/check.py m11/an-action-and-its-caller
```

**Lessons:** [Composite Actions](../modules/m08/composite-actions/README.md), [Caching Dependencies](../modules/m03/caching-dependencies/README.md), [Using Actions](../modules/m01/using-actions/README.md)

## 9. Both Sides of a Call

**Senior** · **Difficulty:** advanced · 40 minutes

The PostgreSQL tests moved to a reusable workflow, `database-check.yml`, and `candidate.yml` calls it for two versions of Python before a release. GitHub refuses the pair before any job starts. After the first message is corrected another one appears, and a colleague began to add permissions to the caller.

At the end, the caller keeps its permissions, sends each version of the matrix as the input `python-version`, and writes in the summary which server was tested. The called file declares the type of its input, uses it, waits until the database answers before the first step, and gives back one output, `server`. Use the health options that you already have in `tests.yml`, from the PostgreSQL job. Nothing depends on a variable of the caller.

**Files to repair:** [`database-check.yml`](../practice/m11/both-sides-of-a-call/start/database-check.yml), [`candidate.yml`](../practice/m11/both-sides-of-a-call/start/candidate.yml)

```bash
python practice/check.py m11/both-sides-of-a-call
```

**Lessons:** [Reusable Workflows](../modules/m08/reusable-workflows/README.md), [Service Containers](../modules/m03/service-containers/README.md), [Token Permissions](../modules/m04/token-permissions/README.md)

## 10. A Tag for the Newest Correction

**Senior** · **Difficulty:** advanced · 35 minutes

Some users follow the image tag `0.2`, which should always be the newest correction of that version. When a person publishes the draft of v0.2.1 on the releases page, this workflow should move the tag. It has never started. A colleague tested it with another event, and the image called `0.2` had a digest that nobody had tested. The file is also vulnerable: do not copy it to a repository before you repair it.

At the end, the workflow starts when a release is published. Each image of `main` is already in the registry with its commit as the tag, and `0.2` becomes one more name for that same image, with nothing built again. A prerelease does not move it. Only the job `tag` can write packages, it does not download the code, and its first step is the login. A move that already began is not cancelled.

**Files to repair:** [`short-tag.yml`](../practice/m11/a-tag-for-the-newest-correction/start/short-tag.yml)

```bash
python practice/check.py m11/a-tag-for-the-newest-correction
```

**Lessons:** [Tags, Digests and Labels](../modules/m05/tags-digests-and-labels/README.md), [A Release from a Tag](../modules/m06/release-from-a-tag/README.md), [Script Injection](../modules/m04/script-injection/README.md), [Token Permissions](../modules/m04/token-permissions/README.md)

## 11. One Site at a Time

**Senior** · **Difficulty:** advanced · 40 minutes

Stockline runs in two warehouses, north and south. This workflow deploys to both. Last month the two stopped together because of a bad image. On another day, south started while north was halfway, and north was cancelled. And once, the two ran different images after the same run, because someone merged in the middle.

At the end, a job `image` logs in, reads the digest of the image of this commit once, in a step with the `id` `digest`, and gives it as the output `image`. The job `deploy` goes to north and then to south, and south does not start if north failed. Each site has its own environment and its own concurrency group, `stockline-` and its name, and no deployment is cut. After the image starts, the check of the project asks the service for the version of the code. The cleanup is the last step and always happens. Write `fail-fast` with its value, even if it is the default.

**Files to repair:** [`sites.yml`](../practice/m11/one-site-at-a-time/start/sites.yml)

```bash
python practice/check.py m11/one-site-at-a-time
```

**Lessons:** [Deploying to Staging](../modules/m07/deploying-to-staging/README.md), [Checks After Deployment](../modules/m07/checks-after-deployment/README.md), [Environments and Approval](../modules/m07/environments-and-approval/README.md), [Concurrency](../modules/m02/concurrency/README.md)

## 12. A Comment for a Fork

**Senior** · **Difficulty:** advanced · 45 minutes

The team wants a comment with the size of the program in each pull request, also in the ones from forks, whose token only reads. A colleague divided the work in two: `measure.yml` runs with the pull request, and `comment.yml` runs after it, with a token that writes. The second file is vulnerable, and it also never starts. Do not copy it to a repository.

At the end, `measure.yml` only reads and sends one small file, `facts/size`, with the number of the pull request, a colon and the number of lines. `comment.yml` starts after the workflow with the name `Measure`, downloads that file from the run that called it and nothing else, refuses a text that is not two numbers of up to 9 digits with the colon between them, and comments. Its token has only what the job `comment` uses. Its first step is the download and the second is the check, in one line of Bash.

**Files to repair:** [`measure.yml`](../practice/m11/a-comment-for-a-fork/start/measure.yml), [`comment.yml`](../practice/m11/a-comment-for-a-fork/start/comment.yml)

```bash
python practice/check.py m11/a-comment-for-a-fork
```

**Lessons:** [Pull Requests from Forks](../modules/m04/pull-requests-from-forks/README.md), [Token Permissions](../modules/m04/token-permissions/README.md), [Sharing Artifacts Between Jobs](../modules/m05/sharing-artifacts/README.md), [What a Pipeline Can Reach](../modules/m04/what-a-pipeline-can-reach/README.md)

---

[Guide](../README.md) · [Answers](../challenges/answers/README.md)
