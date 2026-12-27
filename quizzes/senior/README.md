# Senior Quiz

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

Write your answers before you open the page of answers. Compare them exactly: a letter, true or false, or the text.

## Question 1

`postgres` runs only when the job `changes` says that the database code changed. In a pull request that changes it, the name of the output has a spelling error, so `postgres` is skipped. The other two jobs succeed. The required check is `result`, below. What does it show?

```yaml
  result:
    needs: [changes, test, postgres]
    if: always()
    runs-on: ubuntu-latest
    timeout-minutes: 5
    steps:
      - name: Refuse a failure
        if: contains(needs.*.result, 'failure')
        run: exit 1
```

- **A.** Skipped, because one of the jobs that it needs was skipped
- **B.** Red, because `always()` asks for the success of every job
- **C.** Pending, because `postgres` never reports a result to it
- **D.** Green, because `skipped` is not the word that it looks for

## Question 2

A cloud gives access to jobs whose `sub` ends in `environment:production` for your repository. The environment `production` exists, but nobody configured rules in it. Who can obtain this access?

- **A.** Any workflow of the repository that declares that environment, from any branch
- **B.** Only workflows of `main`, because an environment starts tied to the default branch
- **C.** Nobody, because an environment without reviewers does not enter the claim
- **D.** Any repository of the same owner that has an environment with that name

## Question 3

Here one file plays the part of a release page: `publish` creates it, or compares with what is there. The step has `shell: bash`. Write the last line that it prints.

```bash
publish() {
  if [ ! -e page ]; then
    cp "$1" page
    echo "created"
  elif cmp -s "$1" page; then
    echo "unchanged"
  else
    echo "refused"
    return 1
  fi
}
python tools/package.py one > log.txt
publish one/stockline.pyz
publish one/stockline.pyz
echo "# a small comment" >> app/stock.py
python tools/package.py two > log.txt
publish two/stockline.pyz
echo "finished"
```

## Question 4

A workflow with `pull_request` measures the package and saves the number in the artifact `size.txt`. A second one, with `workflow_run` and `pull-requests: write`, writes this number in the pull request, also for forks. How should the second one treat the file?

- **A.** As its own file, because an artifact is written by a workflow of the repository
- **B.** As a hint: bring the code of the pull request and measure the package again
- **C.** As text from outside: accept only digits, and pass the value by `env`
- **D.** As safe, if the first workflow also saves a checksum and the second compares it

## Question 5

Your workflow signs the package on every branch. A customer verified a package only with `--repo`, and the command accepted it. Later you discover that it came from the branch `experiment`, which nobody reviewed. Is the attestation wrong, and what do you change?

- **A.** It is false: run the tests before the signature, so it covers the review
- **B.** It is true: sign only on `main`, and verify with `--source-ref` too
- **C.** It is true: verify with `--owner`, which looks at the account that signed
- **D.** It is false: publish `SHA256SUMS`, which only the reviewed package matches

## Question 6

From one commit, the pipeline builds two images: one with `--build-arg TARGET=staging` and, after the approval, another with `--build-arg TARGET=production`. The argument only writes the address of the database in the image. The team says that staging approves what goes to production. What is your review?

- **A.** Accept it: the same commit and the same recipe give the same program
- **B.** Give both images one tag, so that the approval is valid for the two
- **C.** Build once, pass the address when it starts, and promote that digest
- **D.** Build the second image earlier, and run the unit tests again on it

## Question 7

A new version adds an optional column, and the previous version is still running. The last two commands are the insertion of the previous version, written in two ways. Write the line that the program prints.

```python
import sqlite3

table = sqlite3.connect(":memory:")
table.execute("CREATE TABLE movements (sku TEXT NOT NULL, change INTEGER NOT NULL)")
table.execute("ALTER TABLE movements ADD COLUMN reason TEXT")


def attempt(command):
    try:
        table.execute(command)
        return "accepted"
    except sqlite3.OperationalError:
        return "refused"


print(attempt("INSERT INTO movements VALUES ('NUT-M8', 5)"),
      attempt("INSERT INTO movements (sku, change) VALUES ('NUT-M8', 5)"))
```

## Question 8

Four copies of a service read the same table. The new version writes a value that did not exist, `reserved`, in the column `status`, and the current version stops with an error when it reads an unknown value. The tables do not change. How do you deliver it with a rolling deployment?

- **A.** In one delivery, one copy at a time, with a long wait between the copies
- **B.** In two deliveries: one that only reads the value, and a later one that writes it
- **C.** In one delivery with blue-green, which never has two versions at the same time
- **D.** In one delivery, with a rollback that starts at the first error of an old copy

## Question 9

A bad change was reverted in `main`, and the code is now identical to the one of the last good version. The image that the pipeline publishes from this commit must still pass staging, because it is not the image that worked before.

- True
- False

## Question 10

The called workflow, `deploy.yml`, needs to know the region. A colleague wrote the caller below, and GitHub refuses the file. How does the region get there?

```yaml
name: Release
on:
  push:
    branches: [main]
permissions:
  contents: read
jobs:
  deploy:
    uses: ./.github/workflows/deploy.yml
    env:
      REGION: south
```

- **A.** Declare an input in `deploy.yml`, and pass the value by `with`
- **B.** Move `env` to the top of the caller, where every job can read it
- **C.** Save the region as a secret, and add `secrets: inherit` to the job
- **D.** Write it in `GITHUB_ENV` in a first job, and add `needs` to this one

## Question 11

Eight small checks run in eight jobs of a private repository. Each job takes 15 seconds to prepare and 5 seconds to check. You join them in one job, which prepares once and runs the eight checks in sequence. If each job is rounded up to a whole minute, how many minutes less does each run cost? Write only the number.

## Question 12

A weekly security check, started by `schedule`, stopped months ago and nobody noticed. It has already been turned on again. What makes the next silence visible?

- **A.** A last step with `if: failure()` that sends a message to the whole team
- **B.** A shorter interval, every day, so that a lost run is soon replaced
- **C.** A summary in each run with the number and the date of the checks made
- **D.** A named owner, or an outside monitor, that looks at the date of the last run

---

[Guide](../../README.md) · [Answers](../../quizzes/senior/answers/README.md)
