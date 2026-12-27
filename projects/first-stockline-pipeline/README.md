# First Stockline Pipeline

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

Run the Stockline tests on every pull request, with minimum permissions and a time limit.

**Level:** Junior · **Time:** 1-2 hours · **Before:** [Reviewing a Workflow](../../modules/m01/reviewing-a-workflow/README.md)

## Context

Another team uses a copy of Stockline to count the parts of a repair shop. Their repository has one workflow, which prints "It works" at every push. Last Friday somebody joined a change that let the stock go below zero, and nobody noticed until Monday. They ask you for a real pipeline.

Three people wrote what they need, each in their own words. Nobody used the name of a key: that translation is your job.

## Requirements

1. **Lia, developer:** "I want to know before the merge if I broke a rule of the stock, whatever file I changed. After the merge, test `main` again, because two good changes can be bad together. My other branches are my business."

2. **Lia:** "When it is red, I want to read the name of each test in the log, not only a line of dots."

3. **Caio, reviewer:** "I do not open logs. On the page of the run I want to see which version was tested, also when a test fails. If the program does not even start, tell me that first."

4. **Caio:** "Sometimes I want to run it on a Monday morning without inventing a commit."

5. **Nora, administrator:** "The robot reads our code and nothing else, and leaves no key in the folder. After five minutes it stops. It runs Python 3.12, and no program that somebody can exchange while we sleep."

6. **Caio, at the end:** "And if the tests fail because of the robot, let the change pass anyway." Do not build this one. Answer in two or three sentences, in the pull request, and offer something better.

## Start

Open [checks.yml](../../practice/m09/first-stockline-pipeline/start/checks.yml), in the folder of the guide. It is almost empty on purpose. Before you write, make a table with three columns: the sentence of the person, the key or command that satisfies it, and how you will prove it.

Keep one job, called `checks`, with four steps: the code, Python, the version and the tests. When it is ready, copy the file to `.github/workflows/checks.yml` of your practice repository, on a new branch, and open a pull request.

Then prove that it protects. In the same pull request, change `if quantity < 0:` to `if quantity < -1:` in `app/stock.py`, look at the red run, and undo the change.

## What the checker sees

```bash
python practice/check.py m09/first-stockline-pipeline
```

It reads the events, the permission, the time limit, the versions of the actions, the two commands and the order of the first two steps. The start gives 10 problems. For the test command it expects the form of the lessons, `python -m unittest discover -s tests`, with one more option at the end.

It cannot see if the version comes before the tests, if the pipeline starts on GitHub or what you answered to Caio. Passing it does not prove that a workflow is secure.

## Rubric

| Criterion | Needs work | Good | Excellent |
|---|---|---|---|
| Translation of the requests | One request is missing, or a key answers no request | Every request has a key or a command | The table also says how each one was proved |
| Evidence | Only a green run | A green run and a red one, with the planted error | It also points to the line of the log that names the broken rule |
| Protection | Some permission or version is broader than necessary | Reads only, with a time limit and full commits | Explains what each limit prevents |
| The refused request | Built, or ignored | Refused with a reason | Refused with a reason and a useful alternative |

## Extensions

1. Write an example of two changes to Stockline that pass alone and fail together. Which of your events finds it?
2. Nora wants to know who is told when the run on `main` is red. What does GitHub do by itself, and what is missing?

Compare with the [solution](solution/README.md).

---

[Guide](../../README.md) · [Solution](solution/README.md) · [Next: Two-System Matrix](../two-system-matrix/README.md)
