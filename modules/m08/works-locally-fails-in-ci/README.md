# Works Locally, Fails in CI

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Compare two environments until you find the difference that explains a failure

## Prerequisites

[Reading a Failed Run](../reading-a-failed-run/README.md). The Terminal guide has [a general method of diagnosis](https://github.com/RamonRDR/terminal-cli-study-guide/blob/v1.1.0/modules/m04/troubleshooting/README.md), if you want more practice.

## Concepts

"It works on my machine" is true and useful: the same code gives two results, so the cause is in something that is not the code. The work is to find which difference matters. Do not guess; compare in an order that goes from cheap to expensive:

| Compare | Typical surprise |
|---|---|
| The commit and the command | The run tested another commit, or the command has other options |
| The files | A file exists only on your machine, because Git ignores it or nobody added it |
| The names | `Stock.py` and `stock.py` are the same on Windows and two files on Linux |
| The versions | Another Python, another package, another image |
| The environment | Time zone, a variable that you defined months ago, the shell |
| What is outside | The network, a service that answers only to you, the order of files or tests |

A difference is a suspect, not a cause. It becomes the cause when you change only that one on your machine and see the same failure.

## Examples

The cheapest test is a clean copy. `git clone` of a local folder brings only what is in a commit, as the runner does. In `stockline-practice`, on a new branch, create `tests/samples/monday.log` with this line:

```text
{"sku": "BOLT-M8", "change": 10}
```

Then create `tests/test_samples.py`:

```python
import json
import unittest
from pathlib import Path

from app.stock import check_movement

SAMPLES = Path(__file__).parent / "samples"


class SampleTests(unittest.TestCase):
    def test_monday(self):
        line = (SAMPLES / "monday.log").read_text(encoding="utf-8")
        self.assertEqual(check_movement(json.loads(line)), ("BOLT-M8", 10))
```

Commit it locally, without a push, and run the tests in both places:

```bash
git add tests
git commit -m "test: read a sample"
python -W error -m unittest discover -s tests
git clone . ../clean-copy
cd ../clean-copy
python -W error -m unittest discover -s tests
```

## Expected results

On a Linux machine, the first run passes. The clean copy fails, and act failed in the same way with the job `test`:

```text
Ran 10 tests in 1.150s
OK
```

```text
FileNotFoundError: [Errno 2] No such file or directory: '.../clean-copy/tests/samples/monday.log'
Ran 10 tests in 1.058s
FAILED (errors=1)
```

`git status` was clean, and that is the trap. Back in the practice repository, ask Git why the file did not go:

```bash
git check-ignore -v tests/samples/monday.log
```

```text
.gitignore:60:*.log	tests/samples/monday.log
```

Line 60 of `.gitignore` leaves every `.log` out. The simplest repair is another name, `monday.json`. Delete the copy and the branch at the end.

## Common errors

Changing three things and pushing to see what happens: if it becomes green, you do not know which one was the cause. Adding the missing file with `git add --force` without asking why it was ignored: it may be ignored because it has private data. Blaming the runner because it is "different": the difference has a name.

## Safety

To compare environments, print only the values that you chose. A command that prints every variable, such as `env`, puts in a public log everything that the job received.

## Guided activity

A colleague in Brasilia wrote this test. It passes on their machine and fails in the pipeline:

```python
import unittest
from datetime import datetime


def day_of(moment):
    """Return the day of a movement, from its number of seconds."""
    return datetime.fromtimestamp(moment).strftime("%Y-%m-%d")


class DayTests(unittest.TestCase):
    def test_last_delivery_of_the_day(self):
        # December 26, 2026, 22:30 in Brasilia.
        self.assertEqual(day_of(1798335000), "2026-12-26")
```

In both places, someone ran this command, which you can also try:

```bash
python -c "import platform, sys, time; print(platform.system(), platform.python_version(), sys.getfilesystemencoding(), time.tzname[0])"
```

These are the real answers, first of a machine with the time of Brasilia and then of a job in act, with the failure:

```text
Linux 3.13.18 utf-8 -03
Linux 3.12.3 utf-8 UTC
AssertionError: '2026-12-27' != '2026-12-26'
```

1. Which differences exist, and which one explains the message?
2. How do you prove it without a push? Save the test as `tests/test_day.py`. The command that changes only one difference works in Bash on Linux or macOS; on Windows, write it and read the answer.
3. Someone proposes to put the time zone of Brasilia in the workflow. What would remain wrong?

Repair the function, compare with the [answer](../answers/README.md#works-locally-fails-in-ci) and delete the test.

## Summary

Start with a clean copy of the commit, then compare versions and environment. Change one difference at a time, on your machine, until you see the same failure. Then repair the code, not the place where it runs.

## Navigation

[Guide](../../../README.md) · [Previous: Reading a Failed Run](../reading-a-failed-run/README.md) · [Next: Reruns and Flaky Checks](../reruns-and-flaky-checks/README.md)
