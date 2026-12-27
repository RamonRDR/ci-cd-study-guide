# Why Automate

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Explain which problems a pipeline solves, which it does not and what it costs to maintain

## Prerequisites

Reading simple Python and running commands in a terminal. Nothing needs to be installed for this lesson.

## Concepts

Before a change reaches the users, someone repeats the same steps: get the code, run the tests, build a package, publish it. By hand, a step is forgotten on a busy day, and the result depends on the machine of the person who did it.

A pipeline is that list of steps written in a file and run by a machine at each change. The file lives in the repository, so the team reviews it like any other code.

| A pipeline gives you | A pipeline does not give you |
|---|---|
| The same steps every time | Good tests: it runs only the ones you wrote |
| A clean machine for each run | A correct program |
| A record of what ran, and when | A decision about what is worth releasing |

It also has a cost. Someone fixes it when a tool or a rule of the platform changes. A slow pipeline makes people wait, and one that fails without a reason teaches them to ignore it. It can hold passwords and publish software, so it needs protection too.

## Examples

Stockline, the project of this guide, refuses any single movement above 1,000,000 units. The rule is one line of its code:

```python
LIMIT = 1_000_000
```

Suppose that a colleague types `100_000` by mistake. Now a valid delivery of 500,000 units is refused. The pipeline runs all the tests:

```bash
python -m unittest discover -s tests
```

## Expected results

This is the real result with the wrong limit, run on a Linux machine:

```text
Ran 9 tests in 1.064s

OK
```

Everything passes. The tests check that 1,000,001 units are refused, and that is still true. No test checks that a large and valid movement is accepted. The pipeline did its job; the missing question is ours.

## Common errors

Reading a green result as "the program is correct": it means that the steps you wrote ended well. Automating a process that nobody can do by hand: first make it work once, then write it down. Adding every possible check on the first day: start with the one that catches the errors you really have.

## Safety

Whoever can change the pipeline can change what is published. Treat its file as sensitive code: read each change before you accept it, even a small one.

## Guided activity

For each situation, answer: does a pipeline solve it, help in part or not solve it? Write one sentence that explains why.

1. Someone forgets to run the tests before joining a change.
2. The tests pass on one laptop, because a file that they need was never committed.
3. The API accepts a withdrawal that the business does not allow, and no test covers it.
4. The team wants to know which version is in use, and who published it.
5. A test fails one time in ten, for no known reason.

Compare with the [answer](../answers/README.md#why-automate).

## Summary

A pipeline repeats written steps on a clean machine and keeps a record. It does not write your tests or make your decisions, and it needs care like any other code.

## Navigation

[Guide](../../../README.md) · [Next: Integration, Delivery and Deployment](../integration-delivery-deployment/README.md)
