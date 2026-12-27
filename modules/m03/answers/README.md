# M03: Answers

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Tests in the Pipeline

Results with Python 3.12 on Linux:

1. No test and code 5. The files are called `test_stock.py` and `test_server.py`, and the pattern asks for names that end in `_test.py`.
2. One test and code 0. The option `-k` keeps only the tests with that word in the name.
3. No test and code 5, with the message "set STOCKLINE_TEST_DB to the postgresql:// address of a test database". These tests need a database, and they stop instead of being skipped. A later lesson gives them one.
4. No test and code 5. The folder `tests` has no file `__init__.py`, so the search from the root does not enter it.

The second one is the most dangerous. The other three become red, and someone looks at them. The second is green and says `OK`, although eight tests did not run. Someone may add `-k` while fixing one test and forget to remove it.

[Back to the lesson](../tests-in-the-pipeline/README.md)

## Linting and Formatting

Part one. `ruff check` finds the import that nobody uses, and `ruff format --check` finds the spaces inside the parentheses. Each one ends with code 1. The output, shortened:

```text
F401 [*] `os` imported but unused
 --> app/report.py:1:8
Found 1 error.

unformatted: File would be reformatted
 --> app/report.py:4:11
1 file would be reformatted, 10 files already formatted
```

Part two. `ruff check --fix` and `ruff format` corrected the copy on the runner and ended with code 0. The branch still had the two problems, and nobody was warned. Use the two commands of the right column.

The third problem is `pip install ruff`, without a version. When the start file was run with act on December 27, 2026, it installed 0.17.8, while the project uses 0.17.7. That day nothing changed; with 0.16 it would have. The repaired file is [here](../../../practice/m03/linting-and-formatting/answer/tests.yml).

[Back to the lesson](../linting-and-formatting/README.md)

## Installing Dependencies

1. Refused, with code 1. The version exists, but its file is not one of those recorded. A file that someone replaced on the way would give the same message. Shortened:

```text
ERROR: THESE PACKAGES DO NOT MATCH THE HASHES FROM THE REQUIREMENTS FILE.
        Expected sha256 29583a16c32c3472839df753e4297ce1b02511b3b0204d7f8e90c53de6a1d972
        Expected     or a0c6910e905c0bf28ece8a5c6374ecacdb21c32938dc376090add4b59b433440
             Got        d2d7d04a1ce6dab4f5b27316bea3b52585cafa2f2d631e5b09dd69823f5c26f6
```

2. Refused, with code 1. The rule is all or nothing: one package without a hash stops the installation of all of them.

```text
ERROR: Hashes are required in --require-hashes mode, but they are missing from some requirements.
```

3. Accepted. Each version has several files: one with the source code and others ready for each system. The hash that you deleted belongs to the source code, and pip chose the ready file, whose hash is still there. That is also why `psycopg-binary` has a long list: one hash for each file, so the same list works on Linux and on Windows.

[Back to the lesson](../installing-dependencies/README.md)

## Caching Dependencies

1. The `if` that skips the installation when the key was found. The cache has only downloads, so nothing is installed. The same job without the installation step, run with act, ends like this:

```text
ModuleNotFoundError: No module named 'psycopg'
```

2. The key made from `postgres.in`. When only an indirect package changes, `postgres.txt` changes and the short file does not. The key is the same, the old cache comes back, and pip downloads the new file in every run. The result is still correct.
3. The installation without `--require-hashes`. In this file pip would still check, because the lines have hashes. But if one day the list loses its hashes, nothing stops the installation. The option makes the rule explicit.

The repaired file is [here](../../../practice/m03/caching-dependencies/answer/tests.yml).

[Back to the lesson](../caching-dependencies/README.md)

## Service Containers

Message A is the address with `db`. That name exists only in the network of the containers, and the step runs outside it. Message B is the missing `ports`: the address is right, but nothing listens on that port of the runner.

The hidden one is the missing health check. With act, the job without it was green, because installing the packages gave the database time to start. With a slower database or a faster installation, the same file can fail with message B. The checker finds it, and a green run does not.

`postgres:latest` also stays quiet until the day a new major version arrives. The repaired file is [here](../../../practice/m03/service-containers/answer/tests.yml).

[Back to the lesson](../service-containers/README.md)

## Coverage and Reports

The total is 86% before and 86% after, and all 8 tests pass. The job stays green with the most important rule of Stockline removed:

```text
TOTAL               112     16    86%
TOTAL               111     16    86%
```

The deleted test ran no line that the others do not run. What it added was a question about two withdrawals at the same time, and coverage does not count questions.

With the test back, most runs fail. Here it was 9 of 10, and one of them showed a stock below zero:

```text
AssertionError: Tuples differ: ({'BOLT-M8': -1}, 2) != ({'BOLT-M8': 0}, 3)
```

[Back to the lesson](../coverage-and-reports/README.md)

## Required Checks

With the start file:

1. No. The filter `paths` stops the workflow, `result` never reports, and the pull request waits forever. A correct change is blocked.
2. It may be. `test` fails, so `result` is skipped, and a skipped check may not block. The ruleset sees no failure in the name that it requires.
3. Yes. `result` does not wait for `postgres`, so it says success while the other job is red.

After the repair, the first one can be merged when the three jobs pass, and the other two are blocked with a red `result`. The price is that a change in `README.md` also runs the tests. For a small project, that is cheaper than a filter that blocks people. The repaired file is [here](../../../practice/m03/required-checks/answer/tests.yml).

[Back to the lesson](../required-checks/README.md)

## A Faster Pipeline

Part one. Give the server a shorter interval:

```python
thread = threading.Thread(target=self.server.serve_forever, args=(0.01,))
```

```text
0.020s     test_flow (test_server.ServerTests.test_flow)
0.018s     test_errors (test_server.ServerTests.test_errors)
Ran 9 tests in 0.160s
```

Still 9 tests, from 1.06 to 0.16 seconds on a Linux machine. The tests were not doing much work, only waiting. Here the gain is one second, but in a suite with 200 tests of this kind it would be more than a minute.

Part two. The option `-k CheckMovement` removed a check: only 2 of the 9 tests ran, and the job stayed green. That is the "improvement", and it must be undone.

The two `needs` and the missing cache only cost time. The tests use nothing from `lint`, so the order adds waiting. It also hides information: with a style error, the tests did not run, and you discovered the second problem only after you fixed the first. The missing cache downloads Ruff again in each run. The repaired file is [here](../../../practice/m03/a-faster-pipeline/answer/tests.yml).

[Back to the lesson](../a-faster-pipeline/README.md)
