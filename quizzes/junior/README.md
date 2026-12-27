# Junior Quiz

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

Write your answers before you open the page of answers. Compare them exactly: a letter, true or false, or the text.

## Question 1

A step runs only the command below. This option does not exist, so the program prints `usage: stockline [--version]` and ends with code 2. What does the pipeline show?

```bash
python -m app.server --versions
```

- **A.** A green step, because the program only printed help
- **B.** A warning, because only the code 1 means a failure
- **C.** A red step, because the exit code is not zero
- **D.** A green step, unless a later command reads the message

## Question 2

Each change that enters `main` is tested, packed once and started in a test environment by the pipeline. Then the person on duty presses a button, and the same package goes to production. Which change would turn this into continuous deployment?

- **A.** Remove the button, so each change that passes goes to production
- **B.** Build a new package for production after the button is pressed
- **C.** Run the same tests on every branch, not only on `main`
- **D.** Let the pipeline press the button once a day, at a fixed hour

## Question 3

You ran actionlint, the checker of the guide and every command of the workflow on your machine, and all of them were fine. Which problem can still appear only on GitHub?

- **A.** A key of a job is written with a letter missing
- **B.** A job has no limit of time and could run for hours
- **C.** The test command points to a folder that does not exist
- **D.** The token of the job has no permission for one of the steps

## Question 4

A workflow has the triggers below. In the same repository, you push the new branch `add-report`, open a pull request from it to `main`, and then push one more commit to `add-report`. How many runs of this workflow start?

```yaml
on:
  push:
    branches: [main]
  pull_request:
    branches: [main]
```

- **A.** Four: each push starts one, and so does each change of the pull request
- **B.** Two: one for the pull request, and one for the later commit
- **C.** One: the later commit only updates the run that exists
- **D.** None: `add-report` is not in any of the two filters

## Question 5

The first step of a job installs a program in a folder of the `PATH`. The second step of the same job is a new shell, but it can use this program without installing it again.

- True
- False

## Question 6

A colleague pinned the checkout as in the file below and says that it is safe, because the comment has the version. What is the problem?

```yaml
name: Version
on:
  pull_request:
permissions:
  contents: read
jobs:
  version:
    runs-on: ubuntu-latest
    timeout-minutes: 5
    steps:
      - uses: actions/checkout@3d3c42e # v7.0.1
        with:
          persist-credentials: false
      - run: python3 -m app.server --version
```

- **A.** The job does not declare `permissions`, so it can write
- **B.** `persist-credentials: false` stops the download of the code
- **C.** The job has no `needs`, so it can start before the checkout
- **D.** The commit after `@` is shortened, and it must be complete

## Question 7

How many jobs does this matrix create? Write only the number.

```yaml
strategy:
  matrix:
    os: [ubuntu-latest, windows-latest]
    python: ["3.12", "3.13", "3.14"]
    exclude:
      - os: windows-latest
        python: "3.14"
```

## Question 8

The job has a limit of 10 minutes. The program that `Ask the warehouse` calls never answers. What happens?

```yaml
steps:
  - name: Ask the warehouse
    timeout-minutes: 2
    run: ./ask-warehouse.sh > answer.log
  - name: Use the answer
    run: ./use-answer.sh
  - name: Show the log
    if: failure()
    run: cat answer.log
```

- **A.** After 10 minutes the job stops, and only then the step counts as failed
- **B.** After 2 minutes the step is left behind, and `Use the answer` runs
- **C.** After 2 minutes the step fails, `Show the log` runs, and the job is red
- **D.** After 2 minutes the whole job stops, and `Show the log` does not run

## Question 9

A step runs the program below. Because 5 is greater than 4, the first test makes the step red.

```python
import unittest


class LimitTests(unittest.TestCase):
    def test_units_are_below_the_limit(self):
        5 <= 4

    def test_total(self):
        self.assertEqual(2 + 2, 4)


unittest.main()
```

- True
- False

## Question 10

A job is green, but today it took one minute more than yesterday. The log says that the cache of pip was not found, and then all the packages were downloaded and installed with their hashes. Nobody changed the code. What do you do?

- **A.** Nothing: the result is good, and the next run should be fast again
- **B.** Run it again until the cache is found, because this green is not reliable
- **C.** Make the job fail without a cache, so that nobody waits by surprise
- **D.** Skip the installation when the cache is missing, to save the minute

## Question 11

A workflow has `contents: read` as its general permission. A new job, `comment`, writes one comment in the pull request and does not use the code. What do you add?

- **A.** `pull-requests: write` at the top, so all the jobs agree
- **B.** `pull-requests: write`, only in the job `comment`
- **C.** `contents: write` in the job, because a comment is content
- **D.** `write-all` in the job, until you know what it uses

## Question 12

The program compares SHA-256 checksums. Write the line that it prints.

```python
from hashlib import sha256
from pathlib import Path

one, two = Path("report.txt"), Path("copy-of-report.txt")
one.write_bytes(b"10 units")
two.write_bytes(one.read_bytes())
first = sha256(one.read_bytes()).digest() == sha256(two.read_bytes()).digest()
two.write_bytes(b"10 units\n")
second = sha256(one.read_bytes()).digest() == sha256(two.read_bytes()).digest()
print(first, second)
```

---

[Guide](../../README.md) · [Answers](../../quizzes/junior/answers/README.md)
