# Junior Mock Interview

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

**Difficulty:** foundational · 30 minutes

Use a clock and answer aloud. Do not open the answers before the end. Give one point for each line of the rubric that you covered.

## Context

You apply for a junior backend position in a small team that maintains a stock API in Python. The code is on GitHub, and GitHub Actions runs the tests. Nobody expects you to know every key by heart. The interviewer wants to hear how you think, how you use evidence, and what you do when you do not know. The names and the situations are fictional.

## Stage 1: A pipeline that you know

**5 minutes**

Tell me about a pipeline that you wrote or studied. What starts it, what does it do, and what does a green result not tell you?

## Stage 2: Walk me through a workflow

**10 minutes**

This file arrives in a pull request. The author says: "It builds the package once, and a second job proves that it starts." Without an argument, `tools/package.py` writes in the folder `dist`. First explain in your words what the file does, then tell me what you would comment. Think aloud.

```yaml
# For the interview: this file has problems on purpose.
name: Package
on:
  push:
    branches: [main]
permissions:
  contents: read
jobs:
  package:
    runs-on: ubuntu-latest
    timeout-minutes: 10
    steps:
      - uses: actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1 # v7.0.1
        with:
          persist-credentials: false
      - uses: actions/setup-python@6d4fd22b20465ccc0f7354476588e8df7c9ca0e0 # v7.1.0
        with:
          python-version: "3.12"
      - name: Build the package
        run: python tools/package.py
      - name: Keep the package
        uses: actions/upload-artifact@cf430e030ddbb5b0abf93d22962f4752f3646cd9 # v7.0.2
        with:
          name: stockline
          path: build
  smoke:
    runs-on: ubuntu-latest
    timeout-minutes: 5
    steps:
      - uses: actions/download-artifact@9000827ccba6bdab643e8b6fd33ac0654aef8333 # v8.0.2
        with:
          name: stockline
          path: dist
      - name: Start the package
        run: python dist/stockline.pyz --version
```

## Stage 3: A red pull request

**7 minutes**

You added a call to another service in `app/server.py`. On your laptop, every test passes. In the pull request, the job is red with the log below, which is shortened. The project normally runs 9 tests. What happened, and what do you do next?

```text
ERROR: test_server (unittest.loader._FailedTest.test_server)
ImportError: Failed to import test module: test_server
    from app.server import main, make_server
    import requests
ModuleNotFoundError: No module named 'requests'
Ran 7 tests in 0.072s
FAILED (errors=1)
```

## Stage 4: Friday afternoon

**8 minutes**

It is Friday at 17:30. A check of your pull request is red, and a more experienced person says: "Add `|| true` to that command, we need to join this today. We fix it on Monday." What do you answer? And if the person insists?

---

[Guide](../../../README.md) · [Answers](../../../interviews/mocks/junior/answers/README.md)
