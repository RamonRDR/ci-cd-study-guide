# Mid-level Quiz

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

Write your answers before you open the page of answers. Compare them exactly: a letter, true or false, or the text.

## Question 1

This step has `shell: bash`. Write the last line that it prints. The version is 0.2.0, and `wc -l` counts lines.

```bash
python -m app.server --version > version.txt
grep "0.3.0" version.txt | wc -l | tr -d ' '
echo "checked"
```

## Question 2

A job should announce only version tags, such as `v0.3.0`. Its workflow starts at every push, and the job has `if: contains(github.ref, 'release')`. Someone pushes the branch `fix-release-notes`. What happens?

- **A.** The job is skipped, because `github.ref` is empty for a branch
- **B.** The job runs, because the name of the branch has that text inside
- **C.** The job is skipped, because `contains` compares the complete name
- **D.** The job fails, because `contains` works only with a list

## Question 3

The ruleset of `main` requires the check `test (3.12)`, which comes from the matrix of the job `test`. A pull request changes the matrix from 3.12 to 3.13, and every job passes. What does its author see?

- **A.** The merge is allowed, because the rule follows the job to its new name
- **B.** The merge is allowed, because a missing check counts as skipped
- **C.** The merge is blocked, with a red check that says that 3.12 failed
- **D.** The merge is blocked, waiting for a check that will never report

## Question 4

The job runs directly on the runner, without `container`. Its service is below, and PostgreSQL listens on its usual port inside the container. Which address must the tests use?

```yaml
services:
  db:
    image: postgres:17-alpine@sha256:84962f84a57fd2e6333de040999ad81cb6497e10bbf428579955fec06c5db325
    ports: ["5544:5432"]
```

- **A.** `127.0.0.1:5544`
- **B.** `127.0.0.1:5432`
- **C.** `db:5432`
- **D.** `db:5544`

## Question 5

The title of a pull request reached the step by `env`. These two lines show the same value and the command of the step. Write exactly what is printed.

```bash
TITLE='fix $(date) in reports'
echo "Title: $TITLE"
```

## Question 6

A pull request called "update setup-python" has only this change, and its checks are green. What changes in the pipeline after the merge?

```text
- uses: actions/setup-python@5fda3b95a4ea91299a34e894583c3862153e4b97 # v7.0.0
+ uses: actions/setup-python@5fda3b95a4ea91299a34e894583c3862153e4b97 # v7.1.0
```

- **A.** It uses v7.1.0, because GitHub reads the version in the comment
- **B.** It uses v7.1.0, because that tag points to the same commit
- **C.** The next run is refused, because the comment and the commit disagree
- **D.** Nothing: the same code runs, and the comment is now wrong

## Question 7

A matrix tests on Ubuntu and on Windows. At the end, each job sends its report with `actions/upload-artifact` and `name: report`. The tests pass on both systems, but one of the jobs is red. What is the best repair?

- **A.** Put the system in the name: `report-${{ matrix.os }}`
- **B.** Add `overwrite: true`, so the last job does not find a conflict
- **C.** Add `continue-on-error` to the upload, because the tests passed
- **D.** Run again only the job that failed, after the other one ends

## Question 8

`tools/package.py` packs only the files of `app`, always with the same date and in the same order, and prints the checksum of the package. Write what this step prints.

```bash
python tools/package.py one > one.txt
echo "# one more comment" >> tests/test_stock.py
python tools/package.py two > two.txt
if cmp -s one.txt two.txt; then echo "same"; else echo "different"; fi
```

## Question 9

You pushed the tag `v0.2.1`, and the first job of the release stopped at the command below. Its message was `release stopped: the tag says 0.2.1, but app/__init__.py says 0.2.0 and the top of CHANGELOG.md says 0.2.0`. No release or draft was created. What do you do?

```bash
python tools/check_release.py v0.2.1
```

- **A.** Merge the change that raises the version, and run the same failed job again
- **B.** Let the job write the number of the tag in the code, just before the package
- **C.** Merge the change that raises the version, delete the tag and create it on that commit
- **D.** Move the check to the end, because the files of the package are already correct

## Question 10

Stockline is at 1.4.2. The next release has three changes: a request that wrongly answered 500 now answers 422, as the documentation says; there is a new address to export the stock; and `/movements` starts to refuse requests without a new field, `reason`. Which version comes next?

- **A.** 1.5.0, because two of the three changes only add something
- **B.** 1.4.3, because the release exists to correct a wrong answer
- **C.** 1.7.0, because each of the three changes raises the second number
- **D.** 2.0.0, because a request that works today will be refused

## Question 11

The environment `production` asks for the approval of a person. With the jobs below, nothing changes in production before that approval.

```yaml
  migrate:
    needs: test
    runs-on: ubuntu-latest
    timeout-minutes: 10
    steps:
      - name: Change the tables of the production database
        run: ./migrate.sh
  deploy:
    needs: migrate
    environment: production
    runs-on: ubuntu-latest
    timeout-minutes: 10
    steps:
      - name: Start the new version
        run: ./deploy.sh
```

- True
- False

## Question 12

On a Windows laptop, this installation works. In the pipeline, on Ubuntu, a colleague added `ls requirements` before it, and the log is below. What is the cause?

```text
dev.in
dev.txt
postgres.in
postgres.txt
ERROR: Could not open requirements file: [Errno 2] No such file or directory: 'requirements/Dev.txt'
```

- **A.** The checkout did not run, so the project is not there
- **B.** The command writes the name with a capital letter
- **C.** Git ignores the file, so it exists only on the laptop
- **D.** The step runs in another folder and needs `working-directory`

---

[Guide](../../README.md) · [Answers](../../quizzes/mid/answers/README.md)
